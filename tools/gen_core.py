"""Helpers for parametric item generation (answers computed, distractors from common errors)."""
import random
import re
from fractions import Fraction as Fr
import core
from core import fr, mixed, dec, num

SEEN = set()


def p(n):
    """integer/fraction in parentheses when negative."""
    s = fr(n) if not isinstance(n, str) else n
    return f"({s})" if str(s).startswith("-") else str(s)


def n_(x):
    x = Fr(x)
    if x.denominator == 1:
        v = x.numerator
        return f"{v:,}" if abs(v) >= 1000 else str(v)
    return fr(x)


def distinct(correct, cands, filler=None, k=3):
    c = str(correct)
    out = []
    for x in cands:
        x = str(x)
        if x != c and x not in out:
            out.append(x)
        if len(out) == k:
            break
    tries = 0
    while filler and len(out) < k and tries < 300:
        x = str(filler())
        tries += 1
        if x != c and x not in out:
            out.append(x)
    if len(out) < k:
        return None
    return [c] + out[:k]


def run(templates, need, seed):
    """templates: list of (topic, indicator|None, weight, fn(rng) -> (diff,q,opts,exp,svg)|None)."""
    rng = random.Random(seed)
    W = sum(t[2] for t in templates)
    quota = [max(1, round(need * t[2] / W)) for t in templates]
    made = 0
    counts = [0] * len(templates)

    def attempt(i, tries):
        nonlocal made
        tp, ind, w, fn = templates[i]
        for _ in range(tries):
            r = fn(rng)
            if not r:
                continue
            diff, q, opts, exp = r[:4]
            svg = r[4] if len(r) > 4 else ""
            fixed = r[5] if len(r) > 5 else None
            if opts is None or len(set(map(str, opts))) != 4:
                continue
            if any(re.search(r"\d\.\d{4,}", str(o)) and "…" not in str(o) for o in opts):
                continue
            key = q + "|" + str(opts[fixed if fixed is not None else 0]) + "|" + svg[-400:]
            if key in SEEN:
                continue
            SEEN.add(key)
            core.topic(tp, ind)
            core.Q(diff, q, opts, exp, svg=svg, fixed=fixed)
            made += 1
            counts[i] += 1
            return True
        return False

    order = list(range(len(templates)))
    for i in order:
        while counts[i] < quota[i] and made < need:
            if not attempt(i, 400):
                break
    # top up round robin
    stuck = 0
    while made < need and stuck < len(templates) * 3:
        progressed = False
        for i in order:
            if made >= need:
                break
            if attempt(i, 40):
                progressed = True
        stuck = 0 if progressed else stuck + 1
    assert made == need, (made, need, templates[0][0])
    return made


def dn(x, nd=None):
    """decimal string with thousands separators."""
    s = dec(x, nd)
    neg = s.startswith("-")
    s = s.lstrip("-")
    ip, _, fp = s.partition(".")
    ip = f"{int(ip):,}"
    return ("-" if neg else "") + ip + ("." + fp if fp else "")
