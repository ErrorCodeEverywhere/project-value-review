"""Print the generic project-review rules and license to stdout. No project input."""
from hashlib import sha256
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
FILES = ("SKILL.md", "references/rating-criteria.md", "references/evidence-and-decisions.md")


def bundle(root):
    sections = []
    for name in FILES:
        path = root / name
        if path.resolve(strict=True) != path:
            raise ValueError("Unexpected rule path: " + name)
        raw = path.read_bytes()
        text = raw.decode("utf-8")
        if not text.strip() or (name == FILES[0] and "name: project-review" not in text):
            raise ValueError("Invalid rule file: " + name)
        if name == FILES[0]:
            for link in FILES[1:]:
                if f"]({link})" not in text:
                    raise ValueError("Missing reference in SKILL.md")
                text = text.replace(f"]({link})", f"](#{Path(link).stem})")
            text = text.replace("[离线导出脚本](scripts/portable_rules.py)", "离线导出脚本")
        anchor = Path(name).stem
        sections.append(f'<a id="{anchor}"></a>\n\n## {name} (source SHA-256 {sha256(raw).hexdigest()})\n\n{text}')
    notice = root / "LICENSE"
    if notice.resolve(strict=True) != notice:
        raise ValueError("Unexpected license path")
    license_text = notice.read_text(encoding="utf-8")
    if "SPDX-License-Identifier: LicenseRef-MITNC-1.0" not in license_text:
        raise ValueError("Missing MITNC-1.0 license")
    return ("# project-review 离线规则\n\n仅按本次明确请求使用。下方相对引用在本文对应小节内，"
            "无需访问其他文件。若三节或末尾标记不齐，请停止评级。\n\n"
            + "\n".join(sections) + "\n## License\n\n~~~~text\n"
            + license_text.rstrip("\n") + "\n~~~~\n\n<!-- project-review complete -->\n")


if __name__ == "__main__":
    if len(sys.argv) != 1:
        raise SystemExit("Usage: python -I -B portable_rules.py")
    sys.stdout.buffer.write(bundle(ROOT).encode("utf-8"))
