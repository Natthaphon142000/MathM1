from gen_core import *
from svgkit import *
import core

core.chapter("เล่ม 2", "บทที่ 3 กราฟและความสัมพันธ์เชิงเส้น", "ค 1.3 ม.1/2")
I2, I3 = "ค 1.3 ม.1/2", "ค 1.3 ม.1/3"
T1, T2, T3 = "3.1 คู่อันดับและกราฟของคู่อันดับ", "3.2 กราฟและการนำไปใช้", "3.3 ความสัมพันธ์เชิงเส้น"
LET = "ABCDEFGHKLMN"


def pt(x, y):
    return f"({x}, {y})"


def rand_pts(r, n):
    pts = set()
    while len(pts) < n:
        x, y = r.randint(-5, 5), r.randint(-4, 4)
        if (x, y) != (0, 0):
            pts.add((x, y))
    names = r.sample(LET, n)
    return [(x, y, nm) for (x, y), nm in zip(pts, names)]


def read_pt(r):
    P = rand_pts(r, 5); x, y, nm = r.choice(P)
    opts = distinct(pt(x, y), [pt(y, x), pt(-x, y), pt(x, -y), pt(-x, -y)])
    return ("ง่าย", f"จากกราฟ จุด {nm} มีพิกัดตามข้อใด", opts, f"จุด {nm} อยู่ห่างจากแกน Y ไปทาง{'ขวา' if x > 0 else 'ซ้าย'} {abs(x)} หน่วย และอยู่{'เหนือ' if y > 0 else 'ใต้'}แกน X {abs(y)} หน่วย จึงมีพิกัด {pt(x, y)}".replace("ไปทางซ้าย 0", "").replace("ไปทางขวา 0", ""),
            coord_plane(-5, 5, -4, 4, points=P, unit=28))


def which_pt(r):
    P = rand_pts(r, 4); x, y, nm = r.choice(P)
    names = [p_[2] for p_ in P]
    return ("ง่าย", f"จากกราฟ จุดใดมีพิกัดเป็น {pt(x, y)}", [f"จุด {nm}"] + [f"จุด {n}" for n in names if n != nm],
            f"จาก (0, 0) เลื่อนไปตามแกน X {x} หน่วย และตามแกน Y {y} หน่วย พบจุด {nm}", coord_plane(-5, 5, -4, 4, points=P, unit=28))


def quadrant(r):
    x, y = r.choice([1, -1]) * r.randint(1, 50), r.choice([1, -1]) * r.randint(1, 50)
    q = 1 if x > 0 and y > 0 else 2 if x < 0 < y else 3 if x < 0 and y < 0 else 4
    return ("ง่าย", f"จุด {pt(x, y)} อยู่ในจตุภาคใด", [f"จตุภาคที่ {q}"] + [f"จตุภาคที่ {k}" for k in (1, 2, 3, 4) if k != q],
            f"พิกัด x เป็น{'บวก' if x > 0 else 'ลบ'} และพิกัด y เป็น{'บวก' if y > 0 else 'ลบ'} จุดจึงอยู่ในจตุภาคที่ {q}")


def on_axis(r):
    ax = r.choice(["X", "Y"]); k = r.randint(1, 9) * r.choice([1, -1])
    good = pt(k, 0) if ax == "X" else pt(0, k)
    bads = [pt(0, k) if ax == "X" else pt(k, 0), pt(k, k), pt(k, -k + (1 if k == 1 else 0) or 1)]
    return ("ง่าย", f"จุดใดอยู่บนแกน {ax}", distinct(good, bads, lambda: pt(r.randint(1, 5), r.randint(1, 5))),
            f"จุดบนแกน {ax} มีพิกัด{'บนแกน Y' if ax == 'X' else 'บนแกน X'} เป็น 0 จึงเป็น {good}")


def dist(r):
    a, b = sorted(r.sample(range(-9, 10), 2)); c = r.randint(-9, 9)
    hor = r.random() < 0.5
    A, B = (pt(a, c), pt(b, c)) if hor else (pt(c, a), pt(c, b))
    v = b - a
    return ("ปานกลาง", f"จุด P{A} และจุด Q{B} อยู่ห่างกันกี่หน่วย", distinct(f"{v} หน่วย", [f"{abs(a + b)} หน่วย" if abs(a + b) != v else f"{v + 2} หน่วย", f"{v + 1} หน่วย", f"{abs(c) + v} หน่วย" if c else f"{v - 1} หน่วย"]),
            f"จุดทั้งสองมีพิกัด {'y' if hor else 'x'} เท่ากัน ระยะห่าง = {b} - {p(a)} = {v} หน่วย")


def rect_area(r):
    x1, x2 = sorted(r.sample(range(-5, 5), 2)); y1, y2 = sorted(r.sample(range(-2, 5), 2))
    w, h = x2 - x1, y2 - y1; A = w * h
    P = [(x1, y2, "A"), (x2, y2, "B"), (x2, y1, "C"), (x1, y1, "D")]
    k = r.choice(["area", "peri"])
    v = A if k == "area" else 2 * (w + h)
    unit = "ตารางหน่วย" if k == "area" else "หน่วย"
    return ("ปานกลาง", f"จากกราฟ รูปสี่เหลี่ยมผืนผ้า ABCD มี{'พื้นที่' if k == 'area' else 'ความยาวรอบรูป'}กี่{unit}",
            distinct(f"{v} {unit}", [f"{2 * (w + h) if k == 'area' else A} {unit}", f"{v + w} {unit}", f"{(w + 1) * (h + 1)} {unit}"]),
            f"AB ยาว {x2} - {p(x1)} = {w} หน่วย BC ยาว {y2} - {p(y1)} = {h} หน่วย {'พื้นที่ = ' + str(w) + ' × ' + str(h) if k == 'area' else 'ความยาวรอบรูป = 2(' + str(w) + ' + ' + str(h) + ')'} = {v} {unit}",
            coord_plane(-5, 5, -3, 5, points=P, polygons=[([(a, b) for a, b, _ in P], BLUE)], unit=26))


def tri_area(r):
    x1, x2 = sorted(r.sample(range(-4, 6), 2)); yb = r.randint(-3, 0); yt = r.randint(yb + 2, 5); xt = r.randint(-4, 5)
    base, h = x2 - x1, yt - yb; A = Fr(base * h, 2)
    P = [(x1, yb, "P"), (x2, yb, "Q"), (xt, yt, "R")]
    return ("ยาก", "จากกราฟ รูปสามเหลี่ยม PQR มีพื้นที่กี่ตารางหน่วย", distinct(f"{dec(A)} ตารางหน่วย", [f"{base * h} ตารางหน่วย", f"{base + h} ตารางหน่วย", f"{dec(A + 1)} ตารางหน่วย"]),
            f"ฐาน PQ ยาว {base} หน่วย สูง {h} หน่วย พื้นที่ = {{1/2}} × {base} × {h} = {dec(A)} ตารางหน่วย",
            coord_plane(-5, 6, -4, 5, points=P, polygons=[([(a, b) for a, b, _ in P], GREEN)], unit=26))


def transform(r):
    x, y = r.randint(-8, 8), r.randint(-8, 8)
    if x == 0 or y == 0:
        return None
    k = r.choice(["rx", "ry", "tr"])
    if k == "rx":
        v = pt(x, -y); q = f"สะท้อนจุด A{pt(x, y)} ข้ามแกน X ได้จุดใหม่มีพิกัดเท่าใด"; e = "สะท้อนข้ามแกน X พิกัด y เปลี่ยนเครื่องหมาย"
    elif k == "ry":
        v = pt(-x, y); q = f"สะท้อนจุด A{pt(x, y)} ข้ามแกน Y ได้จุดใหม่มีพิกัดเท่าใด"; e = "สะท้อนข้ามแกน Y พิกัด x เปลี่ยนเครื่องหมาย"
    else:
        dx, dy = r.randint(1, 7) * r.choice([1, -1]), r.randint(1, 7) * r.choice([1, -1])
        v = pt(x + dx, y + dy)
        q = f"เลื่อนจุด A{pt(x, y)} ไปทาง{'ขวา' if dx > 0 else 'ซ้าย'} {abs(dx)} หน่วย และเลื่อน{'ขึ้น' if dy > 0 else 'ลง'} {abs(dy)} หน่วย ได้จุดใหม่มีพิกัดเท่าใด"
        e = f"พิกัด x เป็น {x} {'+' if dx > 0 else '-'} {abs(dx)} = {x + dx} และพิกัด y เป็น {y} {'+' if dy > 0 else '-'} {abs(dy)} = {y + dy}"
    return ("ปานกลาง", q, distinct(v, [pt(-x, -y), pt(y, x), pt(x, -y), pt(-x, y)]), f"{e} ได้ {v}")


# ---------------- 3.2
def walk_graph(r):
    sp1 = r.choice([40, 50, 60, 80, 100]); t1 = r.choice([10, 20]); rest = r.choice([10, 20]); sp2 = r.choice([40, 50, 60, 80])
    xs = [0, 10, 20, 30, 40, 50, 60]
    ys = []
    for t in xs:
        if t <= t1:
            ys.append(sp1 * t)
        elif t <= t1 + rest:
            ys.append(sp1 * t1)
        else:
            ys.append(sp1 * t1 + sp2 * (t - t1 - rest))
    ymax = ((max(ys) + 399) // 400) * 400; step = ymax // 8 if ymax >= 800 else 100
    who = r.choice(["นิด", "ต้น", "ฝน", "โอ๊ต"])
    g = line_graph(xs, [(ys, BLUE)], ymax, step, title=f"ระยะทางที่{who}เดินจากบ้าน", xtitle="เวลา (นาที)", ytitle="ระยะทาง (เมตร)", xnumeric=True, h=300)
    k = r.choice(["read", "rest", "speed", "total"])
    if k == "read":
        i = r.randrange(1, 7); v = ys[i]
        return ("ง่าย", f"จากกราฟ เมื่อเวลาผ่านไป {xs[i]} นาที {who}อยู่ห่างจากบ้านกี่เมตร", distinct(f"{num(v)} เมตร", [f"{num(ys[i - 1])} เมตร", f"{num(v + step)} เมตร", f"{xs[i]} เมตร"]),
                f"อ่านกราฟที่เวลา {xs[i]} นาที ได้ระยะทาง {num(v)} เมตร", g)
    if k == "rest":
        c = f"นาทีที่ {t1} ถึงนาทีที่ {t1 + rest}"
        return ("ปานกลาง", f"จากกราฟ ช่วงเวลาใดที่{who}หยุดพัก", distinct(c, [f"นาทีที่ 0 ถึงนาทีที่ {t1}", f"นาทีที่ {t1 + rest} ถึงนาทีที่ 60", f"นาทีที่ {t1 + 10} ถึงนาทีที่ {t1 + rest + 10}"]),
                "ช่วงที่กราฟขนานกับแกนนอน ระยะทางไม่เปลี่ยน คือช่วงที่หยุดพัก", g)
    if k == "speed":
        return ("ยาก", f"จากกราฟ ช่วงหลังหยุดพัก {who}เดินด้วยอัตราเร็วกี่เมตรต่อนาที", distinct(f"{sp2} เมตรต่อนาที", [f"{sp1} เมตรต่อนาที" if sp1 != sp2 else f"{sp2 + 20} เมตรต่อนาที", f"{sp2 * 10} เมตรต่อนาที", f"{round(ys[-1] / 60)} เมตรต่อนาที"]),
                f"หลังหยุดพัก ระยะทางเพิ่มขึ้นจาก {num(ys[xs.index(t1 + rest)])} เป็น {num(ys[-1])} เมตร ใน {60 - t1 - rest} นาที อัตราเร็ว = {sp2} เมตรต่อนาที", g)
    walk = 60 - rest; av = Fr(ys[-1], walk)
    if av.denominator != 1:
        return None
    return ("ยาก", f"จากกราฟ {who}เดินด้วยอัตราเร็วเฉลี่ยกี่เมตรต่อนาทีในช่วงที่เดิน (ไม่นับช่วงหยุดพัก)",
            distinct(f"{int(av)} เมตรต่อนาที", [f"{dec(Fr(ys[-1], 60), 1)} เมตรต่อนาที", f"{sp1} เมตรต่อนาที" if sp1 != int(av) else f"{int(av) + 10} เมตรต่อนาที", f"{ys[-1] // 10} เมตรต่อนาที"]),
            f"เดินจริง {walk} นาที ได้ระยะทาง {num(ys[-1])} เมตร อัตราเร็วเฉลี่ย = {num(ys[-1])} ÷ {walk} = {int(av)} เมตรต่อนาที", g)


def temp_graph(r):
    times = ["6:00", "8:00", "10:00", "12:00", "14:00", "16:00", "18:00"]
    base = r.randint(18, 26); incs = r.sample([1, 2, 3, 4, 5, 6], 4)
    ys = [base]
    for d in incs:
        ys.append(ys[-1] + d)
    ys.append(ys[-1] - r.randint(2, 5)); ys.append(ys[-2] - r.randint(5, 9))
    lo = (min(ys) // 5) * 5; hi = (max(ys) // 5 + 1) * 5
    g = line_graph(times, [(ys, RED)], hi, 5, title="อุณหภูมิในวันหนึ่ง", xtitle="เวลา (นาฬิกา)", ytitle="อุณหภูมิ (°C)", ymin=lo, h=290)
    k = r.choice(["max", "inc", "diff"])
    if k == "max":
        i = ys.index(max(ys))
        return ("ง่าย", "จากกราฟ อุณหภูมิสูงสุดของวันเป็นเท่าใด", distinct(f"{ys[i]} °C", [f"{ys[i - 1]} °C", f"{min(ys)} °C", f"{ys[i] + 5} °C"]), f"จุดสูงสุดของกราฟอยู่ที่ {ys[i]} °C เวลา {times[i]} น.", g)
    if k == "inc":
        d = [ys[i + 1] - ys[i] for i in range(4)]; i = d.index(max(d))
        c = f"{times[i]} – {times[i + 1]} น."
        others = [f"{times[j]} – {times[j + 1]} น." for j in range(6) if j != i]
        return ("ปานกลาง", "จากกราฟ ช่วงเวลาใดที่อุณหภูมิเพิ่มขึ้นมากที่สุด", distinct(c, r.sample(others, len(others))),
                "อุณหภูมิที่เพิ่มขึ้นแต่ละช่วง " + ", ".join(f"{times[j]}–{times[j + 1]} น. เพิ่ม {d[j]} °C" for j in range(4)) + f" ช่วง {c} เพิ่มมากที่สุด", g)
    v = max(ys) - min(ys)
    return ("ปานกลาง", "จากกราฟ อุณหภูมิสูงสุดและต่ำสุดของวันต่างกันกี่องศาเซลเซียส", distinct(f"{v} °C", [f"{max(ys) - ys[0]} °C", f"{v + 2} °C", f"{max(ys)} °C"]),
            f"สูงสุด {max(ys)} °C ต่ำสุด {min(ys)} °C ต่างกัน {v} °C", g)


def tank_graph(r):
    start = r.choice([400, 500, 600, 800, 900, 1000]); rate = r.choice([20, 25, 40, 50, 60, 75, 100])
    xs = [0, 2, 4, 6, 8]; ys = [start - rate * x for x in xs]
    if ys[-1] < 0:
        return None
    g = line_graph(xs, [(ys, GREEN)], start + 100, 100 if start <= 600 else 200, title="ปริมาณน้ำในถังเมื่อเปิดก๊อกปล่อยน้ำออก", xtitle="เวลา (นาที)", ytitle="ปริมาณน้ำ (ลิตร)", xnumeric=True, h=290)
    k = r.choice(["rate", "empty"])
    if k == "rate":
        return ("ปานกลาง", "จากกราฟ น้ำไหลออกจากถังนาทีละกี่ลิตร", distinct(f"{rate} ลิตร", [f"{rate * 2} ลิตร", f"{start // 10} ลิตร", f"{rate + 10} ลิตร"]),
                f"ทุก 2 นาที น้ำลดลง {2 * rate} ลิตร จึงไหลออกนาทีละ {rate} ลิตร", g)
    t = Fr(start, rate)
    return ("ยาก", "จากกราฟ ถ้าน้ำไหลออกในอัตราเดิม น้ำในถังจะหมดเมื่อเวลาผ่านไปกี่นาที", distinct(f"{dec(t)} นาที", [f"{dec(t + 2)} นาที", "8 นาที", f"{dec(t * 2)} นาที"]),
            f"เริ่มมีน้ำ {start} ลิตร ไหลออกนาทีละ {rate} ลิตร ใช้เวลา {start} ÷ {rate} = {dec(t)} นาที", g)


def park_graph(r):
    first, nxt = r.choice([(10, 10), (20, 10), (20, 15), (30, 10), (15, 10), (30, 20)])
    cost = [first + nxt * i for i in range(5)]
    segs = [(i, cost[i], i + 1, cost[i], BLUE) for i in range(5)]
    pts = [(i, cost[i], "", "#ffffff") for i in range(5)] + [(i + 1, cost[i], "", BLUE) for i in range(5)]
    ym = ((cost[-1] + 19) // 20) * 20
    g = coord_plane(0, 5, 0, ym, unit=64, uy=24, ystep=10 if ym <= 80 else 20, segments=segs, points=pts, xlabel="ชั่วโมง", ylabel="ค่าจอด (บาท)", title="อัตราค่าจอดรถ")
    g = g.replace('r="5" fill="#ffffff"/>', 'r="5" fill="#ffffff" stroke="#2563eb" stroke-width="2"/>')
    h = r.randint(0, 4); m = r.choice([10, 20, 30, 40, 50])
    v = cost[h]
    hs = f"{h} ชั่วโมง {m} นาที" if h else f"{m} นาที"
    return ("ปานกลาง", f"จากกราฟอัตราค่าจอดรถ (จุดทึบรวมค่านั้น จุดโปร่งไม่รวมค่านั้น) ถ้าจอดรถนาน {hs} ต้องจ่ายค่าจอดกี่บาท",
            distinct(f"{v} บาท", [f"{cost[h + 1] if h < 4 else v + nxt} บาท", f"{cost[h - 1] if h else v + 2 * nxt} บาท", f"{v + 5} บาท"]),
            f"เวลา {hs} อยู่ในช่วงมากกว่า {h} ถึง {h + 1} ชั่วโมง ซึ่งกราฟอยู่ที่ระดับ {v} บาท", g)


# ---------------- 3.3
def eqfmt(a, b):
    a_s = "" if a == 1 else "-" if a == -1 else str(a)
    s = f"y = {a_s}x"
    if b > 0:
        s += f" + {b}"
    elif b < 0:
        s += f" - {-b}"
    return s


def table_eq(r):
    a, b = r.choice([1, 2, 3, 4, 5, -1, -2, -3]), r.randint(-6, 8)
    x0 = r.randint(-2, 1); xs = [x0 + i for i in range(4)]; ys = [a * x + b for x in xs]
    c = eqfmt(a, b)
    return ("ปานกลาง", "จากตาราง ความสัมพันธ์ระหว่าง x และ y เขียนเป็นสมการได้ตามข้อใด\n x : " + ", ".join(map(str, xs)) + "\n y : " + ", ".join(map(str, ys)),
            distinct(c, [eqfmt(b if b not in (0,) else 1, a), eqfmt(a, -b) if b else eqfmt(a, 1), eqfmt(-a, b), eqfmt(a + 1, b - xs[0] if b - xs[0] != b else b + 1)]),
            f"เมื่อ x เพิ่มขึ้น 1 ค่า y เปลี่ยนไป {a} จึงอยู่ในรูป y = {a}x + b แทน x = {xs[0]}, y = {ys[0]} ได้ b = {b} ดังนั้น {c}")


def y_value(r):
    a, b = r.choice([2, 3, 4, 5, -2, -3, -4, 1, -1]), r.randint(-9, 9); x = r.randint(-6, 6)
    v = a * x + b
    return ("ง่าย", f"จากสมการ {eqfmt(a, b)} ถ้า x = {x} แล้ว y มีค่าเท่าใด", distinct(str(v), [str(a * x - b), str(-v), str(a + x + b)], lambda: str(v + r.choice([-2, 2]))),
            f"แทน x = {x} ได้ y = {a}({x}) {'+' if b >= 0 else '-'} {abs(b)} = {v}", "")


def on_line(r):
    a, b = r.choice([2, 3, -2, -3, 1, -1, 4]), r.randint(-6, 6); x = r.randint(-4, 5)
    y = a * x + b
    good = pt(x, y)
    return ("ปานกลาง", f"จุดใดอยู่บนกราฟของสมการ {eqfmt(a, b)}", distinct(good, [pt(y, x), pt(x, y + 1), pt(-x, y) if x else pt(1, y), pt(x + 1, y)]),
            f"แทน x = {x} ได้ y = {y} จึงได้จุด {good} อยู่บนกราฟ")


def intercept(r):
    a, b = r.choice([1, 2, -2, 3, -3, 4, -1]), r.choice([k for k in range(-12, 13) if k])
    ax = r.choice(["X", "Y"])
    if ax == "Y":
        c = pt(0, b); e = f"จุดตัดแกน Y มี x = 0 จะได้ y = {b}"
        bads = [pt(b, 0), pt(0, a), pt(0, -b)]
    else:
        xv = Fr(-b, a); c = f"({fr(xv)}, 0)"; e = f"จุดตัดแกน X มี y = 0 จะได้ 0 = {a}x {'+' if b > 0 else '-'} {abs(b)} → x = {fr(xv)}"
        bads = [f"({fr(-xv)}, 0)", pt(0, b), f"({fr(Fr(b, a))}, 0)" if Fr(b, a) != xv else pt(b, 0)]
    return ("ปานกลาง", f"กราฟของสมการ {eqfmt(a, b)} ตัดแกน {ax} ที่จุดใด", distinct(c, bads, lambda: pt(r.randint(-5, 5), 0)), e)


def graph_eq(r):
    a, b = r.choice([1, 2, -1, -2, 3, Fr(1, 2), Fr(-1, 2)]), r.randint(-3, 3)
    xs = [x for x in range(-4, 5) if (a * x + b).denominator == 1 and -3 <= a * x + b <= 5]
    if len(xs) < 2:
        return None
    P = [(x, int(a * x + b), "", BLUE) for x in xs[::max(1, len(xs) // 3)]][:3]
    g = coord_plane(-4, 4, -3, 5, lines_full=[(a, b, BLUE, "")], points=P, unit=26)
    def ef(a_, b_):
        a_ = Fr(a_)
        s = "y = " + ("" if a_ == 1 else "-" if a_ == -1 else fr(a_)) + "x"
        return s + (f" + {b_}" if b_ > 0 else f" - {-b_}" if b_ < 0 else "")
    c = ef(a, b)
    return ("ยาก" if Fr(a).denominator > 1 else "ปานกลาง", "จากกราฟ ข้อใดเป็นสมการของเส้นตรงนี้", distinct(c, [ef(-a, b), ef(a, -b) if b else ef(a, 1), ef(b if b else 2, a if Fr(a).denominator == 1 else 1), ef(2 * a, b)]),
            "กราฟผ่านจุด " + ", ".join(pt(x, y) for x, y, *_ in P) + f" ซึ่งสอดคล้องกับ {c}", g)


COST = [("ร้านเช่าจักรยานคิดค่าเช่าชั่วโมงละ {m} บาท และค่าแรกเข้า {b} บาท", "จำนวนชั่วโมงที่เช่า", "ชั่วโมง"),
        ("แท็กซี่คิดค่าโดยสารเริ่มต้น {b} บาท และกิโลเมตรละ {m} บาท", "ระยะทางที่เดินทาง (กิโลเมตร)", "กิโลเมตร"),
        ("ร้านถ่ายเอกสารคิดค่าสมาชิก {b} บาท และแผ่นละ {m} บาท", "จำนวนแผ่น", "แผ่น"),
        ("ช่างคิดค่าแรงวันละ {m} บาท และค่าเดินทางครั้งเดียว {b} บาท", "จำนวนวันทำงาน", "วัน"),
        ("ค่าบริการอินเทอร์เน็ตรายเดือน {b} บาท บวกค่าใช้งานเพิ่มชั่วโมงละ {m} บาท", "จำนวนชั่วโมงที่ใช้เพิ่ม", "ชั่วโมง")]


def cost_eq(r):
    t, xn, u = r.choice(COST); m = r.choice([2, 5, 10, 15, 20, 30, 40, 50, 300, 500]); b = r.choice([20, 30, 35, 50, 100, 150, 200])
    if "ช่าง" in t and m < 100:
        m = r.choice([300, 400, 500])
    k = r.choice(["eq", "solve", "val"])
    ctx = t.format(m=m, b=b)
    if k == "eq":
        return ("ปานกลาง", f"{ctx} ถ้า x แทน{xn} และ y แทนค่าใช้จ่ายทั้งหมด (บาท) ความสัมพันธ์ใดถูกต้อง",
                [f"y = {m}x + {b}", f"y = {b}x + {m}", f"y = {m + b}x", f"x = {m}y + {b}"], f"ค่าใช้จ่ายตาม{xn} คือ {m}x บาท รวมค่าคงที่ {b} บาท ได้ y = {m}x + {b}")
    x = r.randint(2, 20); y = m * x + b
    if k == "solve":
        return ("ยาก", f"{ctx} ถ้าจ่ายเงินทั้งหมด {num(y)} บาท {xn}เป็นเท่าใด",
                distinct(f"{x} {u}", [f"{dec(Fr(y, m), 1)} {u}", f"{x + 1} {u}", f"{dec(Fr(y, m + b), 1)} {u}"]), f"{num(y)} = {m}x + {b} → {m}x = {num(y - b)} → x = {x}")
    return ("ปานกลาง", f"{ctx} ถ้า{xn}เป็น {x} {u} ต้องจ่ายเงินทั้งหมดกี่บาท",
            distinct(f"{num(y)} บาท", [f"{num(m * x)} บาท", f"{num((m + b) * x)} บาท", f"{num(b * x + m)} บาท"]), f"y = {m}({x}) + {b} = {num(y)} บาท")


def break_even(r):
    m1, b1 = r.choice([(500, 200), (400, 300), (30, 50), (10, 40), (1, 0), (50, 100)]); dm = r.choice([1, 2, 5, 10, 20, 50, 100])
    m2 = m1 + dm
    x = Fr(b1, dm)
    if x.denominator != 1 or x <= 0:
        return None
    x = int(x)
    return ("ยาก", f"บริการ ก คิดค่าบริการ y = {m1}x + {b1} บาท บริการ ข คิด y = {m2}x บาท (x คือจำนวนหน่วยที่ใช้) ใช้บริการกี่หน่วยจึงจ่ายเท่ากัน",
            distinct(f"{x} หน่วย", [f"{x + 1} หน่วย", f"{b1} หน่วย" if b1 != x else f"{x + 2} หน่วย", f"{max(1, x - 1)} หน่วย", f"{x * 2} หน่วย"]),
            f"จ่ายเท่ากันเมื่อ {m1}x + {b1} = {m2}x → {dm}x = {b1} → x = {x} ซึ่งเป็นจุดที่กราฟทั้งสองตัดกัน")


def rearrange(r):
    A, B, C = r.choice([1, 2, 3, 4]), r.choice([1, 1, 2]), r.randint(2, 12)
    if B == 2 and (A % 2 or C % 2):
        return None
    a, b = -Fr(A, B), Fr(C, B)
    def ef(a_, b_):
        s = "y = " + ("" if a_ == 1 else "-" if a_ == -1 else fr(a_)) + "x"
        return s + (f" + {fr(b_)}" if b_ > 0 else f" - {fr(-b_)}" if b_ < 0 else "")
    c = ef(a, b)
    lhs = f"{'' if A == 1 else A}x + {'' if B == 1 else B}y = {C}"
    return ("ปานกลาง", f"สมการ {lhs} เขียนในรูป y = ax + b ได้ตามข้อใด", distinct(c, [ef(-a, b), ef(a, -b), ef(-a, -b)]),
            f"นำ {'' if A == 1 else A}x ลบออกทั้งสองข้าง{' แล้วหารด้วย ' + str(B) if B > 1 else ''} ได้ {c}")


def trend(r):
    a, b = r.choice([2, 3, -2, -3, 4, -4, 1, -1]), r.randint(-5, 5)
    c = f"เมื่อค่า x เพิ่มขึ้น 1 หน่วย ค่า y {'เพิ่มขึ้น' if a > 0 else 'ลดลง'} {abs(a)} หน่วย"
    w = [f"เมื่อค่า x เพิ่มขึ้น 1 หน่วย ค่า y {'ลดลง' if a > 0 else 'เพิ่มขึ้น'} {abs(a)} หน่วย", f"กราฟผ่านจุด (0, {a})" if a != b else f"กราฟผ่านจุด (0, {b + 1})",
         "กราฟขนานกับแกน X", f"เมื่อค่า x เพิ่มขึ้น 1 หน่วย ค่า y เพิ่มขึ้น {abs(b) + 5} หน่วย"]
    return ("ยาก", f"ข้อความใดเกี่ยวกับกราฟของ {eqfmt(a, b)} ถูกต้อง", distinct(c, w), f"ใน {eqfmt(a, b)} ค่า y เปลี่ยนไป {a} เท่าของการเปลี่ยนแปลงของ x และกราฟผ่านจุด (0, {b})")


def two_lines(r):
    a1, a2 = r.sample([1, 2, 3, -1, -2, -3], 2); x = r.randint(-2, 2); y = r.randint(-2, 4)
    b1, b2 = y - a1 * x, y - a2 * x
    g = coord_plane(-4, 4, -4, 6, lines_full=[(a1, b1, BLUE, "(1)"), (a2, b2, RED, "(2)")], unit=24)
    return ("ยาก", f"จากกราฟ เส้นตรง (1) คือ {eqfmt(a1, b1)} และเส้นตรง (2) คือ {eqfmt(a2, b2)} เส้นตรงทั้งสองตัดกันที่จุดใด",
            distinct(pt(x, y), [pt(y, x), pt(0, b1), pt(0, b2), pt(-x, y)]),
            f"ตัดกันเมื่อ {eqfmt(a1, b1)[4:]} = {eqfmt(a2, b2)[4:]} → x = {x} และ y = {y}", g)


run([(T1, I2, 4, read_pt), (T1, I2, 3, which_pt), (T1, I2, 2, quadrant), (T1, I2, 1, on_axis), (T1, I2, 2, dist), (T1, I2, 2, rect_area),
     (T1, I2, 2, tri_area), (T1, I2, 2, transform),
     (T2, I2, 6, walk_graph), (T2, I2, 4, temp_graph), (T2, I2, 3, tank_graph), (T2, I2, 3, park_graph),
     (T3, I3, 4, table_eq), (T3, I3, 3, y_value), (T3, I3, 3, on_line), (T3, I3, 3, intercept), (T3, I3, 3, graph_eq),
     (T3, I3, 5, cost_eq), (T3, I3, 2, break_even), (T3, I3, 2, rearrange), (T3, I3, 2, trend), (T3, I3, 2, two_lines)], 98, seed=23)
