"""Figures for Chapter 29, "Observation for Estimation and Control" (2026-12-02).

Every number drawn here is printed in the chapter, and every curve is a formula the chapter
states. Figure 29.1 is a schematic and says so. Figures 29.2 and 29.4 (left) draw the
chapter's worked examples; Figures 29.3, 29.4 (right), 29.5 and 29.6 draw numbers the chapter
prints from the committed result files of ledger rows GO-EC-2, 4, 6 and 7.
"""

import math

from figkit import BORDER, BOX, CRITICAL, GOOD, GRID, INK, INK2, INK3, SERIES, SURFACE, Axes, Canvas, legend, reg

CH = "chapters/ch29_estimation_and_control.md"


def _ring(c, x, y, col, r=4.5, title=None):
    """An open marker: surface fill, coloured ring."""
    t = f"<title>{title}</title>" if title else ""
    c.add(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{SURFACE}" stroke="{col}" stroke-width="2">{t}</circle>')


# ------------------------------------------------------------------ 29.1 schematic
def fig_29_1():
    p = reg(CH, "29.1",
            "A schematic of where the read operator enters. A Kalman filter turns measurements into an estimate and an "
            "error covariance, and the consumer reads the estimate. A fixed read operator does not change the filter "
            "(Proposition 1). The composition of equation (29.3) is used for three decisions, each labelled with the "
            "ledger rows that test it. The drawing shows structure only and carries no measurement.",
            "## What is prior work and what the ledger records as new")
    c = Canvas(720, 420, "The read operator enters at three decisions and leaves the filter alone")
    y, h, w = 58, 54, 138
    xs = [24, 200, 376, 552]
    boxes = [("Plant", "state x"),
             ("Sensors", "30 candidates, 3 per step"),
             ("Kalman filter", "estimate and covariance Σ"),
             ("Consumer C", "read operator P_C")]
    for x, (a, b) in zip(xs, boxes):
        c.box(x, y, w, h, a, b)
    for x in xs[:-1]:
        c.arrow(x + w + 4, y + h / 2, x + w + 32, y + h / 2)
    # the composition
    cx, cy, cw, chh = 252, 176, 216, 56
    c.box(cx, cy, cw, chh, "tr(P_C Σ), equation (29.3)", "what is unknown, weighted by what is read",
          fill=SURFACE, stroke=SERIES[0])
    c.line(xs[2] + w / 2, y + h + 4, xs[2] + w / 2 - 40, cy - 6, INK2, 1.5)
    c.arrow(xs[2] + w / 2 - 40, cy - 6, xs[2] + w / 2 - 40, cy - 2)
    c.line(xs[3] + w / 2, y + h + 4, xs[3] + w / 2, cy + chh / 2, INK2, 1.5)
    c.arrow(xs[3] + w / 2, cy + chh / 2, cx + cw + 6, cy + chh / 2)
    c.text(xs[2] + w / 2 - 48, cy - 16, "Σ", 12, "end", INK2)
    c.text(xs[3] + w / 2 + 8, cy + 6, "P_C, probed", 11, "start", INK2)
    c.text(xs[3] + w / 2 + 8, cy + 21, "by queries", 11, "start", INK2)
    # the three decisions
    dy, dh, dw = 300, 64, 208
    dxs = [24, 256, 488]
    decs = [("Which sensors to read", "GO-EC-2, 3, 5, 6", SERIES[0]),
            ("When to transmit", "GO-EC-4", SERIES[1]),
            ("What the controller penalizes", "GO-EC-7", SERIES[2])]
    for x, (a, b, col) in zip(dxs, decs):
        c.add(f'<rect x="{x:.2f}" y="{dy:.2f}" width="{dw:.2f}" height="{dh:.2f}" rx="6" fill="{BOX}" '
              f'stroke="{col}" stroke-width="1.5"/>')
        c.text(x + dw / 2, dy + 27, a, 12.5, "middle", INK, "600")
        c.text(x + dw / 2, dy + 46, "ledger rows " + b, 11, "middle", INK2)
    mx, my = cx + cw / 2, cy + chh + 4
    for x in dxs:
        c.arrow(mx, my, x + dw / 2, dy - 6)
    c.text(24, 268, "decisions", 11.5, "start", INK2, italic=True)
    c.text(24, 162, "Fixed P_C: the estimate is the", 11, "start", INK2)
    c.text(24, 177, "posterior mean, unchanged", 11, "start", INK2)
    c.text(24, 192, "(Proposition 1).", 11, "start", INK2)
    c.text(24, 396, "Schematic. Structure only, no measurement.", 10.5, "start", INK3, italic=True)
    c.save(p)


# ------------------------------------------------------------------ 29.2 worked example ellipses
def _upd(S, h, r):
    """Kalman covariance update (29.9) for one scalar measurement, 2 by 2."""
    Sh = (S[0][0] * h[0] + S[0][1] * h[1], S[1][0] * h[0] + S[1][1] * h[1])
    s = h[0] * Sh[0] + h[1] * Sh[1] + r
    return [[S[0][0] - Sh[0] * Sh[0] / s, S[0][1] - Sh[0] * Sh[1] / s],
            [S[1][0] - Sh[1] * Sh[0] / s, S[1][1] - Sh[1] * Sh[1] / s]]


def _axes2(S):
    """Semi-axes and angle (degrees, counter-clockwise from x) of the 1-sd ellipse of a 2 by 2 covariance."""
    a, b, d = S[0][0], S[0][1], S[1][1]
    m, q = (a + d) / 2, math.hypot((a - d) / 2, b)
    ang = 0.5 * math.degrees(math.atan2(2 * b, a - d))
    return math.sqrt(m + q), math.sqrt(m - q), ang


def fig_29_2():
    S0 = [[2.0, 1.0], [1.0, 2.0]]
    SA, SB = _upd(S0, (1, 0), 1.0), _upd(S0, (0, 1), 1.0)
    for got, want in ((SA, [[2 / 3, 1 / 3], [1 / 3, 5 / 3]]), (SB, [[5 / 3, 1 / 3], [1 / 3, 2 / 3]])):
        assert all(abs(got[i][j] - want[i][j]) < 1e-12 for i in range(2) for j in range(2))
    assert abs(SA[0][0] + SA[1][1] - 7 / 3) < 1e-12 and abs(SB[0][0] + SB[1][1] - 7 / 3) < 1e-12
    # rank-one values (29.11) for consumer 1, g = (1, 0): (g' S h)^2 / (h' S h + r)
    assert abs(2 ** 2 / 3 - (S0[0][0] - SA[0][0])) < 1e-12 and abs(1 ** 2 / 3 - (S0[0][0] - SB[0][0])) < 1e-12
    p = reg(CH, "29.2",
            "The worked example of Proposition 2, drawn from its numbers. Dashed: the one-standard-deviation contour of "
            "the prior covariance with entries 2, 1, 1, 2. Solid: the contour after one measurement of the first "
            "coordinate (sensor A, left) or of the second (sensor B, right). Both updated covariances have trace 7/3. "
            "The bar under each panel is the standard deviation left to consumer 1, which reads the first coordinate: "
            "the square root of 2/3 under sensor A and of 5/3 under sensor B. An illustration, not a measurement.",
            "## The flip, transferred to sensor schedules")
    c = Canvas(720, 440, "Two sensors, equal trace, opposite value to the consumer")
    u = 62.0                                    # pixels per unit
    r0a, r0b, ang0 = _axes2(S0)
    for k, (S, name, col, cx) in enumerate(((SA, "After sensor A (measures coordinate 1)", SERIES[0], 190),
                                            (SB, "After sensor B (measures coordinate 2)", SERIES[1], 530))):
        cy = 196
        c.text(cx, 58, name, 12.5, "middle", INK, "600")
        c.line(cx - 150, cy, cx + 150, cy, GRID, 1)
        c.line(cx, cy - 122, cx, cy + 122, GRID, 1)
        c.text(cx + 152, cy + 16, "coordinate 1", 10.5, "end", INK3)
        c.text(cx + 6, cy - 112, "coordinate 2", 10.5, "start", INK3)
        c.add(f'<ellipse cx="{cx}" cy="{cy}" rx="{r0a * u:.2f}" ry="{r0b * u:.2f}" transform="rotate({-ang0:.2f} {cx} {cy})" '
              f'fill="none" stroke="{INK3}" stroke-width="1.5" stroke-dasharray="5 4"/>')
        ra, rb, ang = _axes2(S)
        c.ellipse(cx, cy, ra * u, rb * u, -ang, stroke=col, fill=col, width=2, opacity=0.18)
        sd = math.sqrt(S[0][0])
        by = cy + 142
        c.line(cx - sd * u, by, cx + sd * u, by, col, 4)
        for sx in (-1, 1):
            c.line(cx + sx * sd * u, cy + 4, cx + sx * sd * u, by, col, 1, dash="2 4", opacity=0.7)
        frac = "2/3" if k == 0 else "5/3"
        c.text(cx, by + 20, f"left to consumer 1: variance {frac}, standard deviation {sd:.2f}", 11.5, "middle", INK)
        c.text(cx, by + 38, "trace 7/3", 11, "middle", INK2)
    c.text(360, 414, "Dashed: prior covariance, trace 4. Mean squared error is 7/3 after either sensor.", 11,
           "middle", INK2, italic=True)
    c.save(p)


# ------------------------------------------------------------------ 29.3 the six matched systems
FLIP = [  # system, tr(a1), tr(a2), l1(a1), l1(a2), l2(a2), l2(a1): the chapter's table
    (3, 1.925, 1.762, 0.585, 0.760, 0.538, 0.733),
    (8, 2.288, 2.468, 0.773, 0.984, 0.623, 0.810),
    (11, 1.762, 1.685, 0.532, 0.762, 0.513, 0.725),
    (12, 1.800, 1.759, 0.467, 0.756, 0.231, 0.463),
    (14, 1.642, 1.567, 0.314, 0.401, 0.343, 0.526),
    (15, 1.375, 1.326, 0.393, 0.607, 0.160, 0.306),
]


def fig_29_3():
    gaps = []
    for _, t1, t2, a, b, cc, d in FLIP:
        assert abs(t1 - t2) / max(t1, t2) <= 0.10          # (29.13), the matching condition
        assert a < b and cc < d                            # (29.14), the full inversion
        gaps += [(b - a) / b, (d - cc) / d]
    assert abs(sum(gaps) / len(gaps) - 0.318) < 0.002 and abs(min(gaps) - 0.214) < 0.002 and abs(max(gaps) - 0.501) < 0.002
    p = reg(CH, "29.3",
            "The six trace-matched systems of the sensing flip (ledger row GO-EC-2, predicted), from the table in the "
            "text. Each row is one consumer in one system. The filled dot is its mean loss under the schedule aligned "
            "to it, and the open dot its loss under the schedule aligned to the other consumer. The filled dot is to "
            "the left in all twelve rows. Synthetic systems, planted orthogonal consumers, one governed run.",
            "## Blind recovery, then scheduling, with the probes charged")
    c = Canvas(720, 440, "At matched trace, every consumer does better with its own schedule")
    ax = Axes(c, 150, 66, 520, 312, (0, 1.1), (0, 12), [0, 0.2, 0.4, 0.6, 0.8, 1.0], (),
              "mean consumer loss over 24 rollouts", "")
    for v in (0.2, 0.4, 0.6, 0.8, 1.0):
        c.line(ax.X(v), ax.y0, ax.X(v), ax.y0 + ax.h, GRID, 1)
    row = 0
    for sysn, _, _, a, b, cc, d in FLIP:
        for cons, own, other, col in ((1, a, b, SERIES[0]), (2, cc, d, SERIES[1])):
            y = ax.y0 + (row + 0.5) * ax.h / 12
            c.line(ax.X(own), y, ax.X(other), y, col, 2, opacity=0.6)
            _ring(c, ax.X(other), y, col, title=f"system {sysn}, consumer {cons}, other schedule: {other:.3f}")
            c.dot(ax.X(own), y, col, 4.5, title=f"system {sysn}, consumer {cons}, own schedule: {own:.3f}")
            c.text(ax.x0 - 10, y + 4, f"consumer {cons}", 10.5, "end", INK2)
            if cons == 1:
                c.text(22, y + 17, f"system {sysn}", 11, "start", INK, "600")
            row += 1
        if row < 12:
            yy = ax.y0 + row * ax.h / 12
            c.line(22, yy, ax.x0 + ax.w, yy, GRID, 1)
    lx, ly = 150, 50
    c.dot(lx + 6, ly - 4, INK2, 4.5)
    c.text(lx + 18, ly, "schedule aligned to this consumer", 11.5, "start", INK2)
    _ring(c, lx + 262, ly - 4, INK2)
    c.text(lx + 274, ly, "schedule aligned to the other consumer", 11.5, "start", INK2)
    c.save(p)


# ------------------------------------------------------------------ 29.4 the covariance clock and the triggers
TRIG = {  # pooled mean loss, the chapter's table: true, blind (charged), isotropic, periodic
    "Arm P (linear consumer)": (0.2256, 0.2459, 0.2801, 0.3810),
    "Arm N (network, threshold)": (0.0464, 0.0512, 0.0673, 0.0826),
}


def fig_29_4():
    vals = [sum(0.81 ** j for j in range(k)) for k in range(1, 5)]      # tr(P Sigma(k)), (29.18), A = 0.9 I, Q = I
    for got, want in zip(vals, (1.0, 1.81, 2.4661, 2.9975)):
        assert abs(got - want) < 6e-5
    assert vals[1] < 2 < vals[2]                                         # threshold 2 first crossed at k = 3
    aP = TRIG["Arm P (linear consumer)"]
    assert abs((aP[3] - aP[1]) / (aP[3] - aP[0]) - 0.869) < 0.002        # the capture ratio redone in the text
    p = reg(CH, "29.4",
            "Left: the worked example of equation (29.18). The consumer-weighted covariance of the gap follows the "
            "same curve after every transmission, so a threshold on it (dashed, at 2) is crossed every three steps "
            "whatever was measured. Right: the pooled mean consumer loss of four triggers in the two arms of ledger "
            "row GO-EC-4 (predicted), from the table in the text, each divided by the loss of the periodic schedule in "
            "its arm. Synthetic systems, exact-state transmission, one governed run.",
            "## A simulated free-space optical link")
    c = Canvas(720, 420, "A covariance threshold is a clock; a trigger must see the realized gap")
    ax = Axes(c, 58, 84, 270, 240, (0, 12), (0, 3), [0, 3, 6, 9, 12], [0, 1, 2, 3],
              "steps", "tr(P Σ(k))")
    c.text(58, 62, "Worked example: A = 0.9 I, Q = I", 11.5, "start", INK2)
    c.line(ax.x0, ax.Y(2), ax.x0 + ax.w, ax.Y(2), INK3, 1.5, dash="4 4")
    c.text(ax.x0 + ax.w + 8, ax.Y(2) + 4, "τ = 2", 10.5, "start", INK2, italic=True)
    for cyc in range(4):
        t0 = 3 * cyc
        pts = [(ax.X(t0), ax.Y(0))] + [(ax.X(t0 + k), ax.Y(vals[k - 1])) for k in (1, 2, 3)]
        c.polyline(pts, SERIES[0], 2, title="tr(P Sigma(k)) since the last transmission")
        c.line(ax.X(t0 + 3), ax.Y(vals[2]), ax.X(t0 + 3), ax.Y(0), SERIES[0], 1.5, dash="2 4")
        for k in (1, 2, 3):
            c.dot(ax.X(t0 + k), ax.Y(vals[k - 1]), SERIES[0], 3.5, title=f"k = {k}: {vals[k - 1]:.4f}")
    c.text(ax.X(1) + 8, ax.Y(1.0) + 12, "1", 10.5, "start", INK)
    c.text(ax.X(2) - 9, ax.Y(1.81) - 2, "1.81", 10.5, "end", INK)
    c.text(ax.X(3) - 4, ax.Y(2.4661) - 10, "2.47: transmit", 10.5, "start", INK)
    c.text(58, 384, "Transmits at steps 3, 6, 9, 12 on every path.", 11, "start", INK2, italic=True)
    # right: measured, relative to periodic
    names = ["read operator, true", "read operator, blind", "isotropic, signal-aware", "periodic"]
    cols = [SERIES[0], SERIES[4], SERIES[2], INK3]
    x0, wbar = 512, 150
    c.text(396, 62, "Measured: loss relative to the periodic schedule", 11.5, "start", INK2)
    y = 84
    for arm, v in TRIG.items():
        c.text(396, y + 4, arm, 11.5, "start", INK, "600")
        y += 14
        for nm, val, col in zip(names, v, cols):
            rel = val / v[3]
            c.text(x0 - 8, y + 12, nm, 10.5, "end", INK2)
            c.hrect(x0, y + 2, wbar * rel, 14, col, title=f"{arm}, {nm}: {val}")
            c.text(x0 + wbar * rel + 6, y + 13, f"{rel:.2f}", 10.5, "start", INK)
            y += 22
        y += 22
    c.text(396, 384, "Pooled mean losses from the table in the text.", 11, "start", INK2, italic=True)
    c.save(p)


# ------------------------------------------------------------------ 29.5 the tax
def fig_29_5():
    ang = [0, 30, 60, 90]
    val = [1.000, 1.037, 1.123, 1.149]
    assert val[0] <= 1.05 and val[3] >= 1.05 and val[3] - val[0] >= 0.05      # the three registered gates
    assert all(b > a for a, b in zip(val, val[1:]))
    p = reg(CH, "29.5",
            "The measured tax for serving two consumers with one sensor schedule, against the principal angle between "
            "their read operators (ledger row GO-EC-6, predicted). The ratio is equation (29.22), averaged over 20 "
            "systems. It is 1.000 when the two geometries coincide and 1.149 when they are orthogonal. The dotted line "
            "at 1.05 is the registered bar, a ceiling at 0 degrees and a floor at 90 degrees. Synthetic systems and "
            "planted consumers, one governed run.",
            "## Closed loop at matched control effort")
    c = Canvas(720, 400, "The tax for a shared schedule rises with the angle between consumers")
    ax = Axes(c, 70, 52, 540, 280, (-8, 98), (0.95, 1.2), ang, [1.0, 1.05, 1.1, 1.15, 1.2],
              "principal angle between the two read subspaces, degrees", "shared over separate")
    y1 = ax.Y(1.0)
    c.line(ax.x0, y1, ax.x0 + ax.w, y1, INK3, 1.5, dash="4 4")
    c.text(ax.x0 + ax.w, y1 + 14, "no tax", 10.5, "end", INK2, italic=True)
    yb = ax.Y(1.05)
    c.line(ax.x0, yb, ax.x0 + ax.w, yb, INK3, 1.5, dash="1 5")
    c.text(ax.X(0) + 12, yb - 6, "bar 1.05: at most, at 0°", 10.5, "start", INK2, italic=True)
    c.text(ax.X(90) - 12, yb + 15, "bar 1.05: at least, at 90°", 10.5, "end", INK2, italic=True)
    pts = [(ax.X(a), ax.Y(v)) for a, v in zip(ang, val)]
    c.polyline(pts, SERIES[0], 2, title="measured ratio")
    for (x, y), v in zip(pts, val):
        c.dot(x, y, SERIES[0], 4.5, title=f"{v:.3f}")
        c.text(x, y + 22 if v == 1.037 else y - 12, f"{v:.3f}", 11, "middle", INK)
    c.save(p)


# ------------------------------------------------------------------ 29.6 the three seals
def fig_29_6():
    k1 = [0.083, 0.094, 0.084]
    assert all(v >= 0.04 for v in k1)
    assert 0.322 > 0.15 and 0.0407 <= 0.10
    p = reg(CH, "29.6",
            "The three sealed runs of the closed-loop experiment (ledger row GO-EC-7). Top: the first prediction gate "
            "read 0.083, 0.094 and 0.084 against an unchanged bar of 0.04. Bottom: the effort-matching integrity gate. "
            "The first run failed (held-out effort more than 30% from target in 2 of 20 systems), the second failed "
            "(cross-arm spread 0.322 against a band of 0.15), and the third, with the analytic instrument of equation "
            "(29.25), passed (spread 0.0407 against a band of 0.10). Only the third run supports a claim, at class "
            "predicted.",
            "## What is still open")
    c = Canvas(720, 440, "The prediction passed three times; the claim waited for the instrument")
    seals = [("PREREG-EC7-001", "seed 20260828", "matching by simulation, 3 draws"),
             ("PREREG-EC7-002", "seed 20260830", "matching by simulation, 8 draws"),
             ("PREREG-EC7-003", "seed 20260901", "analytic matching, equation (29.25)")]
    xs, w = [24, 256, 488], 208
    for x, (a, b, d) in zip(xs, seals):
        c.text(x + w / 2, 58, a, 12.5, "middle", INK, "600")
        c.text(x + w / 2, 75, b, 10.5, "middle", INK2)
        c.text(x + w / 2, 91, d, 10.5, "middle", INK2)
    # top row: K1 bars against the bar 0.04
    by, bh, vmax = 238, 90, 0.10
    c.text(24, 116, "Prediction gate: gain of the consumer-derived penalty over the isotropic one", 11.5, "start", INK2)
    for x, v in zip(xs, k1):
        c.line(x + 20, by, x + w - 20, by, GRID, 1)
        hh = bh * v / vmax
        c.rect(x + w / 2 - 12, by - hh, 24, hh, SERIES[0], title=f"K1 = {v}")
        c.text(x + w / 2, by - hh - 7, f"{v:.3f}", 11, "middle", INK)
        yb = by - bh * 0.04 / vmax
        c.line(x + 40, yb, x + w - 40, yb, INK3, 1.5, dash="4 4")
        c.text(x + w - 38, yb - 5, "bar 0.04", 10, "end", INK2, italic=True)
        c.text(x + w / 2, by + 16, "passed", 10.5, "middle", INK2)
    # bottom row: the integrity gate
    c.text(24, 284, "Integrity gate: were the arms compared at the same control effort?", 11.5, "start", INK2)
    gy, gh = 298, 100
    rows = [("FAILED", ["held-out effort more than 30%", "from target in 2 of 20 systems,", "all arms together"], CRITICAL),
            ("FAILED", ["cross-arm spread 0.322", "against a band of 0.15,", "arms differ in 1 of 20 systems"], CRITICAL),
            ("PASSED", ["held-out spread 0.0407", "against a band of 0.10,", "analytic residual 1e-5"], GOOD)]
    for x, (verdict, lines, col) in zip(xs, rows):
        c.add(f'<rect x="{x:.2f}" y="{gy:.2f}" width="{w:.2f}" height="{gh:.2f}" rx="6" fill="{BOX}" '
              f'stroke="{col}" stroke-width="1.5"/>')
        c.text(x + w / 2, gy + 24, verdict, 12.5, "middle", INK, "700")
        for i, ln in enumerate(lines):
            c.text(x + w / 2, gy + 46 + 17 * i, ln, 10.5, "middle", INK2)
    for x in xs[:-1]:
        c.arrow(x + w + 4, gy + gh / 2, x + w + 20, gy + gh / 2)
    c.text(24, 424, "No claim from the first two runs. The third is the ledger row, class predicted.", 11, "start", INK2,
           italic=True)
    c.save(p)
