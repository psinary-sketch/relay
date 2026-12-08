# -*- coding: utf-8 -*-
"""b787 step zero, (R397)(5): "Step zero times one coefficient of the control at the working precision; if the table and the column at
N = 200 do not fit the two hours, the fifteen values are computed without the column; if the fifteen do not fit, the sentence of [M] for
a run that cannot be made."

WHAT IS TIMED, AND WHAT IS NOT COMPUTED. A Li coefficient of the Cauchy route is one discrete Fourier sum over the values of the logarithm
of the completed function on a circle |z| = r, s = 1/(1 - z); the circle's evaluations are the whole cost, and one circle gives every
coefficient to n = 200 at once. This tool evaluates the completed function at points of the circle r = 0.6 at the working precision and
prints the seconds per point; it forms no Fourier sum, computes no coefficient and prints no value of any function, so no coefficient
precedes the registration of (5) ([M]: "before any coefficient is computed"). The projection: seconds per point x points per circle x two
radii, for the control, for zeta and for Davenport and Heilbronn's function.

THE WORKING PRECISION, from the route's own error budget: a coefficient c_n read at radius r carries the circle's error times r^(-n);
at r = 0.5 and n = 200, r^(-n) is 1.6 x 10^60, so the function is evaluated at 90 decimal digits, its theta tail cut below 10^(-95).
THE POINTS: M = 256 on each circle, the conjugate half evaluated (129 points; the functions are real on the real axis); the aliasing of
c_(n+256) at r = 0.6 is 0.6^256 < 10^(-56).

THE CONTROL'S COMPLETED FUNCTION, from its theta series (the log's route, data/b787_texts.txt :65: "the control's completed function from
the theta series by incomplete gamma functions"): Q = x^2 + xy + 6y^2, D = 23, Lambda(s) = (sqrt D / 2 pi)^s Gamma(s) Z(s) =
-1/s - 1/(1 - s) + sum over v != 0 of [ x_v^(-s) Gamma(s, x_v) + x_v^(-(1-s)) Gamma(1 - s, x_v) ], x_v = 2 pi Q(v) / sqrt D (theta(1/t) =
t theta(t), the form's matrix of determinant 1 and its inverse class the principal one). Zeta: (1/2) s (s - 1) pi^(-s/2) Gamma(s/2)
zeta(s). Davenport and Heilbronn: f = (1/2)(1 - i kappa) L(s, chi) + (1/2)(1 + i kappa) L(s, conj chi), chi mod 5 with chi(2) = i,
kappa = (sqrt(10 - 2 sqrt 5) - 2)/(sqrt 5 - 1), completed by (5/pi)^((s+1)/2) Gamma((s+1)/2). The definitions of (5) are the
registration's; these forms serve the timing alone.

  python -X utf8 -u tools/b787_stepzero_timing.py run      prints the timing and writes data/b787_stepzero_timing.txt
"""
import io
import os
import sys
import time

import mpmath as mp

DPS = 90
M = 256
RADII = (0.6, 0.5)
D = 23
TAIL = 95                     # the theta tail cut below 10^(-TAIL)
POINTS = 3                    # points of the circle r = 0.6 timed per function
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'b787_stepzero_timing.txt')


def lattice(qmax):
    """{Q: the number of v = (m, n) != 0 with Q(v) = m^2 + mn + 6n^2 = Q}, Q <= qmax."""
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
    """the least Q bound with exp(-2 pi Q / sqrt D) under 10^(-tail), with a margin of 10 in Q."""
    return int(tail * mp.log(10) * mp.sqrt(D) / (2 * mp.pi)) + 10


def control(s, terms):
    two_pi_rd = 2 * mp.pi / mp.sqrt(D)
    tot = -1 / s - 1 / (1 - s)
    for q, a in terms:
        x = two_pi_rd * q
        tot += a * (x ** (-s) * mp.gammainc(s, x) + x ** (s - 1) * mp.gammainc(1 - s, x))
    return tot


def zeta_xi(s):
    return s * (s - 1) / 2 * mp.pi ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s)


def dh(s, kappa):
    chi = [0, 1, 1j, -1j, -1]
    L1 = mp.mpf(5) ** (-s) * mp.fsum(chi[a] * mp.zeta(s, mp.mpf(a) / 5) for a in range(1, 5))
    L2 = mp.mpf(5) ** (-s) * mp.fsum(mp.conj(chi[a]) * mp.zeta(s, mp.mpf(a) / 5) for a in range(1, 5))
    f = (1 - 1j * kappa) / 2 * L1 + (1 + 1j * kappa) / 2 * L2
    return (mp.mpf(5) / mp.pi) ** ((s + 1) / 2) * mp.gamma((s + 1) / 2) * f


def main(argv):
    if argv != ['run']:
        raise SystemExit(__doc__.split('\n  python')[0][-200:] + '\nusage: b787_stepzero_timing.py run')
    mp.mp.dps = DPS
    qm = qmax_for(TAIL)
    lat = lattice(qm)
    terms = sorted(lat.items())
    kappa = (mp.sqrt(10 - 2 * mp.sqrt(5)) - 2) / (mp.sqrt(5) - 1)
    pts = [1 / (1 - RADII[0] * mp.expjpi(mp.mpf(2 * k) / M)) for k in (1, 43, 128)][:POINTS]
    rows = []
    for name, fn in (('the control', lambda s: control(s, terms)), ('zeta', zeta_xi), ('Davenport and Heilbronn', lambda s: dh(s, kappa))):
        secs = []
        for s in pts:
            t0 = time.perf_counter()
            fn(s)
            secs.append(time.perf_counter() - t0)
        per = sum(secs) / len(secs)
        rows.append((name, per, max(secs)))
    half = M // 2 + 1
    lines = ['b787 -- STEP ZERO, (R397)(5): THE TIMING OF ONE COEFFICIENT AT THE WORKING PRECISION (tools/b787_stepzero_timing.py run, %s)'
             % time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), '',
             '### no coefficient computed and no value of any function printed: the seconds per point of the circle r = %.1f alone' % RADII[0],
             '### the working precision %d digits ; M = %d points per circle, %d evaluated (the conjugate half) ; radii %s ; the control`s theta terms'
             % (DPS, M, half, ', '.join('%.1f' % r for r in RADII)),
             '### to Q <= %d: %d distinct values of Q, %d vectors' % (qm, len(terms), sum(lat.values())), '']
    total = 0.0
    for name, per, mx in rows:
        one = per * half
        both = one * len(RADII)
        total += both
        lines.append('  %-24s %.3f s per point (the slowest %.3f) ; one circle, every coefficient to n = 200: %.0f s ; both radii: %.0f s'
                     % (name, per, mx, one, both))
    lines += ['', '  the three functions at both radii: %.0f s = %.2f h, against the share of (5), 2 hours (with the controls R-K1, R-K2 beside)'
              % (total, total / 3600.0),
              '', '### ### **ONE COEFFICIENT OF THE CONTROL (ONE CIRCLE): %.0f s ; THE TABLE WITH THE COLUMN AT N = 200 (THREE FUNCTIONS, TWO RADII): %.0f s, %s THE TWO HOURS.**'
              % (rows[0][1] * half, total, 'INSIDE' if total < 7200 else 'OUTSIDE')]
    text = '\n'.join(lines) + '\n'
    print(text, end='')
    with open(OUT + '.tmp', 'wb') as f:
        f.write(text.encode('utf-8'))
    os.replace(OUT + '.tmp', OUT)
    print('written data/b787_stepzero_timing.txt')


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    main(sys.argv[1:])
