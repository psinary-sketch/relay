# -*- coding: utf-8 -*-
"""tools/b849_residue_product.py -- b849, (R459)(17): THE AVERAGE OF THE ARITHMETIC CHANNEL AT zeta(s) L(s, chi_-3)^2 AND AT zeta(s)^2,
under the registration [M] committed alone at relay 4b4b396f (data/b849_registration_residue_product.txt), its definitions (E1) to (E7)
and choices (d1) to (d6) written below [M] in a second commit (589e3bb5) before this script was written. Made from
tools/b787_residue_table.py with its instrument unaltered (the functions zpoint, continued, analytic_steps, circle, coeffs, symmetry,
run_function, averages and report copied as b787 wrote them); written by the Write tool and committed before its run.

THE INSTRUMENT ([M], (17)(b)). mpmath at 90 decimal digits; M = 256 points on |z| = r, the conjugate half evaluated; the radii 0.6 and 0.5,
the values carried at 0.5 and the difference of the two printed; n <= 200; the logarithm continued along the circle by (c4) of b787, a step
above 1 or a continued logarithm not real at k = 0 or k = 128 stopping the run.

THE FOUR FUNCTIONS ((E2) to (E5)). zeta: Z = log((s - 1) zeta(s)), b787's function unaltered. L(s, chi_-3) = 3^(-s) (zeta(s, 1/3) -
zeta(s, 2/3)): Z = log L. P = zeta L^2: Z = log((s - 1) zeta L^2), one value formed at each point. S = zeta^2: Z = log((s - 1)^2 zeta^2),
the same. For L, P and S the archimedean channel is set to 0 ((d1)).

THE ORDER ((17)(c)). zeta and (P-K1); L and (P-K2); P and S and (P-K3); then the rows of the four at N = 10, 25, 50, 100, 120 and 200 to six
decimals, the two sums beside the rows they should equal, the mean of the six columns of each, (P2), and as the last line the verdict with
the mean it rests on. A control that fails stops the run: the bank then says NOT RUN with its cause.

  python -X utf8 -u tools/b849_residue_product.py run     writes data/b849_residue_product.txt once (refused where it stands)

No value of a zero is computed or printed. No git write (a git log of the registration is read); nothing fetched.
"""
import os
import subprocess
import sys
import time

import mpmath as mp

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
OUT = os.path.join(RELAY, 'data', 'b849_residue_product.txt')
REG = 'data/b849_registration_residue_product.txt'
REG_SHAS = ['589e3bb5', '4b4b396f']   # ### the definitions' commit, then [M] committed alone (git log order, newest first)
DPS, M, RADII, NMAX = 90, 256, (mp.mpf('0.6'), mp.mpf('0.5')), 200
NS = (10, 25, 50, 100, 120, 200)
HALF = M // 2
# ### (P-K1): data/b787_residue_table_2.txt :48 (N = 10 to 120) and :56 (N = 200), the strings b787's script printed (nstr at 6)
ZETA_ROW = ('1.27264', '1.00279', '1.02988', '0.8952', '0.982297', '0.845467')
P1 = (mp.mpf('0.70'), mp.mpf('1.30'))
P2 = (mp.mpf('0.30'), mp.mpf('1.80'))
NAME = {'zeta': 'zeta', 'L': 'L(s, chi_-3)', 'P': 'P = zeta L(s, chi_-3)^2', 'S': 'S = zeta^2'}
LINES = []


def say(s=''):
    print(s, flush=True)
    LINES.append(s)


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


class Stop(Exception):
    pass


# ### (E2), b787's (D4) unaltered: zeta: A = log s + log Gamma(s/2) - (s/2) log pi ; Z = log((s - 1) zeta(s))
def zeta_parts(s):
    A = mp.log(s) + mp.loggamma(s / 2) - s / 2 * mp.log(mp.pi)
    return A, {'Z': (s - 1) * mp.zeta(s)}


# ### (E3): L(s, chi_-3) by the Hurwitz zeta function
def Lchi(s):
    return mp.mpf(3) ** (-s) * (mp.zeta(s, mp.mpf(1) / 3) - mp.zeta(s, mp.mpf(2) / 3))


# ### (E3), (d1): Z = log L ; A = 0
def l_parts(s):
    return mp.mpf(0), {'Z': Lchi(s)}


# ### (E4), (d1), (d2): Z = log((s - 1) zeta L^2), the one value formed before the logarithm ; A = 0
def p_parts(s):
    return mp.mpf(0), {'Z': (s - 1) * mp.zeta(s) * Lchi(s) ** 2}


# ### (E5), (d1), (d2): Z = log((s - 1)^2 zeta^2), the one value formed before the logarithm ; A = 0
def s_parts(s):
    return mp.mpf(0), {'Z': ((s - 1) * mp.zeta(s)) ** 2}


# ### ---- b787's instrument, copied unaltered (tools/b787_residue_table.py :122 to :227) ----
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
# ### ---- end of b787's instrument ----


def six(x):
    return '%.6f' % float(x)


def main(argv):
    if argv != ['run']:
        raise SystemExit('usage: tools/b849_residue_product.py run')
    if os.path.exists(OUT):
        raise SystemExit('### data/b849_residue_product.txt STANDS ALREADY -- NOTHING RUN')
    mp.mp.dps = DPS
    t_all = time.perf_counter()
    reg = subprocess.run(['git', '-C', RELAY, 'log', '--format=%H', '--', REG], capture_output=True, text=True).stdout.split()
    say('b849 -- (R459)(17): THE AVERAGE OF THE ARITHMETIC CHANNEL AT zeta L(s, chi_-3)^2 AND AT zeta^2, REGISTERED (tools/b849_residue_product.py run, %s)' % utc())
    say('### the registration [M] %s: its commits %s ; wanted %s ([M] alone, then the definitions below it)' % (
        REG, ' '.join(x[:8] for x in reg) or 'none', ' '.join(REG_SHAS)))
    say('### mpmath %s at %d digits ; M = %d (the conjugate half evaluated) ; radii 0.6 and 0.5 ; n <= %d ; the values carried at r = 0.5' % (
        mp.__version__, DPS, M, NMAX))
    say('### WHAT THE SEAT HAD SEEN BEFORE THE RUN (the registration`s own line): the row of zeta (data/b787_residue_table_2.txt :48, :56); the range of the')
    say('### four functions other than zeta together, -0.16 to 0.22 (the papers` dated log :1925); no row, mean or value of L(s, chi_-3), of P or of S.')
    checks = []
    verdict_line = None
    try:
        if [x[:8] for x in reg] != REG_SHAS:
            raise Stop('the registration is not committed as [M] alone and then its definitions (%s)' % ' '.join(x[:8] for x in reg))
        C = {}
        # ### zeta and (P-K1)
        lam = run_function(zeta_parts, 'zeta')
        _lA, lZ, _dA, _dZ = report('zeta', lam)
        C['zeta'] = averages(lZ)
        got = tuple(mp.nstr(C['zeta'][N], 6) for N in NS)
        ok = got == ZETA_ROW
        say('')
        say('## (P-K1) the row of zeta, nstr at 6, beside data/b787_residue_table_2.txt :48 and :56: %s ; %s' % (
            ' ; '.join('N=%d %s | %s' % (N, g, w) for N, g, w in zip(NS, got, ZETA_ROW)), 'HOLDS' if ok else 'FAILS'))
        checks.append('P-K1 ' + ('HOLDS' if ok else 'FAILS'))
        if not ok:
            raise Stop('(P-K1) fails')
        # ### L and (P-K2)
        lam = run_function(l_parts, 'L')
        _lA, lZL, _dA, _dZ = report('L', lam)
        C['L'] = averages(lZL)
        r1 = mp.mpf(1) / 4
        dlog = mp.diff(lambda s: mp.log(Lchi(s)), 1, method='quad', radius=r1)
        pos = mp.diff(lambda s: mp.zeta(s) - 1 / (s - 1), 1, method='quad', radius=r1)
        dpos = abs(pos + mp.stieltjes(1))
        d2 = abs(lZL[1] - dlog)
        ok = d2 < mp.mpf('1e-40') and dpos < mp.mpf('1e-40')
        say('')
        say('## (P-K2) lambda_Z(1) at L = %s ; (L`/L)(1) by the contour method on |s - 1| = 1/4 = %s ; difference %s ; the differentiator`s positive control at zeta(s) - 1/(s - 1) against -gamma_1: difference %s ; %s' % (
            mp.nstr(lZL[1], 30), mp.nstr(dlog, 30), mp.nstr(d2, 3), mp.nstr(dpos, 3), 'HOLDS' if ok else 'FAILS'))
        checks.append('P-K2 ' + ('HOLDS' if ok else 'FAILS'))
        if not ok:
            raise Stop('(P-K2) fails')
        # ### P and S and (P-K3)
        lam = run_function(p_parts, 'P')
        _lA, lZP, _dA, _dZ = report('P', lam)
        C['P'] = averages(lZP)
        lam = run_function(s_parts, 'S')
        _lA, lZS, _dA, _dZ = report('S', lam)
        C['S'] = averages(lZS)
        eP = max(abs(C['P'][N] - (C['zeta'][N] + 2 * C['L'][N])) for N in NS)
        eS = max(abs(C['S'][N] - 2 * C['zeta'][N]) for N in NS)
        ok = eP < mp.mpf('1e-25') and eS < mp.mpf('1e-25')
        say('')
        say('## (P-K3) the two sums over the six N: largest |C_P - (C_zeta + 2 C_L)| %s ; largest |C_S - 2 C_zeta| %s ; %s' % (
            mp.nstr(eP, 3), mp.nstr(eS, 3), 'HOLDS' if ok else 'FAILS'))
        checks.append('P-K3 ' + ('HOLDS' if ok else 'FAILS'))
        if not ok:
            raise Stop('(P-K3) fails')
        # ### the rows, the sums, the means
        say('')
        say('## THE ROWS: C(N) at r = 0.5, six decimals, at N = %s' % ', '.join(str(N) for N in NS))
        for tag in ('zeta', 'L', 'P', 'S'):
            say('  %-26s %s' % (NAME[tag], ' ; '.join('N=%d %s' % (N, six(C[tag][N])) for N in NS)))
        say('  %-26s %s' % ('C_zeta + 2 C_L (beside P)', ' ; '.join('N=%d %s' % (N, six(C['zeta'][N] + 2 * C['L'][N])) for N in NS)))
        say('  %-26s %s' % ('2 C_zeta (beside S)', ' ; '.join('N=%d %s' % (N, six(2 * C['zeta'][N])) for N in NS)))
        means = dict((tag, mp.fsum(C[tag][N] for N in NS) / len(NS)) for tag in C)
        say('')
        say('## THE MEAN OF THE SIX COLUMNS: %s' % ' ; '.join('%s %s' % (NAME[t], six(means[t])) for t in ('zeta', 'L', 'P', 'S')))
        mP = means['P']
        h1 = P1[0] <= mP <= P1[1]
        out2 = [N for N in NS if not (P2[0] <= C['P'][N] <= P2[1])]
        say('## (P1) the mean of C_P over the six columns %s in [0.70, 1.30]: %s' % (six(mP), 'HOLDS' if h1 else 'REFUTED'))
        say('## (P2) beside it, no part of the verdict: each of the six values of C_P in [0.30, 1.80]: %s' % (
            'HOLDS' if not out2 else 'REFUTED at N = ' + ', '.join(str(N) for N in out2)))
        checks.append('(P2) ' + ('HOLDS' if not out2 else 'REFUTED'))
        verdict_line = 'THE REGISTERED READING %s, THE MEAN OF C_P OVER THE SIX COLUMNS %s' % ('HOLDS' if h1 else 'DOES NOT HOLD', six(mP))
    except Stop as e:
        say('')
        say('## THE RUN STOPPED: %s' % e)
        verdict_line = 'NOT RUN: %s, REGISTERED AND NOT RUN' % e
    say('')
    say('### ### **%s ; %s ; %.0f s.**' % (verdict_line, ' ; '.join(checks) or 'NO CONTROL RUN', time.perf_counter() - t_all))
    with open(OUT, 'x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(LINES) + '\n')
    print('written data/b849_residue_product.txt')


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    main(sys.argv[1:])
