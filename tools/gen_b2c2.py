from gen_core import *
import core, math

core.chapter("เล่ม 2", "บทที่ 2 อัตราส่วน สัดส่วน และร้อยละ", "ค 1.1 ม.1/3")
dec = dn
T1, T2, T3, T4 = "2.1 อัตราส่วน", "2.2 สัดส่วน", "2.3 ร้อยละ", "2.4 บทประยุกต์"
R = lambda a, b: f"{a} : {b}"


def simp(a, b):
    g = math.gcd(a, b); return a // g, b // g


PAIRS = [("นักเรียนชาย", "นักเรียนหญิง", "คน"), ("ลูกแก้วสีแดง", "ลูกแก้วสีน้ำเงิน", "ลูก"), ("ต้นมะม่วง", "ต้นมะพร้าว", "ต้น"),
         ("ไก่", "เป็ด", "ตัว"), ("หนังสือการ์ตูน", "หนังสือนิทาน", "เล่ม"), ("รถจักรยานยนต์", "รถยนต์", "คัน")]


def ratio_simplify(r):
    A, B, u = r.choice(PAIRS); k = r.randint(2, 12); a, b = simp(r.randint(1, 9), r.randint(1, 9))
    if a == b:
        return None
    x, y = a * k, b * k
    ask = r.choice([0, 1, 2])
    if ask == 0:
        c = R(a, b); w = [R(b, a), R(a, a + b), R(x, x + y)]; q = f"มี{A} {x} {u} และ{B} {y} {u} อัตราส่วนของจำนวน{A}ต่อจำนวน{B}เป็นเท่าใด"
    elif ask == 1:
        c = R(b, a); w = [R(a, b), R(b, a + b), R(a + b, b)]; q = f"มี{A} {x} {u} และ{B} {y} {u} อัตราส่วนของจำนวน{B}ต่อจำนวน{A}เป็นเท่าใด"
    else:
        c = R(a, a + b); w = [R(a, b), R(a + b, a), R(b, a + b)]; q = f"มี{A} {x} {u} และ{B} {y} {u} อัตราส่วนของจำนวน{A}ต่อจำนวนทั้งหมดเป็นเท่าใด"
    return ("ง่าย", q, distinct(c, w), f"เขียนอัตราส่วนแล้วหารด้วย ห.ร.ม. ได้ {c}")


def equiv(r):
    a, b = simp(r.randint(1, 9), r.randint(2, 11))
    if a == b:
        return None
    k = r.randint(2, 9)
    c = R(a * k, b * k)
    w = [R(a + k, b + k), R(b * k, a * k), R(a * k, b * k + 1), R(a * k, b * (k + 1))]
    return ("ง่าย", f"อัตราส่วนในข้อใดเท่ากับ {R(a, b)}", distinct(c, w), f"{R(a, b)} = ({a} × {k}) : ({b} × {k}) = {c}")


def three(r):
    a, b = simp(r.randint(1, 7), r.randint(1, 7)); c, d = simp(r.randint(1, 7), r.randint(1, 7))
    if b == c or a == b or c == d:
        return None
    L = b * c // math.gcd(b, c)
    x, y, z = a * L // b, L, d * L // c
    g = math.gcd(math.gcd(x, y), z); x, y, z = x // g, y // g, z // g
    cc = f"{x} : {y} : {z}"
    w = [f"{a} : {b} : {d}", f"{a} : {b + c} : {d}", f"{x} : {y} : {d}", f"{a * c} : {b * c} : {d * b}" if (a * c, b * c, b * d) != (x, y, z) else f"{x + 1} : {y} : {z}"]
    return ("ปานกลาง", f"ถ้า a : b = {R(a, b)} และ b : c = {R(c, d)} แล้ว a : b : c เป็นเท่าใด", distinct(cc, w),
            f"ทำให้ค่าของ b เท่ากัน (ค.ร.น. ของ {b} และ {c} คือ {L}) จะได้ a : b : c = {cc}")


def divide(r):
    parts = [r.randint(1, 6) for _ in range(r.choice([2, 3]))]
    s = sum(parts); unit = r.choice([50, 100, 120, 150, 200, 250, 300]); tot = s * unit
    names = ["เอ", "บี", "ซี"][:len(parts)]; i = r.randrange(len(parts))
    v = parts[i] * unit
    return ("ปานกลาง", f"แบ่งเงิน {num(tot)} บาท ให้{' '.join(names[:-1])} และ{names[-1]} ในอัตราส่วน {' : '.join(map(str, parts))} {names[i]}ได้รับเงินกี่บาท",
            distinct(f"{num(v)} บาท", [f"{num(tot // len(parts))} บาท", f"{num(parts[i] * 100)} บาท", f"{num(tot - v)} บาท", f"{num(v + unit)} บาท"]),
            f"รวม {s} ส่วน ส่วนละ {num(tot)} ÷ {s} = {unit} บาท {names[i]}ได้ {parts[i]} × {unit} = {num(v)} บาท")


def missing_r(r):
    a, b = simp(r.randint(1, 9), r.randint(1, 9))
    if a == b:
        return None
    k = r.randint(2, 15); ctx = r.choice([("ความกว้าง", "ความยาว", "เมตร"), ("น้ำเชื่อม", "น้ำเปล่า", "มิลลิลิตร"), ("แป้ง", "น้ำตาล", "กรัม"), ("ปูนซีเมนต์", "ทราย", "กิโลกรัม")])
    x = a * k * (10 if ctx[2] in ("มิลลิลิตร", "กรัม") else 1)
    y = b * x // a
    return ("ปานกลาง", f"อัตราส่วนของ{ctx[0]}ต่อ{ctx[1]}เป็น {R(a, b)} ถ้ามี{ctx[0]} {num(x)} {ctx[2]} จะมี{ctx[1]}กี่{ctx[2]}",
            distinct(f"{num(y)} {ctx[2]}", [f"{num(a * x // b) if a * x % b == 0 else num(x + b)} {ctx[2]}", f"{num(x + b - a)} {ctx[2]}", f"{num(y * 2)} {ctx[2]}"]),
            f"{{{a}/{b}}} = {{{num(x)}/y}} → {a}y = {b} × {num(x)} → y = {num(y)} {ctx[2]}")


def scale(r):
    s = r.choice([10000, 20000, 25000, 50000, 100000, 200000, 500000]); d = r.choice([1.5, 2, 2.5, 3, 4, 4.5, 5, 6.4, 7, 8])
    real_cm = int(d * s) if (d * s).is_integer() else None
    if real_cm is None:
        return None
    km = Fr(real_cm, 100000)
    return ("ยาก", f"แผนที่ใช้มาตราส่วน 1 : {num(s)} ระยะบนแผนที่วัดได้ {dec(Fr(str(d)))} เซนติเมตร ระยะทางจริงเป็นกี่กิโลเมตร",
            distinct(f"{dec(km)} กิโลเมตร", [f"{dec(km * 10)} กิโลเมตร", f"{dec(km / 10)} กิโลเมตร", f"{dec(km * 100)} กิโลเมตร"]),
            f"ระยะจริง = {dec(Fr(str(d)))} × {num(s)} = {num(real_cm)} เซนติเมตร = {dec(km)} กิโลเมตร (1 กิโลเมตร = 100,000 เซนติเมตร)")


def ratio_change(r):
    a, b = simp(r.randint(1, 6), r.randint(1, 6))
    if a >= b:
        return None
    k = r.randint(5, 40); add = (b - a) * k
    return ("ยาก", f"เดิมอัตราส่วนของเงินของต้นต่อเงินของฝนเป็น {R(a, b)} ต่อมาต้นได้เงินเพิ่มอีก {add} บาท ทำให้มีเงินเท่ากัน เดิมต้นมีเงินกี่บาท",
            distinct(f"{a * k} บาท", [f"{b * k} บาท", f"{add} บาท", f"{a * k + add} บาท", f"{k} บาท"]),
            f"ให้ต้นมี {a}k บาท ฝนมี {b}k บาท {a}k + {add} = {b}k → k = {k} ต้นมี {a * k} บาท")


# ---------- 2.2
def is_prop(r):
    a, b = simp(r.randint(1, 9), r.randint(2, 12)); k = r.randint(2, 6)
    good = f"{{{a}/{b}}} = {{{a * k}/{b * k}}}"
    bads = [f"{{{a}/{b}}} = {{{a + k}/{b + k}}}", f"{{{a}/{b}}} = {{{b * k}/{a * k}}}", f"{{{a}/{b}}} = {{{a * k}/{b * k + 1}}}", f"{{{a}/{b}}} = {{{a * k + 1}/{b * k}}}"]
    return ("ง่าย", "ข้อใดเป็นสัดส่วน", distinct(good, bads), f"คูณไขว้ {a} × {b * k} = {a * b * k} และ {b} × {a * k} = {a * b * k} เท่ากัน จึงเป็นสัดส่วน")


def solve_prop(r):
    a, b = r.randint(1, 12), r.randint(2, 15); k = r.choice([Fr(x, 2) for x in range(2, 21)])
    x = a * k; y = b * k
    if x.denominator != 1 and y.denominator != 1:
        return None
    pos = r.choice([0, 1])
    if pos == 0:
        if y.denominator != 1:
            return None
        q = f"จากสัดส่วน {{x/{n_(y)}}} = {{{a}/{b}}} ค่าของ x คือเท่าใด"; v = x; e = f"คูณไขว้ {b}x = {a} × {n_(y)} → x = {n_(v)}"
    else:
        if x.denominator != 1:
            return None
        q = f"จากสัดส่วน {{{a}/{b}}} = {{{n_(x)}/x}} ค่าของ x คือเท่าใด"; v = y; e = f"คูณไขว้ {a}x = {b} × {n_(x)} → x = {n_(v)}"
    return ("ง่าย" if v.denominator == 1 else "ปานกลาง", q, distinct(dec(v), [dec(Fr(a * b, 1) / k) if k else "1", dec(v + 1), dec(v * 2), dec(x + y - v + 3)]), e)


ITEMS2 = [("ปากกา", "ด้าม"), ("สมุด", "เล่ม"), ("ส้ม", "กิโลกรัม"), ("ไข่ไก่", "ฟอง"), ("น้ำดื่ม", "ขวด")]


def unitprice(r):
    it, u = r.choice(ITEMS2); n1 = r.randint(2, 8); pr = r.randint(5, 40); n2 = r.randint(3, 20)
    if n1 == n2:
        return None
    t1 = n1 * pr; t2 = n2 * pr
    return ("ปานกลาง", f"{it} {n1} {u} ราคา {t1} บาท ถ้าซื้อ{it}ชนิดเดียวกัน {n2} {u} ต้องจ่ายเงินกี่บาท",
            distinct(f"{num(t2)} บาท", [f"{num(t1 * n2)} บาท", f"{num(t1 + n2)} บาท", f"{num(t2 + pr)} บาท"]), f"{{{n1}/{t1}}} = {{{n2}/x}} → x = {num(t2)} บาท")


def fuel(r):
    L1 = r.randint(3, 12); kmpl = r.randint(10, 18); L2 = r.randint(4, 30)
    d1, d2 = L1 * kmpl, L2 * kmpl
    if L1 == L2:
        return None
    return ("ปานกลาง", f"รถยนต์ใช้น้ำมัน {L1} ลิตร แล่นได้ {d1} กิโลเมตร ถ้าแล่นเป็นระยะทาง {d2} กิโลเมตร จะใช้น้ำมันกี่ลิตร",
            distinct(f"{L2} ลิตร", [f"{L2 + 2} ลิตร", f"{d2 // L1} ลิตร", f"{L2 * 2} ลิตร"]), f"{{{L1}/{d1}}} = {{x/{d2}}} → x = {L2} ลิตร")


def currency(r):
    rate = r.choice([32, 33, 34, 35, 36]); usd = r.randint(5, 200)
    k = r.choice([0, 1])
    if k == 0:
        return ("ปานกลาง", f"อัตราแลกเปลี่ยน 1 ดอลลาร์สหรัฐเท่ากับ {rate} บาท เงิน {num(usd * rate)} บาท แลกเป็นเงินดอลลาร์สหรัฐได้กี่ดอลลาร์",
                distinct(f"{usd} ดอลลาร์", [f"{usd + 5} ดอลลาร์", f"{num(usd * rate * rate)} ดอลลาร์", f"{usd * 2} ดอลลาร์"]), f"{num(usd * rate)} ÷ {rate} = {usd} ดอลลาร์")
    return ("ง่าย", f"อัตราแลกเปลี่ยน 1 ดอลลาร์สหรัฐเท่ากับ {rate} บาท เงิน {usd} ดอลลาร์สหรัฐ แลกเป็นเงินไทยได้กี่บาท",
            distinct(f"{num(usd * rate)} บาท", [f"{num(usd + rate)} บาท", f"{num(usd * rate // 10)} บาท", f"{num(usd * (rate + 1))} บาท"]), f"{usd} × {rate} = {num(usd * rate)} บาท")


def shadow(r):
    h = r.randint(1, 4); s = r.randint(2, 6); k = r.randint(2, 8)
    if h == s:
        return None
    return ("ยาก", f"เสาสูง {h} เมตร มีเงายาว {s} เมตร ในเวลาเดียวกันต้นไม้มีเงายาว {s * k} เมตร ต้นไม้สูงกี่เมตร",
            distinct(f"{h * k} เมตร", [f"{s * k * s // h if s * k * s % h == 0 else s * k + h} เมตร", f"{h + s * k - s} เมตร", f"{h * k + 1} เมตร"]),
            f"ความสูงต่อความยาวเงาเป็นสัดส่วนกัน {{{h}/{s}}} = {{x/{s * k}}} → x = {h * k} เมตร")


CONV = [("1 นิ้ว ยาวประมาณ 2.54 เซนติเมตร", "นิ้ว", "เซนติเมตร", Fr("2.54")), ("1 ไมล์ ยาวประมาณ 1.6 กิโลเมตร", "ไมล์", "กิโลเมตร", Fr("1.6")),
        ("1 ฟุต ยาวประมาณ 30.48 เซนติเมตร", "ฟุต", "เซนติเมตร", Fr("30.48")), ("1 กิโลกรัม หนักประมาณ 2.2 ปอนด์", "กิโลกรัม", "ปอนด์", Fr("2.2")),
        ("1 ไร่ เท่ากับ 400 ตารางวา", "ไร่", "ตารางวา", Fr(400)), ("1 วา เท่ากับ 2 เมตร", "วา", "เมตร", Fr(2))]


def convert(r):
    t, a, b, f_ = r.choice(CONV); n = r.choice([2, 3, 4, 5, 8, 10, 12, 15, 20, 25, 32, 50])
    v = n * f_
    return ("ปานกลาง", f"กำหนด {t} {n} {a} เท่ากับกี่{b}",
            distinct(f"{dec(v)} {b}", [f"{dec(v / 10)} {b}", f"{dec(n / f_, 2)} {b}", f"{dec(v + f_)} {b}"]), f"{{1/{dec(f_)}}} = {{{n}/x}} → x = {n} × {dec(f_)} = {dec(v)} {b}")


def direct(r):
    good = r.choice(["จำนวนสมุดที่ซื้อกับเงินที่ต้องจ่าย เมื่อสมุดราคาเล่มละเท่ากัน", "ระยะทางที่รถแล่นกับปริมาณน้ำมันที่ใช้ เมื่อแล่นด้วยอัตราสิ้นเปลืองคงที่",
                     "จำนวนชั่วโมงทำงานกับค่าจ้าง เมื่อได้ค่าจ้างชั่วโมงละเท่ากัน", "ความยาวของด้านรูปสี่เหลี่ยมจัตุรัสกับความยาวรอบรูป"])
    bads = ["อายุของคนกับส่วนสูง", "จำนวนคนงานกับเวลาที่ใช้ทำงานชิ้นเดียวกันให้เสร็จ", "ความยาวของด้านรูปสี่เหลี่ยมจัตุรัสกับพื้นที่",
            "จำนวนนักเรียนในห้องกับคะแนนสอบเฉลี่ย", "อัตราเร็วของรถกับเวลาที่ใช้เดินทางระยะทางเดิม"]
    return ("ยาก", "ข้อใดแสดงปริมาณสองปริมาณที่เป็นสัดส่วนกันโดยตรง", [good] + r.sample(bads, 3),
            "ปริมาณที่เป็นสัดส่วนโดยตรงมีอัตราส่วนคงที่ เมื่อปริมาณหนึ่งเพิ่มเป็น 2 เท่า อีกปริมาณก็เพิ่มเป็น 2 เท่า")


# ---------- 2.3
def frac2pct(r):
    d = r.choice([2, 4, 5, 8, 10, 20, 25, 40, 50]); n = r.randint(1, d - 1)
    x = Fr(n, d)
    if x.denominator != d:
        return None
    v = x * 100
    return ("ง่าย", f"{fr(x)} เขียนในรูปร้อยละได้ตามข้อใด", distinct(f"{dec(v)}%", [f"{dec(v / 10)}%", f"{n}{d}%", f"{dec(v * 10)}%", f"{dec(x)}%"]),
            f"{fr(x)} = {{x/100}} → x = {dec(v)} ดังนั้น {fr(x)} = {dec(v)}%")


def pct_of(r):
    p_ = r.choice([5, 10, 12, 15, 20, 25, 30, 35, 40, 45, 60, 75, 80]); n = r.choice(range(20, 2001, 20))
    v = Fr(p_ * n, 100)
    return ("ง่าย", f"{p_}% ของ {num(n)} เท่ากับเท่าใด", distinct(dec(v), [dec(v * 10), dec(v / 10), dec(n - v), dec(Fr(n * 100, p_))]), f"{{{p_}/100}} × {num(n)} = {dec(v)}")


def what_pct(r):
    whole = r.choice([20, 25, 40, 50, 60, 80, 120, 150, 200, 250, 400]); p_ = r.choice([5, 10, 15, 20, 25, 30, 40, 50, 60, 75, 80])
    part = Fr(whole * p_, 100)
    if part.denominator != 1:
        return None
    return ("ปานกลาง", f"{int(part)} คิดเป็นร้อยละเท่าใดของ {whole}", distinct(f"{p_}%", [f"{dec(Fr(whole * 100, int(part)))}%", f"{int(part)}%", f"{100 - p_}%"]),
            f"{{{int(part)}/{whole}}} × 100 = {p_}%")


def whole_from(r):
    p_ = r.choice([20, 25, 40, 50, 60, 70, 75, 80, 90]); whole = r.choice([40, 50, 60, 80, 100, 120, 200, 250]); part = Fr(whole * p_, 100)
    if part.denominator != 1:
        return None
    return ("ปานกลาง", f"นักเรียนสอบได้ {int(part)} คะแนน คิดเป็น {p_}% ของคะแนนเต็ม คะแนนเต็มคือกี่คะแนน",
            distinct(f"{whole} คะแนน", [f"{dec(part * p_ / 100)} คะแนน", f"{int(part) + p_} คะแนน", f"{whole + 10} คะแนน"]), f"{{{p_}/100}} = {{{int(part)}/x}} → x = {whole} คะแนน")


def change(r):
    base = r.choice(range(200, 2001, 50)); p_ = r.choice([5, 10, 12, 15, 20, 25, 30, 40]); up = r.random() < 0.5
    delta = Fr(base * p_, 100)
    if delta.denominator != 1:
        return None
    v = base + delta if up else base - delta
    ctx = r.choice(["จำนวนนักเรียนของโรงเรียน", "จำนวนผู้เข้าชมงาน", "จำนวนต้นไม้ในสวน"])
    return ("ปานกลาง", f"ปีที่แล้ว{ctx}เป็น {num(base)} ปีนี้{'เพิ่มขึ้น' if up else 'ลดลง'} {p_}% ปีนี้{ctx}เป็นเท่าใด",
            distinct(num(int(v)), [num(int(base - delta if up else base + delta)), num(int(delta)), num(base + p_ if up else base - p_)]),
            f"{'เพิ่มขึ้น' if up else 'ลดลง'} {{{p_}/100}} × {num(base)} = {int(delta)} จึงเป็น {num(int(v))}")


def pct_chg(r):
    old = r.choice([40, 50, 80, 100, 120, 150, 200, 250, 400]); p_ = r.choice([10, 20, 25, 30, 40, 50, 60, 75]); up = r.random() < 0.5
    new = Fr(old * (100 + (p_ if up else -p_)), 100)
    if new.denominator != 1:
        return None
    return ("ยาก", f"ราคาสินค้าเปลี่ยนจาก {old} บาท เป็น {int(new)} บาท ราคา{'เพิ่มขึ้น' if up else 'ลดลง'}ร้อยละเท่าใด",
            distinct(f"{p_}%", [f"{dec(Fr(abs(int(new) - old) * 100, int(new)), 2)}%", f"{abs(int(new) - old)}%", f"{100 - p_}%"]),
            f"เปลี่ยนไป {abs(int(new) - old)} บาท คิดเป็น {{{abs(int(new) - old)}/{old}}} × 100 = {p_}% ของราคาเดิม")


# ---------- 2.4
def profit_pct(r):
    cost = r.choice(range(100, 5001, 50)); p_ = r.choice([5, 10, 15, 20, 25, 30, 40, 50]); gain = r.random() < 0.7
    d = Fr(cost * p_, 100)
    if d.denominator != 1:
        return None
    sell = cost + d if gain else cost - d
    return ("ปานกลาง", f"ซื้อสินค้ามาราคา {num(cost)} บาท ขายไป {num(int(sell))} บาท {'ได้กำไร' if gain else 'ขาดทุน'}กี่เปอร์เซ็นต์ของราคาทุน",
            distinct(f"{p_}%", [f"{dec(Fr(int(d) * 100, int(sell)), 2)}%", f"{int(d)}%" if int(d) != p_ else f"{p_ + 5}%", f"{100 - p_}%"]),
            f"{'กำไร' if gain else 'ขาดทุน'} {int(d)} บาท คิดเป็น {{{int(d)}/{num(cost)}}} × 100 = {p_}% ของราคาทุน")


def discount(r):
    price = r.choice(range(100, 5001, 50)); p_ = r.choice([5, 10, 15, 20, 25, 30, 40, 50])
    d = Fr(price * p_, 100)
    if d.denominator != 1:
        return None
    return ("ปานกลาง", f"สินค้าติดราคา {num(price)} บาท ลดราคา {p_}% ลูกค้าต้องจ่ายเงินกี่บาท",
            distinct(f"{num(price - int(d))} บาท", [f"{num(int(d))} บาท", f"{num(price - p_)} บาท", f"{num(price + int(d))} บาท"]), f"ส่วนลด {{{p_}/100}} × {num(price)} = {num(int(d))} บาท จ่าย {num(price - int(d))} บาท")


def cost_from_sell(r):
    cost = r.choice(range(100, 3001, 20)); p_ = r.choice([10, 15, 20, 25, 30, 40]); sell = Fr(cost * (100 + p_), 100)
    if sell.denominator != 1:
        return None
    return ("ยาก", f"ขายสินค้าได้เงิน {num(int(sell))} บาท ได้กำไร {p_}% ของราคาทุน ราคาทุนเป็นเท่าใด",
            distinct(f"{num(cost)} บาท", [f"{dec(sell * (100 - p_) / 100)} บาท", f"{num(int(sell) - p_)} บาท", f"{dec(sell * Fr(100 + p_, 100))} บาท"]),
            f"ทุน 100 บาท ขาย {100 + p_} บาท {{100/{100 + p_}}} = {{x/{num(int(sell))}}} → x = {num(cost)} บาท")


def interest(r):
    P = r.choice(range(5000, 100001, 5000)); rt = r.choice([Fr(1), Fr(3, 2), Fr(2), Fr(5, 2), Fr(3), Fr(4), Fr(1, 2)]); y = r.choice([1, 2, 3])
    I = P * rt * y / 100
    return ("ปานกลาง", f"ฝากเงิน {num(P)} บาท อัตราดอกเบี้ย {dec(rt)}% ต่อปี (ดอกเบี้ยคงต้น ไม่หักภาษี) เมื่อครบ {y} ปี ได้ดอกเบี้ยกี่บาท",
            distinct(f"{dec(I)} บาท", [f"{dec(I * 10)} บาท", f"{dec(I / y)} บาท" if y > 1 else f"{dec(I / 10)} บาท", f"{dec(P + I)} บาท"]),
            f"ดอกเบี้ย = {num(P)} × {{{dec(rt)}/100}} × {y} = {dec(I)} บาท")


def vat(r):
    price = r.choice(range(100, 20001, 100)); v = Fr(price * 7, 100)
    return ("ปานกลาง", f"ซื้อสินค้าราคา {num(price)} บาท ต้องเสียภาษีมูลค่าเพิ่ม 7% ต้องจ่ายเงินทั้งหมดกี่บาท",
            distinct(f"{dec(price + v)} บาท", [f"{dec(v)} บาท", f"{dec(price + 7)} บาท", f"{dec(price - v)} บาท"]), f"ภาษี {{7/100}} × {num(price)} = {dec(v)} บาท รวม {dec(price + v)} บาท")


def successive(r):
    base = r.choice(range(1000, 10001, 500)); a, b = r.choice([(10, 10), (20, 10), (10, 20), (20, 20), (15, 10), (30, 10)]); kind = r.choice(["ลด", "เพิ่ม"])
    if kind == "ลด":
        v = Fr(base) * (100 - a) / 100 * (100 - b) / 100; naive = Fr(base) * (100 - a - b) / 100
        q = f"สินค้าราคา {num(base)} บาท ลดราคา {a}% แล้วลดซ้ำอีก {b}% จากราคาที่ลดแล้ว ราคาสุดท้ายเป็นเท่าใด"
        e = f"{num(base)} × {dec(Fr(100 - a, 100))} × {dec(Fr(100 - b, 100))} = {dec(v)} บาท (ไม่เท่ากับลด {a + b}% ครั้งเดียว)"
    else:
        v = Fr(base) * (100 + a) / 100 * (100 + b) / 100; naive = Fr(base) * (100 + a + b) / 100
        q = f"ประชากรของหมู่บ้านมี {num(base)} คน ปีแรกเพิ่มขึ้น {a}% ปีที่สองเพิ่มขึ้นอีก {b}% ของจำนวนในปีนั้น เมื่อสิ้นปีที่สองมีประชากรกี่คน"
        e = f"{num(base)} × {dec(Fr(100 + a, 100))} × {dec(Fr(100 + b, 100))} = {dec(v)} คน (การเพิ่มแต่ละครั้งคิดจากจำนวนใหม่)"
    if v.denominator != 1:
        return None
    u = " บาท" if kind == "ลด" else " คน"
    return ("ยาก", q, distinct(f"{dec(v)}{u}", [f"{dec(naive)}{u}", f"{dec(Fr(base) * (100 - a if kind == 'ลด' else 100 + a) / 100)}{u}", f"{dec(v + 100)}{u}"]), e)


def depreciation(r):
    base = r.choice(range(100000, 1000001, 50000)); p_ = r.choice([10, 15, 20]); y = 2
    v = Fr(base) * ((100 - p_) / Fr(100)) ** y
    if v.denominator != 1:
        return None
    return ("ยาก", f"รถยนต์ราคา {num(base)} บาท มีมูลค่าลดลงปีละ {p_}% ของมูลค่าในปีนั้น เมื่อผ่านไป 2 ปี มีมูลค่าเท่าใด",
            distinct(f"{num(int(v))} บาท", [f"{num(int(base * (100 - 2 * p_) / 100))} บาท", f"{num(int(base * (100 - p_) / 100))} บาท", f"{num(int(base * 2 * p_ / 100))} บาท"]),
            f"ปีที่ 1 เหลือ {num(base)} × {dec(Fr(100 - p_, 100))} = {num(int(base * (100 - p_) / 100))} บาท ปีที่ 2 เหลือ {num(int(v))} บาท")


def compare_shop(r):
    price = r.choice(range(500, 5001, 100)); a = r.choice([25, 30, 35]); b1, b2 = r.choice([(20, 10), (15, 15), (20, 15), (10, 20)])
    A = Fr(price) * (100 - a) / 100; B = Fr(price) * (100 - b1) / 100 * (100 - b2) / 100
    if A.denominator != 1 or B.denominator != 1 or A == B:
        return None
    diff = abs(A - B); cheap = "ร้าน ก" if A < B else "ร้าน ข"; other = "ร้าน ข" if cheap == "ร้าน ก" else "ร้าน ก"
    return ("ยาก", f"สินค้าราคาเดิม {num(price)} บาทเท่ากัน ร้าน ก ลดราคา {a}% ร้าน ข ลดราคา {b1}% แล้วลดซ้ำอีก {b2}% ข้อใดถูกต้อง",
            [f"{cheap}ถูกกว่า{other} {num(int(diff))} บาท", f"{other}ถูกกว่า{cheap} {num(int(diff))} บาท", "ทั้งสองร้านราคาเท่ากัน", f"{cheap}ถูกกว่า{other} {num(int(diff) + 50)} บาท"],
            f"ร้าน ก จ่าย {num(int(A))} บาท ร้าน ข จ่าย {num(int(B))} บาท {cheap}ถูกกว่า {num(int(diff))} บาท")


run([(T1, None, 4, ratio_simplify), (T1, None, 3, equiv), (T1, None, 2, three), (T1, None, 3, divide), (T1, None, 3, missing_r),
     (T1, None, 2, scale), (T1, None, 1, ratio_change),
     (T2, None, 2, is_prop), (T2, None, 3, solve_prop), (T2, None, 2, unitprice), (T2, None, 2, fuel), (T2, None, 2, currency),
     (T2, None, 1, shadow), (T2, None, 2, convert), (T2, None, 1, direct),
     (T3, None, 2, frac2pct), (T3, None, 3, pct_of), (T3, None, 2, what_pct), (T3, None, 2, whole_from), (T3, None, 2, change), (T3, None, 2, pct_chg),
     (T4, None, 2, profit_pct), (T4, None, 2, discount), (T4, None, 2, cost_from_sell), (T4, None, 2, interest), (T4, None, 1, vat),
     (T4, None, 2, successive), (T4, None, 1, depreciation), (T4, None, 1, compare_shop)], 116, seed=22)
