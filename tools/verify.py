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
    check_portable()
    print("Local links, tables, standalone copy, export and error cases OK")
    history = ROOT / "validation/measure.py"
    require("首轮" in run(history), "Original results missing")
    require("全员同档" in run(history, "validation/cross-agent.json"), "Cross-agent data missing")
    reduced = run(ROOT / "benchmarks/ablate.py")
    require("先留首评，后核历史" not in reduced and "增量价值的四种选择" in reduced, "Ablation incomplete")
    print("Historical records and reduced condition OK")
    print(run(ROOT / "benchmarks/score.py"), end="")


if __name__ == "__main__":
    main()
