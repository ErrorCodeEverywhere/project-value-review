"""Exercise the optional lookup CLI in isolation using only fictional data."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
HELPER = ROOT / "skills/project-review/scripts/reuse_lookup.py"
EXAMPLE = ROOT / "examples/reuse-catalog.json"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def invoke(script, *args, error=None):
    result = subprocess.run(
        [sys.executable, "-I", "-B", "-X", "utf8", str(script), "--json", *args],
        cwd=script.parent, capture_output=True, text=True, encoding="utf8",
    )
    if error is not None:
        require(result.returncode == 2 and not result.stdout and error in result.stderr,
                "Expected refusal: " + error)
        return
    require(result.returncode == 0, result.stderr)
    return json.loads(result.stdout)


def fingerprint(path):
    return {"path": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


def snapshot(directory):
    return {p.name: fingerprint(p)["sha256"] for p in directory.iterdir()}


def main():
    with tempfile.TemporaryDirectory() as tmp:
        directory = Path(tmp).resolve()
        script = directory / HELPER.name
        shutil.copyfile(HELPER, script)
        invoke(script, "--list", error="No local catalog configured")

        example = directory / EXAMPLE.name
        shutil.copyfile(EXAMPLE, example)
        initial = snapshot(directory)
        args = ["--catalog", str(example), "--scenario"]
        need = invoke(script, *args, "--need", "Minute Display")
        require(set(need["modules"]) == {"whole-minutes"}, "Missing candidate")
        require(not need["projects"], "A need alone cannot establish a beneficiary")
        offer = invoke(script, *args, "--offer", "duration formatting")
        require(set(offer["projects"]) == {"clip-selector"}, "Missing recipient")
        require(offer["projects"]["clip-selector"]["status"] == "Deferred in the example",
                "Lookup must leave a past decision intact")
        require(invoke(script, *args, "--need", "leaf count")["unmatched"] == ["leaf count"],
                "Unrelated inputs must remain unmatched")
        require(snapshot(directory) == initial, "Lookup changed its inputs or saved a query")

        source = directory / "clock.txt"
        record = directory / "decision.md"
        source.write_bytes(b"Original duration in seconds")
        record.write_bytes(b"Decision deferred")
        catalog = json.loads(example.read_bytes())
        catalog["modules"]["whole-minutes"]["source"].update(fingerprint(source))
        catalog["records"]["design-note"] = fingerprint(record)
        example.write_text(json.dumps(catalog), encoding="utf8")
        binding = directory / "reuse.local.json"
        binding.write_text(json.dumps(fingerprint(example)), encoding="utf8")
        request = ["--project", "clip-selector"]
        selected = invoke(script, *request)
        require(set(selected["modules"]) == {"whole-minutes"}, "Bound project lookup failed")
        require(selected["scope"] != need["scope"], "Scenario mode must be distinguishable")
        if sys.version_info >= (3, 11):
            checked = invoke(script, *request, "--verify")
            result = checked["modules"]["whole-minutes"]
            require(isinstance(result["verification"], str) and
                    result["verification"] != selected["modules"]["whole-minutes"]["verification"],
                    "Expected successful source verification")
            source.write_bytes(b"Revised duration")
            stale = invoke(script, *request, "--verify")
            issues = stale["modules"]["whole-minutes"]["verification"]
            require(isinstance(issues, dict) and str(source) in issues, "Missed source change")
            require(checked["projects"] == stale["projects"], "Unchanged decision drifted")
        else:
            print("Source fingerprint checks require Python 3.11+, skipped on this interpreter.")

        example.write_bytes(example.read_bytes() + b" ")
        invoke(script, "--list", error="Local catalog changed")
        example.write_bytes(b'{"schema":1,"schema":2}')
        invoke(script, "--catalog", str(example), "--list", error="duplicate field")
        catalog["projects"]["clip-selector"]["needs"] = []
        example.write_text(json.dumps(catalog), encoding="utf8")
        invoke(script, "--catalog", str(example), "--list", error="Broken module")
    print("Optional reuse lookup, recipient links, read-only behavior and catalog checks OK")


if __name__ == "__main__":
    main()
