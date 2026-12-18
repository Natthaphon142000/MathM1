from gen_core import *
from svgkit import *
import core

core.chapter("เล่ม 1", "บทที่ 5 รูปเรขาคณิตสองมิติและสามมิติ", "ค 2.2 ม.1/2")
T1, T2 = "5.1 หน้าตัดของรูปเรขาคณิตสามมิติ", "5.2 ภาพด้านหน้า ภาพด้านข้าง และภาพด้านบนของรูปเรขาคณิตสามมิติ"


def norm(cells):
    mc = min(c for c, _ in cells); mr = min(r for _, r in cells)
    return frozenset((c - mc, r - mr) for c, r in cells)


def mirror(cells):
    m = max(c for c, _ in cells)
    return [(m - c, r) for c, r in cells]


def rand_hm(r, back_taller=False):
    D_, N = r.choice([(1, 3), (2, 2), (2, 3), (3, 2), (3, 3), (2, 4)])
    H = [[r.choice([0, 1, 1, 2, 2, 3]) for _ in range(N)] for _ in range(D_)]
    if back_taller:
        for x in range(N):
            col = sorted(H[d][x] for d in range(D_))
            for d in range(D_):
                H[d][x] = col[d]
    for x in range(N):
        if all(H[d][x] == 0 for d in range(D_)):
            H[r.randrange(D_)][x] = r.randint(1, 2)
    for d in range(D_):
        if all(v == 0 for v in H[d]):
            H[d][r.randrange(N)] = 1
    tot = sum(map(sum, H))
    if not 4 <= tot <= 12:
        return None
    return H


def view_q(r):
    H = rand_hm(r)
    if not H:
        return None
    which = r.choice(["front", "front", "side", "top"])
    if which == "side" and len(H) == 1:
        which = "front"
    front, side, top = views_of(H)
    V = {"front": grid_cols_shape(front), "side": grid_cols_shape(side), "top": top_cells(top)}
    correct = V[which]
    pool = [V[k] for k in ("front", "side", "top") if k != which] + [mirror(correct)]
    if which in ("front", "side"):
        cols = front if which == "front" else side
        for i in range(len(cols)):
            for dl in (1, -1):
                c2 = list(cols); c2[i] += dl
                if c2[i] >= 1:
                    pool.append(grid_cols_shape(c2))
    else:
        for d in range(len(top)):
            for x in range(len(top[0])):
                t2 = [row[:] for row in top]; t2[d][x] = 1 - t2[d][x]
                if any(any(row) for row in t2):
                    pool.append(top_cells(t2))
    r.shuffle(pool)
    seen = {norm(correct)}; ds = []
    for c in pool:
        if norm(c) not in seen:
            seen.add(norm(c)); ds.append(c)
    if len(ds) < 3:
        return None
    pos = r.randrange(4)
    choices = ds[:pos] + [correct] + ds[pos:3]
    solid, sz = cube_stack(H)
    ch = view_choices(choices)
    chh = int(ch.split('height="')[1].split('"')[0])
    s_, _ = combine_vertical([(solid, sz), (ch, (440, chh))])
    name = {"front": "ภาพด้านหน้า", "side": "ภาพด้านข้าง (มองจากด้านขวา)", "top": "ภาพด้านบน"}[which]
    exp = {"front": f"มองจากด้านหน้า ความสูงของลูกบาศก์ที่สูงที่สุดในแต่ละแนวจากซ้ายไปขวาเป็น {', '.join(map(str, front))} ชั้น",
           "side": f"มองจากด้านขวา แถวหน้าสุดอยู่ทางซ้ายของภาพ ความสูงที่สูงที่สุดของแต่ละแถวจากหน้าไปหลังเป็น {', '.join(map(str, side))} ชั้น",
           "top": "มองจากด้านบนจะเห็นทุกช่องที่มีลูกบาศก์วางอยู่ (ไม่สนใจความสูง) โดยแถวหน้าอยู่ด้านล่างของภาพ"}[which]
    d = "ง่าย" if which == "front" and len(H) == 1 else "ยาก" if which == "side" or sum(map(sum, H)) > 8 else "ปานกลาง"
    return (d, f"จากรูปเรขาคณิตสามมิติที่ประกอบขึ้นจากลูกบาศก์ขนาดเท่ากัน ข้อใดเป็น{name}", [f"รูป ({i + 1})" for i in range(4)],
            exp + f" ตรงกับรูป ({pos + 1})", s_, pos)


def count_q(r):
    H = rand_hm(r, back_taller=True)
    if not H:
        return None
    tot = sum(map(sum, H)); cells = sum(1 for row in H for v in row if v)
    solid, _ = cube_stack(H)
    opts = distinct(f"{tot} ลูก", [f"{cells} ลูก", f"{tot - 1} ลูก", f"{tot + 1} ลูก", f"{tot + 2} ลูก"])
    return ("ปานกลาง", "รูปเรขาคณิตสามมิตินี้ประกอบด้วยลูกบาศก์ขนาดเท่ากันกี่ลูก (ลูกบาศก์ทุกลูกวางบนพื้นหรือวางบนลูกบาศก์ลูกอื่น)",
            opts, "นับจำนวนชั้นของแต่ละตำแหน่งบนพื้นแล้วรวมกัน (" + " + ".join(str(v) for row in H for v in row if v) + f") = {tot} ลูก", solid)


def two_views(front, top):
    s = 22
    fc = grid_cols_shape(front); tc = top_cells(top)
    fw = len(front) * s; tw_ = len(top[0]) * s
    hmax = max(max(front), len(top)) * s
    W = 60 + fw + 80 + tw_ + 60; Hh = hmax + 70
    b = [draw_cells(fc, 60, hmax + 20, s), text(60 + fw / 2, hmax + 46, "ภาพด้านหน้า", 13, bold=True),
         draw_cells(tc, 60 + fw + 80, hmax + 20, s), text(60 + fw + 80 + tw_ / 2, hmax + 46, "ภาพด้านบน", 13, bold=True)]
    return svg(int(W), int(Hh), "".join(b))


def minmax_q(r):
    N = r.choice([2, 3]); D_ = r.choice([2, 3])
    top = [[r.choice([1, 1, 1, 0]) for _ in range(N)] for _ in range(D_)]
    k = [sum(top[d][x] for d in range(D_)) for x in range(N)]
    if 0 in k or any(sum(row) == 0 for row in top):
        return None
    front = [r.randint(1, 3) for _ in range(N)]
    mn = sum(front[x] + (k[x] - 1) for x in range(N))
    mx = sum(front[x] * k[x] for x in range(N))
    if mn == mx:
        return None
    want = r.choice(["min", "max"])
    v = mn if want == "min" else mx
    opts = distinct(f"{v} ลูก", [f"{mx if want == 'min' else mn} ลูก", f"{sum(front)} ลูก", f"{sum(map(sum, top))} ลูก", f"{v + 1} ลูก"])
    e = ("แต่ละแนวจากซ้ายไปขวาต้องมีลูกบาศก์สูงตามภาพด้านหน้าอย่างน้อยหนึ่งตำแหน่ง ตำแหน่งอื่นในแนวเดียวกันมีอย่างน้อย 1 ลูก "
         f"จำนวนน้อยที่สุด = {mn} ลูก" if want == "min" else
         f"ทุกตำแหน่งในแต่ละแนวสูงได้มากที่สุดเท่ากับความสูงในภาพด้านหน้า จำนวนมากที่สุด = {mx} ลูก")
    return ("ยาก", f"รูปเรขาคณิตสามมิติที่ประกอบจากลูกบาศก์มีภาพด้านหน้าและภาพด้านบนดังรูป จำนวนลูกบาศก์ที่{'น้อยที่สุด' if want == 'min' else 'มากที่สุด'}ที่เป็นไปได้คือเท่าใด",
            opts, e, two_views(front, top))


SEC = [("ทรงกระบอก", "ระนาบที่ขนานกับฐาน", "รูปวงกลม"), ("ทรงกระบอก", "ระนาบที่ตั้งฉากกับฐานและผ่านแกนของทรงกระบอก", "รูปสี่เหลี่ยมผืนผ้า"),
       ("กรวย", "ระนาบที่ขนานกับฐาน", "รูปวงกลม"), ("กรวย", "ระนาบที่ตั้งฉากกับฐานและผ่านจุดยอด", "รูปสามเหลี่ยม"),
       ("ทรงกลม", "ระนาบที่ผ่านจุดศูนย์กลาง", "รูปวงกลม"), ("ทรงกลม", "ระนาบที่ไม่ผ่านจุดศูนย์กลาง", "รูปวงกลม"),
       ("ลูกบาศก์", "ระนาบที่ขนานกับหน้าใดหน้าหนึ่ง", "รูปสี่เหลี่ยมจัตุรัส"), ("ลูกบาศก์", "ระนาบที่ตั้งฉากกับฐานและผ่านเส้นทแยงมุมของฐาน", "รูปสี่เหลี่ยมผืนผ้า"),
       ("ลูกบาศก์", "ระนาบที่ผ่านจุดยอดสามจุดซึ่งอยู่ติดกับจุดยอดเดียวกัน", "รูปสามเหลี่ยม"),
       ("ทรงสี่เหลี่ยมมุมฉากที่ฐานเป็นรูปสี่เหลี่ยมผืนผ้า", "ระนาบที่ขนานกับฐาน", "รูปสี่เหลี่ยมผืนผ้า"),
       ("ปริซึมฐานสามเหลี่ยม", "ระนาบที่ขนานกับฐาน", "รูปสามเหลี่ยม"), ("ปริซึมฐานสามเหลี่ยม", "ระนาบที่ตั้งฉากกับฐาน", "รูปสี่เหลี่ยมผืนผ้า"),
       ("ปริซึมฐานหกเหลี่ยม", "ระนาบที่ขนานกับฐาน", "รูปหกเหลี่ยม"), ("ปริซึมฐานห้าเหลี่ยม", "ระนาบที่ขนานกับฐาน", "รูปห้าเหลี่ยม"),
       ("พีระมิดฐานสี่เหลี่ยมจัตุรัส", "ระนาบที่ขนานกับฐาน", "รูปสี่เหลี่ยมจัตุรัส"),
       ("พีระมิดฐานสี่เหลี่ยมจัตุรัส", "ระนาบที่ตั้งฉากกับฐานและผ่านจุดยอด", "รูปสามเหลี่ยม"),
       ("พีระมิดฐานสามเหลี่ยม", "ระนาบที่ขนานกับฐาน", "รูปสามเหลี่ยม"), ("พีระมิดฐานหกเหลี่ยม", "ระนาบที่ขนานกับฐาน", "รูปหกเหลี่ยม")]
SHAPES = ["รูปวงกลม", "รูปสี่เหลี่ยมผืนผ้า", "รูปสามเหลี่ยม", "รูปสี่เหลี่ยมจัตุรัส", "รูปห้าเหลี่ยม", "รูปหกเหลี่ยม", "รูปวงรี", "รูปสี่เหลี่ยมคางหมู"]


def sec_q(r):
    s, pl, sh = r.choice(SEC)
    opts = distinct(sh, r.sample([x for x in SHAPES if x != sh], 7))
    return ("ง่าย" if s in ("ทรงกระบอก", "ทรงกลม", "ลูกบาศก์") and "ขนาน" in pl else "ปานกลาง",
            f"ตัด{s}ด้วย{pl} หน้าตัดเป็นรูปใด", opts, f"การตัด{s}ด้วย{pl} ได้หน้าตัดเป็น{sh}")


SOLIDS = ["ทรงกระบอก", "กรวย", "ทรงกลม", "ลูกบาศก์", "ปริซึมฐานสามเหลี่ยม", "ปริซึมฐานหกเหลี่ยม", "พีระมิดฐานสี่เหลี่ยมจัตุรัส", "พีระมิดฐานสามเหลี่ยม"]


def sec_rev(r):
    sh = r.choice(["รูปวงกลม", "รูปสามเหลี่ยม", "รูปหกเหลี่ยม", "รูปสี่เหลี่ยมจัตุรัส"])
    pl = "ระนาบที่ขนานกับฐาน"
    good = {"รูปวงกลม": ["ทรงกระบอก", "กรวย"], "รูปสามเหลี่ยม": ["ปริซึมฐานสามเหลี่ยม", "พีระมิดฐานสามเหลี่ยม"],
            "รูปหกเหลี่ยม": ["ปริซึมฐานหกเหลี่ยม"], "รูปสี่เหลี่ยมจัตุรัส": ["ลูกบาศก์", "พีระมิดฐานสี่เหลี่ยมจัตุรัส"]}[sh]
    c = r.choice(good)
    bad = [x for x in SOLIDS if x not in good and x != "ทรงกลม" and not (sh == "รูปวงกลม" and x == "ทรงกลม")]
    opts = distinct(c, r.sample(bad, len(bad)))
    return ("ปานกลาง", f"ตัดรูปเรขาคณิตสามมิติในข้อใดด้วย{pl} แล้วได้หน้าตัดเป็น{sh}", opts,
            f"หน้าตัดที่ขนานกับฐานมีรูปร่างเหมือนฐาน {c}มีฐานเป็น{sh}")


VIEWS = {"ทรงกระบอก (วางฐานบนพื้น)": ("รูปสี่เหลี่ยมผืนผ้า", "รูปสี่เหลี่ยมผืนผ้า", "รูปวงกลม"),
         "กรวย (วางฐานบนพื้น)": ("รูปสามเหลี่ยม", "รูปสามเหลี่ยม", "รูปวงกลมที่มีจุดอยู่ตรงกลาง"),
         "ทรงกลม": ("รูปวงกลม", "รูปวงกลม", "รูปวงกลม"),
         "ลูกบาศก์": ("รูปสี่เหลี่ยมจัตุรัส", "รูปสี่เหลี่ยมจัตุรัส", "รูปสี่เหลี่ยมจัตุรัส"),
         "พีระมิดฐานสี่เหลี่ยมจัตุรัส (วางฐานบนพื้น)": ("รูปสามเหลี่ยม", "รูปสามเหลี่ยม", "รูปสี่เหลี่ยมจัตุรัสที่มีเส้นทแยงมุมตัดกันตรงกลาง"),
         "ปริซึมฐานสามเหลี่ยมที่วางหน้าสี่เหลี่ยมบนพื้น (คล้ายเต็นท์ หันหน้าจั่วมาด้านหน้า)": ("รูปสามเหลี่ยม", "รูปสี่เหลี่ยมผืนผ้า", "รูปสี่เหลี่ยมผืนผ้าที่มีเส้นแบ่งตรงกลาง")}
VN = ["ภาพด้านหน้า", "ภาพด้านข้าง", "ภาพด้านบน"]


def views_solid(r):
    s = r.choice(list(VIEWS)); i = r.randrange(3)
    c = VIEWS[s][i]
    pool = sorted({v for vs in VIEWS.values() for v in vs} - {c})
    opts = distinct(c, r.sample(pool, len(pool)))
    return ("ง่าย" if s in ("ทรงกลม", "ลูกบาศก์") else "ปานกลาง", f"{VN[i]}ของ{s} เป็นรูปใด", opts, f"{VN[i]}ของ{s}คือ{c}")


def solid_from(r):
    s = r.choice(list(VIEWS)); f_, sd, tp = VIEWS[s]
    names = list(VIEWS)
    others = [n for n in names if VIEWS[n] != VIEWS[s]]
    opts = distinct(s.split(" (")[0], [n.split(" (")[0] for n in r.sample(others, len(others))])
    return ("ปานกลาง", f"รูปเรขาคณิตสามมิติที่มีภาพด้านหน้าเป็น{f_} ภาพด้านข้างเป็น{sd} และภาพด้านบนเป็น{tp} คือรูปใด", opts,
            f"{s} มีภาพด้านหน้าเป็น{f_} ภาพด้านข้างเป็น{sd} และภาพด้านบนเป็น{tp}")


run([(T1, None, 4, sec_q), (T1, None, 2, sec_rev),
     (T2, None, 16, view_q), (T2, None, 5, count_q), (T2, None, 3, minmax_q), (T2, None, 3, views_solid), (T2, None, 2, solid_from)], 123, seed=15)
