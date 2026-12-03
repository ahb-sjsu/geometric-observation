"""Figures for Chapter 20, "The False-Clear Rate" (2026-12-03).

Every number drawn here is printed in the chapter text, in the table or sentence the comment
beside it names, and the caption carries the class the chapter gives it. Figure 20.1 is a
schematic and says so. No curve is drawn that is not a set of printed points.
"""

from figkit import BORDER, BOX, CRITICAL, GRID, INK, INK2, INK3, SERIES, SURFACE, Axes, Canvas, legend, reg

CH = "chapters/ch20_the_false_clear_rate.md"


def _vdash(c, x, y1, y2, color=INK3):
    c.line(x, y1, x, y2, color, 1.5, dash="4 4")


# ------------------------------------------------------------------ 20.1 (schematic)
def fig_20_1():
    p = reg(CH, "20.1",
            "A schematic of why the false-clear rate is reported per pair. One ZooKeeper follower applies the "
            "leader's writes after a delay. A reader of frequently written data nodes almost always finds that the "
            "leader holds a newer version, and a reader of rarely written data nodes almost never does. The "
            "certificate, the replica and the instant are the same for both readers, and the witness returns a "
            "different rate for each. The spacing of the write marks is illustrative and is not drawn to the scale "
            "of the experiment.",
            "## Sixty seconds of silence on the Internet")
    c = Canvas(720, 400, "One follower and one lag give two readers two false-clear rates")
    xa, xb = 150, 640          # the leader's log, oldest to newest
    xapplied = 520             # the follower has applied writes up to here
    hot_y, cold_y = 112, 152
    # the part of the log the follower has not applied yet
    c.add(f'<rect x="{xapplied}" y="88" width="{xb - xapplied}" height="84" rx="4" fill="{CRITICAL}" fill-opacity="0.16"/>')
    for y, lab in ((hot_y, "hot data nodes"), (cold_y, "cold data nodes")):
        c.line(xa, y, xb, y, GRID, 1.5)
        c.text(xa - 12, y + 4, lab, 11.5, "end", INK2)
    x = xa + 8
    while x < xb - 2:          # frequent writes
        c.line(x, hot_y - 9, x, hot_y + 9, SERIES[1], 2)
        x += 12
    for x in (236, 438):       # rare writes
        c.line(x, cold_y - 9, x, cold_y + 9, SERIES[2], 2.5)
    _vdash(c, xapplied, 80, 180, INK2)
    _vdash(c, xb, 80, 180, INK2)
    c.text(xapplied - 6, 76, "applied by the follower up to here", 10.5, "end", INK2)
    c.text(xb, 76, "now", 10.5, "middle", INK2)
    c.line(xapplied, 196, xb, 196, INK2, 1.5)
    c.line(xapplied, 190, xapplied, 202, INK2, 1.5)
    c.line(xb, 190, xb, 202, INK2, 1.5)
    c.text((xapplied + xb) / 2, 214, "lag: not yet applied", 10.5, "middle", INK2)
    c.text(xa, 196, "the leader's committed writes, oldest at the left", 10.5, "start", INK3, italic=True)
    # the two readers
    c.box(60, 240, 290, 54, "reader of the hot nodes", "a write lies in the lag: the local read is stale")
    c.box(390, 240, 290, 54, "reader of the cold nodes", "no write lies in the lag: the local read is fresh")
    c.add(f'<rect x="72" y="250" width="10" height="10" rx="2" fill="{SERIES[1]}"/>')
    c.add(f'<rect x="402" y="250" width="10" height="10" rx="2" fill="{SERIES[2]}"/>')
    # the witness grades both
    c.box(205, 328, 330, 44, "witness: the zxid of each node, leader against follower")
    c.arrow(290, 328, 215, 297, INK2, 1.5)
    c.arrow(450, 328, 525, 297, INK2, 1.5)
    c.text(20, 392, "schematic; write spacing is not to scale", 10.5, "start", INK3, italic=True)
    c.save(p)


# ------------------------------------------------------------------ 20.2
def fig_20_2():
    # First table of the section "Sixty seconds of silence on the Internet".
    v0 = [(30, 0.520), (60, 0.351), (120, 0.203), (180, 0.136), (300, 0.077)]
    v2 = [0.3345, 0.3380, 0.2664, 0.3591, 0.3932]
    v3 = [0.3750, 0.3722, 0.4222, 0.4214]
    bar = 0.10
    assert min(v2 + v3 + [0.351]) > bar and v0[-1][1] < bar
    assert (min(v2 + v3), max(v2 + v3)) == (0.2664, 0.4222)
    p = reg(CH, "20.2",
            "The false-clear rate of the BGP quiescence certificate on the public Internet, as a function of the "
            "silence threshold X [replicated at 60 seconds]. The line is the sealed D8-V0 audit of 2026-08-12. The "
            "separate points at 60 seconds are the nine further days graded under D8-V2 and D8-V3. The dashed line "
            "is the registered bar of 0.10. Every day is above the bar at 60 seconds, and the 300-second point of "
            "D8-V0 is below it.",
            "## The same audit in the laboratory")
    c = Canvas(720, 400, "Sixty seconds of silence is wrong about one time in three, on every graded day")
    ylim = (0, 0.6)
    yt = [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6]
    ax = Axes(c, 70, 60, 370, 260, (0, 320), ylim, [30, 60, 120, 180, 300], yt,
              "silence threshold X (seconds), D8-V0", "false-clear rate")
    c.line(ax.x0, ax.Y(bar), ax.x0 + ax.w, ax.Y(bar), INK3, 1.5, dash="4 4")
    c.text(ax.x0 + 6, ax.Y(bar) + 15, "registered bar 0.10", 10.5, "start", INK2, italic=True)
    pts = [(ax.X(x), ax.Y(y)) for x, y in v0]
    c.polyline(pts, SERIES[0], 2, title="D8-V0, 2026-08-12")
    for (px, py), (x, y) in zip(pts, v0):
        c.dot(px, py, SERIES[0], 4.5, title=f"D8-V0, {x} s: {y}")
        c.text(px + (0 if x == 300 else 9), py + (20 if x == 300 else -8), f"{y:.3f}", 10.5,
               "middle" if x == 300 else "start", INK)
    # right panel: the rate at 60 seconds, one point per graded day, same vertical scale
    bx = Axes(c, 500, 60, 190, 260, (0, 3), ylim, [], [], "rate at 60 seconds, by registration", "")
    for v in yt:
        c.line(bx.x0, bx.Y(v), bx.x0 + bx.w, bx.Y(v), GRID, 1)
    c.line(bx.x0, bx.Y(bar), bx.x0 + bx.w, bx.Y(bar), INK3, 1.5, dash="4 4")
    groups = (("D8-V0", [0.351], SERIES[0]), ("D8-V2", v2, SERIES[1]), ("D8-V3", v3, SERIES[2]))
    for i, (name, vals, col) in enumerate(groups):
        gx = bx.X(i + 0.5)
        for j, v in enumerate(sorted(vals)):
            # points that would overlap are stepped sideways; the vertical position is the value
            dx = (j % 2) * 12 - 6 if len(vals) > 1 else 0
            c.dot(gx + dx, bx.Y(v), col, 4.5, title=f"{name}: {v}")
        c.text(gx, bx.y0 + bx.h + 16, name, 11, "middle", INK2)
        n = len(vals)
        c.text(gx, bx.Y(max(vals)) - 14, f"{n} day" + ("s" if n > 1 else ""), 10.5, "middle", INK)
    c.text(20, 392, "ten graded days in all: 0.2664 to 0.4222 at 60 seconds", 10.5, "start", INK3, italic=True)
    c.save(p)


# ------------------------------------------------------------------ 20.3
def fig_20_3():
    # Table of the section "The same audit in the laboratory".
    mult = [1, 2, 4, 6, 10]
    series = [
        ("Internet BGP", [0.5195, 0.3513, 0.2032, 0.1358, 0.0772]),
        ("IS-IS, laboratory", [0.184, 0.184, 0.184, 0.133, 0.000]),
        ("OSPF, laboratory", [0.302, 0.083, 0.000, 0.000, 0.000]),
        ("BGP, laboratory", [0.1520, 0.0063, 0.0000, 0.0000, 0.0000]),
    ]
    lab_bgp = series[3][1]
    for k in range(1, 5):   # the caption's statement: laboratory BGP is lowest from 2B upward
        assert all(lab_bgp[k] <= s[1][k] for s in series)
    p = reg(CH, "20.3",
            "The same audit at matched multiples of each protocol's batching constant B, for the Internet BGP audit "
            "and three laboratory audits on FRRouting. IS-IS passed its sealed bar [demonstrated]; the OSPF "
            "invariance bar and the laboratory BGP ordering bar failed [refuted]. Laboratory BGP is the lowest curve "
            "from 2B upward, so the order of the curves does not follow the order of protocol opacity.",
            "## The witness is part of the pair")
    c = Canvas(720, 400, "On one laboratory ring, BGP has the lowest false-clear rate of the three protocols")
    ax = Axes(c, 70, 70, 610, 250, (0, 5), (0, 0.6), [], [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6],
              "silence threshold X as a multiple of the batching constant B", "false-clear rate")
    xs = [ax.X(i + 0.5) for i in range(5)]
    for x, m in zip(xs, mult):
        c.text(x, ax.y0 + ax.h + 16, f"{m}B", 11, "middle", INK2)
    for j, (name, ys) in enumerate(series):
        pts = [(x, ax.Y(y)) for x, y in zip(xs, ys)]
        c.polyline(pts, SERIES[j], 2, title=name)
        for (px, py), m, y in zip(pts, mult, ys):
            c.dot(px, py, SERIES[j], 4.5, title=f"{name}, {m}B: {y}")
    # values at 2B, the multiple every bar was written at
    x2 = xs[1]
    for (name, ys), lab in zip(series, ("0.3513", "0.184", "0.083", "0.0063")):
        c.text(x2 + 10, ax.Y(ys[1]) - 5, lab, 10.5, "start", INK)
    legend(c, 70, 52, [(nm, SERIES[j]) for j, (nm, _) in enumerate(series)])
    c.text(20, 392, "B = 30 s for BGP, 5 s for IS-IS and OSPF; values at 2B are labelled", 10.5, "start", INK3,
           italic=True)
    c.save(p)


# ------------------------------------------------------------------ 20.4
def fig_20_4():
    # Table of the section "One follower, two readers".
    seeds = ["20260824", "20260825", "20260826"]
    hot = [0.9928, 0.9967, 0.9973]
    cold = [0.0114, 0.0123, 0.0111]
    sync = [0.0, 0.0, 0.0]
    target = 0.10
    assert min(hot) > target and max(cold) <= target and max(sync) <= target
    assert [round(h / k) for h, k in zip(hot, cold)] == [87, 81, 90]
    p = reg(CH, "20.4",
            "Stale-read rates on one ZooKeeper follower for the three graded seeds of XPROTO-ZK [demonstrated]. "
            "Each group is one seed: the hot-footprint reader, the cold-footprint reader, and the reader that calls "
            "sync() first. The dashed line is the 0.10 target. The hot reader's certificate is vacuous and the cold "
            "reader's is not, on the same follower in the same run.",
            "## The aggregate monitor and the footprint certificate")
    c = Canvas(720, 400, "The same follower is 99% stale for one reader and 1% stale for another")
    ax = Axes(c, 70, 76, 610, 244, (0, 3), (0, 1.1), [], [0, 0.25, 0.5, 0.75, 1.0], "graded seed",
              "stale-read rate")
    names = ("hot reader", "cold reader", "after sync()")
    bw, gap = 24, 30
    for i, seed in enumerate(seeds):
        cx = ax.X(i + 0.5)
        total = 3 * bw + 2 * gap
        for j, vals in enumerate((hot, cold, sync)):
            v = vals[i]
            x = cx - total / 2 + j * (bw + gap)
            y = ax.Y(v)
            c.rect(x, y, bw, ax.Y(0) - y, SERIES[j], title=f"seed {seed}, {names[j]}: {v}")
            c.text(x + bw / 2, y - 6, f"{v:.4f}" if v else "0.0", 10.5, "middle", INK)
        c.text(cx, ax.y0 + ax.h + 16, seed, 11, "middle", INK2)
    c.line(ax.x0, ax.Y(target), ax.x0 + ax.w, ax.Y(target), INK3, 1.5, dash="4 4")
    c.text(ax.x0 + ax.w, ax.Y(target) - 5, "target 0.10", 10.5, "end", INK2, italic=True)
    legend(c, 70, 54, [(nm, SERIES[j]) for j, nm in enumerate(names)])
    c.text(20, 392, "ratio of hot to cold: 87, 81 and 90", 10.5, "start", INK3, italic=True)
    c.save(p)


# ------------------------------------------------------------------ 20.5
def fig_20_5():
    # Table of the section "The aggregate monitor and the footprint certificate" (seed 20260820).
    T = ["0.1", "0.5", "1", "2", "5"]
    series = [
        ("false clear, A", [0.0, 0.0, 0.0, 0.5, 0.515]),
        ("false alarm, A", [0.485, 0.485, 0.485, 0.3817, 0.2017]),
        ("false clear, B", [0.0, 0.0, 0.0, 0.055, 0.0583]),
        ("false alarm, B", [0.9017, 0.9017, 0.9017, 0.3533, 0.1617]),
    ]
    worst = [max(s[1][k] for s in series) for k in range(5)]
    assert worst == [0.9017, 0.9017, 0.9017, 0.5, 0.515] and min(worst) == 0.5 and min(worst) >= 0.25
    p = reg(CH, "20.5",
            "The naive lag monitor of XPROTO-PG, seed 20260820, across its five thresholds [demonstrated]. The four "
            "lines are the joint false-clear and false-alarm fractions for consumer A (bursty footprint) and consumer "
            "B (sparse footprint). Below the one-second apply delay the monitor clears nothing and every fresh sample "
            "is a false alarm. Above it, half of all samples are false clears for A. No threshold brings all four "
            "lines below 0.25.",
            "## The cost has two sides")
    c = Canvas(720, 400, "No lag threshold serves both consumers of one replica")
    ax = Axes(c, 70, 76, 610, 244, (0, 5), (0, 1.0), [], [0, 0.25, 0.5, 0.75, 1.0],
              "lag threshold T of the monitor (seconds)", "fraction of all samples")
    xs = [ax.X(i + 0.5) for i in range(5)]
    for x, t in zip(xs, T):
        c.text(x, ax.y0 + ax.h + 16, t, 11, "middle", INK2)
    c.line(ax.x0, ax.Y(0.25), ax.x0 + ax.w, ax.Y(0.25), INK3, 1.5, dash="4 4")
    xd = (xs[2] + xs[3]) / 2
    _vdash(c, xd, ax.y0, ax.y0 + ax.h)
    c.text(xd + 6, ax.y0 + 12, "the monitor starts to clear", 10.5, "start", INK2, italic=True)
    c.text(xd - 6, ax.y0 + 12, "clears nothing", 10.5, "end", INK2, italic=True)
    for j, (name, ys) in enumerate(series):
        pts = [(x, ax.Y(y)) for x, y in zip(xs, ys)]
        c.polyline(pts, SERIES[j], 2, title=name)
        for (px, py), t, y in zip(pts, T, ys):
            c.dot(px, py, SERIES[j], 4.5, title=f"{name}, T = {t} s: {y}")
    # direct labels at the two ends
    c.text(xs[0] - 10, ax.Y(0.9017) - 9, "0.9017", 10.5, "start", INK)
    c.text(xs[0] - 10, ax.Y(0.485) - 9, "0.485", 10.5, "start", INK)
    for y, dy in ((0.515, -5), (0.2017, 4), (0.1617, 14), (0.0583, 16)):
        c.text(xs[4] + 9, ax.Y(y) + dy, f"{y:g}", 10.5, "start", INK)
    legend(c, 70, 54, [(nm, SERIES[j]) for j, (nm, _) in enumerate(series)])
    c.text(20, 392, "apply delay of the replica: 1 s; the best worst-case error over thresholds is 0.5",
           10.5, "start", INK3, italic=True)
    c.save(p)


# ------------------------------------------------------------------ 20.6
def fig_20_6():
    # Table of the section "The cost has two sides".
    tau = [0, 50, 100, 150, 200, 250, 300, 450]
    rho = [1.0, 1.0, 0.675, 0.45, 0.1125, 0.025, 0.0, 0.0]
    fcw = [0.0] * 8
    naive = 0.9891
    assert all(a >= b for a, b in zip(rho[:-1], rho[1:]))
    assert [round(80 * (1 - r)) for r in rho[2:]] == [26, 44, 71, 78, 80, 80]
    p = reg(CH, "20.6",
            "The read_fresh sweep on the ZooKeeper laboratory [exploratory, 80 reads per point]. The horizontal axis "
            "is the reader's declared tolerance τ. The line is the fraction of reads that needed a sync() call. The "
            "false-clear rate against the declared watermark was 0 at every point. The two labelled reference values "
            "are the naive local read (no sync, 0.9891 stale against the latest version) and sync() on every read "
            "(cost 1, no stale reads).",
            "## Boundary")
    c = Canvas(720, 400, "A declared tolerance buys back the refreshes, with no false clear at any point")
    ax = Axes(c, 70, 76, 400, 244, (-20, 470), (0, 1.1), tau, [0, 0.25, 0.5, 0.75, 1.0],
              "reader's declared tolerance τ (milliseconds)", "fraction of reads")
    _vdash(c, ax.X(200), ax.y0, ax.y0 + ax.h)
    c.text(ax.X(200) + 6, ax.y0 + 12, "follower lag, about 200 ms", 10.5, "start", INK2, italic=True)
    pts = [(ax.X(t), ax.Y(r)) for t, r in zip(tau, rho)]
    c.polyline(pts, SERIES[0], 2, title="sync() calls per read")
    for (px, py), t, r in zip(pts, tau, rho):
        c.dot(px, py, SERIES[0], 4.5, title=f"τ = {t} ms: sync rate {r}")
    for t, r, dx, dy, anc in ((100, 0.675, 10, 2, "start"), (150, 0.45, 10, 2, "start"),
                              (200, 0.1125, 10, -6, "start"), (250, 0.025, 4, -10, "start")):
        c.text(ax.X(t) + dx, ax.Y(r) + dy, f"{r:g}", 10.5, anc, INK)
    for t, v in zip(tau, fcw):
        c.add(f'<rect x="{ax.X(t) - 3.5:.2f}" y="{ax.Y(v) - 3.5:.2f}" width="7" height="7" fill="{SERIES[1]}">'
              f'<title>τ = {t} ms: false clears against W {v}</title></rect>')
    legend(c, 70, 54, [("sync() calls per read", SERIES[0]), ("false clears against the watermark (all 0)", SERIES[1])])
    # the two reference policies, which have no tolerance
    c.text(500, 92, "reference policies", 11.5, "start", INK2)
    for y, head, l1, l2 in ((104, "naive local read", "no sync() calls", f"stale {naive} against latest"),
                            (206, "sync() on every read", "one sync() call per read", "stale 0.0")):
        c.add(f'<rect x="500" y="{y}" width="200" height="86" rx="6" fill="{BOX}" stroke="{BORDER}" stroke-width="1"/>')
        c.text(600, y + 26, head, 12, "middle", INK, "600")
        c.text(600, y + 48, l1, 10.5, "middle", INK2)
        c.text(600, y + 66, l2, 10.5, "middle", INK2)
    c.text(20, 392, "single unsealed run, 2026-08-23",
           10.5, "start", INK3, italic=True)
    c.save(p)
