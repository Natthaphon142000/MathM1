"""SVG helpers for M.1 item bank figures (pure SVG, Thai-safe fonts)."""
import math

FONT = "Tahoma, 'Leelawadee UI', 'Noto Sans Thai', Loma, sans-serif"
INK = "#1f2937"
BLUE = "#2563eb"
RED = "#dc2626"
GREEN = "#16a34a"
ORANGE = "#ea580c"
PURPLE = "#7c3aed"
GRAY = "#94a3b8"
PALETTE = ["#2563eb", "#f59e0b", "#16a34a", "#dc2626", "#7c3aed", "#0891b2", "#db2777"]


def r1(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'font-family="{FONT}"><rect x="0" y="0" width="{w}" height="{h}" fill="#ffffff"/>{body}</svg>')


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text(x, y, s, size=14, anchor="middle", bold=False, fill=INK, italic=False):
    b = ' font-weight="bold"' if bold else ""
    it = ' font-style="italic"' if italic else ""
    return f'<text x="{r1(x)}" y="{r1(y)}" font-size="{size}" text-anchor="{anchor}"{b}{it} fill="{fill}">{esc(s)}</text>'


def line(x1, y1, x2, y2, stroke=INK, w=2, dash=None, cap="round"):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{r1(x1)}" y1="{r1(y1)}" x2="{r1(x2)}" y2="{r1(y2)}" stroke="{stroke}" '
            f'stroke-width="{w}" stroke-linecap="{cap}"{d}/>')


def circle(cx, cy, r, fill="none", stroke=INK, w=2):
    return f'<circle cx="{r1(cx)}" cy="{r1(cy)}" r="{r1(r)}" fill="{fill}" stroke="{stroke}" stroke-width="{w}"/>'


def dot(cx, cy, r=4, fill=INK):
    return f'<circle cx="{r1(cx)}" cy="{r1(cy)}" r="{r}" fill="{fill}"/>'


def rect(x, y, w, h, fill="none", stroke=INK, sw=2, rx=0):
    return f'<rect x="{r1(x)}" y="{r1(y)}" width="{r1(w)}" height="{r1(h)}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def poly(pts, fill="none", stroke=INK, w=2, close=True):
    p = " ".join(f"{r1(x)},{r1(y)}" for x, y in pts)
    tag = "polygon" if close else "polyline"
    return f'<{tag} points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round"/>'


def arc(cx, cy, r, a1, a2, stroke=INK, w=1.6, dash=None):
    """Arc on circle (cx,cy,r) from angle a1 to a2 (degrees, math convention, y up)."""
    x1, y1 = cx + r * math.cos(math.radians(a1)), cy - r * math.sin(math.radians(a1))
    x2, y2 = cx + r * math.cos(math.radians(a2)), cy - r * math.sin(math.radians(a2))
    large = 1 if abs(a2 - a1) > 180 else 0
    sweep = 0 if a2 > a1 else 1
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{r1(x1)},{r1(y1)} A{r1(r)},{r1(r)} 0 {large} {sweep} {r1(x2)},{r1(y2)}" fill="none" '
            f'stroke="{stroke}" stroke-width="{w}"{d}/>')


def arrow(x1, y1, x2, y2, stroke=INK, w=2, head=9):
    ang = math.atan2(y2 - y1, x2 - x1)
    a = line(x1, y1, x2, y2, stroke, w)
    p1 = (x2 - head * math.cos(ang - 0.4), y2 - head * math.sin(ang - 0.4))
    p2 = (x2 - head * math.cos(ang + 0.4), y2 - head * math.sin(ang + 0.4))
    return a + poly([(x2, y2), p1, p2], fill=stroke, stroke=stroke, w=1)


# ------------------------------------------------------------------ number line
def number_line(lo, hi, points=(), w=440, labels_every=1, title=None, shade=None, tick_labels=True, step=1):
    """points: list of (value, label, color). Values may be float. shade=(a,b)."""
    top = 30 if title else 10
    h = top + 80
    x0, x1 = 30, w - 30
    n = (hi - lo) / step
    sx = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    y = top + 40
    b = []
    if title:
        b.append(text(w / 2, 20, title, 14, bold=True))
    b.append(arrow(x0 - 18, y, x1 + 22, y, w=2))
    b.append(arrow(x1 + 4, y, x0 - 22, y, w=2))
    if shade:
        b.append(line(sx(shade[0]), y, sx(shade[1]), y, stroke=BLUE, w=6))
    i = 0
    v = lo
    while v <= hi + 1e-9:
        b.append(line(sx(v), y - 7, sx(v), y + 7, w=2))
        if tick_labels and (round((v - lo) / step) % labels_every == 0):
            lab = r1(v) if not float(v).is_integer() else str(int(v))
            b.append(text(sx(v), y + 26, lab, 14))
        v = round(v + step, 6)
        i += 1
    for (v, lab, col) in points:
        b.append(dot(sx(v), y, 6, col or RED))
        if lab:
            b.append(text(sx(v), y - 14, lab, 15, bold=True, fill=col or RED))
    return svg(w, h, "".join(b))


# ------------------------------------------------------------------ coordinate plane
def coord_plane(xmin, xmax, ymin, ymax, points=(), segments=(), polylines=(), unit=30, title=None,
                xlabel="X", ylabel="Y", grid=True, label_every=1, lines_full=(), xstep=1, ystep=1,
                xtick_fmt=None, ytick_fmt=None, polygons=(), uy=None):
    """Standard math plane. points: (x,y,label,color). segments: (x1,y1,x2,y2,color).
    polylines: ([(x,y)...], color). lines_full: (m,b,color,label) drawn across range."""
    pad_l, pad_r, pad_t, pad_b = 34, 30 + max(0, len(xlabel) - 1) * 8, (40 if title else 28), 30
    W = (xmax - xmin) / xstep * unit
    uy = uy or unit
    H = (ymax - ymin) / ystep * uy
    w, h = int(W + pad_l + pad_r), int(H + pad_t + pad_b)
    X = lambda x: pad_l + (x - xmin) / xstep * unit
    Y = lambda y: pad_t + (ymax - y) / ystep * uy
    b = []
    if title:
        b.append(text(w / 2, 20, title, 14, bold=True))
    if grid:
        v = xmin
        while v <= xmax + 1e-9:
            b.append(line(X(v), Y(ymin), X(v), Y(ymax), stroke="#e2e8f0", w=1))
            v += xstep
        v = ymin
        while v <= ymax + 1e-9:
            b.append(line(X(xmin), Y(v), X(xmax), Y(v), stroke="#e2e8f0", w=1))
            v += ystep
    ax_y = Y(0) if ymin <= 0 <= ymax else Y(ymin)
    ax_x = X(0) if xmin <= 0 <= xmax else X(xmin)
    b.append(arrow(X(xmin) - 4, ax_y, X(xmax) + 16, ax_y, w=1.8, head=8))
    b.append(arrow(ax_x, Y(ymin) + 4, ax_x, Y(ymax) - 16, w=1.8, head=8))
    b.append(text(X(xmax) + 14, ax_y + 18, xlabel, 13, bold=True))
    b.append(text(ax_x + 14, Y(ymax) - 6, ylabel, 13, bold=True, anchor="start"))
    k = 0
    v = xmin
    while v <= xmax + 1e-9:
        if v != 0 and (k % label_every == 0):
            lab = xtick_fmt(v) if xtick_fmt else (str(int(v)) if float(v).is_integer() else r1(v))
            b.append(line(X(v), ax_y - 4, X(v), ax_y + 4, w=1.5))
            b.append(text(X(v), ax_y + 17, lab, 12))
        v = round(v + xstep, 6)
        k += 1
    k = 0
    v = ymin
    while v <= ymax + 1e-9:
        if v != 0 and (k % label_every == 0):
            lab = ytick_fmt(v) if ytick_fmt else (str(int(v)) if float(v).is_integer() else r1(v))
            b.append(line(ax_x - 4, Y(v), ax_x + 4, Y(v), w=1.5))
            b.append(text(ax_x - 7, Y(v) + 4, lab, 12, anchor="end"))
        v = round(v + ystep, 6)
        k += 1
    if xmin <= 0 <= xmax and ymin <= 0 <= ymax:
        b.append(text(ax_x - 8, ax_y + 16, "0", 12, anchor="end"))
    for (pts, col) in polygons:
        b.append(poly([(X(x), Y(y)) for x, y in pts], fill=col + "33", stroke=col, w=2))
    for (m, c, col, lab) in lines_full:
        xs = [xmin, xmax]
        ys = [m * x + c for x in xs]
        # clip to y-range
        pts = []
        for x in [xmin + i * (xmax - xmin) / 400 for i in range(401)]:
            y = m * x + c
            if ymin - 1e-9 <= y <= ymax + 1e-9:
                pts.append((x, y))
        if pts:
            b.append(line(X(pts[0][0]), Y(pts[0][1]), X(pts[-1][0]), Y(pts[-1][1]), stroke=col, w=2.5))
            if lab:
                lx, ly = pts[int(len(pts) * 0.8)]
                b.append(text(X(lx) + 8, Y(ly) - 8, lab, 13, anchor="start", bold=True, fill=col))
    for (x1, y1, x2, y2, col) in segments:
        b.append(line(X(x1), Y(y1), X(x2), Y(y2), stroke=col or BLUE, w=2.5))
    for (pts, col) in polylines:
        b.append(poly([(X(x), Y(y)) for x, y in pts], stroke=col or BLUE, w=2.5, close=False))
    for p in points:
        x, y, lab = p[0], p[1], p[2]
        col = p[3] if len(p) > 3 and p[3] else RED
        b.append(dot(X(x), Y(y), 5, col))
        if lab:
            b.append(text(X(x) + 7, Y(y) - 8, lab, 14, anchor="start", bold=True, fill=col))
    return svg(w, h, "".join(b))


# ------------------------------------------------------------------ real-life line graph (first quadrant)
def line_graph(xs, series, ymax, ystep, title="", xtitle="", ytitle="", w=460, h=280, ymin=0,
               xnumeric=False, markers=True, legend=None, step_fn=False):
    """series: list of (values, color). xs: labels (category) or numbers if xnumeric."""
    pl, pr, pt, pb = 58, 22, (38 if title else 18), 52
    W, H = w - pl - pr, h - pt - pb
    b = []
    if title:
        b.append(text(w / 2, 22, title, 14, bold=True))
    n = len(xs)
    if xnumeric:
        x0, x1 = xs[0], xs[-1]
        X = lambda v: pl + (v - x0) / (x1 - x0) * W
    else:
        X = lambda i: pl + (i + 0.5) / n * W
    Y = lambda v: pt + (ymax - v) / (ymax - ymin) * H
    v = ymin
    while v <= ymax + 1e-9:
        b.append(line(pl, Y(v), pl + W, Y(v), stroke="#e2e8f0", w=1))
        lab = str(int(v)) if float(v).is_integer() else r1(v)
        b.append(text(pl - 6, Y(v) + 4, f"{int(v):,}" if float(v).is_integer() else lab, 12, anchor="end"))
        v += ystep
    b.append(line(pl, pt, pl, pt + H, w=1.8))
    b.append(line(pl, pt + H, pl + W, pt + H, w=1.8))
    for i, xv in enumerate(xs):
        px = X(xv) if xnumeric else X(i)
        b.append(line(px, pt + H, px, pt + H + 4, w=1.5))
        b.append(text(px, pt + H + 18, xv, 12))
    if xtitle:
        b.append(text(pl + W / 2, h - 8, xtitle, 13, bold=True))
    if ytitle:
        b.append(f'<text x="14" y="{r1(pt + H / 2)}" font-size="13" font-weight="bold" text-anchor="middle" '
                 f'fill="{INK}" transform="rotate(-90 14 {r1(pt + H / 2)})">{esc(ytitle)}</text>')
    for (vals, col) in series:
        pts = []
        for i, val in enumerate(vals):
            if val is None:
                continue
            px = X(xs[i]) if xnumeric else X(i)
            pts.append((px, Y(val)))
        b.append(poly(pts, stroke=col, w=2.6, close=False))
        if markers:
            for (px, py) in pts:
                b.append(dot(px, py, 4.5, col))
    if legend:
        lx = pl + 10
        for (lab, col) in legend:
            b.append(rect(lx, pt + 4, 14, 10, fill=col, stroke=col, sw=1))
            b.append(text(lx + 18, pt + 13, lab, 12, anchor="start"))
            lx += 26 + 13 * len(lab) * 0.62
    return svg(w, h, "".join(b))


# ------------------------------------------------------------------ bar charts
def bar_chart(cats, series, ymax, ystep, title="", ytitle="", xtitle="", w=460, h=280, legend=None,
              value_labels=False):
    """series: list of (values, color); grouped bars when >1 series."""
    pl, pr, pt, pb = 58, 18, (38 if title else 18), 50
    W, H = w - pl - pr, h - pt - pb
    b = []
    if title:
        b.append(text(w / 2, 22, title, 14, bold=True))
    Y = lambda v: pt + (ymax - v) / ymax * H
    v = 0
    while v <= ymax + 1e-9:
        b.append(line(pl, Y(v), pl + W, Y(v), stroke="#e2e8f0", w=1))
        b.append(text(pl - 6, Y(v) + 4, f"{int(v):,}" if float(v).is_integer() else r1(v), 12, anchor="end"))
        v += ystep
    b.append(line(pl, pt, pl, pt + H, w=1.8))
    b.append(line(pl, pt + H, pl + W, pt + H, w=1.8))
    n, k = len(cats), len(series)
    slot = W / n
    bw = min(42, slot * 0.7 / k)
    for i, c in enumerate(cats):
        cx = pl + slot * (i + 0.5)
        for j, (vals, col) in enumerate(series):
            x = cx - bw * k / 2 + j * bw
            val = vals[i]
            b.append(rect(x, Y(val), bw - 2, pt + H - Y(val), fill=col, stroke=col, sw=1))
            if value_labels:
                b.append(text(x + bw / 2 - 1, Y(val) - 4, f"{val:,}" if isinstance(val, int) else r1(val), 11))
        b.append(text(cx, pt + H + 18, c, 12))
    if xtitle:
        b.append(text(pl + W / 2, h - 8, xtitle, 13, bold=True))
    if ytitle:
        b.append(f'<text x="14" y="{r1(pt + H / 2)}" font-size="13" font-weight="bold" text-anchor="middle" '
                 f'fill="{INK}" transform="rotate(-90 14 {r1(pt + H / 2)})">{esc(ytitle)}</text>')
    if legend:
        lx = pl + W - 10
        items = list(reversed(legend))
        for (lab, col) in items:
            tw = 13 * len(lab) * 0.62
            lx -= tw + 26
            b.append(rect(lx, pt + 2, 14, 10, fill=col, stroke=col, sw=1))
            b.append(text(lx + 18, pt + 11, lab, 12, anchor="start"))
    return svg(w, h, "".join(b))


# ------------------------------------------------------------------ pie chart
def pie_chart(labels, values, title="", w=420, h=270, show="percent", unit="%"):
    """values in percent (sum 100) or degrees if show='deg' (sum 360)."""
    b = []
    if title:
        b.append(text(w / 2, 22, title, 14, bold=True))
    cx, cy, r = 130, (h + 20) / 2, 100
    total = sum(values)
    a = 90.0
    for i, (lab, val) in enumerate(zip(labels, values)):
        sweep = val / total * 360
        a2 = a - sweep
        col = PALETTE[i % len(PALETTE)]
        x1, y1 = cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a))
        x2, y2 = cx + r * math.cos(math.radians(a2)), cy - r * math.sin(math.radians(a2))
        large = 1 if sweep > 180 else 0
        b.append(f'<path d="M{r1(cx)},{r1(cy)} L{r1(x1)},{r1(y1)} A{r},{r} 0 {large} 1 {r1(x2)},{r1(y2)} Z" '
                 f'fill="{col}" stroke="#fff" stroke-width="2"/>')
        mid = math.radians((a + a2) / 2)
        if show:
            tx, ty = cx + r * 0.62 * math.cos(mid), cy - r * 0.62 * math.sin(mid) + 5
            vv = f"{r1(val)}{unit}"
            b.append(text(tx, ty, vv, 13, bold=True, fill="#ffffff"))
        a = a2
    ly = cy - len(labels) * 13
    for i, lab in enumerate(labels):
        col = PALETTE[i % len(PALETTE)]
        b.append(rect(255, ly + i * 26 - 11, 14, 14, fill=col, stroke=col, sw=1))
        b.append(text(275, ly + i * 26 + 1, lab, 13, anchor="start"))
    return svg(w, h, "".join(b))


# ------------------------------------------------------------------ pictogram
def pictogram(rows, key_value, unit_word, title="", w=470, icon_color=BLUE):
    """rows: (label, count_in_icons as float allowing .5)."""
    rh = 34
    top = 36 if title else 12
    h = top + rh * len(rows) + 44
    b = []
    if title:
        b.append(text(w / 2, 22, title, 14, bold=True))
    for i, (lab, cnt) in enumerate(rows):
        y = top + i * rh
        b.append(rect(8, y, w - 16, rh, fill="#f8fafc" if i % 2 == 0 else "#ffffff", stroke="#cbd5e1", sw=1))
        b.append(text(70, y + 22, lab, 13))
        b.append(line(132, y, 132, y + rh, stroke="#cbd5e1", w=1))
        full = int(cnt)
        for k in range(full):
            b.append(circle(150 + k * 26, y + rh / 2, 10, fill=icon_color, stroke=icon_color, w=1))
        if cnt - full >= 0.49:
            cx = 150 + full * 26
            b.append(f'<path d="M{cx},{y + rh / 2 - 10} A10,10 0 0 0 {cx},{y + rh / 2 + 10} Z" fill="{icon_color}"/>')
            b.append(circle(cx, y + rh / 2, 10, stroke=icon_color, w=1))
    y = top + rh * len(rows) + 26
    b.append(circle(w / 2 - 70, y - 5, 10, fill=icon_color, stroke=icon_color, w=1))
    b.append(text(w / 2 - 54, y, f"แทน {key_value} {unit_word}", 13, anchor="start", bold=True))
    return svg(w, h, "".join(b))


# ------------------------------------------------------------------ cube stacks (oblique projection)
def cube_stack(H, s=40, label_front=True):
    """H[d][x]: heights; d=0 is the FRONT row. Oblique projection (depth up-right at 45deg, half scale)."""
    D, N = len(H), len(H[0])
    maxh = max(max(r) for r in H)
    k = 0.42 * s
    ox = 30
    oy = 30 + maxh * s + D * k
    w = int(ox + N * s + D * k + 30)
    h = int(oy + 50)
    P = lambda x, d, z: (ox + x * s + d * k, oy - z * s - d * k)
    b = []
    for d in range(D - 1, -1, -1):
        for x in range(N):
            for z in range(H[d][x]):
                f = [P(x, d, z), P(x + 1, d, z), P(x + 1, d, z + 1), P(x, d, z + 1)]
                t = [P(x, d, z + 1), P(x + 1, d, z + 1), P(x + 1, d + 1, z + 1), P(x, d + 1, z + 1)]
                r = [P(x + 1, d, z), P(x + 1, d + 1, z), P(x + 1, d + 1, z + 1), P(x + 1, d, z + 1)]
                b.append(poly(r, fill="#93c5fd", stroke=INK, w=1.5))
                b.append(poly(t, fill="#dbeafe", stroke=INK, w=1.5))
                b.append(poly(f, fill="#60a5fa", stroke=INK, w=1.5))
    if label_front:
        mx = ox + N * s / 2
        b.append(arrow(mx, oy + 44, mx, oy + 10, stroke=RED, w=2))
        b.append(text(mx + 10, oy + 40, "ด้านหน้า", 13, anchor="start", bold=True, fill=RED))
    return svg(w, h, "".join(b)), (w, h)


def views_of(H):
    D, N = len(H), len(H[0])
    front = [max(H[d][x] for d in range(D)) for x in range(N)]
    side = [max(H[d][x] for x in range(N)) for d in range(D)]  # left = front row (viewed from right)
    top = [[1 if H[d][x] > 0 else 0 for x in range(N)] for d in range(D)]  # top[d][x], d=0 front (draw at bottom)
    return front, side, top


def grid_cols_shape(cols, s=18):
    """Return list of rect cells for a column-height view."""
    cells = []
    for i, hgt in enumerate(cols):
        for z in range(hgt):
            cells.append((i, z))
    return cells


def draw_cells(cells, x0, ybase, s=18, fill="#e5e7eb"):
    """cells (col,row) with row 0 at bottom."""
    return "".join(rect(x0 + c * s, ybase - (r + 1) * s, s, s, fill=fill, stroke=INK, sw=1.5) for c, r in cells)


def top_cells(top):
    D = len(top)
    return [(x, d) for d in range(D) for x in range(len(top[0])) if top[d][x]]


def view_choices(choices, s=22, w=440):
    """choices: list of cell lists (col,row) → draw 4 labeled panels (1)-(4)."""
    n = len(choices)
    maxr = max((r for c in choices for _, r in c), default=0) + 1
    maxc = max((cc for c in choices for cc, _ in c), default=0) + 1
    ph = maxr * s + 40
    panel = w / n
    h = int(ph + 10)
    b = []
    for i, cells in enumerate(choices):
        cw = (max(c for c, _ in cells) + 1) * s
        x0 = panel * i + (panel - cw) / 2
        b.append(draw_cells(cells, x0, ph - 22, s))
        b.append(text(panel * i + panel / 2, ph - 4, f"({i + 1})", 14, bold=True))
    return svg(int(w), h, "".join(b))


def combine_vertical(svgs_sizes, gap=8):
    """Stack raw svg strings (with sizes) vertically into one svg."""
    W = max(w for _, (w, h) in svgs_sizes)
    H = sum(h for _, (w, h) in svgs_sizes) + gap * (len(svgs_sizes) - 1)
    y = 0
    parts = []
    for s_, (w, h) in svgs_sizes:
        inner = s_.split(">", 1)[1].rsplit("</svg>", 1)[0]
        parts.append(f'<g transform="translate({r1((W - w) / 2)},{y})">{inner}</g>')
        y += h + gap
    return svg(W, H, "".join(parts)), (W, H)
