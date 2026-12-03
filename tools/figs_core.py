"""Figures for Chapters 5, 7, 8, 17 and 24 to 29 (the first set, 2026-11-25)."""

import math

from figkit import Axes, Canvas, CRITICAL, GRID, INK, INK2, INK3, SERIES, h2, legend, reg

# ------------------------------------------------------------------ chapter 5
def fig_5_1():
    p = reg("chapters/ch05_the_read_metric_and_the_quotient.md", "5.1",
            "Two errors with the same reconstruction error, trace 2. The consumer reads the horizontal direction only, "
            "so its read metric is the rank-one matrix with a single 1 in the top left. Error A costs it 0.3 and error B "
            "costs it 1.7. The vertical direction is the kernel of the read metric: displacement along it is not read.",
            "## The read distortion")
    c = Canvas(720, 400, "Equal reconstruction error, unequal error as the consumer reads it")
    cx, cy, s = 250, 215, 95
    c.line(cx - 200, cy, cx + 200, cy, GRID, 1)
    c.line(cx, cy - 160, cx, cy + 160, GRID, 1)
    c.ellipse(cx, cy, s * math.sqrt(0.3), s * math.sqrt(1.7), 0, SERIES[0], SERIES[0], 2, 0.10,
              title="error A, covariance diag(0.3, 1.7)")
    c.ellipse(cx, cy, s * math.sqrt(1.7), s * math.sqrt(0.3), 0, SERIES[1], SERIES[1], 2, 0.10,
              title="error B, covariance diag(1.7, 0.3)")
    c.arrow(cx, cy, cx + 185, cy, INK, 2)
    c.text(cx + 190, cy + 20, "read direction", 11.5, "end", INK)
    c.line(cx, cy - 150, cx, cy + 150, INK3, 1.5, dash="5 5")
    c.text(cx + 8, cy - 146, "kernel: not read", 11.5, "start", INK2)
    x0 = 500
    c.text(x0, 96, "error A", 12, "start", INK, "600")
    c.text(x0, 116, "reconstruction error 0.3 + 1.7 = 2", 11.5, "start", INK2)
    c.text(x0, 134, "read error 0.3", 11.5, "start", INK2)
    c.text(x0, 176, "error B", 12, "start", INK, "600")
    c.text(x0, 196, "reconstruction error 1.7 + 0.3 = 2", 11.5, "start", INK2)
    c.text(x0, 214, "read error 1.7", 11.5, "start", INK2)
    c.text(x0, 262, "read error = tr(P Δ)", 11.5, "start", INK2, italic=True)
    legend(c, 16, 384, [("error A", SERIES[0]), ("error B", SERIES[1])])
    c.text(704, 384, "one-standard-deviation contours", 10.5, "end", INK3, italic=True)
    c.save(p)


# ------------------------------------------------------------------ chapter 7
def fig_7_1():
    gam = [4.0, 2.0, 1.0, 0.5, 0.25]
    theta = 0.75
    d = sum(min(g, theta) for g in gam)
    rate = 0.5 * sum(math.log2(g / theta) for g in gam if g > theta)
    assert abs(d - 3.0) < 1e-12
    p = reg("chapters/ch07_cost.md", "7.1",
            f"Reverse water-filling on five modes with weighted variances 4, 2, 1, 0.5 and 0.25, at distortion D = 3. "
            f"The water level is 0.75. Each mode keeps an error equal to the smaller of its variance and the level, and "
            f"only the part above the level is described. Three modes are described, at a total of {rate:.2f} bits, and "
            f"the two modes below the level receive no bits. For a consumer the modes are those of the source weighted by "
            f"the read metric, so a direction the consumer does not read has variance 0 here and is never described.",
            "## Two observers: the rate region and refinability")
    c = Canvas(720, 400, "Reverse water-filling: describe only what stands above the level")
    ax = Axes(c, 70, 52, 560, 280, (0, 5), (0, 4.4), [], [0, 1, 2, 3, 4], "", "weighted variance of the mode")
    for i, g in enumerate(gam):
        x = ax.X(i + 0.5) - 26
        kept = min(g, theta)
        if g > theta:
            c.rect(x, ax.Y(g), 52, ax.Y(theta) - ax.Y(g), SERIES[0], 4,
                   title=f"mode {i + 1}: described part {g - theta:.2f}, {0.5 * math.log2(g / theta):.2f} bits")
            c.text(x + 26, ax.Y(g) - 6, f"{0.5 * math.log2(g / theta):.2f} bits", 10.5, "middle", INK)
        c.rect(x, ax.Y(kept), 52, ax.Y(0) - ax.Y(kept), SERIES[1], 0, title=f"mode {i + 1}: error kept {kept:.2f}",
               opacity=0.55)
        if g <= theta:
            c.text(x + 26, ax.Y(g) - 6, "0 bits", 10.5, "middle", INK)
        c.text(x + 26, ax.Y(0) + 16, f"mode {i + 1}", 11, "middle", INK2)
    y = ax.Y(theta)
    c.line(ax.x0, y, ax.x0 + ax.w, y, INK, 1.5, dash="6 4")
    c.text(ax.x0 + ax.w + 6, y + 4, "level 0.75", 11, "start", INK)
    legend(c, 70, 40, [("described", SERIES[0]), ("error kept", "#b8755a")])
    c.text(16, 390, f"error kept sums to {d:.0f}, the distortion; rate {rate:.2f} bits", 10.5, "start", INK3, italic=True)
    c.save(p)


# ------------------------------------------------------------------ chapter 8
def fig_8_1():
    p = reg("chapters/ch08_value.md", "8.1",
            "The flip in its smallest form. Descriptions A and B are the two errors of Figure 5.1, with equal "
            "reconstruction error 2. A consumer that reads the horizontal direction ranks A first (0.3 against 1.7). A "
            "consumer that reads the vertical direction ranks B first. Reconstruction error cannot rank them at all. "
            "This is an illustration of the mechanism, not a measurement; the measured cases are in the text.",
            "## The flip is a property of observation, not of a domain")
    c = Canvas(720, 400, "Two descriptions, two consumers, opposite verdicts")
    ax = Axes(c, 70, 52, 560, 280, (0, 3), (0, 2.2), [], [0, 0.5, 1, 1.5, 2], "", "error as measured")
    groups = [("reconstruction error", 2.0, 2.0), ("consumer 1 (reads horizontal)", 0.3, 1.7),
              ("consumer 2 (reads vertical)", 1.7, 0.3)]
    for i, (name, a, b) in enumerate(groups):
        xm = ax.X(i + 0.5)
        for j, v in enumerate((a, b)):
            x = xm - 26 + j * 28
            c.rect(x, ax.Y(v), 24, ax.Y(0) - ax.Y(v), SERIES[j], 4, title=f"{name}: description {'AB'[j]} = {v}")
            c.text(x + 12, ax.Y(v) - 6, f"{v:g}", 10.5, "middle", INK)
        c.text(xm, ax.Y(0) + 16, name, 11, "middle", INK2)
    legend(c, 70, 40, [("description A", SERIES[0]), ("description B", SERIES[1])])
    c.text(16, 390, "lower is better; the two consumers disagree and reconstruction error is tied", 10.5, "start", INK3,
           italic=True)
    c.save(p)


# ------------------------------------------------------------------ chapter 17
def fig_17_1():
    p = reg("chapters/ch17_open_problems_and_the_keystone_theorem.md", "17.1",
            "A read kernel that moves with the point, for the consumer g(x1, x2) = x1 + sin x2. The curves are level "
            "sets of g, the fibers the consumer cannot tell apart. The short strokes are the kernel of the Jacobian, "
            "the direction along the fiber, at points of the fiber through the origin. The direction turns with x2, so "
            "no single direction is unread everywhere, and the averaged read metric has rank 2 although the consumer "
            "reads one number.",
            "## The cross-domain magnitude constant")
    c = Canvas(720, 400, "The unread direction turns from point to point")
    ax = Axes(c, 90, 48, 540, 290, (-4, 4), (-3.3, 3.3), [-4, -2, 0, 2, 4], [-3, -2, -1, 0, 1, 2, 3], "x1", "x2")
    for k, cval in enumerate([-3, -2, -1, 0, 1, 2, 3]):
        pts = []
        for i in range(0, 133):
            x2 = -3.3 + 6.6 * i / 132
            x1 = cval - math.sin(x2)
            if -4 <= x1 <= 4:
                pts.append((ax.X(x1), ax.Y(x2)))
        c.polyline(pts, SERIES[0] if cval == 0 else "#3d7868", 2 if cval == 0 else 1.5, title=f"g = {cval}")
    for x2 in [-2.6, -1.6, -0.6, 0.0, 0.6, 1.6, 2.6]:
        x1 = -math.sin(x2)
        # kernel of (1, cos x2) is spanned by (-cos x2, 1)
        kx, ky = -math.cos(x2), 1.0
        n = math.hypot(kx, ky)
        kx, ky = 0.42 * kx / n, 0.42 * ky / n
        c.line(ax.X(x1 - kx), ax.Y(x2 - ky), ax.X(x1 + kx), ax.Y(x2 + ky), SERIES[1], 3)
        c.dot(ax.X(x1), ax.Y(x2), INK, 2.5)
    legend(c, 90, 38, [("level sets of g", SERIES[0]), ("kernel of the Jacobian", SERIES[1])])
    c.save(p)


def fig_17_2():
    det_q = 0.5 * (1 - math.exp(-1)) ** 2
    h_u = 1.598216
    xs = [10 ** (-4 + 2 * i / 40) for i in range(41)]
    fix = [math.log(2 / d) + 0.5 * math.log(det_q) for d in xs]
    own = [h_u - 0.5 * math.log(2 * math.pi * math.e * d) for d in xs]
    c_star = math.log(2) + 0.5 * math.log(det_q) + 0.5 * math.log(2 * math.pi * math.e) - h_u
    assert abs(c_star - (-0.291379)) < 2e-6
    p = reg("chapters/ch17_open_problems_and_the_keystone_theorem.md", "17.2",
            "The price of stopping at the averaged weight, for g(x1, x2) = x1 + sin x2 with a standard Gaussian source. "
            "The upper line is the least rate of a description whose error covariance does not depend on the point, "
            "ln(2/D) + ½ ln det Q. The lower line is the Shannon lower bound on the consumer's own rate, which the note "
            "shows is tight to within ½ ln(1 + D). Both are drawn without their O(D) terms. The lines separate by "
            "½ ln(1/D) − 0.291 nats, which grows without bound as the loss D falls (ledger row T1-MK, exploratory).",
            "## The cross-domain magnitude constant")
    c = Canvas(720, 400, "Rate against consumer loss: the averaged weight pays for two directions")
    ax = Axes(c, 70, 52, 540, 280, (1e-4, 1e-2), (0, 10), [], [0, 2, 4, 6, 8, 10],
              "consumer loss D (logarithmic scale)", "rate, nats", xlog=True)
    for v, lab in ((1e-4, "0.0001"), (1e-3, "0.001"), (1e-2, "0.01")):
        c.text(ax.X(v), ax.y0 + ax.h + 16, lab, 11, "middle", INK2)
    for j, (name, ys) in enumerate([("fixed-covariance class", fix), ("consumer's own rate", own)]):
        c.polyline([(ax.X(x), ax.Y(y)) for x, y in zip(xs, ys)], SERIES[j], 2, title=name)
    for d in (1e-4, 1e-2):
        gap = 0.5 * math.log(1 / d) + c_star
        yf = math.log(2 / d) + 0.5 * math.log(det_q)
        x = ax.X(d) + (10 if d < 1e-3 else -10)
        c.line(x, ax.Y(yf), x, ax.Y(yf - gap), INK3, 1.5, dash="3 3")
        c.text(x + (6 if d < 1e-3 else -6), ax.Y(yf - gap / 2) + 4, f"{gap:.2f} nats", 11,
               "start" if d < 1e-3 else "end", INK)
    legend(c, 70, 40, [("fixed-covariance class", SERIES[0]), ("consumer's own rate", SERIES[1])])
    c.save(p)


