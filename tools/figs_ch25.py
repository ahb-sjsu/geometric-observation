"""Figures for Chapter 25, "The Reset: Rate, Work, and Distortion".

Every curve is a formula the chapter states, and every plotted number is printed in the
chapter. Figures 25.1 and 25.2 are schematics and say so. Where a function repeats a number
from the text it asserts that the number it computed agrees.
"""

import math

from figkit import BORDER, BOX, CRITICAL, GRID, INK, INK2, INK3, SERIES, SURFACE, Axes, Canvas, h2, legend, reg

CH = "chapters/ch25_the_reset.md"


def _near(a, b, tol=6e-5):
    return abs(a - b) <= tol


# ------------------------------------------------------------------ 25.1 the model (schematic)
def fig_25_1():
    p = reg(CH, "25.1",
            "A schematic of the model. The encoder sees the source block and writes an index M into the memory. "
            "The consumer reads its reconstruction from M alone, so the memory must hold the whole index, and its "
            "size sets the description rate R of (25.2). Later a reset agent that holds the correlated block S^n "
            "returns the memory to a standard state. Only the part of M that S^n does not predict has to be "
            "discarded, which is the reset content L of (25.2), and Landauer's bound (25.3) reads that content as "
            "work. The side information reaches the reset agent and never the consumer.",
            "## Whose quantity this is")
    c = Canvas(720, 400, "One memory, two parties: the consumer reads it, the reset agent clears it")
    y, h = 150, 56
    c.box(24, y, 104, h, "Source block", "X^n")
    c.box(168, y, 104, h, "Encoder", "sees X^n only")
    c.add(f'<rect x="312" y="{y - 8}" width="124" height="{h + 16}" rx="6" fill="{BOX}" stroke="{SERIES[0]}" '
          f'stroke-width="1.6"/>')
    c.text(374, y + 22, "Memory", 12.5, "middle", INK, "600")
    c.text(374, y + 40, "index M", 11, "middle", INK2)
    c.box(476, y, 104, h, "Consumer", "reads M only")
    c.box(616, y, 84, h, "Output", "X̂^n")
    for x1, x2 in ((128, 164), (272, 308), (436, 472), (580, 612)):
        c.arrow(x1 + 2, y + h / 2, x2, y + h / 2)
    c.text(290, y + h / 2 - 9, "R", 12, "middle", INK, "600")
    # rate annotation
    c.text(374, y - 52, "description rate", 11.5, "middle", INK, "600")
    c.text(374, y - 36, "R = (1/n) log2 |M|, in bits per symbol", 11, "middle", INK2)
    c.line(374, y - 28, 374, y - 12, INK3, 1.2)
    # reset agent below
    ry = 290
    c.add(f'<rect x="262" y="{ry}" width="224" height="56" rx="6" fill="{SURFACE}" stroke="{SERIES[1]}" '
          f'stroke-width="1.6"/>')
    c.text(374, ry + 24, "Reset agent", 12.5, "middle", INK, "600")
    c.text(374, ry + 41, "returns the memory to a standard state", 10.5, "middle", INK2)
    c.arrow(374, y + h + 12, 374, ry - 4, SERIES[1], 1.6)
    c.text(384, 252, "reset content L = (1/n) H(M | S^n)", 11.5, "start", INK, "600")
    c.text(384, 268, "work at least n k_B T ln 2 × L", 11, "start", INK2)
    c.box(64, ry, 150, 56, "Side information", "S^n, correlated with X^n")
    for x in (220, 232):
        c.line(x, ry + 28, x + 6, ry + 28, SERIES[1], 1.6)
    c.arrow(244, ry + 28, 258, ry + 28, SERIES[1], 1.6)
    # no path to consumer
    c.text(580, ry + 20, "The consumer never", 11, "middle", INK2)
    c.text(580, ry + 35, "sees S^n.", 11, "middle", INK2)
    c.text(24, 388, "Schematic. Nothing here is a measurement.", 10.5, "start", INK3, italic=True)
    c.save(p)


# ------------------------------------------------------------------ 25.2 binning (schematic)
def fig_25_2():
    nbins, per = 8, 4      # drawing only: 32 codewords, 8 bins of 4
    assert nbins * per == 32 and math.log2(nbins * per) == 5 and math.log2(nbins) == 3 and math.log2(per) == 2
    p = reg(CH, "25.2",
            "A schematic of the binning step in the proof of Theorem 1, drawn for a codebook of 32 codewords "
            "placed in 8 bins of 4. The stored index names one codeword among all 32, which takes 5 bits, and the "
            "consumer needs all of it. The reset agent can tell the codewords of one bin apart with its side "
            "information, because codewords in the same bin are few enough to be distinguished by their "
            "correlation with S^n. So it needs only the bin label, 3 bits, to recover the index and clear the "
            "memory reversibly up to that label. In the proof the codebook has about 2^(n I(X;X̂)) codewords and "
            "about 2^(n I(X;X̂|S)) bins, and each bin holds about 2^(n I(S;X̂)) codewords, as (25.11) splits it. "
            "The numbers 32, 8 and 4 are for the drawing only.",
            "## The boundary and a two-bit example")
    c = Canvas(720, 420, "Binning: the side information tells apart the codewords within a bin")
    x0, y0, dx, dy = 130, 96, 62, 40
    sel_bin, sel_row = 7, 2
    c.text(x0 - 22, y0 - 34, "8 bins (columns), 4 codewords in each: 32 codewords, 5 bits to name one", 11.5, "start", INK2)
    for b in range(nbins):
        x = x0 + b * dx
        hi = b == sel_bin
        c.add(f'<rect x="{x - 22}" y="{y0 - 20}" width="44" height="{per * dy + 26}" rx="6" '
              f'fill="{BOX if hi else SURFACE}" stroke="{SERIES[1] if hi else BORDER}" stroke-width="{1.8 if hi else 1}"/>')
        c.text(x, y0 + per * dy + 24, f"bin {b}", 10.5, "middle", INK if hi else INK3)
        for r in range(per):
            yy = y0 + r * dy + 6
            if hi and r == sel_row:
                c.dot(x, yy, SERIES[0], 8, title="the stored codeword")
            elif hi:
                c.dot(x, yy, SERIES[1], 5, title="another codeword in the same bin")
            else:
                c.add(f'<circle cx="{x}" cy="{yy}" r="4.5" fill="none" stroke="{INK3}" stroke-width="1"/>')
    xb = x0 + sel_bin * dx
    # labels to the right and below
    c.text(xb + 30, y0 + sel_row * dy + 10, "stored", 11, "start", INK, "600")
    c.text(xb + 30, y0 + sel_row * dy + 24, "codeword", 11, "start", INK, "600")
    ly = 306
    legend(c, 40, ly, [("stored codeword, index M", SERIES[0]), ("other codewords of its bin", SERIES[1])])
    c.text(40, ly + 30, "Consumer: has no side information, so it must be given the whole index: 5 bits here, "
           "n I(X;X̂) in the proof.", 11.5, "start", INK)
    c.text(40, ly + 52, "Reset agent: given the bin label, S^n picks out the stored codeword among the 4 in the bin.",
           11.5, "start", INK)
    c.text(40, ly + 74, "Only the bin label is left to discard: 3 bits here, n I(X;X̂|S) in the proof.", 11.5,
           "start", INK, "600")
    c.text(40, ly + 100, "Schematic. The counts 32, 8 and 4 are for the drawing only.", 10.5, "start", INK3, italic=True)
    c.save(p)


# ------------------------------------------------------------------ 25.3 the two-bit boundary
def fig_25_3():
    d = 0.15
    ts = [d * i / 90 for i in range(91)]
    pts = [(2 - h2(t) - h2(2 * d - t), 1 - h2(2 * d - t)) for t in ts]
    assert _near(pts[0][0], 1.1187) and _near(pts[0][1], 0.1187)
    assert _near(pts[-1][0], 0.7803) and _near(pts[-1][1], 0.3902)
    mid = (2 - h2(0.05) - h2(0.25), 1 - h2(0.25))
    assert _near(mid[0], 0.9023) and _near(mid[1], 0.1887)
    rev = (2 - h2(0.30), 1.0)                      # errors reversed: (D_A, D_B) = (0.30, 0)
    assert _near(rev[0], 1.1187) and abs(rev[1] / pts[0][1] - 8.42) < 0.005
    p = reg(CH, "25.3",
            "The lower boundary of the rate and reset-content region for two fair bits (A, B) with the reset agent "
            "holding A, at average Hamming distortion D = 0.15, drawn from (25.18). Moving along the curve shifts "
            "the allowed error from B to A. The endpoint at the lower right puts all error on B, the bit the reset "
            "agent does not know, and has the least content, 0.1187 bits, at rate 1.1187. The endpoint at the "
            "upper left splits the error evenly and has the least rate, 0.7803 bits, at content 0.3902. The point "
            "between them is the worked example at t = 0.05. The cross is the allocation with the two errors "
            "reversed: the same rate and the same distortion as the lower-right endpoint, and a content of 1 bit, "
            "8.42 times as much. It lies inside the region and is not on the boundary.",
            "## Gaussian sources")
    c = Canvas(720, 420, "Same rate, same distortion, 8.42 times the reset content")
    ax = Axes(c, 70, 52, 540, 296, (0.7, 1.2), (0, 1.1), [0.7, 0.8, 0.9, 1.0, 1.1, 1.2], [0, 0.2, 0.4, 0.6, 0.8, 1.0],
              "description rate R, bits per symbol", "reset content L, bits per symbol")
    c.polyline([(ax.X(r), ax.Y(l)) for r, l in pts], SERIES[0], 2, title="lower boundary, (25.18)")
    c.line(ax.X(rev[0]), ax.Y(pts[0][1]) - 9, ax.X(rev[0]), ax.Y(1.0) + 10, INK3, 1.2, dash="4 4")
    c.dot(ax.X(pts[0][0]), ax.Y(pts[0][1]), SERIES[0], 4.5, title="t = 0: (1.1187, 0.1187)")
    c.dot(ax.X(pts[-1][0]), ax.Y(pts[-1][1]), SERIES[0], 4.5, title="t = D: (0.7803, 0.3902)")
    c.dot(ax.X(mid[0]), ax.Y(mid[1]), SERIES[0], 4.5, title="t = 0.05: (0.9023, 0.1887)")
    xr, yr = ax.X(rev[0]), ax.Y(rev[1])
    for sx in (-1, 1):
        c.line(xr - 6, yr - 6 * sx, xr + 6, yr + 6 * sx, SERIES[1], 2.4)
    c.text(ax.X(pts[0][0]) - 4, ax.Y(pts[0][1]) + 22, "t = 0, all error on B: (1.1187, 0.1187)", 11, "end", INK)
    c.text(ax.X(pts[-1][0]) + 10, ax.Y(pts[-1][1]) - 10, "t = D, error split evenly: (0.7803, 0.3902)", 11, "start", INK)
    c.text(ax.X(mid[0]) + 4, ax.Y(mid[1]) - 12, "t = 0.05: (0.9023, 0.1887)", 11, "start", INK)
    c.text(xr - 12, yr + 4, "errors reversed, all error on A: (1.1187, 1.0000)", 11, "end", INK)
    c.text(xr - 8, ax.Y(0.6), "content × 8.42", 11, "end", INK2, italic=True)
    c.text(ax.X(0.93), ax.Y(0.72), "inside the region", 11, "middle", INK3, italic=True)
    c.text(ax.X(0.76), ax.Y(0.1), "not reachable", 11, "start", INK3, italic=True)
    c.save(p)


# ------------------------------------------------------------------ 25.4 Gaussian: the corner and the frontier
def _scalar(s2, rho, d):
    """The corner of (25.20): least rate and least reset content of a scalar Gaussian pair."""
    return 0.5 * math.log2(s2 / d), 0.5 * math.log2((s2 * (1 - rho * rho) + rho * rho * d) / d)


def _vector_point(alpha, D, rhos, ps, s2s):
    """Reset water-filling, (25.22) and (25.23): bisect on mu, return (allocation, R, L)."""
    def alloc(mu):
        out = []
        for r, pw, s2 in zip(rhos, ps, s2s):
            cc = s2 * (1 - r * r)
            if r == 0:
                dl = 1 / (2 * mu * pw)
            else:
                a, b = 2 * mu * pw * r * r, 2 * mu * pw * cc - alpha * r * r
                dl = (-b + math.sqrt(b * b + 4 * a * cc)) / (2 * a)
            out.append(min(s2, dl))
        return out
    lo, hi = 1e-6, 1e6
    for _ in range(200):
        mu = math.sqrt(lo * hi)
        if sum(pw * d for pw, d in zip(ps, alloc(mu))) > D:
            lo = mu
        else:
            hi = mu
    ds = alloc(lo)
    R = sum(_scalar(s2, r, d)[0] for s2, r, d in zip(s2s, rhos, ds))
    L = sum(_scalar(s2, r, d)[1] for s2, r, d in zip(s2s, rhos, ds))
    return ds, R, L


def fig_25_4():
    # left: the scalar worked example, sigma^2 = 1, rho = 0.8
    r0, l0 = _scalar(1.0, 0.8, 0.25)
    assert _near(r0, 1.0) and _near(l0, 0.5283)
    ixs = 0.5 * math.log2(1 / (1 - 0.64))
    assert _near(ixs, 0.7370)
    # right: the two-mode example
    args = (0.5, (0.95, 0.0), (1.0, 1.0), (1.0, 1.0))
    d1, R1, L1 = _vector_point(1.0, *args)
    dh, Rh, Lh = _vector_point(0.5, *args)
    d0, R0, L0 = _vector_point(0.0, *args)
    assert _near(d1[0], 0.25) and _near(d1[1], 0.25) and _near(R1, 2.0) and _near(L1, 1.1851)
    assert _near(d0[0], 0.1483) and _near(d0[1], 0.3517) and _near(R0, 2.1306) and _near(L0, 1.0745)
    assert _near(Rh, 2.0278) and _near(Lh, 1.1077)
    assert _near(L1 - L0, 0.1105) and _near(R0 - R1, 0.1306)
    p = reg(CH, "25.4",
            "Gaussian sources, drawn from the formulas of the text. Left: a scalar pair with unit variance and "
            "correlation 0.8. The upper curve is the least rate and the lower curve the least reset content of "
            "(25.20), against the distortion D. One channel attains both, so at each D the region is a single "
            "corner. The gap between the curves is the discount (25.21), which at D = 0.25 is 1 − 0.5283 = 0.4717 "
            "bits and grows toward I(X;S) = 0.7370 bits as D falls. Right: two unit-variance modes with "
            "correlations 0.95 and 0, equal weights and D = 0.5. The lower boundary of (25.22) and (25.23) runs "
            "from the least-rate point (2.0000, 1.1851) at alpha = 1 to the least-content point (2.1306, 1.0745) "
            "at alpha = 0, a difference of 0.1306 bits of rate and 0.1105 bits of content. The trade-off that a "
            "scalar source lacks returns when modes differ in what the reset agent knows about them.",
            "## Storing the full block before projecting")
    c = Canvas(720, 420, "A scalar Gaussian source has one corner; two unequal modes trade")
    ax = Axes(c, 62, 76, 270, 262, (0, 1), (0, 3), [0, 0.25, 0.5, 0.75, 1], [0, 1, 2, 3],
              "distortion D", "bits per symbol")
    ds = [0.016 + (1 - 0.016) * i / 200 for i in range(201)]
    c.polyline([(ax.X(d), ax.Y(_scalar(1, 0.8, d)[0])) for d in ds], SERIES[0], 2, title="least rate")
    c.polyline([(ax.X(d), ax.Y(_scalar(1, 0.8, d)[1])) for d in ds], SERIES[1], 2, title="least reset content")
    c.line(ax.X(0.25), ax.Y(l0), ax.X(0.25), ax.Y(r0), INK2, 1.5, dash="3 3")
    c.dot(ax.X(0.25), ax.Y(r0), SERIES[0], 4.5, title="D = 0.25: rate 1")
    c.dot(ax.X(0.25), ax.Y(l0), SERIES[1], 4.5, title="D = 0.25: content 0.5283")
    c.text(ax.X(0.25) + 10, ax.Y(r0) - 6, "rate 1.0000", 10.5, "start", INK)
    c.text(ax.X(0.25) - 9, ax.Y(l0) + 15, "content 0.5283", 10.5, "end", INK)
    c.text(ax.X(0.25) + 10, ax.Y(0.5 * (r0 + l0)) + 5, "discount 0.4717", 10.5, "start", INK2, italic=True)
    legend(c, 62, 60, [("least rate", SERIES[0]), ("least reset content", SERIES[1])], 11)
    c.text(ax.X(1.0), ax.Y(2.72), "variance 1, correlation 0.8", 10.5, "end", INK2, italic=True)
    # right panel
    bx = Axes(c, 430, 76, 262, 262, (1.98, 2.16), (1.04, 1.22), [2.0, 2.05, 2.1, 2.15], [1.05, 1.1, 1.15, 1.2],
              "rate R, bits", "reset content L, bits")
    curve = []
    for i in range(101):
        _, R, L = _vector_point(1 - i / 100, *args)
        curve.append((bx.X(R), bx.Y(L)))
    c.polyline(curve, SERIES[2], 2, title="lower boundary, reset water-filling")
    for (R, L), lab, anchor, ddx, ddy in (((R1, L1), "alpha = 1: (2.0000, 1.1851)", "start", 10, 2),
                                          ((Rh, Lh), "alpha = 0.5: (2.0278, 1.1077)", "start", 10, -8),
                                          ((R0, L0), "alpha = 0: (2.1306, 1.0745)", "end", 6, 20)):
        c.dot(bx.X(R), bx.Y(L), SERIES[2], 4.5, title=lab)
        c.text(bx.X(R) + ddx, bx.Y(L) + ddy, lab, 10.5, anchor, INK)
    c.text(bx.X(2.155), bx.Y(1.205), "correlations 0.95 and 0, D = 0.5", 10.5, "end", INK2, italic=True)
    c.text(bx.X(1.99), bx.Y(1.055), "not reachable", 10.5, "start", INK3, italic=True)
    c.save(p)


# ------------------------------------------------------------------ 25.5 staleness
AGES = [0, 1, 2, 4, 8, 16, 32, 64]
Q_T = [0.0, 0.05, 0.095, 0.1719, 0.2848, 0.4073, 0.4828, 0.4994]      # the chapter's table
L_T = [0.0, 0.2864, 0.4529, 0.6621, 0.8619, 0.9751, 0.9991, 1.0000]


def fig_25_5():
    pflip = 0.05
    for t, q, l in zip(AGES, Q_T, L_T):
        qq = 0.5 * (1 - (1 - 2 * pflip) ** t)
        assert _near(qq, q) and _near(h2(qq), l)
    ts = [i / 4 for i in range(0, 257)]
    ls = [h2(0.5 * (1 - (1 - 2 * pflip) ** t)) for t in ts]
    p = reg(CH, "25.5",
            "Reset content against the age of the side information, for a record of one fair bit that flips with "
            "probability 0.05 per step (Paper V's Proposition 6 and (25.32)). At age 0 the reset agent knows the "
            "bit and the content is 0. As the side information ages the content rises toward 1 bit, and the "
            "predictive information, the complement, falls toward 0. The two sum to 1 bit at every age. The marked "
            "points are the rows of the table in the text; at age 8 the content is 0.8619 bits. The curves are the "
            "formula of the text, not a measurement; the measured thresholds are under GO-8 below.",
            "## What is machine-checked")
    c = Canvas(720, 400, "What the reset agent no longer knows, it must pay to erase")
    ax = Axes(c, 70, 62, 540, 270, (0, 64), (0, 1.05), [0, 8, 16, 24, 32, 40, 48, 56, 64], [0, 0.25, 0.5, 0.75, 1],
              "age of the side information, steps", "bits")
    c.polyline([(ax.X(t), ax.Y(v)) for t, v in zip(ts, ls)], SERIES[0], 2, title="reset content")
    c.polyline([(ax.X(t), ax.Y(1 - v)) for t, v in zip(ts, ls)], SERIES[1], 2, title="predictive information")
    for t, l in zip(AGES, L_T):
        c.dot(ax.X(t), ax.Y(l), SERIES[0], 4, title=f"age {t}: content {l}")
        c.dot(ax.X(t), ax.Y(1 - l), SERIES[1], 4, title=f"age {t}: predictive information {1 - l:.4f}")
    c.text(ax.X(8) + 10, ax.Y(0.8619) + 16, "age 8: content 0.8619", 11, "start", INK)
    c.text(ax.X(8) + 10, ax.Y(1 - 0.8619) - 8, "age 8: predictive information 0.1381", 11, "start", INK)
    legend(c, 70, 48, [("reset content, h2(q_t)", SERIES[0]), ("predictive information, 1 − h2(q_t)", SERIES[1])])
    c.save(p)


# ------------------------------------------------------------------ 25.6 the measured runs
RB_043 = [0.03, 0.08, 0.13, 0.19, 0.26, 0.35, 0.50]
ERR_SI_043 = [0.67, 0.43, 0.15, 0.06, 0.03, 0.01, 0.00]            # registration 043, n = 32
ERR_CT_043 = [1.00, 1.00, 1.00, 1.00, 1.00, 1.00, 1.00]
THR_PRED_049 = [0.064, 0.168, 0.247, 0.357, 0.469, 0.535, 0.549, 0.550]
THR_MEAS_049 = [0.100, 0.175, 0.325, 0.400, 0.550, 0.550, 0.550, 0.550]


def fig_25_6():
    # the prediction column is the chapter's (25.33) with the realized channel 0.1148 and codebook rate 0.55
    conv = lambda a, b: a * (1 - b) + b * (1 - a)  # noqa: E731
    for t, tp in zip(AGES, THR_PRED_049):
        q = 0.5 * (1 - 0.9 ** t)
        assert abs(0.55 - 1 + h2(conv(0.1148, q)) - tp) < 6e-4
    devs = [m - q for m, q in zip(THR_MEAS_049, THR_PRED_049)]
    assert abs(max(devs) - 0.081) < 6e-4 and max(devs) < 0.11
    assert abs(0.26 / 0.6715 - 0.39) < 0.005
    p = reg(CH, "25.6",
            "Two of the measured runs, drawn from the tables of the text. Left: registration 043 at block length "
            "32. The decoder that holds the side information recovers the stored index with error 0.03 at a bin "
            "rate of 0.26 bits per symbol, which is 0.39 of the measured description rate 0.67, and its error "
            "rises to 0.67 at bin rate 0.03, below the measured conditional content 0.069. The control decoder "
            "without side information fails in every trial at every bin rate. Right: registration 049. The bin "
            "rate at which a fixed record becomes decodable, against the age of the side information, beside the "
            "prediction (25.33). The measured value can only fall on the grid of bin rates, spaced 0.075 apart; "
            "the largest difference from the prediction is 0.081, inside the registered bar of 0.11. No physical "
            "work is measured in either run.",
            "## What is still open")
    c = Canvas(720, 420, "Decodable from the side information at 0.39 of the description rate")
    ax = Axes(c, 62, 86, 276, 250, (0, 0.72), (0, 1.05), [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7], [0, 0.25, 0.5, 0.75, 1],
              "bin rate, bits per symbol", "error frequency")
    for xv, lab in ((0.069, "content 0.069"), (0.6715, "rate 0.67")):
        c.line(ax.X(xv), ax.Y(0), ax.X(xv), ax.Y(0.93), INK3, 1.5, dash="4 4")
    c.text(ax.X(0.069) + 5, ax.Y(0.86), "measured", 10.5, "start", INK2, italic=True)
    c.text(ax.X(0.069) + 5, ax.Y(0.86) + 13, "content 0.069", 10.5, "start", INK2, italic=True)
    c.text(ax.X(0.6715) - 5, ax.Y(0.86), "measured", 10.5, "end", INK2, italic=True)
    c.text(ax.X(0.6715) - 5, ax.Y(0.86) + 13, "rate 0.67", 10.5, "end", INK2, italic=True)
    c.polyline([(ax.X(x), ax.Y(v)) for x, v in zip(RB_043, ERR_CT_043)], SERIES[1], 2, title="control, no side information")
    c.polyline([(ax.X(x), ax.Y(v)) for x, v in zip(RB_043, ERR_SI_043)], SERIES[0], 2, title="with side information")
    for x, v in zip(RB_043, ERR_CT_043):
        c.dot(ax.X(x), ax.Y(v), SERIES[1], 4, title=f"control, bin rate {x}: error {v:.2f}")
    for x, v in zip(RB_043, ERR_SI_043):
        c.dot(ax.X(x), ax.Y(v), SERIES[0], 4, title=f"with side information, bin rate {x}: error {v:.2f}")
    c.text(ax.X(0.26) + 4, ax.Y(0.03) - 12, "0.03 at bin rate 0.26", 10.5, "start", INK)
    c.text(ax.X(0.03), ax.Y(0.67) - 11, "0.67", 10.5, "middle", INK)
    legend(c, 62, 54, [("with side information", SERIES[0]), ("control, none", SERIES[1])], 11)
    c.text(62, 74, "Registration 043, block length 32", 10.5, "start", INK2, italic=True)
    # right: thresholds by age, categorical positions
    bx = Axes(c, 432, 86, 262, 250, (0, 8), (0, 0.65), (), [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6],
              "age of the side information, steps", "decodable bin rate")
    xs = [bx.X(i + 0.5) for i in range(8)]
    for x, t in zip(xs, AGES):
        c.text(x, bx.y0 + bx.h + 16, str(t), 11, "middle", INK2)
    c.polyline([(x, bx.Y(v)) for x, v in zip(xs, THR_PRED_049)], SERIES[2], 2, title="predicted, (25.33)")
    for x, t, v in zip(xs, AGES, THR_PRED_049):
        c.dot(x, bx.Y(v), SERIES[2], 3.5, title=f"age {t}: predicted {v}")
    for x, t, v in zip(xs, AGES, THR_MEAS_049):
        c.add(f'<rect x="{x - 5:.2f}" y="{bx.Y(v) - 5:.2f}" width="10" height="10" rx="2" fill="{SERIES[3]}" '
              f'stroke="{SURFACE}" stroke-width="1.5"><title>age {t}: measured {v}</title></rect>')
    c.text(xs[0] - 4, bx.Y(0.10) - 10, "0.10", 10.5, "start", INK)
    c.text(xs[4], bx.Y(0.55) - 10, "0.55", 10.5, "middle", INK)
    legend(c, 432, 54, [("measured", SERIES[3]), ("predicted", SERIES[2])], 11)
    c.text(432, 74, "Registration 049, flip probability 0.05", 10.5, "start", INK2, italic=True)
    c.save(p)
