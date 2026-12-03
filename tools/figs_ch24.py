"""Figures for Chapter 24, "The Holder: Rate, Leakage, and Distortion" (2026-12-02).

Figure 24.1 is a schematic. Figures 24.2 to 24.4 are drawn from formulas the chapter states
((24.11), (24.14), (24.18), (24.19), (24.23)) on the worked examples of the chapter, and each asserts
that what it computes agrees with the numbers printed in the text. Figures 24.5 and 24.6 are
drawn from numbers printed in the chapter's tables, which come from the papers' check records.
"""

import math

from figkit import CRITICAL, INK, INK2, INK3, SERIES, SURFACE, Axes, Canvas, legend, reg

CH = "chapters/ch24_the_holder.md"


def _lg(x):
    return math.log2(x)


def _poly(c, pts, fill, opacity=0.25):
    d = " ".join(f"{x:.2f},{y:.2f}" for x, y in pts)
    c.add(f'<polygon points="{d}" fill="{fill}" fill-opacity="{opacity}" stroke="none"/>')


def _dashed(c, pts, color, width=1.5, dash="5 4"):
    for (x1, y1), (x2, y2) in zip(pts[:-1], pts[1:]):
        c.line(x1, y1, x2, y2, color, width, dash=dash)


# ------------------------------------------------------------------ 24.1 schematic
def fig_24_1():
    p = reg(CH, "24.1",
            "The three parties of the rate-leakage-distortion series. The encoder sees the source and writes a message. "
            "The decoder has the message only and must reproduce a linear part of the source within distortion D. The "
            "holder has the message and its own noisy observation S of the source, and reconstructs nothing. The rate "
            "counts the message. The leakage counts what the message tells the holder beyond S.",
            "## Paper I: reverse water-filling on a tilted weight")
    c = Canvas(720, 400, "Encoder, decoder, and a holder that learns without decoding")
    c.box(40, 150, 120, 56, "source", "X, Gaussian")
    c.box(230, 150, 120, 56, "encoder", "sees X only")
    c.box(520, 80, 150, 56, "decoder", "reproduces Y = FX")
    c.box(520, 250, 150, 56, "holder", "has M and S", fill=SURFACE, stroke=SERIES[1])
    c.arrow(160, 178, 228, 178, INK2, 1.5)
    c.line(350, 178, 430, 178, INK2, 1.5)
    c.text(390, 170, "message M", 11.5, "middle", INK)
    c.text(390, 196, "rate R", 11, "middle", INK2, italic=True)
    c.arrow(430, 178, 518, 112, INK2, 1.5)
    c.arrow(430, 178, 518, 274, INK2, 1.5)
    c.line(100, 206, 100, 330, INK3, 1.5, dash="5 5")
    c.line(100, 330, 595, 330, INK3, 1.5, dash="5 5")
    c.arrow(595, 330, 595, 308, INK3, 1.5)
    c.text(330, 348, "S = HX + U, the holder's own observation", 11.5, "middle", INK2)
    c.text(595, 66, "distortion at most D", 11, "middle", INK2, italic=True)
    c.text(595, 236, "leakage L = I(X; M | S) per symbol", 11, "middle", INK2, italic=True)
    c.text(40, 382, "Schematic. The decoder has no side information; the holder does not reconstruct.", 10.5,
           "start", INK3, italic=True)
    c.save(p)


# ------------------------------------------------------------------ 24.2 the two-direction example
def _two_dir(alpha, D=1.0, j=3.0):
    """Frontier point of weight alpha for Sigma = Q = I, J = diag(0, j), from (24.14)."""
    def xs(th):
        x1 = min(1.0, 1.0 / th)
        a, b = th * j, th - alpha * j
        return x1, min(1.0, (-b + math.sqrt(b * b + 4 * a)) / (2 * a))
    lo, hi = 1e-6, 1e6
    for _ in range(200):
        th = math.sqrt(lo * hi)
        if sum(xs(th)) > D:
            lo = th
        else:
            hi = th
    x1, x2 = xs(th)
    rate = 0.5 * _lg(1 / x1) + 0.5 * _lg(1 / x2)
    leak = 0.5 * _lg(1 / x1) + 0.5 * _lg((1 + j * x2) / (x2 * (1 + j)))
    return th, x1, x2, rate, leak


def fig_24_2():
    want = {1.0: (2.0, 0.5, 0.5, 1.000, 0.661), 0.5: (1.7215, 0.5809, 0.4191, 1.019, 0.606),
            0.0: (1.5, 0.6667, 0.3333, 1.085, 0.585)}
    got = {}
    for a, (th, x1, x2, r, l) in want.items():
        g = _two_dir(a)
        assert abs(g[0] - th) < 1e-4 and abs(g[1] - x1) < 1e-4 and abs(g[2] - x2) < 1e-4, (a, g)
        assert abs(g[3] - r) < 6e-4 and abs(g[4] - l) < 6e-4, (a, g)
        got[a] = g
    p = reg(CH, "24.2",
            "The worked example: identity covariance and weight in two dimensions, a holder that observes the "
            "second coordinate in noise of variance one third, and a budget of 1. An illustration of (24.11), not "
            "a measurement. Left: the two eigenvalues of the tilted weight at three weights. The holder's tilt is "
            "added on the coordinate the holder observes, and the number above each bar is the error variance "
            "left in that coordinate, the reciprocal of the bar. Right: the frontier the same formula traces, "
            "from (1.000, 0.661) at rate only to (1.085, 0.585) at leakage only.",
            "## The direction turns with the budget")
    c = Canvas(720, 420, "The holder's tilt moves accuracy to the coordinate it already sees")
    ax = Axes(c, 60, 84, 290, 250, (0, 3), (0, 3.4), (), [0, 1, 2, 3], "", "eigenvalue of the tilted weight")
    slot = ax.w / 3
    for i, a in enumerate((1.0, 0.5, 0.0)):
        th, x1, x2, _, _ = got[a]
        tilt = (1 - a) / (x2 + 1 / 3)
        assert abs(th + tilt - 1 / x2) < 1e-6
        cx = ax.x0 + slot * (i + 0.5)
        for k, (base, extra, x) in enumerate(((th, 0.0, x1), (th, tilt, x2))):
            bx = cx - 34 + k * 40
            c.rect(bx, ax.Y(base), 28, ax.Y(0) - ax.Y(base), SERIES[0], r_top=0 if extra else 4,
                   title=f"weight {a}, coordinate {k + 1}, decoder part {base:.4f}")
            if extra:
                c.rect(bx, ax.Y(base + extra), 28, ax.Y(base) - ax.Y(base + extra) - 2, SERIES[1],
                       title=f"weight {a}, coordinate 2, tilt {extra:.4f}")
            c.text(bx + 14, ax.Y(base + extra) - 7, f"{x:.3f}", 10.5, "middle", INK)
            c.text(bx + 14, ax.y0 + ax.h + 15, f"x{k + 1}", 10.5, "middle", INK2)
        c.text(cx, ax.y0 + ax.h + 33, f"α = {a:g}", 11.5, "middle", INK)
    legend(c, 60, 56, [("decoder's weight, 2ν", SERIES[0]), ("holder's tilt", SERIES[1])])
    c.text(60, 398, "Above each bar: error variance left in that coordinate.", 10.5, "start", INK3, italic=True)
    bx = Axes(c, 438, 84, 240, 250, (0.98, 1.10), (0.57, 0.68), [1.00, 1.04, 1.08], [0.58, 0.60, 0.62, 0.64, 0.66],
              "rate R, bits per symbol", "leakage L, bits per symbol")
    pts = []
    for k in range(101):
        g = _two_dir(1 - k / 100)
        pts.append((bx.X(g[3]), bx.Y(g[4])))
    c.polyline(pts, SERIES[2], 2, title="frontier")
    labels = {1.0: ("α = 1: (1.000, 0.661)", 10, 4, "start"), 0.5: ("α = 0.5: (1.019, 0.606)", 10, -6, "start"),
              0.0: ("α = 0: (1.085, 0.585)", 6, 19, "end")}
    for a, (lab, dx, dy, anchor) in labels.items():
        g = got[a]
        c.dot(bx.X(g[3]), bx.Y(g[4]), SERIES[2], 4.5, title=lab)
        c.text(bx.X(g[3]) + dx, bx.Y(g[4]) + dy, lab, 10.5, anchor, INK)
    c.text(bx.X(1.045), bx.Y(0.648), "achievable above", 10.5, "start", INK3, italic=True)
    c.text(bx.X(1.045), bx.Y(0.648) + 14, "and to the right", 10.5, "start", INK3, italic=True)
    c.save(p)


# ------------------------------------------------------------------ 24.3 the direction turns
RHO, TAU2 = 0.6, 0.25
S_ = 1 + TAU2


def _gstar(D, rho=RHO):
    b = D + S_ - rho * rho
    return (b + math.sqrt(b * b - 4 * D * S_ * (1 - rho * rho))) / (2 * D * S_)


def fig_24_3():
    g = _gstar(0.5)
    assert abs(g - 1.5730) < 1e-4 and abs(0.5 * _lg(g) - 0.3268) < 1e-4
    ratio = RHO / (g * S_ - 1)
    assert abs(ratio - 0.6209) < 1e-4 and abs(math.degrees(math.atan(ratio)) - 31.8) < 0.05
    k11 = 1 - RHO * RHO / S_
    assert abs(k11 - 0.712) < 1e-12 and abs(0.5 * _lg(1 + k11) - 0.3878) < 1e-4
    assert abs(math.degrees(math.atan(RHO / TAU2)) - 67.4) < 0.05
    p = reg(CH, "24.3",
            "The scalar worked example: Y and a context V have unit variances and correlation 0.6, and the holder "
            "observes V in noise of variance 0.25. An illustration of (24.18) and (24.19), not a measurement. "
            "Left: the least leakage against the budget, and the leakage of the rate-optimal description, which "
            "reads Y alone. Right: the angle, in the plane of Y and V, of the direction the least-leaking "
            "description reads. It turns from Y toward 67.4 degrees as the budget grows. With correlation zero "
            "the direction satisfies (24.17) and stays at Y.",
            "## Paper II: stationary sources and the spectral region")
    c = Canvas(720, 420, "The least-leaking direction turns as the distortion budget grows")
    Ds = [0.1 + 0.89 * k / 200 for k in range(201)]
    ax = Axes(c, 62, 84, 270, 250, (0.1, 1.0), (0, 1.5), [0.1, 0.25, 0.5, 0.75, 1.0], [0, 0.5, 1.0, 1.5],
              "distortion budget D", "leakage, bits per symbol")
    lo = [(ax.X(D), ax.Y(0.5 * _lg(_gstar(D)))) for D in Ds]
    hi = [(ax.X(D), ax.Y(0.5 * _lg(1 + k11 * (1 - D) / D))) for D in Ds]
    c.polyline(hi, SERIES[1], 2, title="leakage of the rate-optimal description")
    c.polyline(lo, SERIES[0], 2, title="least leakage")
    c.dot(ax.X(0.5), ax.Y(0.3878), SERIES[1], 4, title="D = 0.5, rate-optimal description, 0.388 bits")
    c.dot(ax.X(0.5), ax.Y(0.3268), SERIES[0], 4, title="D = 0.5, least leakage, 0.327 bits")
    c.text(ax.X(0.5) + 9, ax.Y(0.3878) - 8, "0.388", 10.5, "start", INK)
    c.text(ax.X(0.5) - 9, ax.Y(0.3268) + 16, "0.327", 10.5, "end", INK)
    legend(c, 62, 56, [("least leakage", SERIES[0]), ("reads Y alone (least rate)", SERIES[1])])
    bx = Axes(c, 424, 84, 256, 250, (0.0, 1.0), (0, 75), [0, 0.25, 0.5, 0.75, 1.0], [0, 15, 30, 45, 60, 75],
              "distortion budget D", "angle of the direction read, degrees")
    Dt = [0.002 + 0.996 * k / 300 for k in range(301)]
    turn = [(bx.X(D), bx.Y(math.degrees(math.atan(RHO / (_gstar(D) * S_ - 1))))) for D in Dt]
    c.line(bx.x0, bx.Y(67.38), bx.x0 + bx.w, bx.Y(67.38), INK3, 1.5, dash="4 4")
    c.text(bx.x0 + 4, bx.Y(67.38) - 6, "limit 67.4°", 10.5, "start", INK2, italic=True)
    c.polyline(turn, SERIES[0], 2, title="correlation 0.6")
    c.line(bx.X(0), bx.Y(0) - 1, bx.X(1), bx.Y(0) - 1, SERIES[2], 2)
    c.dot(bx.X(0.5), bx.Y(31.84), SERIES[0], 4, title="D = 0.5, 31.8 degrees")
    c.text(bx.X(0.5) + 9, bx.Y(31.84) + 12, "31.8° at D = 0.5", 10.5, "start", INK)
    c.text(bx.X(0.98), bx.Y(0) - 9, "correlation 0: stays at Y", 10.5, "end", INK2)
    c.text(bx.X(0.60), bx.Y(49), "correlation 0.6", 10.5, "end", INK2)
    c.save(p)


# ------------------------------------------------------------------ 24.4 the tilted spectrum
def _spectral(alpha, D=0.6, n=4000):
    om = [math.pi * (k + 0.5) / n for k in range(n)]
    S = [0.75 / (1.25 - math.cos(w)) for w in om]
    J = [math.sin(w) ** 2 * s / 0.02 for w, s in zip(om, S)]

    def xs(nu2):
        out = []
        for q, j in zip(S, J):
            a, b = nu2 * q * j, nu2 * q - alpha * j
            out.append(min(1.0, 1 / (nu2 * q) if a < 1e-300 else (-b + math.sqrt(b * b + 4 * a)) / (2 * a)))
        return out
    lo, hi = 1e-6, 1e6
    for _ in range(100):
        nu2 = math.sqrt(lo * hi)
        x = xs(nu2)
        if sum(q * xi for q, xi in zip(S, x)) / n > D:
            lo = nu2
        else:
            hi = nu2
    rate = sum(0.5 * _lg(1 / xi) for xi in x) / n
    leak = sum(0.5 * _lg((1 + j * xi) / (xi * (1 + j))) for j, xi in zip(J, x)) / n
    surf = [1 / (nu2 + (1 - alpha) * j / (s * (1 + j * xi))) for s, j, xi in zip(S, J, x)]
    return om, S, x, surf, rate, leak


def fig_24_4():
    r1 = _spectral(1.0)
    r0 = _spectral(0.0)
    assert abs(r1[4] - 0.206) < 5e-4 and abs(r1[5] - 0.048) < 5e-4, (r1[4], r1[5])
    assert abs(r0[4] - 0.311) < 5e-4 and abs(r0[5] - 0.019) < 5e-4, (r0[4], r0[5])
    edge = max(w for w, xi in zip(r1[0], r1[2]) if xi < 1)
    assert abs(edge - 1.23) < 0.01
    p = reg(CH, "24.4",
            "Water-filling on a tilted spectrum, (24.23), recomputed for the instance of Paper II's Figure 2. A "
            "computed instance, not a sealed measurement. The solid line is the source spectrum, the dashed line "
            "the surface of (24.23), and the shaded area the error spectrum. Left, rate only: the surface is flat "
            "and frequencies below about 1.23 are described. Right, leakage only, same budget: the surface is "
            "lowered where the holder observes the source well, and the description moves there. The rate rises "
            "from 0.206 to 0.311 bits per symbol and the leakage falls from 0.048 to 0.019.",
            "## Paper III: four branches and the inequality that joins them")
    c = Canvas(720, 420, "One level across frequencies, lowered where the holder sees well")
    panels = ((r1, "α = 1, rate only", "rate 0.206, leakage 0.048", SERIES[0]),
              (r0, "α = 0, leakage only", "rate 0.311, leakage 0.019", SERIES[1]))
    for k, (res, head, nums, col) in enumerate(panels):
        om, S, x, surf, _, _ = res
        ax = Axes(c, 62 + 340 * k, 96, 280, 240, (0, math.pi), (0, 3.2), (), [0, 1, 2, 3],
                  "frequency ω, radians", "power spectrum" if k == 0 else "")
        for t, lab in ((0, "0"), (math.pi / 4, "π/4"), (math.pi / 2, "π/2"), (3 * math.pi / 4, "3π/4"), (math.pi, "π")):
            c.text(ax.X(t), ax.y0 + ax.h + 16, lab, 11, "middle", INK2)
        step = 20
        err = [(ax.X(w), ax.Y(s * xi)) for w, s, xi in list(zip(om, S, x))[::step]]
        _poly(c, [(ax.X(om[0]), ax.Y(0))] + err + [(ax.X(om[-1]), ax.Y(0))], col, 0.30)
        c.polyline(err, col, 1.5, title="error spectrum")
        seg = []
        for w, v in list(zip(om, surf))[::step] + [(None, 9.9)]:
            if v <= 3.2:
                seg.append((ax.X(w), ax.Y(v)))
            else:
                _dashed(c, seg, INK2)
                seg = []
        c.polyline([(ax.X(w), ax.Y(s)) for w, s in list(zip(om, S))[::step]], INK, 2, title="source spectrum")
        c.text(ax.x0, ax.y0 - 26, head, 12, "start", INK, "600")
        c.text(ax.x0, ax.y0 - 10, nums + " bits per symbol", 10.5, "start", INK2)
        c.text(ax.X(0.62), ax.Y(2.3), "source spectrum S(ω)", 10.5, "start", INK2)
    c.text(62, 402, "Dashed: the surface of (24.23). Shaded: the error spectrum, the lower of surface and source.",
           10.5, "start", INK3, italic=True)
    c.save(p)


# ------------------------------------------------------------------ 24.5 the hidden pole
ALPHAS = (0.0, 0.5, 1.0)
VF = (0.4540, 0.5785, 0.7005)                       # stationary spectral cost, bits
PRED = (1.4540, 1.7043, 1.9521)                     # predicted limit, bits
NS = (40, 80, 160, 320)
GAPS = ((0.00607, 0.00305, 0.00153, 0.00077),       # predicted limit minus window cost, bits
        (0.01079, 0.00541, 0.00271, 0.00135),
        (0.01565, 0.00784, 0.00392, 0.00196))
RHO_STAR, RHO_HID = 1.2515, 1.0000


def fig_24_5():
    assert abs(_lg(2.0) + _lg(1.1904774) - RHO_STAR) < 1e-4
    for a, vf, pr in zip(ALPHAS, VF, PRED):
        assert abs(vf + a * RHO_STAR + (1 - a) * RHO_HID - pr) < 2e-4, a
    for row in GAPS:
        assert all(1.9 < x / y < 2.1 for x, y in zip(row[:-1], row[1:]))
    p = reg(CH, "24.5",
            "The hidden-pole instance of Paper IV's first check script (case C8 of verify_unstable_vector.json, "
            "criteria in the script, unsealed) [exploratory]. Left: the predicted limit of the window cost at "
            "three weights, the stationary cost plus the shift of (24.31). Right: the computed window cost falls "
            "short of that limit by an amount that halves each time the window length doubles. The script's one "
            "failed criterion is on a different quantity, the change of the cost between two caps.",
            "## Paper IV, continued: sources that never repeat")
    c = Canvas(720, 420, "A hidden unstable pole is paid for in leakage as well as in rate")
    ax = Axes(c, 60, 84, 270, 250, (0, 3), (0, 2.2), (), [0, 0.5, 1.0, 1.5, 2.0], "", "bits per symbol")
    slot = ax.w / 3
    for i, (a, vf, pr) in enumerate(zip(ALPHAS, VF, PRED)):
        x = ax.x0 + slot * (i + 0.5) - 15
        hid, vis = (1 - a) * RHO_HID, a * RHO_STAR
        y = 0.0
        for k, (v, col) in enumerate(((vf, SERIES[2]), (hid, SERIES[1]), (vis, SERIES[0]))):
            if v > 0:
                c.add(f'<rect x="{x:.2f}" y="{ax.Y(y + v) + 1:.2f}" width="30" height="{ax.Y(y) - ax.Y(y + v) - 2:.2f}" '
                      f'fill="{col}"><title>weight {a}: {v:.4f} bits</title></rect>')
            y += v
        c.text(x + 15, ax.Y(pr) - 7, f"{pr:.4f}", 10.5, "middle", INK)
        c.text(x + 15, ax.y0 + ax.h + 16, f"α = {a:g}", 11.5, "middle", INK)
    c.text(60, 50, "Predicted limit =", 11, "start", INK2)
    legend(c, 60, 68, [("stationary cost", SERIES[2]), ("(1 − α) ρ hid", SERIES[1]), ("α ρ★", SERIES[0])], 10.5)
    bx = Axes(c, 436, 84, 244, 250, (32, 400), (0.0005, 0.03), (), [0.001, 0.01],
              "window length N", "limit minus window cost, bits", xlog=True, ylog=True)
    for n in NS:
        c.text(bx.X(n), bx.y0 + bx.h + 16, str(n), 11, "middle", INK2)
    cols = (SERIES[1], SERIES[3], SERIES[0])
    for a, row, col in zip(ALPHAS, GAPS, cols):
        pts = [(bx.X(n), bx.Y(v)) for n, v in zip(NS, row)]
        c.polyline(pts, col, 2, title=f"weight {a}")
        for (px, py), n, v in zip(pts, NS, row):
            c.dot(px, py, col, 3.5, title=f"weight {a}, N = {n}: {v} bits")
        c.text(pts[-1][0] + 8, pts[-1][1] + 4, f"α = {a:g}", 10.5, "start", INK2)
    c.text(bx.X(36), bx.Y(0.00075), "each line halves", 10.5, "start", INK3, italic=True)
    c.text(bx.X(36), bx.Y(0.00075) + 14, "as N doubles", 10.5, "start", INK3, italic=True)
    c.save(p)


# ------------------------------------------------------------------ 24.6 the failed first run
VN = ((2, 0.9436), (4, 0.8914), (8, 0.8679), (16, 0.8562), (32, 0.8504), (64, 0.8475))
WN = ((25, 0.8520, 0.0412), (50, 0.8483, 0.0064), (100, 0.8464, 0.0058), (200, 0.8455, 0.0039), (400, 0.8450, 0.0014))
LIMIT = 0.8446


def fig_24_6():
    assert abs(WN[4][2] / WN[2][2] - 0.25) < 0.01                      # the recorded ratio is 0.2508
    assert WN[3][2] > 0.002 and abs((VN[3][1] - WN[3][1]) - 0.0107) < 2e-4 and VN[3][1] - WN[3][1] > 0.005
    assert all(a[1] > b[1] for a, b in zip(VN[:-1], VN[1:])) and all(a[1] > b[1] for a, b in zip(WN[:-1], WN[1:]))
    p = reg(CH, "24.6",
            "The check of the ergodically driven vector theorem at the leakage-only weight, from the two records "
            "of verify_vector_ergodic (criteria in the script, unsealed) [exploratory]. Left: the frozen-block "
            "program against block length and the phase mean of the window cost against window length, with the "
            "extrapolated common value 0.8446 bits. Right: the spread of the window cost over four phases. The "
            "first run failed all six of its checks on absolute tolerances, among them the spread of 0.0039 bits "
            "at window length 200 against a bar of 0.002. The follow-up passed nine of nine.",
            "## What the series takes as given")
    c = Canvas(720, 420, "The first run failed its fixed tolerances; the trend it tests held")
    ax = Axes(c, 66, 84, 280, 250, (1.6, 500), (0.83, 0.95), (), [0.84, 0.86, 0.88, 0.90, 0.92, 0.94],
              "block length n, or window length N", "bits per symbol", xlog=True)
    for t in (2, 8, 32, 100, 400):
        c.text(ax.X(t), ax.y0 + ax.h + 16, str(t), 11, "middle", INK2)
    c.line(ax.x0, ax.Y(LIMIT), ax.x0 + ax.w, ax.Y(LIMIT), INK3, 1.5, dash="4 4")
    c.text(ax.x0 + 4, ax.Y(LIMIT) + 14, "extrapolated limit 0.8446", 10.5, "start", INK2, italic=True)
    pv = [(ax.X(n), ax.Y(v)) for n, v in VN]
    pw = [(ax.X(n), ax.Y(v)) for n, v, _ in WN]
    c.polyline(pv, SERIES[0], 2, title="frozen-block program")
    c.polyline(pw, SERIES[1], 2, title="window cost, phase mean")
    for (px, py), (n, v) in zip(pv, VN):
        c.dot(px, py, SERIES[0], 3.5, title=f"frozen blocks, n = {n}: {v}")
    for (px, py), (n, v, _) in zip(pw, WN):
        c.dot(px, py, SERIES[1], 3.5, title=f"window cost, N = {n}: {v}")
    c.text(ax.X(2) + 8, ax.Y(0.9436) + 4, "0.9436", 10.5, "start", INK)
    c.text(ax.X(16) + 4, ax.Y(0.8562) - 9, "0.8562 at n = 16", 10.5, "start", INK)
    legend(c, 66, 56, [("frozen-block program", SERIES[0]), ("window cost, phase mean", SERIES[1])], 10.5)
    bx = Axes(c, 440, 84, 240, 250, (18, 560), (0.001, 0.06), (), [0.001, 0.01],
              "window length N", "spread over phases, bits", xlog=True, ylog=True)
    for n, _, _ in WN:
        c.text(bx.X(n), bx.y0 + bx.h + 16, str(n), 11, "middle", INK2)
    c.line(bx.x0, bx.Y(0.002), bx.x0 + bx.w, bx.Y(0.002), CRITICAL, 1.5, dash="5 4")
    c.text(bx.x0 + 4, bx.Y(0.002) + 14, "first-run bar at N = 200: 0.002", 10.5, "start", INK2, italic=True)
    ps = [(bx.X(n), bx.Y(s)) for n, _, s in WN]
    c.polyline(ps, SERIES[1], 2, title="phase spread")
    for (px, py), (n, _, s) in zip(ps, WN):
        col = CRITICAL if n == 200 else SERIES[1]
        c.dot(px, py, col, 4, title=f"N = {n}: spread {s}")
        c.text(px + 7, py - 7, f"{s:.4f}", 10.5, "start", INK)
    c.text(bx.X(200) - 6, bx.Y(0.0039) + 17, "failed", 10.5, "end", INK, "600")
    c.save(p)
