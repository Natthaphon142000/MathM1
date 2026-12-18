from gen_core import *
from svgkit import number_line, RED
import core
from decimal import Decimal as D

core.chapter("เล่ม 1", "บทที่ 4 ทศนิยมและเศษส่วน", "ค 1.1 ม.1/1")
T1, T2, T3, T4, T5, T6, T7 = ("4.1 ทศนิยมและการเปรียบเทียบทศนิยม", "4.2 การบวกและการลบทศนิยม", "4.3 การคูณและการหารทศนิยม",
                              "4.4 เศษส่วนและการเปรียบเทียบเศษส่วน", "4.5 การบวกและการลบเศษส่วน", "4.6 การคูณและการหารเศษส่วน",
                              "4.7 ความสัมพันธ์ระหว่างทศนิยมและเศษส่วน")


def rd(r, lo, hi, nd):
    while True:
        v = D(r.randint(int(lo * 10 ** nd), int(hi * 10 ** nd))) / D(10 ** nd)
        if v != 0 and v != v.to_integral_value():
            return v


def pd(x):
    s = dec(x)
    return f"({s})" if s.startswith("-") else s


def fq(r, maxd=12, neg=True):
    while True:
        d = r.randint(2, maxd); n = r.randint(1, 2 * d)
        x = Fr(n, d) * (r.choice([1, -1]) if neg else 1)
        if x.denominator > 1:
            return x


def pf(x):
    s = fr(x)
    return f"({s})" if s.startswith("-") else s


# ---------- 4.1
def dcomp(r):
    a = rd(r, -9, 9, 2); b = a + rd(r, -1, 1, 2)
    if a == b:
        return None
    lo, hi = min(a, b), max(a, b)
    c = f"{dec(lo)} < {dec(hi)}"
    opts = distinct(c, [f"{dec(hi)} < {dec(lo)}", f"{dec(lo)} > {dec(hi)}", f"{dec(-hi)} < {dec(-lo)}" if -hi > -lo else f"{dec(lo)} = {dec(hi)}", f"{dec(lo)} = {dec(hi)}"])
    return ("ง่าย" if lo > 0 else "ปานกลาง", "ข้อใดถูกต้อง", opts, f"{dec(lo)} อยู่ทางซ้ายของ {dec(hi)} บนเส้นจำนวน จึงน้อยกว่า")


def dorder(r):
    xs = list({rd(r, -5, 5, r.choice([1, 2])) for _ in range(4)})
    if len(xs) < 4:
        return None
    asc = r.random() < 0.5
    s = sorted(xs, reverse=not asc)
    f_ = lambda L: ", ".join(dec(v) for v in L)
    opts = distinct(f_(s), [f_(sorted(xs, key=abs, reverse=not asc)), f_(s[::-1]), f_([s[1], s[0]] + s[2:]), f_(s[:2] + [s[3], s[2]])])
    w = "จากน้อยไปมาก" if asc else "จากมากไปน้อย"
    return ("ปานกลาง", f"ข้อใดเรียงลำดับทศนิยม{w}ได้ถูกต้อง", opts, f"เทียบค่าบนเส้นจำนวน เรียง{w}ได้ {f_(s)}")


def dline(r):
    lo = r.randint(-3, -1); hi = lo + 3
    v = D(lo) + D(r.randint(1, 14)) / D(5)
    if v == v.to_integral_value():
        return None
    opts = distinct(dec(v), [dec(-v), dec(v - D("0.2")), dec(v + D("0.1")), dec(v + D("0.2"))])
    return ("ปานกลาง", "จากเส้นจำนวน จุด P แทนจำนวนใด", opts,
            f"ช่วงระหว่างจำนวนเต็มที่อยู่ติดกันแบ่งเป็น 5 ช่อง ช่องละ 0.2 จุด P จึงแทน {dec(v)}",
            number_line(lo, hi, [(float(v), "P", RED)], step=0.2, labels_every=5))


# ---------- 4.2 / 4.3
def daddsub(r):
    a, b = rd(r, -50, 50, r.choice([1, 2])), rd(r, -50, 50, r.choice([1, 2]))
    op = r.choice(["+", "-"])
    v = a + b if op == "+" else a - b
    wrong = [a - b if op == "+" else a + b, -v, abs(a) + abs(b) if v != abs(a) + abs(b) else v + 1]
    opts = distinct(dec(v), [dec(w) for w in wrong], lambda: dec(v + D("0.1")))
    e = f"{pd(a)} {op} {pd(b)} = {pd(a)} + {pd(b if op == '+' else -b)} = {dec(v)}"
    return ("ง่าย" if a > 0 and b > 0 else "ปานกลาง", f"{pd(a)} {op} {pd(b)} มีค่าเท่าใด", opts, e)


def dadd3(r):
    a, b, c = rd(r, -20, 20, 1), rd(r, -20, 20, 2), rd(r, -20, 20, 1)
    v = a - b + c
    opts = distinct(dec(v), [dec(a + b + c), dec(a - b - c), dec(-v)], lambda: dec(v + D("1")))
    return ("ปานกลาง", f"{pd(a)} - {pd(b)} + {pd(c)} มีค่าเท่าใด", opts, f"{pd(a)} - {pd(b)} = {dec(a - b)} แล้ว {pd(a - b)} + {pd(c)} = {dec(v)}")


SHOP = [("สมุด", "เล่ม", 15, 45), ("ปากกา", "ด้าม", 8, 25), ("ขนมปัง", "ชิ้น", 10, 35), ("น้ำดื่ม", "ขวด", 7, 20),
        ("นมกล่อง", "กล่อง", 12, 25), ("ดินสอ", "แท่ง", 5, 15), ("กาแฟเย็น", "แก้ว", 35, 65)]


def dmoney(r):
    it1, it2 = r.sample(SHOP, 2)
    q4 = lambda lo, hi: D(r.randint(lo * 4, hi * 4)) / 4
    p1, p2 = q4(it1[2], it1[3]), q4(it2[2], it2[3])
    if p1 == p1.to_integral_value() and p2 == p2.to_integral_value():
        return None
    paid = D(r.choice([100, 200, 500]))
    if p1 + p2 > paid:
        return None
    v = paid - p1 - p2
    opts = distinct(f"{dec(v, 2)} บาท", [f"{dec(p1 + p2, 2)} บาท", f"{dec(v + 1, 2)} บาท", f"{dec(paid - p1 + p2, 2)} บาท"])
    return ("ปานกลาง", f"ซื้อ{it1[0]} 1 {it1[1]} ราคา {dec(p1, 2)} บาท และ{it2[0]} 1 {it2[1]} ราคา {dec(p2, 2)} บาท จ่ายเงิน {int(paid)} บาท จะได้เงินทอนกี่บาท",
            opts, f"ราคารวม {dec(p1, 2)} + {dec(p2, 2)} = {dec(p1 + p2, 2)} บาท เงินทอน {int(paid)} - {dec(p1 + p2, 2)} = {dec(v, 2)} บาท")


def dmul(r):
    a, b = rd(r, -9, 9, 1), rd(r, -9, 9, r.choice([1, 2]))
    v = a * b
    opts = distinct(dec(v), [dec(-v), dec(v * 10), dec(v / 10)], lambda: dec(v + D("0.1")))
    return ("ง่าย" if a > 0 and b > 0 else "ปานกลาง", f"{pd(a)} × {pd(b)} มีค่าเท่าใด", opts,
            f"คูณแบบจำนวนนับแล้วนับตำแหน่งทศนิยมรวมกัน และพิจารณาเครื่องหมาย ได้ {dec(v)}")


def ddiv(r):
    b = rd(r, -5, 5, r.choice([1, 2])); q_ = D(r.choice([1, -1]) * r.randint(2, 90))
    if r.random() < 0.4:
        q_ = q_ / 10
    a = b * q_
    opts = distinct(dec(q_), [dec(-q_), dec(q_ * 10), dec(q_ / 10)])
    k = 10 ** max(0, -b.as_tuple().exponent)
    return ("ปานกลาง", f"{pd(a)} ÷ {pd(b)} มีค่าเท่าใด", opts,
            f"คูณตัวตั้งและตัวหารด้วย {k} ได้ {pd(a * k)} ÷ {pd(b * k)} = {dec(q_)}")


def dword(r):
    k = r.choice([0, 1, 2])
    if k == 0:
        price = rd(r, 25, 45, 2); lit = rd(r, 5, 40, 1); v = price * lit
        return ("ปานกลาง", f"น้ำมันราคาลิตรละ {dec(price, 2)} บาท เติมน้ำมัน {dec(lit)} ลิตร ต้องจ่ายเงินกี่บาท",
                distinct(f"{dec(v, 2) if v != v.quantize(D('0.01')) else dec(v)} บาท", [f"{dec(v * 10)} บาท", f"{dec(v / 10)} บาท", f"{dec(price + lit)} บาท"]),
                f"{dec(price, 2)} × {dec(lit)} = {dec(v)} บาท")
    if k == 1:
        piece = D(r.choice(["0.25", "0.35", "0.4", "0.45", "0.6", "0.75", "1.2", "1.5"])); n = r.randint(8, 40); L = piece * n
        return ("ปานกลาง", f"ริบบิ้นยาว {dec(L)} เมตร ตัดเป็นเส้นละ {dec(piece)} เมตร ได้กี่เส้น",
                distinct(f"{n} เส้น", [f"{n * 10} เส้น", f"{n + 1} เส้น", f"{dec(L * piece)} เส้น"]), f"{dec(L)} ÷ {dec(piece)} = {n} เส้น")
    w = rd(r, 0.5, 4, 2); p_ = r.randint(40, 300)
    v = (w * p_).quantize(D("0.01"))
    return ("ปานกลาง", f"เนื้อไก่ราคากิโลกรัมละ {p_} บาท ซื้อ {dec(w)} กิโลกรัม ต้องจ่ายเงินกี่บาท",
            distinct(f"{dec(v)} บาท", [f"{dec(v * 10)} บาท", f"{dec(v / 10)} บาท", f"{dec(w + p_)} บาท"]), f"{p_} × {dec(w)} = {dec(v)} บาท")


# ---------- 4.4
def fequiv(r):
    x = Fr(r.randint(1, 8), r.randint(2, 9))
    if x.denominator == 1:
        return None
    k = r.randint(2, 6)
    c = f"{{{x.numerator * k}/{x.denominator * k}}}"
    w = [f"{{{x.numerator + k}/{x.denominator + k}}}", f"{{{x.numerator * k}/{x.denominator + k}}}", f"{{{x.denominator * k}/{x.numerator * k}}}", f"{{{x.numerator * k}/{x.denominator * (k + 1)}}}"]
    opts = distinct(c, w)
    return ("ง่าย", f"ข้อใดเป็นเศษส่วนที่เท่ากับ {fr(x)}", opts, f"{fr(x)} = {{{x.numerator} × {k}/{x.denominator} × {k}}} = {c}")


def fsimp(r):
    x = fq(r, 12); k = r.randint(2, 7); s = "-" if x < 0 else ""
    n, d = abs(x.numerator) * k, x.denominator * k
    opts = distinct(fr(x), [f"{s}{{{n // 2}/{d // 2}}}" if n % 2 == 0 and d % 2 == 0 and k % 2 == 0 and k != 2 else fr(-x), fr(1 / x), fr(-x)], lambda: fr(x + Fr(1, x.denominator)))
    return ("ง่าย", f"{s}{{{n}/{d}}} ในรูปเศษส่วนอย่างต่ำคือข้อใด", opts, f"ห.ร.ม. ของ {n} และ {d} คือ {k * __import__('math').gcd(abs(x.numerator), x.denominator)} หารทั้งตัวเศษและตัวส่วน ได้ {fr(x)}")


def fcomp(r):
    a, b = fq(r, 10), fq(r, 10)
    if a == b:
        return None
    lo, hi = min(a, b), max(a, b)
    c = f"{fr(lo)} < {fr(hi)}"
    opts = distinct(c, [f"{fr(hi)} < {fr(lo)}", f"{fr(lo)} > {fr(hi)}", f"{fr(lo)} = {fr(hi)}"])
    L = lo.denominator * hi.denominator // __import__("math").gcd(lo.denominator, hi.denominator)
    fl = lambda x: ("-" if x < 0 else "") + "{" + str(abs(int(x * L))) + "/" + str(L) + "}"
    return ("ปานกลาง", "ข้อใดถูกต้อง", opts, f"ทำตัวส่วนให้เท่ากับ {L} ได้ {fr(lo)} = {fl(lo)} และ {fr(hi)} = {fl(hi)} จึงได้ {c}")


def fbetween(r):
    a = fq(r, 6, neg=r.random() < 0.3)
    if abs(a) >= 2:
        return None
    b = a + Fr(1, r.choice([2, 3, 4]))
    m = (a + b) / 2
    w1 = a - Fr(1, 4); w2 = b + Fr(1, 4); w3 = a / 2 if a > 0 else a - Fr(1, 2)
    opts = distinct(fr(m), [fr(w1), fr(w2), fr(w3)])
    return ("ยาก", f"จำนวนใดอยู่ระหว่าง {fr(a)} กับ {fr(b)}", opts, f"ค่ากึ่งกลางระหว่างสองจำนวน ({fr(a)} + {fr(b)}) ÷ 2 = {fr(m)} อยู่ระหว่างสองจำนวนนี้")


# ---------- 4.5 / 4.6
def faddsub(r):
    a, b = fq(r, 10), fq(r, 10)
    op = r.choice(["+", "-"])
    v = a + b if op == "+" else a - b
    naive = Fr(a.numerator + (b.numerator if op == "+" else -b.numerator), a.denominator + b.denominator)
    opts = distinct(fr(v), [fr(a - b if op == "+" else a + b), fr(-v), fr(naive)], lambda: fr(v + Fr(1, 6)))
    return ("ปานกลาง", f"{pf(a)} {op} {pf(b)} มีค่าเท่าใด", opts, f"ทำตัวส่วนให้เท่ากันก่อนแล้วจึง{'บวก' if op == '+' else 'ลบ'}ตัวเศษ ได้ {fr(v)}")


def fmix(r):
    a = Fr(r.randint(1, 4)) + fq(r, 6, neg=False) % 1
    b = Fr(r.randint(1, 3)) + fq(r, 8, neg=False) % 1
    if a.denominator == 1 or b.denominator == 1:
        return None
    s = r.choice([1, -1])
    v = a - s * b
    opts = distinct(mixed(v), [mixed(a + s * b), mixed(-v), mixed(v + 1)])
    return ("ยาก", f"{mixed(a)} - ({mixed(s * b)}) มีค่าเท่าใด" if s < 0 else f"{mixed(a)} - {mixed(b)} มีค่าเท่าใด", opts,
            f"เขียนเป็นเศษเกิน {fr(a)} {'+' if s < 0 else '-'} {fr(b)} = {fr(v)} = {mixed(v)}")


def fmul(r):
    a, b = fq(r, 9), fq(r, 9)
    v = a * b
    opts = distinct(fr(v), [fr(-v), fr(a / b), fr(Fr(a.numerator * b.numerator, a.denominator + b.denominator)) if a.denominator + b.denominator else fr(v + 1)], lambda: fr(v * 2))
    return ("ปานกลาง", f"{pf(a)} × {pf(b)} มีค่าเท่าใด", opts, f"นำตัวเศษคูณตัวเศษ ตัวส่วนคูณตัวส่วน แล้วทำเป็นเศษส่วนอย่างต่ำ ได้ {fr(v)}")


def fdiv(r):
    a, b = fq(r, 9), fq(r, 9)
    v = a / b
    opts = distinct(fr(v), [fr(a * b), fr(-v), fr(b / a)], lambda: fr(v + Fr(1, 2)))
    return ("ปานกลาง", f"{pf(a)} ÷ {pf(b)} มีค่าเท่าใด", opts, f"{pf(a)} ÷ {pf(b)} = {pf(a)} × {pf(1 / b)} = {fr(v)}")


def fword(r):
    k = r.choice([0, 1, 2, 3])
    if k == 0:
        tot = r.choice([120, 240, 360, 480, 600, 720, 900]); a = Fr(r.randint(1, 3), r.choice([4, 5, 6])); b = Fr(1, r.choice([2, 3, 4]))
        used = tot * a; rest = tot - used; v = rest * b
        if v.denominator != 1 or used.denominator != 1:
            return None
        return ("ยาก", f"แม่มีเงิน {tot} บาท ใช้ซื้ออาหาร {fr(a)} ของเงินที่มี และใช้ซื้อของใช้ {fr(b)} ของเงินที่เหลือ แม่ใช้ซื้อของใช้กี่บาท",
                distinct(f"{int(v)} บาท", [f"{int(tot * b)} บาท", f"{int(rest)} บาท", f"{int(used)} บาท"]),
                f"ซื้ออาหาร {fr(a)} × {tot} = {int(used)} บาท เหลือ {int(rest)} บาท ซื้อของใช้ {fr(b)} × {int(rest)} = {int(v)} บาท")
    if k == 1:
        size = Fr(r.choice([1, 1, 3, 2]), r.choice([4, 2, 4, 3])); n = r.randint(6, 30); tot = size * n
        return ("ปานกลาง", f"น้ำส้ม {mixed(tot)} ลิตร แบ่งใส่ขวดขนาด {fr(size)} ลิตร ได้กี่ขวด",
                distinct(f"{n} ขวด", [f"{mixed(tot * size)} ขวด", f"{n + 2} ขวด", f"{n // 2} ขวด"]), f"{mixed(tot)} ÷ {fr(size)} = {fr(tot)} × {fr(1 / size)} = {n} ขวด")
    if k == 2:
        a, b = fq(r, 8, neg=False) % 1, fq(r, 8, neg=False) % 1
        if a == 0 or b == 0 or a + b >= 1:
            return None
        v = 1 - a - b
        return ("ปานกลาง", f"ที่ดินแปลงหนึ่งปลูกข้าวโพด {fr(a)} ของพื้นที่ ปลูกถั่ว {fr(b)} ของพื้นที่ ที่เหลือเป็นบ่อปลา บ่อปลามีพื้นที่เท่าใดของพื้นที่ทั้งหมด",
                distinct(fr(v), [fr(a + b), fr(1 - a), fr(abs(a - b)) if a != b else fr(v + Fr(1, 10))]), f"1 - {fr(a)} - {fr(b)} = {fr(v)}")
    sp = Fr(r.randint(1, 5), r.choice([2, 4])); t = r.randint(2, 8)
    v = sp * t
    return ("ปานกลาง", f"เต่าเดินได้ {mixed(sp)} เมตรต่อนาที ใน {t} นาทีเดินได้กี่เมตร",
            distinct(f"{mixed(v)} เมตร", [f"{mixed(sp + t)} เมตร", f"{mixed(sp / t)} เมตร", f"{mixed(v + 1)} เมตร"]), f"{mixed(sp)} × {t} = {mixed(v)} เมตร")


# ---------- 4.7
def f2d(r):
    d = r.choice([2, 4, 5, 8, 10, 20, 25, 40, 50]); n = r.randint(1, 3 * d)
    x = Fr(n, d) * r.choice([1, -1])
    if x.denominator == 1:
        return None
    v = D(x.numerator) / D(x.denominator)
    opts = distinct(dec(v), [dec(v * 10), dec(v / 10), dec(-v)])
    return ("ง่าย", f"{fr(x)} เขียนในรูปทศนิยมได้ตามข้อใด", opts, f"{fr(x)} = {x.numerator} ÷ {x.denominator} = {dec(v)}")


def d2f(r):
    v = rd(r, -3, 3, r.choice([2, 3]))
    x = Fr(str(v))
    if x.denominator == 1:
        return None
    opts = distinct(fr(x), [fr(-x), fr(x * 10), fr(Fr(abs(x.numerator), x.denominator + 1)), fr(x / 10)])
    k = 10 ** (-v.as_tuple().exponent)
    return ("ง่าย", f"{dec(v)} เขียนในรูปเศษส่วนอย่างต่ำได้ตามข้อใด", opts, f"{dec(v)} = {{{int(v * k)}/{k}}} = {fr(x)}".replace("{-", "-{"))


def rep(r):
    d = r.choice([3, 6, 7, 9, 11, 12, 15, 33]); n = r.randint(1, d - 1)
    x = Fr(n, d)
    if x.denominator in (1, 2, 4, 5, 8, 10, 20):
        return None
    s = f"{float(x):.8f}"[:8] + "…"
    trunc = f"{float(x):.2f}"
    opts = distinct(s, [trunc + " (พอดี)", f"{float(1 / x):.4f}…" if 1 / x < 10 else "0.1…", f"{float(x) / 10:.6f}…"])
    return ("ปานกลาง", f"{fr(x)} เขียนในรูปทศนิยมได้ตามข้อใด", opts, f"{x.numerator} ÷ {x.denominator} = {s} เป็นทศนิยมซ้ำ")


def mixdf(r):
    a = rd(r, 0.1, 3, 1); b = fq(r, 8, neg=False); c = rd(r, 0.1, 2, 2)
    if b.denominator not in (2, 4, 5, 8):
        return None
    v = Fr(str(a)) + b - Fr(str(c))
    dv = D(v.numerator) / D(v.denominator)
    opts = distinct(dec(dv), [dec(dv + D("0.1")), dec(dv - D("0.05")), dec(-dv)])
    return ("ยาก", f"{dec(a)} + {fr(b)} - {dec(c)} มีค่าเท่าใด", opts, f"{fr(b)} = {dec(D(b.numerator) / D(b.denominator))} ดังนั้น {dec(a)} + {dec(D(b.numerator) / D(b.denominator))} - {dec(c)} = {dec(dv)}")


def ratq(r):
    k = r.choice([0, 1])
    nonrat = r.choice(["0.1010010001…", "0.12112111211112…", "π", "3.1415926… (ไม่มีชุดตัวเลขซ้ำ)"])
    rats = [fr(fq(r, 9)), "0." + str(r.randint(1, 9)) * 4 + "…", str(r.randint(-20, 20)), dec(rd(r, -5, 5, 2))]
    if k == 0:
        return ("ปานกลาง", "จำนวนใดต่อไปนี้ไม่เป็นจำนวนตรรกยะ", [nonrat] + rats[:3],
                "จำนวนตรรกยะเขียนเป็นเศษส่วนของจำนวนเต็ม (ตัวส่วนไม่เป็นศูนย์) ได้ รวมถึงจำนวนเต็ม ทศนิยมรู้จบ และทศนิยมซ้ำ แต่ทศนิยมไม่รู้จบที่ไม่ซ้ำเขียนเป็นเศษส่วนไม่ได้")
    return ("ปานกลาง", "จำนวนใดต่อไปนี้เป็นจำนวนตรรกยะ", [rats[1], nonrat, "0.1234567891011…", "2.71828… (ไม่มีชุดตัวเลขซ้ำ)"],
            "ทศนิยมซ้ำเขียนเป็นเศษส่วนได้ จึงเป็นจำนวนตรรกยะ")


run([(T1, None, 3, dcomp), (T1, None, 3, dorder), (T1, None, 2, dline),
     (T2, None, 4, daddsub), (T2, None, 3, dadd3), (T2, None, 2, dmoney),
     (T3, None, 4, dmul), (T3, None, 4, ddiv), (T3, None, 3, dword),
     (T4, None, 3, fequiv), (T4, None, 3, fsimp), (T4, None, 3, fcomp), (T4, None, 1, fbetween),
     (T5, None, 5, faddsub), (T5, None, 2, fmix),
     (T6, None, 3, fmul), (T6, None, 3, fdiv), (T6, None, 3, fword),
     (T7, None, 3, f2d), (T7, None, 3, d2f), (T7, None, 2, rep), (T7, None, 2, mixdf), (T7, None, 1, ratq)], 110, seed=14)
