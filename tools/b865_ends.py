# -*- coding: utf-8 -*-
"""tools/b865_ends.py -- b865, (R475)(17)(b) to (f): THE ENDS TOOL, ONE ROUTINE ends(A, B), AND THE ROOM AT THE TWO ENDS OF F_t = zeta_K + t L(s, psi).

THE ROUTINE ends(A, B), for two functions real on the line after their common factor: it takes the list of the zeros of A and the list of
the zeros of B below 445, and for each two neighbouring zeros of A with no zero of B between them it finds each turning point of A/B strictly
between them, on a grid of max(12, ceil(length / GRID_H) + 1) points (GRID_H = 0.025, the seat's, set here before a datum of the far end), each
turning point of the samples refined by golden section to 1e-9 in height inside its two grid steps, as the room route of tools/b800_pencil.py
refines its own (b800_pencil.golden_ext, tol 1e-9; a refinement at an end of its bracket, within 1e-6, dropped as refine() drops it), and banks
its height and the value of A/B there. ends(zeta_K, L(s, psi)): the births of the field's end, t* the negative of the value; ends(L(s, psi),
zeta_K): the births of the far end, u* the negative of the value, which is 1/t*. An interval between a zero of one function and a zero of the
other is counted and searched by neither run. A/B is b800_pencil.R(23, r) (its real part) at the field's end and its reciprocal at the far end;
at each zero of A the value is 0, as b800's interval route sets it.

THE ZEROS. zeta_K: b800's route by its own call, b800_pencil.zero_list(445). L(s, psi): by the sign of its real form, b800_pencil.pair(r)'s
second value (the sign of (sqrt 23/2pi)^s Gamma(s) L(s, psi) sqrt(cosh(pi r)/pi) at 1/2 + ir, from the evaluation that gives R), on a grid of
step STEP = 0.0125 from 0, each sign change halved to 1e-9 by b800_pencil.sgn; the count read against theta(445)/pi + S(445), theta the argument
of (sqrt 23/2pi)^s Gamma(s) at 1/2 + 445i and S by continuous variation of the argument of L(s, psi) (b800_pencil.parts' second value) from
real part 2.5 to 1/2 in 600 steps (the seat's setting at S_FROM, equal to the variation from 3), as b800_pencil.s_chi reads it for L(s, chi_-23): COMPLETE within 0.05; else the grid halved and the count read
again, to a step of 1/1600 and no further, then NOT COMPLETE.

WHAT IT CALLS: the evaluators of tools/b800_pencil.py as they stand (setup, parts, R, pair, sgn, golden_ext, zero_list, interval, refine,
spacing, sig4), no line of that file changed. WHAT IT WRITES: banks of this act's name (data/b865_ends_search.txt, _ends_dry.txt, _zeros.txt,
_controls.txt, _field.txt, _far.txt, _scores.txt, each new) and unit files of this act's name (data/b865_pu_*.jsonl, quoted nowhere). It holds
no call to a network, to a repository's remote or to Zenodo, and it does not open, read or list a file whose name begins with the b800 unit
prefix; `search` reads this file by its syntax tree for each of those and banks the yield before any run.
WHAT IT PRINTS of this act's data: a count; a parameter to four significant figures (d.ddde-XX); a height to the unit; a ratio to two places.
No list of zeros; nothing at a zero of the control (whose zeta function enters as a term of the evaluator alone).
Each call keeps to BUDGET seconds of work and is resumed by the next from its unit files; the processes are WORKERS at once.

  python -X utf8 -u tools/b865_ends.py search          the syntax-tree search, banked
  python -X utf8 -u tools/b865_ends.py dry             the routine below height 20, its counts alone banked (data/b865_ends_dry.txt)
  python -X utf8 -u tools/b865_ends.py zeros           the two lists and the count, resumed until banked (data/b865_zeros.txt)
  python -X utf8 -u tools/b865_ends.py field_units     ends(zeta_K, L(s, psi)) below 445, into the unit files, resumed
  python -X utf8 -u tools/b865_ends.py controls        C-1 to C-4 (data/b865_controls.txt)
  python -X utf8 -u tools/b865_ends.py field           the field's end and the control of the forecast (data/b865_field.txt)
  python -X utf8 -u tools/b865_ends.py far_units       ends(L(s, psi), zeta_K) below 445, into the unit files, resumed
  python -X utf8 -u tools/b865_ends.py far             the far end (data/b865_far.txt)
  python -X utf8 -u tools/b865_ends.py score           the six by [P](11) (data/b865_scores_2.txt, the first bank kept as it fell)
"""
import ast
import io
import json
import math
import os
import re
import statistics
import sys
import time
from concurrent.futures import ProcessPoolExecutor

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
NL = '\n'
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

import b800_pencil as P          # noqa: E402  ### its evaluators as they stand
import b865_ledgerlines as LL    # noqa: E402  ### the feet's forms, one source with the close
from flint import acb, arb, ctx  # noqa: E402

ACT = 'b865'
TOP = 445.0
STEP = 0.0125
STEP_MIN = 1.0 / 1600
GRID_H = 0.025
GRID_MIN = 12
TOL = 1e-9
EDGE = 1e-6
COUNT_TOL = 0.05
S_STEPS = 600
# ### THE SEAT'S SETTING (17)(b): the pencil's evaluator refuses |Re s - 1/2| above 2 (b789's T4 bound), so the variation of the argument of
# ### L(s, psi) is begun at real part 2.5, not 3: on [2.5, 3] the real part of L(s, psi) stays positive (|L - 1| <= sum over n >= 2 of d(n) n^-2.5
# ### = zeta(2.5)^2 - 1 < 0.80), so the argument there stays in (-pi/2, pi/2) and the principal value at 2.5 is the value the variation from 3 gives.
S_FROM = 2.5
CHUNK = 5.0
R0 = 1e-6     # ### the height at which the sign at the grid's start is read, the evaluator returning NaN at r = 0
WORKERS = 4
BUDGET = 480
PREC2 = 2 * P.PREC
# ### [P](5), the control of the forecast, and [P](3), the six bars
CTRL_MEDIAN = (0.045, 0.125)
CTRL_B2 = (25, 60)
CTRL_M100 = (4, 19)
B800_N = dict(n_zeta=232, n_chi=453, intervals=684, with_pole=482)          # ### data/b800_pd.txt :3 and :4
B800_SMALL = (50, 111, 151, 197, 250, 260, 402, 403, 421, 434)             # ### data/b800_pd.txt :7, the ten births with |t*| below 1e-3
B800_ROOM = {+1: ('7.67e-05', 197), -1: ('4.432e-05', 250)}                # ### data/b800_pd.txt :5, :6, :9, :10, room+(445), room-(445) at four figures, the birth's height
UNIT_PREFIX = 'b865_pu_'


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def s4(x):
    return '%.3e' % x


def upath(name):
    assert name.startswith(UNIT_PREFIX)
    return os.path.join(D, name + '.jsonl')


def uput(name, rec):
    with open(upath(name), 'ab') as fh:
        fh.write((json.dumps(rec, ensure_ascii=False) + NL).encode('utf-8'))


def uget(name):
    p = upath(name)
    if not os.path.exists(p):
        return []
    return [json.loads(l) for l in io.open(p, encoding='utf-8') if l.strip()]


def bank(name, lines):
    assert name.startswith(ACT + '_')
    with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline=NL) as fh:
        fh.write(NL.join(lines) + NL)
    print(NL.join(lines), flush=True)
    print('written data/%s' % name)


def rd(name):
    p = os.path.join(D, name)
    return io.open(p, encoding='utf-8').read() if os.path.exists(p) else ''


# ================================================================================ THE WORKERS
def _init():
    P.setup(23)


def lsign(r):
    return P.pair(r)[1]


def lz_chunk(a, b, step):
    """the zeros of L(s, psi)'s real form in [a, b) by its sign on the grid of `step` from a, each halved to 1e-9."""
    n = int(round((b - a) / step))
    out = []
    x0, s0 = a, lsign(a if a > 0 else R0)   # ### the real form at r = 0 is NaN by the pencil's evaluator; its sign read at R0 (b865 events (25))
    for j in range(1, n + 1):
        x1 = a + step * j
        s1 = lsign(x1)
        if s0 != s1:
            lo, hi, slo = x0, x1, s0
            while hi - lo > TOL:
                m = (lo + hi) / 2
                sm = P.sgn(m)
                if sm == slo:
                    lo = m
                else:
                    hi = m
            out.append((lo + hi) / 2)
        x0, s0 = x1, s1
    return dict(a=a, b=b, step=step, points=n + 1, zeros=out)


def fval(end, r):
    v = P.R(23, r)[0]
    return v if end == 'field' else 1.0 / v


def turning(end, k, lo, hi):
    """each turning point of A/B strictly between two neighbouring zeros of A (lo, hi), A/B 0 at each: its height and the value there."""
    n = max(GRID_MIN - 1, int(math.ceil((hi - lo) / GRID_H)))
    h = (hi - lo) / n
    xs = [lo + h * j for j in range(n + 1)]
    vs = [0.0] + [fval(end, x) for x in xs[1:-1]] + [0.0]
    out = []
    for j in range(1, n):
        v0, v1, v2 = vs[j - 1], vs[j], vs[j + 1]
        if (v1 < v0 and v1 <= v2) or (v1 > v0 and v1 >= v2):
            sign = 1 if v1 < v0 else -1
            x, v = P.golden_ext(lambda r: fval(end, r), xs[j - 1], xs[j + 1], sign, tol=TOL)
            if x - xs[j - 1] < EDGE or xs[j + 1] - x < EDGE:
                out.append(dict(j=j, height=None, value=None))
                continue
            out.append(dict(j=j, height=x, value=v, kind='min' if sign > 0 else 'max'))
    return dict(end=end, k=k, lo=lo, hi=hi, points=n + 1, tps=out)


def run_items(fn, items, done_key, uname, t0):
    """the items not yet in the unit file, run on WORKERS processes at once until BUDGET; each result appended as it comes."""
    done = set(done_key(u) for u in uget(uname))
    todo = [it for it in items if done_key(it) not in done]
    if not todo:
        return 0
    with ProcessPoolExecutor(max_workers=WORKERS, initializer=_init) as ex:
        futs = []
        for it in todo:
            futs.append(ex.submit(fn, *it['args']))
        n = 0
        for f in futs:
            r = f.result()
            uput(uname, r)
            n += 1
            if time.time() - t0 > BUDGET:
                for g in futs:
                    g.cancel()
                break
    left = len(todo) - n
    print('  %s: %d run this call, %d left' % (uname, n, left), flush=True)
    return left


# ================================================================================ THE ZEROS AND THE COUNT
def theta_psi(t):
    ctx.prec = 96
    v = arb(t) * (arb(23).sqrt() / (2 * arb.pi())).log() + acb(arb(0.5), arb(t)).lgamma().imag
    return float(v.mid())


def s_psi(t, steps=S_STEPS):
    prev, tot = None, 0.0
    for k in range(steps + 1):
        v = P.parts(23, complex(S_FROM - (S_FROM - 0.5) * k / steps, t))[1]
        a_ = math.atan2(v.imag, v.real)
        if prev is None:
            tot = a_
        else:
            d = a_ - prev
            while d > math.pi:
                d -= 2 * math.pi
            while d < -math.pi:
                d += 2 * math.pi
            tot += d
        prev = a_
    return tot / math.pi


def lzeros(step, t0):
    uname = UNIT_PREFIX + 'lz_%d' % int(round(1 / step))
    edges = [CHUNK * i for i in range(int(TOP / CHUNK))] + [TOP]
    items = [dict(a=edges[i], b=edges[i + 1], args=(edges[i], edges[i + 1], step)) for i in range(len(edges) - 1)]
    left = run_items(lz_chunk, items, lambda u: round(u['a'], 6), uname, t0)
    if left:
        return None
    got = sorted(uget(uname), key=lambda u: u['a'])
    # ### the first chunk run again with its starting sign read at R0, into its own unit file, in place of the record whose start was NaN
    fix = uget(uname + '_c0')
    if not fix:
        P.setup(23)
        uput(uname + '_c0', lz_chunk(0.0, CHUNK, step))
        fix = uget(uname + '_c0')
    got = [fix[-1]] + [u for u in got if u['a'] > 0]
    return sorted(z for u in got for z in u['zeros']), sum(u['points'] for u in got)


def the_zeros():
    """(zk list [(h, kind)], L list [h], the count dict) from the unit files; None where not yet banked."""
    z = uget(UNIT_PREFIX + 'zk')
    c = uget(UNIT_PREFIX + 'count')
    if not z or not c:
        return None
    C = c[-1]
    return [tuple(x) for x in z[-1]['zeros']], C['lz'], C


def zeros(_dry=False):
    t0 = time.time()
    P.setup(23)
    if not uget(UNIT_PREFIX + 'zk'):
        Z = P.zero_list(TOP)
        uput(UNIT_PREFIX + 'zk', Z)
        print('  the zeros of zeta_K to 445 by b800`s route: %d s' % int(time.time() - t0), flush=True)
    if not uget(UNIT_PREFIX + 'want'):
        uput(UNIT_PREFIX + 'want', dict(theta=theta_psi(TOP), S=s_psi(TOP)))
    W = uget(UNIT_PREFIX + 'want')[-1]
    want = W['theta'] / math.pi + W['S']
    step, halvings = STEP, 0
    while True:
        r = lzeros(step, t0)
        if r is None:
            print('### the zeros of L(s, psi) at the step %s not all run -- call `zeros` again' % step)
            return 3
        lz, pts = r
        if abs(len(lz) - want) < COUNT_TOL:
            complete = 'COMPLETE'
            break
        if step / 2 < STEP_MIN - 1e-15:
            complete = 'NOT COMPLETE'
            break
        step, halvings = step / 2, halvings + 1
    Z = uget(UNIT_PREFIX + 'zk')[-1]
    zk = [tuple(x) for x in Z['zeros']]
    if not uget(UNIT_PREFIX + 'count'):
        uput(UNIT_PREFIX + 'count', dict(lz=lz, step=step, halvings=halvings, complete=complete, want=want, points=pts))
    zk_h = [g for g, _k in zk]
    iz = len(zk) - 1
    iz0 = sum(1 for i in range(iz) if not any(zk_h[i] < x < zk_h[i + 1] for x in lz))
    pl = len(lz) - 1
    pl0 = sum(1 for i in range(pl) if not any(lz[i] < g < lz[i + 1] for g in zk_h))
    L = ['%s -- (R475)(17)(b): THE ZEROS BELOW 445 (tools/b865_ends.py zeros, %s ; the lists in the unit files, quoted nowhere)' % (ACT, utc()), '',
         '## zeta_K: by b800`s route, b800_pencil.zero_list(445): of zeta %d (by Arb, by index) ; of L(s, chi_-23) %d by the sign of its Hardy Z, against theta(445)/pi + S(445) for it %.4f: %s' % (
             Z['n_zeta'], Z['n_chi'], Z['want'], 'COMPLETE' if abs(Z['n_chi'] - Z['want']) < COUNT_TOL else 'NOT COMPLETE'),
         '## L(s, psi): by the sign of its real form on a grid of step %s from 0 (points %d), each halved to 1e-9: %d ; against theta(445)/pi + S(445) = %.4f (S in %d steps from real part 2.5, the seat`s setting, equal to the variation from 3: Re L(s, psi) > 0 on [2.5, 3]): %s ; halvings %d' % (
             step, pts, len(lz), want, S_STEPS, complete, halvings),
         '## THE FIRST READING at the step 0.0125 counted one zero more than theta/pi + S, a sign change in the first step from the NaN the evaluator returns at r = 0 read as a sign; a halving was begun on it (data/b865_pu_lz_160.jsonl, its chunks set aside) and stopped at its budget; the first chunk run again with its starting sign read at r = %s (data/b865_pu_lz_80_c0.jsonl), the count above read from it and the 88 other chunks of the first reading' % R0,
         '## the intervals between neighbouring zeros of zeta_K %d ; with no zero of L(s, psi) between %d ; with one or more %d' % (iz, iz0, iz - iz0),
         '## the pairs of neighbouring zeros of L(s, psi) %d ; with no zero of zeta_K between %d (b800`s 683 less 482: 201)' % (pl, pl0),
         '## %d s this call' % int(time.time() - t0), '',
         LL.FOOT_ZEROS.format(nz=len(zk), nl=len(lz), complete=complete, step=step, halvings=halvings, iz=iz, iz0=iz0, pl0=pl0)]
    bank('%s_zeros.txt' % ACT, L)
    return 0


# ================================================================================ THE TWO ENDS
def end_items(end, zk, lz, lo_h=0.0, hi_h=TOP):
    A = [g for g, _k in zk] if end == 'field' else list(lz)
    B = list(lz) if end == 'field' else [g for g, _k in zk]
    items = []
    for i in range(len(A) - 1):
        a, b = A[i], A[i + 1]
        if a < lo_h or b > hi_h:
            continue
        if any(a < x < b for x in B):
            continue
        items.append(dict(k=i, args=(end, i, a, b)))
    return items


def end_units(end):
    t0 = time.time()
    Zs = the_zeros()
    if Zs is None:
        print('### the zeros not yet banked -- `zeros` first')
        return 6
    if end == 'far':
        ctl = rd('%s_controls.txt' % ACT)
        if not ctl or 'FAILED' in ctl or len(re.findall(LL.RX_CONTROLS, ctl)) != 1:
            print('### THE CONTROLS NOT BANKED AS WANTED -- THE FAR END NOT RUN ((11), (17)(c))')
            return 6
        if not rd('%s_field.txt' % ACT):
            print('### THE FIELD`S END NOT BANKED -- THE FAR END NOT RUN ((3)(e))')
            return 6
    zk, lz, C = Zs
    items = end_items(end, zk, lz)
    left = run_items(turning, items, lambda u: u['k'], UNIT_PREFIX + end, t0)
    print('  %s: intervals %d ; left %d ; %d s' % (end, len(items), left, int(time.time() - t0)))
    return 3 if left else 0


def births(end):
    U = dict((u['k'], u) for u in uget(UNIT_PREFIX + end))
    B, dropped = [], 0
    for k in sorted(U):
        for tp in U[k]['tps']:
            if tp['height'] is None:
                dropped += 1
                continue
            B.append(dict(tp, k=k, lo=U[k]['lo'], hi=U[k]['hi'], par=-tp['value']))
    return B, len(U), dropped


def tally(B):
    pos = [b['par'] for b in B if b['par'] > 0]
    neg = [-b['par'] for b in B if b['par'] < 0]
    a = [abs(b['par']) for b in B]
    return (min(neg) if neg else None), (min(pos) if pos else None), (statistics.median(a) if a else None), a


def field():
    if rd('%s_field.txt' % ACT):
        print('### the field`s end banked')
        return 0
    ctl = rd('%s_controls.txt' % ACT)
    if not ctl:
        print('### THE CONTROLS NOT BANKED -- `controls` first ((17)(c))')
        return 6
    Zs = the_zeros()
    items = end_items('field', Zs[0], Zs[1])
    B, nu, dropped = births('field')
    if nu != len(items):
        print('### the field`s units %d of %d -- `field_units` first' % (nu, len(items)))
        return 6
    rn, rp, med, a = tally(B)
    b2 = sum(1 for x in a if x < 1e-2)
    m100 = sum(1 for x in a if x < med / 100)
    ok = (CTRL_MEDIAN[0] <= med <= CTRL_MEDIAN[1], CTRL_B2[0] <= b2 <= CTRL_B2[1], CTRL_M100[0] <= m100 <= CTRL_M100[1])
    control = 'AS WANTED' if all(ok) else 'OUTSIDE'
    L = ['%s -- (R475)(17)(d): THE FIELD`S END, ends(zeta_K, L(s, psi)) BELOW 445, AND THE CONTROL OF THE FORECAST ([P](5)) (tools/b865_ends.py field, %s)' % (ACT, utc()), '',
         '## the intervals between neighbouring zeros of zeta_K with no zero of L(s, psi) between them, each searched: %d ; turning points refined %d, at an end of the bracket and dropped %d' % (nu, len(B), dropped),
         '## THE BIRTHS %d ; THE ROOM on the negative side %s, on the positive side %s ; THE MEDIAN OF |t*| %s' % (len(B), s4(rn), s4(rp), s4(med)),
         '## with |t*| below 1e-2: %d ; below one hundredth of the median: %d' % (b2, m100),
         '## THE CONTROL OF THE FORECAST ([P](5)): the median %s in [%s, %s]: %s ; below 1e-2 %d in [%d, %d]: %s ; below median/100 %d in [%d, %d]: %s -> %s' % (
             s4(med), CTRL_MEDIAN[0], CTRL_MEDIAN[1], 'IN' if ok[0] else 'OUT', b2, CTRL_B2[0], CTRL_B2[1], 'IN' if ok[1] else 'OUT', m100, CTRL_M100[0], CTRL_M100[1], 'IN' if ok[2] else 'OUT', control), '',
         LL.FOOT_FIELD.format(births=len(B), room_neg=s4(rn), room_pos=s4(rp), median=s4(med), below_1e2=b2, below_m100=m100, control=control)]
    bank('%s_field.txt' % ACT, L)
    return 0


def far():
    if rd('%s_far.txt' % ACT):
        print('### the far end banked')
        return 0
    Zs = the_zeros()
    zk, lz, C = Zs
    items = end_items('far', zk, lz)
    B, nu, dropped = births('far')
    if nu != len(items):
        print('### the far end`s units %d of %d -- `far_units` first' % (nu, len(items)))
        return 6
    rn, rp, M, a = tally(B)
    c = lambda bar: sum(1 for x in a if x < bar)   # noqa: E731
    rows = []
    for Tv in (20.0, 50.0, 100.0, 200.0, 445.0):
        sub = [b for b in B if b['height'] < Tv]
        n_, p_, _m, _a = tally(sub)
        rows.append((Tv, n_, p_))
    slopes = []
    for side in (1, 2):
        pts = [(math.log(r[0]), math.log(r[side])) for r in rows if r[side]]
        if len(pts) >= 2:
            mx = sum(x for x, _ in pts) / len(pts)
            my = sum(y for _, y in pts) / len(pts)
            slopes.append(sum((x - mx) * (y - my) for x, y in pts) / sum((x - mx) ** 2 for x, _ in pts))
        else:
            slopes.append(None)
    least = sorted(B, key=lambda b: abs(b['par']))[:10]
    sp = ['%.2f' % ((b['hi'] - b['lo']) / P.spacing(23, b['height'])) for b in least]
    L = ['%s -- (R475)(17)(e): THE FAR END, ends(L(s, psi), zeta_K) BELOW 445 (tools/b865_ends.py far, %s)' % (ACT, utc()), '',
         '## THE PAIRS of neighbouring zeros of L(s, psi) with no zero of zeta_K between them, each searched: %d (b800`s 683 less 482: 201) ; turning points refined %d, at an end of the bracket and dropped %d' % (nu, len(B), dropped),
         '## THE BIRTHS %d ; THE ROOM on the negative side %s, on the positive side %s ; THE MEDIAN M OF |u*| %s' % (len(B), s4(rn), s4(rp), s4(M)),
         '## with |u*| below 1e-3: %d ; below 1e-2: %d ; below M/1000: %d ; below M/100: %d ; below M/40: %d' % (c(1e-3), c(1e-2), c(M / 1000), c(M / 100), c(M / 40)),
         '## PRINTED AND SCORED BY NOTHING ((17)(e), [P](9)): the room on each side below heights 20, 50, 100 and 200 (and 445): %s ; the slope of log room on log height, negative side %s, positive side %s' % (
             ' ; '.join('T = %d: negative %s, positive %s' % (Tv, s4(n_) if n_ else 'NONE', s4(p_) if p_ else 'NONE') for Tv, n_, p_ in rows),
             '%.2f' % slopes[0] if slopes[0] is not None else '-', '%.2f' % slopes[1] if slopes[1] is not None else '-'),
         '## PRINTED AND SCORED BY NOTHING: for the ten least births, the spacing of the two parents in units of the mean spacing of zeros of L(s, psi) at the birth`s height, in order of |u*|: %s' % ', '.join(sp), '',
         LL.FOOT_FAR.format(pairs=nu, births=len(B), room_neg=s4(rn), room_pos=s4(rp), median=s4(M), b3=c(1e-3), b2=c(1e-2), m1000=c(M / 1000), m100=c(M / 100), m40=c(M / 40))]
    bank('%s_far.txt' % ACT, L)
    return 0


# ================================================================================ THE CONTROLS
def controls():
    if rd('%s_controls.txt' % ACT):
        print('### the controls banked')
        return 0
    t0 = time.time()
    P.setup(23)
    Zs = the_zeros()
    zk, lz, C = Zs
    Z = uget(UNIT_PREFIX + 'zk')[-1]
    items = end_items('field', zk, lz)
    B, nu, dropped = births('field')
    if nu != len(items):
        print('### the field`s units %d of %d -- `field_units` first' % (nu, len(items)))
        return 6
    out = ['%s -- (R475)(17)(c): THE CONTROLS C-1 TO C-4, EACH BEFORE A DATUM OF THE FAR END (tools/b865_ends.py controls, %s)' % (ACT, utc()), '']
    # (C-1) below 20: ends(zeta_K, L(s, psi)) with the turning points of the intervals that hold a zero of L(s, psi) added from b800's interval route
    allz = [(2.0, 'none')] + [z for z in zk if z[0] < 20.0]
    lzs = [x for x in lz if x < 20.0]
    c1b, sp_, via = [], None, [0, 0]
    for k in range(len(allz) - 1):
        a_, b_ = allz[k][0], allz[k + 1][0]
        mine = k > 0 and not any(a_ < x < b_ for x in lzs)
        if mine:
            r = turning('field', k, a_, b_)
            c1b += [-tp['value'] for tp in r['tps'] if tp['height'] is not None]
            via[0] += 1
        iv = P.interval(k, allz, sp_)
        sp_ = iv['s_hi']
        if not mine:
            for b in iv['births']:
                rr = P.refine(b)
                if rr['height'] is not None:
                    c1b.append(rr['tstar'])
            via[1] += 1
    rp1 = min([x for x in c1b if x > 0], default=None)
    rn1 = min([-x for x in c1b if x < 0], default=None)
    ok1 = rp1 is not None and rn1 is not None and P.sig4(rp1) == P.sig4(P.SEEN_D[0]) and P.sig4(rn1) == P.sig4(P.SEEN_D[1])
    c1 = 'AS WANTED' if ok1 else 'FAILED'
    out.append('## (C-1) below height 20 from height 2: intervals by ends(zeta_K, L(s, psi)) %d, by b800`s interval route (holding a zero of L(s, psi), or from height 2) %d ; room+ %s, room- %s ; against the bank`s SEEN figures (data/b764_navigator_predictions.txt :11, :17) to four significant figures: %s -> %s' % (
        via[0], via[1], s4(rp1) if rp1 else '-', s4(rn1) if rn1 else '-', 'YES' if ok1 else 'NO', c1))
    # (C-2) the counts b800 printed
    zk_h = [g for g, _k in zk]
    iz = len(zk) - 1
    iz0 = sum(1 for i in range(iz) if not any(zk_h[i] < x < zk_h[i + 1] for x in lz))
    got_ = dict(n_zeta=Z['n_zeta'], n_chi=Z['n_chi'], intervals=iz, with_pole=iz - iz0)
    ok2 = all(got_[k] == B800_N[k] for k in B800_N)
    c2 = 'AS WANTED' if ok2 else 'FAILED'
    out.append('## (C-2) the counts of data/b800_pd.txt :3, :4: zeros of zeta %d (b800 %d), of L(s, chi_-23) %d (b800 %d), intervals between neighbouring zeros of zeta_K %d (b800 %d), those holding a zero of L(s, psi) %d (b800 %d), so with none %d (b800 %d) -> %s' % (
        got_['n_zeta'], B800_N['n_zeta'], got_['n_chi'], B800_N['n_chi'], iz, B800_N['intervals'], iz - iz0, B800_N['with_pole'], iz0, B800_N['intervals'] - B800_N['with_pole'], c2))
    # (C-3) the ten births of b800 with |t*| below 1e-3
    rows3, ok3 = [], True
    for hgt in B800_SMALL:
        cand = [b for b in B if round(b['height']) == hgt and abs(b['par']) < 1e-3]
        ivs = [i for i in range(len(zk_h) - 1) if zk_h[i] - 0.5 <= hgt <= zk_h[i + 1] + 0.5]
        field_kind = any(not any(zk_h[i] < x < zk_h[i + 1] for x in lz) for i in ivs)
        if cand:
            rows3.append('%d: FOUND, t* %s' % (hgt, s4(cand[0]['par'])))
        elif not field_kind:
            rows3.append('%d: its interval holds a zero of L(s, psi), of neither set, not sought' % hgt)
        else:
            rows3.append('%d: NOT FOUND' % hgt)
            ok3 = False
    rooms3 = []
    for side in (+1, -1):
        want, hgt = B800_ROOM[side]
        b = [x for x in B if round(x['height']) == hgt and (x['par'] > 0) == (side > 0) and abs(x['par']) < 1e-3]
        if b:
            m = P.sig4(abs(b[0]['par'])) == want
            rooms3.append('room%s(445) at height %d: %s, b800 %s: %s' % ('+' if side > 0 else '-', hgt, s4(abs(b[0]['par'])), want, 'MET' if m else 'NOT MET'))
            ok3 = ok3 and m
        else:
            rooms3.append('room%s(445) at height %d: the birth not of this end`s kind ; the room read from b800`s bank, %s' % ('+' if side > 0 else '-', hgt, want))
    c3 = 'AS WANTED' if ok3 else 'FAILED'
    out.append('## (C-3) the ten births of data/b800_pd.txt :7, by height to the unit: %s ; %s -> %s' % (' ; '.join(rows3), ' ; '.join(rooms3), c3))
    # (C-4) the floor: twenty turning points over the range, the three of least |t*| among them, at the tool's precision and at twice it
    Bs = sorted(B, key=lambda b: b['height'])
    least = sorted(B, key=lambda b: abs(b['par']))[:3]
    pick = list(least)
    step_ = max(1, len(Bs) // 17)
    for b in Bs[::step_]:
        if len(pick) >= 20:
            break
        if b not in pick:
            pick.append(b)
    worst = 0.0
    for b in pick:
        s = complex(0.5, b['height'])
        z1, l1 = P.parts(23, s, P.PREC)
        z2, l2 = P.parts(23, s, PREC2)
        worst = max(worst, abs((z1 / l1).real - (z2 / l2).real))
    ok4 = len(pick) == 20 and worst <= 1e-9
    c4 = 'AS WANTED' if ok4 else 'FAILED'
    out.append('## (C-4) the floor: at %d turning points spread over the range, the three of least |t*| among them, the quotient at %d bits and at %d: the largest difference %s, against 1e-9 -> %s' % (
        len(pick), P.PREC, PREC2, s4(worst), c4))
    out += ['## %d s this call' % int(time.time() - t0), '', LL.FOOT_CONTROLS.format(c1=c1, c2=c2, c3=c3, c4=c4)]
    bank('%s_controls.txt' % ACT, out)
    return 0


# ================================================================================ THE SCORE
def score():
    out_name = '%s_scores_2.txt' % ACT   # ### the first score's bank kept as it fell (the sentence retyped with code marks), this one after the mend
    if rd(out_name):
        print('### the scores banked')
        return 0
    fe = re.findall(LL.RX_FIELD, rd('%s_field.txt' % ACT))
    fa = re.findall(LL.RX_FAR, rd('%s_far.txt' % ACT))
    ze = re.findall(LL.RX_ZEROS, rd('%s_zeros.txt' % ACT))
    ct = re.findall(LL.RX_CONTROLS, rd('%s_controls.txt' % ACT))
    reg = re.findall(LL.RX_SEEN, rd('%s_registrations.txt' % ACT))
    if len(fa) != 1 or len(fe) != 1 or len(ze) != 1 or len(ct) != 1 or len(reg) != 1:
        print('### a bank the score reads not found once -- nothing scored')
        return 6
    fe, fa, ze, ct, reg = fe[0], fa[0], ze[0], ct[0], reg[0]
    pairs, nb, rn, rp, M, b3, b2, m1000, m100, m40 = fa
    cause = None
    if reg != 'NOTHING SEEN':
        cause = 'NOT SCORED, SEEN BEFORE THE REGISTRATION'
    elif any(x != 'AS WANTED' for x in ct):
        cause = 'NOT RUN, A CONTROL OF THE TOOL FAILED'
    elif ze[2] != 'COMPLETE':
        cause = 'NOT SCORED, THE COUNT NOT COMPLETE'
    elif fe[6] != 'AS WANTED':
        cause = 'NOT SCORED, THE CONTROL OUTSIDE'
    f = float
    tests = (f(rn) > 2e-4 and f(rp) > 2e-4, int(b3) <= 2, int(b2) < 20, int(m1000) == 0, int(m100) <= 4, int(m40) < 10)
    words = [cause.split(',')[0] if cause else ('HELD' if t else 'REFUTED') for t in tests]
    p11 = [l for l in rd('%s_registrations.txt' % ACT).split(NL) if l.startswith('[P](11) ')]
    assert len(p11) == 1, '[P](11) not found once in the registration bank'
    p11 = p11[0]
    def take(rx):
        m = re.findall(rx, p11)
        assert len(m) == 1, rx
        return m[0]
    # ### each outcome's sentence cut from [P](11) as banked at its label, word for word (b865 defects (h))
    SENT = {'held': take(r'(THE SIX HELD: .*?)(?= ONE OR MORE REFUTED:)'),
            'refuted': take(r'(ONE OR MORE REFUTED: .*?)(?= THE CONTROL OUTSIDE:)'),
            'outside': take(r'(THE CONTROL OUTSIDE: .*?)(?= NOT COMPLETE, A CONTROL)')}
    if cause and 'CONTROL OUTSIDE' in cause:
        outcome = SENT['outside']
    elif cause:
        outcome = '%s: %s.' % (cause.split(',')[0], cause.split(', ', 1)[1].lower())
    else:
        outcome = SENT['held'] if all(tests) else SENT['refuted']
    names = ('(i) each of the two rooms exceeds 2e-4: negative %s, positive %s' % (rn, rp), '(ii) two or fewer with |u*| below 1e-3: %s' % b3,
             '(iii) fewer than twenty below 1e-2: %s' % b2, '(iv) none below M/1000: %s' % m1000, '(v) four or fewer below M/100: %s' % m100,
             '(vi) fewer than ten below M/40: %s' % m40)
    L = ['%s -- (R475)(17)(f): THE SCORE BY BLOCK [P] AS BANKED (data/b865_registrations.txt), EACH STATEMENT ALONE, THEN THE OUTCOME BY ITS SENTENCE (tools/b865_ends.py score, %s)' % (ACT, utc()), '',
         '## what the score reads: the seat`s row %s ; the controls %s ; the count of L(s, psi) %s ; the control of the forecast %s ; the far end`s median M %s' % (reg, ', '.join(ct), ze[2], fe[6], M)]
    L += ['  %s -> %s' % (n, w) for n, w in zip(names, words)]
    L += ['## the ratio of the rooms, the far end`s to the field`s, negative side %.2f, positive side %.2f' % (f(rn) / f(fe[1]), f(rp) / f(fe[2]))]
    L += ['', LL.FOOT_SCORE.format(s1=words[0], s2=words[1], s3=words[2], s4=words[3], s5=words[4], s6=words[5], outcome=outcome)]
    bank(out_name, L)
    return 0


# ================================================================================ THE DRY RUN AND THE SEARCH
def dry():
    """the routine below height 20 on both ends, the zeros to 20 by the same routes; its counts alone banked, no parameter printed."""
    if rd('%s_ends_dry.txt' % ACT):
        print('### the dry run banked')
        return 0
    t0 = time.time()
    P.setup(23)
    Z = P.zero_list(20.0)
    zk = [tuple(x) for x in Z['zeros']]
    r = lz_chunk(0.0, 20.0, STEP)
    lz = r['zeros']
    out = []
    for end in ('field', 'far'):
        items = end_items(end, zk, lz, 0.0, 20.0)
        tps = [turning(*it['args']) for it in items]
        nb = sum(1 for u in tps for tp in u['tps'] if tp['height'] is not None)
        nd = sum(1 for u in tps for tp in u['tps'] if tp['height'] is None)
        out.append('## %s below 20: intervals searched %d ; turning points refined %d, dropped at an end of the bracket %d' % (end, len(items), nb, nd))
    L = ['%s -- (R475)(2)(ic): THE ENDS TOOL`S DRY RUN BELOW HEIGHT 20, ITS COUNTS ALONE (tools/b865_ends.py dry, %s)' % (ACT, utc()), '',
         '## the zeros below 20: of zeta_K %d (zeta %d, L(s, chi_-23) %d) ; of L(s, psi) %d on the grid of %s (points %d)' % (len(zk), Z['n_zeta'], Z['n_chi'], len(lz), STEP, r['points'])] + out + [
         '## %d s ; no unit file written by the dry run' % int(time.time() - t0), '',
         '### ### **THE ENDS TOOL RUN DRY TO ITS END BELOW HEIGHT 20: COUNTS ALONE, NO PARAMETER PRINTED.**']
    bank('%s_ends_dry.txt' % ACT, L)
    return 0


def search():
    out_name = '%s_ends_search_2.txt' % ACT   # ### the first search's bank kept as it fell (ast.walk read as a listing), this one after the mend
    if rd(out_name):
        print('### the search banked')
        return 0
    src = io.open(os.path.abspath(__file__), encoding='utf-8').read()
    tree = ast.parse(src)
    own = set(id(x) for f in tree.body if isinstance(f, ast.FunctionDef) and f.name == 'search' for x in ast.walk(f))
    NET = {'socket', 'urllib', 'http', 'requests', 'ftplib', 'smtplib', 'ssl', 'subprocess', 'webbrowser'}
    imports, calls_bad, strs_bad, opens = [], [], [], []
    b800u = 'b800_' + 'pu_'
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            imports += [a.name.split('.')[0] for a in n.names]
        elif isinstance(n, ast.ImportFrom):
            imports.append((n.module or '').split('.')[0])
        elif isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in own:
            low = n.value.lower()
            if b800u in n.value or 'zenodo' in low or 'ls-remote' in low or 'git push' in low or 'origin' == low or 'http://' in low or 'https://' in low:
                if n is not tree.body[0].value:
                    strs_bad.append(n.value[:40])
        elif isinstance(n, ast.Call):
            fn = n.func
            name = fn.attr if isinstance(fn, ast.Attribute) else (fn.id if isinstance(fn, ast.Name) else '')
            on_ast = isinstance(fn, ast.Attribute) and isinstance(fn.value, ast.Name) and fn.value.id == 'ast'   # ### ast.walk reads the syntax tree, no folder
            if name in ('open', 'listdir', 'scandir', 'glob', 'iglob', 'walk') and not on_ast:
                opens.append((name, n.lineno))
            if name in ('urlopen', 'request', 'get', 'post', 'connect', 'Popen', 'run', 'check_output', 'system'):
                if not (name == 'get' and isinstance(fn, ast.Attribute)):
                    calls_bad.append((name, n.lineno))
    net = sorted(set(imports) & NET)
    lst = [o for o in opens if o[0] != 'open']
    ok = not net and not calls_bad and not strs_bad and not lst
    L = ['%s -- (R475)(2)(ic): THE SEARCH OF tools/b865_ends.py BY ITS SYNTAX TREE, BEFORE ITS RUN (tools/b865_ends.py search, %s)' % (ACT, utc()), '',
         '## the imports: %s' % ', '.join(sorted(set(imports))),
         '## a module of a network, of a process or of a browser imported: %s' % (', '.join(net) or 'NONE'),
         '## a call that sends to a network or runs a process (urlopen, request, post, connect, Popen, run, check_output, system): %s' % (', '.join('%s at :%d' % c for c in calls_bad) or 'NONE'),
         '## a string, the head and this search`s own words apart, naming the b800 unit prefix, Zenodo, a remote, a push or a url: %s' % (', '.join(strs_bad) or 'NONE'),
         '## a listing of a folder (listdir, scandir, glob, walk): %s' % (', '.join('%s at :%d' % c for c in lst) or 'NONE'),
         '## each open of a file: %s ; each path built by upath() (the prefix %s asserted) or by bank() (the act`s name asserted) or rd() of the act`s own banks, or the read of this file by search()' % (
             ', '.join('%s at :%d' % c for c in opens if c[0] == 'open') or 'NONE', UNIT_PREFIX),
         '## the evaluators of tools/b800_pencil.py called, that file opened by no line of this one: %s' % ', '.join(sorted(set(
             n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name) and n.value.id == 'P'))), '',
         '### ### **THE SEARCH: NETWORK %d ; A PROCESS OR A SEND %d ; A STRING OF THE b800 UNIT FILES, ZENODO, A REMOTE OR A URL %d ; LISTINGS %d ; %s.**' % (len(net), len(calls_bad), len(strs_bad), len(lst), 'AS WANTED' if ok else 'NOT AS WANTED')]
    bank(out_name, L)
    return 0 if ok else 1


ROUTES = dict(search=search, dry=dry, zeros=zeros, field_units=lambda: end_units('field'), controls=controls, field=field,
              far_units=lambda: end_units('far'), far=far, score=score)

if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) != 1 or a[0] not in ROUTES:
        sys.exit(__doc__)
    sys.exit(ROUTES[a[0]]())
