"""Figures for Chapter 26, "The Complementarity Tax".

Every curve is a formula the chapter states as a numbered equation, and every plotted
number is printed in the chapter. Each function asserts that what it computes agrees
with the printed numbers. Figure 26.1 is a schematic and says so.
"""

import math

from figkit import BOX, CRITICAL, GRID, INK, INK2, INK3, SERIES, SURFACE, Axes, Canvas, h2, legend, reg

CH = "chapters/ch26_the_complementarity_tax.md"


def _lg(x):
    return 0.5 * math.log2(x)


def _close(a, b, tol):
    assert abs(a - b) <= tol, (a, b)


# ------------------------------------------------------------------ 26.1 schematic
def fig_26_1():
    theta = math.radians(60)
    kappa = math.sin(theta) ** 2                      # equation (26.2) with sigma = 1
    _close(kappa, 0.75, 1e-12)
    p = reg(CH, "26.1",
            "A schematic of the setting. Left: the read plane for an isotropic source of unit variance and two unit "
            "read directions u and v at 60 degrees. The shaded parallelogram is spanned by the two directions; its "
            "area is the sine of the angle, 0.866, and kappa is the square of that area, 0.75. Turning v toward u "
            "flattens the parallelogram and sends kappa to zero. Right: who holds what. One stored description "
            "serves both consumers, each judged only on its own read. The eraser resets the description with the "
            "help of a context S that neither consumer sees. The description is charged twice: the rate R to store "
            "it and the reset content L to erase it.",
            "## The rate floor and when it is exact")
    c = Canvas(720, 400, "Two reads of one source, and one description that serves both")
    # ---- left: the read plane
    cx, cy, r = 170, 222, 118
    c.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{BOX}" fill-opacity="0.55" stroke="{GRID}" stroke-width="1"/>')
    c.add(f'<circle cx="{cx}" cy="{cy}" r="{r * 0.6:.1f}" fill="none" stroke="{GRID}" stroke-width="1"/>')
    ux, uy = cx + r, cy
    vx, vy = cx + r * math.cos(theta), cy - r * math.sin(theta)
    wx, wy = ux + (vx - cx), uy + (vy - cy)
    c.add(f'<polygon points="{cx},{cy} {ux:.1f},{uy:.1f} {wx:.1f},{wy:.1f} {vx:.1f},{vy:.1f}" '
          f'fill="{SERIES[0]}" fill-opacity="0.22" stroke="{SERIES[0]}" stroke-width="1" stroke-dasharray="4 4"/>')
    c.arrow(cx, cy, ux, uy, SERIES[1], 2.5)
    c.arrow(cx, cy, vx, vy, SERIES[2], 2.5)
    c.text(ux - 6, uy + 20, "u, read of A", 12, "end", INK, "600")
    c.text(vx - 10, vy - 8, "v, read of B", 12, "end", INK, "600")
    # the angle arc
    arc_r = 34
    ax_, ay_ = cx + arc_r, cy
    bx_, by_ = cx + arc_r * math.cos(theta), cy - arc_r * math.sin(theta)
    c.add(f'<path d="M{ax_:.1f},{ay_:.1f} A{arc_r},{arc_r} 0 0 0 {bx_:.1f},{by_:.1f}" fill="none" '
          f'stroke="{INK2}" stroke-width="1.5"/>')
    c.text(cx + 42, cy - 16, "60°", 11.5, "start", INK2)
    c.text(cx + 94, cy - 52, "area 0.866", 11.5, "middle", INK)
    c.text(cx + 94, cy - 36, "kappa = 0.75", 11.5, "middle", INK)
    c.text(cx, cy + r + 22, "source: unit variance in every direction", 11, "middle", INK2)
    c.text(cx, 62, "The read plane", 12.5, "middle", INK, "600")
    # ---- right: who holds what
    c.text(535, 62, "Who holds what", 12.5, "middle", INK, "600")
    c.box(370, 84, 110, 46, "Source X", "d dimensions")
    c.box(520, 84, 170, 46, "One description", "rate R bits per symbol")
    c.arrow(484, 107, 516, 107)
    c.box(400, 180, 130, 50, "Consumer A", "judged on the read u")
    c.box(560, 180, 130, 50, "Consumer B", "judged on the read v")
    c.arrow(580, 134, 480, 176)
    c.arrow(630, 134, 630, 176)
    c.text(465, 248, "distortion at most D_A", 11, "middle", INK2)
    c.text(625, 248, "distortion at most D_B", 11, "middle", INK2)
    c.box(400, 292, 130, 50, "Eraser", "holds the context S", fill=SURFACE, stroke=SERIES[3])
    c.line(696, 107, 706, 107, INK2, 1.5)
    c.line(706, 107, 706, 317, INK2, 1.5)
    c.arrow(706, 317, 536, 317)
    c.text(618, 309, "reset content L", 11, "middle", INK)
    c.text(618, 335, "work = kT ln 2 × L", 11, "middle", INK2)
    c.text(370, 372, "Neither consumer sees S.", 11.5, "start", INK2)
    c.text(18, 388, "Schematic. The 60 degree angle is that of the worked example.", 10.5, "start", INK3, italic=True)
    c.save(p)


# ------------------------------------------------------------------ 26.2 the product floor
def fig_26_2():
    p = reg(CH, "26.2",
            "The rate floor (26.6) for one description that serves two reads. Each curve is the set of distortion "
            "pairs at which the floor is met with equality at the stated rate, drawn for a read plane with kappa = 1 "
            "(two orthogonal reads of unit variance). Below a curve the pair cannot be reached at that rate. "
            "Lowering one consumer's distortion at a fixed rate raises the other's. In this case the floor is the "
            "joint rate-distortion function on the whole square shown, since the exactness condition (26.7) is that "
            "both distortions are at most 1. The dot is the pair of equal distortions 0.25 at 2 bits, which the "
            "second worked example uses.",
            "## The tax in closed form, with a worked example")
    c = Canvas(720, 400, "One description, two reads: the floor on the product of distortions")
    ax = Axes(c, 90, 52, 440, 280, (0, 1), (0, 1), [0, 0.25, 0.5, 0.75, 1], [0, 0.25, 0.5, 0.75, 1],
              "distortion of consumer A", "distortion of consumer B")
    for j, r in enumerate([0.5, 1.0, 2.0]):
        k = 2 ** (-2 * r)
        pts = []
        for i in range(0, 201):
            da = k + (1 - k) * i / 200
            pts.append((ax.X(da), ax.Y(k / da)))
        c.polyline(pts, SERIES[j], 2, title=f"R = {r} bits, product {k:g}")
        mid = math.sqrt(k)
        c.text(ax.X(mid) + 9, ax.Y(mid) - 9, f"R = {r:g} bits", 11, "start", INK)
    _close(_lg(1 / (0.25 * 0.25)), 2.0, 1e-12)        # the worked example: D = 0.25 costs 2 bits
    c.dot(ax.X(0.25), ax.Y(0.25), SERIES[2], 4.5, title="D_A = D_B = 0.25 at R = 2 bits")
    c.text(ax.X(0.05), ax.Y(0.035), "unreachable at 2 bits", 10.5, "start", INK3, italic=True)
    for i, s in enumerate(("product of the two", "distortions is at least", "kappa × 2^(−2R)")):
        c.text(548, 120 + 16 * i, s, 11, "start", INK2)
    c.save(p)


# ------------------------------------------------------------------ 26.3 the tax against the angle
def fig_26_3():
    D = 0.1
    printed = {30: 0.661, 45: 1.161, 60: 1.453, 75: 1.611, 90: 1.661}

    def tax(deg):                                      # equation (26.9), isotropic case, sigma = 1
        return _lg(math.sin(math.radians(deg)) ** 2 / D)

    for deg, v in printed.items():
        _close(tax(deg), v, 6e-4)
    edge = math.degrees(math.acos(1 - D))              # the exactness boundary of (26.8)
    _close(edge, 25.84, 0.005)
    off = 0.122                                        # the exact value at 15 degrees, from the program
    floor15 = _lg(math.sin(math.radians(15)) ** 2 / D ** 2)
    _close(floor15, 1.372, 6e-4)
    _close(floor15 + 0.411 - _lg(1 / D), off, 1.5e-3)
    p = reg(CH, "26.3",
            "The rate tax against the angle between two unit reads of an isotropic source of unit variance, at "
            "equal distortions 0.1. The curve is the closed form (26.9), half the base-2 logarithm of the squared "
            "sine of the angle divided by the distortion. It is exact to the right of the dashed line at 25.84 "
            "degrees, where the exactness condition (26.8) holds. The five dots on the curve are the angles of the "
            "worked table. To the left of the dashed line the floor is strict and the closed form does not apply: "
            "the single dot at 15 degrees is the value 0.122 bits of the max-determinant program, where the closed "
            "form would give a negative number. The tax falls to zero as the reads align.",
            "## The work floor and the discount")
    c = Canvas(720, 400, "The rate tax grows with the angle between the two reads")
    ax = Axes(c, 80, 56, 560, 270, (0, 95), (0, 1.8), [0, 15, 30, 45, 60, 75, 90], [0, 0.5, 1.0, 1.5],
              "angle between the reads, degrees", "rate tax, bits")
    c.add(f'<rect x="{ax.X(0):.1f}" y="{ax.y0}" width="{ax.X(edge) - ax.X(0):.1f}" height="{ax.h}" '
          f'fill="{CRITICAL}" fill-opacity="0.07"/>')
    c.line(ax.X(edge), ax.y0, ax.X(edge), ax.y0 + ax.h, INK3, 1.5, dash="4 4")
    pts = [(ax.X(edge + (90 - edge) * i / 200), ax.Y(tax(edge + (90 - edge) * i / 200))) for i in range(201)]
    c.polyline(pts, SERIES[0], 2, title="closed form (26.9)")
    for deg, v in printed.items():
        c.dot(ax.X(deg), ax.Y(tax(deg)), SERIES[0], 4.5, title=f"{deg} degrees: {v} bits")
        c.text(ax.X(deg) + 7, ax.Y(tax(deg)) + 17, f"{v:.3f}", 11, "start", INK)
    c.dot(ax.X(15), ax.Y(off), CRITICAL, 4.5, title="15 degrees: 0.122 bits, from the program")
    c.text(ax.X(15) + 8, ax.Y(off) - 8, "0.122", 11, "start", INK)
    c.text(ax.X(1), ax.y0 + 16, "floor strict:", 10.5, "start", INK2, italic=True)
    c.text(ax.X(1), ax.y0 + 30, "program value only", 10.5, "start", INK2, italic=True)
    c.text(ax.X(edge) + 6, ax.y0 + 16, "floor exact: D ≤ 1 − |cos θ|", 10.5, "start", INK2, italic=True)
    c.text(ax.X(edge) + 6, ax.y0 + ax.h - 8, "25.84°", 10.5, "start", INK2)
    legend(c, 80, 44, [("closed form, exact", SERIES[0]), ("max-determinant program", CRITICAL)])
    c.save(p)


# ------------------------------------------------------------------ 26.4 the measured gap
def fig_26_4():
    dg, db = 0.401, 0.131                              # measured record distortions, 058 and 059
    gauss = {0.2: (0.470, 0.266), 0.5: (0.257, 0.094)}  # s^2: (predicted, measured)
    binary = {0.1: (0.268, 0.207), 0.25: (0.100, 0.043)}  # q: (predicted, measured)

    def gg(s2, d):                                     # equation (26.14)
        return _lg(1 / (s2 + (1 - s2) * d))

    def gb(q, d):                                      # equation (26.15)
        return 1 - h2(d * (1 - q) + q * (1 - d))

    for s2, (pred, meas) in gauss.items():
        _close(gg(s2, dg), pred, 1e-3)
    for q, (pred, meas) in binary.items():
        _close(gb(q, db), pred, 1e-3)
    _close(0.266 / 0.470, 0.57, 0.005)
    _close(0.094 / 0.257, 0.37, 0.005)
    _close(0.207 / 0.268, 0.77, 0.005)
    _close(0.043 / 0.100, 0.43, 0.005)
    p = reg(CH, "26.4",
            "The gap between rate tax and work tax, predicted and measured on stored codebook records "
            "[replicated], registrations 058 (Gaussian, left) and 059 (binary, right). Each curve is the "
            "prediction as a function of the record's distortion, (26.14) on the left and (26.15) on the right. "
            "The dashed vertical line is the distortion the records actually had, 0.401 and 0.131. On that line "
            "the filled dots are the measured gaps, and the grey dot at zero is the gap with a mismatched context, "
            "which is within 0.003 of zero in all four runs. The measured gaps lie below their curves: the "
            "instrument realized 0.57 and 0.37 of the Gaussian prediction and 0.77 and 0.43 of the binary one.",
            "## GO-11: the exact conditional function for one rank-one read")
    c = Canvas(720, 420, "The measured tax gap is a fraction of the predicted one")
    panels = [
        ("Gaussian source, registration 058", (0, 1), [0, 0.25, 0.5, 0.75, 1], (-0.05, 1.25), [0, 0.5, 1.0],
         [(0.2, "context quality 0.2"), (0.5, "context quality 0.5")], gg, gauss, dg),
        ("Binary source, registration 059", (0, 0.5), [0, 0.1, 0.2, 0.3, 0.4, 0.5], (-0.025, 0.6), [0, 0.2, 0.4, 0.6],
         [(0.1, "crossover 0.1"), (0.25, "crossover 0.25")], gb, binary, db),
    ]
    for k, (name, xlim, xt, ylim, yt, keys, fn, table, dhat) in enumerate(panels):
        ax = Axes(c, 70 + 345 * k, 96, 270, 240, xlim, ylim, xt, yt, "distortion of the record",
                  "tax gap, bits" if k == 0 else "")
        c.text(ax.x0, ax.y0 - 12, name, 12, "start", INK, "600")
        c.line(ax.X(dhat), ax.y0, ax.X(dhat), ax.y0 + ax.h, INK3, 1.5, dash="4 4")
        c.text(ax.X(dhat) + 5, ax.y0 + 12, f"records: {dhat}", 10.5, "start", INK2, italic=True)
        for j, (key, lab) in enumerate(keys):
            col = SERIES[j]
            pts = []
            for i in range(201):
                d = xlim[0] + (xlim[1] - xlim[0]) * i / 200
                pts.append((ax.X(d), ax.Y(fn(key, d))))
            c.polyline(pts, col, 2, title=f"predicted, {lab}")
            pred, meas = table[key]
            c.dot(ax.X(dhat), ax.Y(meas), col, 4.5, title=f"measured, {lab}: {meas} bits")
            c.text(ax.X(dhat) + 9, ax.Y(meas) + 4, f"{meas:.3f}", 11, "start", INK)
            c.text(ax.X(dhat) - 8, ax.Y(pred) + 17, f"{pred:.3f}", 10.5, "end", INK2)
        c.dot(ax.X(dhat), ax.Y(0), SERIES[7], 4, title="mismatched context: within 0.003 of zero")
        c.text(ax.X(dhat) - 9, ax.Y(0) + 15, "mismatched", 10.5, "end", INK2)
        legend(c, ax.x0, 62 + 0, [(lab, SERIES[j]) for j, (key, lab) in enumerate(keys)], 10.5)
    c.text(18, 408, "Curves: predicted. Dots on the dashed line: measured. Small numbers beside the curves: the "
           "prediction at the records' distortion.", 10.5, "start", INK3, italic=True)
    c.save(p)


# ------------------------------------------------------------------ 26.5 the conditional function
def _gstar(rho2, tau2, D):
    """The larger root of the quadratic of equation (26.18)."""
    s = 1 + tau2
    q = D + s - rho2
    return (q + math.sqrt(q * q - 4 * D * s * (1 - rho2))) / (2 * D * s)


def fig_26_5():
    def read_only(D):                                  # the scalar corner of the margin, rho_YS^2 = 1/2
        return _lg((1 + D) / (2 * D))

    def mid(D):                                        # Theorem 2 at (rho^2, tau^2) = (3/4, 1/2)
        return _lg(_gstar(0.75, 0.5, D))

    def gray(D):                                       # Theorem 2 at (1/2, 0): Gray's conditional function
        return max(0.0, _lg(1 / (2 * D)))

    for D, vals in ((0.1, (1.2297, 1.2105, 1.1610)), (0.3, (0.5577, 0.5228, 0.3685))):
        for f, v in zip((read_only, mid, gray), vals):
            _close(f(D), v, 6e-5)
    _close(_lg(_gstar(0.5, 1e-13, 0.3)), gray(0.3), 1e-9)   # the quadratic reduces to Gray as tau^2 -> 0
    _close(_gstar(0.75, 0.5, 0.3), 2.0642, 5e-5)
    p = reg(CH, "26.5",
            "The reset content of one consumer against distortion, for three situations in which the read and the "
            "context have the same joint law (squared correlation one half). Top curve: the record encodes the "
            "read alone. Bottom curve: the context is a function of the source, and the optimal record attains "
            "Gray's conditional function, which is zero from distortion 0.5 upward. Middle curve: Theorem 2, "
            "equation (26.18), for squared correlation 0.75 with the computable part of the context and noise "
            "variance 0.5. The curves differ although the law of the read and the context is the same, so the "
            "reset content is not a function of that law.",
            "## The frontier: two water levels and two corners")
    c = Canvas(720, 420, "Same read and context statistics, three different reset costs")
    ax = Axes(c, 80, 72, 560, 280, (0, 1), (0, 1.6), [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1], [0, 0.5, 1.0, 1.5],
              "distortion D of the consumer's read", "reset content L(D), bits")
    c.line(ax.X(0.3), ax.Y(0), ax.X(0.3), ax.Y(0.72), INK3, 1.5, dash="4 4")
    for j, (f, name) in enumerate(((read_only, "read-only record"), (mid, "Theorem 2"), (gray, "Gray"))):
        pts = [(ax.X(D), ax.Y(f(D))) for D in [0.055 + (1 - 0.055) * i / 300 for i in range(301)] if f(D) <= 1.6]
        c.polyline(pts, SERIES[j], 2, title=name)
        c.dot(ax.X(0.3), ax.Y(f(0.3)), SERIES[j], 4.5, title=f"{name} at D = 0.3: {f(0.3):.4f} bits")
    c.text(ax.X(0.55), ax.Y(1.30), "At distortion 0.3, top to bottom:", 11.5, "start", INK, "600")
    for i, (v, name) in enumerate(((0.5577, "read-only record"), (0.5228, "Theorem 2"), (0.3685, "Gray"))):
        c.text(ax.X(0.55), ax.Y(1.30) + 18 * (i + 1), f"{v:.4f} bits, {name}", 11.5, "start", INK2)
    c.text(ax.X(0.52), ax.Y(0.62), "Gray's curve is zero from distortion 0.5:", 10.5, "start", INK2, italic=True)
    c.text(ax.X(0.52), ax.Y(0.62) + 14, "the record is then a function of the context", 10.5, "start", INK2,
           italic=True)
    legend(c, 80, 50, [("read-only record", SERIES[0]), ("Theorem 2, half computable", SERIES[1]),
                       ("Gray, computable context", SERIES[2])], 10.5)
    c.save(p)


# ------------------------------------------------------------------ 26.6 the frontier
def _frontier(alpha, rho2=0.75, tau2=0.5, D=0.3):
    """Solve the two-water-level system (26.21)-(26.22) by damped fixed-point iteration."""
    rho, s = math.sqrt(rho2), 1 + tau2
    g0 = g1 = D
    for _ in range(4000):
        a = 1 - alpha * g0 - (1 - alpha) * g1
        m = a * rho / (s - (1 - alpha) * g1)
        b = (1 - alpha) * g1 * m
        n = D - ((1 - a) ** 2 - 2 * (1 - a) * b * rho + b * b)
        q0 = a * a + b * b + 2 * a * b * rho
        q1 = q0 - (a * rho + b) ** 2 / s
        n0, n1 = n / (q0 + n), n / (q1 + n)
        if abs(n0 - g0) + abs(n1 - g1) < 1e-14:
            break
        g0, g1 = 0.5 * (g0 + n0), 0.5 * (g1 + n1)
    return _lg(1 / g0), _lg(1 / g1), a, b


def fig_26_6():
    r1, l1, a1, b1 = _frontier(1.0)                    # the rate-optimal corner
    r0, l0, a0, b0 = _frontier(0.0)                    # the work-optimal corner
    rh, lh, _, _ = _frontier(0.5)
    _close(r1, 0.8685, 6e-5); _close(l1, 0.5577, 6e-5)
    _close(r0, 0.9085, 6e-5); _close(l0, 0.5228, 6e-5)
    _close(rh, 0.8772, 6e-5); _close(lh, 0.5328, 6e-5)
    _close(r0 - r1, 0.0400, 6e-5); _close(l1 - l0, 0.0349, 6e-5)
    _close(a1, 0.7, 1e-9); _close(b1, 0.0, 1e-9)
    _close(a0, 0.5155, 6e-5); _close(b0, 0.2130, 6e-5)
    _close(l0, _lg(_gstar(0.75, 0.5, 0.3)), 1e-9)      # the work corner is Theorem 2's value
    p = reg(CH, "26.6",
            "The rate and reset-content frontier of one consumer for squared correlation 0.75, context noise "
            "variance 0.5 and distortion 0.3, computed from the two-water-level system (26.21) to (26.23). Points "
            "above and to the right of the curve are achievable. The upper left end is the rate-optimal channel, "
            "which ignores the context direction (b = 0). The lower right end is the work-optimal channel of "
            "Theorem 2, which mixes in the computable part of the context (b = 0.213). The hollow marker is the "
            "pair of the two minima, which no channel attains: the frontier misses it by 0.0400 bits of rate at "
            "one end and 0.0349 bits of reset content at the other.",
            "## Two consumers, and the correction of Conjecture 3")
    c = Canvas(720, 420, "A misaligned context puts the two optima at different channels")
    ax = Axes(c, 90, 60, 540, 290, (0.86, 0.92), (0.515, 0.565), [0.86, 0.87, 0.88, 0.89, 0.90, 0.91, 0.92],
              [0.52, 0.53, 0.54, 0.55, 0.56], "rate R, bits", "reset content L, bits")
    pts = []
    for i in range(101):
        r, l, _, _ = _frontier(i / 100)
        pts.append((ax.X(r), ax.Y(l)))
    # the achievable side
    poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f" {ax.X(0.8685):.1f},{ax.Y(0.565):.1f} " \
        f"{ax.X(0.92):.1f},{ax.Y(0.565):.1f} {ax.X(0.92):.1f},{ax.Y(0.5228):.1f}"
    c.add(f'<polygon points="{poly}" fill="{SERIES[0]}" fill-opacity="0.10"/>')
    c.line(ax.X(r1), ax.Y(0.515), ax.X(r1), ax.Y(0.565), INK3, 1.2, dash="4 4")
    c.line(ax.X(0.86), ax.Y(l0), ax.X(0.92), ax.Y(l0), INK3, 1.2, dash="4 4")
    c.polyline(pts, SERIES[0], 2.5, title="frontier")
    c.dot(ax.X(r1), ax.Y(l1), SERIES[1], 5, title="rate-optimal: R 0.8685, L 0.5577")
    c.dot(ax.X(r0), ax.Y(l0), SERIES[2], 5, title="work-optimal: R 0.9085, L 0.5228")
    c.dot(ax.X(rh), ax.Y(lh), SERIES[0], 4, title="weight 0.5: R 0.8772, L 0.5328")
    c.add(f'<circle cx="{ax.X(r1):.1f}" cy="{ax.Y(l0):.1f}" r="5" fill="{SURFACE}" stroke="{INK2}" stroke-width="1.5"/>')
    c.text(ax.X(r1) + 10, ax.Y(l1) - 4, "rate-optimal, b = 0", 11, "start", INK, "600")
    c.text(ax.X(r1) + 10, ax.Y(l1) + 11, "(0.8685, 0.5577)", 11, "start", INK2)
    c.text(ax.X(r0) - 4, ax.Y(l0) - 26, "work-optimal, b = 0.213", 11, "end", INK, "600")
    c.text(ax.X(r0) - 4, ax.Y(l0) - 11, "(0.9085, 0.5228)", 11, "end", INK2)
    c.text(ax.X(rh) + 9, ax.Y(lh) - 7, "weight 0.5: (0.8772, 0.5328)", 11, "start", INK2)
    c.text(ax.X(r1) - 8, ax.Y(l0) + 18, "both minima:", 10.5, "end", INK2, italic=True)
    c.text(ax.X(r1) - 8, ax.Y(l0) + 32, "not attained", 10.5, "end", INK2, italic=True)
    # the two excesses
    ym = ax.Y(l0) + 16
    c.line(ax.X(r1) + 8, ym, ax.X(r0), ym, INK2, 1.2)
    c.line(ax.X(r0), ym - 4, ax.X(r0), ym + 4, INK2, 1.2)
    c.text((ax.X(r1) + ax.X(r0)) / 2, ym + 15, "0.0400 bits of rate", 11, "middle", INK)
    xm = ax.X(r1) - 14
    c.line(xm, ax.Y(l1), xm, ax.Y(l0) - 8, INK2, 1.2)
    c.line(xm - 4, ax.Y(l1), xm + 4, ax.Y(l1), INK2, 1.2)
    c.text(xm - 6, (ax.Y(l1) + ax.Y(l0)) / 2 - 2, "0.0349", 11, "end", INK)
    c.text(xm - 6, (ax.Y(l1) + ax.Y(l0)) / 2 + 12, "bits", 11, "end", INK)
    c.text(ax.X(0.9), ax.Y(0.553), "achievable", 12, "middle", INK, "600")
    c.save(p)
