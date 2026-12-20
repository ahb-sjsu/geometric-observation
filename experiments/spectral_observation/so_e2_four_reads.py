"""SO-E2: four one-dimensional reads of a two-dimensional source over GF(3).

Demand: the source holds (a, b) in GF(3)^2; four consumers placed in the plane
need a, b, a+b, a+2b exactly.  Two steps per site set:

  1. The all-cuts linear program (solve() of so_e1_lp.py): every single consumer
     has max-flow at least 1 from the source, every pair at least 2.  Its value
     is a lower bound on the coded cost on that site set, in units of
     (source symbols) x (distance).
  2. An exhaustive search for a scalar linear code on the optimal support, one
     symbol per unit of capacity, over GF(3) and, as a second arm with the same
     four read vectors, over GF(5).  Over GF(3) the four reads are all four
     points of the projective line, so the GF(3) search only asks whether the
     support admits four distinct directions; over GF(5) the four reads have a
     fixed cross-ratio among six points, so that arm can fail for that reason.
     The cut program is the same for both fields.

A hub scheme is itself a scalar code over either field, so where the program
value equals the best hub scheme the coded cost on that site set is the program
value whatever the search returns.

Run on Atlas (never on the laptop):  python so_e2_four_reads.py --out results.json
"""
import argparse
import itertools
import json
import sys
import time

import numpy as np
import scipy
from scipy.optimize import minimize

from so_e1_lp import TRI, cut_bound, dedup, dist, lattice, run_xor, solve

READS = [(1, 0), (0, 1), (1, 1), (1, 2)]  # a, b, a+b, a+2b, in consumer order

INSTANCES = {
    # name: (source, four consumers in the order of READS, box x0 x1 y0 y1, levels)
    "sq_far": ((0.0, -2.0), [(-0.5, -0.5), (0.5, -0.5), (0.5, 0.5), (-0.5, 0.5)],
               (-0.75, 0.75, -1.25, 0.75), [0.25, 0.1875, 0.125]),
    "sq_in": ((0.0, -0.25), [(-0.5, -0.5), (0.5, -0.5), (0.5, 0.5), (-0.5, 0.5)],
              (-0.75, 0.75, -0.75, 0.75), [0.25, 0.1875]),
    "irregular": ((0.6, -1.5), [(0.0, 0.0), (1.0, 0.0), (0.3, 0.9), (1.4, 0.7)],
                  (-0.25, 1.75, -1.0, 1.25), [0.25, 0.1875]),
    "collinear": ((1.5, -2.0), [(0.0, 0.0), (1.0, 0.0), (2.0, 0.0), (3.0, 0.0)],
                  (-0.25, 3.25, -1.25, 0.5), [0.25, 0.1875]),
}


def proj_points(p):
    return [(1, t) for t in range(p)] + [(0, 1)]


def normalize(v, p):
    a, b = v[0] % p, v[1] % p
    if a:
        inv = pow(a, p - 2, p)
        return (1, (b * inv) % p)
    if b:
        return (0, 1)
    raise ValueError("zero vector")


TOL = 1e-5        # capacities: below TOL an arc is dropped as solver noise; otherwise
                  # the capacity must be within TOL of a positive integer
VISIT_CAP = 20_000_000


def find_code(support, source, sinks, p):
    """Exhaustive search for a scalar linear code over GF(p) with the given reads.

    support: [(tail xy, head xy, capacity)], sinks: [(xy, read vector)].
    Every unit of capacity carries one GF(p) symbol, a linear functional of the
    source pair up to a nonzero scalar, in the span of the functionals entering
    its tail (the source may send any).  Zero labels are left out: spans are
    monotone, so they never help.  Failures are memoized on the labels of the
    edges that cross from the nodes already processed to the rest.

    status: found | none | fractional | cyclic | capped.  A code that is found
    is re-verified by simulation with explicit local coefficients on all p^2
    messages.
    """
    key = lambda xy: (round(xy[0], 6), round(xy[1], 6))
    edges, dropped = [], 0
    for u, v, c in support:
        if c < TOL:
            dropped += 1
            continue
        k = round(c)
        if abs(c - k) > TOL or k < 1:
            return {"status": "fractional", "capacity": c}
        edges += [(key(u), key(v))] * k
    nodes = sorted({x for e in edges for x in e})
    indeg = {x: 0 for x in nodes}
    for _, v in edges:
        indeg[v] += 1
    order, q = [], [x for x in nodes if indeg[x] == 0]
    while q:
        u = q.pop()
        order.append(u)
        for a, b in edges:
            if a == u:
                indeg[b] -= 1
                if indeg[b] == 0:
                    q.append(b)
    if len(order) != len(nodes):
        return {"status": "cyclic"}
    src = key(source)
    want = {key(xy): normalize(r, p) for xy, r in sinks}
    base = {"edges": len(edges), "dropped_arcs": dropped, "p": p}
    if any(k not in nodes for k in want) or src not in nodes:
        return dict(base, status="none", visited=0, reason="a terminal is not on the support")
    allp = proj_points(p)
    pos = {x: j for j, x in enumerate(order)}
    out_e = {x: [i for i, e in enumerate(edges) if e[0] == x] for x in nodes}
    in_e = {x: [i for i, e in enumerate(edges) if e[1] == x] for x in nodes}
    frontier = [[i for i, e in enumerate(edges) if pos[e[0]] < j <= pos[e[1]]] for j in range(len(order) + 1)]
    label = [None] * len(edges)
    visited = [0]
    dead = set()

    class Capped(Exception):
        pass

    def avail(x):
        if x == src:
            return allp
        got = {label[i] for i in in_e[x]}
        got.discard(None)
        return allp if len(got) >= 2 else sorted(got)

    def rec(j):
        visited[0] += 1
        if visited[0] > VISIT_CAP:
            raise Capped()
        if j == len(order):
            return True
        state = (j, tuple(label[i] for i in frontier[j]))
        if state in dead:
            return False
        x = order[j]
        av = avail(x)
        ok = not (x in want and want[x] not in av)
        if ok:
            outs = out_e[x]
            if not outs or not av:
                ok = rec(j + 1)
            else:
                ok = False
                for choice in itertools.product(av, repeat=len(outs)):
                    for i, c in zip(outs, choice):
                        label[i] = c
                    if rec(j + 1):
                        return True
                for i in outs:
                    label[i] = None
        if not ok:
            dead.add(state)
        return ok

    sys.setrecursionlimit(max(10000, 4 * len(order) + 1000))
    try:
        hit = rec(0)
    except Capped:
        return dict(base, status="capped", visited=visited[0])
    if not hit:
        return dict(base, status="none", visited=visited[0])
    # Independent re-verification: explicit local coefficients, simulated on all messages.
    vec = lambda coef, ins: tuple(sum(c * l[k] for c, l in zip(coef, ins)) % p for k in (0, 1))

    def combo(target, ins):
        for coef in itertools.product(range(p), repeat=len(ins)):
            if vec(coef, ins) == tuple(target):
                return coef
        return None

    local, decode = {}, {}
    for x in order:
        ins = [i for i in in_e[x] if label[i] is not None]
        for i in out_e[x]:
            if label[i] is None:
                continue
            if x == src:
                local[i] = None
            else:
                local[i] = (ins, combo(label[i], [label[k] for k in ins]))
                if local[i][1] is None:
                    raise RuntimeError("label outside the span of its tail")
        if x in want:
            decode[x] = (ins, combo(want[x], [label[k] for k in ins]))
            if decode[x][1] is None:
                raise RuntimeError("search returned a code that does not decode")
    for a in range(p):
        for b in range(p):
            sym = {}
            for x in order:
                for i in out_e[x]:
                    if label[i] is None:
                        continue
                    if x == src:
                        sym[i] = (label[i][0] * a + label[i][1] * b) % p
                    else:
                        ins, coef = local[i]
                        sym[i] = sum(c * sym[k] for c, k in zip(coef, ins)) % p
            for x, r in want.items():
                ins, coef = decode[x]
                if sum(c * sym[k] for c, k in zip(coef, ins)) % p != (r[0] * a + r[1] * b) % p:
                    raise RuntimeError("simulation: a consumer decodes the wrong value")
    return dict(
        base,
        status="found",
        visited=visited[0],
        labels=[[list(e[0]), list(e[1]), list(l) if l else None] for e, l in zip(edges, label)],
        decode={str(x): {"in_labels": [label[k] for k in ins], "coefficients": list(coef)} for x, (ins, coef) in decode.items()},
    )


def hub(s, pts):
    """min over P of 2|sP| + sum |P c|, and the minimizer."""
    f = lambda x: 2 * dist(s, x) + sum(dist(x, c) for c in pts)
    best = (f(s), tuple(s))
    starts = [s, tuple(np.mean(pts, axis=0))] + list(pts)
    for x0 in starts:
        o = minimize(f, x0, method="Nelder-Mead", options={"xatol": 1e-12, "fatol": 1e-14, "maxiter": 40000})
        if o.fun < best[0]:
            best = (float(o.fun), (float(o.x[0]), float(o.x[1])))
    return best


def schemes(s, cons):
    """Hub schemes: one hub for all four, or one consumer served directly and a hub for three."""
    out = {"hub4": hub(s, cons)}
    for j in range(4):
        rest = [c for i, c in enumerate(cons) if i != j]
        v, P = hub(s, rest)
        out[f"direct{j}_hub3"] = (dist(s, cons[j]) + v, P)
    out["all_direct"] = (sum(dist(s, c) for c in cons), tuple(s))
    return out


def geometry(name):
    s, cons, box, levels = INSTANCES[name]
    sch = schemes(s, cons)
    best = min(v for v, _ in sch.values())
    cb = cut_bound(s, {str(i): c for i, c in enumerate(cons)}, lambda far: min(len(far), 2))
    return {"instance": name, "source": s, "consumers": cons, "cut_bound": cb,
            "schemes": {k: {"value": v, "hub": P} for k, (v, P) in sch.items()}, "best_hub_scheme": best}


def build_nodes(name, h):
    s, cons, box, _ = INSTANCES[name]
    g = geometry(name)
    extra = [tuple(v["hub"]) for v in g["schemes"].values()]
    nodes = dedup([s] + cons + extra + lattice(*box, h))
    if len({(round(x, 6), round(y, 6)) for x, y in nodes}) != len(nodes):
        raise RuntimeError("two sites agree to six decimals")
    return g, nodes


def run_level(name, h, out, path):
    s, cons, box, _ = INSTANCES[name]
    run = next((r for r in out["runs"] if r["instance"] == name), None)
    row = {"h": h}
    try:
        g, nodes = build_nodes(name, h)
        if run is None:
            run = dict(g, levels=[])
            out["runs"].append(run)
        dem = [([i], 1) for i in range(1, 5)] + [([i, j], 2) for i in range(1, 5) for j in range(i + 1, 5)]
        row.update(solve(nodes, 0, dem))
        lookup = {(round(x, 6), round(y, 6)): (x, y) for x, y in nodes}
        sup = [c for _, _, c in row["support"] if c >= TOL]
        if all(abs(c - round(c)) <= TOL for c in sup):
            row["integer_capacity_cost"] = sum(
                dist(lookup[tuple(u)], lookup[tuple(v)]) * round(c) for u, v, c in row["support"] if c >= TOL)
            row["integer_cost_minus_value"] = row["integer_capacity_cost"] - row["value"]
        t0 = time.time()
        sinks = list(zip(cons, READS))
        row["code_gf3"] = find_code(row["support"], s, sinks, 3)
        row["code_gf5"] = find_code(row["support"], s, sinks, 5)
        row["code_seconds"] = round(time.time() - t0, 1)
        d = row["value"] - run["best_hub_scheme"]
        row["P2"] = "holds" if abs(d) <= 1e-6 else ("fails (lower)" if d < 0 else "void (higher)")
        row["P1_gf3"] = row["code_gf3"]["status"]
        row["P1_gf5"] = row["code_gf5"]["status"]
        row["cost_equals_value"] = bool(row["P2"] == "holds" or "found" in (row["P1_gf3"], row["P1_gf5"]))
        row["status"] = "complete"
    except Exception as e:  # a level that does not complete is reported, and the run continues
        row["status"] = "not run: " + repr(e)[:300]
        if run is None:
            run = {"instance": name, "levels": []}
            out["runs"].append(run)
    run["levels"].append(row)
    json.dump(out, open(path, "w"), indent=1)
    print(name, h, row.get("n_nodes"), row.get("value"), run.get("best_hub_scheme"), row.get("capacity_values"),
          row.get("support_acyclic"), row.get("P2"), row.get("P1_gf3"), row.get("P1_gf5"), row.get("seconds"),
          row["status"], flush=True)


def smoke():
    """Not governed: geometry of the four instances, a regression against SO-E1, search controls."""
    for name in INSTANCES:
        g = geometry(name)
        print("geometry", name, "cut", round(g["cut_bound"], 7), "best hub", round(g["best_hub_scheme"], 7),
              {k: round(v["value"], 7) for k, v in g["schemes"].items()}, flush=True)
    x = run_xor(2, [0.25])
    lev = x["levels"][0]
    tri = [(TRI["A"], (1, 0)), (TRI["B"], (0, 1)), (TRI["C"], (1, 1))]
    c = find_code(lev["support"], (0.0, -2.0), tri, 2)
    print("regression xor_D2 h=0.25 value", lev["value"], "GF(2) code", c["status"], c.get("visited"), flush=True)
    s, A, B, C, D = (0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (-1.0, 0.0), (0.0, -1.0)
    four = list(zip([A, B, C, D], READS))
    star = [(s, t, 1.0) for t in (A, B, C, D)]
    print("control star (expect found):", find_code(star, s, four, 3)["status"])
    m = (0.5, 0.5)
    shared = [(s, m, 1.0), (m, A, 1.0), (m, B, 1.0), (s, C, 1.0), (s, D, 1.0)]
    print("control shared unit edge (expect none):", find_code(shared, s, four, 3)["status"])
    relay = [(s, A, 1.0), (s, B, 1.0), (A, m, 1.0), (B, m, 1.0), (m, C, 1.0), (m, D, 1.0)]
    print("control relay of rank 2 (expect found):", find_code(relay, s, four, 3)["status"])
    chain = [(s, A, 1.0), (A, B, 1.0), (s, C, 1.0), (s, D, 1.0)]
    print("control chain (expect none):", find_code(chain, s, four, 3)["status"])
    print("control half capacity (expect fractional):", find_code([(s, A, 0.5)], s, four, 3)["status"])
    print("control cycle (expect cyclic):", find_code([(s, A, 1.0), (A, B, 1.0), (B, A, 1.0)], s, four, 3)["status"])
    n = (0.25, 0.75)
    hub2 = [(s, m, 2.0), (m, A, 1.0), (m, B, 1.0), (m, C, 1.0), (m, D, 1.0)]
    print("control hub behind a capacity-2 trunk (expect found, found):",
          find_code(hub2, s, four, 3)["status"], find_code(hub2, s, four, 5)["status"])
    sub = [(s, m, 2.0), (m, n, 1.0), (n, A, 1.0), (n, B, 1.0), (m, C, 1.0), (m, D, 1.0)]
    print("control capacity-2 trunk, two consumers behind one unit edge (expect none, none):",
          find_code(sub, s, four, 3)["status"], find_code(sub, s, four, 5)["status"])
    noise = hub2 + [(s, A, 1e-6)]
    print("control noise arc of 1e-6 (expect found):", find_code(noise, s, four, 3)["status"])
    chain2 = [(s, m, 2.0)] + [((0.5 + 0.01 * k, 0.5), (0.5 + 0.01 * (k + 1), 0.5), 2.0) for k in range(12)]
    last = (0.5 + 0.12, 0.5)
    deep = chain2 + [(last, n, 1.0), (n, A, 1.0), (n, B, 1.0), (last, C, 1.0), (last, D, 1.0)]
    r = find_code(deep, s, four, 5)
    print("control twelve rank-2 relays then a shared unit edge (expect none, few visits):", r["status"], r["visited"])
    for name in INSTANCES:
        for h in INSTANCES[name][3]:
            print("sites", name, h, len(build_nodes(name, h)[1]))
    print("SMOKE DONE", flush=True)


def sha256(path):
    import hashlib
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out")
    ap.add_argument("--smoke", action="store_true")
    a = ap.parse_args()
    if a.smoke:
        return smoke()
    if not a.out:
        ap.error("--out is required")
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    out = {"registration": "GO-P-2026-094",
           "instruments_sha256": {f: sha256(os.path.join(here, f)) for f in ("so_e2_four_reads.py", "so_e1_lp.py")},
           "versions": {"python": sys.version.split()[0], "numpy": np.__version__, "scipy": scipy.__version__},
           "units": "source symbols x distance (multiply by log2 3 for bit-distance)", "runs": []}
    plan = [(n, h) for n in INSTANCES for h in INSTANCES[n][3] if h > 0.15] + [("sq_far", 0.125)]
    for name, h in plan:
        run_level(name, h, out, a.out)
    rows = [r for run in out["runs"] for r in run["levels"]]
    done = [r for r in rows if r["status"] == "complete"]
    out["summary"] = {
        "levels_planned": len(plan), "levels_complete": len(done),
        "P1_gf3_found": sum(r["P1_gf3"] == "found" for r in done),
        "P1_gf5_found": sum(r["P1_gf5"] == "found" for r in done),
        "P2_holds": sum(r["P2"] == "holds" for r in done),
        "cost_equals_value": sum(r["cost_equals_value"] for r in done),
    }
    json.dump(out, open(a.out, "w"), indent=1)
    print("SUMMARY", json.dumps(out["summary"]), flush=True)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
