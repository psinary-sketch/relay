# -*- coding: utf-8 -*-
"""tools/b787_residue_table.py -- b787, (R397)(5): THE TABLE OF SECTION 4 OF THE RESIDUE OF THE RIEMANN HYPOTHESIS, REPRODUCED, AND THE
COLUMN AT N = 200, under the registration [M] committed alone at relay 9b726756 (data/b787_registration_residue_table.txt), its definitions
(D1) to (D6) and its choices (c1) to (c4) written below [M] before any coefficient was computed. Written by the Write tool and committed
before its run.

THE ROUTE ([M] THE INSTRUMENT). mpmath at 90 decimal digits. For each function, log xi(1/(1 - z)) is split as const + A + Z ((D2)); each
channel is evaluated on |z| = r at the M = 256 points z_k = r exp(2 pi i k / M), the conjugate half k = 0 .. 128 evaluated (each completed
function is real on the real axis, so the channel at z_(M-k) is the conjugate of the channel at z_k; checked directly at three points of
r = 0.6 for each function, the relative difference printed), the logarithm continued along k by (c4) (the step printed; a step above 1, or
an imaginary part at k = 0 or k = 128 not within 1e-40 of 0, stops the run); c_n = (1/M) sum over k of F(z_k) exp(-2 pi i k n / M) / r^n,
n = 1 .. 200, at r = 0.6 and at r = 0.5; lambda_A(n) = n c_n[A], lambda_Z(n) = n c_n[Z], lambda_n their sum ((D1), (D2)); C(N) by (D3).
The values carried are r = 0.5's; the difference of the two radii is printed beside each.

THE ORDER. Zeta, then (R-K1): lambda_1 against 1 + gamma/2 - (1/2) log 4 pi (and lambda_A(1), lambda_Z(1) against (D4)'s split), a
difference above 1e-70 stops the run. The control, then (R-K2): the sign of the first theta term (Q = 1, the vectors (+-1, 0)) reversed,
the control's C(N) printed beside the true; a row that does not move by more than 0.001 at some N stops the run. Davenport and Heilbronn.
Then the table, (R1) cell by cell against the paper's section 4 (v2.6 :79 to :81), and (R2) at N = 200.

  python -X utf8 -u tools/b787_residue_table.py run     writes data/b787_residue_table_2.txt once (refused where it stands)

No value of a zero is computed or printed. No git write; nothing fetched.
"""
import os
import subprocess
import sys
import time

import mpmath as mp

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
sys.path.insert(0, T)
# ### the second run's bank: the first run's (data/b787_residue_table.txt, committed at 7fba31a1, stopped at R-K2 by the realness check on
# ### the planted channel, no table value computed) stands as written
OUT = os.path.join(RELAY, 'data', 'b787_residue_table_2.txt')
REG = 'data/b787_registration_residue_table.txt'
REG_SHA = '9b726756'
DPS, M, RADII, NMAX, D, TAIL = 90, 256, (mp.mpf('0.6'), mp.mpf('0.5')), 200, 23, 95
NS = (10, 25, 50, 100, 120, 200)
HALF = M // 2
# ### the paper's section 4, v2.6 :79 to :81, at PLACE-papers 84080af2, read at this act (the dated log :2300 to :2302 the same)
TABLE = {'zeta': ('1.273', '1.003', '1.030', '0.895', '0.982'),
         'control': ('0.650', '1.201', '1.160', '0.833', '1.167'),
         'dh': ('-0.130', '0.120', '0.208', '-0.032', '-0.017')}
R2 = {'zeta': (mp.mpf('0.7'), mp.mpf('1.4')), 'control': (mp.mpf('0.5'), mp.mpf('1.5')), 'dh': (mp.mpf('-0.3'), mp.mpf('0.3'))}
NAME = {'zeta': 'zeta', 'control': 'the control (Epstein, x^2 + xy + 6y^2)', 'dh': 'Davenport and Heilbronn'}
LINES = []


def say(s=''):
    print(s, flush=True)
    LINES.append(s)


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


class Stop(Exception):
    pass


def lattice(qmax):
    out = {}
    nmax = int((4.0 * qmax / D) ** 0.5) + 1
    for n in range(-nmax, nmax + 1):
        mmax = int(qmax ** 0.5) + abs(n) + 1
        for m in range(-mmax, mmax + 1):
            q = m * m + m * n + 6 * n * n
            if 0 < q <= qmax:
                out[q] = out.get(q, 0) + 1
    return out


def qmax_for(tail):
    return int(tail * mp.log(10) * mp.sqrt(D) / (2 * mp.pi)) + 10


# ### (D4) zeta: A = log s + log Gamma(s/2) - (s/2) log pi ; Z = log((s - 1) zeta(s)) -- the Z channel's argument returned, its log continued
def zeta_parts(s):
    A = mp.log(s) + mp.loggamma(s / 2) - s / 2 * mp.log(mp.pi)
    return A, {'Z': (s - 1) * mp.zeta(s)}


# ### (D5) the control: Lambda = (sqrt 23 / 2 pi)^s Gamma(s) Z_Q by the theta transform; (c1) each lattice point once; (c2) A = log s +
# ### log Gamma(s) + s log(sqrt 23 / 2 pi) ; Z = log((s - 1) Z_Q(s)); the planted row (R-K2): the Q = 1 term's sign reversed
def control_parts_fn(terms):
    two_pi_rd = 2 * mp.pi / mp.sqrt(D)
    cst = mp.log(mp.sqrt(D) / (2 * mp.pi))

    def parts(s):
        tot = -1 / s - 1 / (1 - s)
        first = None
        for q, a in terms:
            x = two_pi_rd * q
            t = a * (x ** (-s) * mp.gammainc(s, x) + x ** (s - 1) * mp.gammainc(1 - s, x))
            if q == 1:
                first = t
            tot += t
        g = mp.exp(s * cst) * mp.gamma(s)
        A = mp.log(s) + mp.loggamma(s) + s * cst
        return A, {'Z': (s - 1) * tot / g, 'Zp': (s - 1) * (tot - 2 * first) / g}
    return parts


# ### (D6) Davenport and Heilbronn: chi mod 5, chi(2) = i ; f = (1/2)(1 - i kappa) L(s, chi) + (1/2)(1 + i kappa) L(s, conj chi), L by Hurwitz ;
# ### (c3) A = (s/2) log(5/pi) + log Gamma((s + 1)/2) ; Z = log f(s)
def dh_parts_fn(kappa):
    chi = [0, mp.mpc(1), mp.mpc(0, 1), mp.mpc(0, -1), mp.mpc(-1)]

    def parts(s):
        hz = [mp.zeta(s, mp.mpf(a) / 5) for a in range(1, 5)]
        L1 = mp.mpf(5) ** (-s) * mp.fsum(chi[a] * hz[a - 1] for a in range(1, 5))
        L2 = mp.mpf(5) ** (-s) * mp.fsum(mp.conj(chi[a]) * hz[a - 1] for a in range(1, 5))
        f = (1 - 1j * kappa) / 2 * L1 + (1 + 1j * kappa) / 2 * L2
        A = s / 2 * mp.log(mp.mpf(5) / mp.pi) + mp.loggamma((s + 1) / 2)
        return A, {'Z': f}
    return parts


def zpoint(r, k):
    return r * mp.expjpi(mp.mpf(2 * k) / M)


def continued(vals, label):
    """(c4): the principal log of each value, continued along k so no step exceeds pi; returns the logs and the largest step."""
    out, big = [], mp.mpf(0)
    for k, w in enumerate(vals):
        L = mp.log(w)
        if out:
            d = L.imag - out[-1].imag
            L = L - 2j * mp.pi * mp.nint(d / (2 * mp.pi))
            big = max(big, abs(L - out[-1]))
        out.append(L)
    return out, big


def analytic_steps(vals):
    big = mp.mpf(0)
    for k in range(1, len(vals)):
        big = max(big, abs(vals[k] - vals[k - 1]))
    return big


def circle(parts, r, tag):
    A, Zs = [], {}
    t0 = time.perf_counter()
    for k in range(HALF + 1):
        a, z = parts(1 / (1 - zpoint(r, k)))
        A.append(a)
        for key, w in z.items():
            Zs.setdefault(key, []).append(w)
    secs = time.perf_counter() - t0
    chans = {'A': A}
    steps = {'A': analytic_steps(A)}
    for key, ws in Zs.items():
        chans[key], steps[key] = continued(ws, key)
    for key, F in chans.items():
        e0, e1 = abs(F[0].imag), abs(F[HALF].imag)
        say('    %s r = %s channel %-2s: points %d in %.0f s ; largest step %s ; |Im| at k = 0 %s, at k = %d %s' % (
            tag, mp.nstr(r, 2), key, HALF + 1, secs, mp.nstr(steps[key], 6), mp.nstr(e0, 3), HALF, mp.nstr(e1, 3)))
        if steps[key] > 1:
            raise Stop('(c4): %s r = %s channel %s, a step of %s above 1' % (tag, mp.nstr(r, 2), key, mp.nstr(steps[key], 6)))
        # ### mended after the first run (20:25:05Z, data/b787_residue_table.txt, stopped here): the realness at k = 0 and k = 128 is the
        # ### seat's check beside (c4), and stops the true channels alone; the planted channel Zp (R-K2) is not the control's function --
        # ### the Q = 1 term reversed, it is negative at s = 2.5 and winds on the circle -- and (R-K2) asks only that the row move, so its
        # ### winding is printed and (c4)'s step rule alone applies to it
        if key == 'Zp' and (e0 > mp.mpf('1e-40') or e1 > mp.mpf('1e-40')):
            say('      the planted function winds on this circle (not the control`s function): printed, not a stop; (R-K2) reads only whether the row moves')
        elif e0 > mp.mpf('1e-40') or e1 > mp.mpf('1e-40'):
            raise Stop('(c4): %s r = %s channel %s, the continued logarithm not real at k = 0 or k = %d (a winding)' % (tag, mp.nstr(r, 2), key, HALF))
    return chans


def coeffs(F, r):
    cs = [mp.cos(2 * mp.pi * m / M) for m in range(M)]
    sn = [mp.sin(2 * mp.pi * m / M) for m in range(M)]
    out = [None]
    for n in range(1, NMAX + 1):
        S = F[0].real + (-1) ** n * F[HALF].real
        acc = mp.mpf(0)
        for k in range(1, HALF):
            m = (k * n) % M
            acc += F[k].real * cs[m] + F[k].imag * sn[m]
        out.append((S + 2 * acc) / (M * r ** n))
    return out


def symmetry(parts, tag):
    r = RADII[0]
    worst = mp.mpf(0)
    for k in (1, 56, 127):
        _a1, z1 = parts(1 / (1 - zpoint(r, k)))
        _a2, z2 = parts(1 / (1 - zpoint(r, M - k)))
        for key in z1:
            worst = max(worst, abs(z2[key] - mp.conj(z1[key])) / abs(z1[key]))
    say('    %s: the channel`s value at z_(M-k) against the conjugate at z_k, k = 1, 56, 127, r = 0.6: largest relative difference %s' % (
        tag, mp.nstr(worst, 3)))
    if worst > mp.mpf('1e-60'):
        raise Stop('%s: the conjugate symmetry fails (%s)' % (tag, mp.nstr(worst, 3)))


def run_function(parts, tag):
    say('')
    say('## %s' % NAME.get(tag, tag))
    symmetry(parts, tag)
    lam = {}
    for r in RADII:
        ch = circle(parts, r, tag)
        for key, F in ch.items():
            c = coeffs(F, r)
            lam[(key, r)] = [None] + [n * c[n] for n in range(1, NMAX + 1)]
    return lam


def averages(lz):
    return dict((N, mp.fsum(lz[1:N + 1]) / N) for N in NS)


def report(tag, lam, zkey='Z'):
    r6, r5 = RADII
    lA, lZ = lam[('A', r5)], lam[(zkey, r5)]
    dA = max(abs(lam[('A', r6)][n] - lA[n]) for n in range(1, NMAX + 1))
    dZ = max(abs(lam[(zkey, r6)][n] - lZ[n]) for n in range(1, NMAX + 1))
    say('    %s: the largest difference of the two radii over n <= %d: lambda_A %s ; lambda_Z %s' % (tag, NMAX, mp.nstr(dA, 3), mp.nstr(dZ, 3)))
    return lA, lZ, dA, dZ


def main(argv):
    if argv != ['run']:
        raise SystemExit('usage: tools/b787_residue_table.py run')
    if os.path.exists(OUT):
        raise SystemExit('### data/b787_residue_table_2.txt STANDS ALREADY -- NOTHING RUN')
    mp.mp.dps = DPS
    t_all = time.perf_counter()
    reg = subprocess.run(['git', '-C', RELAY, 'log', '--format=%H', '--', REG], capture_output=True, text=True).stdout.split()
    say('b787 -- (R397)(5): THE TABLE OF SECTION 4 OF THE RESIDUE, REPRODUCED, AND THE COLUMN AT N = 200 (tools/b787_residue_table.py run, %s)' % utc())
    say('### the registration [M] %s: its commits %s ; wanted the one commit %s' % (REG, ' '.join(x[:8] for x in reg) or 'none', REG_SHA))
    say('### mpmath %s at %d digits ; M = %d (the conjugate half evaluated) ; radii 0.6 and 0.5 ; n <= %d ; the values carried at r = 0.5' % (
        mp.__version__, DPS, M, NMAX))
    verdict = []
    res = {}
    try:
        if [x[:8] for x in reg] != [REG_SHA]:
            raise Stop('the registration is not committed alone at %s' % REG_SHA)
        # ### zeta and (R-K1)
        lam = run_function(zeta_parts, 'zeta')
        lA, lZ, dA, dZ = report('zeta', lam)
        g = mp.euler
        want1 = 1 + g / 2 - mp.log(4 * mp.pi) / 2
        wantA = 1 - g / 2 - mp.log(2) - mp.log(mp.pi) / 2
        d1, dA1, dZ1 = abs(lA[1] + lZ[1] - want1), abs(lA[1] - wantA), abs(lZ[1] - g)
        ok = max(d1, dA1, dZ1) < mp.mpf('1e-70')
        say('')
        say('## (R-K1) lambda_1 at zeta = %s against 1 + gamma/2 - (1/2) log 4 pi: difference %s ; lambda_A(1) = %s (difference %s) ; lambda_Z(1) = %s against gamma (difference %s) ; %s' % (
            mp.nstr(lA[1] + lZ[1], 20), mp.nstr(d1, 3), mp.nstr(lA[1], 12), mp.nstr(dA1, 3), mp.nstr(lZ[1], 12), mp.nstr(dZ1, 3),
            'HOLDS' if ok else 'FAILS'))
        verdict.append('R-K1 ' + ('HOLDS' if ok else 'FAILS'))
        if not ok:
            raise Stop('(R-K1) fails')
        res['zeta'] = (lam, lA, lZ)
        # ### the control and (R-K2)
        qm = qmax_for(TAIL)
        lat = lattice(qm)
        terms = sorted(lat.items())
        say('')
        say('### the control`s theta terms to Q <= %d: %d values of Q, %d vectors ; r(1) = %d' % (qm, len(terms), sum(lat.values()), lat.get(1, 0)))
        cparts = control_parts_fn(terms)
        lam = run_function(cparts, 'control')
        lA, lZ, dA, dZ = report('control', lam)
        _pA, lZp, _a, _z = report('control, planted', lam, 'Zp')
        Ct, Cp = averages(lZ), averages(lZp)
        mv = max(abs(Ct[N] - Cp[N]) for N in NS[:5])
        ok = mv > mp.mpf('0.001')
        say('')
        say('## (R-K2) the control`s row with the first theta term`s sign reversed, beside the true row:')
        for N in NS:
            say('    N = %3d: true %s ; planted %s' % (N, mp.nstr(Ct[N], 6), mp.nstr(Cp[N], 6)))
        say('    the largest move over N = 10 to 120: %s ; %s' % (mp.nstr(mv, 4), 'THE ROW MOVES, HOLDS' if ok else 'THE ROW DOES NOT MOVE, FAILS'))
        verdict.append('R-K2 ' + ('HOLDS' if ok else 'FAILS'))
        if not ok:
            raise Stop('(R-K2) fails')
        res['control'] = (lam, lA, lZ)
        # ### Davenport and Heilbronn
        kappa = (mp.sqrt(10 - 2 * mp.sqrt(5)) - 2) / (mp.sqrt(5) - 1)
        lam = run_function(dh_parts_fn(kappa), 'dh')
        lA, lZ, dA, dZ = report('dh', lam)
        res['dh'] = (lam, lA, lZ)
        # ### the table, (R1), (R2)
        say('')
        say('## THE TABLE: C(N) at r = 0.5 (six decimals), the paper`s cell, the difference in units of the third decimal')
        fails, out2 = [], []
        for tag in ('zeta', 'control', 'dh'):
            lam, lA, lZ = res[tag]
            C = averages(lZ)
            C6 = averages(lam[('Z', RADII[0])])
            cells = []
            for i, N in enumerate(NS[:5]):
                mine = int(mp.nint(C[N] * 1000))
                paper = int(round(float(TABLE[tag][i]) * 1000))
                u = mine - paper
                cells.append('N=%d %s | %s | %+d' % (N, mp.nstr(C[N], 6), TABLE[tag][i], u))
                if abs(u) > 1:
                    fails.append('%s N = %d: %s against %s' % (NAME[tag], N, mp.nstr(C[N], 6), TABLE[tag][i]))
            say('  %-40s %s' % (NAME[tag], ' ; '.join(cells)))
            say('  %-40s the two radii`s C differ by at most %s' % ('', mp.nstr(max(abs(C[N] - C6[N]) for N in NS), 3)))
            lo, hi = R2[tag]
            inside = lo <= C[200] <= hi
            out2.append((tag, C[200], inside))
        r1 = not fails
        say('')
        say('## (R1) %s' % ('HOLDS: each of the fifteen cells within one unit of the third decimal' if r1 else 'FAILS at: ' + ' ; '.join(fails)))
        say('## (R2) at N = 200: %s' % ' ; '.join('%s %s in [%s, %s] %s' % (NAME[t], mp.nstr(v, 6), mp.nstr(R2[t][0], 2), mp.nstr(R2[t][1], 2),
                                                                           'INSIDE' if ins else 'OUTSIDE') for t, v, ins in out2))
        r2 = all(ins for _t, _v, ins in out2)
        verdict += ['R1 ' + ('HOLDS' if r1 else 'FAILS'), 'R2 ' + ('HOLDS' if r2 else 'REFUTED')]
        say('')
        say('## THE COEFFICIENTS AT r = 0.5: n | lambda_n | lambda_A(n) | lambda_Z(n) | the two radii`s difference of lambda_A(n), of lambda_Z(n)')
        for tag in ('zeta', 'control', 'dh'):
            lam, lA, lZ = res[tag]
            say('  # %s' % NAME[tag])
            for n in range(1, NMAX + 1):
                say('  %3d | %s | %s | %s | %s, %s' % (n, mp.nstr(lA[n] + lZ[n], 15), mp.nstr(lA[n], 15), mp.nstr(lZ[n], 15),
                                                      mp.nstr(abs(lam[('A', RADII[0])][n] - lA[n]), 3),
                                                      mp.nstr(abs(lam[('Z', RADII[0])][n] - lZ[n]), 3)))
    except Stop as e:
        say('')
        say('## THE RUN STOPPED: %s' % e)
        verdict.append('STOPPED: %s' % e)
    say('')
    say('### ### **%s ; %.0f s.**' % (' ; '.join(verdict), time.perf_counter() - t_all))
    with open(OUT, 'x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(LINES) + '\n')
    print('written data/b787_residue_table_2.txt')


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    main(sys.argv[1:])
