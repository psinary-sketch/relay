r"""Corrected Fano test: dispersion of line-sums vs non-line triple sums,
plus per-character positivity margins. Mean equality is FORCED by 3-regularity
(each point on 3 of 7 lines; each point in 15 of 35 triples; both means = (3/7)*S),
so the structural signal, if any, lives in the second moment."""
import mpmath as mp
from math import comb
import itertools, statistics, json

mp.mp.dps = 30
NMAX = 30; M = 128; r = mp.mpf('0.5')

def kronecker(D, n):
    if n == 0: return 1 if abs(D)==1 else 0
    result = 1
    if n < 0:
        n = -n
        if D < 0: result = -result
    while n % 2 == 0:
        n //= 2
        m = D % 8
        if m in (1,7): pass
        elif m in (3,5): result = -result
        else: return 0
    if n == 1: return result
    a = D % n
    while a != 0:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3,5): result = -result
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: result = -result
        a = a % n
    return result if n == 1 else 0

DISC = {-3:-3, -2:-8, -1:-4, 2:8, 3:12, 6:24, -6:-24}
def L_chi(s, D):
    q = abs(D); tot = mp.mpc(0)
    for k in range(1, q+1):
        c = kronecker(D, k)
        if c: tot += c * mp.zeta(s, mp.mpf(k)/q)
    return q**(-s) * tot

def circle_coeffs(f, order, radius, Mpts):
    vals = [f(1 + radius*mp.expjpi(mp.mpf(2*m)/Mpts)) for m in range(Mpts)]
    return [mp.re(mp.fsum(vals[m]*mp.expjpi(mp.mpf(-2*j*m)/Mpts) for m in range(Mpts))/(Mpts*radius**j)) for j in range(1, order+1)]

def lam(eta, n): return n * mp.fsum(comb(n-1, n-j)*eta[j-1] for j in range(1, n+1))

ds = [-3,-2,-1,2,3,6,-6]
chan = {}
for d in ds:
    D = DISC[d]; q = abs(D); a = 1 if D < 0 else 0
    fA = lambda s, q=q, a=a: ((s+a)/2)*mp.log(mp.mpf(q)/mp.pi) + mp.loggamma((s+a)/2)
    fL = lambda s, D=D: mp.log(L_chi(s, D))
    chan[d] = (circle_coeffs(fA, NMAX, r, M), circle_coeffs(fL, NMAX, r, M))
json.dump({str(d): [[str(x) for x in chan[d][0]],[str(x) for x in chan[d][1]]] for d in ds}, open('family_etas.json','w'))
print("coefficients computed and saved.")

# positivity margins per character
print("\nper-character minimum of lambda_n over n=1..30 (Li margin):")
for d in ds:
    vals = [float(lam(chan[d][0],n)+lam(chan[d][1],n)) for n in range(1,NMAX+1)]
    mn = min(vals); print(f"  d={d:>3}: min lambda = {mn:>9.5f} at n={vals.index(mn)+1}  (all positive: {mn>0})")

FANO = [frozenset(t) for t in [(-1,-2,2),(-1,-3,3),(-1,6,-6),(-2,-3,6),(-2,3,-6),(2,-3,-6),(2,3,6)]]
lines, nonlines = [], []
for t in itertools.combinations(ds,3):
    (lines if frozenset(t) in FANO else nonlines).append(t)
print(f"\ntriples: {len(lines)} lines, {len(nonlines)} non-lines (should be 7 / 28)")

print(f"\nDISPERSION test (means are design-forced equal; signal would be in sd):")
print(f"{'n':>3} {'sd(lines)':>10} {'sd(nonlines)':>12} {'ratio':>7}")
ratios = []
for n in range(1, NMAX+1):
    lv = [float(sum(lam(chan[d][1],n) for d in t)) for t in lines]
    nl = [float(sum(lam(chan[d][1],n) for d in t)) for t in nonlines]
    s1, s2 = statistics.pstdev(lv), statistics.pstdev(nl)
    ratios.append(s1/s2 if s2 else float('nan'))
    if n in (1,2,3,5,8,12,20,30):
        print(f"{n:>3} {s1:>10.5f} {s2:>12.5f} {s1/s2:>7.3f}")
print(f"\nsd-ratio over n=1..30: mean={statistics.mean(ratios):.3f}, sd={statistics.pstdev(ratios):.3f}")
print("(ratio ~1 = no Fano second-moment signal; systematically <1 = line-cancellation; >1 = line-coherence)")

# Dedekind consistency check for one line: zeta_{Q(sqrt d1, sqrt d2)} channel = zZ + sum of the 3 L-channels
zZ = circle_coeffs(lambda s: mp.log((s-1)*mp.zeta(s)), NMAX, r, M)
line = (-1,-2,2)
print(f"\nDedekind factorization consistency, line {line} (biquadratic Q(i, sqrt2)):")
for n in (1,5,12,30):
    lhs = float(lam(zZ,n) + sum(lam(chan[d][1],n) for d in line))
    print(f"  n={n:>2}: zeta-channel + line-sum = {lhs:>10.5f}   [= Euler channel of zeta_K, K=Q(zeta_8); identity by L-factorization]")
