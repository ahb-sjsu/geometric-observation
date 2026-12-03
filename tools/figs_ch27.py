"""Figures for Chapter 27, "Access Width" (2026-12-02).

Figures 27.1 and 27.4 are schematics of definitions and say so. Figures 27.2 and 27.3 are
drawn from formulas the chapter states (equations (27.3) to (27.15)), at the parameters of
its worked examples, and assert the numbers the chapter prints. Figures 27.5 and 27.6 plot
numbers printed in the chapter (registrations 076, 079, 084 and 077).
"""

import math

from figkit import BORDER, CRITICAL, GRID, INK, INK2, INK3, SERIES, SURFACE, Axes, Canvas, legend, reg

CH = "chapters/ch27_access_width.md"

# the parameters of the chapter's worked examples
A, RHO2, TAU2, D = 0.8, 0.49, 0.4, 0.3


def gstar(rho2, s, d):
    """Equation (27.3): the larger root of d s g^2 - (d + s - rho2) g + (1 - rho2) = 0."""
    b = d + s - rho2
    return (b + math.sqrt(b * b - 4 * d * s * (1 - rho2))) / (2 * d * s)


def lstat(rho2, s, d):
    return 0.5 * math.log2(gstar(rho2, s, d))


def riccati():
    """Equation (27.9): filtering variance, prediction variance and the constant C."""
    pf = (-0.504 + math.sqrt(0.504 ** 2 + 4 * 0.64 * 0.144)) / 1.28
    pp = A * A * pf + 1 - A * A
    assert abs(pf - pp * TAU2 / (pp + TAU2)) < 1e-12
    return pf, pp, A * pf / pp


def q_slice(lag):
    return 1 - A ** (2 * lag) / (1 + TAU2)                      # (27.8)


def q_prefix(lag):
    pf, pp, c = riccati()
    return pf - (A * pf) ** 2 / (pp + TAU2) * (1 - c ** (2 * lag)) / (1 - c * c)   # (27.10)


def q_path():
    pf, pp, c = riccati()
    return pf - (A * pf) ** 2 / (pp + TAU2) / (1 - c * c)        # limit of (27.10)


def f_v(w):
    return (1 - A * A) / (1 - 2 * A * math.cos(w) + A * A)       # (27.11)


def _check_text_numbers():
    assert abs(lstat(RHO2, 1.4, D) - 0.622) < 5e-4
    assert abs(0.5 * math.log2(1 / D) - 0.868) < 5e-4
    assert abs(lstat(RHO2, 1.4 / A ** 4, D) - 0.788) < 5e-4          # worked example 2, L_B
    assert abs(lstat(RHO2 * A ** 4, 1.4, D) - 0.772) < 5e-4          # worked example 2, L_A
    pf, pp, c = riccati()
    assert abs(pf - 0.2227) < 5e-5 and abs(pp - 0.5025) < 5e-5 and abs(c - 0.3546) < 5e-5
    assert abs(q_path() - 0.1825) < 5e-5
    # q_path against numerical integration of (27.11)
    m = 4000
    num = sum(f_v((k + 0.5) * math.pi / m) * TAU2 / (f_v((k + 0.5) * math.pi / m) + TAU2) for k in range(m)) / m
    assert abs(num - q_path()) < 1e-9
    table = {0: (0.2857, 0.2227, 0.6219, 0.5866), 1: (0.5429, 0.1875, 0.7330, 0.5646),
             2: (0.7074, 0.1831, 0.7879, 0.5617), 3: (0.8128, 0.1826, 0.8190, 0.5613)}
    for lag, (qs, qp, ls, lp) in table.items():
        assert abs(q_slice(lag) - qs) < 6e-5 and abs(q_prefix(lag) - qp) < 6e-5
        assert abs(lstat(RHO2, 1 / (1 - q_slice(lag)), D) - ls) < 6e-5
        assert abs(lstat(RHO2, 1 / (1 - q_prefix(lag)), D) - lp) < 6e-5
        # (27.13): the prefix-to-path gap is C^(2 lag) (P_f - q_path)
        assert abs(q_prefix(lag) - q_path() - c ** (2 * lag) * (pf - q_path())) < 1e-12
    assert abs(lstat(RHO2, 1 / (1 - q_path()), D) - 0.5613) < 5e-5


_check_text_numbers()


def _sample_row(c, y, x0, x1, n, held, name):
    c.line(x0, y, x1, y, GRID, 1)
    c.text(38, y + 4, name, 12, "start", INK, "600")
    for i in range(n):
        x = x0 + (x1 - x0) * i / (n - 1)
        if held(i):
            c.dot(x, y, SERIES[0], 5, title=f"{name}: sample held")
        else:
            c.add(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4" fill="none" stroke="{INK3}" stroke-width="1"/>')


# ------------------------------------------------------------------ 27.1 setting and access (schematic)
def fig_27_1():
    p = reg(CH, "27.1",
            "The setting and the three kinds of access. Top: the context process V drives the consumer's read Y "
            "and, through noise, the eraser's observations S; the record of Y is reset by an eraser that holds some "
            "of the observations and never the context itself. Bottom: which observations the eraser holds, with "
            "the record made at the marked time. With path access it holds every sample. With prefix access it "
            "holds every sample up to a horizon, a distance Delta after the record. With slice access it holds the "
            "single sample at that distance. The drawing is a schematic of the definitions.",
            "## Staleness is access width, not delay (GO-12)")
    c = Canvas(720, 500, "The eraser holds observations of the context, never the context")
    # the parties
    y1, y2, h = 52, 132, 50
    c.box(30, y1, 160, h, "Context V", "autoregressive, pole a")
    c.box(250, y1, 170, h, "Read Y = ρV + N", "what the consumer uses")
    c.box(480, y1, 200, h, "Record of Y", "error at most D")
    c.arrow(194, y1 + h / 2, 244, y1 + h / 2)
    c.arrow(424, y1 + h / 2, 474, y1 + h / 2)
    c.box(140, y2, 190, h, "Observations S = V + U", "noise variance τ²")
    c.box(480, y2, 200, h, "Eraser", "holds some of S")
    c.line(110, y1 + h + 4, 110, y2 + h / 2, INK2, 1.5)
    c.arrow(110, y2 + h / 2, 134, y2 + h / 2)
    c.arrow(334, y2 + h / 2, 474, y2 + h / 2)
    c.text(404, y2 + h / 2 - 8, "access", 11, "middle", INK2)
    c.arrow(580, y2 - 4, 580, y1 + h + 6)
    c.text(590, y2 - 12, "resets, at cost L", 11, "start", INK2)
    # the access classes
    x0, x1, n, rec, lag = 170, 660, 21, 8, 5
    rows = [("path access", lambda i: True), ("prefix access", lambda i: i <= rec + lag),
            ("slice access", lambda i: i == rec + lag)]
    ys = [270, 330, 390]
    for (name, held), y in zip(rows, ys):
        _sample_row(c, y, x0, x1, n, held, name)
    xr = x0 + (x1 - x0) * rec / (n - 1)
    xs = x0 + (x1 - x0) * (rec + lag) / (n - 1)
    c.line(xr, 240, xr, 412, CRITICAL, 1.5, dash="5 4")
    c.text(xr, 232, "record made here", 11, "middle", INK)
    c.line(xr, 432, xs, 432, INK2, 1.5)
    c.line(xr, 426, xr, 438, INK2, 1.5)
    c.line(xs, 426, xs, 438, INK2, 1.5)
    c.text((xr + xs) / 2, 450, "distance Delta", 11, "middle", INK2)
    c.arrow(x0, 474, x1, 474, INK3, 1)
    c.text(x1, 490, "time", 10.5, "end", INK3, italic=True)
    legend(c, 38, 216, [("observation held by the eraser", SERIES[0])])
    c.text(38, 478, "Schematic.", 10.5, "start", INK3, italic=True)
    c.save(p)


# ------------------------------------------------------------------ 27.2 cost against lag, three access classes
def fig_27_2():
    p = reg(CH, "27.2",
            "The reset cost of a single-letter record under the three kinds of access, from equations (27.5) to "
            "(27.11) at the parameters of the worked examples (pole 0.8, read correlation 0.7, observation noise "
            "0.4, distortion 0.3). The slice cost rises with the lag toward the cost with no context. The dashed "
            "line is the cheaper slice record that may use the context-epoch latent, equation (27.6). The prefix "
            "cost falls with the lag to the path cost, which does not depend on the lag. The points are the table "
            "of Worked example 3. These are formula values, not measurements.",
            "## The spectral conditional rate-distortion function")
    lags = list(range(0, 9))
    lb = [lstat(RHO2, (1 + TAU2) / A ** (2 * k), D) for k in lags]           # (27.5)
    la = [lstat(RHO2 * A ** (2 * k), 1 + TAU2, D) for k in lags]             # (27.6)
    lp = [lstat(RHO2, 1 / (1 - q_prefix(k)), D) for k in lags]               # (27.7) with (27.10)
    lpath = lstat(RHO2, 1 / (1 - q_path()), D)
    lim = 0.5 * math.log2(1 / D)
    assert all(x < y for x, y in zip(lb, lb[1:])) and all(x > y for x, y in zip(lp, lp[1:]))
    assert all(b >= a_ - 1e-15 for a_, b in zip(la, lb)) and lb[-1] < lim and lp[-1] > lpath
    c = Canvas(720, 420, "A slice ages; a prefix improves with waiting; a path does neither")
    ax = Axes(c, 70, 56, 500, 290, (0, 8), (0.5, 0.9), lags, [0.5, 0.6, 0.7, 0.8, 0.9],
              "lag Delta, steps between the record and the eraser's horizon", "reset cost, bits per symbol")
    c.line(ax.x0, ax.Y(lim), ax.x0 + ax.w, ax.Y(lim), INK3, 1.5, dash="2 5")
    c.text(ax.x0 + ax.w + 10, ax.Y(lim) + 4, "no context, 0.868", 11, "start", INK2)
    c.line(ax.x0, ax.Y(lpath), ax.x0 + ax.w, ax.Y(lpath), SERIES[2], 2)
    c.text(ax.x0 + ax.w + 10, ax.Y(lpath) + 14, "path, 0.5613", 11, "start", INK2)
    pts_a = [(ax.X(k), ax.Y(v)) for k, v in zip(lags, la)]
    for (xa, ya), (xb, yb) in zip(pts_a[:-1], pts_a[1:]):
        c.line(xa, ya, xb, yb, SERIES[1], 1.5, dash="5 5")
    c.polyline([(ax.X(k), ax.Y(v)) for k, v in zip(lags, lb)], SERIES[1], 2, title="slice, equation (27.5)")
    c.polyline([(ax.X(k), ax.Y(v)) for k, v in zip(lags, lp)], SERIES[0], 2, title="prefix, equations (27.7), (27.10)")
    for k in lags:
        c.dot(ax.X(k), ax.Y(lb[k]), SERIES[1], 4.5, title=f"slice, lag {k}: {lb[k]:.4f}")
        c.dot(ax.X(k), ax.Y(lp[k]), SERIES[0], 4.5, title=f"prefix, lag {k}: {lp[k]:.4f}")
    c.text(ax.x0 + ax.w + 10, ax.Y(lb[-1]) + 14, "slice", 11, "start", INK2)
    c.text(ax.x0 + ax.w + 10, ax.Y(lp[-1]) - 6, "prefix", 11, "start", INK2)
    c.text(ax.X(0) + 12, ax.Y(lb[0]) + 13, "0.622", 10.5, "start", INK)
    c.text(ax.X(1) + 2, ax.Y(lp[1]) - 10, "0.565", 10.5, "start", INK)
    c.text(ax.X(2) + 8, ax.Y(lb[2]) + 16, "0.788", 10.5, "start", INK)
    c.text(ax.X(4.5), ax.Y(la[4]) + 22, "dashed: slice record given the", 10.5, "start", INK2, italic=True)
    c.text(ax.X(4.5), ax.Y(la[4]) + 36, "context-epoch latent (27.6)", 10.5, "start", INK2, italic=True)
    legend(c, 70, 44, [("slice", SERIES[1]), ("prefix", SERIES[0]), ("path", SERIES[2])])
    c.text(16, 408, "Formula values at pole 0.8, read correlation 0.7, noise variance 0.4, distortion 0.3.", 10.5,
           "start", INK3, italic=True)
    c.save(p)


# ------------------------------------------------------------------ 27.3 the spectral allocation
def _spectral(m=240):
    """Equal-slope allocation of (27.14) on a frequency grid; returns (frequencies, per-frequency
    distortion, per-frequency cost in bits, price in bits per unit distortion)."""
    om = [(k + 0.5) * math.pi / m for k in range(m)]
    f = [f_v(w) for w in om]
    sy = [RHO2 * x + 1 - RHO2 for x in f]
    r2 = [RHO2 * x / y for x, y in zip(f, sy)]
    s = [1 + TAU2 / x for x in f]

    def phi(k, d):
        x = d / sy[k]
        return 0.0 if x >= 1 else lstat(r2[k], s[k], x)

    def alloc(mu):
        out = []
        for k in range(m):
            lo, hi = 1e-9, sy[k]
            for _ in range(50):          # the per-frequency value is convex: ternary search
                m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
                if phi(k, m1) + mu * m1 < phi(k, m2) + mu * m2:
                    hi = m2
                else:
                    lo = m1
            out.append((lo + hi) / 2)
        return out

    lo, hi = 0.5, 8.0
    for _ in range(34):
        mu = (lo + hi) / 2
        d = alloc(mu)
        if sum(d) / m > D:
            lo = mu
        else:
            hi = mu
    return om, f, r2, s, d, [phi(k, d[k]) for k in range(m)], mu


def fig_27_3():
    p = reg(CH, "27.3",
            "The spectral allocation of equation (27.14) in the long-window limit, at the parameters of the worked "
            "examples. Left: the per-frequency quantities of (27.15), the squared correlation of read and context "
            "and the inverse of the eraser's observation variance; both are near 1 at low frequency and small at "
            "high frequency. Right: the cost each frequency contributes at the equal-slope allocation. Low "
            "frequencies cost the most. The mean over frequency, 0.52995 bits, is below the best single-letter cost "
            "under path access, 0.5613 bits. Formula values computed by the figure script, which checks them "
            "against the numbers in the text.",
            "## The dynamic complementarity tax (GO-13)")
    om, f, r2, s, d, cost, mu = _spectral()
    m = len(om)
    total = sum(cost) / m
    lpath = lstat(RHO2, 1 / (1 - q_path()), D)
    # the numbers of Worked example 4
    assert abs(sum(d) / m - D) < 1e-7
    assert abs(total - 0.5299499808) < 2e-6
    assert abs(mu - 2.28) < 5e-3
    assert abs(d[0] - 0.270) < 6e-4 and abs(d[-1] - 0.313) < 6e-4
    assert abs(f_v(0) - 9) < 1e-12 and abs(f_v(math.pi) - 0.36 / 3.24) < 1e-12
    assert abs(RHO2 * 9 / 4.92 - 0.896) < 5e-4 and abs(1 + TAU2 / 9 - 1.044) < 5e-4
    assert abs(RHO2 * f_v(math.pi) / (RHO2 * f_v(math.pi) + 0.51) - 0.096) < 6e-4
    assert abs(1 + TAU2 / f_v(math.pi) - 4.6) < 1e-9
    assert abs(lpath - total - 0.0313) < 5e-5
    c = Canvas(720, 410, "Across frequency: where the context helps, and what each band costs")
    xt = [0, math.pi / 4, math.pi / 2, 3 * math.pi / 4, math.pi]
    ax = Axes(c, 62, 92, 262, 232, (0, math.pi), (0, 1), (), [0, 0.25, 0.5, 0.75, 1.0], "frequency", "")
    bx = Axes(c, 420, 92, 262, 232, (0, math.pi), (0.35, 0.85), (), [0.4, 0.5, 0.6, 0.7, 0.8], "frequency",
              "cost, bits per symbol")
    for a_ in (ax, bx):
        for v, lab in zip(xt, ["0", "π/4", "π/2", "3π/4", "π"]):
            c.text(a_.X(v), a_.y0 + a_.h + 16, lab, 11, "middle", INK2)
    c.polyline([(ax.X(w), ax.Y(v)) for w, v in zip(om, r2)], SERIES[0], 2, title="squared correlation of read and context")
    c.polyline([(ax.X(w), ax.Y(1 / v)) for w, v in zip(om, s)], SERIES[1], 2, title="1 / observation variance")
    c.text(ax.x0, 54, "per-frequency quantities of (27.15)", 11.5, "start", INK2)
    legend(c, ax.x0, 74, [("squared correlation", SERIES[0]), ("1 / s", SERIES[1])], 11)
    c.text(ax.X(1.45), ax.Y(0.80), "1 / s: how well the eraser", 10.5, "start", INK2)
    c.text(ax.X(1.45), ax.Y(0.80) + 14, "sees the context", 10.5, "start", INK2)
    c.text(ax.X(1.45), ax.Y(0.62), "squared correlation:", 10.5, "start", INK2)
    c.text(ax.X(1.45), ax.Y(0.62) + 14, "read with context", 10.5, "start", INK2)
    c.text(ax.X(math.pi) - 4, ax.Y(1 / 4.6) - 8, "0.217", 10.5, "end", INK)
    c.text(ax.X(math.pi) - 4, ax.Y(0.096) + 15, "0.096", 10.5, "end", INK)
    c.text(bx.x0, 54, "cost at the equal-slope allocation", 11.5, "start", INK2)
    c.polyline([(bx.X(w), bx.Y(v)) for w, v in zip(om, cost)], SERIES[2], 2, title="per-frequency cost")
    c.line(bx.x0, bx.Y(total), bx.x0 + bx.w, bx.Y(total), INK, 1.5, dash="5 4")
    c.text(bx.x0 + bx.w, bx.Y(total) + 15, "mean, 0.52995", 10.5, "end", INK)
    c.line(bx.x0, bx.Y(lpath), bx.x0 + bx.w, bx.Y(lpath), INK3, 1.5, dash="2 5")
    c.text(bx.x0 + bx.w, bx.Y(lpath) - 6, "single-letter, path: 0.5613", 10.5, "end", INK2)
    c.text(bx.X(0) + 30, bx.Y(cost[0]) + 2, f"{cost[0]:.3f}", 10.5, "start", INK2)
    c.text(bx.X(math.pi) - 4, bx.Y(cost[-1]) + 16, f"{cost[-1]:.3f}", 10.5, "end", INK2)
    c.text(16, 398, "Formula values at pole 0.8, read correlation 0.7, noise variance 0.4, distortion 0.3; "
           "price 2.28 bits per unit distortion.", 10.5, "start", INK3, italic=True)
    c.save(p)


# ------------------------------------------------------------------ 27.4 causal erasure (schematic)
def fig_27_4():
    p = reg(CH, "27.4",
            "Causal erasure of a block record, cell by cell. The eraser of cell t holds the observations up to t "
            "plus Delta and the cells already erased. The observations after the horizon have not arrived. "
            "Equation (27.23) splits the cost of the cell into the cost it would have with the whole path in hand "
            "and a smoothing-leakage charge, the information the cell shares with the observations still to come. "
            "Waiting longer moves the horizon right and lowers the charge. A schematic of the definition; the lag "
            "of two is chosen for the drawing.",
            "## The ordering, convexity and the process limit")
    c = Canvas(720, 400, "Each cell is reset before the rest of the context has arrived")
    n, t, lag = 12, 5, 2
    x0, x1 = 150, 660
    step = (x1 - x0) / (n - 1)
    ys, yr = 120, 220
    c.text(30, ys + 4, "observations S", 12, "start", INK, "600")
    c.text(30, yr + 4, "record cells", 12, "start", INK, "600")
    c.line(x0, ys, x1, ys, GRID, 1)
    for i in range(1, n + 1):
        x = x0 + (i - 1) * step
        if i <= t + lag:
            c.dot(x, ys, SERIES[0], 5.5, title="observation held by the eraser of cell t")
        else:
            c.add(f'<circle cx="{x:.2f}" cy="{ys:.2f}" r="5" fill="none" stroke="{SERIES[1]}" stroke-width="1.5" '
                  f'stroke-dasharray="3 2"/>')
        if i < t:
            c.add(f'<rect x="{x - 11:.2f}" y="{yr - 11:.2f}" width="22" height="22" rx="4" fill="{SERIES[0]}" '
                  f'fill-opacity="0.25" stroke="{SERIES[0]}" stroke-width="1.2"/>')
        elif i == t:
            c.add(f'<rect x="{x - 13:.2f}" y="{yr - 13:.2f}" width="26" height="26" rx="4" fill="{SERIES[5]}" '
                  f'fill-opacity="0.85" stroke="{INK}" stroke-width="1.5"/>')
        else:
            c.add(f'<rect x="{x - 11:.2f}" y="{yr - 11:.2f}" width="22" height="22" rx="4" fill="none" '
                  f'stroke="{INK3}" stroke-width="1"/>')
    xt = x0 + (t - 1) * step
    xh = x0 + (t + lag - 1) * step
    xcut = xh + step / 2
    c.line(xcut, 66, xcut, 252, CRITICAL, 1.5, dash="5 4")
    c.text(xcut - 6, 62, "horizon t + Delta", 11, "end", INK)
    # brackets over the observations
    c.line(x0 - 8, ys - 26, xh + 8, ys - 26, SERIES[0], 1.5)
    c.line(x0 - 8, ys - 26, x0 - 8, ys - 18, SERIES[0], 1.5)
    c.line(xh + 8, ys - 26, xh + 8, ys - 18, SERIES[0], 1.5)
    c.text(x0 - 8, ys - 32, "held by the eraser of cell t", 11, "start", INK)
    c.line(xcut + 12, ys - 26, x1 + 8, ys - 26, SERIES[1], 1.5)
    c.line(xcut + 12, ys - 26, xcut + 12, ys - 18, SERIES[1], 1.5)
    c.line(x1 + 8, ys - 26, x1 + 8, ys - 18, SERIES[1], 1.5)
    c.text(xcut + 12, ys - 32, "not yet arrived", 11, "start", INK)
    # the cell being erased, and its link to the future observations
    c.text(xt, yr + 34, "cell t,", 11, "middle", INK)
    c.text(xt, yr + 48, "being reset", 11, "middle", INK)
    c.text(x0 + 1.5 * step, yr + 34, "already erased", 11, "middle", INK2)
    c.text(x0 + 9 * step, yr + 34, "still stored", 11, "middle", INK2)
    xa = x0 + (t + lag + 1.5) * step
    c.line(xt + 14, yr - 14, xa, ys + 12, SERIES[1], 1.5, dash="4 3")
    c.text(xcut + 12, (ys + yr) / 2 + 12, "smoothing leakage: what cell t", 10.5, "start", INK)
    c.text(xcut + 12, (ys + yr) / 2 + 26, "shares with these observations", 10.5, "start", INK)
    # the lag
    c.line(xt, ys + 20, xh, ys + 20, INK2, 1.5)
    c.line(xt, ys + 14, xt, ys + 26, INK2, 1.5)
    c.line(xh, ys + 14, xh, ys + 26, INK2, 1.5)
    c.text((xt + xh) / 2, ys + 38, "Delta = 2", 11, "middle", INK2)
    # the identity in words
    c.box(60, 300, 600, 52, "cost of cell t  =  cost with the whole path in hand  +  smoothing-leakage charge",
          "equation (27.23), for records that do not depend on the eraser's noise", fill=SURFACE, stroke=BORDER)
    c.arrow(x0, 376, x1, 376, INK3, 1)
    c.text(x1, 392, "time", 10.5, "end", INK3, italic=True)
    c.text(30, 392, "Schematic. The lag of two is for the drawing only.", 10.5, "start", INK3, italic=True)
    c.save(p)


# ------------------------------------------------------------------ 27.5 causal erasure cost against lag
def fig_27_5():
    p = reg(CH, "27.5",
            "Causal erasure cost against the lag the eraser waits, at the parameters of the worked examples. Open "
            "circles: the diagonal-class upper bounds at a window of 16 cells (registration 076). Filled circles: "
            "the certified family minima at 16 cells (079). Squares: the brackets on the process limit of equation "
            "(27.30), whose widths are smaller than the marks. Dashed lines: the block values at 16 cells and in "
            "the long-window limit, which the causal costs approach from above. The single-letter slice value at "
            "lag 0, 0.622 bits, is above the plotted range. Every plotted number is printed in the text.",
            "## A measurement on a serving stack (077)")
    block16, blockinf = 0.534968, 0.529950
    diag = {0: 0.572255, 2: 0.536038, 5: 0.534970}
    fam = {0: (0.566754, 0.566759), 1: (0.540802, 0.540807), 2: (0.535890, 0.535894)}
    lim = {0: (0.5627264963, 0.5627656412), 1: (0.5364013784, 0.5364458112), 2: (0.5310500198, 0.5310994872)}
    # the ordering (27.26) and the arithmetic the text prints
    for k, v in diag.items():
        assert block16 < v < lstat(RHO2, (1 + TAU2) / A ** (2 * k), D)
    for k, (lo, hi) in fam.items():
        assert block16 < lo < hi and (k not in diag or hi < diag[k])
    assert [round(diag[k] - block16, 4) for k in (0, 2)] == [0.0373, 0.0011]
    assert abs((diag[5] - block16) - 2.4e-6) < 5e-7
    for k, (lo, hi) in lim.items():
        assert blockinf < lo < hi < fam[k][0]
    assert [round(lim[k][0] - blockinf, 4) for k in (0, 1, 2)] == [0.0328, 0.0065, 0.0011]
    assert abs(lstat(RHO2, 1.4, D) - 0.622) < 5e-4
    c = Canvas(720, 470, "Waiting cheapens causal erasure toward the full-path block cost")
    ax = Axes(c, 74, 56, 470, 340, (-0.4, 5.4), (0.527, 0.576), [0, 1, 2, 3, 4, 5],
              [0.53, 0.54, 0.55, 0.56, 0.57], "lag Delta the eraser waits, steps", "cost, bits per symbol")
    for v, lab in ((block16, "block value, 16 cells, 0.534968"), (blockinf, "block value, long window, 0.529950")):
        c.line(ax.x0, ax.Y(v), ax.x0 + ax.w, ax.Y(v), INK3, 1.5, dash="4 4")
        c.text(ax.x0 + ax.w - 4, ax.Y(v) + 15, lab, 10.5, "end", INK2, italic=True)
    for k, v in diag.items():
        x, y = ax.X(k), ax.Y(v)
        c.add(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="5.5" fill="{SURFACE}" stroke="{SERIES[1]}" stroke-width="2">'
              f'<title>diagonal class, 16 cells, lag {k}: {v}</title></circle>')
    for k, (lo, hi) in fam.items():
        c.dot(ax.X(k), ax.Y((lo + hi) / 2), SERIES[0], 5, title=f"family minimum, 16 cells, lag {k}: [{lo}, {hi}]")
    for k, (lo, hi) in lim.items():
        x, y = ax.X(k), ax.Y((lo + hi) / 2)
        c.add(f'<rect x="{x - 5:.2f}" y="{y - 5:.2f}" width="10" height="10" fill="{SERIES[2]}" stroke="{SURFACE}" '
              f'stroke-width="1.5"><title>process limit, lag {k}: [{lo}, {hi}]</title></rect>')
    c.text(ax.X(0) + 12, ax.Y(diag[0]) + 4, "0.572255", 10.5, "start", INK)
    c.text(ax.X(0) + 12, ax.Y(0.566757) + 4, "0.56676", 10.5, "start", INK)
    c.text(ax.X(0) + 12, ax.Y(0.562746) + 4, "0.56273 to 0.56277", 10.5, "start", INK)
    c.text(ax.X(1) + 12, ax.Y(0.540805) + 4, "0.54080", 10.5, "start", INK)
    c.text(ax.X(1) + 12, ax.Y(0.536424) + 2, "0.5364", 10.5, "start", INK)
    c.text(ax.X(2) + 10, ax.Y(0.535965) - 22, "0.536038 (diagonal)", 10.5, "start", INK)
    c.text(ax.X(2) + 10, ax.Y(0.535965) - 9, "0.53589 (family)", 10.5, "start", INK)
    c.text(ax.X(2) + 12, ax.Y(0.531075) + 4, "0.5311", 10.5, "start", INK)
    c.text(ax.X(5), ax.Y(diag[5]) - 12, "0.534970", 10.5, "middle", INK)
    # legend, drawn by hand because the marks differ in shape
    lx, ly = 560, 96
    c.add(f'<circle cx="{lx:.2f}" cy="{ly:.2f}" r="5.5" fill="{SURFACE}" stroke="{SERIES[1]}" stroke-width="2"/>')
    c.text(lx + 12, ly - 3, "diagonal class,", 11, "start", INK2)
    c.text(lx + 12, ly + 11, "16 cells (upper bound)", 11, "start", INK2)
    c.dot(lx, ly + 40, SERIES[0], 5)
    c.text(lx + 12, ly + 37, "family minimum,", 11, "start", INK2)
    c.text(lx + 12, ly + 51, "16 cells (certified)", 11, "start", INK2)
    c.add(f'<rect x="{lx - 5:.2f}" y="{ly + 75:.2f}" width="10" height="10" fill="{SERIES[2]}"/>')
    c.text(lx + 12, ly + 77, "process limit,", 11, "start", INK2)
    c.text(lx + 12, ly + 91, "bracket (27.30)", 11, "start", INK2)
    c.text(16, 458, "Registrations 076, 079 and 084. Slice value at lag 0 (0.622) is above the plotted range.", 10.5,
           "start", INK3, italic=True)
    c.save(p)


# ------------------------------------------------------------------ 27.6 the serving-stack measurement
def fig_27_6():
    p = reg(CH, "27.6",
            "Registration 077: task score against the fraction of cache entries kept, for the five scorers, over 64 "
            "prompts. The dashed line is the score with nothing evicted, 0.9375. The 32-query scorer holds its "
            "score down to 3% kept while the 1024-query scorer falls toward the shuffled one (P1, demonstrated). "
            "The degraded 32-query scorer and the 256-query scorer have the same measured uncertainty and do not "
            "have the same score at 5% or 3% kept (P2, refuted as sealed). The 3% column was registered as "
            "measured and not gated. The values are the table in the text.",
            "## What is open")
    cats = ["3% kept (not gated)", "5% kept", "10% kept"]
    series = [("1024 queries, u 0.939", [0.266, 0.484, 0.906]),
              ("256 queries, u 0.908", [0.578, 0.859, 0.938]),
              ("32 queries, u 0.893", [0.922, 0.922, 0.938]),
              ("32 degraded, u 0.908", [0.938, 0.938, 0.938]),
              ("shuffled, u 0.998", [0.172, 0.188, 0.250])]
    base = 0.9375
    by = {name.split(",")[0]: v for name, v in series}
    # the contrasts the text prints, in 64ths
    assert abs(59 / 64 - 31 / 64 - 0.4375) < 1e-12 and abs(59 / 64 - by["32 queries"][1]) < 5e-4
    assert abs(31 / 64 - by["1024 queries"][1]) < 5e-4
    assert abs(60 / 64 - 55 / 64 - 0.078125) < 1e-12 and abs(55 / 64 - by["256 queries"][1]) < 5e-4
    assert abs(60 / 64 - 37 / 64 - 0.359375) < 1e-12 and abs(37 / 64 - by["256 queries"][0]) < 5e-4
    assert abs(base - 59 / 64 - 1 / 64) < 1e-12 and 5 / 64 > 0.0625 == 4 / 64
    c = Canvas(720, 430, "Score follows measured uncertainty, and equal uncertainty is not enough")
    ax = Axes(c, 62, 96, 628, 250, (0, 3), (0, 1), (), [0, 0.25, 0.5, 0.75, 1.0], "", "task score")
    slot = ax.w / 3
    bw, gap = 22, 12
    total = 5 * bw + 4 * gap
    for i, cat in enumerate(cats):
        cx = ax.x0 + slot * (i + 0.5)
        for j, (name, vals) in enumerate(series):
            v = vals[i]
            x = cx - total / 2 + j * (bw + gap)
            c.rect(x, ax.Y(v), bw, ax.Y(0) - ax.Y(v), SERIES[j], title=f"{cat}, {name}: {v:.3f}")
            c.text(x + bw / 2, ax.Y(v) - 6, f"{v:.3f}", 10, "middle", INK)
        c.text(cx, ax.y0 + ax.h + 18, cat, 11.5, "middle", INK2)
    c.line(ax.x0, ax.Y(base), ax.x0 + ax.w, ax.Y(base), INK3, 1.5, dash="4 4")
    c.text(ax.x0 + 2, ax.Y(base) - 22, "nothing evicted, 0.9375", 10.5, "start", INK2, italic=True)
    legend(c, 62, 50, [(nm, SERIES[j]) for j, (nm, _) in enumerate(series[:3])], 11)
    legend(c, 62, 70, [(nm, SERIES[j + 3]) for j, (nm, _) in enumerate(series[3:])], 11)
    c.text(16, 396, "Qwen2.5-7B, passage retrieval, 64 prompts, one governed run. Score is 0 or 1 per prompt.", 10.5,
           "start", INK3, italic=True)
    c.text(16, 414, "u is the measured predictive uncertainty of equation (27.31); lower is better.", 10.5, "start",
           INK3, italic=True)
    c.save(p)
