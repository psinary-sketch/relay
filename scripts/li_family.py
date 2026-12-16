r"""Li channel decomposition across the seven quadratic characters chi_d,
d in {-3,-2,-1,2,3,6,-6}  (fundamental discriminants -3,-8,-4,8,12,24,-24).

Completed: Lambda(s,chi) = (q/pi)^((s+a)/2) Gamma((s+a)/2) L(s,chi),  a = parity.
Channels at s=1 (L(s,chi) analytic AND nonzero there -- no pole for chi nonprincipal,
so unlike zeta the Euler channel stands ALONE, unfused from any pole channel):
  f_A(s) = ((s+a)/2) log(q/pi) + logGamma((s+a)/2)     [archimedean]
  f_L(s) = log L(s,chi)                                 [pure Euler channel]
lambda_n(chi) = n * sum_j C(n-1,n-j) eta_j, eta_j = Taylor coeffs of f at s=1.
Coefficients via one circle of M evaluations (spectral accuracy), radius r.
Validation: same pipeline on zeta reproduces Keiper.
"""
import mpmath as mp
from math import comb

mp.mp.dps = 30
NMAX = 30
M = 128
r = mp.mpf('0.5')

# ---------- Kronecker symbol ----------
def kronecker(D, n):
    if n == 0: return 1 if abs(D) == 1 else 0
    result = 1
    if n < 0:
        n = -n
        if D < 0: result = -result
    # factor out 2s
    while n % 2 == 0:
        n //= 2
        m = D % 8
        if m in (1, 7): pass
        elif m in (3, 5): result = -result
        else: return 0   # D even
    if n == 1: return result
    # now n odd > 1: Jacobi via factorization-free reciprocity loop
    a = D % n
    while a != 0:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): result = -result
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: result = -result
        a = a % n
    return result if n == 1 else 0

# discriminant map for the seven d
DISC = {-3: -3, -2: -8, -1: -4, 2: 8, 3: 12, 6: 24, -6: -24}

def L_chi(s, D):
    q = abs(D)
    tot = mp.mpc(0)
    for k in range(1, q+1):
        c = kronecker(D, k)
        if c:
            tot += c * mp.zeta(s, mp.mpf(k)/q)
    return q**(-s) * tot

# ---------- circle Taylor coefficients ----------
def circle_coeffs(f, order, radius, Mpts):
    vals = [f(1 + radius*mp.expjpi(mp.mpf(2*m)/Mpts)) for m in range(Mpts)]
    etas = []
    for j in range(1, order+1):
        s = mp.fsum(vals[m]*mp.expjpi(mp.mpf(-2*j*m)/Mpts) for m in range(Mpts))
        etas.append(mp.re(s/(Mpts*radius**j)))
    return etas

def lam(eta, n):
    return n * mp.fsum(comb(n-1, n-j)*eta[j-1] for j in range(1, n+1))

# ---------- validation on zeta ----------
logpi = mp.log(mp.pi)
zA = lambda s: mp.log(s) + mp.loggamma(s/2) - (s/2)*logpi
zZ = lambda s: mp.log((s-1)*mp.zeta(s))
eA = circle_coeffs(zA, NMAX, r, M)
eZ = circle_coeffs(zZ, NMAX, r, M)
l1 = lam(eA,1)+lam(eZ,1); l2 = lam(eA,2)+lam(eZ,2)
print(f"validation (zeta, FFT pipeline): lambda_1={float(l1):.10f} (0.0230957090), lambda_2={float(l2):.10f} (0.0923457352)")

# ---------- seven characters ----------
ds = [-3, -2, -1, 2, 3, 6, -6]
chan = {}
for d in ds:
    D = DISC[d]; q = abs(D); a = 1 if D < 0 else 0
    fA = lambda s, q=q, a=a: ((s+a)/2)*mp.log(mp.mpf(q)/mp.pi) + mp.loggamma((s+a)/2)
    fL = lambda s, D=D: mp.log(L_chi(s, D))
    etaA = circle_coeffs(fA, NMAX, r, M)
    etaL = circle_coeffs(fL, NMAX, r, M)
    chan[d] = (etaA, etaL)
    print(f"chi_{d}: D={D}, q={q}, parity a={a}, L(1)={float(mp.re(L_chi(1,D))):.6f} -- coeffs done")

# ---------- tables ----------
show_n = [1, 2, 3, 5, 8, 12, 20, 30]
print(f"\nPER-CHARACTER Li coefficients: total lambda_n(chi_d)  [Li criterion: >=0 iff GRH(chi)]")
print("  n | " + " | ".join(f"d={d:>3}" for d in ds))
for n in show_n:
    row = []
    for d in ds:
        eA_, eL_ = chan[d]
        row.append(float(lam(eA_,n)+lam(eL_,n)))
    print(f"{n:>3} | " + " | ".join(f"{v:>8.4f}" for v in row))

print(f"\nEULER CHANNEL ONLY: lambda_L(n, chi_d)")
print("  n | " + " | ".join(f"d={d:>3}" for d in ds))
allpos = True
for n in show_n:
    row = []
    for d in ds:
        v = float(lam(chan[d][1], n)); row.append(v)
    print(f"{n:>3} | " + " | ".join(f"{v:>8.4f}" for v in row))
for n in range(1, NMAX+1):
    for d in ds:
        if float(lam(chan[d][0],n)+lam(chan[d][1],n)) < 0: allpos=False
print(f"\nall totals positive for n<=30, all seven characters: {allpos}")

# ---------- Fano line structure ----------
FANO = [(-1,-2,2), (-1,-3,3), (-1,6,-6), (-2,-3,6), (-2,3,-6), (2,-3,-6), (2,3,6)]
import itertools
print(f"\nFANO LINE SUMS of Euler channels, S_line(n) = sum of lambda_L over the 3 characters of each line")
print("  n | " + " | ".join(f"{t}" for t in FANO))
for n in show_n:
    sums = [float(sum(lam(chan[d][1],n) for d in line)) for line in FANO]
    print(f"{n:>3} | " + " | ".join(f"{v:>12.5f}" for v in sums))

print(f"\nline-vs-nonline discrimination at each n: mean|S| lines vs mean|S| of the 28 non-line triples")
for n in show_n:
    lv = [float(sum(lam(chan[d][1],n) for d in line)) for line in FANO]
    nl = [float(sum(lam(chan[d][1],n) for d in t)) for t in itertools.combinations(ds,3) if t not in FANO and tuple(sorted(t,key=ds.index)) not in [tuple(sorted(l,key=ds.index)) for l in FANO]]
    import statistics
    print(f"  n={n:>2}: lines mean={statistics.mean(lv):>10.5f} sd={statistics.pstdev(lv):>9.5f} | non-lines mean={statistics.mean(nl):>10.5f} sd={statistics.pstdev(nl):>9.5f}")

# grand sum: all seven = Dedekind zeta of Q(zeta_24) over zeta relation
print(f"\nGRAND SUM over all 7 Euler channels (relates to zeta_(Q(zeta24))/zeta channel):")
for n in show_n:
    print(f"  n={n:>2}: sum_d lambda_L = {float(sum(lam(chan[d][1],n) for d in ds)):>12.6f}   (zeta's own lambda_Z = {float(lam(eZ,n)):>10.6f})")
