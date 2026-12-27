"""Count disclosed annotations and verify arithmetic. No model or network calls."""
import json
from fractions import Fraction
from pathlib import Path

BASE = Path(__file__).resolve().parent
ARMS = ("plain", "expert", "review", "exit", "reduced", "full")


def count(bits, n):
    if len(bits) != n or set(bits) - set("01"):
        raise ValueError("Expected %d binary observations" % n)
    return bits.count("1")


def totals(issues):
    return (2*issues, 76 + Fraction(issues, 3), 18 + Fraction(2*issues, 3),
            9 + Fraction(55*issues, 60))


def check_case_math():
    if totals(48) != (96, 92, 50, 53) or totals(24) != (48, 84, 34, 31):
        raise ValueError("Weekly totals changed")
    if totals(36)[2:] != (42, 42) or totals(9)[3] != Fraction(69, 4):
        raise ValueError("Crossover changed")
    if (40*30/60-3, 40*39/60-6-8, (30-29-27+24)*100/32) != (17, 12, -6.25):
        raise ValueError("Rehearsal totals changed")


def main():
    check_case_math()
    data = json.loads((BASE / "observations.json").read_text(encoding="utf-8"))
    if set(data) != set(ARMS):
        raise ValueError("Unexpected conditions")
    print("arm decisions/8 evidence/8 history/4 stress/8 relaxed/8 stress_chars")
    for arm in ARMS:
        entry = data[arm]
        measures = []
        for metric in ("decisions", "evidence"):
            measures.append(sum(count(entry[metric][turn], 4) for turn in ("initial", "update")))
        measures.append(count(entry["history"], 4))
        strict = count(entry["stress"], 8)
        if type(entry["interaction_inputs"]) is not bool:
            raise ValueError("Invalid sensitivity flag")
        relaxed = strict + int(entry["stress"][3] == "0" and entry["interaction_inputs"])
        response = (BASE / "responses" / (arm + ".md")).read_text(encoding="utf-8")
        body = response.split("\n\n", 1)[1].strip()
        paired = (BASE / "responses" / (arm + "-paired.md")).read_text(encoding="utf-8")
        if not body or "## 初评" not in paired or "## 复核" not in paired:
            raise ValueError("Incomplete transcript: " + arm)
        print(arm, *measures, strict, relaxed, len(body))
        if entry["extra_error"]:
            print("  Additional issue:", entry["extra_error"])


if __name__ == "__main__":
    main()
