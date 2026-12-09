# -*- coding: utf-8 -*-
"""b789_certificate.py -- (R399)(5), THE REGISTRATION K-ROOT-651 (relay data/b789_registration_certificate_651.txt, committed alone at
46c9d201): THE ROOT OF THE CONTROL NEAR HEIGHT 651 WITH REAL PART ABOVE 1, TESTED BY ROUCHE'S THEOREM AGAINST THE LINEAR PART AT THREE
EVALUATIONS IN BALLS.

### THE EVALUATOR: tools/b667_epstein_certify.py IMPORTED UNEDITED (CERT.zq, Chowla-Selberg in Arb balls, T4's bound in the radius), at
### 3,072 bits ([K](2)). At -23 it is used as it stands. At -15 ((K-a)) its five functions that name sqrt(23) (M_of, t4_bound, zq, _bessel,
### logg_q) are compiled from their own source with sqrt(23) -> sqrt(DQ), DQ set in the module: b713's substitution at import, the form the
### record used at -15 (tools/b713_list.py) and at -59 (tools/b755_list.py carry_engine); restored after. At 3,072 bits the Bessel factor's
### ladder holds the one precision, so b671's lifted bar (tools/b671_narrow.py :120) changes nothing here and b667's own factor is used.
### Z(s) = SUM over (x, y) != (0, 0) of Q(x, y)^(-s) = SUM_{n >= 1} r(n) n^(-s), Q = x^2 + xy + c y^2, c = (1 + DQ)/4 (b667's T1 = 2 zeta(2s) the
### row y = 0).
### THE TEST, [K](1) to (5):
###   (1) M2 >= SUM_{n >= 2} r(n) (log n)^2 n^(-sigma0) >= |Z''(s)| for Re s >= sigma0 > 1; the head n <= X = 100,000 by enumeration of the
###       form in balls; the tail by partial summation from N(t) <= A t + B sqrt(t) + 1, A = 8/sqrt(DQ), B = 2 + 4/sqrt(DQ), its proof written
###       into the bank; (K-c) the bound against the count by enumeration at t = 1,000, 10,000 and 100,000.
###   (2) z0: the banked root moved by Newton steps on the midpoints of the evaluator's balls (the derivative by a difference at step 1e-40)
###       until the upper bound of |Z(z0)| is under 1e-12; a step that does not shrink the modulus ends it. PROVES NOTHING, printed so.
###       sigma0 = Re z0 - 0.0001 rounded down at the fifth place (data/b789_misses.txt (1)).
###   (3) D = (Z(z0 + h) - Z(z0))/h in balls, h real; d = lower(|D|) - M2 h/2 <= |Z'(z0)| (Taylor along [z0, z0 + h], inside Re >= sigma0).
###   (4) r the largest power of ten at most d/(2 M2) and at most 0.0001, h = r/10, fixed by `prepare` from M2 and a trial d (step 1e-8) at one
###       evaluation and committed before `certify`, which reads them from the committed bank (git show HEAD:) and refuses otherwise.
###   (5) CERTIFIED iff upper(|Z(z0)|) + M2 r^2/2 < lower(d r) and Re z0 - r >= sigma0 > 1; then on |z - z0| = r,
###       |Z - L| <= M2 r^2/2 < d r - |Z(z0)| <= |L|, L(z) = Z(z0) + Z'(z0)(z - z0) with one zero inside, so Z has exactly one zero in the disc.
### PRINTED VALUES: no zero of the control or of -15's form beyond its height to the unit and its real part to four places, in any bank but
### data/b789_right_of_1_zeros.txt (written on CERTIFIED alone); z0 carried between routes by the sha256 of its midpoint's string, the
### refinement being deterministic from the banked start.
### Routes: `prepare` -> data/b789_certificate.txt ; `controls` -> data/b789_certificate_controls.txt ((K-a), (K-b)) ; `certify` ->
### data/b789_certificate_verdict.txt (+ data/b789_right_of_1_zeros.txt on CERTIFIED) ; `point5000` -> data/b789_point_5000.txt. Each bank
### mode x (a bank that stands refuses its route). Free memory read and the route refused beneath the 2,560 MB hold.
"""
import hashlib
import inspect
import io
import json
import math
import os
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D, T = os.path.join(ROOT, 'data'), os.path.join(ROOT, 'tools')
sys.path.insert(0, T)
NL = chr(10)
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

import b667_epstein_certify as CERT   # noqa: E402  ### the record's evaluator, unedited
from flint import acb, arb, ctx       # noqa: E402

ACT = 'b789'
PREC = 3072                           # ### [K](2)
X = 100000                            # ### [K](1): the head by enumeration to n = 100,000
KC_T = (1000, 10000, 100000)          # ### (K-c)
NEWTON_TOL = '1e-12'                  # ### [K](2)
NEWTON_STEP = '1e-40'                 # ### the difference for Newton's derivative (proves nothing)
NEWTON_MAX = 12
TRIAL_H = '1e-8'                      # ### [K](4): the trial d's step
R_CAP_EXP = -4                        # ### [K](4): r at most 0.0001
HOLD_MB = 2560
# ### THE STARTS. -23: the banked root, relay data/b755_census_from_primes.txt :17 (six places), returned by b787's (K5) within 0.001
# ### (data/b787_right_of_1_controls.txt :17). -15 ((K-a)): the certified list's zero, relay data/b713_list.txt :40, started from its six-place
# ### rounding as -23's start is a rounding, and read against the list's point at the verdict.
START = {23: ('1.015735', '650.966413'), 15: ('1.025973', '61.422798')}
LIST15 = ('1.025972616218753458', '61.42279830878939710')    # ### relay data/b713_list.txt :40
KB_SHIFT = '0.001'                    # ### (K-b)
SCAN = os.path.join(D, 'b787_right_of_1_scan.jsonl')          # ### the eleven roots above 5,000 (data/b787_closing.txt :129)
CARRY = ('M_of', 't4_bound', 'zq', '_bessel', 'logg_q')
SUBS = (('math.sqrt(23)', 'math.sqrt(DQ)'), ('arb(23).sqrt()', 'arb(DQ).sqrt()'))
ORIG = {}


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def free_mb():
    try:
        return CERT.free_mb()
    except Exception:
        return None


def carry(dq):
    """b713's substitution: the five functions compiled from their own source with sqrt(23) -> sqrt(DQ); dq 23 restores the originals."""
    for fn in CARRY:
        ORIG.setdefault(fn, getattr(CERT, fn))
    if dq == 23:
        for fn in CARRY:
            setattr(CERT, fn, ORIG[fn])
        return 0
    k = 0
    CERT.DQ = dq
    for fn in CARRY:
        src = inspect.getsource(ORIG[fn])
        for a, b in SUBS:
            k += src.count(a)
            src = src.replace(a, b)
        exec(compile(src, '<b789 carried CERT.%s>' % fn, 'exec'), CERT.__dict__)
    return k


def Z(z):
    return CERT.zq(z, PREC)


def up(x):
    return arb(x.upper())


def lo(x):
    return arb(x.lower())


def rounded(z):
    """the one form a zero is printed in: its height to the unit and its real part to four places."""
    return 'height %d, real part %.4f' % (round(float(z.imag.mid())), float(z.real.mid()))


def zkey(z):
    s = z.real.mid().str(80, radius=False) + '|' + z.imag.mid().str(80, radius=False)
    return hashlib.sha256(s.encode('ascii')).hexdigest()


def b(x, n=8):
    return x.str(n)


# ================================================================================ (1) THE BOUND M2
def counts(dq):
    """r(n) for n <= X and the count N(t) with the origin at each t of (K-c), by enumeration of Q = x^2 + xy + c y^2."""
    c = (1 + dq) // 4
    assert 4 * c - 1 == dq
    r = {}
    ymax = int(math.isqrt(4 * X // dq)) + 2
    for y in range(-ymax, ymax + 1):
        # (x + y/2)^2 <= X - dq y^2/4
        rem = X - dq * y * y / 4.0
        if rem < 0:
            continue
        w = math.sqrt(rem) + 2
        for x in range(int(math.floor(-y / 2.0 - w)), int(math.ceil(-y / 2.0 + w)) + 1):
            q = x * x + x * y + c * y * y
            if 0 < q <= X:
                r[q] = r.get(q, 0) + 1
    N = {t: 1 + sum(v for n, v in r.items() if n <= t) for t in KC_T}
    return r, N


def nbound(dq, t):
    ctx.prec = 128
    sq = arb(dq).sqrt()
    A, B = 8 / sq, 2 + 4 / sq
    return A * t + B * arb(t).sqrt() + 1, A, B


def I(a, Xa):
    """INT_X^oo (log t)^2 t^(-a) dt = X^(1-a) [ (log X)^2/(a-1) + 2 log X/(a-1)^2 + 2/(a-1)^3 ], a > 1."""
    e = a - 1
    L = Xa.log()
    return Xa ** (-e) * (L * L / e + 2 * L / (e * e) + 2 / (e * e * e))


def m2(dq, sigma0):
    """M2 as an arb upper bound, with its parts printed; (K-c) rows."""
    r, N = counts(dq)
    ctx.prec = 128
    s0 = sigma0
    head = arb(0)
    for n, v in r.items():
        if n >= 2:
            Ln = arb(n).log()
            head += v * Ln * Ln * arb(n) ** (-s0)
    RX = sum(r.values())
    Xa = arb(X)
    assert Xa.log() > 2 / s0, 'f(t) = (log t)^2 t^-sigma0 not decreasing on [X, oo)'
    NbX, A, B = nbound(dq, X)
    fX = Xa.log() ** 2 * Xa ** (-s0)
    tail = (NbX - RX) * fX + A * I(s0, Xa) + (B / 2) * I(s0 + arb(1) / 2, Xa)
    M2 = up(head + tail)
    kc = []
    for t in KC_T:
        nb = nbound(dq, t)[0]
        kc.append((t, N[t], nb, bool(nb >= N[t])))
    return dict(M2=M2, head=head, tail=tail, RX=RX, A=A, B=B, kc=kc, nrep=len(r))


PROOF = [
    'THE PROOF OF THE BOUND ON THE COUNT (written before M2 is used). Q(x, y) = x^2 + xy + c y^2 = (x + y/2)^2 + (DQ/4) y^2, c = (1 + DQ)/4.',
    '  Q(x, y) <= t gives y^2 <= 4t/DQ, so |y| <= 2 sqrt(t/DQ): at most 4 sqrt(t/DQ) + 1 integers y. For each y, (x + y/2)^2 <= t puts x in',
    '  an interval of length at most 2 sqrt(t): at most 2 sqrt(t) + 1 integers x. So N(t) = #{(x, y) in Z^2 : Q(x, y) <= t} (the origin counted)',
    '  is at most (4 sqrt(t/DQ) + 1)(2 sqrt(t) + 1) = A t + B sqrt(t) + 1, A = 8/sqrt(DQ), B = 2 + 4/sqrt(DQ).',
    'THE PROOF OF M2. For Re s >= sigma0 > 1, Z\'\'(s) = SUM r(n) (log n)^2 n^(-s), absolutely convergent, so |Z\'\'(s)| <= SUM_{n>=2} r(n) f(n),',
    '  f(t) = (log t)^2 t^(-sigma0). Head: n <= X = 100,000, r(n) by enumeration, each term in balls. Tail: R(t) = SUM_{n<=t} r(n) = N(t) - 1;',
    '  f decreases on [X, oo) where log X > 2/sigma0 (asserted). By partial summation, SUM_{n>X} r(n) f(n) = -R(X) f(X) + INT_X^oo R(t)(-f\'(t)) dt',
    '  (R(Y) f(Y) -> 0 as sigma0 > 1); with R(t) <= N_b(t) = A t + B sqrt(t) + 1 and -f\' >= 0 there, and integrating by parts,',
    '  tail <= (N_b(X) - R(X)) f(X) + A I(sigma0) + (B/2) I(sigma0 + 1/2), I(a) = INT_X^oo (log t)^2 t^(-a) dt',
    '  = X^(1-a) [ (log X)^2/(a-1) + 2 log X/(a-1)^2 + 2/(a-1)^3 ]. M2 = the upper bound of head + tail, each in balls at 128 bits.',
]


# ================================================================================ (2) THE POINT, (3)-(5) THE TEST
def refine(dq, start):
    ctx.prec = PREC
    z = acb(arb(start[0]), arb(start[1])).mid()
    v = Z(z)
    rows = [(0, up(abs(v)))]
    hn = arb(NEWTON_STEP)
    tol = arb(NEWTON_TOL)
    for k in range(1, NEWTON_MAX + 1):
        if up(abs(v)) < tol:
            break
        ctx.prec = PREC
        der = (Z(z + hn) - v) / hn
        zn = (z - v.mid() / der.mid()).mid()
        vn = Z(zn)
        if not (up(abs(vn)) < up(abs(v))):
            rows.append((k, up(abs(vn)), 'NOT SHRUNK: the refinement ends'))
            break
        z, v = zn, vn
        rows.append((k, up(abs(v))))
    return z, v, rows


def sigma0_of(z):
    k = math.floor((float(z.real.mid()) - 0.0001) * 100000)
    # ### the float's error is far beneath 1e-5; the inequality Re z0 - r >= sigma0 is checked in balls at the verdict
    ctx.prec = 128
    return arb(k) / 100000, k


def r_h_of(d, M2):
    q = d / (2 * M2)
    e = math.floor(math.log10(float(q.lower())))
    while arb(10) ** (e + 1) <= q:
        e += 1
    while not (arb(10) ** e <= q):
        e -= 1
    e = min(e, R_CAP_EXP)
    return e, e - 1


def test(z0, v0, M2, sigma0, r_exp, h_exp):
    ctx.prec = PREC
    r = arb(10) ** r_exp
    h = arb(10) ** h_exp
    v1 = Z(z0 + h)
    Dq = (v1 - v0) / h
    d = lo(abs(Dq)) - M2 * h / 2
    lhs = up(abs(v0)) + M2 * r * r / 2
    rhs = d * r
    disc_ok = bool(z0.real - r >= sigma0) and bool(sigma0 > 1)
    ok = bool(lhs < rhs) and disc_ok and bool(d > 0)
    return dict(absZ=up(abs(v0)), M2=M2, d=d, r=r, h=h, lhs=lhs, rhs=rhs, disc_ok=disc_ok, ok=ok)


def write(name, lines):
    import act_membrane as MEM
    p = os.path.join(D, name)
    MEM.guard_path(ACT, p, None)
    with io.open(p, 'x', encoding='utf-8', newline=NL) as f:
        f.write(NL.join(lines) + NL)
    print('WRITTEN data/%s (%d lines)' % (name, len(lines)))


def hold():
    fm = free_mb()
    print('free memory %s MB, hold %d' % (fm, HOLD_MB))
    if fm is not None and fm < HOLD_MB:
        sys.exit('REFUSED: free memory beneath the hold')


def stands(name):
    if os.path.exists(os.path.join(D, name)):
        sys.exit('data/%s STANDS -- NOTHING WRITTEN' % name)


def prepare_lines(dq, label):
    t0 = time.time()
    z0, v0, rows = refine(dq, START[dq])
    t1 = time.time()
    sigma0, k = sigma0_of(z0)
    M = m2(dq, sigma0)
    t2 = time.time()
    ctx.prec = PREC
    trial = test(z0, v0, M['M2'], sigma0, R_CAP_EXP, int(round(math.log10(float(arb(TRIAL_H).mid())))))
    re_, he_ = r_h_of(trial['d'], M['M2'])
    t3 = time.time()
    L = ['## %s: THE POINT ([K](2)) -- PROVES NOTHING' % label,
         '  the start: the banked root (%s); the refined point z0: %s ; its key sha256 %s' % ('rounded: ' + rounded(acb(arb(START[dq][0]), arb(START[dq][1]))), rounded(z0), zkey(z0)[:16]),
         '  Newton on the midpoints at %d bits, the derivative by a difference at %s: ' % (PREC, NEWTON_STEP) + ' ; '.join(
             'step %d upper |Z| %s%s' % (rw[0], rw[1].str(3, radius=False), (' ' + rw[2]) if len(rw) > 2 else '') for rw in rows),
         '  the upper bound of |Z(z0)| under %s: %s ; %.1f s' % (NEWTON_TOL, bool(up(abs(v0)) < arb(NEWTON_TOL)), t1 - t0),
         '## %s: sigma0 = Re z0 - 0.0001 rounded down at the fifth place = %d/100000' % (label, k),
         '## %s: THE BOUND M2 ([K](1)), DQ = %d, X = %d' % (label, dq, X),
         '  A = 8/sqrt(DQ) = %s ; B = 2 + 4/sqrt(DQ) = %s' % (b(M['A']), b(M['B'])),
         '  the head, n from 2 to X, %d values of the form represented, R(X) = %d: %s' % (M['nrep'], M['RX'], b(M['head'])),
         '  the tail by partial summation: %s' % b(M['tail']),
         '  M2 (the upper bound of head + tail) = %s ; %.1f s' % (M['M2'].str(10, radius=False), t2 - t1),
         '## %s: (K-c) THE COUNT BOUND AGAINST ENUMERATION' % label]
    for t, n, nb, okk in M['kc']:
        L.append('  t = %d: N(t) by enumeration (the origin counted) %d ; A t + B sqrt(t) + 1 = %s ; the bound at or above the count: %s' % (
            t, n, nb.str(10, radius=False), 'YES' if okk else 'NO'))
    L += ['## %s: THE TRIAL d ([K](4)) at h = %s, one evaluation: d = %s' % (label, TRIAL_H, b(trial['d'])),
          '## %s: THE RADIUS AND THE STEP ([K](4)): r = 1e%d ; h = 1e%d (r the largest power of ten at most d/(2 M2) = %s and at most 1e%d) ; %.1f s' % (
              label, re_, he_, (trial['d'] / (2 * M['M2'])).str(4, radius=False), R_CAP_EXP, t3 - t2)]
    return L, dict(z0=z0, v0=v0, sigma0=sigma0, k=k, M=M, r_exp=re_, h_exp=he_, kc_ok=all(x[3] for x in M['kc']))


def committed_rh():
    """r and h as the committed bank holds them (git show HEAD:data/b789_certificate.txt), with z0's key and sigma0's numerator."""
    out = subprocess.run(['git', '-C', ROOT, 'show', 'HEAD:data/b789_certificate.txt'], capture_output=True)
    if out.returncode:
        sys.exit('REFUSED: data/b789_certificate.txt is not committed at HEAD -- r and h are committed before the certifying evaluation')
    t = out.stdout.decode('utf-8')
    rr = [l for l in t.split(NL) if l.startswith('## -23: THE RADIUS AND THE STEP')]
    kk = [l for l in t.split(NL) if 'its key sha256' in l and l.startswith('  the start')]
    ss = [l for l in t.split(NL) if l.startswith('## -23: sigma0')]
    mm = [l for l in t.split(NL) if l.startswith('  M2 (the upper bound')]
    assert len(rr) == 1 and len(kk) >= 1 and len(ss) == 1 and len(mm) >= 1
    r_exp = int(rr[0].split('r = 1e')[1].split(' ')[0])
    h_exp = int(rr[0].split('h = 1e')[1].split(' ')[0])
    key = kk[0].split('its key sha256 ')[1].strip()
    k = int(ss[0].split('= ')[-1].split('/')[0])
    return r_exp, h_exp, key, k


def verdict_lines(label, R):
    return ['## %s: THE FOUR QUANTITIES ([K](5)), each a ball' % label,
            '  upper |Z(z0)| = %s' % R['absZ'].str(6, radius=False),
            '  M2 = %s' % R['M2'].str(10, radius=False),
            '  d = lower|D| - M2 h/2 = %s (h = %s)' % (b(R['d']), R['h'].str(3, radius=False)),
            '  r = %s' % R['r'].str(3, radius=False),
            '  upper |Z(z0)| + M2 r^2/2 = %s ; d r = %s ; the disc in Re s >= sigma0 > 1: %s' % (R['lhs'].str(6, radius=False), b(R['rhs'], 6), R['disc_ok']),
            '## %s: VERDICT %s' % (label, 'CERTIFIED' if R['ok'] else 'NOT CERTIFIED')]


def main(argv):
    route = argv[0] if argv else ''
    if route == 'prepare':
        stands('b789_certificate.txt')
        hold()
        carry(23)
        L, S = prepare_lines(23, '-23')
        head = ['b789 -- (R399)(5), K-ROOT-651: THE BOUND M2 WITH ITS PROOF, (K-c), THE POINT AND THE RADIUS AND STEP, by tools/b789_certificate.py `prepare` (%s), '
                'before the controls (K-a), (K-b) and before the certifying evaluation; the evaluator tools/b667_epstein_certify.py imported unedited, %d bits' % (utc(), PREC), '']
        write('b789_certificate.txt', head + PROOF + [''] + L)
        print(NL.join(L))
        return 0 if S['kc_ok'] else 1
    if route == 'controls':
        stands('b789_certificate_controls.txt')
        hold()
        r_exp, h_exp, key, k = committed_rh()
        # (K-a) at -15
        carry(15)
        La, Sa = prepare_lines(15, '(K-a) -15')
        Ra = test(Sa['z0'], Sa['v0'], Sa['M']['M2'], Sa['sigma0'], Sa['r_exp'], Sa['h_exp'])
        ctx.prec = PREC
        zl = acb(arb(LIST15[0]), arb(LIST15[1]))
        inside = bool(abs(zl - Sa['z0']) < Ra['r'])
        La += verdict_lines('(K-a) -15', Ra)
        La.append('## (K-a): the certified list\'s zero (relay data/b713_list.txt :40, %s) inside the disc: %s ; (K-a) %s' % (
            rounded(zl), 'YES' if inside else 'NO', 'AS WANTED' if (Ra['ok'] and inside and Sa['kc_ok']) else 'FAILED'))
        carry(23)
        # (K-b) at -23, the centre moved by 0.001 in real part, the committed r, h and M2
        z0, v0, rows = refine(23, START[23])
        assert zkey(z0)[:16] == key, 'z0 is not the committed point'
        sigma0, kk = sigma0_of(z0)
        assert kk == k
        M = m2(23, sigma0)
        ctx.prec = PREC
        zb = (z0 + acb(arb(KB_SHIFT))).mid()
        Rb = test(zb, Z(zb), M['M2'], sigma0, r_exp, h_exp)
        Lb = verdict_lines('(K-b) -23 moved by %s in real part, r = 1e%d, h = 1e%d as committed' % (KB_SHIFT, r_exp, h_exp), Rb)
        Lb.append('## (K-b): wanted NOT CERTIFIED: %s' % ('AS WANTED' if not Rb['ok'] else 'FAILED'))
        head = ['b789 -- (R399)(5), K-ROOT-651: THE CONTROLS (K-a) AND (K-b), by tools/b789_certificate.py `controls` (%s), before the certifying evaluation' % utc(), '']
        write('b789_certificate_controls.txt', head + La + [''] + Lb)
        print(NL.join(La + Lb))
        return 0 if (Ra['ok'] and inside and not Rb['ok']) else 1
    if route == 'certify':
        stands('b789_certificate_verdict.txt')
        c = os.path.join(D, 'b789_certificate_controls.txt')
        if not os.path.exists(c):
            sys.exit('REFUSED: the controls have not run')
        ct = open(c, encoding='utf-8').read()
        if ct.count('AS WANTED') != 2 or 'FAILED' in ct:
            sys.exit('REFUSED: a control failed -- [K]\'s sentence for a test not run governs')
        hold()
        r_exp, h_exp, key, k = committed_rh()
        carry(23)
        t0 = time.time()
        z0, v0, rows = refine(23, START[23])
        assert zkey(z0)[:16] == key, 'z0 is not the committed point'
        sigma0, kk = sigma0_of(z0)
        assert kk == k
        M = m2(23, sigma0)
        R = test(z0, v0, M['M2'], sigma0, r_exp, h_exp)
        L = ['b789 -- (R399)(5), K-ROOT-651: THE CERTIFYING EVALUATION, by tools/b789_certificate.py `certify` (%s), r = 1e%d and h = 1e%d read from the committed '
             'data/b789_certificate.txt, z0 equal to its committed key %s, sigma0 = %d/100000' % (utc(), r_exp, h_exp, key, k), '',
             '## the point: %s' % rounded(z0)] + verdict_lines('-23', R) + ['## %.1f s' % (time.time() - t0)]
        if R['ok']:
            L.append('## THE SENTENCE ([K], CERTIFIED): "the zeta function of x² + xy + 6y² has a zero with real part above 1: exactly one zero in a disc of radius '
                     '%s about a point of height %d to the unit and real part %.4f to four places, certified in ball arithmetic by Rouché\'s theorem against the '
                     'linear part, the bound on the second derivative taken from the Dirichlet series"' % (
                         R['r'].str(1, radius=False), round(float(z0.imag.mid())), float(z0.real.mid())))
        else:
            q = 'upper |Z(z0)| + M2 r^2/2 < d r' if not bool(R['lhs'] < R['rhs']) else ('d > 0' if not bool(R['d'] > 0) else 'the disc in Re s >= sigma0')
            L.append('## THE SENTENCE ([K], NOT CERTIFIED): "the test of [K] does not certify the root near height 651: %s"' % q)
        write('b789_certificate_verdict.txt', L)
        if R['ok']:
            stands('b789_right_of_1_zeros.txt')
            write('b789_right_of_1_zeros.txt', [
                'b789 -- THE CERTIFIED ZERO OF THE ZETA FUNCTION OF x^2 + xy + 6y^2 WITH REAL PART ABOVE 1 ((R399)(5), [K]); quoted by no report or closing beyond its height '
                'to the unit and its real part to four places', '',
                'centre z0: %s + %s i' % (z0.real.mid().str(40, radius=False), z0.imag.mid().str(40, radius=False)),
                'radius r: %s ; exactly one zero of Z in |z - z0| < r ; certified %s by tools/b789_certificate.py (data/b789_certificate_verdict.txt)' % (
                    R['r'].str(3, radius=False), utc())])
        print(NL.join(L))
        return 0
    if route == 'point5000':
        stands('b789_point_5000.txt')
        hold()
        carry(23)
        roots = []
        for l in open(SCAN, encoding='utf-8'):
            if l.strip():
                for rr in json.loads(l).get('roots', []):
                    re_, im_ = rr['root']
                    if re_ >= 1 and im_ > 5000:
                        roots.append((im_, re_))
        roots.sort()
        im_, re_ = roots[0]
        # ### the precision grows with the height: the loss to Gamma's decay, pi t/(2 ln 2) bits, plus the margin 3,072 keeps over that loss at 651
        margin = PREC - int(math.ceil(math.pi * 651 / (2 * math.log(2))))
        p = int(math.ceil(math.pi * im_ / (2 * math.log(2)))) + margin
        ctx.prec = p
        z = acb(arb(repr(re_)), arb(repr(im_))).mid()
        t0 = time.time()
        v = CERT.zq(z, p)
        sec = time.time() - t0
        rel = (v.rad() / abs(v.mid())) if not v.contains(0) else None
        L = ['b789 -- (R399)(5) BEYOND REACH: ONE POINT AT THE FIRST BY HEIGHT OF THE ELEVEN ROOTS ABOVE 5,000 TIMED, by tools/b789_certificate.py `point5000` (%s); '
             'no certificate run there' % utc(), '',
             '  the roots of real part 1 or more above 5,000 in data/b787_right_of_1_scan.jsonl: %d ; the first by height: %s' % (
                 len(roots), 'height %d, real part %.4f' % (round(im_), re_)),
             '  one evaluation of the record\'s evaluator at %d bits (the loss pi t/(2 ln 2) plus the margin %d that 3,072 keeps at 651): %.1f s ; '
             'the value\'s relative radius %s' % (p, margin, sec, rel.str(3, radius=False) if rel is not None else 'the ball contains 0')]
        write('b789_point_5000.txt', L)
        print(NL.join(L))
        return 0
    print('routes: prepare ; controls ; certify ; point5000')
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
