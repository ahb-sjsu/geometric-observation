"""Figures for Chapter 28, "The Adversarial Observer" (2026-12-02).

Every curve is a formula the chapter states, and every number drawn is printed in the
chapter; each function asserts the agreement. Figures 28.1 and 28.6 are schematics and
say so.
"""

import math

from figkit import BORDER, BOX, CRITICAL, GRID, INK, INK2, INK3, SERIES, SURFACE, Axes, Canvas, legend, reg

CH = "chapters/ch28_the_adversarial_observer.md"


def j_of(t, mu, s2, lam, k):
    """The function J(t) of (28.17)."""
    v = lam * k * t
    for m, s in zip(mu, s2):
        if lam * m < s:                     # conceded
            v += lam * max(m - t, 0.0)
        else:                               # shieldable
            v += s * max(1 - t / m, 0.0)
    return v


def _frame(c, x, y, w, h, stroke, fill=BOX, width=1.4):
    c.add(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="6" fill="{fill}" '
          f'stroke="{stroke}" stroke-width="{width}"/>')


# ------------------------------------------------------------------ 28.1 schematic of the game
def fig_28_1():
    p = reg(CH, "28.1",
            "A schematic of the disclosure game. The encoder holds a private type X and commits to a record "
            "A = FX + W, with a gain F and added noise W. Two parties read the same record. The value functional "
            "charges the record for departing from the value-ideal policy S and for the noise. The adversary reads "
            "k directions of the record, chosen after the policy is fixed, and the variance it resolves of the "
            "exploitable combination HX is charged at price lambda. The encoder minimizes the sum of the two "
            "charges. Schematic of the definitions (28.1) to (28.4); it shows no measurement.",
            "## Theorem 1: leakage depends on the policy only through $K$")
    c = Canvas(720, 400, "One record, two readers with opposite signs")
    # left: type and encoder
    c.box(24, 150, 120, 56, "Private type X", "Gaussian, unit covariance")
    c.box(190, 150, 170, 56, "Record A = FX + W", "gain F, added noise W (dither)")
    c.arrow(148, 178, 186, 178)
    c.text(275, 138, "the encoder commits first", 11, "middle", INK2, italic=True)
    # top branch: value
    _frame(c, 420, 62, 276, 78, SERIES[0])
    c.text(558, 86, "Value functional", 12.5, "middle", INK, "600")
    c.text(558, 105, "wants the record close to the ideal S", 11, "middle", INK2)
    c.text(558, 124, "charge: ‖F − S‖² + tr Σw", 11.5, "middle", INK)
    # bottom branch: adversary
    _frame(c, 420, 216, 276, 96, CRITICAL)
    c.text(558, 240, "Adversary", 12.5, "middle", INK, "600")
    c.text(558, 259, "reads k directions: Y = ΘA, Θ chosen last", 11, "middle", INK2)
    c.text(558, 278, "resolves variance R(Θ) of Z = HX", 11, "middle", INK2)
    c.text(558, 298, "charge: λ × max over Θ of R(Θ)", 11.5, "middle", INK)
    # arrows from record to both
    c.line(360, 166, 388, 166, INK2, 1.5)
    c.line(388, 166, 388, 101, INK2, 1.5)
    c.arrow(388, 101, 416, 101)
    c.line(360, 190, 388, 190, INK2, 1.5)
    c.line(388, 190, 388, 264, INK2, 1.5)
    c.arrow(388, 264, 416, 264)
    # the objective
    _frame(c, 24, 336, 672, 44, BORDER, fill=SURFACE)
    c.text(360, 356, "The encoder minimizes  J = ‖F − S‖² + tr Σw + λ max R(Θ)", 12.5, "middle", INK, "600")
    c.text(360, 373, "Silence costs value; a faithful record costs leakage.", 11, "middle", INK2)
    c.text(24, 250, "Schematic of the definitions.", 10.5, "start", INK3, italic=True)
    c.text(24, 265, "It shows no measurement.", 10.5, "start", INK3, italic=True)
    c.save(p)


# ------------------------------------------------------------------ 28.2 shrink and dither in one coordinate
def fig_28_2():
    def shrink(r):
        return (1 - r) ** 2

    def dither(r):
        return r * (1 - r)

    # the identity behind the split, and the worked example's numbers
    for i in range(101):
        r = i / 100
        assert abs(shrink(r) + dither(r) - (1 - r)) < 1e-12
    assert abs(shrink(0.25) - 9 / 16) < 1e-12 and abs(dither(0.25) - 3 / 16) < 1e-12
    assert abs((1 - 0.25) - 0.75) < 1e-12
    assert abs(max(dither(i / 1000) for i in range(1001)) - 0.25) < 1e-9
    p = reg(CH, "28.2",
            "The least cost of revealing a fraction rho of one coordinate, in units of the value weight, from (28.12). "
            "The total is the straight line 1 - rho. It splits into the cost of shrinking the gain, (1 - rho) squared, "
            "and the cost of the added noise, rho (1 - rho), which is largest at rho = 1/2. At rho = 1/4, the "
            "contested coordinate of Worked example 1, the two parts are 9/16 and 3/16. A record with no added noise "
            "can sit only at the two ends, rho = 0 or rho = 1. Drawn from the formula; it shows no measurement.",
            "## Theorem 2: the partition and the tie")
    c = Canvas(720, 400, "Partial revelation is paid partly in noise")
    ax = Axes(c, 70, 66, 520, 268, (0, 1), (0, 1.05), [0, 0.25, 0.5, 0.75, 1], [0, 0.25, 0.5, 0.75, 1],
              "revealed fraction ρ of the coordinate", "cost / value weight")
    rs = [i / 200 for i in range(201)]
    c.polyline([(ax.X(r), ax.Y(1 - r)) for r in rs], SERIES[0], 2, title="total, 1 - rho")
    c.polyline([(ax.X(r), ax.Y(shrink(r))) for r in rs], SERIES[2], 2, title="shrink, (1 - rho)^2")
    c.polyline([(ax.X(r), ax.Y(dither(r))) for r in rs], SERIES[1], 2, title="noise, rho (1 - rho)")
    c.line(ax.X(0.25), ax.Y(0), ax.X(0.25), ax.Y(0.75), INK3, 1.5, dash="4 4")
    c.dot(ax.X(0.25), ax.Y(0.75), SERIES[0], 4.5, title="rho = 1/4, total 3/4")
    c.dot(ax.X(0.25), ax.Y(9 / 16), SERIES[2], 4.5, title="rho = 1/4, shrink 9/16")
    c.dot(ax.X(0.25), ax.Y(3 / 16), SERIES[1], 4.5, title="rho = 1/4, noise 3/16")
    c.text(ax.X(0.25) + 10, ax.Y(0.75) - 6, "3/4", 11, "start", INK)
    c.text(ax.X(0.25) - 10, ax.Y(9 / 16) + 14, "9/16", 11, "end", INK)
    c.text(ax.X(0.25) + 10, ax.Y(3 / 16) + 16, "3/16", 11, "start", INK)
    for r in (0.0, 1.0):
        c.dot(ax.X(r), ax.Y(1 - r), INK, 5, title=f"no added noise: rho = {r:g}")
    c.text(ax.X(0) + 12, ax.Y(1.0) - 8, "no added noise: only ρ = 0 ...", 11, "start", INK2)
    c.text(ax.X(1) + 12, ax.Y(0.0) - 14, "... or ρ = 1", 11, "start", INK2)
    legend(c, 70, 50, [("total, 1 − ρ", SERIES[0]), ("shrinking the gain, (1 − ρ)²", SERIES[2]),
                       ("added noise, ρ(1 − ρ)", SERIES[1])])
    c.save(p)


# ------------------------------------------------------------------ 28.3 the refuting instance
def fig_28_3():
    mu = [5.0, 3.0, 2.0, 1.0]
    s2 = [10.0, 0.1, 0.1, 0.1]
    lam, k = 1.0, 2

    def j(t):
        return j_of(t, mu, s2, lam, k)

    assert abs(j(0) - 5.3) < 1e-12
    # the values printed in the chapter
    for t, want in ((1, 6.117), (2, 7.033), (3, 8.0), (5, 10.0)):
        assert abs(j(t) - want) < 6e-4
    slope0 = lam * (k - 1) - (0.1 / 3 + 0.1 / 2 + 0.1 / 1)
    assert abs(slope0 - 0.817) < 6e-4 and slope0 > 0
    assert all(j(m) > j(0) for m in mu)
    ts = [5.5 * i / 220 for i in range(221)]
    p = reg(CH, "28.3",
            "The function J(t) of the corrected Theorem 3 on the instance that refuted the sealed statement: weights "
            "(5, 3, 2, 1), value weights (10, 0.1, 0.1, 0.1), price 1, attention budget 2. J is convex and piecewise "
            "linear, and here it rises from t = 0, so the attention water level is 0. The sealed statement placed the "
            "level at one of the weights, marked on the curve, and J is larger at every one of them than its value "
            "5.3 at 0. This is the blackout case the sealed statement missed.",
            "## The corrected statement, at its grade")
    c = Canvas(720, 400, "The level can be zero: J(t) on the refuting instance")
    ax = Axes(c, 70, 66, 540, 266, (0, 5.5), (0, 12), [0, 1, 2, 3, 4, 5], [0, 2, 4, 6, 8, 10, 12],
              "water level t", "J(t)")
    c.polyline([(ax.X(t), ax.Y(j(t))) for t in ts], SERIES[0], 2, title="J(t)")
    c.dot(ax.X(0), ax.Y(j(0)), CRITICAL, 5, title="minimum, J(0) = 5.3")
    c.text(ax.X(0) + 12, ax.Y(j(0)) + 22, "minimum: J(0) = 5.3, slope +0.817", 11, "start", INK)
    c.text(ax.X(0) + 12, ax.Y(j(0)) + 38, "the level is 0: blackout", 11, "start", INK2)
    for m in mu:
        c.dot(ax.X(m), ax.Y(j(m)), SERIES[1], 4.5, title=f"t = {m:g}, J = {j(m):.3f}")
        c.text(ax.X(m), ax.Y(j(m)) - 12, f"{j(m):.2f}", 10.5, "middle", INK)
    c.text(ax.X(3.3), ax.Y(5.2), "sealed (refuted): the level is at a weight", 11, "start", INK2, italic=True)
    legend(c, 70, 50, [("J(t)", SERIES[0]), ("J at the weights", SERIES[1]), ("the minimum", CRITICAL)])
    c.save(p)


# ------------------------------------------------------------------ 28.4 the six-coordinate instance
MU6 = [4.0, 2.5, 1.8, 1.0, 0.55, 0.3]
S26 = [0.5, 3.0, 0.4, 2.0, 0.3, 0.25]
RHO6 = [0.25, 1.0, 1 / 1.8, 1.0, 1.0, 1.0]
THETA6 = [0.125, 1.0, 0.4 / 1.8, 2 - 1 - 0.125 - 0.4 / 1.8, 0.0, 0.0]
CLASS6 = ["contested", "conceded", "contested", "level", "submerged", "submerged"]


def fig_28_4():
    lam, k = 1.0, 2

    def j(t):
        return j_of(t, MU6, S26, lam, k)

    # printed values: J(1) = 4.0528, J(0) = 4.95, the slopes, the attentions, the tie
    assert abs(j(1) - 4.0528) < 5e-5 and abs(j(0) - 4.95) < 1e-12
    bps = [0, 0.3, 0.55, 1, 1.8, 2.5]
    slopes = [(j(b) - j(a)) / (b - a) for a, b in zip(bps, bps[1:])]
    for got, want in zip(slopes, (-1.726, -0.893, -0.347, 0.653, 0.875)):
        assert abs(got - want) < 6e-4
    assert min(j(i / 1000) for i in range(4001)) >= j(1) - 1e-12
    assert abs(sum(THETA6) - k) < 1e-12 and abs(THETA6[3] - 0.653) < 6e-4
    g = [m * r for m, r in zip(MU6, RHO6)]
    gs = sorted(g, reverse=True)
    assert abs(gs[1] - gs[2]) < 1e-12 and abs(gs[0] + gs[1] - 3.5) < 1e-12
    cost = sum(s * (1 - r) for s, r in zip(S26, RHO6))
    assert abs(cost + lam * 3.5 - j(1)) < 1e-12
    p = reg(CH, "28.4",
            "Worked example 3, the six-coordinate instance. Left: J(t) from (28.22), with its minimum 4.0528 at the "
            "water level t = 1; J(0) = 4.95. Right: for each coordinate, the outline is the weight, which is the leak "
            "offered at full revelation, and the filled bar is the leak offered at the optimum. The two contested "
            "coordinates are shielded down to the level, so three coordinates offer exactly 1 and the second and "
            "third largest leaks tie. The reader's attention is printed under each coordinate and sums to 2. Drawn "
            "from the formulas and the hand-computed values in the text, which the governed run of registration 090 "
            "reproduces.",
            "## The audits of the correction")
    c = Canvas(720, 420, "Contested coordinates are shielded down to the water level")
    # left panel
    ax = Axes(c, 62, 70, 240, 250, (0, 2.6), (3.8, 5.4), [0, 0.5, 1, 1.5, 2, 2.5], [4.0, 4.4, 4.8, 5.2],
              "water level t", "J(t)")
    ts = [2.6 * i / 260 for i in range(261)]
    c.polyline([(ax.X(t), ax.Y(j(t))) for t in ts], SERIES[0], 2, title="J(t)")
    for b in (0.3, 0.55, 1.8, 2.5):
        c.dot(ax.X(b), ax.Y(j(b)), SERIES[0], 3, title=f"breakpoint t = {b:g}, J = {j(b):.3f}")
    c.dot(ax.X(1), ax.Y(j(1)), CRITICAL, 5, title="minimum, J(1) = 4.0528")
    c.text(ax.X(1), ax.Y(j(1)) + 22, "minimum 4.0528 at t = 1", 11, "middle", INK)
    c.text(ax.X(0) + 8, ax.Y(4.95) - 8, "J(0) = 4.95", 11, "start", INK)
    # right panel
    bx = Axes(c, 392, 70, 300, 250, (0, 6), (0, 4.4), (), [0, 1, 2, 3, 4], "", "leak offered")
    slot = bx.w / 6
    for i in range(6):
        xc = bx.x0 + slot * (i + 0.5)
        yo = bx.Y(MU6[i])
        c.add(f'<rect x="{xc - 13:.2f}" y="{yo:.2f}" width="26" height="{bx.Y(0) - yo:.2f}" rx="3" fill="none" '
              f'stroke="{INK3}" stroke-width="1.2" stroke-dasharray="3 3"/>')
        col = {"contested": SERIES[1], "conceded": SERIES[2], "level": SERIES[0], "submerged": SERIES[7]}[CLASS6[i]]
        c.rect(xc - 11, bx.Y(g[i]), 22, bx.Y(0) - bx.Y(g[i]), col,
               title=f"coordinate {i + 1}, {CLASS6[i]}: weight {MU6[i]:g}, offers {g[i]:.3g}")
        c.text(xc, bx.y0 + bx.h + 16, str(i + 1), 11, "middle", INK2)
        c.text(xc, bx.y0 + bx.h + 34, f"{THETA6[i]:.3f}".rstrip("0").rstrip(".") if THETA6[i] not in (0.0, 1.0)
               else f"{THETA6[i]:.0f}", 10.5, "middle", INK)
    c.line(bx.x0, bx.Y(1), bx.x0 + bx.w, bx.Y(1), INK, 1.5, dash="5 4")
    c.text(bx.x0 + bx.w, bx.Y(1) - 7, "level t = 1", 11, "end", INK)
    c.text(bx.x0 - 8, bx.y0 + bx.h + 16, "coordinate", 10.5, "end", INK2)
    c.text(bx.x0 - 8, bx.y0 + bx.h + 34, "attention", 10.5, "end", INK2)
    c.text(bx.x0 + slot * 0.5 + 20, bx.Y(4.0) + 4, "weight 4, offers 1", 10.5, "start", INK2)
    for lx, lab, col in ((392, "contested", SERIES[1]), (478, "conceded", SERIES[2]), (562, "level", SERIES[0]),
                         (620, "submerged", SERIES[7])):
        c.add(f'<rect x="{lx}" y="383" width="12" height="12" rx="3" fill="{col}"/>')
        c.text(lx + 17, 393, lab, 11, "start", INK2)
    c.text(62, 392, "Dashed outline: the weight (leak at full revelation).", 10.5, "start", INK3, italic=True)
    c.save(p)


# ------------------------------------------------------------------ 28.5 the binary frontier
def fig_28_5():
    def e(r):
        return (1 - math.sqrt(r)) / 2

    rho_pts = [0.1, 0.3, 0.5, 0.7, 0.9]
    err_pts = [0.3419, 0.2261, 0.1464, 0.0817, 0.0257]        # governed run of 091, as printed
    for r, v in zip(rho_pts, err_pts):
        assert abs(e(r) - v) < 6e-5
    dev = max((1 - i / 10000) / 2 - e(i / 10000) for i in range(10001))
    assert abs(dev - 0.125) < 1e-6
    assert abs(((1 - 0.25) / 2 - e(0.25)) - 0.125) < 1e-12
    assert abs(e(0.5625) - 0.125) < 1e-12 and abs(12 * e(0.5625) - 1.5) < 1e-12
    p = reg(CH, "28.5",
            "The cost of shielding one binary spot, as an error probability against the resolved-variance ratio rho. "
            "The curve is the frontier (1 - sqrt(rho))/2 of the symmetric channel, (28.24). The five points are the "
            "least errors found by the optimizer in the governed run of registration 091, which lie on the curve. "
            "The dashed straight line (1 - rho)/2 joins the same end points and has the shape of the Gaussian cost of "
            "Theorem 1; the frontier lies below it by at most 0.125, at rho = 1/4. The marked point at rho = 0.5625 "
            "is spot 1 of Worked example 4.",
            "## Theorems 4 to 6")
    c = Canvas(720, 400, "The binary shielding frontier is convex, not linear")
    ax = Axes(c, 70, 66, 520, 268, (0, 1), (0, 0.52), [0, 0.25, 0.5, 0.75, 1], [0, 0.1, 0.2, 0.3, 0.4, 0.5],
              "resolved-variance ratio ρ", "error probability Pr[A ≠ X]")
    rs = [i / 400 for i in range(401)]
    c.line(ax.X(0), ax.Y(0.5), ax.X(1), ax.Y(0), INK3, 2, dash="6 4")
    c.polyline([(ax.X(r), ax.Y(e(r))) for r in rs], SERIES[0], 2, title="(1 - sqrt(rho))/2")
    c.line(ax.X(0.25), ax.Y(e(0.25)), ax.X(0.25), ax.Y(0.375), INK2, 1.5)
    c.text(ax.X(0.25) + 8, ax.Y(0.425), "gap 0.125 at ρ = 1/4", 11, "start", INK)
    for r, v in zip(rho_pts, err_pts):
        c.dot(ax.X(r), ax.Y(v), SERIES[1], 4.5, title=f"rho = {r}, least error found {v}")
    c.dot(ax.X(0.5625), ax.Y(0.125), CRITICAL, 5, title="Worked example 4, spot 1: rho = 0.5625, error 0.125")
    c.text(ax.X(0.5625) + 4, ax.Y(0.125) + 26, "Worked example 4, spot 1:", 11, "end", INK)
    c.text(ax.X(0.5625) + 4, ax.Y(0.125) + 41, "ρ = 0.5625, error 0.125", 11, "end", INK2)
    c.text(ax.X(0.62), ax.Y(0.215), "straight line (1 − ρ)/2,", 11, "start", INK2, italic=True)
    c.text(ax.X(0.62), ax.Y(0.215) + 15, "the Gaussian shape", 11, "start", INK2, italic=True)
    legend(c, 70, 50, [("frontier (1 − √ρ)/2", SERIES[0]), ("optimizer, governed run 091", SERIES[1]),
                       ("Worked example 4", CRITICAL)])
    c.save(p)


# ------------------------------------------------------------------ 28.6 the standing of each part
def fig_28_6():
    p = reg(CH, "28.6",
            "The standing of each part of ledger row GO-16, as the row's class cell and the audit rows give it. "
            "Theorems 1 and 2 and the measured discrete twin are predicted, under registrations 090 and 091. Theorem "
            "3 as sealed in registration 090 is refuted (NEG-17). Theorem 3 as corrected is netted in continuous "
            "integration, ungoverned and not re-registered, and has no class. Theorems 4 to 6 have no registration "
            "and sit under the campaign's exploratory status, with Theorem 6 settled for one glance only. Schematic "
            "of the status list at the head of the chapter; it adds no claim.",
            "## What is still open")
    c = Canvas(720, 420, "One ledger row, four different standings")
    rows = [
        ("Theorem 1: revelation reduction", "[predicted]", "registration 090; stands after VI-30", SERIES[0]),
        ("Theorem 2: partition and tie", "[predicted]", "registration 090; stands after VI-30", SERIES[0]),
        ("Theorem 3 as sealed in 090", "[refuted]", "NEG-17, VI-30: the level can be zero", CRITICAL),
        ("Theorem 3 as corrected", "no class", "netted 9/9 in CI, ungoverned (VI-33, VI-35)", SERIES[5]),
        ("Discrete twin, measured", "[predicted]", "registration 091, 4/4", SERIES[0]),
        ("Theorems 4 to 6", "[exploratory]", "no registration; audited by VI-31", SERIES[2]),
        ("The campaign as a whole", "[exploratory]", "pending an operational face", SERIES[2]),
    ]
    x0, y0, rh = 24, 62, 44
    c.text(x0 + 10, y0 - 8, "Part of row GO-16", 11, "start", INK2)
    c.text(304, y0 - 8, "Standing", 11, "start", INK2)
    c.text(436, y0 - 8, "On what", 11, "start", INK2)
    for i, (name, cls, why, col) in enumerate(rows):
        y = y0 + i * rh
        _frame(c, x0, y, 672, rh - 8, col if cls == "[refuted]" else BORDER,
               fill=BOX, width=2 if cls == "[refuted]" else 1)
        c.add(f'<rect x="{x0:.2f}" y="{y:.2f}" width="7" height="{rh - 8:.2f}" rx="3" fill="{col}"/>')
        c.text(x0 + 18, y + 22, name, 12, "start", INK, "600")
        c.text(304, y + 22, cls, 12, "start", INK, "600")
        c.text(436, y + 22, why, 11, "start", INK2)
    yl = y0 + len(rows) * rh + 14
    legend(c, x0, yl, [("predicted", SERIES[0]), ("refuted", CRITICAL), ("netted, ungoverned", SERIES[5]),
                       ("exploratory", SERIES[2])], size=11)
    c.text(696, yl + 1, "Schematic of the status list; it adds no claim.", 10.5, "end", INK3, italic=True)
    c.save(p)
