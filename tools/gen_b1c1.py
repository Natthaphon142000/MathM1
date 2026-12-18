from gen_core import *
from svgkit import number_line, RED, BLUE
import core

core.chapter("เล่ม 1", "บทที่ 1 จำนวนเต็ม", "ค 1.1 ม.1/1")
T11, T12, T13, T14, T15, T16 = ("1.1 จำนวนเต็ม", "1.2 การบวกจำนวนเต็ม", "1.3 การลบจำนวนเต็ม",
                                "1.4 การคูณจำนวนเต็ม", "1.5 การหารจำนวนเต็ม", "1.6 สมบัติของการบวกและการคูณจำนวนเต็ม")


def nz(r, lo, hi):
    while True:
        v = r.randint(lo, hi)
        if v != 0:
            return v


# ------------------------------------------------ 1.1
def compare(r):
    a, b = r.sample([x for x in range(-60, 40) if x != 0], 2)
    lo, hi = min(a, b), max(a, b)
    true = f"{lo} < {hi}"
    false = [f"{hi} < {lo}", f"{lo} > {hi}", f"{lo} = {hi}" if lo != -hi else f"{-lo} < {lo}"]
    opts = distinct(true, false + [f"{-abs(lo)} > {abs(hi)}"])
    return ("ง่าย" if lo < 0 < hi else "ปานกลาง", "ข้อใดถูกต้อง", opts,
            f"บนเส้นจำนวน {lo} อยู่ทางซ้ายของ {hi} จึงมีค่าน้อยกว่า {hi} ดังนั้น {lo} < {hi}")


def order(r):
    xs = r.sample(range(-40, 30), 4)
    asc = r.random() < 0.5
    s = sorted(xs, reverse=not asc)
    corr = ", ".join(map(str, s))
    by_abs = ", ".join(map(str, sorted(xs, key=lambda v: abs(v), reverse=not asc)))
    rev = ", ".join(map(str, s[::-1]))
    sw = s[:]; sw[1], sw[2] = sw[2], sw[1]
    opts = distinct(corr, [by_abs, rev, ", ".join(map(str, sw)), ", ".join(map(str, xs))])
    word = "จากน้อยไปมาก" if asc else "จากมากไปน้อย"
    return ("ง่าย" if all(v >= -9 for v in xs) else "ปานกลาง", f"ข้อใดเรียงลำดับจำนวน{word}ได้ถูกต้อง", opts,
            f"เทียบตำแหน่งบนเส้นจำนวน จำนวนที่อยู่ทางขวามีค่ามากกว่า เรียง{word}ได้ {corr}")


def opposite(r):
    n = nz(r, -500, 500)
    opts = distinct(str(-n), [str(n), "0", f"{fr(Fr(1, n))}" if abs(n) < 50 else str(-2 * n)])
    return ("ง่าย", f"จำนวนตรงข้ามของ {n} คือข้อใด", opts,
            f"จำนวนตรงข้ามของ {n} คือจำนวนที่อยู่ห่างจาก 0 เท่ากันแต่อยู่คนละข้างของ 0 ได้แก่ {-n}")


def absval(r):
    a, b = nz(r, -30, -2), nz(r, -25, 25)
    kind = r.choice(["sum", "diff", "prod"])
    if kind == "sum":
        v = abs(a) + abs(b); expr = f"|{a}| + |{b}|"; wrong = [a + b, abs(a + b) if abs(a + b) != v else -v, -(abs(a) + abs(b))]
    elif kind == "diff":
        v = abs(a) - abs(b); expr = f"|{a}| - |{b}|"; wrong = [a - b, abs(a - b), -v if v else 1]
    else:
        v = abs(a) * abs(b); expr = f"|{a}| × |{b}|"; wrong = [a * b if a * b != v else -v, abs(a) + abs(b), -v]
    opts = distinct(str(v), map(str, wrong), lambda: str(v + r.choice([-2, -1, 1, 2, 10])))
    return ("ปานกลาง", f"{expr} มีค่าเท่าใด", opts, f"|{a}| = {abs(a)} และ |{b}| = {abs(b)} ดังนั้น {expr} = {v}")


def between(r):
    a = r.randint(-15, -1); b = r.randint(a + 3, 12)
    v = b - a - 1
    opts = distinct(f"{v} จำนวน", [f"{v + 1} จำนวน", f"{v + 2} จำนวน", f"{v - 1} จำนวน"])
    return ("ปานกลาง", f"จำนวนเต็มที่อยู่ระหว่าง {a} กับ {b} (ไม่รวม {a} และ {b}) มีทั้งหมดกี่จำนวน", opts,
            f"จำนวนเต็มตั้งแต่ {a + 1} ถึง {b - 1} มี {b - 1} - ({a + 1}) + 1 = {v} จำนวน")


def nline(r):
    lo = r.randint(-8, -4); hi = lo + 10
    a = r.randint(lo + 1, -1); b = r.randint(1, hi - 1)
    cand = [f"{-a} และ {b}", f"{a} และ {-b}", f"{a + 1} และ {b}", f"{a} และ {b - 1}", f"{b} และ {a}"]
    opts = distinct(f"{a} และ {b}", cand)
    return ("ง่าย", "จากเส้นจำนวน จุด A และจุด B แทนจำนวนใดตามลำดับ", opts,
            f"จุด A อยู่ทางซ้ายของ 0 อยู่ {-a} หน่วย จึงแทน {a} และจุด B อยู่ทางขวาของ 0 อยู่ {b} หน่วย จึงแทน {b}",
            number_line(lo, hi, [(a, "A", RED), (b, "B", BLUE)]))


CTX = [("อุณหภูมิต่ำกว่าจุดเยือกแข็ง {n} องศาเซลเซียส", "-{n} องศาเซลเซียส", "{n} องศาเซลเซียส"),
       ("ตำแหน่งที่อยู่ต่ำกว่าระดับน้ำทะเล {n} เมตร", "-{n} เมตร", "{n} เมตร"),
       ("ขาดทุน {n} บาท", "-{n} บาท", "{n} บาท"),
       ("ลิฟต์ลงไปชั้นใต้ดินชั้นที่ {n}", "-{n}", "{n}"),
       ("น้ำหนักลดลง {n} กิโลกรัม", "-{n} กิโลกรัม", "{n} กิโลกรัม"),
       ("ถอนเงินออกจากบัญชี {n} บาท", "-{n} บาท", "{n} บาท"),
       ("ย้อนเวลากลับไป {n} ปี", "-{n} ปี", "{n} ปี")]


def context(r):
    t, c, w = r.choice(CTX)
    n = r.randint(2, 900)
    opts = distinct(c.format(n=n), [w.format(n=n), c.format(n=n + 10), w.format(n=-n) if "-" not in w else "0"],
                    lambda: c.format(n=r.randint(2, 900)))
    return ("ง่าย", f"\"{t.format(n=n)}\" เขียนแทนด้วยจำนวนเต็มได้ตามข้อใด", opts,
            "ปริมาณที่ลดลง ต่ำกว่าจุดอ้างอิง หรือมีทิศทางตรงข้ามกับทิศทางบวก แทนด้วยจำนวนเต็มลบ")


# ------------------------------------------------ 1.2 / 1.3
def add2(r):
    a, b = nz(r, -99, 99), nz(r, -99, 99)
    if a > 0 and b > 0:
        a = -a
    v = a + b
    opts = distinct(str(v), [str(-v), str(abs(a) + abs(b)) if v != abs(a) + abs(b) else str(-(abs(a) + abs(b))), str(a - b)],
                    lambda: str(v + r.choice([-10, -2, 2, 10])))
    if a < 0 and b < 0:
        e = f"ทั้งสองจำนวนเป็นลบ นำค่าสัมบูรณ์มาบวกกัน {abs(a)} + {abs(b)} = {abs(a) + abs(b)} แล้วตอบเป็นลบ ได้ {v}"
    else:
        big, small = (a, b) if abs(a) >= abs(b) else (b, a)
        e = f"จำนวนบวกบวกกับจำนวนลบ นำค่าสัมบูรณ์ลบกัน {abs(big)} - {abs(small)} = {abs(v)} แล้วใช้เครื่องหมายของ {big} ได้ {v}"
    return ("ง่าย", f"{p(a)} + {p(b)} มีค่าเท่าใด", opts, e)


def add3(r):
    a, b, c = nz(r, -80, 80), nz(r, -80, 80), nz(r, -80, 80)
    v = a + b + c
    opts = distinct(str(v), [str(-v), str(a + b - c), str(a - b + c), str(abs(a) + abs(b) + abs(c))], lambda: str(v + r.choice([-4, 4, 10])))
    return ("ปานกลาง", f"{p(a)} + {p(b)} + {p(c)} มีค่าเท่าใด", opts, f"{p(a)} + {p(b)} = {a + b} แล้ว {p(a + b)} + {p(c)} = {v}")


def sub2(r):
    a, b = nz(r, -99, 99), nz(r, -99, 99)
    v = a - b
    opts = distinct(str(v), [str(a + b), str(-v), str(b - a - 2 * b) if b - a - 2 * b != v else str(v + 2)], lambda: str(v + r.choice([-10, -1, 1, 10])))
    return ("ง่าย" if b > 0 else "ปานกลาง", f"{p(a)} - {p(b)} มีค่าเท่าใด", opts,
            f"ตัวตั้ง - ตัวลบ = ตัวตั้ง + จำนวนตรงข้ามของตัวลบ {p(a)} - {p(b)} = {p(a)} + {p(-b)} = {v}")


def mixed3(r):
    a, b, c = nz(r, -50, 50), nz(r, -50, 50), nz(r, -50, 50)
    v = a - b + c
    opts = distinct(str(v), [str(a + b + c), str(a - b - c), str(-v), str(a + b - c)], lambda: str(v + r.choice([-2, 2])))
    return ("ปานกลาง", f"{p(a)} - {p(b)} + {p(c)} มีค่าเท่าใด", opts,
            f"คำนวณจากซ้ายไปขวา {p(a)} - {p(b)} = {a - b} แล้ว {p(a - b)} + {p(c)} = {v}")


def missing(r):
    a, v = nz(r, -40, 40), nz(r, -40, 40)
    op = r.choice(["+", "-"])
    x = v - a if op == "+" else a - v
    q = f"จำนวนใดแทนใน □ แล้วทำให้ {p(a)} {op} □ = {v} เป็นจริง"
    opts = distinct(str(x), [str(-x), str(v + a), str(a - v) if op == "+" else str(v - a)], lambda: str(x + r.choice([-2, 2])))
    return ("ปานกลาง", q, opts, f"แทน □ ด้วย {x} จะได้ {p(a)} {op} {p(x)} = {v} เป็นจริง")


TEMPW = ["ยอดดอย", "ห้องเย็น", "เมืองแห่งหนึ่งในประเทศแคนาดา", "ตู้แช่แข็ง", "ขั้วโลกเหนือ", "สถานีวิจัยในทวีปแอนตาร์กติกา"]


def tempword(r):
    a = r.randint(-25, 5); d = r.randint(3, 30)
    up = r.random() < 0.5
    v = a + d if up else a - d
    place = r.choice(TEMPW)
    q = f"อุณหภูมิที่{place}ตอนเช้าเป็น {a} องศาเซลเซียส ต่อมาอุณหภูมิ{'สูงขึ้น' if up else 'ลดลง'} {d} องศาเซลเซียส อุณหภูมิขณะนั้นเป็นเท่าใด"
    opts = distinct(f"{v} องศาเซลเซียส", [f"{a - d if up else a + d} องศาเซลเซียส", f"{-v} องศาเซลเซียส", f"{abs(a) + d} องศาเซลเซียส"],
                    lambda: f"{v + r.choice([-2, 2])} องศาเซลเซียส")
    return ("ปานกลาง", q, opts, f"{p(a)} {'+' if up else '-'} {d} = {v} อุณหภูมิขณะนั้นคือ {v} องศาเซลเซียส")


def tempdiff(r):
    a = r.randint(-30, -1); b = r.randint(-5, 40)
    if b <= a:
        return None
    v = b - a
    pa, pb = r.sample(["กรุงมอสโก", "กรุงออตตาวา", "เมืองฮาร์บิน", "กรุงโซล", "กรุงเทพฯ", "จังหวัดบึงกาฬ", "กรุงโตเกียว", "เมืองซัปโปโร"], 2)
    q = f"อุณหภูมิที่{pa}เป็น {a} องศาเซลเซียส และที่{pb}เป็น {b} องศาเซลเซียส อุณหภูมิทั้งสองแห่งต่างกันกี่องศาเซลเซียส"
    opts = distinct(f"{v} องศาเซลเซียส", [f"{b + a} องศาเซลเซียส", f"{-v} องศาเซลเซียส", f"{abs(b + a) + 1} องศาเซลเซียส"],
                    lambda: f"{v + r.choice([-2, 2])} องศาเซลเซียส")
    return ("ปานกลาง", q, opts, f"ผลต่าง = {b} - {p(a)} = {b} + {-a} = {v} องศาเซลเซียส")


def elev(r):
    h = r.randint(120, 3500); d = r.randint(40, 900)
    v = h + d
    q = f"ยอดเขาสูงจากระดับน้ำทะเล {num(h)} เมตร และเรือดำน้ำอยู่ต่ำกว่าระดับน้ำทะเล {d} เมตร ทั้งสองตำแหน่งสูงต่างกันกี่เมตร"
    opts = distinct(f"{num(v)} เมตร", [f"{num(h - d)} เมตร", f"{num(-v)} เมตร", f"{num(d - h)} เมตร"])
    return ("ปานกลาง", q, opts, f"{num(h)} - ({-d}) = {num(h)} + {d} = {num(v)} เมตร")


def money(r):
    s = r.randint(50, 400) // 10 * 10; dep = r.randint(10, 60) * 10; w1 = r.randint(10, 80) * 10
    v = s + dep - w1
    if v < 0 or dep == w1:
        return None
    q = f"บัญชีของนิดมีเงิน {s} บาท ฝากเพิ่ม {dep} บาท แล้วถอนออก {w1} บาท ถ้าให้เงินที่ฝากเป็นจำนวนบวกและเงินที่ถอนเป็นจำนวนลบ เงินในบัญชีเปลี่ยนไปจากเดิมเท่าใด"
    ch = dep - w1
    opts = distinct(f"{ch} บาท", [f"{-ch} บาท", f"{v} บาท", f"{dep + w1} บาท"])
    return ("ยาก", q, opts, f"การเปลี่ยนแปลง = {dep} + ({-w1}) = {ch} บาท (เงินคงเหลือ {v} บาท)")


# ------------------------------------------------ 1.4 / 1.5
def mul2(r):
    a, b = nz(r, -15, 15), nz(r, -15, 15)
    if a > 0 and b > 0:
        b = -b
    v = a * b
    opts = distinct(str(v), [str(-v), str(a + b), str(a - b) if a - b != v else str(v + 1)], lambda: str(v + r.choice([-a, a, 10])))
    sign = "จำนวนที่มีเครื่องหมายเหมือนกันคูณกันได้จำนวนบวก" if (a < 0) == (b < 0) else "จำนวนบวกคูณกับจำนวนลบได้จำนวนลบ"
    return ("ง่าย", f"{p(a)} × {p(b)} มีค่าเท่าใด", opts, f"{abs(a)} × {abs(b)} = {abs(v)} และ{sign} จึงได้ {v}")


def mul3(r):
    xs = [nz(r, -9, 9) for _ in range(r.choice([3, 4]))]
    v = 1
    for x in xs:
        v *= x
    neg = sum(1 for x in xs if x < 0)
    opts = distinct(str(v), [str(-v), str(sum(xs)), str(abs(v) + 1)], lambda: str(v * r.choice([2, -2])))
    return ("ปานกลาง", " × ".join(map(p, xs)) + " มีค่าเท่าใด", opts,
            f"มีจำนวนลบ {neg} จำนวน ({'จำนวนคู่ ผลคูณเป็นบวก' if neg % 2 == 0 else 'จำนวนคี่ ผลคูณเป็นลบ'}) ค่าสัมบูรณ์ของผลคูณคือ {abs(v)} จึงได้ {v}")


def div2(r):
    b = nz(r, -15, 15); q_ = nz(r, -15, 15)
    a = b * q_
    opts = distinct(str(q_), [str(-q_), str(a - b), str(a * b) if abs(a * b) < 5000 else str(q_ + 1)], lambda: str(q_ + r.choice([-1, 1, 2])))
    return ("ง่าย", f"{p(a)} ÷ {p(b)} มีค่าเท่าใด", opts,
            f"{abs(a)} ÷ {abs(b)} = {abs(q_)} และ{'เครื่องหมายเหมือนกัน ผลหารเป็นบวก' if (a < 0) == (b < 0) else 'เครื่องหมายต่างกัน ผลหารเป็นลบ'} จึงได้ {q_}")


def mixops(r):
    a, b, c = nz(r, -12, 12), nz(r, -9, 9), nz(r, -9, 9)
    form = r.choice([0, 1, 2])
    if form == 0:
        e, v = f"{p(a)} × {p(b)} + {p(c)}", a * b + c; wrong = [a * (b + c), a * b - c, -(a * b) + c]
        ex = f"คูณก่อนบวก {p(a)} × {p(b)} = {a * b} แล้ว {p(a * b)} + {p(c)} = {v}"
    elif form == 1:
        e, v = f"{p(a)} - {p(b)} × {p(c)}", a - b * c; wrong = [(a - b) * c, a + b * c, -(a - b * c)]
        ex = f"คูณก่อนลบ {p(b)} × {p(c)} = {b * c} แล้ว {p(a)} - {p(b * c)} = {v}"
    else:
        a = b * c * r.choice([1, 2, -1, -2]) if b * c else a
        if b * c == 0:
            return None
        e, v = f"{p(a)} ÷ {p(b * c)} × {p(c)}", Fr(a, b * c) * c
        if v.denominator != 1:
            return None
        v = int(v); wrong = [Fr(a, b * c * c), -v, v + c]
        ex = f"คำนวณจากซ้ายไปขวา {p(a)} ÷ {p(b * c)} = {a // (b * c)} แล้วคูณด้วย {p(c)} ได้ {v}"
    opts = distinct(str(v), [n_(w) for w in wrong], lambda: str(v + r.choice([-3, 3])))
    return ("ปานกลาง" if form < 2 else "ยาก", f"{e} มีค่าเท่าใด", opts, ex)


def rate(r):
    rt = r.randint(2, 9); t = r.randint(3, 15)
    ctx = r.choice([("นักดำน้ำดำลงจากผิวน้ำด้วยอัตรา {rt} เมตรต่อนาที (แทนด้วย -{rt}) เป็นเวลา {t} นาที ตำแหน่งของนักดำน้ำเทียบกับผิวน้ำเป็นเท่าใด", "เมตร"),
                    ("อุณหภูมิในห้องแช่แข็งลดลงชั่วโมงละ {rt} องศาเซลเซียส (แทนด้วย -{rt}) เป็นเวลา {t} ชั่วโมง อุณหภูมิเปลี่ยนไปเท่าใด", "องศาเซลเซียส"),
                    ("ระดับน้ำในเขื่อนลดลงวันละ {rt} เซนติเมตร (แทนด้วย -{rt}) เป็นเวลา {t} วัน ระดับน้ำเปลี่ยนไปเท่าใด", "เซนติเมตร")])
    v = -rt * t
    opts = distinct(f"{v} {ctx[1]}", [f"{-v} {ctx[1]}", f"{-(rt + t)} {ctx[1]}", f"{t - rt} {ctx[1]}"])
    return ("ปานกลาง", ctx[0].format(rt=rt, t=t), opts, f"({-rt}) × {t} = {v} {ctx[1]}")


def avgchange(r):
    n = r.choice([3, 4, 5, 6]); per = nz(r, -12, -2)
    tot = per * n
    q = f"ในเวลา {n} ชั่วโมง อุณหภูมิเปลี่ยนแปลงรวม {tot} องศาเซลเซียส ถ้าเปลี่ยนแปลงในอัตราคงที่ อุณหภูมิเปลี่ยนแปลงชั่วโมงละเท่าใด"
    opts = distinct(f"{per} องศาเซลเซียส", [f"{-per} องศาเซลเซียส", f"{tot + n} องศาเซลเซียส", f"{tot * n} องศาเซลเซียส"])
    return ("ปานกลาง", q, opts, f"({tot}) ÷ {n} = {per} องศาเซลเซียสต่อชั่วโมง")


def signrule(r):
    k = r.choice([0, 1, 2, 3])
    if k == 0:
        q = "ถ้า a < 0 และ b < 0 ข้อใดเป็นจำนวนบวกเสมอ"; c = "a × b"; w = ["a + b", "a - b", "-(a × b)"]
        e = "จำนวนลบคูณจำนวนลบได้จำนวนบวกเสมอ ส่วน a + b เป็นลบ และ a - b อาจเป็นบวก ลบ หรือศูนย์"
    elif k == 1:
        q = "ถ้า a > 0 และ b < 0 ข้อใดเป็นจำนวนลบเสมอ"; c = "a × b"; w = ["a - b", "a + b", "(-a) × b"]
        e = "จำนวนบวกคูณจำนวนลบได้จำนวนลบเสมอ ส่วน a - b เป็นบวกเสมอ และ a + b ขึ้นกับค่าสัมบูรณ์"
    elif k == 2:
        q = "ถ้า a < 0 และ b > 0 ข้อใดเป็นจำนวนบวกเสมอ"; c = "b - a"; w = ["a - b", "a × b", "a ÷ b"]
        e = "b - a = b + (-a) ซึ่งเป็นผลบวกของจำนวนบวกสองจำนวน จึงเป็นบวกเสมอ"
    else:
        q = "ถ้า a ÷ b เป็นจำนวนลบ และ a > 0 ข้อใดถูกต้อง"; c = "b เป็นจำนวนลบ"; w = ["b เป็นจำนวนบวก", "b เท่ากับ 0", "a น้อยกว่า b"]
        e = "ผลหารเป็นลบเมื่อตัวตั้งและตัวหารมีเครื่องหมายต่างกัน เมื่อ a เป็นบวก b จึงเป็นลบ (b เป็น 0 ไม่ได้)"
    return ("ยาก", q, [c] + w, e)


# ------------------------------------------------ 1.6
PROPS = [
    ("{a} + {b} = {b} + {a}", "สมบัติการสลับที่สำหรับการบวก"),
    ("{a} × {b} = {b} × {a}", "สมบัติการสลับที่สำหรับการคูณ"),
    ("[{a} + {b}] + {c} = {a} + [{b} + {c}]", "สมบัติการเปลี่ยนหมู่สำหรับการบวก"),
    ("[{a} × {b}] × {c} = {a} × [{b} × {c}]", "สมบัติการเปลี่ยนหมู่สำหรับการคูณ"),
    ("{a} × ({b} + {c}) = [{a} × {b}] + [{a} × {c}]", "สมบัติการแจกแจง"),
    ("{a} + 0 = {a}", "สมบัติของศูนย์ (เอกลักษณ์การบวก)"),
    ("{a} × 1 = {a}", "สมบัติของหนึ่ง (เอกลักษณ์การคูณ)"),
]
ALLP = ["สมบัติการสลับที่สำหรับการบวก", "สมบัติการสลับที่สำหรับการคูณ", "สมบัติการเปลี่ยนหมู่สำหรับการบวก",
        "สมบัติการเปลี่ยนหมู่สำหรับการคูณ", "สมบัติการแจกแจง"]


def prop(r):
    f_, name = r.choice(PROPS)
    a, b, c = (p(x) for x in r.sample([x for x in range(-30, 31) if x], 3))
    eq = f_.format(a=a, b=b, c=c)
    opts = distinct(name, r.sample(ALLP, 5))
    return ("ง่าย" if "สลับ" in name or "ศูนย์" in name or "หนึ่ง" in name else "ปานกลาง", f"{eq} แสดงสมบัติใด", opts,
            f"ประโยค {eq} เป็นไปตาม{name}")


def distrib(r):
    a = nz(r, -60, 60); k = r.choice([99, 101, 98, 102, 999, 1001])
    m = 100 if k in (98, 99, 101, 102) else 1000
    d = k - m
    v = a * k
    q = f"ใช้สมบัติการแจกแจงหาค่าของ {p(a)} × {num(k)} ได้เท่าใด"
    opts = distinct(n_(v), [n_(-v), n_(a * m), n_(a * m - d), n_(v + a)])
    return ("ปานกลาง", q, opts, f"{p(a)} × {num(k)} = {p(a)} × ({num(m)} {'+' if d > 0 else '-'} {abs(d)}) = {n_(a * m)} {'+' if a * d >= 0 else '-'} {abs(a * d)} = {n_(v)}")


def distrib2(r):
    a = nz(r, -40, 40); b = r.randint(11, 89); c = 100 - b if r.random() < 0.6 else 1000 - b
    v = a * (b + c)
    q = f"{p(a)} × {b} + {p(a)} × {num(c)} มีค่าเท่าใด"
    opts = distinct(n_(v), [n_(-v), n_(a * b + c), n_(a + b + c)])
    return ("ปานกลาง", q, opts, f"ใช้สมบัติการแจกแจง {p(a)} × ({b} + {num(c)}) = {p(a)} × {num(b + c)} = {n_(v)}")


def smart(r):
    a = r.choice([25, 125, 50, 4, 8, 20]); pair = {25: 4, 125: 8, 50: 2, 4: 25, 8: 125, 20: 5}[a]
    m = nz(r, -30, 30); s = r.choice([-1, 1])
    v = s * a * m * pair
    q = f"ค่าของ {p(s * a)} × {p(m)} × {pair} เท่ากับข้อใด"
    opts = distinct(n_(v), [n_(-v), n_(s * a * pair + m), n_(v // 10 if v % 10 == 0 else v + 1)])
    return ("ปานกลาง", q, opts, f"ใช้สมบัติการสลับที่และการเปลี่ยนหมู่ [{p(s * a)} × {pair}] × {p(m)} = {n_(s * a * pair)} × {p(m)} = {n_(v)}")


def notprop(r):
    k = r.choice([0, 1, 2])
    q = "ข้อใดไม่เป็นจริงสำหรับจำนวนเต็มทุกจำนวน a และ b (b ≠ 0)"
    c = ["a - b = b - a", "a ÷ b = b ÷ a", "(a - b) - c = a - (b - c)"][k]
    return ("ยาก", q if k < 2 else "ข้อใดไม่เป็นจริงสำหรับจำนวนเต็มทุกจำนวน a, b และ c", [c, "a + b = b + a", "a × b = b × a", "a × (b + c) = a × b + a × c"],
            "การลบและการหารไม่มีสมบัติการสลับที่และการเปลี่ยนหมู่ เช่น 5 - 2 ≠ 2 - 5 ส่วนข้ออื่นเป็นสมบัติที่เป็นจริงเสมอ")


run([(T11, None, 3, compare), (T11, None, 3, order), (T11, None, 2, opposite), (T11, None, 3, absval), (T11, None, 2, between),
     (T11, None, 3, nline), (T11, None, 3, context),
     (T12, None, 5, add2), (T12, None, 4, add3), (T12, None, 3, tempword), (T12, None, 2, money),
     (T13, None, 5, sub2), (T13, None, 4, mixed3), (T13, None, 3, missing), (T13, None, 3, tempdiff), (T13, None, 3, elev),
     (T14, None, 5, mul2), (T14, None, 4, mul3), (T14, None, 3, rate), (T14, None, 3, mixops), (T14, None, 2, signrule),
     (T15, None, 5, div2), (T15, None, 3, avgchange),
     (T16, None, 5, prop), (T16, None, 3, distrib), (T16, None, 3, distrib2), (T16, None, 3, smart), (T16, None, 1, notprop)],
    107, seed=11)
