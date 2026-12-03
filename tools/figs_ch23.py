"""Figures for Chapter 23, "The Governor" (2026-12-03).

Every number drawn here is printed in the chapter text, and each data figure asserts that the
values it computes agree with the printed ones. Figures 23.1 and 23.6 are schematics of
structure the text describes and say so in their captions.
"""

from figkit import BORDER, BOX, CRITICAL, GRID, INK, INK2, INK3, SERIES, SURFACE, Axes, Canvas, legend, reg

CH = "chapters/ch23_the_governor.md"


def _dashed_v(c, x, y1, y2, color=INK3):
    c.line(x, y1, x, y2, color, 1.5, dash="4 4")


# ------------------------------------------------------------------ 23.1 the loop
def fig_23_1():
    p = reg(CH, "23.1",
            "A schematic of the governor loop as the reference code implements it, with the function that carries "
            "each step. Top: observe, measure, govern, certify, repeated. Below: the three branches of "
            "RanGovernor.govern. If the estimated false-clear rate is at or under the consumer's target, the "
            "certificate is certified for that consumer. If it is over the target and the report period is above the "
            "estimated floor, the period is shrunk to the floor. If it is over the target and the period is already "
            "at or under the floor, the mechanism is changed. The diagram shows structure only and carries no "
            "measurement.",
            "## Measure: the estimators the code uses")
    c = Canvas(720, 452, "The governor: a loop that estimates FC and three branches that act on it")
    steps = [("observe", "RanGovernor.observe"), ("measure", "FalseClearMeter.rate"),
             ("govern", "RanGovernor.govern"), ("certify", "GovernanceDecision")]
    xs = [28, 202, 376, 550]
    for x, (lab, sub) in zip(xs, steps):
        c.box(x, 82, 142, 54, lab, sub, stroke=SERIES[0] if lab == "govern" else BORDER)
    for x in xs[:-1]:
        c.arrow(x + 142, 109, x + 172, 109, INK2, 1.5)
    c.line(621, 82, 621, 58, INK3, 1.5)
    c.line(621, 58, 99, 58, INK3, 1.5)
    c.arrow(99, 58, 99, 80, INK3, 1.5)
    c.text(360, 52, "the loop repeats for each pair of certificate type and consumer", 10.5, "middle", INK3, italic=True)

    c.arrow(447, 136, 447, 176, SERIES[0], 1.5)
    c.text(457, 162, "branches of govern", 10.5, "start", INK3, italic=True)
    rows = [
        ("FC estimate at or under target", "(23.3): not vacuous", "ok", "certified for this consumer", SERIES[0]),
        ("FC over target, period above floor", "(23.7), first branch", "refresh_faster",
         "period := max(round(floor), 1)", SERIES[1]),
        ("FC over target, period at or under floor", "(23.7), second branch", "add_diversity / route_elsewhere",
         "a name is returned; nothing is actuated", SERIES[3]),
    ]
    for i, (cond, csub, act, asub, col) in enumerate(rows):
        y = 182 + 80 * i
        c.box(40, y, 290, 56, cond, csub)
        c.arrow(330, y + 28, 384, y + 28, INK2, 1.5)
        c.box(388, y, 292, 56, act, asub, stroke=col)
    c.text(16, 440, "schematic of the reference code's structure", 10.5, "start", INK3, italic=True)
    c.save(p)


# ------------------------------------------------------------------ 23.2 the ladder, worked
def fig_23_2():
    p = reg(CH, "23.2",
            "The worked example of the escalation ladder, drawn from the numbers in the text (inputs chosen for the "
            "example, traced by hand through RanGovernor.govern; not a measurement). The horizontal axis is the "
            "report period in slots on a logarithmic scale, and the dashed line is the heuristic floor of 1.77 "
            "slots. The upper row is the ultra-reliable consumer (target 0.01), for which the estimated false-clear "
            "rate 0.05 is vacuous: at 20 slots the code recommends 2 slots, at 2 slots it recommends 2 slots again, "
            "and at 1 slot it changes the mechanism. The lower row is the broadband consumer (target 0.10), for "
            "which the same rate is certified at every period.",
            "## Certify: per consumer, with a bound")
    fc = 25 / 500
    floor = 0.177 * 10
    assert abs(fc - 0.05) < 1e-12 and abs(floor - 1.77) < 1e-12
    rec = max(int(round(floor)), 1)
    assert rec == 2
    # the three branches, as in RanGovernor.govern
    def mech(target, period):
        if not fc > target:
            return "ok"
        return "refresh_faster" if period > floor else "add_diversity"
    assert [mech(0.01, P) for P in (20, 2, 1)] == ["refresh_faster", "refresh_faster", "add_diversity"]
    assert [mech(0.10, P) for P in (20, 2, 1)] == ["ok", "ok", "ok"]

    c = Canvas(720, 380, "One stream, FC estimate 0.05: vacuous at target 0.01, certified at target 0.10")
    ax = Axes(c, 150, 70, 520, 230, (0.6, 40), (0, 2), [1, 2, 5, 10, 20], [], "report period P (slots, log scale)", "",
              xlog=True)
    y_u, y_e = ax.y0 + 62, ax.y0 + 178
    for y in (y_u, y_e):
        c.line(ax.x0, y, ax.x0 + ax.w, y, GRID, 1)
    c.text(ax.x0 - 12, y_u - 4, "URLLC consumer", 11.5, "end", INK)
    c.text(ax.x0 - 12, y_u + 11, "target 0.01: vacuous", 10.5, "end", INK2)
    c.text(ax.x0 - 12, y_e - 4, "eMBB consumer", 11.5, "end", INK)
    c.text(ax.x0 - 12, y_e + 11, "target 0.10: certified", 10.5, "end", INK2)
    xf = ax.X(floor)
    _dashed_v(c, xf, ax.y0 + 4, ax.y0 + ax.h)
    c.text(xf - 6, ax.y0 + 14, "floor 1.77 slots", 10.5, "end", INK2, italic=True)
    c.text(xf - 6, ax.y0 + 28, "(heuristic 0.177 x 10)", 10, "end", INK3, italic=True)

    # URLLC row
    x20, x2, x1 = ax.X(20), ax.X(2), ax.X(1)
    c.arrow(x20 - 9, y_u, x2 + 11, y_u, SERIES[1], 1.8)
    c.dot(x20, y_u, SERIES[1], 5, title="URLLC, P = 20: refresh_faster, recommend 2")
    c.dot(x2, y_u, SERIES[1], 5, title="URLLC, P = 2: refresh_faster, recommend 2")
    c.dot(x1, y_u, SERIES[3], 5, title="URLLC, P = 1: add_diversity")
    c.text((x20 + x2) / 2 + 20, y_u - 14, "P = 20: refresh_faster, recommend 2", 10.5, "middle", INK)
    c.text(x2 + 4, y_u + 24, "P = 2: refresh_faster,", 10.5, "start", INK)
    c.text(x2 + 4, y_u + 38, "recommend 2 again", 10.5, "start", INK)
    c.text(x1, y_u - 14, "P = 1:", 10.5, "middle", INK)
    c.text(x1, y_u + 24, "add_diversity", 10.5, "middle", INK)
    # eMBB row
    for x, P in ((x20, 20), (x2, 2), (x1, 1)):
        c.dot(x, y_e, SERIES[0], 5, title=f"eMBB, P = {P}: ok")
        c.text(x, y_e - 14, "ok", 10.5, "middle", INK)
    legend(c, 150, 52, [("ok", SERIES[0]), ("refresh faster", SERIES[1]), ("change mechanism", SERIES[3])])
    c.text(16, 368, "worked example; inputs chosen, not measured", 10.5, "start", INK3, italic=True)
    c.save(p)


# ------------------------------------------------------------------ 23.3 licensing
def fig_23_3():
    p = reg(CH, "23.3",
            "The licensing worked example, drawn from the numbers in the text. The bar is the exposure of equation "
            "(23.8) for a Border Gateway Protocol quiescence claim at 60 seconds of silence: the stored "
            "false-certificate rate 0.3513 (recorded as sealed in the network-governor repository) plus the sampling "
            "term 0.0102, giving 0.3615. The dashed lines are the tolerances of the three consumers in the licensing "
            "tests. The consumer with tolerance 0.5 is licensed, and the consumers with tolerances 0.2 and 0.1 "
            "receive an abstention. The same certificate and the same decision give different verdicts for different "
            "consumers.",
            "## The witness gate")
    rate, lo, hi, z = 0.3513, 0.342, 0.362, 2.0
    se = (hi - lo) / (2 * 1.96)
    term = z * se
    expo = rate + term
    assert abs(se - 0.0051) < 5e-5 and abs(term - 0.0102) < 5e-5 and abs(expo - 0.3615) < 5e-5
    tols = [(0.1, "drop-redundancy, 0.1", "abstain"), (0.2, "teardown, 0.2", "abstain"), (0.5, "audit log, 0.5", "licensed")]
    assert [expo <= t for t, _, _ in tols] == [False, False, True]

    c = Canvas(720, 330, "Exposure 0.3615: licensed at tolerance 0.5, withheld at 0.2 and 0.1")
    ax = Axes(c, 60, 96, 620, 150, (0, 0.6), (0, 1), [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6], [],
              "false-clear exposure and consumer tolerance", "")
    yb = ax.y0 + 86
    c.hrect(ax.X(0), yb, ax.X(rate) - ax.X(0), 22, SERIES[0], title="stored rate 0.3513")
    c.add(f'<rect x="{ax.X(rate) + 1.5:.2f}" y="{yb:.2f}" width="{max(ax.X(expo) - ax.X(rate) - 1.5, 2):.2f}" '
          f'height="22" fill="{SERIES[1]}"><title>sampling term 0.0102</title></rect>')
    c.text(ax.X(0.215), yb + 40, "stored rate r = 0.3513", 10.5, "start", INK)
    c.text(ax.X(expo) + 8, yb + 8, "+ z SE = 0.0102", 10.5, "start", INK)
    c.text(ax.X(expo) + 8, yb + 22, "exposure E = 0.3615", 10.5, "start", INK)
    for t, name, verdict in tols:
        x = ax.X(t)
        _dashed_v(c, x, ax.y0 + 6, ax.y0 + ax.h, SERIES[0] if verdict == "licensed" else CRITICAL)
        c.text(x, ax.y0 - 18, name, 10.5, "middle", INK2)
        c.text(x, ax.y0 - 4, verdict.upper(), 10.5, "middle", INK, "600")
    c.text(ax.x0, ax.y0 - 44, "tolerance of each consumer and its verdict (licensed if E is at or under the tolerance)", 10.5,
           "start", INK3, italic=True)
    c.text(16, 318, "rate and interval from governor/certificates.py; consumers from tests/test_licensing.py", 10.5,
           "start", INK3, italic=True)
    c.save(p)


# ------------------------------------------------------------------ 23.4 the gate's cost
def fig_23_4():
    p = reg(CH, "23.4",
            "The measured cost of the witness gate on the ZooKeeper prototype, from ZK-FIX.json as tabulated in the "
            "text [exploratory: one unregistered run, 80 reads per tolerance, follower lag about 200 ms]. The line is "
            "the fraction of reads that needed a sync, against the staleness the reader tolerates. It falls from 1.0 "
            "at tolerances of 0 and 50 ms through 0.1125 at 200 ms to 0.0 at 300 ms and above. The false-clear rate "
            "against the reader's own requirement was 0.0 at every tolerance. The two fixed policies are marked for "
            "reference: a sync on every read costs 1.0, and the naive local read costs nothing and was stale against "
            "the leader's latest value on 0.9891 of reads.",
            "## Where the governor attaches")
    tau = [0, 50, 100, 150, 200, 250, 300, 450]
    sync = [1.0, 1.0, 0.675, 0.45, 0.1125, 0.025, 0.0, 0.0]
    fc = [0.0] * 8
    naive = 0.9891
    local = [round(80 * (1 - s)) for s in sync]
    assert local == [0, 0, 26, 44, 71, 78, 80, 80] and sum(local) == 379
    assert round(80 * sync[4]) == 9 and abs((1 - sync[4]) - 0.8875) < 1e-12

    c = Canvas(720, 420, "Gate cost falls with the reader's tolerance; false-clear rate stays at 0")
    ax = Axes(c, 70, 76, 600, 262, (-20, 470), (-0.05, 1.1), [0, 50, 100, 150, 200, 250, 300, 450],
              [0, 0.25, 0.5, 0.75, 1.0], "staleness the reader tolerates, tau (ms)", "fraction of reads")
    # reference: naive false-clear vs latest
    yn = ax.Y(naive)
    c.line(ax.x0, yn, ax.x0 + ax.w, yn, CRITICAL, 1.5, dash="2 5")
    c.text(ax.x0 + ax.w - 4, yn + 15, "naive local read: stale vs latest on 0.9891, cost 0", 10.5, "end", INK2, italic=True)
    _dashed_v(c, ax.X(200), ax.Y(0.9), ax.y0 + ax.h)
    c.text(ax.X(200) + 6, ax.Y(0.66), "nominal follower", 10.5, "start", INK2, italic=True)
    c.text(ax.X(200) + 6, ax.Y(0.66) + 13, "lag 200 ms", 10.5, "start", INK2, italic=True)
    pts = [(ax.X(t), ax.Y(s)) for t, s in zip(tau, sync)]
    c.polyline(pts, SERIES[0], 2, title="gate: sync rate")
    pf = [(ax.X(t), ax.Y(f)) for t, f in zip(tau, fc)]
    c.polyline(pf, SERIES[1], 2, title="gate: false-clear rate vs the reader's requirement")
    for (x, y), t in zip(pf, tau):
        c.dot(x, y, SERIES[1], 3.5, title=f"tau {t} ms, false-clear vs requirement 0.0")
    for (x, y), t, s in zip(pts, tau, sync):
        c.dot(x, y, SERIES[0], 4.5, title=f"tau {t} ms, sync rate {s}")
    labels = {0: (0, -11, "middle"), 50: (0, -11, "middle"), 100: (10, 2, "start"), 150: (10, 2, "start"),
              200: (-10, -6, "end"), 250: (4, -11, "start"), 300: (0, -11, "middle"), 450: (0, -11, "middle")}
    for (x, y), t, s in zip(pts, tau, sync):
        dx, dy, anc = labels[t]
        c.text(x + dx, y + dy, f"{s}", 10.5, anc, INK)
    c.text(ax.x0 + ax.w - 4, ax.Y(1.0) - 8, "sync on every read: cost 1.0, false-clear rate 0", 10.5, "end", INK2, italic=True)
    legend(c, 70, 56, [("gate: fraction of reads that sync", SERIES[0]),
                       ("gate: false-clear rate vs the reader's requirement", SERIES[1])])
    c.text(16, 408, "one unregistered run, 80 reads per tolerance [exploratory]", 10.5, "start", INK3, italic=True)
    c.save(p)


# ------------------------------------------------------------------ 23.5 quantum worked example
def fig_23_5():
    p = reg(CH, "23.5",
            "The quantum worked example, drawn from the numbers in the text (computed by hand from the device "
            "constants of the test family; a model device, not hardware). Left: the device-wide certificate, 0.984, "
            "clears its threshold of 0.95, so the aggregate certificate clears any placement. Right: the footprint "
            "certificate of equation (23.15) for the same three-qubit mirror circuit on two layouts. On qubits 0, 1, "
            "2 the predicted success is 0.897 and clears the target 0.70. On qubits 3, 1, 2, which include the bad "
            "qubit, it is 0.117 and does not. The aggregate certificate cannot tell the two placements apart, and "
            "the footprint certificate can.",
            "## The standards path")
    agg = 1 - (7 * 0.001 + 0.12) / 8
    good = 0.999 ** 36 * 0.994 ** 12
    bad = 0.88 ** 12 * 0.999 ** 24 * (1 - 0.006 * 8) ** 12
    assert abs(agg - 0.984) < 5e-4 and abs(good - 0.897) < 5e-4 and abs(bad - 0.117) < 5e-4
    assert agg >= 0.95 and good >= 0.70 and bad < 0.70

    c = Canvas(720, 412, "Device certificate clears both placements; footprint certificate clears one")
    # left panel
    axl = Axes(c, 70, 70, 190, 250, (0, 1), (0, 1.05), [], [0, 0.25, 0.5, 0.75, 1.0], "", "certificate value")
    bw = 24
    xb = axl.x0 + axl.w / 2 - bw / 2
    c.rect(xb, axl.Y(agg), bw, axl.Y(0) - axl.Y(agg), SERIES[2], title="aggregate fidelity 0.984")
    c.text(xb + bw / 2, axl.Y(agg) - 18, "0.984", 11, "middle", INK)
    c.line(axl.x0, axl.Y(0.95), axl.x0 + axl.w, axl.Y(0.95), INK3, 1.5, dash="4 4")
    c.text(axl.x0 + axl.w, axl.Y(0.95) + 15, "threshold 0.95", 10.5, "end", INK2, italic=True)
    c.text(axl.x0 + axl.w / 2, axl.y0 + axl.h + 17, "device-wide", 11, "middle", INK2)
    c.text(axl.x0 + axl.w / 2, axl.y0 + axl.h + 31, "certificate (23.16)", 11, "middle", INK2)
    c.text(axl.x0 + axl.w / 2, axl.y0 + axl.h + 49, "clears: yes, for any layout", 10.5, "middle", INK)
    # right panel
    axr = Axes(c, 340, 70, 340, 250, (0, 2), (0, 1.05), [], [0, 0.25, 0.5, 0.75, 1.0], "", "")
    for i, (v, lab, verdict, col) in enumerate([(good, "layout [0, 1, 2]", "clears: yes", SERIES[0]),
                                                 (bad, "layout [3, 1, 2]", "clears: no", CRITICAL)]):
        x = axr.x0 + axr.w * (i + 0.5) / 2 - bw / 2
        c.rect(x, axr.Y(v), bw, axr.Y(0) - axr.Y(v), col, title=f"{lab}: predicted success {v:.3f}")
        c.text(x + bw / 2, axr.Y(v) - 7, f"{v:.3f}", 11, "middle", INK)
        c.text(x + bw / 2, axr.y0 + axr.h + 17, lab, 11, "middle", INK2)
        c.text(x + bw / 2, axr.y0 + axr.h + 31, "footprint certificate (23.15)", 11, "middle", INK2)
        c.text(x + bw / 2, axr.y0 + axr.h + 49, verdict, 10.5, "middle", INK)
    c.line(axr.x0, axr.Y(0.70), axr.x0 + axr.w, axr.Y(0.70), INK3, 1.5, dash="4 4")
    c.text(axr.x0 + axr.w, axr.Y(0.70) - 6, "success target 0.70", 10.5, "end", INK2, italic=True)
    c.text(16, 402, "model device: 8 qubits, qubit 3 with error 0.12; computed by hand, not run", 10.5, "start", INK3,
           italic=True)
    c.save(p)


# ------------------------------------------------------------------ 23.6 what exists
def _mark(c, x, y, state):
    r = 8
    if state == "full":
        c.add(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{SERIES[0]}"><title>exists</title></circle>')
    elif state == "half":
        c.add(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{SURFACE}" stroke="{SERIES[5]}" stroke-width="1.5"/>')
        c.add(f'<path d="M{x:.2f},{y - r:.2f} A{r},{r} 0 0 0 {x:.2f},{y + r:.2f} Z" fill="{SERIES[5]}">'
              f'<title>in part, or simulator or lab only</title></path>')
    else:
        c.add(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{SURFACE}" stroke="{INK3}" stroke-width="1.5">'
              f'<title>designed or absent</title></circle>')


def fig_23_6():
    p = reg(CH, "23.6",
            "A schematic of what exists for each attachment surface, as stated in the text. Rows are the four "
            "surfaces. Columns are the decision logic, unit tests, a connection to the live system's interfaces, "
            "actuation, and a registered measurement of the governor itself on that surface. A filled cell means code "
            "or a record exists, a half cell means it exists in part or only on a simulator or in a lab, and an empty "
            "cell means it is designed or absent. No surface has a registered measurement of the governor acting in "
            "a closed loop.",
            "## The standards path")
    cols = ["decision logic", "unit tests", "live interface", "actuation", "registered run"]
    rows = [
        ("Radio access network", "ran_governor.py",
         [("full", "estimators, ladder"), ("full", "4, synthetic"), ("none", "E2 models designed"),
          ("none", "returns a name"), ("none", "none")]),
        ("Quantum backend", "quantum_governor.py",
         [("half", "no meter, no floor"), ("full", "3, on simulator"), ("half", "simulator only"),
          ("half", "layout; label only"), ("none", "cell unsealed")]),
        ("Replicated stores", "freshread",
         [("full", "gate"), ("full", "fixed inputs"), ("half", "lab only"),
          ("half", "sync or primary, lab"), ("none", "one unregistered")]),
        ("Routing", "network-governor",
         [("full", "audit to license"), ("full", "per module"), ("half", "recorded data, labs"),
          ("none", "disabled by design"), ("none", "none of the loop")]),
    ]
    c = Canvas(720, 420, "Where the governor attaches: logic and tests exist, live actuation does not")
    x0, y0, cw, rh = 178, 96, 106, 66
    for j, name in enumerate(cols):
        c.text(x0 + cw * (j + 0.5), y0 - 14, name, 11.5, "middle", INK, "600")
    c.line(20, y0 - 2, 700, y0 - 2, BORDER, 1)
    for i, (name, mod, cells) in enumerate(rows):
        y = y0 + rh * i
        c.text(20, y + 28, name, 12, "start", INK, "600")
        c.text(20, y + 44, mod, 10.5, "start", INK2)
        for j, (state, note) in enumerate(cells):
            cx = x0 + cw * (j + 0.5)
            _mark(c, cx, y + 24, state)
            c.text(cx, y + 50, note, 9.5, "middle", INK2)
        c.line(20, y + rh - 2, 700, y + rh - 2, GRID, 1)
    ly = y0 + rh * len(rows) + 24
    _mark(c, 30, ly, "full")
    c.text(46, ly + 4, "exists", 11, "start", INK2)
    _mark(c, 120, ly, "half")
    c.text(136, ly + 4, "in part, or simulator or lab only", 11, "start", INK2)
    _mark(c, 356, ly, "none")
    c.text(372, ly + 4, "designed or absent", 11, "start", INK2)
    c.text(16, 408, "schematic of the status stated in the text", 10.5, "start", INK3, italic=True)
    c.save(p)
