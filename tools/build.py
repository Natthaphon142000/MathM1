import json, importlib, os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "data", "m1_items.json")
from collections import Counter
import core
import gen_core

MODS = ["ch_b1c1", "ch_b1c2", "ch_b1c3", "ch_b1c4", "ch_b1c5", "ch_b2c1", "ch_b2c2", "ch_b2c3", "ch_b2c3x", "ch_b2c4", "ch_extra"]
GENS = ["gen_b1c1", "gen_b1c2", "gen_b1c3", "gen_b1c4", "gen_b1c5", "gen_b2c1", "gen_b2c2", "gen_b2c3", "gen_b2c4"]
key = lambda it: (it["book"], it["chapter"], it["topic"].split(" ")[0])


def rec(i, it):
    typ, txt = core.INDICATORS[it["indicatorCode"]]
    term = "ภาคเรียนที่ 1" if it["book"] == "เล่ม 1" else "ภาคเรียนที่ 2"
    return {"id": f"MA-M1-{i:04d}" if i > 999 else f"MA-M1-{i:03d}", "subject": "คณิตศาสตร์", "grade": "ม.1", "indicatorCode": it["indicatorCode"],
            "indicatorText": txt, "indicatorType": typ, "term": term, "book": it["book"], "chapter": it["chapter"],
            "topic": it["topic"], "difficulty": it["difficulty"], "question": it["question"], "svg": it["svg"],
            "options": it["options"], "answer": it["answer"], "explanation": it["explanation"]}


# 1) ข้อสอบชุดแรก (เขียนเอง) — คงรหัส MA-M1-001 ถึง 329 ไว้เหมือนเดิม
for m in MODS:
    importlib.import_module(m)
hand = core.finalize()
hand.sort(key=key)
out = [rec(i, it) for i, it in enumerate(hand, 1)]
for it in hand:
    gen_core.SEEN.add(it["question"] + "|" + it["options"][it["answer"]] + "|" + it["svg"][-400:])

# 2) ข้อสอบชุดเพิ่มเติม (สร้างจากแม่แบบ คำนวณเฉลยด้วยโปรแกรม) — รหัส MA-M1-330 เป็นต้นไป
core.ITEMS.clear()
for m in GENS:
    importlib.import_module(m)
extra = core.finalize(seed=2570)
extra.sort(key=key)
out += [rec(len(out) + i, it) for i, it in enumerate(extra, 1)]


def balanced(s):
    d = 0
    for ch in s:
        if ch == "{":
            d += 1
        elif ch == "}":
            d -= 1
        if d < 0:
            return False
    return d == 0


bad = [(r["id"], f) for r in out for f in [r["question"], r["explanation"], *r["options"]] if not balanced(f)]
assert not bad, bad[:5]
assert len({r["id"] for r in out}) == len(out)
for r in out:
    assert len(r["options"]) == 4 and len(set(r["options"])) == 4 and 0 <= r["answer"] < 4, r["id"]
json.dump(out, open(OUT, "w", encoding="utf-8"), ensure_ascii=False)
print("total", len(out))
for k, v in sorted(Counter((r["book"], r["chapter"]) for r in out).items()):
    print(" ", k[0], k[1], v)
print(Counter(r["indicatorCode"] for r in out))
print(Counter(r["difficulty"] for r in out))
print(Counter(r["answer"] for r in out))
print("svg", sum(1 for r in out if r["svg"]))
