from gen_core import *
import core
from decimal import Decimal as D

core.chapter("เล่ม 1", "บทที่ 3 เลขยกกำลัง", "ค 1.1 ม.1/2")
T1, T2, T3 = "3.1 ความหมายของเลขยกกำลัง", "3.2 การคูณและการหารเลขยกกำลัง", "3.3 สัญกรณ์วิทยาศาสตร์"


def pw(base, e):
    b = f"({base})" if (str(base).startswith("-") or "{" in str(base) or "." in str(base)) else str(base)
    return f"{b}^{{{e}}}"


def evalpow(r):
    b = r.choice([2, 3, 4, 5, 6, 7, 10, -2, -3, -4, -5, -10])
    e = r.randint(2, 6 if abs(b) <= 3 else 4)
    v = b ** e
    wrong = [b * e, -v, (abs(b)) ** e if v < 0 else -(abs(b) ** e), e ** abs(b) if abs(e ** abs(b)) < 10 ** 7 else v * b]
    opts = distinct(n_(v), [n_(w) for w in wrong], lambda: n_(v + r.choice([b, -b, 1])))
    exp = f"{pw(b, e)} = " + " × ".join([f"({b})" if b < 0 else str(b)] * e) + f" = {n_(v)}"
    if b < 0:
        exp += " (จำนวนลบคูณกันจำนวน" + ("คู่ตัวได้บวก)" if e % 2 == 0 else "คี่ตัวได้ลบ)")
    return ("ง่าย" if b > 0 else "ปานกลาง", f"{pw(b, e)} มีค่าเท่าใด", opts, exp)


def negpow(r):
    b = r.choice([2, 3, 4, 5]); e = r.choice([2, 3, 4])
    v = -(b ** e)
    opts = distinct(n_(v), [n_(b ** e), n_((-b) ** e if (-b) ** e != v else b * e), n_(-b * e)])
    return ("ปานกลาง", f"-{b}^{{{e}}} มีค่าเท่าใด", opts, f"-{b}^{{{e}}} = -({b}^{{{e}}}) = -{b ** e} เพราะฐานคือ {b} เครื่องหมายลบอยู่นอกเลขยกกำลัง")


def fracpow(r):
    a, b = r.choice([(1, 2), (2, 3), (3, 4), (1, 3), (2, 5), (3, 5), (1, 4)]); s = r.choice([1, -1]); e = r.choice([2, 3])
    x = Fr(s * a, b); v = x ** e
    base = f"-{{{a}/{b}}}" if s < 0 else f"{{{a}/{b}}}"
    opts = distinct(fr(v), [fr(Fr(s * a * e, b)), fr(-v), fr(Fr(s ** e * a ** e, b))], lambda: fr(v * 2))
    return ("ปานกลาง", f"({base})^{{{e}}} มีค่าเท่าใด", opts,
            f"({base})^{{{e}}} = {{{'(' + str(s * a) + ')' if s < 0 else a}^{{{e}}}/{b}^{{{e}}}}} = {fr(v)}")


def decpow(r):
    d = r.choice(["0.1", "0.2", "0.3", "0.5", "1.1", "1.2", "0.4", "-0.2", "-0.3"]); e = r.choice([2, 3])
    v = D(d) ** e
    wrong = [D(d) * e, -v, v * 10 if abs(v) < 1 else v / 10]
    opts = distinct(dec(v), [dec(w) for w in wrong], lambda: dec(v + D("0.01")))
    return ("ปานกลาง", f"({d})^{{{e}}} มีค่าเท่าใด", opts, f"({d})^{{{e}}} = " + " × ".join([f"({d})"] * e) + f" = {dec(v)}")


def toform(r):
    b = r.choice([2, 3, 5, 7, -2, -3, -5, 10]); e = r.randint(3, 7 if abs(b) <= 3 else 5)
    v = b ** e
    opts = distinct(pw(b, e), [pw(b, e - 1), pw(b, e + 1), pw(-b, e), pw(e, abs(b)) if e != abs(b) else pw(b * 2, e)])
    return ("ปานกลาง", f"{n_(v)} เขียนในรูปเลขยกกำลังที่มีฐานเป็น {b} ได้ตามข้อใด", opts,
            f"{pw(b, e)} = {n_(v)} คือ {b} คูณกัน {e} ตัว")


def repeated(r):
    b = r.choice(["3", "5", "a", "x", "(-2)", "(-7)", "m", "0.5"]); e = r.randint(3, 8)
    s = " × ".join([b] * e)
    c = f"{b}^{{{e}}}"
    opts = distinct(c, [f"{e}^{{{b.strip('()')}}}" if b.strip("()").lstrip("-").isalpha() is False else f"{e}{b}", f"{e} × {b}", f"{b}^{{{e - 1}}}", f"{b}^{{{e + 1}}}"])
    return ("ง่าย", f"{s} เขียนในรูปเลขยกกำลังได้ตามข้อใด", opts, f"{b} คูณกัน {e} ตัว เขียนได้เป็น {c}")


def bacteria(r):
    t = r.choice([10, 15, 20, 30]); hrs = r.choice([1, 2, 3])
    n = hrs * 60 // t
    if n > 12:
        return None
    s0 = r.choice([1, 3, 5])
    v = s0 * 2 ** n
    opts = distinct(f"{num(v)} เซลล์", [f"{num(s0 * 2 * n)} เซลล์", f"{num(s0 * 2 ** (n - 1))} เซลล์", f"{num(s0 * 2 ** (n + 1))} เซลล์"])
    return ("ยาก", f"แบคทีเรียชนิดหนึ่งแบ่งตัวจาก 1 เซลล์เป็น 2 เซลล์ทุก {t} นาที ถ้าเริ่มต้นมี {s0} เซลล์ เมื่อเวลาผ่านไป {hrs} ชั่วโมงจะมีแบคทีเรียกี่เซลล์",
            opts, f"{hrs} ชั่วโมงแบ่งตัว {hrs * 60} ÷ {t} = {n} ครั้ง จำนวนเซลล์ = {s0} × 2^{{{n}}} = {num(v)} เซลล์")


def cmp_pow(r):
    cands = [(2, 6), (2, 7), (3, 4), (4, 3), (5, 3), (3, 5), (6, 2), (8, 2), (2, 10), (10, 3), (7, 2), (9, 2), (4, 4), (5, 4), (2, 8), (3, 3)]
    four = r.sample(cands, 4)
    vals = [b ** e for b, e in four]
    if len(set(vals)) < 4:
        return None
    big = r.random() < 0.5
    best = max(four, key=lambda t: t[0] ** t[1]) if big else min(four, key=lambda t: t[0] ** t[1])
    opts = [pw(*best)] + [pw(*t) for t in four if t != best]
    return ("ปานกลาง", f"ข้อใดมีค่า{'มากที่สุด' if big else 'น้อยที่สุด'}", opts,
            ", ".join(f"{pw(b, e)} = {num(b ** e)}" for b, e in four) + f" ดังนั้น {pw(*best)} มีค่า{'มากที่สุด' if big else 'น้อยที่สุด'}")


# ---------------- 3.2
def mullaw(r):
    b = r.choice(["2", "3", "5", "7", "a", "x", "m", "(-4)", "(-2)", "10"]); m, n = r.randint(2, 9), r.randint(2, 9)
    c = f"{b}^{{{m + n}}}"
    bb = b.strip("()")
    opts = distinct(c, [f"{b}^{{{m * n}}}", f"{bb * 2 if bb.isalpha() else (str(int(bb) * 2) if not bb.startswith('-') else '(' + str(int(bb) * 2) + ')')}^{{{m + n}}}", f"{b}^{{{abs(m - n) or 1}}}"])
    return ("ง่าย", f"{b}^{{{m}}} × {b}^{{{n}}} เท่ากับข้อใด", opts, f"a^{{m}} × a^{{n}} = a^{{m + n}} ดังนั้น {b}^{{{m}}} × {b}^{{{n}}} = {b}^{{{m} + {n}}} = {c}")


def divlaw(r):
    b = r.choice(["2", "3", "5", "7", "a", "x", "y", "(-3)", "10"]); n = r.randint(2, 8); m = n + r.randint(2, 9)
    c = f"{b}^{{{m - n}}}"
    opts = distinct(c, [f"{b}^{{{m + n}}}", f"{b}^{{{m // n}}}" if m // n != m - n else f"{b}^{{{m}}}", f"1^{{{m - n}}}", f"{b}^{{{n}}}"])
    return ("ง่าย", f"{b}^{{{m}}} ÷ {b}^{{{n}}} (ฐานไม่เท่ากับศูนย์) เท่ากับข้อใด", opts, f"a^{{m}} ÷ a^{{n}} = a^{{m - n}} ดังนั้น {b}^{{{m}}} ÷ {b}^{{{n}}} = {b}^{{{m} - {n}}} = {c}")


def mixlaw(r):
    b = r.choice(["2", "3", "a", "x", "5"]); m, n, k = r.randint(3, 9), r.randint(2, 7), r.randint(2, 8)
    e = m + n - k
    if e < 1:
        return None
    c = f"{b}^{{{e}}}" if e > 1 else b
    q = f"{{{b}^{{{m}}} × {b}^{{{n}}}/{b}^{{{k}}}}} เท่ากับข้อใด (ฐานไม่เท่ากับศูนย์)"
    opts = distinct(c, [f"{b}^{{{m * n - k}}}", f"{b}^{{{m + n + k}}}", f"{b}^{{{m - n + k}}}", f"{b}^{{{abs(m * n // k) + 1}}}"])
    return ("ปานกลาง", q, opts, f"{b}^{{{m}}} × {b}^{{{n}}} = {b}^{{{m + n}}} แล้ว {b}^{{{m + n}}} ÷ {b}^{{{k}}} = {b}^{{{m + n - k}}}")


def numval(r):
    b = r.choice([2, 3, 5, -2]); m, n = r.randint(2, 6), r.randint(2, 4)
    form = r.choice(["mul", "div"])
    if form == "mul":
        e = m + n; q = f"{pw(b, m)} × {pw(b, n)} มีค่าเท่าใด"
    else:
        m = m + n; e = m - n; q = f"{pw(b, m)} ÷ {pw(b, n)} มีค่าเท่าใด"
    if abs(b ** e) > 100000:
        return None
    v = b ** e
    opts = distinct(n_(v), [n_(b ** (m * n)) if abs(b ** (m * n)) < 10 ** 8 else n_(v * b), n_(-v), n_(v * b), n_(b ** (e - 1))])
    return ("ปานกลาง", q, opts, f"= {pw(b, e)} = {n_(v)}")


def samebase(r):
    b = r.choice([2, 3]); k = r.choice([2, 3])
    big = b ** k
    m, n = r.randint(2, 5), r.randint(2, 6)
    e = k * m + n
    opts = distinct(pw(b, e), [pw(b, m + n), pw(big, m + n), pw(b, k * m * n), pw(b, e + 1)])
    return ("ยาก", f"{big}^{{{m}}} × {b}^{{{n}}} เขียนในรูปเลขยกกำลังที่มีฐานเป็น {b} ได้ตามข้อใด", opts,
            f"{big} = {pw(b, k)} ดังนั้น {big}^{{{m}}} = {pw(b, k * m)} (คูณ {pw(b, k)} กัน {m} ครั้ง) แล้ว {pw(b, k * m)} × {pw(b, n)} = {pw(b, e)}")


def solve_n(r):
    b = r.choice([2, 3, 5]); a = r.randint(1, 4); total = r.randint(a + 2, 8 if b == 2 else 6)
    n = total - a; v = b ** total
    opts = distinct(str(n), [str(total), str(a), str(n + 1), str(total + a)])
    return ("ยาก", f"ถ้า {b}^{{n}} × {b}^{{{a}}} = {num(v)} แล้ว n มีค่าเท่าใด", opts,
            f"{num(v)} = {b}^{{{total}}} ดังนั้น n + {a} = {total} จะได้ n = {n}")


def fracmul(r):
    a, b = r.choice([(1, 2), (2, 3), (1, 3), (3, 4)]); m, n = r.randint(2, 4), r.randint(1, 3)
    v = Fr(a, b) ** (m + n)
    opts = distinct(fr(v), [fr(Fr(a, b) ** (m * n)), fr(Fr(a * (m + n), b)), fr(Fr(a, b) ** (m + n - 1))], lambda: fr(v / 2))
    return ("ปานกลาง", f"({{{a}/{b}}})^{{{m}}} × ({{{a}/{b}}})^{{{n}}} มีค่าเท่าใด", opts,
            f"= ({{{a}/{b}}})^{{{m + n}}} = {fr(v)}")


# ---------------- 3.3
def to_sci_str(v):
    s = f"{v:.10e}"
    mant, ex = s.split("e")
    mant = mant.rstrip("0").rstrip(".")
    return mant, int(ex)


def sci(m, e):
    return f"{m} × 10^{{{e}}}"


def to_sci(r):
    digs = r.choice(["12", "45", "305", "7", "86", "1234", "506", "9", "25", "374", "608", "15", "92", "4"])
    zeros = r.randint(3, 10)
    v = int(digs) * 10 ** zeros
    m, e = to_sci_str(v)
    wrong = [sci(m, e - 1), sci(m, e + 1), sci(dec(D(m) * 10), e - 1) if D(m) * 10 < 100 else sci(m, zeros), sci(dec(D(m) / 10), e + 1)]
    opts = distinct(sci(m, e), wrong)
    return ("ง่าย", f"{num(v)} เขียนในรูปสัญกรณ์วิทยาศาสตร์ได้ตามข้อใด", opts,
            f"เลื่อนจุดทศนิยมไปทางซ้าย {e} ตำแหน่ง ให้ได้จำนวนที่มากกว่าหรือเท่ากับ 1 แต่น้อยกว่า 10 ได้ {sci(m, e)}")


def from_sci(r):
    m = r.choice(["2.5", "3.08", "7.1", "4", "1.25", "9.06", "6.4", "5.02", "8.3", "1.7"]); e = r.randint(3, 9)
    v = int(D(m) * 10 ** e)
    opts = distinct(num(v), [num(v // 10), num(v * 10), num(int(D(m) * 10 ** (e - 2))) if e > 3 else num(v + 1)])
    return ("ง่าย", f"{sci(m, e)} มีค่าเท่าใด", opts, f"10^{{{e}}} = {num(10 ** e)} ดังนั้น {m} × {num(10 ** e)} = {num(v)}")


def is_sci(r):
    m = r.choice(["3.6", "7.02", "1.5", "9.9", "4.08", "2.2"]); e = r.randint(4, 12)
    c = sci(m, e)
    w = [sci(dec(D(m) * 10), e - 1), sci(dec(D(m) / 10), e + 1), sci(dec(D(m) * 100), e - 2)]
    return ("ปานกลาง", "ข้อใดอยู่ในรูปสัญกรณ์วิทยาศาสตร์", [c] + w, f"ในรูป A × 10^{{n}} ต้องมี 1 ≤ A < 10 มีเพียง {c} ที่เป็นไปตามเงื่อนไข")


def sci_mul(r):
    a, b = r.choice([2, 3, 4, 5, 6, 1.5, 2.5, 8]), r.choice([2, 3, 4, 5, 1.2, 3.5])
    m, n = r.randint(2, 8), r.randint(2, 8)
    prod = D(str(a)) * D(str(b))
    if prod >= 10:
        mm, ee = prod / 10, m + n + 1
    else:
        mm, ee = prod, m + n
    c = sci(dec(mm), ee)
    opts = distinct(c, [sci(dec(prod), m + n) if prod >= 10 else sci(dec(prod), m * n), sci(dec(mm), m * n), sci(dec(D(str(a)) + D(str(b))), m + n), sci(dec(mm), ee + 1)])
    return ("ยาก", f"({dec(D(str(a)))} × 10^{{{m}}}) × ({dec(D(str(b)))} × 10^{{{n}}}) เขียนในรูปสัญกรณ์วิทยาศาสตร์ได้ตามข้อใด", opts,
            f"({dec(D(str(a)))} × {dec(D(str(b)))}) × 10^{{{m} + {n}}} = {dec(prod)} × 10^{{{m + n}}}" + (f" = {c}" if prod >= 10 else ""))


def sci_div(r):
    q_ = r.choice([2, 3, 4, 1.5, 2.5, 5]); b = r.choice([2, 3, 1.2, 4])
    a = D(str(q_)) * D(str(b))
    if a >= 10:
        return None
    n = r.randint(2, 6); m = n + r.randint(2, 8)
    c = sci(dec(D(str(q_))), m - n)
    opts = distinct(c, [sci(dec(D(str(q_))), m + n), sci(dec(a * D(str(b))), m - n) if a * D(str(b)) < 10 else sci(dec(D(str(q_))), m), sci(dec(D(str(q_))), m - n - 1)])
    return ("ยาก", f"({dec(a)} × 10^{{{m}}}) ÷ ({dec(D(str(b)))} × 10^{{{n}}}) เขียนในรูปสัญกรณ์วิทยาศาสตร์ได้ตามข้อใด", opts,
            f"({dec(a)} ÷ {dec(D(str(b)))}) × 10^{{{m} - {n}}} = {c}")


FACTS = [("ระยะทางจากโลกถึงดวงจันทร์ประมาณ", 384000, "กิโลเมตร"), ("ระยะทางจากโลกถึงดวงอาทิตย์ประมาณ", 150000000, "กิโลเมตร"),
         ("ประชากรโลกประมาณ", 8000000000, "คน"), ("พื้นที่ประเทศไทยประมาณ", 513000, "ตารางกิโลเมตร"),
         ("เส้นผ่านศูนย์กลางของดวงอาทิตย์ประมาณ", 1392000, "กิโลเมตร"), ("หน่วยความจำ 1 กิกะไบต์มีประมาณ", 1000000000, "ไบต์"),
         ("ความเร็วแสงประมาณ", 300000, "กิโลเมตรต่อวินาที"), ("ระยะทางจากโลกถึงดาวอังคารเมื่ออยู่ใกล้ที่สุดประมาณ", 54600000, "กิโลเมตร"),
         ("งบประมาณโครงการหนึ่ง", 2750000000, "บาท"), ("จำนวนผู้ชมคลิปวิดีโอหนึ่ง", 46000000, "ครั้ง")]


def fact(r):
    t, v, u = r.choice(FACTS)
    m, e = to_sci_str(v)
    opts = distinct(f"{sci(m, e)} {u}", [f"{sci(m, e - 1)} {u}", f"{sci(m, e + 1)} {u}", f"{sci(dec(D(m) * 10), e - 1)} {u}"])
    return ("ปานกลาง", f"{t} {num(v)} {u} เขียนในรูปสัญกรณ์วิทยาศาสตร์ได้ตามข้อใด", opts, f"{num(v)} = {sci(m, e)}")


def sci_order(r):
    nums = []
    while len(nums) < 3:
        m = r.choice(["1.2", "3.5", "9.8", "4.6", "7.1", "2.05"]); e = r.randint(4, 8)
        if (m, e) not in nums and all(D(x[0]) * 10 ** x[1] != D(m) * 10 ** e for x in nums):
            nums.append((m, e))
    s = sorted(nums, key=lambda t: D(t[0]) * 10 ** t[1])
    fmt = lambda L: ", ".join(sci(*t) for t in L)
    by_m = sorted(nums, key=lambda t: D(t[0]))
    opts = distinct(fmt(s), [fmt(s[::-1]), fmt(by_m), fmt([s[1], s[0], s[2]]), fmt([s[0], s[2], s[1]])])
    return ("ปานกลาง", "ข้อใดเรียงจำนวนจากน้อยไปมากได้ถูกต้อง", opts,
            "เทียบเลขชี้กำลังของ 10 ก่อน ถ้าเท่ากันจึงเทียบ A ได้ " + fmt(s))


run([(T1, None, 4, evalpow), (T1, None, 2, negpow), (T1, None, 2, fracpow), (T1, None, 2, decpow), (T1, None, 3, toform),
     (T1, None, 2, repeated), (T1, None, 1, bacteria), (T1, None, 2, cmp_pow),
     (T2, None, 3, mullaw), (T2, None, 3, divlaw), (T2, None, 3, mixlaw), (T2, None, 3, numval), (T2, None, 2, samebase),
     (T2, None, 2, solve_n), (T2, None, 2, fracmul),
     (T3, None, 4, to_sci), (T3, None, 3, from_sci), (T3, None, 2, is_sci), (T3, None, 2, sci_mul), (T3, None, 2, sci_div),
     (T3, None, 2, fact), (T3, None, 2, sci_order)], 114, seed=13)
