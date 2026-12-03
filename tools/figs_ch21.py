"""Figures for Chapter 21, "The Refresh Floor" (2026-12-03).

Every number drawn here is printed in the chapter, and every line is either a set of
printed points or a formula the chapter states. Figure 21.1 is a schematic and says so.
"""

import math

from figkit import BORDER, BOX, CRITICAL, GRID, INK, INK2, INK3, SERIES, SURFACE, Axes, Canvas, legend, reg

CH = "chapters/ch21_the_refresh_floor.md"
FDS = [10, 25, 50, 100, 200, 400]
TCOH = [42.3, 16.92, 8.46, 4.23, 2.12, 1.06]          # ms, the chapter's table (0.423 / f_D)
for _f, _t in zip(FDS, TCOH):
    assert abs(423.0 / _f - _t) < 0.006


def _vdash(c, x, y1, y2, color=INK3):
    c.line(x, y1, x, y2, color, 1.5, dash="4 4")


# ------------------------------------------------------------------ 21.1 schematic
def fig_21_1():
    p = reg(CH, "21.1",
            "A schematic of the refresh floor on the cellular link. Top: the loop. The channel quality report is "
            "the certificate, the choice of data rate is the action it licenses, and the acknowledgement that comes "
            "back for each block is the witness. Bottom: a time axis in transmission time intervals with a report "
            "every four intervals. Each report is held until the next one, so the age of the certificate in use runs "
            "0, 1, 2, 3 and starts again. The false-clear rate is the fraction of blocks the witness refuses, "
            "counted over all ages. The refresh floor is the largest report period for which that fraction stays at "
            "or below the consumer's target. The period of four is chosen for the drawing and is not a measurement.",
            "## Coherence time and Doppler frequency")
    c = Canvas(720, 420, "The certificate is held between reports, and the witness grades every use")
    # the loop
    y, h, w = 56, 50, 142
    xs = [24, 200, 376, 552]
    boxes = [("Channel", "gain changes with motion"),
             ("CQI report", "the certificate"),
             ("Data rate (MCS)", "the action it licenses"),
             ("Block sent", "one per interval (TTI)")]
    for x, (a, b) in zip(xs, boxes):
        c.box(x, y, w, h, a, b)
    for x in xs[:-1]:
        c.arrow(x + w + 4, y + h / 2, x + w + 30, y + h / 2)
    # witness return path
    wy = 150
    c.box(288, wy - 6, 150, 46, "HARQ ACK or NACK", "the witness", fill=SURFACE, stroke=SERIES[1])
    c.line(xs[3] + w / 2, y + h + 4, xs[3] + w / 2, wy + 17, INK2, 1.5)
    c.arrow(xs[3] + w / 2, wy + 17, 442, wy + 17)
    c.arrow(284, wy + 17, 150, wy + 17)
    c.text(140, wy + 14, "false-clear rate", 11.5, "end", INK, "600")
    c.text(140, wy + 29, "= NACKs / blocks", 11, "end", INK2)
    # the time axis
    x0, x1, ty = 60, 660, 300
    n = 12
    step = (x1 - x0) / n
    c.text(x0, ty - 78, "report every 4 intervals", 11.5, "start", INK2)
    c.line(x0, ty, x1, ty, INK3, 1.5)
    for i in range(n + 1):
        x = x0 + i * step
        c.line(x, ty - 4, x, ty + 4, INK3, 1.5)
    for k in range(3):
        xa = x0 + 4 * k * step
        c.add(f'<rect x="{xa + 2:.2f}" y="{ty - 44:.2f}" width="{4 * step - 4:.2f}" height="26" rx="5" '
              f'fill="{SERIES[0]}" fill-opacity="0.22" stroke="{SERIES[0]}" stroke-width="1.2"/>')
        c.text(xa + 2 * step, ty - 27, f"report {k + 1} held", 11, "middle", INK)
        c.dot(xa, ty - 58, SERIES[0], 4.5, title="report issued")
        c.line(xa, ty - 52, xa, ty - 44, SERIES[0], 1.5)
        for j in range(4):
            c.text(xa + (j + 0.5) * step, ty + 20, str(j), 11, "middle", INK2)
    c.text(x0 - 8, ty + 20, "age", 11, "end", INK2)
    c.text(x1 + 8, ty + 4, "time", 11, "start", INK2)
    c.text(x0, ty + 50, "A block is sent in every interval at the data rate cleared by the report in force.", 11.5,
           "start", INK2)
    c.text(x0, ty + 70, "Refresh floor: the largest report period whose false-clear rate is at or below the target.",
           11.5, "start", INK, "600")
    c.text(x0, ty + 96, "Schematic. The period of four is for the drawing only.", 10.5, "start", INK3, italic=True)
    c.save(p)


# ------------------------------------------------------------------ 21.2 the refuted fit
def fig_21_2():
    p1 = [0.1048, 0.1153, 0.1132, 0.107, 0.1108, 0.1133]      # BLER at period 1
    floors = [7.39, 2.77, 1.82, 1.41, 1.26, 1.22]             # recorded floors, TTI
    K = 0.177
    assert all(v > 0.10 for v in p1)
    kfit = sum(x * y for x, y in zip(TCOH, floors)) / sum(x * x for x in TCOH)
    assert abs(kfit - 0.1773) < 5e-4
    p = reg(CH, "21.2",
            "The refuted exploration, drawn from its kept record [refuted]. Left: the block error rate with a fresh "
            "report in every interval, at each Doppler frequency. Every bar is above the 0.10 budget the fit was "
            "claimed for, so the freshest certificate already missed the target; the floors were instead located at "
            "the 0.15 threshold drawn above it. Right: the six recorded floors against coherence time, with the "
            "fitted line of slope 0.177. One point at 42.3 ms sets the slope, and the five points at short coherence "
            "times sit above the line and barely move. The fit is shown as the record of a superseded exploration "
            "and supports no claim.",
            "## The sealed rerun at the 0.10 budget")
    c = Canvas(720, 400, "The first fit read its floors at 0.15 for a 0.10 claim")
    ax = Axes(c, 62, 70, 270, 250, (0, 6), (0, 0.18), (), [0, 0.05, 0.10, 0.15],
              "Doppler frequency, Hz", "block error rate at period 1")
    slot = ax.w / 6
    for i, (f, v) in enumerate(zip(FDS, p1)):
        x = ax.x0 + slot * (i + 0.5) - 11
        c.rect(x, ax.Y(v), 22, ax.Y(0) - ax.Y(v), SERIES[1], title=f"{f} Hz, BLER {v}")
        c.text(x + 11, ax.Y(v) - 6, f"{v:.3f}", 10, "middle", INK)
        c.text(ax.x0 + slot * (i + 0.5), ax.y0 + ax.h + 16, str(f), 11, "middle", INK2)
    for v, lab in ((0.10, "budget claimed, 0.10"), (0.15, "threshold used, 0.15")):
        c.line(ax.x0, ax.Y(v), ax.x0 + ax.w, ax.Y(v), INK3, 1.5, dash="4 4")
    c.text(ax.x0, 56, "Dashed: threshold used, 0.15 (upper); budget claimed, 0.10 (lower)", 10.5, "start", INK2, italic=True)
    bx = Axes(c, 420, 70, 262, 250, (0, 45), (0, 9), [0, 10, 20, 30, 40], [0, 2, 4, 6, 8],
              "coherence time, ms", "recorded floor, TTI")
    c.line(bx.X(0), bx.Y(0), bx.X(45), bx.Y(K * 45), INK3, 2, dash="6 4")
    c.text(bx.X(27), bx.Y(6.3), "fit: 0.177 x coherence time", 10.5, "end", INK2, italic=True)
    c.text(bx.X(27), bx.Y(6.3) + 14, "R² 0.915, refuted", 10.5, "end", INK2, italic=True)
    for f, x, yv in zip(FDS, TCOH, floors):
        c.dot(bx.X(x), bx.Y(yv), SERIES[1], 4.5, title=f"{f} Hz: coherence {x} ms, floor {yv} TTI")
    c.text(bx.X(42.3) - 8, bx.Y(7.39) - 9, "10 Hz: 7.39", 10.5, "end", INK)
    c.text(bx.X(16.92) - 8, bx.Y(2.77) - 9, "25 Hz: 2.77", 10.5, "end", INK)
    c.text(bx.X(13), bx.Y(1.0), "50 to 400 Hz:", 10.5, "start", INK)
    c.text(bx.X(13), bx.Y(1.0) + 14, "1.82, 1.41, 1.26, 1.22", 10.5, "start", INK)
    c.save(p)


# ------------------------------------------------------------------ 21.3 sealed BLER curves
PERIODS = [1, 2, 3, 4, 6, 8, 12, 16, 24, 32]
ROWS_827 = {
    10: [0.0766, 0.0744, 0.0808, 0.087, 0.1024, 0.1219, 0.1552, 0.181, 0.2253, 0.2687],
    25: [0.0783, 0.0891, 0.1074, 0.1257, 0.1715, 0.1996, 0.2393, 0.2702, 0.2846, 0.3169],
    50: [0.075, 0.1142, 0.1518, 0.1777, 0.2366, 0.2582, 0.2931, 0.2888, 0.3066, 0.3112],
    100: [0.0725, 0.1563, 0.2127, 0.2467, 0.2731, 0.2959, 0.3058, 0.3221, 0.3268, 0.3359],
    200: [0.0757, 0.201, 0.2433, 0.2732, 0.2998, 0.3172, 0.3205, 0.3222, 0.3372, 0.3262],
    400: [0.0724, 0.2094, 0.2554, 0.279, 0.2985, 0.3133, 0.3324, 0.31, 0.3397, 0.3132],
}
FLOORS = {20260827: [4, 2, 1, 1, 1, 1], 20260828: [6, 2, 1, 1, 1, 1], 20260829: [4, 3, 1, 1, 1, 1]}


def fig_21_3():
    for f, want in zip(FDS, FLOORS[20260827]):
        assert max(t for t, b in zip(PERIODS, ROWS_827[f]) if b <= 0.10) == want
    p = reg(CH, "21.3",
            "The sealed rerun XPROTO-CSI-SWEEP2 (sealed 2026-08-27, graded PASS), seed 20260827, a Sionna simulation "
            "[demonstrated]. Each line is one Doppler frequency: the false-clear rate, which here equals the block "
            "error rate, against the report period on a logarithmic axis. The dashed line is the 0.10 budget. At a "
            "period of one interval all six lines sit below the budget, because the fresh baseline was calibrated to "
            "do so. The refresh floor at each Doppler frequency is the last point at or below the dashed line: "
            "period 4 at 10 Hz, period 2 at 25 Hz, period 1 at 50 Hz and above.",
            "## The horizon by Doppler frequency")
    c = Canvas(720, 420, "At the 0.10 budget the certificate survives a few intervals, or none")
    ax = Axes(c, 70, 66, 600, 270, (0.9, 36), (0, 0.36), (), [0, 0.1, 0.2, 0.3],
              "report period, TTI (1 ms each)", "false-clear rate (block error rate)", xlog=True)
    for t in PERIODS:
        c.text(ax.X(t), ax.y0 + ax.h + 16, str(t), 11, "middle", INK2)
    c.line(ax.x0, ax.Y(0.10), ax.x0 + ax.w, ax.Y(0.10), INK, 1.5, dash="5 4")
    c.text(ax.x0 + ax.w, ax.Y(0.10) + 15, "budget 0.10", 10.5, "end", INK, italic=True)
    for j, f in enumerate(FDS):
        col = SERIES[j]
        pts = [(ax.X(t), ax.Y(b)) for t, b in zip(PERIODS, ROWS_827[f])]
        c.polyline(pts, col, 2, title=f"{f} Hz")
        for (px, py), t, b in zip(pts, PERIODS, ROWS_827[f]):
            c.dot(px, py, col, 3.5, title=f"{f} Hz, period {t}, BLER {b}")
    legend(c, 70, 50, [(f"{f} Hz", SERIES[j]) for j, f in enumerate(FDS)])
    # floor annotations
    c.text(ax.X(4), ax.Y(0.05), "10 Hz floor: 4", 10.5, "middle", INK)
    c.text(ax.X(2), ax.Y(0.05), "25 Hz floor: 2", 10.5, "middle", INK)
    c.text(ax.X(1) - 4, ax.Y(0.022), "50 Hz and above, floor: 1", 10.5, "start", INK)
    c.save(p)


# ------------------------------------------------------------------ 21.4 floors against Doppler
def fig_21_4():
    p = reg(CH, "21.4",
            "The refresh floor at the 0.10 budget against Doppler frequency, on logarithmic axes (XPROTO-CSI-SWEEP2, "
            "three graded seeds, a Sionna simulation [demonstrated]). The dots are the sealed floors, one per seed, "
            "in transmission time intervals of 1 ms. The upper line is the coherence time from Clarke's rule, 0.423 "
            "divided by the Doppler frequency. The lower line is the refuted fit, 0.177 times the coherence time "
            "[refuted]. The floors sit below that line at 10 Hz and are pinned at one interval, the shortest period "
            "the simulation has, from 50 Hz upward, while both lines keep falling. The floor does not follow a fixed "
            "fraction of the coherence time.",
            "## The floor depends on the consumer's target")
    c = Canvas(720, 420, "The sealed floor does not track the coherence time")
    ax = Axes(c, 70, 66, 560, 280, (8, 500), (0.1, 60), (), [0.1, 1, 10],
              "Doppler frequency, Hz", "milliseconds (1 TTI = 1 ms)", xlog=True, ylog=True)
    for f in FDS:
        c.text(ax.X(f), ax.y0 + ax.h + 16, str(f), 11, "middle", INK2)
    tc = [(ax.X(f), ax.Y(423.0 / f)) for f in (8, 500)]
    c.line(tc[0][0], tc[0][1], tc[1][0], tc[1][1], INK2, 2)
    kf = [(ax.X(f), ax.Y(0.177 * 423.0 / f)) for f in (8, 500)]
    c.line(kf[0][0], kf[0][1], kf[1][0], kf[1][1], INK3, 2, dash="6 4")
    c.text(ax.X(60), ax.Y(423.0 / 60) - 12, "coherence time, 0.423 / Doppler", 11, "start", INK2)
    c.text(ax.X(70), ax.Y(0.5), "refuted fit, 0.177 x coherence time", 11, "end", INK3, italic=True)
    c.line(ax.x0, ax.Y(1), ax.x0 + ax.w, ax.Y(1), GRID, 1)
    seeds = list(FLOORS)
    jit = [0.90, 1.0, 1.11]
    for j, sd in enumerate(seeds):
        for f, v in zip(FDS, FLOORS[sd]):
            c.dot(ax.X(f * jit[j]), ax.Y(v), SERIES[j], 4.5, title=f"seed {sd}, {f} Hz, floor {v} TTI")
    c.text(ax.X(10), ax.Y(4) + 24, "4, 6, 4", 11, "middle", INK)
    c.text(ax.X(25), ax.Y(3) - 16, "2, 2, 3", 11, "middle", INK)
    c.text(ax.X(96), ax.Y(1) - 13, "1 TTI, every seed", 11, "start", INK)
    legend(c, 70, 50, [(f"seed {sd}", SERIES[j]) for j, sd in enumerate(seeds)])
    c.save(p)


# ------------------------------------------------------------------ 21.5 prediction
LOOK = [1, 2, 3, 4, 5, 6, 8, 10, 20, 40, 60]
PRED = {
    50: ([1.728, 3.104, 4.172, 4.963, 5.521, 5.867, 6.028, 5.784, 5.930, 5.897, 5.965],
         [1.271, 2.474, 3.308, 3.805, 4.054, 4.156, 4.188, 4.193, 4.224, 4.223, 4.235], 8.46),
    200: ([5.125, 6.170, 5.778, 6.121, 6.136, 6.046, 6.027, 6.113, 6.183, 6.128, 6.165],
          [4.083, 4.336, 4.337, 4.367, 4.367, 4.365, 4.368, 4.368, 4.369, 4.372, 4.369], 2.12),
}


def fig_21_5():
    for f, (hold, pred, _) in PRED.items():
        assert abs(hold[-1] / pred[-1] - 1.41) < 0.005
    p = reg(CH, "21.5",
            "The error of two estimators of the signal-to-noise ratio against lookahead, at Doppler frequencies of "
            "50 Hz and 200 Hz, from an unsealed single-seed Sionna simulation [exploratory]. The upper series holds "
            "the last report; the lower series is an 8-tap Wiener predictor. The vertical dashed line is the "
            "coherence time, 8.46 ms and 2.12 ms. Both errors rise and flatten by about one coherence time, and the "
            "gap that remains is a ratio of 1.41, which is what guessing the mean gains over holding a stale sample. "
            "Past the coherence time neither estimator is tracking the channel.",
            "## When refreshing cannot work")
    c = Canvas(720, 420, "Prediction saturates within about one coherence time")
    for k, f in enumerate((50, 200)):
        hold, pred, tcoh = PRED[f]
        ax = Axes(c, 66 + 340 * k, 84, 280, 250, (0.9, 66), (0, 7), (), [0, 2, 4, 6],
                  "lookahead, ms", "mean absolute error, dB" if k == 0 else "", xlog=True)
        for t in (1, 2, 5, 10, 20, 60):
            c.text(ax.X(t), ax.y0 + ax.h + 16, str(t), 11, "middle", INK2)
        c.text(ax.x0, ax.y0 - 10, f"Doppler {f} Hz", 12, "start", INK, "600")
        _vdash(c, ax.X(tcoh), ax.y0, ax.y0 + ax.h)
        c.text(ax.X(tcoh) + 5, ax.y0 + ax.h - 8, f"coherence time {tcoh} ms", 10.5, "start", INK2, italic=True)
        for series, col, name in ((hold, SERIES[1], "hold"), (pred, SERIES[0], "predict")):
            pts = [(ax.X(t), ax.Y(v)) for t, v in zip(LOOK, series)]
            c.polyline(pts, col, 2, title=name)
            for (px, py), t, v in zip(pts, LOOK, series):
                c.dot(px, py, col, 3.5, title=f"{f} Hz, {name}, {t} ms: {v} dB")
        c.text(ax.X(60), ax.Y(hold[-1]) - 10, f"{hold[-1]:.3f}", 10.5, "end", INK)
        c.text(ax.X(60), ax.Y(pred[-1]) + 18, f"{pred[-1]:.3f}", 10.5, "end", INK)
    legend(c, 66, 50, [("Wiener predictor, 8 taps", SERIES[0]), ("hold the last report", SERIES[1])])
    c.save(p)


# ------------------------------------------------------------------ 21.6 stale on arrival
def fig_21_6():
    rows = [("terrestrial pedestrian", 42.3, 1, 0.02), ("terrestrial vehicular", 2.115, 1, 0.47),
            ("high-speed rail", 0.423, 2, 4.73), ("low Earth orbit, on-board", 0.423, 7, 16.55),
            ("low Earth orbit, via gateway", 0.423, 30, 70.92), ("medium Earth orbit", 1.41, 100, 70.92),
            ("geostationary", 5.287, 270, 51.06)]
    for name, tc, rtt, ratio in rows:
        assert abs(rtt / tc - ratio) < 0.02 * max(ratio, 1), name
        assert (rtt < tc) == (ratio < 1)
    p = reg(CH, "21.6",
            "Seven link scenarios placed by coherence time and feedback round-trip time, on logarithmic axes, from "
            "an unsealed analytical exploration whose Doppler frequencies and round-trip times are assumed inputs "
            "[exploratory]. The diagonal is the source's viability condition, round-trip time equal to coherence "
            "time. Below it the loop closes within a coherence time. Above it the report is stale on arrival: the "
            "channel has decorrelated before the decision that uses the report is sent, so no report period helps. "
            "The two terrestrial mobile cases fall below the line; high-speed rail and all four satellite cases fall "
            "above it.",
            "## What the floor hands to the governor")
    c = Canvas(720, 440, "When the round trip exceeds the coherence time, no report period helps")
    ax = Axes(c, 76, 56, 580, 300, (0.2, 200), (0.4, 600), [1, 10, 100], [1, 10, 100],
              "coherence time, ms", "feedback round-trip time, ms", xlog=True, ylog=True)
    c.line(ax.X(0.4), ax.Y(0.4), ax.X(200), ax.Y(200), INK3, 1.5, dash="5 4")
    c.text(ax.X(60), ax.Y(60) - 28, "round trip =", 10.5, "end", INK2, italic=True)
    c.text(ax.X(60), ax.Y(60) - 14, "coherence time", 10.5, "end", INK2, italic=True)
    c.text(ax.X(3.2), ax.Y(380), "stale on arrival", 13, "start", INK, "600")
    c.text(ax.X(30), ax.Y(0.62), "loop closes within a coherence time", 12, "middle", INK, "600")
    for name, tc, rtt, ratio in rows:
        col = SERIES[0] if rtt < tc else CRITICAL
        c.dot(ax.X(tc), ax.Y(rtt), col, 5, title=f"{name}: coherence {tc} ms, round trip {rtt} ms, ratio {ratio}")
        if name == "terrestrial pedestrian":
            c.text(ax.X(tc), ax.Y(rtt) - 12, f"{name}, 0.02", 11, "middle", INK2)
        else:
            c.text(ax.X(tc) + 11, ax.Y(rtt) + 4, f"{name}, {ratio}", 11, "start", INK2)
    legend(c, 76, 44, [("round trip below coherence time", SERIES[0]), ("round trip above coherence time", CRITICAL)])
    c.text(76, 428, "Each label: scenario, then round-trip time divided by coherence time.", 10.5, "start", INK3, italic=True)
    c.save(p)
