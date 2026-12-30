"""Read-only local capability/decision lookup. No model, subprocess, persistence or auto-approval."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
import unicodedata

def unique(items):
    out = {}
    for k, v in items:
        if k in out:
            raise ValueError("duplicate field")
        out[k] = v
    return out

def load(path=None):
    if path is None:
        config = Path(__file__).with_name("reuse.local.json")
        if not config.is_file():
            raise ValueError("No local catalog configured")
        spec = json.loads(config.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)
        path = Path(spec["path"])
        if not path.is_absolute() or path.resolve() != path:
            raise ValueError("Unexpected catalog location")
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != spec["sha256"]:
            raise ValueError("Local catalog changed. Recheck before use.")
    else:
        raw = path.read_bytes()
    data = json.loads(raw.decode("utf-8-sig"), object_pairs_hook=unique)
    mods, projects = data["modules"], data["projects"]
    if data["schema"] != 1 or not mods or not projects:
        raise ValueError("Unsupported catalog")
    for k, m in mods.items():
        if (k != m["id"] or not m["sources"] or not all(m["keywords"])
                or any(k not in projects[p]["provides"] for p in m["sources"])
                or any(k not in projects[p]["needs"] for p in m["receivers"])):
            raise ValueError("Broken module: " + k)
    for pid, p in projects.items():
        if (pid != p["id"] or p["record"] not in data["records"] or not all(p["tags"])
                or any(pid not in mods[m]["sources"] for m in p["provides"])
                or any(pid not in mods[m]["receivers"] + mods[m]["sources"] for m in p["needs"])):
            raise ValueError("Broken project: " + pid)
    return data

def normalize(text):
    return re.sub(r"\s+", " ", unicodedata.normalize("NFKC", text).casefold()).strip()

def hits(text, words):
    out = set()
    for word in words:
        s = normalize(word)
        if not s:
            continue
        if s.isascii():
            found = re.search(r"(?<![a-z0-9])" + re.escape(s) + r"(?![a-z0-9])", text)
        else:
            found = s in text
        if found and not any(s in old for old in out):
            out = {old for old in out if old not in s} | {s}
    return sorted(out)

def rank(text, records, field):
    text = normalize(text)
    rows = []
    for k, item in records.items():
        why = hits(text, item[field] + [item.get("entry", item.get("name","")), k])
        if why:
            rows.append((k, why))
    return sorted(rows, key=lambda x: (-len(x[1]), -max(map(len, x[1])), x[0]))

def check(ref):
    try:
        path = Path(ref["path"])
        if not path.is_absolute() or not path.is_file() or path.resolve() != path:
            return "路径待核"
        with path.open("rb") as f:
            digest = hashlib.file_digest(f, "sha256").hexdigest()
        return "一致" if digest == ref["sha256"].lower() else "已变化"
    except OSError:
        return "不可读"

def lookup(data, needs, offers, scenario=False, verify=False, limit=3, project=None):
    mods, projects, evidence = data["modules"], data["projects"], data["records"]
    output = dict(as_of=data["as_of"], scope="虚构推演" if scenario else "只读分析",
                  requests=[], modules={}, projects={}, unmatched=[])
    picked, affected = {}, {}
    if project:
        if project not in projects:
            raise ValueError("Unknown project")
        affected[project] = ["指定对象"]
        for mid in projects[project]["provides"] + projects[project]["needs"]:
            picked[mid] = None
    for kind, queries in (("需求", needs), ("可能贡献", offers)):
        for q in queries:
            mod_hits = rank(q, mods, "keywords")[:limit]
            direct = rank(q, projects, "tags")[:limit]
            output["requests"].append(dict(kind=kind, query=q, matches=mod_hits, related=direct))
            if not (mod_hits or direct):
                output["unmatched"].append(q)
            for mid, words in mod_hits:
                picked[mid] = None
                if kind == "可能贡献":
                    for pid in mods[mid]["receivers"]:
                        affected.setdefault(pid, []).append("可能受益于 " + mid)
            for pid, words in direct:
                affected.setdefault(pid, []).append("话题命中 " + "、".join(words))
    for mid in picked:
        m = mods[mid]
        source = m["source"]
        result = {k:m[k] for k in ("need","provider","level","entry","contract","acceptance",
                                    "limits","counterexample","candidate_uses","evidence")}
        result["source"] = source["path"] + "#" + str(source["line"])
        result["receivers"] = {p:projects[p]["name"] for p in m["receivers"]}
        if m.get("evidence_ref"):
            result["evidence"] = m["evidence_ref"]["path"]
        result["verification"] = "未核版本"
        if verify:
            refs = [source] + m.get("related", []) + ([m["evidence_ref"]] if m.get("evidence_ref") else [])
            problems = {f["path"]: state for f in refs if (state := check(f)) != "一致"}
            result["verification"] = problems or "版本一致，兼容性须另核"
        output["modules"][mid] = result
    # A generic check (e.g. snapshots) can have many recipients. Keep all
    # explicit matches; promote multiple independent links before single ones.
    def priority(pid):
        reasons = set(affected[pid])
        # Stable ties retain the catalog's explicit recipient order before
        # secondary back-links. Alphabetic project IDs carry no relevance.
        return (not any(s.startswith("话题命中") for s in reasons), -len(reasons))
    order = sorted(affected, key=priority)
    extras = [pid for pid in order if priority(pid)[0] and pid != project]
    output["other_receivers"] = extras[limit:]
    for pid in order:
        if pid in output["other_receivers"]:
            continue
        reasons = affected[pid]
        p = projects[pid]
        record = evidence[p["record"]]
        output["projects"][pid] = dict(**{f:p[f] for f in ("name","status","reason","revisit","needs","provides")},
            matches=list(dict.fromkeys(reasons)), record=record["path"],
            verification=check(record) if verify else "未核版本")
    return output

def show(out):
    print(out["scope"], out["as_of"], "· 只列线索，尚未证明兼容、采用或复评条件成立。")
    for r in out["requests"]:
        print(r["kind"], r["query"], "→",
              " / ".join(k+" ("+"、".join(w)+")" for k,w in r["matches"]+r["related"]) or "目录未命中")
    for mid,m in out["modules"].items():
        print(f"\n[{mid}] {m['need']} · {m['provider']} · {m['level']} · {m['entry']}")
        print(m["contract"],m["limits"])
        print("历史依据",m["acceptance"],"区分例",m["counterexample"])
        print(m["source"],m["verification"],"证据",m["evidence"])
        print("候选用途",m["candidate_uses"],"关联项目","、".join(m["receivers"].values()))
    for pid,p in out["projects"].items():
        print(f"\n[{pid}] {p['name']} · {p['status']} · {'、'.join(p['matches'])}")
        print(p["reason"],"再议条件",p["revisit"])
        print("需求",*p["needs"],"提供",*p["provides"])
        print(p["record"],p["verification"])
    if out["other_receivers"]:
        print("其余候选用 --project 逐项查证", *out["other_receivers"])

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--catalog", type=Path, help="Explicit trusted local snapshot for offline use")
    ap.add_argument("--need", action="append", default=[])
    ap.add_argument("--offer", action="append", default=[])
    ap.add_argument("--scenario", action="store_true")
    ap.add_argument("--project")
    ap.add_argument("--verify", action="store_true", help="Check selected references by content")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--limit", type=int, choices=range(1,9), default=3)
    args = ap.parse_args()
    if not (args.need or args.offer or args.project or args.list):
        ap.error("Specify --need, --offer, --project or --list")
    try:
        data = load(args.catalog)
        if args.list:
            result = {k:{i:r["need" if k=="modules" else "name"] for i,r in data[k].items()}
                      for k in ("modules","projects")}
            print(json.dumps(result, ensure_ascii=False, indent=2))
            return
        out = lookup(data, args.need, args.offer, args.scenario,args.verify,args.limit,args.project)
        if args.json:
            print(json.dumps(out, ensure_ascii=False, indent=2))
        else:
            show(out)
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
        ap.exit(2, "Lookup unavailable: " + str(exc) + "\n")

if __name__ == "__main__":
    main()
