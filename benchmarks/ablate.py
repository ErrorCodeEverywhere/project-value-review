"""Emit one experimental condition, not an installable skill."""
from pathlib import Path
import sys


def omit(text, start, end):
    if text.count(start) != 1 or text.count(end) != 1:
        raise ValueError("Review source changed. Recheck the ablation.")
    a, b = text.index(start), text.index(end)
    if b <= a:
        raise ValueError("Inverted boundaries")
    return text[:a] + text[b:]


def make(root):
    entry = (root / "SKILL.md").read_text(encoding="utf-8")
    rubric = (root / "references/rating-criteria.md").read_text(encoding="utf-8")
    evidence = (root / "references/evidence-and-decisions.md").read_text(encoding="utf-8")
    entry = omit(entry, "3. **留下可复查", "5. **决定与复核").replace("5. **决定与复核", "3. **决定与复核")
    entry = entry.replace("保留独立首评再校准历史。", "").replace("先独立评分，再校准历史", "按当前证据评分")
    entry = entry.replace("可沿用历史名称、职责和基准，先不看旧分和评语。", "")
    entry = entry.replace("在校准中新增的证据不能改写原始首评。", "")
    evidence = omit(evidence, "### 先留首评，后核历史", "### 增量价值的四种选择")
    return "\n\n".join([entry, rubric, evidence])


if __name__ == "__main__":
    sys.stdout.buffer.write(make(Path(__file__).resolve().parents[1] / "skills/project-review").encode())
