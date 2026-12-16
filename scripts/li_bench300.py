r"""
BENCH INSTRUMENT (not an argument) — trough envelope of lambda_Z(n) against the majorant
(n/2)*log n, to n = 300, at the two-radius standard.

Channels (as in Appendix B.4):
    f_A(s) = log s + logGamma(s/2) - (s/2) log pi      [archimedean]
    f_Z(s) = log((s-1) zeta(s))                        [pole + Euler, fused at s=1]
    lambda_X(n) = n * sum_{j=1..n} C(n-1, j-1) eta_j^X
    margin M(n) = lambda_A(n) + lambda_Z(n) = lambda_n

Accuracy is REPORTED, not assumed: everything is computed at two independent radii and the
per-n agreement is printed. Digits below the agreement are not shown.
"""
import mpmath as mp
from math import comb

DPS  = 420
NMAX = 300
M    = 4096
mp.mp.dps = DPS

def f_A(s): return mp.log(s) + mp.loggamma(s/2) - (s/2)*mp.log(mp.pi)
def f_Z(s): return mp.log((s-1)*mp.zeta(s))

def taylor(f, r):
    r = mp.mpf(r)
    w  = [mp.e**(1j*2*mp.pi*k/M) for k in range(M)]
    vals = [f(1 + r*w[k]) for k in range(M)]
    eta = [mp.mpf(0)]*(NMAX+1)
    for j in range(1, NMAX+1):
        acc = mp.mpc(0)
        for k in range(M):
            acc += vals[k] * w[(-j*k) % M]
        eta[j] = (acc/(M*r**j)).real
    return eta

def lam(eta):
    out = [mp.mpf(0)]*(NMAX+1)
    for n in range(1, NMAX+1):
        acc = mp.mpf(0)
        for j in range(1, n+1):
            acc += mp.mpf(comb(n-1, j-1))*eta[j]
        out[n] = n*acc
    return out

print(f"# dps={DPS} NMAX={NMAX} M={M}; radii 0.85 and 0.75", flush=True)
lA1, lZ1 = lam(taylor(f_A,'0.85')), lam(taylor(f_Z,'0.85'))
print("# radius 0.85 done", flush=True)
lA2, lZ2 = lam(taylor(f_A,'0.75')), lam(taylor(f_Z,'0.75'))
print("# radius 0.75 done", flush=True)

def digits(x, y):
    d = abs(x-y)
    if d == 0: return 999
    return int(-mp.log10(d/abs(x))) if x != 0 else 0

print()
print("n,lambda_A,lambda_Z,margin,majorant_half_n_log_n,lambda_Z_over_majorant,agree_digits_Z")
for n in range(1, NMAX+1):
    maj = mp.mpf(n)/2 * mp.log(n) if n > 1 else mp.mpf(0)
    ratio = (lZ1[n]/maj) if maj != 0 else mp.mpf('nan')
    print(f"{n},{mp.nstr(lA1[n],12)},{mp.nstr(lZ1[n],12)},{mp.nstr(lA1[n]+lZ1[n],12)},{mp.nstr(maj,10)},{mp.nstr(ratio,8)},{digits(lZ1[n], lZ2[n])}", flush=True)

print()
print("=== TROUGH ENVELOPE of lambda_Z (local minima) ===")
troughs = [(n, lZ1[n]) for n in range(2, NMAX) if lZ1[n] < lZ1[n-1] and lZ1[n] < lZ1[n+1]]
for n, v in troughs:
    maj = mp.mpf(n)/2*mp.log(n)
    print(f"  n={n:>4}  lambda_Z={mp.nstr(v,10):>16}  majorant=(n/2)ln n={mp.nstr(maj,8):>12}  ratio={mp.nstr(v/maj,6)}  agree_digits={digits(lZ1[n], lZ2[n])}")
print()
print("=== PEAK ENVELOPE of lambda_Z (local maxima) ===")
peaks = [(n, lZ1[n]) for n in range(2, NMAX) if lZ1[n] > lZ1[n-1] and lZ1[n] > lZ1[n+1]]
for n, v in peaks:
    maj = mp.mpf(n)/2*mp.log(n)
    print(f"  n={n:>4}  lambda_Z={mp.nstr(v,10):>16}  majorant={mp.nstr(maj,8):>12}  ratio={mp.nstr(v/maj,6)}")
print()
neg = [n for n in range(1, NMAX+1) if lZ1[n] < 0]
print(f"lambda_Z negative anywhere in 1..{NMAX}?  {neg if neg else 'NO'}")
negm = [n for n in range(1, NMAX+1) if (lA1[n]+lZ1[n]) < 0]
print(f"margin negative anywhere in 1..{NMAX}?     {negm if negm else 'NO'}")
mn = min((lA1[n]+lZ1[n], n) for n in range(1, NMAX+1))
print(f"minimum margin: lambda_{mn[1]} = {mp.nstr(mn[0],12)}")
print()
print("NOTE: an instrument, not an argument. Positivity in a finite range is not evidence of the")
print("kind the Li criterion respects.")
