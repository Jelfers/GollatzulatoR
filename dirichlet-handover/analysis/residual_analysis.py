#!/usr/bin/env python3
"""Exact-residual analysis of all 5,000 checkpoints (checkpoints_50b.txt).

Exact integer residuals (no decimal proximity as the primary measure):
  phi   : R(u,v) = u^2 - u*v - v^2      (minimal polynomial x^2 - x - 1; roots phi, psi=-1/phi)
  phi^2 : R(u,v) = u^2 - 3*u*v + v^2    (x^2 - 3x + 1)
  1/phi : R(u,v) = u^2 + u*v - v^2      (u/v ~ 1/phi  <=>  (u+v)/v ~ phi)
  sqrt2 : R(u,v) = u^2 - 2*v^2          (x^2 - 2; the engine's established measure)
|R_phi(u,v)| = 1 with u,v > 0 holds iff (u,v) is a consecutive Fibonacci
pair (Cassini). All arithmetic exact (Python integers).
"""
import json, math, re
from fractions import Fraction
from collections import Counter

SRC = "/home/hatch/workspace/synchronized-collatz-dirichlet/data/checkpoints_50b.txt"

def load(path):
    out = []
    for line in open(path):
        if line.startswith("#") or "=" not in line:
            continue
        d = dict(re.findall(r"(\w+)=(-?\d+)", line))
        u = re.search(r"U=\((\d+),(\d+),(\d+)\)", line)
        out.append(dict(N=int(d["N"]), K=int(d["K"]), argmax=int(d["argmax"]),
                        A=int(d["A"]), B=int(d["B"]), C=int(d["C"]),
                        An=int(d["An"]), Bn=int(d["Bn"]), Cn=int(d["Cn"]),
                        U=(int(u.group(1)), int(u.group(2)), int(u.group(3)))))
    out.sort(key=lambda c: c["N"])
    return out

cps = load(SRC)
print("checkpoints:", len(cps), "N:", cps[0]["N"], "->", cps[-1]["N"])
assert all(c["A"] + c["B"] + c["C"] == 0 and c["An"] + c["Bn"] + c["Cn"] == 0 for c in cps)

PHI = (1 + math.sqrt(5)) / 2
PSI = (1 - math.sqrt(5)) / 2

def Rphi(u, v): return u * u - u * v - v * v
def Rphi2(u, v): return u * u - 3 * u * v + v * v
def Rinvphi(u, v): return u * u + u * v - v * v
def Rsqrt2(u, v): return u * u - 2 * v * v

PAIRS = [("A", "B"), ("A", "C"), ("B", "A"), ("B", "C"), ("C", "A"), ("C", "B")]
CONVS = [("stab", ("A", "B", "C")), ("norm", ("An", "Bn", "Cn"))]

# ---------- Fibonacci / Lucas sets ----------
maxcomp = max(max(abs(c[k]) for k in ("A", "B", "C", "An", "Bn", "Cn")) for c in cps)
maxdelta = 0
for i in range(1, len(cps)):
    for k in ("A", "B", "C", "An", "Bn", "Cn"):
        maxdelta = max(maxdelta, abs(cps[i][k] - cps[i - 1][k]))
LIM = max(maxcomp, maxdelta, max(c["K"] for c in cps))
FIB = [1, 1]
while FIB[-1] <= LIM: FIB.append(FIB[-1] + FIB[-2])
LUC = [2, 1]
while LUC[-1] <= LIM: LUC.append(LUC[-1] + LUC[-2])
FIBSET, LUCSET = set(FIB), set(LUC)
FIBIDX = {}
for i, f in enumerate(FIB): FIBIDX.setdefault(f, i)  # F_1=1,F_2=1,F_3=2,...
print(f"max |component| {maxcomp}, max |delta| {maxdelta}, Fib numbers <= LIM: {len(FIBSET)}, Lucas: {len(LUCSET)}")

out = {}

# ---------- A. exact residuals per checkpoint ----------
def scan(R, label):
    per_cp = []   # (N, min|R|, pair, conv, u, v, R_signed, quality |R|/v^2)
    for c in cps:
        best = None
        for conv, keys in CONVS:
            vals = {"A": c[keys[0]], "B": c[keys[1]], "C": c[keys[2]]}
            for (x, y) in PAIRS:
                u, v = vals[x], vals[y]
                if v == 0: continue
                r = R(u, v)
                q = abs(r) / (v * v)
                cand = (abs(r), f"{x}/{y}", conv, u, v, r, q)
                if best is None or cand[0] < best[0]:
                    best = cand
        per_cp.append((c["N"],) + best)
    dist = Counter(min(10**6, p[1]) for p in per_cp)
    small = sorted(per_cp, key=lambda p: p[1])[:10]
    bestq = min(per_cp, key=lambda p: p[7])
    ones = [p for p in per_cp if p[1] == 1]
    return per_cp, small, bestq, ones

res = {}
for R, label in ((Rphi, "phi"), (Rphi2, "phi2"), (Rinvphi, "invphi"), (Rsqrt2, "sqrt2")):
    per_cp, small, bestq, ones = scan(R, label)
    res[label] = per_cp
    out[label] = dict(
        smallest=[(p[0], p[1], p[2], p[3], p[4], p[5], p[6]) for p in small],
        count_eq_1=len(ones),
        ones_first5=[(p[0], p[2], p[3], p[4], p[5]) for p in ones[:5]],
        best_quality=(bestq[0], bestq[1], bestq[2], bestq[3], bestq[7]),
        median_min_absR=sorted(p[1] for p in per_cp)[len(per_cp) // 2],
    )
    print(f"{label}: count |R|=1 -> {len(ones)}; median min|R| {out[label]['median_min_absR']}; "
          f"smallest {small[0][1]} at N={small[0][0]} ({small[0][2]},{small[0][3]}); best quality {bestq[7]:.3e} at N={bestq[0]}")

# Cassini check on the phi |R|=1 hits: are (|u|,|v|) consecutive Fibonacci numbers?
cass = []
for (n, a, pair, conv, u, v, r, q) in res["phi"]:
    if a == 1:
        x, y = abs(u), abs(v)
        ok = (x in FIBIDX and y in FIBIDX and abs(FIBIDX[x] - FIBIDX[y]) == 1)
        cass.append((n, pair, conv, u, v, ok))
out["phi_cassini"] = dict(total=len(cass), all_consecutive_fib=all(c[5] for c in cass),
                         sample=cass[:5])
print("phi |R|=1 hits that are consecutive-Fib pairs:", sum(1 for c in cass if c[5]), "/", len(cass))

# ---------- B. Fibonacci / Lucas population membership ----------
comp_vals = []
for c in cps:
    for k in ("A", "B", "C", "An", "Bn", "Cn"):
        comp_vals.append((c["N"], k, c[k]))
fib_hits = [(n, k, v) for (n, k, v) in comp_vals if abs(v) in FIBSET and abs(v) > 1]
luc_hits = [(n, k, v) for (n, k, v) in comp_vals if abs(v) in LUCSET and abs(v) > 1]
out["membership"] = dict(
    values_tested=len(comp_vals),
    fib_numbers_in_range=len([f for f in FIBSET if f <= maxcomp]),
    expected_fib_hits=len(comp_vals) * len([f for f in FIBSET if f <= maxcomp]) / maxcomp,
    fib_hits=fib_hits[:20], fib_hit_count=len(fib_hits),
    luc_hit_count=len(luc_hits), luc_hits=luc_hits[:20],
    K_fib=[c["N"] for c in cps if c["K"] in FIBSET],
)
print(f"membership: {len(fib_hits)} Fib hits, {len(luc_hits)} Lucas hits out of {len(comp_vals)} values "
      f"(expected Fib by density ~{out['membership']['expected_fib_hits']:.1f})")

# ---------- C. successive checkpoints ----------
def fib_recurrence_hits(key):
    xs = [c[key] for c in cps]
    return sum(1 for i in range(2, len(xs)) if xs[i] == xs[i - 1] + xs[i - 2])
def arith_hits(key):
    xs = [c[key] for c in cps]
    return sum(1 for i in range(2, len(xs)) if xs[i] == 2 * xs[i - 1] - xs[i - 2])
out["successive"] = {}
for k in ("A", "B", "C", "An", "Bn", "Cn", "K"):
    out["successive"][k] = dict(fib_recurrence=fib_recurrence_hits(k), arithmetic=arith_hits(k))
deltas_fib = 0; deltas_tot = 0; dgcd = Counter()
for i in range(1, len(cps)):
    for conv, keys in CONVS:
        ds = [cps[i][k] - cps[i - 1][k] for k in keys]
        assert sum(ds) == 0
        dgcd[math.gcd(math.gcd(abs(ds[0]), abs(ds[1])), abs(ds[2]))] += 1
        for d in ds:
            deltas_tot += 1
            if abs(d) in FIBSET and abs(d) > 1: deltas_fib += 1
out["successive"]["delta_fib_hits"] = deltas_fib
out["successive"]["delta_total"] = deltas_tot
out["successive"]["delta_gcd_top"] = dgcd.most_common(5)
print("successive: delta Fib hits", deltas_fib, "/", deltas_tot, "; delta gcd top:", dgcd.most_common(3))
print("fib-recurrence hits per component:", {k: v["fib_recurrence"] for k, v in out["successive"].items() if isinstance(v, dict)})

# ---------- D. recurrence in ratios (Mobius maps fixing phi) ----------
def mobius_hits(xk, yk):
    """r_{i+1} = 1 + 1/r_i  and  r_{i+1} = 1/(r_i - 1), exact Fraction tests."""
    h1 = h2 = 0
    for i in range(1, len(cps)):
        u0, v0 = cps[i - 1][xk], cps[i - 1][yk]
        u1, v1 = cps[i][xk], cps[i][yk]
        if 0 in (v0, v1, u0): continue
        r0, r1 = Fraction(u0, v0), Fraction(u1, v1)
        if r1 == 1 + 1 / r0: h1 += 1
        if r0 != 1 and r1 == 1 / (r0 - 1): h2 += 1
    return h1, h2
out["mobius"] = {}
for conv, keys in CONVS:
    keymap = dict(zip(("A", "B", "C"), keys))
    for (x, y) in PAIRS:
        h = mobius_hits(keymap[x], keymap[y])
        if h != (0, 0):
            out["mobius"][f"{conv}:{x}/{y}"] = h
print("mobius exact hits (only nonzero shown):", out["mobius"])

# continued fraction of the single best phi ratio overall (by quality)
bq = min(res["phi"], key=lambda p: p[7])
def cf_terms(fr, n=14):
    t = []
    x = fr
    for _ in range(n):
        a = x.numerator // x.denominator
        t.append(a)
        rem = x - a
        if rem == 0: break
        x = 1 / rem
    return t
out["best_phi_ratio_cf"] = dict(N=bq[0], pair=bq[2], conv=bq[3], u=bq[4], v=bq[5],
                                cf=cf_terms(Fraction(bq[4], bq[5])))
print("best phi ratio CF:", out["best_phi_ratio_cf"])

# ---------- E/F. residual sequences: recursion and successive-residual fractions ----------
def residual_seq(xk, yk, R):
    return [R(c[xk], c[yk]) if c[yk] != 0 else None for c in cps]
out["resid_seq"] = {}
for conv, keys in CONVS:
    keymap = dict(zip(("A", "B", "C"), keys))
    for (x, y) in PAIRS:
        seq = residual_seq(keymap[x], keymap[y], Rphi)
        # fractions from successive residuals: f_i = R_{i+1}/R_i ; test f_i in Fib-ratio set,
        # and the phi-residual of the pair (R_{i+1}, R_i)
        fibfrac = 0; unit_resid = 0; tot = 0; gcd_gt1 = 0
        fr_set = set()
        for a in range(2, 12):
            fr_set.add(Fraction(FIB[a], FIB[a - 1])); fr_set.add(Fraction(FIB[a - 1], FIB[a]))
        for i in range(1, len(seq)):
            r0, r1 = seq[i - 1], seq[i]
            if r0 is None or r1 is None or r0 == 0: continue
            tot += 1
            f = Fraction(r1, r0)
            if f in fr_set or -f in fr_set: fibfrac += 1
            if abs(Rphi(r1, r0)) == 1: unit_resid += 1
            if math.gcd(abs(r0), abs(r1)) > 1: gcd_gt1 += 1
        if tot:
            out["resid_seq"][f"{conv}:{x}/{y}"] = dict(
                pairs=tot, succ_frac_fibratio=fibfrac, succ_pair_phi_resid_eq_1=unit_resid,
                gcd_gt1=gcd_gt1)
for k, v in out["resid_seq"].items():
    print("resid_seq", k, v)

# min-residual sequence (phi): record lows and Fib/Lucas membership of the minima
mseq = [(p[0], p[1]) for p in res["phi"]]
records = []
cur = None
for n, m in mseq:
    if cur is None or m < cur:
        cur = m; records.append((n, m))
out["min_resid_records"] = records
out["min_resid_in_fib_luc"] = [(n, m) for (n, m) in mseq if m in FIBSET or m in LUCSET][:20]
print("min|Rphi| record lows:", records)
print("checkpoints where min|Rphi| is itself Fib/Lucas:", len(out["min_resid_in_fib_luc"]))

json.dump(out, open("/home/hatch/workspace/gollatzulator/residual_analysis.json", "w"), indent=1, default=str)
print("wrote residual_analysis.json")
