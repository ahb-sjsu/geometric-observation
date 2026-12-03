"""Figures of Chapter 22, "The Freshness Sweep".

Every data figure is drawn from numbers printed in the chapter text (its tables and
paragraphs); the numbers are hard-coded here and the chapter prints the same ones.
Figure 22.1 is a schematic and plots no measured value.
"""

from figkit import (BORDER, BOX, GRID, INK, INK2, INK3, SERIES, Axes, Canvas, legend, reg)

CH = "chapters/ch22_the_freshness_sweep.md"
NAIVE, WIT = SERIES[1], SERIES[0]


def fig_22_1():
    p = reg(CH, "22.1",
            "A schematic of the measurement that the sweep repeats, with the certificate and witness pair of each "
            "substrate. A certificate is issued, an action is taken on it later, and a witness grades the action. "
            "The naive policy acts on every certificate. The witnessed policy either clears only when a check "
            "against the witness channel passes, or corrects when the witness reports a failure. The eight boxes "
            "name the certificate (first line) and the witness (second line) used in the cells of this chapter. "
            "No measured value is drawn.",
            "## The sweep in one table")
    c = Canvas(760, 440, "One measurement, repeated: a certificate graded by a witness (schematic)")
    # top row: the three steps
    y = 52
    xs = [40, 290, 540]
    labels = [("Certificate issued at t", "a claim that the read is within tolerance"),
              ("Action taken at t + Δ", "the state has moved since issue"),
              ("Witness grades the action", "independent measure of the outcome")]
    for x, (a, b) in zip(xs, labels):
        c.box(x, y, 200, 46, a, b)
    c.arrow(242, y + 23, 286, y + 23)
    c.arrow(492, y + 23, 536, y + 23)
    # two policies
    y2 = 124
    c.add(f'<rect x="40" y="{y2}" width="335" height="54" rx="6" fill="none" stroke="{NAIVE}" stroke-width="1.5"/>')
    c.text(54, y2 + 21, "Naive policy", 12, "start", INK, "600")
    c.text(54, y2 + 39, "act on every certificate; coverage is one", 11, "start", INK2)
    c.add(f'<rect x="405" y="{y2}" width="335" height="54" rx="6" fill="none" stroke="{WIT}" stroke-width="1.5"/>')
    c.text(419, y2 + 21, "Witnessed policy", 12, "start", INK, "600")
    c.text(419, y2 + 39, "clear on a witness-side check, or correct on a failure", 11, "start", INK2)
    c.text(40, 204, "Both are graded by the same witness: the rate of cleared actions the witness refutes.",
           11.5, "start", INK2, italic=True)
    # substrate grid
    c.text(40, 232, "Certificate (first line) and witness (second line) in each substrate", 12, "start", INK, "600")
    pairs = [("Replication", "lag under a threshold", "log position per table"),
             ("Cellular radio", "channel report", "decode acknowledgement"),
             ("Optical", "quality estimate at provisioning", "quality under actual loading"),
             ("Power grid", "held state estimate", "current AC power flow"),
             ("AI evaluation", "benchmark accuracy", "accuracy on the slice served"),
             ("Quantum device", "aggregate fidelity", "mirror-circuit success"),
             ("Market quote", "quoted price", "realized mid price"),
             ("Sensing", "frozen calibration", "reference analyser")]
    bw, bh, gx, gy = 170, 78, 10, 10
    for i, (dom, cert, wit) in enumerate(pairs):
        col, row = i % 4, i // 4
        x = 40 + col * (bw + gx)
        yy = 244 + row * (bh + gy)
        c.add(f'<rect x="{x}" y="{yy}" width="{bw}" height="{bh}" rx="6" fill="{BOX}" stroke="{BORDER}" stroke-width="1"/>')
        c.text(x + 10, yy + 20, dom, 11.5, "start", INK, "600")
        c.add(f'<rect x="{x + 10}" y="{yy + 31}" width="8" height="8" rx="2" fill="{NAIVE}"/>')
        c.text(x + 23, yy + 39, cert, 10, "start", INK2)
        c.add(f'<rect x="{x + 10}" y="{yy + 51}" width="8" height="8" rx="2" fill="{WIT}"/>')
        c.text(x + 23, yy + 59, wit, 10, "start", INK2)
    c.save(p)


def fig_22_2():
    p = reg(CH, "22.2",
            "The sweep on one axis, drawn from the table. Each row shows the range over three seeds of the rate "
            "under the naive policy and under the witnessed policy. Replication rows for PG, MongoDB and PGX show "
            "the worst error of equation (22.4); the other rows show false-clear rates. Sealed rows passed their "
            "registered bars, quantum and markets are shakedowns on simulators, and sensing is an exploration "
            "whose refreshed rate stays far above the 0.10 ceiling the other cells use. The URLLC and AICSI cells "
            "are drawn in Figures 22.4 and 22.5. The magnitudes are not claimed to coincide across rows.",
            "## Routing and coordination, in brief")
    rows = [  # label, naive (lo, hi), witnessed (lo, hi), status
        ("PostgreSQL (PG)", (0.4967, 0.5017), (0.0533, 0.0633), "sealed PASS, laboratory"),
        ("MongoDB (MG)", (0.4467, 0.4817), (0.0250, 0.0483), "sealed PASS, laboratory"),
        ("PostgreSQL, measured (PGX)", (0.4643, 0.4700), (0.0100, 0.0269), "sealed PASS, laboratory"),
        ("Replica fleet (GEO)", (0.2889, 0.3056), (0.0, 0.0), "sealed PASS, real network"),
        ("ZooKeeper, hot reader", (0.9928, 0.9973), (0.0, 0.0), "sealed PASS, laboratory"),
        ("Channel quality (CSI)", (0.3400, 0.3728), (0.1007, 0.1015), "sealed PASS, simulation"),
        ("Beam", (0.3098, 0.3285), (0.0978, 0.1035), "sealed PASS, simulation"),
        ("Handover", (0.2635, 0.3440), (0.1007, 0.1117), "sealed PASS, simulation"),
        ("Precoder, rank, timing", (0.2677, 0.4252), (0.0547, 0.1302), "sealed PASS, simulation"),
        ("Optical (QOT)", (0.3667, 0.5500), (0.0, 0.0), "sealed PASS, simulation"),
        ("Power grid", (0.2265, 0.2385), (0.0075, 0.0135), "sealed PASS, simulation"),
        ("AI evaluation", (0.3333, 0.3333), (0.0333, 0.0333), "sealed PASS, real model"),
        ("Quantum", (0.275, 0.425), (0.0, 0.0), "shakedown, simulation"),
        ("Market quote", (0.3644, 0.3896), (0.0118, 0.0140), "shakedown, simulation"),
        ("Sensing", (0.4710, 0.4744), (0.3465, 0.3513), "exploration, real data: failed"),
    ]
    rh = 25
    c = Canvas(760, 96 + rh * len(rows) + 40, "Naive and witnessed rates across the sweep, at the values of the table")
    ax = Axes(c, 190, 66, 370, rh * len(rows), (0, 1), (0, len(rows)), [0, 0.2, 0.4, 0.6, 0.8, 1.0], [],
              "rate (false-clear rate, or worst error for the first three rows)", "")
    for v in (0.2, 0.4, 0.6, 0.8, 1.0):
        c.line(ax.X(v), ax.y0, ax.X(v), ax.y0 + ax.h, GRID, 1)
    legend(c, 300, 48, [("naive policy", NAIVE), ("witnessed policy", WIT)])
    for i, (lab, nv, wt, st) in enumerate(rows):
        y = ax.y0 + rh * (i + 0.5)
        c.text(ax.x0 - 10, y + 4, lab, 11, "end", INK2)
        c.line(ax.x0, y, ax.x0 + ax.w, y, GRID, 1)
        for (lo, hi), col, name in ((wt, WIT, "witnessed"), (nv, NAIVE, "naive")):
            x1, x2 = ax.X(lo), ax.X(hi)
            if x2 - x1 < 9:
                mid = (x1 + x2) / 2
                x1, x2 = mid - 4.5, mid + 4.5
            c.add(f'<rect x="{x1:.2f}" y="{y - 5:.2f}" width="{x2 - x1:.2f}" height="10" rx="5" fill="{col}">'
                  f'<title>{lab}, {name} {lo} to {hi}</title></rect>')
        c.text(ax.x0 + ax.w + 12, y + 4, st, 10.5, "start", INK3)
    x = ax.X(0.10)
    c.line(x, ax.y0, x, ax.y0 + ax.h, INK3, 1.5, dash="4 4")
    c.text(x + 4, ax.y0 - 5, "0.10", 10.5, "start", INK2, italic=True)
    c.save(p)


def fig_22_3():
    p = reg(CH, "22.3",
            "The four joint error rates of the PostgreSQL replication cell, first graded seed, for the lag monitor "
            "at three threshold settings and for the log-position certificate (sealed 2026-08-20, graded PASS). "
            "The values are those of the table in the text. No threshold brings all four bars of the lag monitor "
            "under 0.25, the registered vacuity floor: a low threshold leaves consumer B with a false-alarm rate "
            "of 0.9017, and a high threshold leaves consumer A with a false-clear rate of about one half. The "
            "certificate's four rates are all under the registered ceiling of 0.10.",
            "## Cellular certificates other than the refresh floor")
    groups = ["lag, T = 0.1 to 1 s", "lag, T = 2 s", "lag, T = 5 s", "log-position certificate"]
    series = [("A false clear", [0.0, 0.5000, 0.5150, 0.0050]),
              ("A false alarm", [0.4850, 0.3817, 0.2017, 0.0]),
              ("B false clear", [0.0, 0.0550, 0.0583, 0.0533]),
              ("B false alarm", [0.9017, 0.3533, 0.1617, 0.0133])]
    assert max(min(max(s[1][g] for s in series) for g in (0, 1, 2)), 0) == 0.5000  # the min-max of (22.4)
    assert max(s[1][3] for s in series) == 0.0533
    c = Canvas(760, 420, "No lag threshold serves both consumers; the log-position certificate does")
    ax = Axes(c, 70, 70, 660, 270, (0, 4), (0, 1), (), [0, 0.25, 0.5, 0.75, 1.0], "", "joint rate over all samples")
    cols = [SERIES[1], SERIES[5], SERIES[2], SERIES[0]]
    legend(c, 70, 52, [(n, cols[j]) for j, (n, _) in enumerate(series)])
    slot, bw = ax.w / 4, 22
    for g, name in enumerate(groups):
        cx = ax.x0 + slot * (g + 0.5)
        tot = 4 * bw + 3 * 6
        for j, (sn, vals) in enumerate(series):
            v = vals[g]
            x = cx - tot / 2 + j * (bw + 6)
            yv = ax.Y(v)
            c.rect(x, yv, bw, ax.Y(0) - yv, cols[j], title=f"{name}, {sn} {v}")
            c.text(x + bw / 2, yv - 5, f"{v:.3f}".rstrip("0").rstrip(".") if v else "0", 9.5, "middle", INK)
        c.text(cx, ax.y0 + ax.h + 17, name, 11, "middle", INK2)
    for ref, lab in ((0.25, "vacuity floor 0.25 (bar B1)"), (0.10, "ceiling 0.10 (bar B2)")):
        yy = ax.Y(ref)
        c.line(ax.x0, yy, ax.x0 + ax.w, yy, INK3, 1.5, dash="4 4")
        c.text(ax.x0 + ax.w, yy - 5, lab, 10.5, "end", INK2, italic=True)
    c.text(16, 408, "XPROTO-PG, graded seed 20260820, 600 samples, apply delay 1 s.", 10.5, "start", INK3, italic=True)
    c.save(p)


def fig_22_4():
    p = reg(CH, "22.4",
            "Block error rate against mean signal-to-noise ratio for one channel-quality report read by two "
            "consumers, first graded seed of the sealed SNR sweep (Sionna link simulation, sealed 2026-08-26, "
            "graded PASS). The values are those of the table in the text, on a logarithmic axis. The selection "
            "calibrated for the 0.1 target is between 58 and 336 times the 0.001 target across the sweep. The "
            "selection made for the stricter consumer is under 0.001 from 9 dB up and misses it at 3 and 6 dB.",
            "## The AICSI scope correction")
    snr = [3, 6, 9, 12, 15, 18, 21]
    embb = [0.33631, 0.20618, 0.14165, 0.11496, 0.10291, 0.08081, 0.05807]
    aware = [0.0260312, 0.0045764, 0.0008436, 0.0001997, 0.0000113, 0.0000121, 0.0000025]
    assert round(min(embb) / 0.001) == 58 and round(max(embb) / 0.001) == 336
    assert all(a < 0.001 for a in aware[2:]) and all(a > 0.001 for a in aware[:2])
    c = Canvas(760, 420, "The same report: adequate for a 0.1 target, vacuous for a 0.001 target")
    ax = Axes(c, 80, 60, 520, 290, (2, 22), (1e-6, 1), snr, [], "mean signal-to-noise ratio (dB)",
              "block error rate", ylog=True)
    for e in range(-6, 1):
        yy = ax.Y(10.0 ** e)
        c.line(ax.x0, yy, ax.x0 + ax.w, yy, GRID, 1)
        c.text(ax.x0 - 8, yy + 4, "1" if e == 0 else f"1e{e}", 11, "end", INK2)
    for ref, lab in ((0.1, "eMBB target 0.1"), (0.001, "URLLC target 0.001")):
        yy = ax.Y(ref)
        c.line(ax.x0, yy, ax.x0 + ax.w, yy, INK3, 1.5, dash="4 4")
        c.text(ax.x0 + ax.w + 8, yy + 4, lab, 10.5, "start", INK2, italic=True)
    for vals, col, name in ((embb, NAIVE, "selection for the 0.1 target"), (aware, WIT, "selection for the 0.001 target")):
        pts = [(ax.X(x), ax.Y(v)) for x, v in zip(snr, vals)]
        c.polyline(pts, col, 2, title=name)
        for (px, py), x, v in zip(pts, snr, vals):
            c.dot(px, py, col, 4.5, title=f"{name}, {x} dB: {v}")
    c.text(ax.X(21) + 12, ax.Y(embb[-1]) + 16, "0.058 at 21 dB", 10.5, "start", INK2)
    c.text(ax.X(21) + 12, ax.Y(aware[-1]) + 4, "0.0000025", 10.5, "start", INK2)
    c.text(ax.X(3) + 10, ax.Y(embb[0]) - 8, "0.336", 10.5, "start", INK2)
    c.text(ax.X(3) + 10, ax.Y(aware[0]) - 8, "0.026", 10.5, "start", INK2)
    legend(c, 80, 46, [("selection for the 0.1 target (eMBB)", NAIVE), ("selection for the 0.001 target (URLLC-aware)", WIT)])
    c.text(16, 408, "XPROTO-URLLC-SNR, graded seed 20260826.", 10.5, "start", INK3, italic=True)
    c.save(p)


def fig_22_5():
    p = reg(CH, "22.5",
            "The learned-feedback cell on its two substrates: reconstruction error (left) and false-clear rate "
            "(right) for the codec trained on reconstruction and the codec trained on the consumer's gain. "
            "Version 1 values are the first graded seed of the sealed cell (synthetic channel, small codec, graded "
            "PASS); version 2 values are shakedown seed 0 on the 3GPP CDL-C channel with a CsiNet-class codec. On "
            "the standard substrate the reconstruction-trained codec reconstructs to 0.0345 and false-clears 0.0, "
            "below the registered kill threshold of 0.15, so the dissociation of version 1 does not reproduce and "
            "the successor cell is recorded as refuted at shakedown.",
            "## Optical, grid and AI evaluation")
    cats = ["version 1: synthetic channel", "version 2: 3GPP CDL-C"]
    nmse = {"reconstruction-trained": [0.6735, 0.0345], "gain-trained": [1.1876, 1.1997]}
    fc = {"reconstruction-trained": [0.2936, 0.0], "gain-trained": [0.1301, 0.0259]}
    assert fc["reconstruction-trained"][1] < 0.15 and fc["reconstruction-trained"][0] >= 0.22
    c = Canvas(760, 420, "A sealed pass that did not survive the standard substrate")
    cols = {"reconstruction-trained": SERIES[2], "gain-trained": SERIES[4]}
    legend(c, 70, 52, [("codec trained on reconstruction error", SERIES[2]), ("codec trained on the consumer's gain", SERIES[4])])
    panels = [(70, "reconstruction error (NMSE)", nmse, (0, 1.4), [0, 0.35, 0.7, 1.05, 1.4]),
              (430, "false-clear rate", fc, (0, 0.4), [0, 0.1, 0.2, 0.3, 0.4])]
    for x0, ylab, data, ylim, yt in panels:
        ax = Axes(c, x0, 86, 290, 250, (0, 2), ylim, (), yt, "", "")
        c.text(x0, 78, ylab, 11.5, "start", INK2)
        for g, cat in enumerate(cats):
            cx = ax.x0 + ax.w / 2 * (g + 0.5)
            for j, name in enumerate(data):
                v = data[name][g]
                x = cx - 25 + j * 28
                yv = ax.Y(v)
                c.rect(x, yv, 22, ax.Y(0) - yv, cols[name], title=f"{cat}, {name}: {v}")
                c.text(x + 11, yv - (16 if abs(v - 0.15) < 0.03 else 5), str(v), 10, "middle", INK)
            c.text(cx, ax.y0 + ax.h + 17, cat, 10.5, "middle", INK2)
        if ylab.startswith("false"):
            yy = ax.Y(0.15)
            c.line(ax.x0, yy, ax.x0 + ax.w, yy, INK3, 1.5, dash="4 4")
            c.text(ax.x0 + ax.w, yy - 5, "kill threshold 0.15", 10.5, "end", INK2, italic=True)
    c.text(16, 408, "XPROTO-AICSI graded seed 20260823 (sealed, PASS); AICSI version 2 shakedown seed 0 (not sealed).",
           10.5, "start", INK3, italic=True)
    c.save(p)


def fig_22_6():
    p = reg(CH, "22.6",
            "The sensing exploration on real field data (UCI Air Quality, unsealed): the fraction of readings out "
            "of tolerance under a frozen calibration and under recalibration every 14 days, at the four tolerance "
            "multiples of the table in the text. The dashed lines are the two thresholds of the template the "
            "other cells passed: a naive rate of at least 0.25 and a witnessed rate of at most 0.10. At no "
            "tolerance is the frozen line above 0.25 while the refreshed line is below 0.10, so the clean "
            "template fails on this substrate.",
            "## What the sweep supports")
    tau = [0.75, 1.0, 1.5, 2.0]
    frozen = [0.357, 0.255, 0.159, 0.114]
    refreshed = [0.235, 0.162, 0.087, 0.050]
    assert not any(f >= 0.25 and r <= 0.10 for f, r in zip(frozen, refreshed))
    c = Canvas(760, 420, "Recalibration helps, and the clean template still fails at every tolerance")
    ax = Axes(c, 80, 66, 640, 280, (0.6, 2.15), (0, 0.4), tau, [0, 0.1, 0.2, 0.3, 0.4],
              "tolerance, as a multiple of the reference standard deviation in training", "fraction of readings out of tolerance")
    for ref, lab in ((0.25, "naive must reach 0.25"), (0.10, "witnessed must stay under 0.10")):
        yy = ax.Y(ref)
        c.line(ax.x0, yy, ax.x0 + ax.w, yy, INK3, 1.5, dash="4 4")
        if ref == 0.25:
            c.text(ax.x0 + ax.w, yy - 6, lab, 10.5, "end", INK2, italic=True)
        else:
            c.text(ax.x0 + 4, yy - 6, lab, 10.5, "start", INK2, italic=True)
    for vals, col, name, dx, dy in ((frozen, NAIVE, "frozen calibration", 22, -9), (refreshed, WIT, "refreshed every 14 days", 0, 19)):
        pts = [(ax.X(x), ax.Y(v)) for x, v in zip(tau, vals)]
        c.polyline(pts, col, 2, title=name)
        for (px, py), x, v in zip(pts, tau, vals):
            c.dot(px, py, col, 4.5, title=f"{name}, tolerance {x}: {v}")
            c.text(px + dx, py + dy, f"{v:.3f}", 10.5, "middle", INK)
    legend(c, 80, 50, [("frozen calibration (naive)", NAIVE), ("refreshed every 14 days", WIT)])
    c.text(16, 408, "Unsealed exploration; four pollutants pooled; the witness is the co-located reference analyser.",
           10.5, "start", INK3, italic=True)
    c.save(p)
