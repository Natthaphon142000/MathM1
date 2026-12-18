from gen_core import *
import core

core.chapter("เล่ม 2", "บทที่ 1 สมการเชิงเส้นตัวแปรเดียว", "ค 1.3 ม.1/1")
T1, T2, T3, T4 = ("1.1 การเตรียมความพร้อมก่อนรู้จักสมการ", "1.2 สมการและคำตอบของสมการ", "1.3 การแก้สมการเชิงเส้นตัวแปรเดียว",
                  "1.4 โจทย์ปัญหาเกี่ยวกับสมการเชิงเส้นตัวแปรเดียว")
VARS = ["x", "y", "a", "m", "n", "k", "p"]


def nz(r, lo, hi):
    while True:
        v = r.randint(lo, hi)
        if v:
            return v


def lin(a, b, v):
    """format a*v + b"""
    if a == 1:
        s = v
    elif a == -1:
        s = f"-{v}"
    else:
        s = f"{a}{v}"
    if b > 0:
        s += f" + {b}"
    elif b < 0:
        s += f" - {-b}"
    return s


def tm(a, x):
    return f"({x})" if a == 1 else f"-({x})" if a == -1 else f"{a}({x})"


def ans_opts(x, r, extra=()):
    return distinct(n_(x), [n_(w) for w in extra] + [n_(-x)], lambda: n_(x + r.choice([-3, -2, -1, 1, 2, 3])))


# ---------- 1.1
PHR = [("ผลบวกของ{k}เท่าของจำนวนจำนวนหนึ่งกับ {b}", lambda k, b, v: f"{k}{v} + {b}", lambda k, b, v: [f"{k}({v} + {b})", f"{b}{v} + {k}", f"{k} + {v} + {b}"]),
       ("{k}เท่าของผลบวกของจำนวนจำนวนหนึ่งกับ {b}", lambda k, b, v: f"{k}({v} + {b})", lambda k, b, v: [f"{k}{v} + {b}", f"{v} + {k}{b}", f"{k} + ({v} + {b})"]),
       ("ผลต่างของ{k}เท่าของจำนวนจำนวนหนึ่งกับ {b}", lambda k, b, v: f"{k}{v} - {b}", lambda k, b, v: [f"{k}({v} - {b})", f"{b} - {k}{v}", f"{k}{v} + {b}"]),
       ("จำนวนจำนวนหนึ่งหารด้วย {k} แล้วบวกด้วย {b}", lambda k, b, v: f"{{{v}/{k}}} + {b}", lambda k, b, v: [f"{{{v} + {b}/{k}}}", f"{k}{v} + {b}", f"{{{k}/{v}}} + {b}"]),
       ("{b} น้อยกว่า{k}เท่าของจำนวนจำนวนหนึ่ง", lambda k, b, v: f"{k}{v} - {b}", lambda k, b, v: [f"{b} - {k}{v}", f"{k}({v} - {b})", f"{k}{v} + {b}"])]
KN = {2: "สอง", 3: "สาม", 4: "สี่", 5: "ห้า", 6: "หก"}


def phrase(r):
    i = r.randrange(len(PHR)); t, c, w = PHR[i]
    k = r.choice(list(KN)); b = r.randint(2, 15); v = r.choice(VARS)
    txt = t.format(k=KN[k] if "{k}เท่า" in t else k, b=b)
    opts = distinct(c(k, b, v), w(k, b, v))
    return ("ง่าย" if i in (0, 2) else "ปานกลาง", f"\"{txt}\" เขียนเป็นนิพจน์ได้ตามข้อใด (ให้ {v} แทนจำนวนนั้น)", opts,
            f"เขียนตามลำดับการดำเนินการในข้อความ ได้ {c(k, b, v)}")


def evalexpr(r):
    v = r.choice(VARS); a, b = nz(r, -9, 9), nz(r, -20, 20); x = nz(r, -8, 8)
    val = a * x + b
    e = lin(a, b, v)
    opts = ans_opts(val, r, [a + x + b, a * x - b, -a * x + b])
    return ("ง่าย" if x > 0 else "ปานกลาง", f"ถ้า {v} = {x} แล้ว {e} มีค่าเท่าใด", opts, f"แทน {v} = {x} ได้ {tm(a, x)} {'+' if b > 0 else '-'} {abs(b)} = {val}")


def costexpr(r):
    it = r.choice([("สมุด", "เล่ม"), ("ดินสอ", "แท่ง"), ("ขนม", "ชิ้น"), ("น้ำผลไม้", "กล่อง")])
    n1, p2, n2 = r.randint(2, 9), r.randint(5, 30), r.randint(2, 6)
    v = r.choice(["x", "y", "m"])
    c = f"{n1}{v} + {n2 * p2}"
    opts = distinct(c, [f"{n1}{v} + {p2}", f"{n1 + n2}{v} + {p2}", f"{n1}({v} + {p2})", f"{n2}{v} + {n1 * p2}"])
    return ("ปานกลาง", f"{it[0]}ราคา{it[1]}ละ {v} บาท และปากกาด้ามละ {p2} บาท ซื้อ{it[0]} {n1} {it[1]} และปากกา {n2} ด้าม ต้องจ่ายเงินกี่บาท",
            opts, f"ค่า{it[0]} {n1} × {v} = {n1}{v} บาท ค่าปากกา {n2} × {p2} = {n2 * p2} บาท รวม {c} บาท")


# ---------- 1.2
def is_solution(r):
    v = r.choice(VARS); a = nz(r, -7, 7); x = nz(r, -9, 9); b = nz(r, -15, 15); c = a * x + b
    wrong = [x + 1, -x, x - 2, x + 3]
    opts = distinct(n_(x), [n_(w) for w in wrong])
    return ("ง่าย", f"จำนวนใดเป็นคำตอบของสมการ {lin(a, b, v)} = {c}", opts, f"แทน {v} = {x} ได้ {tm(a, x)} {'+' if b > 0 else '-'} {abs(b)} = {c} สมการเป็นจริง")


def which_linear(r):
    v = r.choice(["x", "y", "a"])
    a, b, c = r.randint(2, 9), r.randint(1, 15), r.randint(1, 40)
    good = f"{a}{v} - {b} = {c}"
    bads = [f"{v}^{{2}} + {b} = {c}", f"{a}{v} + {b}z = {c}", f"{a}{v} + {b}", f"{{{a}/{v}}} = {c}", f"{v}^{{2}} = {a}{v}"]
    opts = distinct(good, r.sample(bads, 5))
    return ("ง่าย", "ข้อใดเป็นสมการเชิงเส้นตัวแปรเดียว", opts,
            "สมการเชิงเส้นตัวแปรเดียวต้องมีเครื่องหมาย = มีตัวแปรเดียว และเลขชี้กำลังของตัวแปรเป็น 1 (ตัวแปรไม่อยู่ในตัวส่วน)")


def sol_type(r):
    v = r.choice(["x", "y"]); a, b = r.randint(2, 6), r.randint(1, 9)
    k = r.choice([0, 1, 2])
    if k == 0:
        q = f"สมการ {a}({v} + {b}) = {a}{v} + {a * b} มีคำตอบอย่างไร"; c = "ทุกจำนวนเป็นคำตอบ"; e = f"ใช้สมบัติการแจกแจงได้ {a}{v} + {a * b} = {a}{v} + {a * b} เป็นจริงทุกค่าของ {v}"
    elif k == 1:
        d = b + r.randint(1, 6)
        q = f"สมการ {v} + {b} = {v} + {d} มีคำตอบอย่างไร"; c = "ไม่มีจำนวนใดเป็นคำตอบ"; e = f"ไม่ว่า {v} เป็นจำนวนใด {v} + {b} ไม่เท่ากับ {v} + {d} สมการจึงไม่มีคำตอบ"
    else:
        x = r.randint(1, 9)
        q = f"สมการ {a}{v} = {a * x} มีคำตอบอย่างไร"; c = f"มีคำตอบเดียวคือ {x}"; e = f"{v} = {a * x} ÷ {a} = {x} เป็นคำตอบเดียว"
    opts = [c] + [o for o in ["ทุกจำนวนเป็นคำตอบ", "ไม่มีจำนวนใดเป็นคำตอบ", f"มีคำตอบเดียวคือ {a}", f"มีคำตอบเดียวคือ 0"] if o != c][:3]
    return ("ปานกลาง", q, opts, e)


def sent2eq(r):
    v = r.choice(VARS); k = r.randint(2, 7); b = r.randint(2, 20); c = r.randint(20, 90)
    t = r.choice([0, 1, 2])
    if t == 0:
        txt = f"{k} เท่าของจำนวนจำนวนหนึ่งลบด้วย {b} ได้ผลลัพธ์เป็น {c}"; good = f"{k}{v} - {b} = {c}"; bad = [f"{k}({v} - {b}) = {c}", f"{b} - {k}{v} = {c}", f"{k}{v} = {c} - {b}"]
    elif t == 1:
        txt = f"จำนวนจำนวนหนึ่งบวกด้วย {b} แล้วคูณด้วย {k} ได้ {c}"; good = f"{k}({v} + {b}) = {c}"; bad = [f"{k}{v} + {b} = {c}", f"{v} + {k}{b} = {c}", f"{k}{v} = {c} + {b}"]
    else:
        txt = f"ครึ่งหนึ่งของจำนวนจำนวนหนึ่งมากกว่า {b} อยู่ {k}"; good = f"{{{v}/2}} - {b} = {k}"; bad = [f"{{{v}/2}} + {b} = {k}", f"2{v} - {b} = {k}", f"{{{v} - {b}/2}} = {k}"]
    return ("ปานกลาง", f"\"{txt}\" เขียนเป็นสมการได้ตามข้อใด (ให้ {v} แทนจำนวนนั้น)", [good] + bad, f"แปลข้อความตามลำดับ ได้ {good}")


# ---------- 1.3
def solve1(r):
    v = r.choice(VARS); x = nz(r, -15, 15)
    t = r.choice(["add", "mul", "div"])
    if t == "add":
        b = nz(r, -30, 30); c = x + b
        q = f"{v} {'+' if b > 0 else '-'} {abs(b)} = {c}"; e = f"นำ {abs(b)} {'ลบ' if b > 0 else 'บวก'}ทั้งสองข้างของสมการ ได้ {v} = {c} {'-' if b > 0 else '+'} {abs(b)} = {x}"
        extra = [c + b, b - c]
    elif t == "mul":
        a = nz(r, -12, 12)
        if abs(a) == 1:
            return None
        c = a * x; q = f"{a}{v} = {c}"; e = f"นำ {fr(Fr(1, a))} คูณทั้งสองข้าง ได้ {v} = {c} ÷ {p(a)} = {x}"; extra = [c * a if abs(c * a) < 1000 else c + a, c - a]
    else:
        a = r.randint(2, 9); c = x; x = c * a
        q = f"{{{v}/{a}}} = {c}"; e = f"นำ {a} คูณทั้งสองข้าง ได้ {v} = {c} × {a} = {x}"; extra = [Fr(c, a), c + a]
    return ("ง่าย", f"คำตอบของสมการ {q} คือข้อใด", ans_opts(x, r, extra), e)


def solve2(r):
    v = r.choice(VARS); x = nz(r, -12, 12); a = nz(r, -9, 9); b = nz(r, -25, 25)
    if abs(a) == 1:
        return None
    c = a * x + b
    return ("ปานกลาง", f"คำตอบของสมการ {lin(a, b, v)} = {c} คือข้อใด", ans_opts(x, r, [Fr(c + b, a), Fr(c, a) - b]),
            f"{lin(a, b, v)} = {c} → {a}{v} = {c} {'-' if b > 0 else '+'} {abs(b)} = {c - b} → {v} = {c - b} ÷ {p(a)} = {x}")


def solve3(r):
    v = r.choice(VARS); x = nz(r, -10, 10); a, c = r.sample([k for k in range(-9, 10) if k not in (0,)], 2)
    b = nz(r, -20, 20); d = (a - c) * x + b
    if a == c:
        return None
    return ("ปานกลาง", f"คำตอบของสมการ {lin(a, b, v)} = {lin(c, d, v)} คือข้อใด", ans_opts(x, r, [Fr(d - b, a + c) if a + c else x + 5, Fr(d + b, a - c)]),
            f"ใช้สมบัติการเท่ากันจัดพจน์ที่มีตัวแปรไว้ข้างเดียวกัน {lin(a - c, 0, v)} = {d} - {p(b)} = {d - b} ดังนั้น {v} = {d - b} ÷ {p(a - c)} = {x}")


def solve_par(r):
    v = r.choice(VARS); x = nz(r, -10, 10); a = r.choice([2, 3, 4, 5, -2, -3]); b = nz(r, -9, 9); k = r.choice([0, 1])
    if k == 0:
        c = a * (x + b)
        q = f"{a}({v} {'+' if b > 0 else '-'} {abs(b)}) = {c}"
        e = f"ใช้สมบัติการแจกแจง {a}{v} {'+' if a * b > 0 else '-'} {abs(a * b)} = {c} → {a}{v} = {c - a * b} → {v} = {x}"
        extra = [Fr(c, a) + b, Fr(c - b, a)]
    else:
        m = r.randint(2, 6); d = nz(r, -20, 20); c = a * (x + b) - m * x
        rhs = lin(-m, d, v) if False else None
        # a(v + b) = m v + e  -> choose e
        e_ = a * (x + b) - m * x
        if a == m:
            return None
        q = f"{a}({v} {'+' if b > 0 else '-'} {abs(b)}) = {m}{v} {'+' if e_ >= 0 else '-'} {abs(e_)}"
        e = f"{a}{v} {'+' if a * b > 0 else '-'} {abs(a * b)} = {m}{v} {'+' if e_ >= 0 else '-'} {abs(e_)} → {a - m}{v} = {e_ - a * b} → {v} = {x}"
        extra = [Fr(e_ - b, a - m), Fr(e_ + a * b, a - m)]
    return ("ปานกลาง" if k == 0 else "ยาก", f"คำตอบของสมการ {q} คือข้อใด", ans_opts(x, r, extra), e)


def solve_frac(r):
    v = r.choice(VARS); d1, d2 = r.sample([2, 3, 4, 5, 6], 2); x = d1 * d2 * nz(r, -3, 3)
    c = Fr(x, d1) + Fr(x, d2)
    if c.denominator != 1:
        return None
    q = f"{{{v}/{d1}}} + {{{v}/{d2}}} = {int(c)}"
    L = d1 * d2
    return ("ยาก", f"คำตอบของสมการ {q} คือข้อใด", ans_opts(x, r, [int(c) * (d1 + d2), Fr(int(c), d1 + d2)]),
            f"คูณทั้งสองข้างด้วย {L} ได้ {d2}{v} + {d1}{v} = {int(c) * L} → {d1 + d2}{v} = {int(c) * L} → {v} = {x}")


def solve_dec(r):
    v = r.choice(VARS); x = nz(r, -20, 20); a = r.choice([0.2, 0.4, 0.5, 1.5, 0.3, 2.5]); b = r.choice([1.2, 0.6, 3, 4.5, -2.4, -1.5])
    from decimal import Decimal as D
    A, B = D(str(a)), D(str(b)); c = A * x + B
    q = f"{dec(A)}{v} {'+' if B > 0 else '-'} {dec(abs(B))} = {dec(c)}"
    return ("ยาก", f"คำตอบของสมการ {q} คือข้อใด", ans_opts(x, r, [x * 10, Fr(x, 10)]),
            f"{dec(A)}{v} = {dec(c)} {'-' if B > 0 else '+'} {dec(abs(B))} = {dec(c - B)} → {v} = {dec(c - B)} ÷ {dec(A)} = {x}")


def prop_eq(r):
    v = r.choice(VARS); a = r.randint(2, 9); b = r.randint(2, 20); c = r.randint(20, 60)
    k = r.choice([0, 1])
    if k == 0:
        q = f"ในการแก้สมการ {a}{v} + {b} = {c} ขั้นแรกนำ {b} ลบออกทั้งสองข้างของสมการ เป็นการใช้สมบัติใด"; good = "สมบัติการเท่ากันเกี่ยวกับการบวก"
    else:
        q = f"ในการแก้สมการ {a}{v} = {c} นำ {{1/{a}}} คูณทั้งสองข้างของสมการ เป็นการใช้สมบัติใด"; good = "สมบัติการเท่ากันเกี่ยวกับการคูณ"
    others = [o for o in ["สมบัติการเท่ากันเกี่ยวกับการบวก", "สมบัติการเท่ากันเกี่ยวกับการคูณ", "สมบัติการแจกแจง", "สมบัติการสลับที่สำหรับการบวก"] if o != good]
    return ("ง่าย", q, [good] + others, f"การนำจำนวนเดียวกัน{'บวก (หรือลบ)' if k == 0 else 'คูณ'}ทั้งสองข้างของสมการแล้วยังเท่ากัน คือ{good}")


def then_expr(r):
    v = r.choice(VARS); a = r.randint(2, 6); x = r.randint(-6, 9); b = nz(r, -10, 10); c = a * x + b
    m, n = r.randint(2, 7), nz(r, -9, 9)
    val = m * x + n
    return ("ยาก", f"ถ้า {lin(a, b, v)} = {c} แล้ว {lin(m, n, v)} มีค่าเท่าใด", ans_opts(val, r, [m * c + n, x]),
            f"แก้สมการได้ {v} = {x} แทนค่าได้ {m}({x}) {'+' if n > 0 else '-'} {abs(n)} = {val}")


# ---------- 1.4
def wp_number(r):
    k = r.randint(2, 7); x = r.randint(3, 40); b = r.randint(2, 30)
    t = r.choice([0, 1, 2])
    if t == 0:
        c = k * x + b; q = f"{KN.get(k, k)}เท่าของจำนวนจำนวนหนึ่งบวกด้วย {b} ได้ {c} จำนวนนั้นคือเท่าใด"; e = f"{k}x + {b} = {c} → {k}x = {c - b} → x = {x}"
    elif t == 1:
        c = k * x - b; q = f"{KN.get(k, k)}เท่าของจำนวนจำนวนหนึ่งลบด้วย {b} ได้ {c} จำนวนนั้นคือเท่าใด"; e = f"{k}x - {b} = {c} → {k}x = {c + b} → x = {x}"
    else:
        c = k * (x + b); q = f"จำนวนจำนวนหนึ่งบวกด้วย {b} แล้วคูณด้วย {k} ได้ {c} จำนวนนั้นคือเท่าใด"; e = f"{k}(x + {b}) = {c} → x + {b} = {c // k} → x = {x}"
    return ("ง่าย", q, ans_opts(x, r, [Fr(c, k), c - b]), e)


def wp_consec(r):
    k = r.choice(["คี่", "คู่", ""]); n = r.choice([3, 4]); start = r.randint(5, 60)
    if k == "คี่" and start % 2 == 0:
        start += 1
    if k == "คู่" and start % 2:
        start += 1
    step = 1 if k == "" else 2
    xs = [start + i * step for i in range(n)]; s = sum(xs)
    ask = r.choice(["น้อยที่สุด", "มากที่สุด"]); v = xs[0] if ask == "น้อยที่สุด" else xs[-1]
    other = xs[-1] if ask == "น้อยที่สุด" else xs[0]
    q = f"จำนวน{'นับ' if k == '' else k}{n} จำนวนเรียงติดกันมีผลบวกเท่ากับ {s} จำนวนที่{ask}คือเท่าใด"
    terms = " + ".join(f"(x + {i * step})" if i else "x" for i in range(n))
    return ("ปานกลาง", q, distinct(str(v), [str(other), str(xs[1]), str(v + step if ask == 'มากที่สุด' else v - step)]),
            f"ให้จำนวนที่น้อยที่สุดเป็น x ได้ {terms} = {s} → {n}x + {sum(i * step for i in range(n))} = {s} → x = {xs[0]} จำนวนที่{ask}คือ {v}")


def wp_age(r):
    c = r.randint(5, 15); gap = r.randint(20, 35); t = r.choice([0, 1])
    if t == 0:
        s = 2 * c + gap
        q = f"แม่อายุมากกว่าลูก {gap} ปี ผลบวกของอายุแม่และลูกเป็น {s} ปี ลูกอายุกี่ปี"; e = f"ให้ลูกอายุ x ปี x + (x + {gap}) = {s} → 2x = {s - gap} → x = {c}"
        return ("ปานกลาง", q, distinct(f"{c} ปี", [f"{c + gap} ปี", f"{s // 2} ปี" if s // 2 != c else f"{c + 1} ปี", f"{s - gap} ปี"]), e)
    m = r.choice([2, 3, 4]); f_ = c * m + r.randint(0, 0)
    # in y years parent = k * child: f + y = k(c + y)
    k = r.choice([2, 3])
    y = r.randint(1, 15); f_ = k * (c + y) - y
    if f_ - c < 18:
        return None
    q = f"ปัจจุบันพ่ออายุ {f_} ปี ลูกอายุ {c} ปี อีกกี่ปีอายุของพ่อจะเป็น {KN[k]}เท่าของอายุลูก"
    e = f"ให้อีก x ปี {f_} + x = {k}({c} + x) → {f_} + x = {k * c} + {k}x → {k - 1}x = {f_ - k * c} → x = {y}"
    return ("ยาก", q, distinct(f"{y} ปี", [f"{y + 1} ปี", f"{f_ - c} ปี", f"{y * 2} ปี", f"{abs(y - 2) or 3} ปี"]), e)


def wp_rect(r):
    w = r.randint(3, 25); d = r.randint(2, 15); L = w + d; P = 2 * (w + L)
    ask = r.choice(["กว้าง", "ยาว"]); v = w if ask == "กว้าง" else L
    q = f"รูปสี่เหลี่ยมผืนผ้ามีความยาวมากกว่าความกว้าง {d} เซนติเมตร และมีความยาวรอบรูป {P} เซนติเมตร รูปสี่เหลี่ยมนี้{ask}กี่เซนติเมตร"
    return ("ปานกลาง", q, distinct(f"{v} เซนติเมตร", [f"{L if ask == 'กว้าง' else w} เซนติเมตร", f"{P // 4} เซนติเมตร", f"{(P - d) // 2} เซนติเมตร", f"{v + 2} เซนติเมตร"]),
            f"ให้กว้าง x ซม. ยาว x + {d} ซม. 2[x + (x + {d})] = {P} → 4x + {2 * d} = {P} → x = {w} จึงกว้าง {w} ซม. ยาว {L} ซม.")


def wp_coins(r):
    a, b = r.choice([(5, 10), (1, 5), (2, 10), (10, 20)]); n = r.randint(15, 60); hi = r.randint(3, n - 3); lo = n - hi
    tot = hi * b + lo * a
    unit = "เหรียญ" if b <= 10 else "ใบ"
    return ("ยาก", f"มี{'เหรียญ' if a < 20 else 'ธนบัตร'} {a} บาทและ{'เหรียญ' if b <= 10 else 'ธนบัตร'} {b} บาทรวมกัน {n} {unit} คิดเป็นเงิน {num(tot)} บาท มีเงินชนิด {b} บาทกี่{unit}",
            distinct(f"{hi} {unit}", [f"{lo} {unit}", f"{tot // b} {unit}", f"{hi + 1} {unit}", f"{n // 2} {unit}"]),
            f"ให้มีชนิด {b} บาท x {unit} ชนิด {a} บาท {n} - x {unit} {b}x + {a}({n} - x) = {tot} → {b - a}x = {tot - a * n} → x = {hi}")


def wp_profit(r):
    cost = r.randint(20, 150); sell = cost + r.randint(5, 60); n = r.randint(10, 80); profit = (sell - cost) * n
    return ("ปานกลาง", f"ร้านค้าซื้อสินค้ามาชิ้นละ {cost} บาท ขายชิ้นละ {sell} บาท ต้องขายกี่ชิ้นจึงจะได้กำไร {num(profit)} บาท",
            distinct(f"{n} ชิ้น", [f"{profit // sell} ชิ้น", f"{profit // cost} ชิ้น" if profit // cost != n else f"{n + 5} ชิ้น", f"{n + 10} ชิ้น"]),
            f"กำไรชิ้นละ {sell} - {cost} = {sell - cost} บาท ให้ขาย x ชิ้น {sell - cost}x = {num(profit)} → x = {n}")


def wp_speed(r):
    v1 = r.choice([40, 50, 60, 70]); v2 = v1 + r.choice([10, 20, 30]); head = r.choice([1, 2])
    t = Fr(v1 * head, v2 - v1)
    if t.denominator != 1:
        return None
    t = int(t)
    return ("ยาก", f"รถคันแรกออกเดินทางด้วยอัตราเร็วเฉลี่ย {v1} กิโลเมตรต่อชั่วโมง อีก {head} ชั่วโมงต่อมารถคันที่สองออกจากจุดเดิมตามไปด้วยอัตราเร็วเฉลี่ย {v2} กิโลเมตรต่อชั่วโมง รถคันที่สองต้องขับกี่ชั่วโมงจึงตามทัน",
            distinct(f"{t} ชั่วโมง", [f"{t + head} ชั่วโมง", f"{t + 1} ชั่วโมง" if t + 1 != t + head else f"{t + 2} ชั่วโมง", f"{head} ชั่วโมง", f"{max(1, t - 1)} ชั่วโมง"]),
            f"ให้รถคันที่สองขับ x ชั่วโมง {v2}x = {v1}(x + {head}) → {v2 - v1}x = {v1 * head} → x = {t}")


def wp_share(r):
    small = r.randint(50, 500) // 10 * 10; m = r.choice([2, 3]); extra = r.choice([0, 50, 100, 200])
    big = m * small + extra; tot = small + big
    return ("ยาก", f"แบ่งเงิน {num(tot)} บาท ให้พี่และน้อง โดยพี่ได้มากกว่า{KN[m]}เท่าของน้องอยู่ {extra} บาท น้องได้เงินกี่บาท" if extra else
            f"แบ่งเงิน {num(tot)} บาท ให้พี่และน้อง โดยพี่ได้เป็น{KN[m]}เท่าของน้อง น้องได้เงินกี่บาท",
            distinct(f"{num(small)} บาท", [f"{num(big)} บาท", f"{num(tot // (m + 1))} บาท" if tot // (m + 1) != small else f"{num(small + 50)} บาท", f"{num(tot // 2)} บาท"]),
            f"ให้น้องได้ x บาท พี่ได้ {m}x + {extra} บาท x + {m}x + {extra} = {num(tot)} → {m + 1}x = {num(tot - extra)} → x = {num(small)}")


def wp_angle(r):
    a, b, c = r.choice([(1, 2, 3), (1, 1, 2), (2, 3, 4), (1, 3, 5), (2, 2, 5), (1, 4, 4), (3, 4, 5), (1, 2, 6)])
    s = a + b + c
    if 180 % s:
        return None
    x = 180 // s; ask = r.choice(["ใหญ่ที่สุด", "เล็กที่สุด"]); v = max(a, b, c) * x if ask == "ใหญ่ที่สุด" else min(a, b, c) * x
    t = lambda k: "x" if k == 1 else f"{k}x"
    return ("ปานกลาง", f"รูปสามเหลี่ยมรูปหนึ่งมีมุมภายในขนาด {t(a)}°, {t(b)}° และ {t(c)}° มุมที่{ask}มีขนาดกี่องศา",
            distinct(f"{v}°", [f"{x}°", f"{180 - v}°", f"{v + x}°", f"{v * 2}°"]),
            f"{t(a)} + {t(b)} + {t(c)} = 180 → {s}x = 180 → x = {x} มุมที่{ask}คือ {v}°")


def wp_tank(r):
    num_, den = r.choice([(1, 2), (2, 3), (3, 4), (2, 5), (3, 5), (1, 4), (3, 8)]); cap = den * r.randint(4, 30)
    add = cap - cap * num_ // den
    return ("ยาก", f"ถังใบหนึ่งมีน้ำอยู่ {{{num_}/{den}}} ของถัง ถ้าเติมน้ำอีก {add} ลิตร น้ำจะเต็มถังพอดี ถังใบนี้จุน้ำกี่ลิตร",
            distinct(f"{cap} ลิตร", [f"{add * den // num_} ลิตร" if add * den % num_ == 0 else f"{cap + den} ลิตร", f"{add + num_} ลิตร", f"{cap * 2} ลิตร", f"{add} ลิตร"]),
            f"ให้ถังจุ x ลิตร {{{num_}/{den}}}x + {add} = x → {{{den - num_}/{den}}}x = {add} → x = {cap} ลิตร")


def wp_discount(r):
    pct = r.choice([10, 15, 20, 25, 30, 40]); price = r.choice(range(200, 2001, 20)); sale = price * (100 - pct) // 100
    if price * (100 - pct) % 100:
        return None
    return ("ยาก", f"สินค้าลดราคา {pct}% จากราคาที่ติดไว้ เหลือราคา {num(sale)} บาท ถ้าให้ x แทนราคาที่ติดไว้ สมการและคำตอบในข้อใดถูกต้อง",
            [f"{dec(Fr(100 - pct, 100))}x = {num(sale)} ได้ x = {num(price)} บาท", f"{dec(Fr(pct, 100))}x = {num(sale)} ได้ x = {num(sale * 100 // pct)} บาท",
             f"x - {pct} = {num(sale)} ได้ x = {num(sale + pct)} บาท", f"{dec(Fr(100 + pct, 100))}x = {num(sale)} ได้ x = {dec(Fr(sale * 100, 100 + pct), 2)} บาท"],
            f"ขายได้ {100 - pct}% ของราคาที่ติดไว้ {dec(Fr(100 - pct, 100))}x = {num(sale)} → x = {num(price)} บาท")


run([(T1, None, 4, phrase), (T1, None, 3, evalexpr), (T1, None, 2, costexpr),
     (T2, None, 3, is_solution), (T2, None, 2, which_linear), (T2, None, 2, sol_type), (T2, None, 3, sent2eq),
     (T3, None, 4, solve1), (T3, None, 4, solve2), (T3, None, 4, solve3), (T3, None, 3, solve_par), (T3, None, 2, solve_frac),
     (T3, None, 2, solve_dec), (T3, None, 1, prop_eq), (T3, None, 2, then_expr),
     (T4, None, 3, wp_number), (T4, None, 2, wp_consec), (T4, None, 2, wp_age), (T4, None, 2, wp_rect), (T4, None, 2, wp_coins),
     (T4, None, 2, wp_profit), (T4, None, 1, wp_speed), (T4, None, 2, wp_share), (T4, None, 2, wp_angle), (T4, None, 1, wp_tank),
     (T4, None, 1, wp_discount)], 113, seed=21)
