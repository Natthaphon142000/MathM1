"""Item authoring helpers. Markup used in question/options/explanation text:
   {a/b}  -> stacked fraction      x^{n} -> superscript
"""
from fractions import Fraction as Fr
import random

INDICATORS = {
    "ค 1.1 ม.1/1": ("ปลายทาง", "เข้าใจจำนวนตรรกยะและความสัมพันธ์ของจำนวนตรรกยะ และใช้สมบัติของจำนวนตรรกยะในการแก้ปัญหาคณิตศาสตร์และปัญหาในชีวิตจริง"),
    "ค 1.1 ม.1/2": ("ระหว่างทาง", "เข้าใจและใช้สมบัติของเลขยกกำลังที่มีเลขชี้กำลังเป็นจำนวนเต็มบวกในการแก้ปัญหาคณิตศาสตร์และปัญหาในชีวิตจริง"),
    "ค 1.1 ม.1/3": ("ปลายทาง", "เข้าใจและประยุกต์ใช้อัตราส่วน สัดส่วนและร้อยละ ในการแก้ปัญหาคณิตศาสตร์และปัญหาในชีวิตจริง"),
    "ค 1.3 ม.1/1": ("ปลายทาง", "เข้าใจและใช้สมบัติของการเท่ากันและสมบัติของจำนวนเพื่อวิเคราะห์และแก้ปัญหาโดยใช้สมการเชิงเส้นตัวแปรเดียว"),
    "ค 1.3 ม.1/2": ("ปลายทาง", "เข้าใจและใช้ความรู้เกี่ยวกับกราฟในการแก้ปัญหาคณิตศาสตร์และปัญหาในชีวิตจริง"),
    "ค 1.3 ม.1/3": ("ปลายทาง", "เข้าใจและใช้ความรู้เกี่ยวกับความสัมพันธ์เชิงเส้นในการแก้ปัญหาคณิตศาสตร์และปัญหาในชีวิตจริง"),
    "ค 2.2 ม.1/1": ("ปลายทาง", "ใช้ความรู้ทางเรขาคณิตและเครื่องมือ เช่น วงเวียนและสันตรง รวมทั้งโปรแกรม The Geometer's Sketchpad หรือโปรแกรมเรขาคณิตพลวัตอื่น ๆ เพื่อสร้างรูปเรขาคณิต ตลอดจนนำความรู้เกี่ยวกับการสร้างนี้ไปประยุกต์ใช้ในการแก้ปัญหาในชีวิตจริง"),
    "ค 2.2 ม.1/2": ("ปลายทาง", "เข้าใจและใช้ความรู้ทางเรขาคณิตในการวิเคราะห์หาความสัมพันธ์ระหว่างรูปเรขาคณิตสองมิติและรูปเรขาคณิตสามมิติ"),
    "ค 3.1 ม.1/1": ("ปลายทาง", "เข้าใจและใช้ความรู้ทางสถิติในการนำเสนอข้อมูลและแปลความหมายข้อมูล รวมทั้งนำสถิติไปใช้ในชีวิตจริงโดยใช้เทคโนโลยีที่เหมาะสม"),
}

ITEMS = []
_ctx = {}


def chapter(book, chap, indicator):
    _ctx.update(book=book, chapter=chap, indicator=indicator)


def topic(t, indicator=None):
    _ctx["topic"] = t
    if indicator:
        _ctx["indicator"] = indicator


def Q(diff, question, opts, exp, svg="", fixed=None):
    """opts[0] is the correct answer unless fixed=index is given (then order is kept)."""
    assert diff in ("ง่าย", "ปานกลาง", "ยาก"), diff
    opts = [str(o) for o in opts]
    assert len(opts) == 4, (question, opts)
    assert len(set(opts)) == 4, ("duplicate options", question, opts)
    ITEMS.append(dict(book=_ctx["book"], chapter=_ctx["chapter"], topic=_ctx["topic"],
                      indicatorCode=_ctx["indicator"], difficulty=diff, question=question,
                      svg=svg, _opts=opts, _fixed=fixed, explanation=exp))


# ---------- number formatting ----------
def fr(x):
    """Format Fraction/int as markup: -{3/4}, 5, {7/2}."""
    x = Fr(x)
    if x.denominator == 1:
        return f"{x.numerator:,}" if abs(x.numerator) >= 10000 else str(x.numerator)
    s = "-" if x < 0 else ""
    return f"{s}{{{abs(x.numerator)}/{x.denominator}}}"


def mixed(x):
    x = Fr(x)
    if x.denominator == 1 or abs(x) < 1:
        return fr(x)
    s = "-" if x < 0 else ""
    a = abs(x)
    w = a.numerator // a.denominator
    r = a - w
    return f"{s}{w} {{{r.numerator}/{r.denominator}}}"


def dec(x, nd=None):
    """Format decimal number (Fraction/float) nicely."""
    if isinstance(x, Fr):
        x = float(x)
    if nd is not None:
        s = f"{x:.{nd}f}"
    else:
        s = f"{x:.6f}".rstrip("0").rstrip(".")
    if s == "-0":
        s = "0"
    return s


def num(n):
    return f"{n:,}"


def par(x):
    """wrap negative in parentheses"""
    s = fr(x) if not isinstance(x, str) else x
    return f"({s})" if str(s).startswith("-") else s


def finalize(seed=2569):
    rng = random.Random(seed)
    out = []
    block = []
    for i, it in enumerate(ITEMS):
        if not block:
            block = [0, 1, 2, 3]
            rng.shuffle(block)
        opts = it.pop("_opts")
        fixed = it.pop("_fixed")
        if fixed is None:
            pos = block.pop()
            correct = opts[0]
            rest = opts[1:]
            arr = rest[:pos] + [correct] + rest[pos:]
            ans = pos
        else:
            arr, ans = opts, fixed
        it["options"] = arr
        it["answer"] = ans
        out.append(it)
    return out
