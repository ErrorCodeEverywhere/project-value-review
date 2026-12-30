"""Offline checks. Standard library only. Does not import third-party skills."""
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "project-review"
LEVELS = ("🟤 极低", "🔴 低", "🟠 较低", "🟡 中", "🟢 较高", "🔵 高", "🟣 极高")
STATES = ("⚪ 未验证", "⚪ 未开发", "➖ 不适用")


def require(ok, issue):
    if not ok:
        raise ValueError(issue)


def run(script, *args, expect_ok=True):
    proc = subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", str(script), *args],
                          cwd=ROOT, capture_output=True)
    require((proc.returncode == 0) == expect_ok, str(script) + " " + proc.stderr.decode("utf8", "replace"))
    if not expect_ok:
        require(not proc.stdout, "Partial output on error")
    return proc.stdout.decode("utf8").replace("\r\n", "\n")


def check_docs():
    for p in ROOT.rglob("*"):
        rel = p.relative_to(ROOT)
        if any(x in (".git", ".venv", "__pycache__") for x in rel.parts):
            continue
        require(not p.is_symlink(), "Unexpected link " + str(rel))
        if not p.is_file():
            continue
        if p.suffix in (".json", ".md", ".py", ".txt", ".yaml"):
            s = p.read_text(encoding="utf8")
            require("\ufffd" not in s, str(rel))
            if p.suffix == ".json":
                json.loads(s)
            if p.suffix == ".md":
                for href in re.findall(r"\]\(([^)\n]+)\)", s):
                    if href.startswith(("https://", "#")):
                        continue
                    q = (p.parent / href.split("#")[0]).resolve()
                    require(q.is_relative_to(ROOT) and q.exists(), (rel, href))
                for table in re.findall(r"(?m)(?:^\|.*\|\n)+", s):
                    require(len({row.count("|") for row in table.splitlines()}) == 1, str(rel))
    main = (SKILL / "SKILL.md").read_text(encoding="utf8")
    header = main.split("---", 2)[1]
    require("name: project-review\n" in header and "description:" in header, "Skill metadata")
    for link in re.findall(r"\]\(([^)]+)\)", main):
        require((SKILL / link).resolve().is_relative_to(SKILL), "External skill dependency")
    license_text = (ROOT / "LICENSE").read_text(encoding="utf8")
    require(license_text == (SKILL / "LICENSE").read_text(encoding="utf8"), "Skill license drift")
    require("LicenseRef-MITNC-1.0" in header and "LicenseRef-MITNC-1.0" in license_text, "License metadata")
    require("2. NO CLAUDE EXCLUSION AND RESERVATION OF RIGHTS." in license_text, "Missing exclusion")


def check_review_tables(text, expected, *, language="en"):
    """Check four ratings, a separate resource estimate and five confidence entries."""
    headers = {
        "en": ("Now", "Plan", "Full vision", "Expected net benefit", "Effort and implementation cost"),
        "zh": ("当前", "规划", "愿景", "追加研发的预期净收益", "所需投入与实现成本"),
        "full": ("当前表现", "现行规划完成后的预期表现", "完整产品愿景实现后的潜在价值",
                 "追加研发的预期净收益", "所需投入与实现成本"),
    }
    confidence_header = ("Confidence (now / plan / vision / net benefit / cost)" if language == "en"
                         else "置信度（当前／规划／愿景／净收益／成本）")
    confidence = ("充分", "有限", "薄弱", "Strong", "Limited", "Weak")
    sizes = []
    for table in re.findall(r"(?m)(?:^[ \t]*\|.*\|[ \t]*(?:\n|$))+", text):
        rows = [[c.strip() for c in line.strip().split("|")[1:-1]]
                for line in table.splitlines()]
        header = rows[0]
        if not any(c.startswith(("置信度", "Confidence")) for c in header):
            continue
        require(tuple(header[1:6]) == headers[language] and header[6:7] == [confidence_header],
                "Incorrect review columns: " + str(header))
        require(len(rows) >= 2 and all(len(r) == len(header) for r in rows), "Uneven review table")
        data = rows[2:]
        require(len({r[0] for r in data}) == len(data), "Duplicate review item")
        sizes.append(len(data))
        for row in data:
            require(all(row), "Incomplete review row")
            grades = [c.strip() for c in re.split(r"[/／]", row[6])]
            require(len(grades) == 5, "Expected five confidence entries")
            for position, (rating, grade) in enumerate(zip(row[1:5], grades[:4]), start=1):
                if position == 4:
                    rating = re.sub(r"\s*(?:（[^（）]+）|\([^()]+\))$", "", rating)
                require(rating in (*LEVELS, *STATES), "Unknown example rating")
                require(grade in (("—",) if rating in STATES else confidence), "Confidence mismatch")
            cost = row[5]
            if cost in ("⚪ 未验证", "➖ 不适用"):
                require(grades[4] == "—", "Cost status cannot have a confidence grade")
            else:
                # All currently priced examples quote labor in staff-hours.
                require(not cost.startswith((*LEVELS, *STATES)) and
                        re.search(r"\d+\s*(?:人时|staff-hours\b)", cost),
                        "Expected an effort estimate with units in the example")
                require(grades[4] in confidence, "Missing confidence for the effort estimate")
    require(sizes == expected, f"Expected review table sizes {expected}, found {sizes}")


def check_report_layout(text, *, full):
    """Check the published examples, without scoring free-form user reports."""
    blocks = re.split(r"\n\s*\n", text.strip())
    require(blocks[0].startswith("# ") and len(blocks) >= 6, "Missing report title or sections")
    summary = "**Summary.** " if full else "**摘要。** "
    require(blocks[1].startswith(summary) and blocks[1][len(summary):].strip(), "Missing short summary")
    require(len(blocks[1]) <= (480 if full else 250), "Example summary is too long")
    tables = [i for i, b in enumerate(blocks) if b.startswith("|")]
    # Only a table heading (in the full example), scope note and legend may precede the ratings.
    first = 5 if full else 4
    require(tables and tables[0] == first, "Put the assessment immediately after the summary")
    require(all(level in blocks[first - 1] for level in (*LEVELS, *STATES)), "Missing rating legend")
    require(not blocks[first - 2].startswith("#"), "A scope note must precede the legend")
    if not full:
        require(len(tables) == 1 and blocks[-1].startswith("**最终建议与下次复评。**"),
                "Short example needs one review and a closing decision")
        return
    require(blocks[2].startswith("## Whole-project") and blocks[first].startswith("| Dimension |"),
            "Expected the overall assessment first")
    require(tables == [first, first + 3] and blocks[tables[1]].startswith("| Component and proposal |"),
            "Put the component table before detailed evidence")
    basis = blocks[first + 2]
    require(blocks[first + 1].startswith("## Component priorities") and
            basis.startswith("**Ranking basis.**") and "weights" in basis and "Novelty" in basis,
            "Explain ranking priorities, weights and the role of novelty")
    require("Practical value" in blocks[first - 2] and "profit" in blocks[first - 2],
            "Explain the scope of the practical vision rating")
    require(blocks[tables[1] + 1].startswith("## Evidence and alternatives"), "Missing evidence section")
    require(blocks[-2] == "## Decision and next review" and blocks[-1].strip() and
            not blocks[-1].startswith("#"), "End with a short decision and review trigger")
    require("## Integration decision" in blocks[tables[1] + 2:-2], "Missing separate integration decision")
    integration = blocks[blocks.index("## Integration decision") + 1]
    require(integration and not integration.startswith("#"), "Explain the choice to integrate or abstain")


def check_independent_projects(text, dimensions, expected_names):
    """Each comparison row must trace to one named, complete assessment in this example."""
    blocks = re.split(r"\n\s*\n", text.strip())
    require(len(blocks) > 5 and blocks[1].startswith("**摘要。**") and
            blocks[2] == "## 横向对比" and blocks[5].startswith("| 项目与版本 |"),
            "The first assessment must name the independent projects")
    tables = [b for b in blocks if b.startswith("|")]
    require(len(tables) == 1 + len(expected_names), "Missing project or extra pooled table")
    overview = [[c.strip() for c in line.strip("|").split("|")]
                for line in tables[0].splitlines()[2:]]
    require([r[0] for r in overview] == expected_names and
            all(len(r) == 5 and all(r) for r in overview), "Project names or use cases missing")
    require([b for b in blocks if b.startswith("## ")] ==
            ["## 横向对比", *["## " + n for n in expected_names], "## 证据与取舍", "## 最终建议与下次复评"],
            "Unexpected assessment scope or section order")
    for i, (summary, table) in enumerate(zip(overview, tables[1:])):
        pos = 6 + i * 3
        require(blocks[pos] == "## " + summary[0] and "场景" in blocks[pos + 1] and
                blocks[pos + 2] == table, "Table needs its own project, version and scenario")
        check_review_tables(table, [len(dimensions)], language="zh")
        rows = [[c.strip() for c in line.strip("|").split("|")]
                for line in table.splitlines()[2:]]
        require([row[0] for row in rows] == dimensions, "Missing or misattributed project dimension")
        practical = rows[dimensions.index("产品实用价值")]
        require([practical[1], practical[3]] == summary[2:4], "Summary ratings differ from project table")


def check_dimensions(entry, rubric, guide, example):
    """Keep the declared scope, seven anchors and worked review in sync."""
    groups = re.findall(r"(?m)^ +[-*] \*\*(.+?)\*\*[^\S\n]+(.+?)。$", entry)
    require(len(groups) == len({name for name, _ in groups}) == 5, "Expected five review groups")
    declared = []
    for group, names in groups:
        items = names.split("、")
        require(len(items) == 4, "Expected four dimensions in " + group)
        require(f"| {group} | {names} |" in guide, "Guide differs from skill: " + group)
        declared.extend(items)
    require(len(set(declared)) == 20, "Duplicate dimension")
    sections = re.split(r"(?m)^### \d+\. (.+)$", rubric)
    require(sections[1::2] == [name for name, _ in groups], "Rubric groups differ from entry")
    rated = []
    for section in sections[2::2]:
        body = section.split("\n## ", 1)[0]
        rows = [[cell.strip() for cell in line.strip("|").split("|")]
                for line in body.splitlines() if line.startswith("|")]
        require(len(rows) == 6 and tuple(rows[0][1:]) == LEVELS, "Expected ordered levels and four rubric rows")
        for row in rows[2:]:
            require(len(row) == 8 and all(row) and len(set(row[1:])) == 7, "Missing or repeated level")
            rated.append(row[0].split("，", 1)[0])
    require(rated == declared, "Missing or misplaced dimension in rubric")
    check_review_tables(entry, [0], language="full")
    check_review_tables(guide, [2], language="zh")
    check_review_tables(example, [20, 2])
    check_report_layout(example, full=True)
    return declared


def check_portable():
    with tempfile.TemporaryDirectory() as tmp:
        isolated = Path(tmp) / "project-review"
        shutil.copytree(SKILL, isolated)
        script = isolated / "scripts/portable_rules.py"
        text = run(script)
        require(text.endswith("<!-- project-review complete -->\n"), "Incomplete export")
        require(text == run(SKILL / "scripts/portable_rules.py"), "Copy differs")
        notice = isolated / "LICENSE"
        require(text.count(notice.read_text(encoding="utf8").strip()) == 1, "Export license drift")
        saved = notice.read_bytes()
        notice.unlink()
        run(script, expect_ok=False)
        notice.write_bytes(saved)
        for name in ("SKILL.md", "references/rating-criteria.md", "references/evidence-and-decisions.md"):
            data = (isolated / name).read_bytes()
            require(hashlib.sha256(data).hexdigest() in text, "Missing digest " + name)
            if name.startswith("references/"):
                require(data.decode("utf8").replace("\r\n", "\n") in text, "Missing rules")
        for href in re.findall(r"\]\(([^)\n]+)\)", text):
            require(href.startswith("#") and 'id="' + href[1:] + '"' in text, href)
        require("cross-agent.json" not in text and "observations.json" not in text, "Fixtures in export")
        run(script, "arbitrary-project", expect_ok=False)
        (isolated / "references/rating-criteria.md").unlink()
        run(script, expect_ok=False)


def main():
    check_docs()
    dimensions = check_dimensions(*(p.read_text(encoding="utf8") for p in (
        SKILL / "SKILL.md", SKILL / "references/rating-criteria.md",
        ROOT / "README.zh-CN.md", ROOT / "examples/software-review.md",
    )))
    projects = (ROOT / "examples/independent-projects.md").read_text(encoding="utf8")
    check_independent_projects(projects, dimensions, ["器材核对器 1.0", "口述计时器 2.0"])
    print("Separate project identities, 20 dimensions per project and cross-table ratings OK")
    check_review_tables((ROOT / "README.md").read_text(encoding="utf8"), [2])
    for topic, size in (("game", 1), ("physical-product", 2), ("research", 1)):
        path = ROOT / "examples" / (topic + "-review.md")
        example = path.read_text(encoding="utf8")
        check_review_tables(example, [size], language="zh")
        check_report_layout(example, full=False)
    print("Summary, formal tables, ranking basis, evidence, integration and conclusion order OK")
    print("Five groups, twenty dimensions, four ratings, separate cost and five confidence entries OK")
    check_portable()
    print("Local links, tables, standalone copy, export and error cases OK")
    print(run(ROOT / "tools/verify_reuse.py"), end="")
    history = ROOT / "validation/measure.py"
    require("首轮" in run(history), "Original results missing")
    require("全员同档" in run(history, "validation/cross-agent.json"), "Cross-agent data missing")
    reduced = run(ROOT / "benchmarks/ablate.py")
    require("先留首评，后核历史" not in reduced and "增量价值的四种选择" in reduced, "Ablation incomplete")
    print("Historical records and reduced condition OK")
    print(run(ROOT / "benchmarks/score.py"), end="")


if __name__ == "__main__":
    main()
