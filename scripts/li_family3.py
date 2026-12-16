r"""Third-moment Fano test: the 2-(7,3,1) design property makes moments of
degree <=2 identical between line-sums and non-line-sums for ANY point values
(pair frequency 1/7 in both families). The incidence geometry is 2-dark.
First possible signal: third moment / triple products. Test it on lambda_L."""
import json, itertools, statistics
import mpmath as mp
from math import comb

mp.mp.dps = 30
data = json.load(open('family_etas.json'))
ds = [-3,-2,-1,2,3,6,-6]
chan = {int(d): ([mp.mpf(x) for x in v[0]], [mp.mpf(x) for x in v[1]]) for d, v in data.items()}
def lam(eta, n): return n * mp.fsum(comb(n-1, n-j)*eta[j-1] for j in range(1, n+1))

FANO = [frozenset(t) for t in [(-1,-2,2),(-1,-3,3),(-1,6,-6),(-2,-3,6),(-2,3,-6),(2,-3,-6),(2,3,6)]]
lines = [t for t in itertools.combinations(ds,3) if frozenset(t) in FANO]
nonlines = [t for t in itertools.combinations(ds,3) if frozenset(t) not in FANO]

print("TRIPLE-PRODUCT test: mean of x_a*x_b*x_c over lines vs non-lines, x = lambda_L(n,.)")
print(f"{'n':>3} {'lines mean prod':>16} {'nonlines mean prod':>19} {'diff':>10}")
diffs = []
for n in range(1, 31):
    x = {d: float(lam(chan[d][1], n)) for d in ds}
    lp = statistics.mean(x[a]*x[b]*x[c] for (a,b,c) in lines)
    np_ = statistics.mean(x[a]*x[b]*x[c] for (a,b,c) in nonlines)
    diffs.append(lp - np_)
    if n in (1,2,3,5,8,12,20,30):
        print(f"{n:>3} {lp:>16.6f} {np_:>19.6f} {lp-np_:>10.6f}")
pos = sum(1 for v in diffs if v > 0)
print(f"\nsign of (line - nonline) triple-product difference over n=1..30: {pos} positive / {30-pos} negative")
print(f"mean difference: {statistics.mean(diffs):.6f}; mean |lambda_L| scale ~ {statistics.mean(abs(float(lam(chan[d][1],n))) for d in ds for n in range(1,31)):.4f}")

# also: third central moment (skewness direction) of the SUM distributions
print(f"\nthird central moment of line-sums vs non-line-sums:")
for n in (1,5,12,20,30):
    x = {d: float(lam(chan[d][1], n)) for d in ds}
    lv = [x[a]+x[b]+x[c] for (a,b,c) in lines]
    nl = [x[a]+x[b]+x[c] for (a,b,c) in nonlines]
    m3 = lambda v: statistics.mean((s-statistics.mean(v))**3 for s in v)
    print(f"  n={n:>2}: lines m3={m3(lv):>12.6f}   nonlines m3={m3(nl):>12.6f}")
