"""SO-E1: classical coded cost by linear programming (prereg GO-P-2026-092).

For a fixed finite set of candidate sites in the plane, with every ordered pair
of sites a directed edge of Euclidean length, solve

    min  sum_e len_e * z_e
    s.t. for every demand set R with required rank r:  maxflow(s -> R; z) >= r

where "s -> R" means flow absorbed anywhere in R.  Instances:

  mc3      one bit from s to A and B (three-terminal multicast).
  xor_D    a, b, a+b at a unit equilateral triangle, source at (0, -D):
           every single receiver needs flow 1 and every pair needs flow 2.

Run on Atlas (never on the laptop):  python so_e1_lp.py --out results.json
"""
import argparse
import itertools
import json
import math
import sys
import time

import numpy as np
import scipy
from scipy.optimize import linprog, minimize
from scipy.sparse import coo_matrix

S3 = math.sqrt(3.0)
TRI = {"A": (-0.5, -S3 / 6), "B": (0.5, -S3 / 6), "C": (0.0, S3 / 3)}


def dist(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])


def steiner3(p, q, r):
    """Length and Steiner point of the minimal tree on three points."""
    f = lambda x: dist(x, p) + dist(x, q) + dist(x, r)
    best = min((f(v), v) for v in (p, q, r))
    c = ((p[0] + q[0] + r[0]) / 3, (p[1] + q[1] + r[1]) / 3)
    o = minimize(f, c, method="Nelder-Mead", options={"xatol": 1e-12, "fatol": 1e-14, "maxiter": 20000})
    return (o.fun, tuple(o.x)) if o.fun < best[0] else best


def cut_bound(s, recv, rank, n=400000):
    """Projected hyperplane-cut bound in the plane, by midpoint quadrature."""
    names = list(recv)
    tot = 0.0
    for i in range(n):
        a = 2 * math.pi * (i + 0.5) / n
        c, d = math.cos(a), math.sin(a)
        p = sorted((c * (recv[k][0] - s[0]) + d * (recv[k][1] - s[1]), k) for k in names)
        # thresholds t > 0: receivers with projection > t are on the far side
        pos = [(v, k) for v, k in p if v > 0]
        prev = 0.0
        for j, (v, _) in enumerate(pos):
            far = frozenset(k for _, k in pos[j:])
            tot += rank(far) * (v - prev)
            prev = v
        neg = [(-v, k) for v, k in reversed(p) if v < 0]
        neg.sort()
        prev = 0.0
        for j, (v, _) in enumerate(neg):
            far = frozenset(k for _, k in neg[j:])
            tot += rank(far) * (v - prev)
            prev = v
    return tot * (2 * math.pi / n) / 4


def solve(nodes, s_idx, demands):
    """demands: list of (list of sink node indices, required flow)."""
    n = len(nodes)
    arcs = [(u, v) for u in range(n) for v in range(n) if u != v and v != s_idx]
    E = len(arcs)
    ln = np.array([dist(nodes[u], nodes[v]) for u, v in arcs])
    au = np.array([u for u, _ in arcs])
    av = np.array([v for _, v in arcs])
    K = len(demands)
    nv = E * (1 + K)
    cost = np.zeros(nv)
    cost[:E] = ln
    # capacity rows: f_ke - z_e <= 0
    r = np.arange(K * E)
    ub_r = np.concatenate([r, r])
    ub_c = np.concatenate([E + r, np.tile(np.arange(E), K)])
    ub_d = np.concatenate([np.ones(K * E), -np.ones(K * E)])
    rows_ub, b_ub = K * E, [0.0] * (K * E)
    eq_r, eq_c, eq_d, b_eq = [], [], [], []
    xr, xc, xd = [], [], []  # extra inequality rows
    ne = 0
    for k, (sinks, need) in enumerate(demands):
        off = E + k * E
        sinkset = set(sinks)
        for v in range(n):
            if v == s_idx:
                continue
            inn = np.nonzero(av == v)[0]
            out = np.nonzero(au == v)[0]
            if v in sinkset:
                # absorption in - out >= 0  ->  out - in <= 0
                xr += [rows_ub] * (len(inn) + len(out))
                xc += list(off + out) + list(off + inn)
                xd += [1.0] * len(out) + [-1.0] * len(inn)
                b_ub.append(0.0)
                rows_ub += 1
            else:
                eq_r += [ne] * (len(inn) + len(out))
                eq_c += list(off + inn) + list(off + out)
                eq_d += [1.0] * len(inn) + [-1.0] * len(out)
                b_eq.append(0.0)
                ne += 1
        # total absorbed in the sink set equals the requirement
        for v in sinks:
            inn = np.nonzero(av == v)[0]
            out = np.nonzero(au == v)[0]
            eq_r += [ne] * (len(inn) + len(out))
            eq_c += list(off + inn) + list(off + out)
            eq_d += [1.0] * len(inn) + [-1.0] * len(out)
        b_eq.append(float(need))
        ne += 1
    A_ub = coo_matrix(
        (np.concatenate([ub_d, xd]), (np.concatenate([ub_r, xr]), np.concatenate([ub_c, xc]))),
        shape=(rows_ub, nv),
    ).tocsr()
    A_eq = coo_matrix((eq_d, (eq_r, eq_c)), shape=(ne, nv)).tocsr()
    t0 = time.time()
    res = linprog(cost, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=(0, None), method="highs")
    if res.status != 0:
        raise RuntimeError(res.message)
    z = res.x[:E]
    sup = [(int(au[i]), int(av[i]), float(z[i])) for i in np.nonzero(z > 1e-7)[0]]
    # acyclicity of the support (Kahn)
    indeg = {}
    adj = {}
    for u, v, _ in sup:
        adj.setdefault(u, []).append(v)
        indeg[v] = indeg.get(v, 0) + 1
        indeg.setdefault(u, 0)
    q = [v for v, d in indeg.items() if d == 0]
    seen = 0
    while q:
        u = q.pop()
        seen += 1
        for w in adj.get(u, []):
            indeg[w] -= 1
            if indeg[w] == 0:
                q.append(w)
    frac = sorted({round(c, 6) for _, _, c in sup})
    return {
        "value": float(res.fun),
        "n_nodes": n,
        "n_arcs": E,
        "seconds": round(time.time() - t0, 1),
        "support_acyclic": seen == len(indeg),
        "support": [(list(map(lambda t: round(t, 6), nodes[u])), list(map(lambda t: round(t, 6), nodes[v])), round(c, 6)) for u, v, c in sup],
        "capacity_values": frac,
    }


def lattice(x0, x1, y0, y1, h):
    xs = np.arange(x0, x1 + 1e-9, h)
    ys = np.arange(y0, y1 + 1e-9, h)
    return [(float(x), float(y)) for x in xs for y in ys]


def dedup(pts):
    out = []
    for p in pts:
        if all(dist(p, q) > 1e-9 for q in out):
            out.append(p)
    return out


def run_mc3(levels):
    s, A, B = (0.0, 0.0), (1.0, 0.0), (0.0, 1.0)
    smt, sp = steiner3(s, A, B)
    cb = cut_bound(s, {"A": A, "B": B}, lambda far: 1 if far else 0)
    rows = []
    for h in levels:
        nodes = dedup([s, A, B, sp] + lattice(-0.25, 1.25, -0.25, 1.25, h))
        r = solve(nodes, 0, [([1], 1), ([2], 1)])
        r["h"] = h
        rows.append(r)
        print("mc3", h, r["n_nodes"], r["value"], r["seconds"], flush=True)
    return {"instance": "mc3", "cut_bound": cb, "steiner": smt, "steiner_point": sp, "levels": rows}


def run_xor(D, levels):
    s = (0.0, -float(D))
    A, B, C = TRI["A"], TRI["B"], TRI["C"]
    rank = lambda far: min(len(far), 2)
    cb = cut_bound(s, TRI, rank)
    # scalar scheme 1: trunk of capacity 2 to P, then one bit to each receiver
    f1 = lambda p: 2 * dist(s, p) + dist(p, A) + dist(p, B) + dist(p, C)
    o1 = minimize(f1, (0.0, -0.5), method="Nelder-Mead", options={"xatol": 1e-12, "fatol": 1e-14, "maxiter": 20000})
    # scalar scheme 2: a-tree on {s, A, Q}, b-tree on {s, B, Q}, then Q -> C
    f2 = lambda q: steiner3(s, A, tuple(q))[0] + steiner3(s, B, tuple(q))[0] + dist(q, C)
    o2 = minimize(f2, (0.0, 0.0), method="Nelder-Mead", options={"xatol": 1e-10, "fatol": 1e-12, "maxiter": 4000})
    q2 = tuple(o2.x)
    extra = [tuple(o1.x), q2, steiner3(s, A, q2)[1], steiner3(s, B, q2)[1], (0.0, 0.0), (0.0, -S3 / 3), (0.0, -S3 / 6)]
    scheme = min(o1.fun, o2.fun)
    rows = []
    for h in levels:
        nodes = dedup([s, A, B, C] + extra + lattice(-0.75, 0.75, -1.25, 0.75, h))
        dem = [([1], 1), ([2], 1), ([3], 1), ([1, 2], 2), ([1, 3], 2), ([2, 3], 2)]
        r = solve(nodes, 0, dem)
        r["h"] = h
        rows.append(r)
        print("xor", D, h, r["n_nodes"], r["value"], r["seconds"], flush=True)
    return {"instance": f"xor_D{D}", "D": D, "cut_bound": cb, "scheme1": o1.fun, "scheme2": o2.fun, "scheme": scheme, "levels": rows}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--smoke", action="store_true", help="coarsest level only")
    a = ap.parse_args()
    mc = [0.25] if a.smoke else [0.25, 0.125, 0.0833333333]
    xl = [0.25] if a.smoke else [0.25, 0.1875, 0.125]
    out = {"versions": {"python": sys.version.split()[0], "numpy": np.__version__, "scipy": scipy.__version__}, "runs": []}
    out["runs"].append(run_mc3(mc))
    for D in (2, 4):
        out["runs"].append(run_xor(D, xl))
        json.dump(out, open(a.out, "w"), indent=1)
    json.dump(out, open(a.out, "w"), indent=1)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
