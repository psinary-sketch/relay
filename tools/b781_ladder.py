# -*- coding: utf-8 -*-
"""b781_ladder.py -- (R391)(4): THE REGISTRATION b779 COMMITTED ALONE (data/b779_registrations.txt, relay e5295927, sha256 opening
2e6c76ebabe75630), H-LADDER AND H-ONSET-FULL, COMPUTED: the Weil form S = P - PR + A (data/b709_grid.txt :3) on the log-Fourier family of a
window, the even and the odd sector apart, for three objects -- zeta; Q0 (x^2 + xy + 6y^2); zeta_K for K = Q(sqrt -23) with Q0's pole and
archimedean terms -- each eigenvalue read in balls as NEGATIVE BEYOND ITS BOUND, POSITIVE BEYOND ITS BOUND or UNDECIDED.

### UNTRACKED WRITE: data/b781_ladder_units.jsonl

### THE FAMILY AND THE MATRIX, as Andrews, Connes and La Gatta give it (arXiv:2611.13129v1, Appendix D, pages 54-55; b779's SRC-U9, read at
### the seat from its bytes, 674,499 bytes, sha256 6a48849465a22705): L = log lambda^2, V_n(u) = L^(-1/2) e^(2 pi i n log(lambda u) / L) on
### [1/lambda, lambda], T_nm = QW(V_n, V_m) = Psi(omega_nm), Psi = W02 - WR - SUM_p Wp acting on functions of y in [0, L]:
###   omega_nm(y) = (s_m(y) - s_n(y)) / (pi (n - m)) (n != m), omega_nn(y) = 2 (1 - y/L) cos(w_n y), s_k(y) = sin(w_k y), w_k = 2 pi k / L;
###   T_nm = (G(m) - G(n)) / (pi (n - m)) for n != m, G(k) = Psi[s_k] (G(-k) = -G(k)); T_nn = D(|n|) = Psi[omega_nn];
###   the sectors: E_00 = T_00, E_0j = sqrt2 T_0j, E_ij = T_ij + T_i,-j ; O_ij = T_ij - T_i,-j (i, j >= 1); sizes N + 1 and N.
### W02[w] = INT_0^L w(y) 2 cosh(y/2) dy (the pole term P); Wp[w] = SUM_{n <= lambda^2} weight(n) n^(-1/2) w(log n) (the prime side PR);
### WR the archimedean term (A = -WR). At zeta (Gamma_R(s) = pi^(-s/2) Gamma(s/2)) the source's closed forms, with beta_r = 2r + 1/2:
###   WR[s_k] = (1/2) Im psi(1/4 + i w/2) - SUM_r w lambda^(-2 beta_r) / (beta_r^2 + w^2);
###   WR[omega_nn] = log 4pi + gamma - log((lambda^2 + 1)/(lambda^2 - 1)) + 2K + 2 Delta(n), K = INT_0^L (e^(y/2) - 1)/(2 sinh y) dy,
###   Delta(n) = (1/2) Re[psi(1/4) - psi(1/4 - i w/2)] - (1/(4L)) Re psi'(1/4 - i w/2) + SUM_r lambda^(-2 beta_r) [Re (beta_r - i w)^-2 / L + 1/beta_r];
###   W02[s_k] = Im[(lambda - 1)/(1/2 + i w) + (1/lambda - 1)/(-1/2 + i w)], W02[omega_nn] = 2 Re[J(1/2 + i w) + J(-1/2 + i w)],
###   J(sigma) = INT_0^L (1 - y/L) e^(sigma y) dy = -1/sigma + (e^(sigma L) - 1)/(L sigma^2), e^(sigma L) = lambda^(2 Re sigma).
### At Q0 and zeta_K (Lambda(s) = (sqrt 23 / 2 pi)^s Gamma(s) Z(s), Gamma(s) (2 pi)^(-s) 2 = Gamma_R(s) Gamma_R(s + 1)): WR_Q = WR (the
### Gamma_R(s) part, as at zeta) + WR3 (the Gamma_R(s + 1) part) - (1/2) log 23 w(0) -- derived at the seat from the bracket b694 uses
### (tools/b694_witness_terms.py bracket :362, A = (1/2pi) INT k^(r) [2 Re psi(1/2 + ir) + log 23 - 2 log 2pi] dr) and tested against it
### (test T4); WR3 the same closed forms with 1/4 replaced by 3/4 and beta_r by 2r + 3/2, and K by K3 = INT_0^L (e^(-y/2) - 1)/(2 sinh y) dy;
### K = [log(1 + x) + atan x - (1/2) log(1 + x^2)] and K3 = [log(1 + x) - (1/2) log(1 + x^2) - atan x], each from x = 1/lambda to 1.
### THE WEIGHTS, imported unedited: zeta's Lambda(n) (b694 lambda_z), Q0's Lambda_Q(n) (b694 lambda_q, b325's inversion; its cache by nmax
### emptied before each call so the values are computed at the run's precision), zeta_K's Lambda(n)(1 + chi(n)) with chi = (-23 / n) by
### b723's Jacobi route (b723 chi_table, Euler's criterion beside it at every n). The term at n = lambda^2 is zero exactly (s_k(L) = 0 and
### 1 - log n / L = 0) and is not summed. Each series is summed to a term bound below 2^-(prec + 16), the rest a ball.
### THE READING, in balls: the inertia of S - tI by its LDL^T in balls, no pivoting (Sylvester's law): every pivot's ball clear of 0 gives the
### number of eigenvalues below t exactly; a pivot whose ball holds 0 leaves the inertia undecided at t. NEGATIVE BEYOND ITS BOUND: the
### eigenvalues below 0 (or below -eps where the inertia at 0 is undecided, eps = 2^-(7 prec / 8)); UNDECIDED: those in [-eps, eps) then;
### POSITIVE BEYOND ITS BOUND: the rest. THE COUNT below t = 10^-2: the eigenvalues below t less the negative and the undecided ones (those
### against t undecided printed apart). THE LEAST EIGENVALUE as a ball: inverse iteration on the midpoints from a shift below it, its
### Rayleigh quotient mu (a rigorous upper bound, the vector exact), then [mu - delta, mu + delta] certified by the inertia at both ends.
### THE CONTROLS, in the registration's order, each printed AS WANTED or NOT AS WANTED before the next is begun ((R391)(4)(c), (d)):
###   (C1) zeta at N = 240: -log of the least eigenvalue at lambda^2 = 5 (even 39.219, odd 32.214) and 9 (even 86.488) to the digits the
###        source prints (its Table 1, page 16), and the counts below 10^-2 4/3 at 5 and 8/7 at 9 (its Table 3, page 20);
###   (C2) Q0's three terms by this tool's own pole term, prime sum and archimedean integral (its own bracket, b696's tail ball imported) on
###        b709's two functions and their sum at mid929_937 (rho0's family), against b709's banked units (the units data/b723_zetak.txt (C1)
###        read) within the sum of the two radii, and S against the figures data/b723_zetak.txt (C1) prints;
###   (C3) Q0 at lambda^2 = 1024, N = 240: an eigenvalue NEGATIVE BEYOND ITS BOUND.
### A route of Q0 or zeta_K on the family is refused until C1 and C2 stand AS WANTED in the units file. No zero of any object is computed.
### Routes (each its own foreground call): test ; c1 ; c2 ; c3 ; run <obj> <N> [x2] <lambda^2 ...> ; sign <N> <lambda^2 ...> ; status ; bank.
### REV 2 (b781, after the first runs at N = 240, committed before any run of it): the least eigenvalue from numpy's eigenvector of the
### midpoints with 12 inverse iterations (rev 1 left close-clustered least eigenvalues NOT CERTIFIED); `run ... x2` the repeat of (4)(f) at
### twice the precision (zeta read UNDECIDED from lambda^2 = 22 at rev 1, the LDL^T's radii outgrowing 788 bits by its 74th pivot); the
### reading from the highest-precision current unit of each window, at N = 240 and N = 480, the forced line window by window (rev 1 counted
### an undecided window among those with no negative read); a unit of rev 1 read as not run, the controls read again at rev 2, and the
### bank printing rev 1's units beside rev 2's with their counts compared. Tests T9 and T10 added for the two repairs.
### Written by the Write tool at b781; it writes its units file and the three banks of (4)(h): data/b781_ladder_controls.txt,
### data/b781_ladder.txt and data/b781_ladder_reading.txt. Every figure a ball (python-flint). Nothing here proves RH or GRH.
"""
import io
import json
import math
import os
import sys
import time

from flint import acb, arb, ctx, fmpq

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D, T = os.path.join(ROOT, 'data'), os.path.join(ROOT, 'tools')
sys.path.insert(0, T)
NL = chr(10)
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

import b694_witness_terms as W    # noqa: E402  ### Lambda (lambda_z), Lambda_Q (lambda_q), the bracket (test T4): imported unedited
import b723_zetak as Z            # noqa: E402  ### chi = (-23 / n) by the Jacobi route with Euler's criterion beside it: imported unedited

ACT = 'b781'
UNITS = os.path.join(D, '%s_ladder_units.jsonl' % ACT)
COUNT_WINDOWS = (5, 9, 13, 22, 24, 28, 32, 36, 40, 50)      # ### the registration :32, the source's Table 3
SIGN_WINDOWS = (100, 150, 200, 300, 500, 700, 900, 1024)     # ### the registration :32-:33, for the sign alone at N = 240
OBJS = ('zeta', 'q0', 'zetak')
SECTORS = ('even', 'odd')
T_COUNT = fmpq(1, 100)                                       # ### the threshold 10^-2
PREC_BASE, PREC_SLOPE, PREC_CAP = 128, 30, 50                # ### the precision rule, printed with each run: 128 + 30 min(lambda^2, 50) bits
C1_LOG = {(5, 'even'): '39.219', (5, 'odd'): '32.214', (9, 'even'): '86.488'}   # ### the source's Table 1 (page 16), N = 240
C1_COUNT = {(5, 'even'): 4, (5, 'odd'): 3, (9, 'even'): 8, (9, 'odd'): 7}         # ### the source's Table 3 (page 20), below 10^-2
B723_C1 = (('C', '1.2275841785183', '5.58e-30'), ('N', '10.903117471824', '4.33e-23'), ('CN', '19.616574839973', '4.33e-23'))   # ### data/b723_zetak.txt :7-:9
DQ = 23
REV = 2   # ### b781, after the first runs at N = 240 (relay 0de2b9b1's tool, units at rev 1): the least eigenvalue's route and the reading repaired


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def prec_of(l2, mult=1):
    return mult * (PREC_BASE + PREC_SLOPE * min(int(l2), PREC_CAP))


def bs(x):
    """a ball as [mid, rad] strings, the mid to the digits of the current precision."""
    if x.is_nan():
        return ['nan', 'inf']
    return [x.mid().str(int(ctx.prec * 0.30103) + 5, radius=False), x.rad().str(5, radius=False)]


def bl(p):
    return arb(p[0], p[1])


def fmt(x, n=12):
    """a ball as 'mid +- rad': the mid to n digits, the radius the ball's own (not the radius of the printed decimal)."""
    if x is None:
        return 'NONE'
    try:
        return '%s +- %s' % (x.mid().str(n, radius=False), x.rad().str(3, radius=False))
    except Exception:
        return str(x)


def all_units():
    """every unit of the units file in its order, superseded ones included."""
    out = []
    if os.path.exists(UNITS):
        for l in io.open(UNITS, encoding='utf-8'):
            if l.strip():
                out.append(json.loads(l))
    return out


def units():
    """the last unit of each key (a later line stands in place of an earlier one)."""
    U = {}
    for u in all_units():
        U[tuple(u['key'])] = u
    return U


def cur(U, key):
    """### REV 2 (b781, after the first runs at N = 240): a unit of this revision, or None. A control or run unit of an earlier revision is
    read as not run by every route and by the reading, so that each control is read again on the route its runs take ((R391)(4)(c))."""
    u = U.get(tuple(key))
    return u if (u is not None and u.get('rev', 1) == REV) else None


def best(U, obj, l2, N):
    """the current unit of (obj, lambda^2, N) at the highest precision run: the repeat at twice the precision of (4)(f) where it was run."""
    ks = [k for k in U if k[0] == 'run' and k[1] == obj and k[2] == int(l2) and k[3] == int(N) and cur(U, k)]
    return U[max(ks, key=lambda k: k[4])] if ks else None


def put_unit(u):
    u['rev'] = REV
    u['at'] = utc()
    with open(UNITS, 'ab') as fh:
        fh.write((json.dumps(u, ensure_ascii=False) + NL).encode('utf-8'))


# ================================================================================ THE WEIGHTS
def weights(obj, nmax):
    """weight(n) for n <= nmax at the current precision: Lambda (zeta), Lambda_Q (q0), Lambda (1 + chi) (zetak)."""
    if obj == 'zeta':
        return W.lambda_z(nmax)
    if obj == 'q0':
        W._LQ.pop(nmax, None)   # ### b694 caches by nmax alone; the entry dropped so the values are computed at this precision (its source unedited)
        return W.lambda_q(nmax)[0]
    if obj == 'zetak':
        lz = W.lambda_z(nmax)
        chi, bad = Z.chi_table(nmax)
        if bad:
            raise ValueError('chi: the two routes disagree at %s' % bad[:5])
        return [lz[n] * (1 + chi[n]) for n in range(nmax + 1)]
    raise KeyError(obj)


# ================================================================================ THE WINDOW AND THE CLOSED FORMS
class Window(object):
    def __init__(self, l2):
        self.l2 = int(l2)
        self.lam2 = arb(self.l2)
        self.lam = self.lam2.sqrt()
        self.L = self.lam2.log()
        self.nmax = self.l2           # ### n <= lambda^2; n = lambda^2 itself contributes zero and is skipped in the sums

    def w(self, k):
        return 2 * arb.pi() * k / self.L


def _series(win, beta0, f, coef):
    """SUM_{r >= 0} f(beta_r), beta_r = beta0 + 2r, where |f(beta)| <= coef lambda^(-2 beta) = coef (lambda^2)^-beta; summed while the bound
    is above 2^-(prec + 16); the rest, at most coef (lambda^2)^-beta_R / (1 - lambda^-4), added as a ball."""
    l2f = math.log2(win.l2)
    R = int(math.ceil(((ctx.prec + 16 + max(0.0, math.log2(max(float(coef.mid()), 1e-300)))) / l2f - float(beta0)) / 2.0)) + 1
    tot = arb(0)
    for r in range(max(R, 1)):
        tot += f(arb(beta0) + 2 * r)
    tail = coef * win.lam2 ** (-(arb(beta0) + 2 * R)) / (1 - win.lam2 ** -2)
    return tot + arb(0, 1) * tail


def K_of(win, a):
    """K (a = 1/4) and K3 (a = 3/4) in closed form, x from 1/lambda to 1."""
    def F(x):
        if a == fmpq(1, 4):
            return (1 + x).log() + x.atan() - (1 + x * x).log() / 2
        return (1 + x).log() - (1 + x * x).log() / 2 - x.atan()
    return F(arb(1)) - F(1 / win.lam)


def w02_s(win, k):
    w = win.w(k)
    half = arb(1) / 2
    return ((win.lam - 1) / acb(half, w) + (1 / win.lam - 1) / acb(-half, w)).imag


def w02_d(win, n):
    w = win.w(n)
    half = arb(1) / 2

    def J(sre, e):
        s = acb(sre, w)
        return -1 / s + (e - 1) / (win.L * s * s)
    return 2 * (J(half, win.lam) + J(-half, 1 / win.lam)).real


class Arch(object):
    """the archimedean closed forms at one window for one a (1/4: Gamma_R(s); 3/4: Gamma_R(s + 1)), psi and psi' held per k."""

    def __init__(self, win, a):
        self.win, self.a = win, fmpq(a)
        self.K = K_of(win, self.a)
        self.psi_a = acb(arb(self.a)).digamma()
        self.const = (4 * arb.pi()).log() + arb.const_euler() - ((win.lam2 + 1) / (win.lam2 - 1)).log()
        self._c = {}

    def _psi(self, k):
        if k not in self._c:
            z = acb(arb(self.a), self.win.w(k) / 2)
            self._c[k] = (z.digamma(), acb(2).zeta(z))   # ### psi(a + i w/2) and psi'(a + i w/2) = zeta(2, a + i w/2)
        return self._c[k]

    def s(self, k):
        """WR_a[s_k] = (1/2) Im psi(a + i w/2) - SUM_r w lambda^(-2 beta_r) / (beta_r^2 + w^2), beta_r = 2a + 2r."""
        w = self.win.w(k)
        ps, _ = self._psi(k)
        ser = _series(self.win, 2 * arb(self.a), lambda b: w * self.win.lam2 ** (-b) / (b * b + w * w), arb(1))
        return ps.imag / 2 - ser

    def d(self, n):
        """WR_a[omega_nn] = log 4pi + gamma - log((l2 + 1)/(l2 - 1)) + 2 K_a + 2 Delta_a(n)."""
        w = self.win.w(n)
        L = self.win.L
        ps, ps1 = self._psi(n)
        # ### psi(a - i w/2) = conj psi(a + i w/2): its real part is psi(a + i w/2)'s; likewise psi'
        delta = (self.psi_a.real - ps.real) / 2 - ps1.real / (4 * L)
        delta += _series(self.win, 2 * arb(self.a), lambda b: self.win.lam2 ** (-b) * ((1 / (acb(b, -w) ** 2)).real / L + 1 / b), 4 / L + 2)
        return self.const + 2 * self.K + 2 * delta


def wp_s(win, k, wts):
    w = win.w(k)
    tot = arb(0)
    for n in range(2, win.nmax):
        if not wts[n].is_zero():
            tot += wts[n] / arb(n).sqrt() * (w * arb(n).log()).sin()
    return tot


def wp_d(win, k, wts):
    w = win.w(k)
    tot = arb(0)
    for n in range(2, win.nmax):
        if not wts[n].is_zero():
            ln = arb(n).log()
            tot += wts[n] / arb(n).sqrt() * 2 * (1 - ln / win.L) * (w * ln).cos()
    return tot


def gd(win, obj, N, wts=None):
    """G(k), k = 1..N, and D(n), n = 0..N, for the object: Psi = W02 - WR_obj - Wp_obj."""
    if wts is None:
        wts = weights(obj, win.nmax)
    A1 = Arch(win, fmpq(1, 4))
    A3 = Arch(win, fmpq(3, 4)) if obj in ('q0', 'zetak') else None
    log23 = arb(DQ).log()
    G = [arb(0)] * (N + 1)
    Dd = [arb(0)] * (N + 1)
    for k in range(1, N + 1):
        wr = A1.s(k) + (A3.s(k) if A3 else 0)
        G[k] = w02_s(win, k) - wr - wp_s(win, k, wts)
    for n in range(0, N + 1):
        wr = A1.d(n) + ((A3.d(n) - log23) if A3 else 0)
        Dd[n] = w02_d(win, n) - wr - wp_d(win, n, wts)
    return G, Dd


def sectors(G, Dd, N):
    """the even (N + 1) and odd (N) sector matrices from G and D (the source's sector formulas)."""
    pi = arb.pi()
    r2 = arb(2).sqrt()

    def T(n, m):
        if n == m:
            return Dd[abs(n)]
        gm = G[m] if m >= 0 else -G[-m]
        gn = G[n] if n >= 0 else -G[-n]
        return (gm - gn) / (pi * (n - m))
    E = [[None] * (N + 1) for _ in range(N + 1)]
    O = [[None] * N for _ in range(N)]
    E[0][0] = Dd[0]
    for j in range(1, N + 1):
        E[0][j] = E[j][0] = r2 * T(0, j)
    for i in range(1, N + 1):
        for j in range(i, N + 1):
            t1, t2 = T(i, j), T(i, -j)
            E[i][j] = E[j][i] = t1 + t2
            O[i - 1][j - 1] = O[j - 1][i - 1] = t1 - t2
    return E, O


# ================================================================================ THE INERTIA AND THE LEAST EIGENVALUE IN BALLS
def ldl(A, t=0):
    """LDL^T of A - tI in balls, no pivoting: (d, Lw, k) with d the pivots, Lw the unit lower factor, k the first pivot whose ball holds 0
    (None where every pivot is clear of 0)."""
    n = len(A)
    t = arb(t)
    d = [None] * n
    Lw = [[arb(0)] * n for _ in range(n)]
    Wm = [[None] * n for _ in range(n)]   # ### Wm[i][j] = L[i][j] d[j]
    for k in range(n):
        Lk, Wk = Lw[k], Wm[k]
        s = A[k][k] - t
        for j in range(k):
            s -= Lk[j] * Wk[j]
        d[k] = s
        if s.contains(0):
            return d, Lw, k
        inv = 1 / s
        for i in range(k + 1, n):
            Li = Lw[i]
            s2 = A[i][k]
            for j in range(k):
                s2 -= Li[j] * Wk[j]
            Wm[i][k] = s2
            Li[k] = s2 * inv
        Wk[k] = s
    return d, Lw, None


def inertia(A, t=0):
    """the number of eigenvalues of A below t, or None where a pivot's ball holds 0."""
    d, _Lw, k = ldl(A, t)
    if k is not None:
        return None
    return sum(1 for x in d if x < 0)


def sign_counts(A, prec):
    """(negative, undecided, eps): the eigenvalues read NEGATIVE BEYOND ITS BOUND and UNDECIDED; eps 0 where the inertia at 0 is decided."""
    n0 = inertia(A, 0)
    if n0 is not None:
        return n0, 0, None
    eps = arb(2) ** (-(7 * prec) // 8)
    lo, hi = inertia(A, -eps), inertia(A, eps)
    if lo is None or hi is None:
        return (lo if lo is not None else 0), None, eps
    return lo, hi - lo, eps


def _solve_mid(d, Lw, b):
    n = len(b)
    y = list(b)
    for i in range(n):
        s = y[i]
        Li = Lw[i]
        for j in range(i):
            s -= Li[j] * y[j]
        y[i] = arb(s.mid())
    for i in range(n):
        y[i] = arb((y[i] / d[i]).mid())
    for i in range(n - 1, -1, -1):
        s = y[i]
        for j in range(i + 1, n):
            s -= Lw[j][i] * y[j]
        y[i] = arb(s.mid())
    return y


def rayleigh(A, x):
    n = len(x)
    Ax = [sum((A[i][j] * x[j] for j in range(n)), arb(0)) for i in range(n)]
    return sum((x[i] * Ax[i] for i in range(n)), arb(0)) / sum((x[i] * x[i] for i in range(n)), arb(0))


def numpy_least(A):
    """numpy's least eigenvalue of the midpoints, the largest in modulus, and the least one's eigenvector (double precision, a start only)."""
    import numpy as np
    M = np.array([[float(A[i][j].mid()) for j in range(len(A))] for i in range(len(A))])
    ev, V = np.linalg.eigh(M)
    return float(ev[0]), float(np.max(np.abs(ev))), [float(v) for v in V[:, 0]]


def least(A, prec, neg, und):
    """(ball or None, mu, shift): the least eigenvalue certified in [mu - delta, mu + delta], mu the Rayleigh quotient (an upper bound).
    REV 2: the start vector numpy's eigenvector of the midpoints for the least eigenvalue (rev 1 started from the vector of ones); the shift
    just below numpy's estimate where some eigenvalue is read negative or undecided (as at rev 1), and, where none is, just below that
    estimate when it stands clear of double precision's noise (above 1e-8 of the largest), else 0 (as at rev 1); 12 inverse iterations in
    place of 6. At rev 1 a positive matrix whose least eigenvalues lie close took the shift 0 and six steps from the vector of ones, which did
    not reach the eigenvalue, and the certification refused (NOT CERTIFIED). The certification is unchanged: the inertia at both ends."""
    e0, nrm, v0 = numpy_least(A)
    if neg or und is None or und:
        sigma = arb(e0 - 1e-9 * max(1.0, nrm))
    elif e0 > 1e-8 * max(1.0, nrm):
        sigma = arb(e0 - 1e-6 * e0)
    else:
        sigma = arb(0)
    d, Lw, k = ldl(A, sigma)
    if k is not None:
        sigma = sigma - arb(2) ** (-(prec // 2))
        d, Lw, k = ldl(A, sigma)
        if k is not None:
            return None, None, sigma
    x = [arb(v) for v in v0] if any(v0) else [arb(1)] * len(A)
    for _ in range(12):
        x = _solve_mid(d, Lw, x)
        m = max(abs(float(v.mid())) for v in x) or 1.0
        x = [arb((v / m).mid()) for v in x]
    mu = rayleigh(A, x)
    mm = mu.mid()
    delta = max(abs(arb(mm)) * arb(2) ** -30, arb(2) ** (-(7 * prec) // 8))
    lo, hi = arb(mm) - delta, arb(mm) + delta
    clo, chi_ = inertia(A, lo), inertia(A, hi)
    if clo == 0 and chi_ is not None and chi_ >= 1:
        return arb(mm) + arb(0, 1) * delta, mu, sigma
    return None, mu, sigma


def read_sector(A, prec):
    """the sector's reading: negative, undecided, the count below 10^-2 positive beyond its bound, those undecided against the threshold,
    the least eigenvalue as a ball."""
    neg, und, eps = sign_counts(A, prec)
    t = arb(T_COUNT)
    nt = inertia(A, t)
    und_t = 0
    if nt is None:
        a_, b_ = inertia(A, t * (1 - arb(2) ** -30)), inertia(A, t * (1 + arb(2) ** -30))
        nt = a_
        und_t = (b_ - a_) if (a_ is not None and b_ is not None) else None
    count = (nt - neg - (und or 0)) if (nt is not None and und is not None) else None
    lb, mu, sigma = least(A, prec, neg, und)
    return dict(neg=neg, und=und, eps=(bs(eps) if eps is not None else None), count=count, und_t=und_t, least=(bs(lb) if lb is not None else None),
                mu=(bs(mu) if mu is not None else None), size=len(A))


def unit(obj, l2, N, prec):
    """one window at one N for one object: both sectors read; the matrix entries built once."""
    t0 = time.time()
    ctx.prec = prec
    win = Window(l2)
    G, Dd = gd(win, obj, N)
    E, O = sectors(G, Dd, N)
    t1 = time.time()
    out = {}
    for name, A in (('even', E), ('odd', O)):
        ts = time.time()
        r = read_sector(A, prec)
        r['seconds'] = int(time.time() - ts)
        out[name] = r
    return dict(key=['run', obj, int(l2), int(N), int(prec)], obj=obj, l2=int(l2), N=int(N), prec=int(prec), build_s=int(t1 - t0),
                sectors=out, seconds=int(time.time() - t0))


def neglog(b):
    """-log of a positive ball."""
    x = bl(b)
    return -x.log() if x > 0 else None


# ================================================================================ THE TESTS (no figure of Q0 or zeta_K on the family)
def _quad(f, a, b, dps):
    import mpmath
    mpmath.mp.dps = dps
    return mpmath.quad(f, [a, (a + b) / 2, b] if b != mpmath.inf else [a, 1, 10, mpmath.inf])


def tests():
    """T1-T8, each printed PASS or FAIL; returns (all pass, lines)."""
    import mpmath
    out = []
    ok_all = True

    def rep(name, ok, s):
        nonlocal ok_all
        ok_all &= bool(ok)
        out.append('  %-4s %s | %s' % (name, 'PASS' if ok else 'FAIL', s))
        print(out[-1], flush=True)
    ctx.prec = 256
    mpmath.mp.dps = 60
    tol = mpmath.mpf(10) ** -40
    # T1: K and K3 against quadrature
    for l2 in (5, 13):
        win = Window(l2)
        L = mpmath.log(l2)
        k1 = mpmath.quad(lambda y: (mpmath.e ** (y / 2) - 1) / (2 * mpmath.sinh(y)), [0, L])
        k3 = mpmath.quad(lambda y: (mpmath.e ** (-y / 2) - 1) / (2 * mpmath.sinh(y)), [0, L])
        a1, a3 = K_of(win, fmpq(1, 4)), K_of(win, fmpq(3, 4))
        e1 = abs(mpmath.mpf(a1.mid().str(60, radius=False)) - k1)
        e3 = abs(mpmath.mpf(a3.mid().str(60, radius=False)) - k3)
        rep('T1', e1 < tol and e3 < tol, 'lambda^2 %d: K %s (quad diff %s), K3 %s (quad diff %s)' % (l2, a1.str(15), mpmath.nstr(e1, 3), a3.str(15), mpmath.nstr(e3, 3)))
    # T2, T3: the closed forms of W02 and WR_a on s_k and omega_nn against quadrature of their integrals
    for l2, ks in ((5, (1, 7, 40)), (13, (0, 3, 25))):
        win = Window(l2)
        L = mpmath.log(l2)
        lam = mpmath.sqrt(l2)
        for k in ks:
            w = 2 * mpmath.pi * k / L
            for a, kern in ((fmpq(1, 4), lambda y: mpmath.e ** (y / 2) / (2 * mpmath.sinh(y))), (fmpq(3, 4), lambda y: mpmath.e ** (-y / 2) / (2 * mpmath.sinh(y)))):
                ar = Arch(win, a)
                if k > 0:
                    q = mpmath.quad(lambda y: mpmath.sin(w * y) * kern(y), mpmath.linspace(0, L, 4 + k))
                    c = ar.s(k)
                    e = abs(mpmath.mpf(c.mid().str(60, radius=False)) - q)
                    rep('T2', e < tol, 'lambda^2 %d k %d a %s: WR_a[s_k] %s (quad diff %s)' % (l2, k, a, c.str(15), mpmath.nstr(e, 3)))
                # ### WR_a[omega_nn] = (1/2)(log 4pi + gamma) w(0) + INT_0^inf (kern(y) 2 sinh(y) w(y) - w(0)) / (2 sinh y) dy, w(0) = 2, w = 0 past L
                f = lambda y: (kern(y) * 2 * (1 - y / L) * mpmath.cos(w * y) * 2 * mpmath.sinh(y) - 2) / (2 * mpmath.sinh(y))   # noqa: E731
                q = (mpmath.log(4 * mpmath.pi) + mpmath.euler) + mpmath.quad(f, mpmath.linspace(0, L, 4 + k)) - mpmath.log((l2 + 1) / mpmath.mpf(l2 - 1))
                c = ar.d(k)
                e = abs(mpmath.mpf(c.mid().str(60, radius=False)) - q)
                rep('T3', e < tol, 'lambda^2 %d n %d a %s: WR_a[omega_nn] %s (quad diff %s)' % (l2, k, a, c.str(15), mpmath.nstr(e, 3)))
            if k > 0:
                q = mpmath.quad(lambda y: mpmath.sin(w * y) * 2 * mpmath.cosh(y / 2), mpmath.linspace(0, L, 4 + k))
                c = w02_s(win, k)
                e = abs(mpmath.mpf(c.mid().str(60, radius=False)) - q)
                rep('T2', e < tol, 'lambda^2 %d k %d: W02[s_k] %s (quad diff %s)' % (l2, k, c.str(15), mpmath.nstr(e, 3)))
            q = mpmath.quad(lambda y: 2 * (1 - y / L) * mpmath.cos(w * y) * 2 * mpmath.cosh(y / 2), mpmath.linspace(0, L, 4 + k))
            c = w02_d(win, k)
            e = abs(mpmath.mpf(c.mid().str(60, radius=False)) - q)
            rep('T3', e < tol, 'lambda^2 %d n %d: W02[omega_nn] %s (quad diff %s)' % (l2, k, c.str(15), mpmath.nstr(e, 3)))
    # T4: the y-space archimedean term against b694's bracket in r-space on the Gaussian k(y) = e^(-y^2), k^(r) = sqrt(pi) e^(-r^2/4)
    mpmath.mp.dps = 40
    ctx.prec = 160
    for obj, a_list, c23 in (('zeta', (fmpq(1, 4),), 0), ('q0', (fmpq(1, 4), fmpq(3, 4)), 1)):
        def br(r):
            v = W.bracket(obj, acb(arb(mpmath.nstr(r, 45))))
            return mpmath.mpf(v.real.mid().str(45, radius=False))
        A_r = mpmath.quad(lambda r: mpmath.sqrt(mpmath.pi) * mpmath.e ** (-r * r / 4) * br(r), [0, 5, 10, 20, 40]) / mpmath.pi
        wr = 0
        for a in a_list:
            kern = (lambda y: mpmath.e ** (y / 2) / (2 * mpmath.sinh(y))) if a == fmpq(1, 4) else (lambda y: mpmath.e ** (-y / 2) / (2 * mpmath.sinh(y)))
            wr += (mpmath.log(4 * mpmath.pi) + mpmath.euler) + mpmath.quad(lambda y: (kern(y) * 2 * mpmath.sinh(y) * 2 * mpmath.e ** (-y * y) - 2) / (2 * mpmath.sinh(y)), [0, 1, 4, 10, mpmath.inf])
        wr -= c23 * mpmath.log(DQ)
        e = abs(A_r + wr)
        rep('T4', e < mpmath.mpf(10) ** -25, '%s: A by b694`s bracket in r-space %s ; -WR by this tool`s y-space form %s ; diff %s' % (
            obj, mpmath.nstr(A_r, 20), mpmath.nstr(-wr, 20), mpmath.nstr(e, 3)))
    # T5: the weights at 512 bits: Lambda against a sieve of this test's own, Lambda_K against chi, Lambda_Q's balls narrow at the precision
    ctx.prec = 512
    lz = weights('zeta', 60)
    own = []
    for n in range(61):
        f = [p for p in range(2, n + 1) if n % p == 0 and all(p % q for q in range(2, p))]
        pk = len(f) == 1 and any(f[0] ** e == n for e in range(1, 7))
        own.append(math.log(f[0]) if pk else 0.0)
    ez = max(abs(float(lz[n].mid()) - own[n]) for n in range(2, 61))
    lk = weights('zetak', 60)
    chi, _bad = Z.chi_table(60)
    ek = max(abs(float(lk[n].mid()) - own[n] * (1 + chi[n])) for n in range(2, 61))
    lq = weights('q0', 60)
    rq = max(float(lq[n].rad()) for n in range(2, 61))
    rep('T5', ez < 1e-14 and ek < 1e-14 and rq < 2.0 ** -480 and lq[2].is_zero() and lq[3].is_zero(),
        'Lambda vs own sieve %.1e ; Lambda_K vs Lambda (1 + chi) %.1e ; Lambda_Q radius at 512 bits %.1e ; Lambda_Q(2) = Lambda_Q(3) = 0 %s' % (ez, ek, rq, lq[2].is_zero() and lq[3].is_zero()))
    # T6: the matrix at zeta, lambda^2 = 5, N = 6: symmetric; the W02 part of each sector of rank one (the source's +-2 l l^T)
    ctx.prec = 256
    win = Window(5)
    N6 = 6
    G0 = [arb(0)] + [w02_s(win, k) for k in range(1, N6 + 1)]
    D0 = [w02_d(win, n) for n in range(N6 + 1)]
    E0, O0 = sectors(G0, D0, N6)
    r1 = max(abs(float((E0[i][j] * E0[k][l] - E0[i][l] * E0[k][j]).mid())) for i in range(N6 + 1) for j in range(N6 + 1) for k in range(N6 + 1) for l in range(N6 + 1))
    r2 = max(abs(float((O0[i][j] * O0[k][l] - O0[i][l] * O0[k][j]).mid())) for i in range(N6) for j in range(N6) for k in range(N6) for l in range(N6))
    G, Dd = gd(win, 'zeta', N6)
    E, O = sectors(G, Dd, N6)
    sym = all(E[i][j].overlaps(E[j][i]) for i in range(N6 + 1) for j in range(N6 + 1)) and all(O[i][j].overlaps(O[j][i]) for i in range(N6) for j in range(N6))
    rep('T6', r1 < 1e-60 and r2 < 1e-60 and sym, 'zeta lambda^2 5 N 6: W02 sectors rank one (largest 2 x 2 minor even %.1e, odd %.1e) ; symmetric %s' % (r1, r2, sym))
    # T7: the inertia on known matrices: diag(-1, 1e-30, 2, 3) under an exact congruence; a near-singular pivot read undecided
    ctx.prec = 200
    Dg = [arb(-1), arb(10) ** -30, arb(2), arb(3)]
    S = [[1, 0, 0, 0], [2, 1, 0, 0], [-1, 3, 1, 0], [4, -2, 5, 1]]
    A = [[sum((S[i][k] * Dg[k] * S[j][k] for k in range(4)), arb(0)) for j in range(4)] for i in range(4)]
    import numpy as np
    ev = np.linalg.eigvalsh(np.array([[float(A[i][j].mid()) for j in range(4)] for i in range(4)]))
    # ### below 0 by the congruence (Sylvester): 1; below the two other thresholds by numpy's eigenvalues, each threshold far from them
    tws = (fmpq(1, 100), fmpq(-2))
    far = all(min(abs(float(e) - float(tw)) for e in ev) > 1e-6 for tw in tws)
    want = [1] + [int(sum(1 for e in ev if e < float(tw))) for tw in tws]
    got = [inertia(A, 0)] + [inertia(A, tw) for tw in tws]
    B = [[arb(1), arb(1)], [arb(1), arb(1) + arb(0, 1e-70)]]
    rep('T7', far and got == want and inertia(B, 0) is None,
        'congruent to diag(-1, 1e-30, 2, 3): below 0, 1/100, -2: %s (wanted %s ; numpy`s eigenvalues %s) ; a pivot holding 0 undecided %s' % (
            got, want, ['%.3g' % e for e in ev], inertia(B, 0) is None))
    # T8: the least eigenvalue certified on the same matrix, against numpy's; the Rayleigh quotient an upper bound
    neg, und, _e = sign_counts(A, 200)
    lb, mu, _s = least(A, 200, neg, und)
    rep('T8', lb is not None and abs(float(lb.mid()) - float(ev[0])) < 1e-12 * max(1.0, abs(float(ev[0]))) and bool(mu >= lb.lower()),
        'least eigenvalue %s ; numpy %.15g ; the Rayleigh quotient %s' % (fmt(lb, 20), ev[0], fmt(mu, 20)))
    # T9 (rev 2): the least eigenvalue of a positive matrix whose least eigenvalues lie close (1, 1.001, 1.002, ...), under an exact
    # orthogonal congruence (a Householder reflection by a rational vector), certified and equal to 1 -- the case rev 1's route left NOT CERTIFIED
    n9 = 30
    Dg9 = [1 + arb(j) / 1000 for j in range(n9)]
    v9 = [arb((7 * j) % 11 - 5) for j in range(n9)]
    vv9 = sum((x * x for x in v9), arb(0))
    H9 = [[(arb(1) if i == j else arb(0)) - 2 * v9[i] * v9[j] / vv9 for j in range(n9)] for i in range(n9)]
    A9 = [[sum((H9[i][k] * Dg9[k] * H9[j][k] for k in range(n9)), arb(0)) for j in range(n9)] for i in range(n9)]
    neg9, und9, _e9 = sign_counts(A9, 200)
    lb9, mu9, _s9 = least(A9, 200, neg9, und9)
    rep('T9', neg9 == 0 and und9 == 0 and lb9 is not None and bool(lb9.contains(1)) and float(lb9.rad()) < 1e-8,
        'a positive matrix with eigenvalues 1, 1.001, ..., 1.029 under an exact reflection: negative %s undecided %s ; least %s (wanted 1)' % (
            neg9, und9, fmt(lb9, 20) if lb9 is not None else 'NOT CERTIFIED'))
    # T10 (rev 2): the sign word of a unit -- a sector undecided reads UNDECIDED, not among the windows with no negative read
    mk = lambda ns, us: dict(sectors={s: dict(neg=n_, und=u_) for s, n_, u_ in zip(SECTORS, ns, us)})   # noqa: E731
    w10 = [_sign_word(mk((0, 0), (0, 0))), _sign_word(mk((0, 1), (0, 0))), _sign_word(mk((0, 0), (None, 0))), _sign_word(mk((0, 0), (0, 2))), _sign_word(None)]
    rep('T10', w10 == ['POSITIVE', 'NEGATIVE', 'UNDECIDED', 'UNDECIDED', 'NOT RUN'], 'the sign words %s' % w10)
    return ok_all, out


# ================================================================================ THE CONTROLS
def c1(*a):
    """(C1) zeta at N = 240, lambda^2 = 5 and 9, both sectors."""
    U = units()
    lines, ok = [], True
    for l2 in (5, 9):
        prec = prec_of(l2)
        key = ('run', 'zeta', l2, 240, prec)
        u = cur(U, key)
        if u is None:
            u = unit('zeta', l2, 240, prec)
            put_unit(u)
        for sec in SECTORS:
            r = u['sectors'][sec]
            nl = neglog(r['least']) if r['least'] else None
            want = C1_LOG.get((l2, sec))
            got3 = None
            if nl is not None:
                lo, hi = float(nl.lower()), float(nl.upper())
                got3 = (round(lo, 3), round(hi, 3))
            okl = want is None or (got3 is not None and got3[0] == got3[1] == float(want))
            okc = r['count'] == C1_COUNT[(l2, sec)] and r['neg'] == 0 and r['und'] == 0
            ok &= okl and okc
            lines.append('  zeta lambda^2 %2d N 240 %-4s prec %d | -log least %s | source %s | count below 10^-2 %s (source %d) | negative %s undecided %s | %s' % (
                l2, sec, prec, fmt(nl, 12), want or '-', r['count'], C1_COUNT[(l2, sec)], r['neg'], r['und'], 'AS WANTED' if (okl and okc) else 'NOT AS WANTED'))
            print(lines[-1], flush=True)
    lines.append('  (C1) %s' % ('AS WANTED' if ok else 'NOT AS WANTED'))
    print(lines[-1], flush=True)
    put_unit(dict(key=['control', 'C1'], ok=ok, lines=lines))
    return 0 if ok else 1


def _bracket_q0(z):
    """this tool's own Q0 bracket: 2 Re psi(1/2 + i r) + log 23 - 2 log 2pi, as psi(1/2 + iz) + psi(1/2 - iz) + log 23 - 2 log 2pi."""
    I = acb(0, 1)
    half = acb(arb(1) / 2)
    return (half + I * z).digamma() + (half - I * z).digamma() + arb(DQ).log() - 2 * (2 * arb.pi()).log()


def c2(*a):
    """(C2) Q0's three terms on b709's windows C, N, CN at mid929_937 by this tool's own pole term, prime sum and archimedean integral."""
    U = units()
    c1u = cur(U, ('control', 'C1'))
    if not (c1u and c1u['ok']):
        print('### REFUSED: (C1) NOT AS WANTED OR NOT RUN -- (C2) NOT BEGUN')
        return 1
    import b709_grid as G9            # ### b709's grid point, windows and banked units: imported unedited
    import b696_witness_balls as WB   # ### b696's archimedean tail ball: imported unedited
    ctx.prec = WB.PREC
    U9 = G9.units()
    pt = [p for p in G9.grid('rho0') if p['name'] == 'mid929_937'][0]
    N9 = pt['N']
    nmax = math.isqrt(N9)
    W._LQ.pop(nmax, None)
    lam = W.lambda_q(nmax)[0]
    lines, ok = [], True
    for (kind, s723, r723) in B723_C1:
        t0 = time.time()
        Wd = G9._window('rho0', pt, kind)
        P = (Wd.khat(acb(0, arb(1) / 2)) + Wd.khat(acb(0, -arb(1) / 2))).real
        PR = arb(0)
        for n in range(2, nmax + 1):
            if lam[n].is_zero():
                continue
            xr = None
            n12 = n ** 12
            for m in range(1, 7):
                if n12 == N9 ** m:
                    xr = fmpq(m, 3)
            kv = Wd.kval(arb(xr) * Wd.L if xr is not None else arb(n).log(), xr)
            PR += lam[n] / arb(n).sqrt() * 2 * kv
        f = lambda z, an: Wd.khat(z) * _bracket_q0(z)   # noqa: E731
        Ai = acb(0)
        for e in range(0, 4000, W.CHUNK):
            Ai += acb.integral(f, e, e + W.CHUNK, rel_tol=arb(2) ** -110, abs_tol=arb(2) ** -110)
        Ai = 2 * Ai.real / (2 * arb.pi())
        tl = WB.arch_tail(Wd, 'q0', 4000)
        A = Ai + arb(0, 1) * tl
        S = P - PR + A
        b = U9[('terms', 'rho0', kind, 'mid929_937', 'q0')]
        row_ok = True
        parts = []
        for nm, x in (('P', P), ('PR', PR), ('A', A), ('S', S)):
            y = bl(b[nm])
            o = x.overlaps(y)   # ### within the sum of the two radii: the two balls meet
            row_ok &= bool(o)
            parts.append('%s %s vs %s %s' % (nm, fmt(x, 14), fmt(y, 14), 'ok' if o else 'DIFFERS'))
        # ### the figure data/b723_zetak.txt (C1) prints, to its printed digits: within half a unit of its last digit beside the two radii
        half = arb(5) * arb(10) ** -(len(s723.split('.')[1]) + 1)
        o7 = bool(abs(arb(S.mid()) - arb(s723)) <= S.rad() + arb(r723) + half)
        row_ok &= bool(o7)
        ok &= row_ok
        lines.append('  rho0 mid929_937 %-2s | %s | S vs data/b723_zetak.txt (C1) %s %s | %d s | %s' % (
            kind, ' ; '.join(parts), s723, 'ok' if o7 else 'DIFFERS', int(time.time() - t0), 'AS WANTED' if row_ok else 'NOT AS WANTED'))
        print(lines[-1], flush=True)
    lines.append('  (C2) %s' % ('AS WANTED' if ok else 'NOT AS WANTED'))
    print(lines[-1], flush=True)
    put_unit(dict(key=['control', 'C2'], ok=ok, lines=lines))
    return 0 if ok else 1


def _gate():
    U = units()
    a, b = cur(U, ('control', 'C1')), cur(U, ('control', 'C2'))
    return bool(a and a['ok'] and b and b['ok'])


def c3(*a):
    """(C3) Q0 at lambda^2 = 1024, N = 240: an eigenvalue NEGATIVE BEYOND ITS BOUND."""
    if not _gate():
        print('### REFUSED: (C1) OR (C2) NOT AS WANTED OR NOT RUN -- NO FIGURE OF Q0 COMPUTED')
        return 1
    prec = prec_of(1024)
    U = units()
    key = ('run', 'q0', 1024, 240, prec)
    u = cur(U, key)
    if u is None:
        u = unit('q0', 1024, 240, prec)
        put_unit(u)
    neg = [u['sectors'][s]['neg'] for s in SECTORS]
    ok = any(x for x in neg)
    lines = ['  q0 lambda^2 1024 N 240 prec %d | %s | %s' % (prec, ' ; '.join('%s: negative %s undecided %s least %s' % (
        s, u['sectors'][s]['neg'], u['sectors'][s]['und'], fmt(bl(u['sectors'][s]['least']), 10) if u['sectors'][s]['least'] else 'NOT CERTIFIED (mu %s)' % (
            fmt(bl(u['sectors'][s]['mu']), 10) if u['sectors'][s]['mu'] else '-')) for s in SECTORS), 'AS WANTED' if ok else 'NOT AS WANTED'),
        '  (C3) %s' % ('AS WANTED' if ok else 'NOT AS WANTED: H-ONSET-FULL to be read at N = 480 or NOT DECIDED')]
    for l in lines:
        print(l, flush=True)
    put_unit(dict(key=['control', 'C3'], ok=ok, lines=lines))
    return 0


# ================================================================================ THE RUNS
def run(obj, N, *l2s):
    """run <obj> <N> [x2] <lambda^2 ...>: x2 runs each window at twice the precision rule's figure, the repeat of (4)(f)."""
    if obj not in OBJS:
        print('### the object is one of %s' % (OBJS,))
        return 2
    if obj != 'zeta' and not _gate():
        print('### REFUSED: (C1) OR (C2) NOT AS WANTED OR NOT RUN -- NO FIGURE OF %s COMPUTED' % obj)
        return 1
    N = int(N)
    mult = 1
    if l2s and l2s[0] == 'x2':
        mult, l2s = 2, l2s[1:]
    for l2 in l2s:
        l2 = int(l2)
        prec = prec_of(l2, mult)
        key = ('run', obj, l2, N, prec)
        U = units()
        if cur(U, key):
            print('  %s lambda^2 %d N %d prec %d: banked at %s' % (obj, l2, N, prec, U[key]['at']))
            continue
        u = unit(obj, l2, N, prec)
        put_unit(u)
        for s in SECTORS:
            r = u['sectors'][s]
            print('  %s lambda^2 %4d N %d %-4s prec %d | count below 10^-2 %s | negative %s | undecided %s (against t %s) | least %s | %d s' % (
                obj, l2, N, s, prec, r['count'], r['neg'], r['und'], r['und_t'], fmt(bl(r['least']), 12) if r['least'] else 'NOT CERTIFIED (mu %s)' % (
                    fmt(bl(r['mu']), 12) if r['mu'] else '-'), r['seconds']), flush=True)
    return 0


def sign(N, *l2s):
    return run('q0', N, *l2s)


def status(*a):
    U = units()
    for k in sorted(U, key=lambda x: [str(y) for y in x]):
        u = U[k]
        print('  %s at %s%s' % (list(k), u['at'], (' ; %d s' % u['seconds']) if 'seconds' in u else ''))
    return 0


# ================================================================================ THE READING AND THE BANKS
def _hyp(l2):
    return 4 / arb(DQ).sqrt() * l2


def _tot(U, obj, l2, N=240):
    """the count below 10^-2 of both sectors together from the current unit at the highest precision run; None where not run or undecided."""
    u = best(U, obj, l2, N)
    if u is None:
        return None
    cs = [u['sectors'][s]['count'] for s in SECTORS]
    return None if any(c is None for c in cs) else sum(cs)


def _sign_word(u):
    """REV 2: a unit's sign in its two sectors -- NEGATIVE (some eigenvalue read negative beyond its bound), POSITIVE (none negative and none
    undecided in either sector) or UNDECIDED (the inertia undecided in a sector, none read negative); rev 1's forced line counted a window
    with undecided sectors among those with no negative read."""
    if u is None:
        return 'NOT RUN'
    ns = [u['sectors'][s]['neg'] for s in SECTORS]
    us = [u['sectors'][s]['und'] for s in SECTORS]
    if any(x for x in ns):
        return 'NEGATIVE'
    if all(x == 0 for x in us):
        return 'POSITIVE'
    return 'UNDECIDED'


def _ladder(U, N):
    """H-LADDER at one N by the registration's bars (:35-:45): the rows and the verdict."""
    L, rows, run_all = [], [], True
    for l2 in COUNT_WINDOWS:
        q, k, z = _tot(U, 'q0', l2, N), _tot(U, 'zetak', l2, N), _tot(U, 'zeta', l2, N)
        h = _hyp(l2)
        rows.append((l2, q, k, z, h))
        if q is None or k is None:
            run_all = False
        pz = best(U, 'zeta', l2, N)
        L.append('  N %d lambda^2 %2d | hypothesis (4/sqrt 23) lambda^2 %s | Q0 %s | zeta_K %s | zeta %s (forced line, no test%s)' % (
            N, l2, h.str(3), q if q is not None else ('UNDECIDED' if best(U, 'q0', l2, N) else 'NOT RUN'),
            k if k is not None else ('UNDECIDED' if best(U, 'zetak', l2, N) else 'NOT RUN'),
            z if z is not None else ('UNDECIDED' if pz else 'NOT RUN'), ', prec %d' % pz['prec'] if pz else ''))
    within = lambda c, h: c is not None and bool(abs(arb(c) - h) <= 3)   # noqa: E731
    q50, k50, z50 = _tot(U, 'q0', 50, N), _tot(U, 'zetak', 50, N), _tot(U, 'zeta', 50, N)
    f1 = q50 is not None and z50 is not None and abs(q50 - z50) <= 3
    f2 = q50 is not None and q50 <= 5
    f4 = q50 is not None and k50 is not None and abs(k50 - q50) > 3
    f3 = ([('Q0', l2) for (l2, q, k, z, h) in rows if q is not None and not within(q, h)]
          + [('zeta_K', l2) for (l2, q, k, z, h) in rows if k is not None and not within(k, h)]) if not (f1 or f2) else []
    held = run_all and all(within(q, h) and within(k, h) for (l2, q, k, z, h) in rows) and not (f1 or f2 or f4)
    if f1:
        v = 'F1'
    elif f2:
        v = 'F2'
    elif f3:
        v = 'F3 (windows %s)' % f3
    elif f4:
        v = 'F4'
    elif held:
        v = 'H-LADDER HELD'
    elif q50 is None and best(U, 'q0', 50, N):
        v = 'H-LADDER NOT DECIDED AT THIS PRECISION (the count at 50 undecided)'
    else:
        v = 'H-LADDER NOT DECIDED ON THE WINDOWS RUN (windows NOT RUN or a count undecided); no bar crossed'
    return L, v, run_all


def reading(U):
    L = []
    # ### H-LADDER, at N = 240 and, where run, at N = 480
    l240, v, _a = _ladder(U, 240)
    L += l240
    r480 = any(best(U, 'q0', l2, 480) for l2 in COUNT_WINDOWS)
    if r480:
        l480, v480, all480 = _ladder(U, 480)
        L += l480
        steady = all480 and all(_tot(U, o, l2, 240) == _tot(U, o, l2, 480) for o in ('q0', 'zetak') for l2 in COUNT_WINDOWS)
        L.append('  H-LADDER, by the tool, at N = 240: %s ; at N = 480: %s ; the counts at Q0 and zeta_K the same at both N: %s' % (
            v, v480, 'YES' if steady else ('NO' if all480 else 'N = 480 NOT RUN AT EVERY WINDOW')))
    else:
        L.append('  H-LADDER, by the tool: %s ; the counts read at N = 240, their steadiness in N NOT READ' % v)
    # ### H-ONSET-FULL: the least listed window through 700 read negative, at either N
    first, missing = {}, []
    for N in (240, 480):
        for l2 in sorted(set(COUNT_WINDOWS + SIGN_WINDOWS)):
            if l2 > 700:
                continue
            u = best(U, 'q0', l2, N)
            if u is None:
                if N == 240:
                    missing.append(l2)
                continue
            if _sign_word(u) == 'NEGATIVE' and N not in first:
                first[N] = l2
    neg_at = min(first.values()) if first else None
    if neg_at is not None:
        v2 = 'H-ONSET-FULL HELD: the least listed window read NEGATIVE BEYOND ITS BOUND lambda^2 = %d (at N = 240: %s ; at N = 480: %s)' % (
            neg_at, first.get(240, 'none'), first.get(480, 'none' if r480 else 'NOT RUN'))
    elif not missing:
        v2 = 'H-ONSET-FULL NOT HELD: no eigenvalue NEGATIVE BEYOND ITS BOUND at any listed window through 700'
    else:
        v2 = 'H-ONSET-FULL NOT DECIDED: no negative read on the windows run, windows NOT RUN %s' % missing
    L.append('  H-ONSET-FULL, by the tool: %s' % v2)
    # ### forced lines, window by window, each with the precision of the unit read
    for N in (240, 480):
        fz = [(l2, best(U, 'zeta', l2, N)) for l2 in COUNT_WINDOWS]
        if not any(u for _l, u in fz):
            continue
        L.append('  FORCED, NO TEST: zeta positive at every window, at N = %d: %s' % (N, ' ; '.join(
            '%d %s%s' % (l2, _sign_word(u), (' (prec %d)' % u['prec']) if u else '') for l2, u in fz)))
    return L, v, v2


def bank(*a):
    U = units()
    stamp = utc()
    ctl = ['b781 -- (R391)(4)(c): THE CONTROLS OF THE REGISTRATION (data/b779_registrations.txt :54-:60), READ BY tools/b781_ladder.py (%s)' % stamp, '']
    AU = all_units()
    for c in ('C1', 'C2', 'C3'):
        u = cur(U, ('control', c))
        ctl.append('## (%s), read at rev %d of this tool at %s' % (c, REV, u['at'] if u else '-'))
        ctl += (u['lines'] if u else ['  NOT RUN'])
        for o in [x for x in AU if x['key'] == ['control', c] and x.get('rev', 1) != REV]:
            ctl.append('  ### read before at rev %d at %s, superseded: %s' % (o.get('rev', 1), o['at'], o['lines'][-1].strip()))
        ctl.append('')
    ok_t, tl = tests()
    ctl += ['## THE TOOL`S TESTS, RUN AGAIN AT THE BANK (T1-T8; no figure of Q0 or zeta_K on the family)'] + tl + ['  TESTS %s' % ('ALL PASS' if ok_t else 'A TEST FAILS'), '']
    lad = ['b781 -- (R391)(4)(e): THE RUNS, ONE LINE PER (OBJECT, WINDOW, N, SECTOR) (%s)' % stamp, '',
           '### window | N | sector | precision (bits) | count below 10^-2 read positive beyond its bound | read negative beyond its bound | undecided |',
           '### undecided against the threshold | the least eigenvalue as a ball (or NOT CERTIFIED with the Rayleigh quotient, an upper bound) | seconds', '']
    for obj in OBJS:
        lad.append('## %s (rev %d of this tool)' % (obj, REV))
        for k in sorted((k for k in U if k[0] == 'run' and k[1] == obj and cur(U, k)), key=lambda x: (x[3], x[2], x[4])):
            u = U[k]
            for s in SECTORS:
                r = u['sectors'][s]
                lad.append('  %s | lambda^2 %4d | N %d | %-4s | prec %d | count %s | negative %s | undecided %s | against t %s | least %s | %d s' % (
                    obj, u['l2'], u['N'], s, u['prec'], r['count'], r['neg'], r['und'], r['und_t'],
                    fmt(bl(r['least']), 15) if r['least'] else 'NOT CERTIFIED (mu %s)' % (fmt(bl(r['mu']), 15) if r['mu'] else '-'), r['seconds']))
        lad.append('')
    # ### the units of rev 1, superseded by rev 2's least-eigenvalue route: each beside the current unit of its key, the count, the negative
    # ### and the undecided compared (the repair touched the least eigenvalue's route alone, so these three should read the same)
    old = [x for x in AU if x['key'][0] == 'run' and x.get('rev', 1) != REV]
    if old:
        lad.append('## THE UNITS OF REV 1, SUPERSEDED (the least eigenvalue NOT CERTIFIED where rev 1`s route did not reach it); count, negative and undecided against rev %d`s' % REV)
        same = 0
        for o in old:
            n = cur(U, o['key'])
            for s in SECTORS:
                r = o['sectors'][s]
                rn = n['sectors'][s] if n else None
                eq = rn is not None and (r['count'], r['neg'], r['und']) == (rn['count'], rn['neg'], rn['und'])
                same += eq
                lad.append('  rev 1 %s | lambda^2 %4d | N %d | %-4s | prec %d | count %s | negative %s | undecided %s | least %s | rev %d: %s' % (
                    o['obj'], o['l2'], o['N'], s, o['prec'], r['count'], r['neg'], r['und'], 'a ball' if r['least'] else 'NOT CERTIFIED', REV,
                    ('THE SAME' if eq else 'DIFFERS (count %s, negative %s, undecided %s)' % (rn['count'], rn['neg'], rn['und'])) if rn else 'NOT RUN AT REV %d' % REV))
        lad.append('  ### rev 1 sector readings %d ; the same at rev %d %d' % (2 * len(old), REV, same))
        lad.append('')
    rl, v, v2 = reading(U)
    rd = ['b781 -- (R391)(4)(f): THE READING BY THE TOOL, IN THE REGISTRATION`S WORDS (%s); the seat`s reading by hand stands in the closing' % stamp, ''] + rl
    for name, body in (('ladder_controls', ctl), ('ladder', lad), ('ladder_reading', rd)):
        p = os.path.join(D, '%s_%s.txt' % (ACT, name))
        with open(p + '.tmp', 'wb') as fh:
            fh.write((NL.join(body) + NL).encode('utf-8'))
        os.replace(p + '.tmp', p)
        print('written data/%s_%s.txt (%d lines)' % (ACT, name, len(body)))
    return 0


def test(*a):
    ok, _ = tests()
    print('  TESTS %s' % ('ALL PASS' if ok else 'A TEST FAILS'))
    return 0 if ok else 1


ROUTES = dict(test=test, c1=c1, c2=c2, c3=c3, run=run, sign=sign, status=status, bank=bank)

if __name__ == '__main__':
    if len(sys.argv) < 2 or sys.argv[1] not in ROUTES:
        sys.exit('usage: b781_ladder.py <%s> ...' % '|'.join(ROUTES))
    sys.exit(ROUTES[sys.argv[1]](*sys.argv[2:]))
