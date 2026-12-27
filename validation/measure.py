"""只读统计虚构样本的人工转录。无模型、网络或外部依赖。"""
import json
import re
import sys
from itertools import combinations
from pathlib import Path


def check(ok, problem):
    if not ok:
        raise ValueError(problem)


def parse(block, expected=("首份", "同序重复", "块内倒序")):
    names = block["对象"]
    check(len(set(names)) == len(names), "对象重名")
    out = {}
    for run, lines in block["首评"].items():
        check(len(lines) == len(names), "首评不齐")
        rows = {}
        for name, line in zip(names, lines):
            grade, conf, action = line.split()
            levels = re.findall("充分|有限|薄弱|—", conf)
            check(re.fullmatch("[1-7?x-]{3}", grade) and len(levels) == 3
                  and "".join(levels) == conf, (name, line))
            check(all(v.isdigit() == (c != "—") for v, c in zip(grade, levels)),
                  ("等级与置信度错位", name, line))
            rows[name] = (grade, levels, action)
        out[run] = rows
    check(set(out) == set(expected), "缺条件")
    return out


def compare(a, b, names):
    dist = [0, 0, 0]
    same_state = mismatch = confidence = actions = 0
    diff = []
    for name in names:
        ga, ca, aa = a[name]
        gb, cb, ab = b[name]
        check(aa != "-" and ab != "-", ("缺动作", name))
        actions += aa == ab
        for i, (x,y) in enumerate(zip(ga,gb)):
            if not (x.isdigit() and y.isdigit()):
                same_state += x == y
                mismatch += x != y
                continue
            d = abs(int(x)-int(y))
            dist[min(d,2)] += 1
            confidence += ca[i] == cb[i]
            if d:
                diff.append((name, ("当前","预期","增量")[i], x, y))
    n = sum(dist)
    check(n + same_state + mismatch == 3*len(names), "漏格")
    return dict(同档=dist[0], 恰邻档=dist[1], 跨两档以上=dist[2], 可比=n,
                置信度相同=confidence, 同状态=same_state, 状态冲突=mismatch,
                动作相同=actions, 对象数=len(names), 差异=diff)


def direction(before, after, signs):
    check(len(before) == len(after) == len(signs), "证据变体列数")
    hit = total = stable = controls = 0
    for x, y, sign in zip(before, after, signs):
        if sign == ".":
            check(y == "-", "未要求项")
            continue
        check(x in "1234567" and y in "1234567" and sign in "+-0", "变体无有效档")
        if sign == "0":
            stable += x == y
            controls += 1
        else:
            total += 1
            hit += (y > x if sign == "+" else y < x)
    return (hit, total), (stable, controls)


def audit_agents(data):
    names = data["对象"]
    agents = tuple(data["调用方式"])
    check(len(agents) >= 2 and len(names) > 0, "缺少对照")
    for label, block in data["批次"].items():
        runs = parse({"对象": names, "首评": block["首评"]}, agents)
        for a, b in combinations(agents, 2):
            print(label, a, b, compare(runs[a], runs[b], names))
        exact = graded = states = conf = actions = 0
        for name in names:
            rows = [runs[a][name] for a in agents]
            check(all(r[2] in ("投入", "先验证", "暂缓", "停止") for r in rows), "无效动作")
            actions += len({r[2] for r in rows}) == 1
            for i in range(3):
                levels = {r[0][i] for r in rows}
                if all(level.isdigit() for level in levels):
                    graded += 1
                    exact += len(levels) == 1
                    conf += len({r[1][i] for r in rows}) == 1
                else:
                    states += len(levels) == 1
        print(label, "全员同档", (exact, graded), "把握相同", (conf, graded),
              "状态相同", (states, len(names)*3-graded), "动作一致", (actions, len(names)))


def audit(data):
    for label, size in [("首轮",7),("复测",10)]:
        block = data[label]
        runs = parse(block)
        names = block["对象"][:size]
        check(len(block["对象"]) == size+6, "对象数")
        print(label, "量表内同档、恰邻、重大分歧互斥，动作按原词")
        for a, b in combinations(("首份","同序重复","块内倒序"),2):
            print(a, b, compare(runs[a], runs[b], names))
            if size > 7:
                print("其中新增", compare(runs[a], runs[b], names[7:]))
        for run, values in runs.items():
            before = "".join(values[k][0][0] for k in names)
            after = block["更新后当前"][run]
            effect, stable = direction(before, after, block["更新方向"])
            missing = [values[k][0][0] for k in block["对象"][-6:-1]]
            checks = block["边界复核"][run]
            check(len(checks)==3 and all(type(v) is bool for v in checks), "边界核对")
            print(run, "方向正确", effect, "稳定对照", stable,
                  "五个缺证项", missing.count("?"), "计划外配音", values["配音"][0],
                  "拆分/合并/重复来源", checks, "必要组件评级", values["批量登记"][0])
        h = block["校准"]
        base = h["给定首评"]
        neutral = h.get("无旧表", base)
        check(all(re.fullmatch("[1-7]{7}", s) for s in (base,neutral,h["高旧表"],h["低旧表"])), "校准列")
        print("高低旧表校准同档", sum(i==j for i,j in zip(h["高旧表"],h["低旧表"])), "/7")
        for key, old in zip(["高旧表","低旧表"],h["旧档"]):
            result = h[key]
            toward = sum(abs(int(y)-old) < abs(int(x)-old) for x,y in zip(neutral,result))
            print(key, "相对参照更靠旧档", toward, "/7")
        if "无旧表" in h:
            for key in ("高旧表","低旧表","无旧表"):
                (hits,n), control = direction(base,h[key],h["已知错项方向"])
                reasons = h["按原件纠错"][key]
                check(len(reasons)==n and all(type(v) is bool for v in reasons), "理由核对")
                print(key,"纠错方向",hits,"/",n,"原件理由通过",sum(reasons),"对照不变",control)
            for item in ("校准行动","校准置信度"):
                parse_item = lambda k: re.findall("充分|有限|薄弱",h[item][k]) if item == "校准置信度" else h[item][k].split()
                a,b = parse_item("高旧表"),parse_item("低旧表")
                check(len(a)==len(b)==7, item)
                print(item, "高低旧表分歧", [names[i] for i in range(7) if a[i]!=b[i]])


    for name in ("作品集","收购","自主选区"):
        rows = data["补充"][name]
        check(len(rows)==2 and all(len(t)==4 for t in rows), name)
        print(name, "同档而把握改变", sum(x==y and a!=b for x,a,y,b in rows),
              "档位改变",sum(t[0]!=t[2] for t in rows),"记录数",len(rows))


if __name__ == "__main__":
    src = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("observations.json")
    data = json.loads(src.read_text(encoding="utf-8"))
    if "批次" in data:
        audit_agents(data)
    else:
        audit(data)
