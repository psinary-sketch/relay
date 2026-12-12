# -*- coding: utf-8 -*-
"""b800_pencil.py -- (R410)(5) PART A: THE PENCIL THROUGH THE FIELD'S ZETA FUNCTION, BESIDE tools/b789_lowest_pair.py (imported unedited):
THE MEMBER, THE TRACE, THE BIRTHS ON THE LINE WITH THEIR PARENTS, THE LINE FUNCTION; THE CONTROLS OF [P]; THE TIMINGS OF PART C; THE RUNS.

### UNTRACKED WRITE: data/b800_pu_* -- the tool's unit files (each field's band units by b709's route under the prefix b800_pu_lp_<|D|>_,
### each trace's points, each paused trace's state and each run's units as JSON lines), declared by prefix; quoted nowhere ((R410)(14), (5) PART D).
### THE BANKS IT APPENDS (each committed by the seat at each unit): data/b800_pencil_controls.txt, data/b800_pencil_price.txt, data/b800_pe.txt,
### data/b800_pb.txt, data/b800_pa.txt, data/b800_pd.txt, data/b800_pc.txt, data/b800_scores.txt.
### WHAT IT PRINTS ((R410)(14), (5) PART D): a height to the unit, a real part to four places, a t* to four significant figures, a ratio (and a
### slope) to two places. A control reads its wanted figure inside the tool and prints YES or NO.
###
### [P](0), AS WRITTEN: THE PENCIL F_t = zeta_K + t L(s, psi) at -23, evaluated as F_t = (1 - t/2) zeta_K + (3t/4) Z, Z the control's zeta
### function by b667's engine (b789's carry_engine at 23), zeta_K = zeta L(s, chi_-23) by Arb; at a field of class number 2, F_t = zeta_K + t G,
### G = L(s, chi_d1) L(s, chi_d2) by Arb, the table GENUS18 below (the navigator's, checked by (T-3)). THE QUOTIENT on the line R = zeta_K / L(s, psi)
### (at class number 2, zeta_K / G), its real part, the imaginary part printed as a check. A BIRTH: a turning point of R, t* = -(R there).
### THE TRACE: from a zero of the member at t0 with real part above 1/2, the zero followed as t moves toward 0 by a predictor (ds/dt =
### -(dF/dt) / F') and a chord-Newton corrector, the step in t halved where the correction does not settle. THE SEAT'S TOLERANCES, set here
### before any trace at a test datum ([P](0): "the tolerances and the least step are the seat's"): the trace ends at the line where the real
### part comes within TOL_RE = 0.001 of 1/2 (the navigator's 0.005 tightened, so that the last t stands within its tolerance of t* at a small
### t*); TRACED where the turning point nearest the last height lies within a quarter of the mean spacing and its t* agrees with the last t
### within one part in a hundred or 1e-4, whichever is larger (TOL_T); the least step in t LEAST_DT = 1e-11. A trace that meets the call's
### deadline is PAUSED, its state banked in the unit files, and resumed by the next call ((R397)(2)(i)).
### THE LIST of the lowest pair at a field: b709's band route as b789 calls it (LP.run_band), the evaluator b667's engine at the eleven odd
### fields (the forms x^2 + xy + ((1 + |D|)/4) y^2 b789 carries) and zeta_K + G by Arb in balls at the seven even fields (data/b800_misses.txt (1)),
### the search to max(8 sqrt|D|, 40) ([P](e), the navigator's reading of its cap).
### THE GATES OF PART B: each run reads the controls bank and runs no test datum unless the controls that guard it read AS WANTED there.
### Routes: controls <t1|t2|t3|t4|t5|a|d> ; price <pe|pb|pa|pd> ; pe ; pb [procs] ; pa ; pd ; pc_reach ; score <pe|pb|pa|pd>.
"""
import calendar
import io
import json
import math
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D, T = os.path.join(ROOT, 'data'), os.path.join(ROOT, 'tools')
sys.path.insert(0, T)
NL = chr(10)
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

import b789_lowest_pair as LP      # noqa: E402  ### imported unedited; in memory only, its unit prefix set to this act's and its genus table widened
from flint import acb, arb, ctx    # noqa: E402

CERT, P9 = LP.CERT, LP.P9
ACT = 'b800'
SH = [0.0]
LP.pfx = lambda: 'b800_pu_lp_%d_%s' % (LP.CUR['dq'], 's%d_' % SH[0] if SH[0] else '')   # ### b789's unit files untouched: this act's band units under its own prefix, one for each tiling
GENUS18 = {15: (-3, 5), 20: (-4, 5), 24: (-3, 8), 35: (-7, 5), 40: (-8, 5), 51: (-3, 17), 52: (-4, 13), 88: (-11, 8), 91: (-7, 13), 115: (-23, 5),
           123: (-3, 41), 148: (-4, 37), 187: (-11, 17), 232: (-8, 29), 235: (-47, 5), 267: (-3, 89), 403: (-31, 13), 427: (-7, 61)}
LP.GENUS.update(GENUS18)           # ### in memory: b789's level-1 quotient and dips read at the eighteen ((P-e) BESIDE)
TEST_PE = tuple(sorted(d for d in GENUS18 if d != 24))
PREC = 96
TOL_RE = 0.001
TOL_T = (0.01, 1e-4)
LEAST_DT = 1e-11
H_DIFF = 1e-7
BUDGET = 420
SEEN_23 = (0.4532604748, 16.290216)            # ### data/b725_interference.txt :32, off0 (beta - 1/2, gamma), the bank's SEEN pair
B713_LOW = (0.8000109881, 12.038598628)        # ### data/b713_list.txt :18, the least-height off-line row at -15
SEEN_D = (0.1018356029, 0.0271268439)          # ### data/b764_navigator_predictions.txt :17 (room+ and room- below 20 at -23; :11 prints 0.1018, 0.0271)
SEEN_24 = (0.0876141522, 14.70396653)          # ### data/b764_navigator_predictions.txt :13 and :17 (t* and height at -24)
DIP_C1 = 15.73663298                           # ### data/b764_navigator_predictions.txt :17, the -23 birth near 16 (b789's (C-1) dip near 15.74)
DIP_C3 = 14.70                                 # ### data/b789_lowest_pair_controls.txt :1, (C-3) at -24
CTL = 'b800_pencil_controls.txt'
PRICE = 'b800_pencil_price.txt'
BANK = dict(pe='b800_pe.txt', pb='b800_pb.txt', pa='b800_pa.txt', pd='b800_pd.txt', pc='b800_pc.txt', score='b800_scores.txt')
GUARDS = dict(pe=('T-2', 'T-3', 'T-4', 'T-5'), pb=('T-1', 'T-3', 'T-4'), pa=('A-1', 'A-2', 'A-3'), pd=('D-1', 'D-2', 'T-3'))


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def append(name, lines):
    with io.open(os.path.join(D, name), 'a', encoding='utf-8', newline=NL) as f:
        f.write(NL.join(lines) + NL)
    print(NL.join(lines), flush=True)


def read(name):
    p = os.path.join(D, name)
    return io.open(p, encoding='utf-8').read() if os.path.exists(p) else ''


def put(route, rec):
    rec = dict(rec, at=utc())
    with open(os.path.join(D, 'b800_pu_%s.jsonl' % route), 'ab') as fh:
        fh.write((json.dumps(rec, ensure_ascii=False) + NL).encode('utf-8'))


def got(route):
    p = os.path.join(D, 'b800_pu_%s.jsonl' % route)
    if not os.path.exists(p):
        return []
    return [json.loads(l) for l in io.open(p, encoding='utf-8') if l.strip()]


def sig4(x):
    return '%.4g' % x


def guarded(run):
    """PART B: the controls that guard the run, each read at its last verdict line in the controls bank."""
    txt = read(CTL)
    bad = []
    for c in GUARDS[run]:
        last = [l for l in txt.split(NL) if l.startswith('## (%s) AS WANTED' % c) or l.startswith('## (%s) FAILED' % c)]
        if not last or not last[-1].startswith('## (%s) AS WANTED' % c):
            bad.append(c)
    if bad:
        print('### PART B: THE CONTROLS %s NOT READ AS WANTED IN data/%s -- NO TEST DATUM OF (%s) RUN' % (', '.join(bad), CTL, run))
    return not bad


# ================================================================================ THE MEMBER
CHI = {}


def chi(d):
    if d not in CHI:
        CHI[d] = LP.chi_of(d)[0]
    return CHI[d]


def setup(dq):
    """the engine at dq (b789's carry, which compiles zq again from its source); at an even field b667's zq set, in memory, to zeta_K + G by Arb."""
    LP.carry_engine(dq)
    if dq % 2 == 0:
        chD, c1, c2 = chi(-dq), chi(GENUS18[dq][0]), chi(GENUS18[dq][1])

        def zq_flint(s, prec=200, M_force=None, with_t4=True):
            ctx.prec = prec
            return s.zeta() * s.dirichlet_l(chD) + s.dirichlet_l(c1) * s.dirichlet_l(c2)
        CERT.zq = zq_flint
        return 'zeta_K + G by Arb in balls'
    return 'b667`s engine carried to sqrt(%d)' % dq


def cplx(v):
    return complex(float(v.real.mid()), float(v.imag.mid()))


def parts(dq, s, prec=PREC):
    """(zeta_K, B) at the complex point s, F_t = zeta_K + t B: at -23 B = L(s, psi) = 3Z/4 - zeta_K/2 (so F_t = (1 - t/2) zeta_K + (3t/4) Z);
    at class number 2 B = G."""
    ctx.prec = prec
    a = acb(arb(s.real), arb(s.imag))
    zk = a.zeta() * a.dirichlet_l(chi(-dq))
    if dq == 23:
        b = CERT.zq(a, prec) * 3 / 4 - zk / 2
    else:
        b = a.dirichlet_l(chi(GENUS18[dq][0])) * a.dirichlet_l(chi(GENUS18[dq][1]))
    return cplx(zk), cplx(b)


def F(dq, t, s):
    zk, b = parts(dq, s)
    return zk + t * b, b


def dF(dq, t, s):
    h = H_DIFF
    return (F(dq, t, s + h)[0] - F(dq, t, s - h)[0]) / (2 * h)


def R(dq, r):
    """the quotient on the line at height r: (real part, |imag/real|)."""
    zk, b = parts(dq, complex(0.5, r))
    v = zk / b
    return v.real, (abs(v.imag / v.real) if v.real else float('inf'))


def realform(r, which='psi'):
    """at -23 the completed function on the line times sqrt(cosh(pi r)/pi), real there: Lambda(1/2 + ir) = (sqrt 23/2pi)^s Gamma(s) f(s),
    f = L(s, psi) ('psi'), zeta_K ('K') or Z ('Z'); (value, |imag/real|)."""
    ctx.prec = PREC
    s = acb(arb(1) / 2, arb(r))
    zk = s.zeta() * s.dirichlet_l(chi(-23))
    z = CERT.zq(s, PREC)
    f = dict(psi=z * 3 / 4 - zk / 2, K=zk, Z=z)[which]
    v = CERT.logg_q(s).exp() * f * ((arb.pi() * arb(r)).cosh() / arb.pi()).sqrt()
    re_, im_ = float(v.real.mid()), float(v.imag.mid())
    return re_, (abs(im_ / re_) if re_ else float('inf'))


def spacing(dq, t):
    return LP.spacing(dq, t)


# ================================================================================ THE TRACE
def newton(dq, t, s, it=40, tol=1e-12):
    """a chord-Newton from s at the member t: (s, converged, iterations)."""
    d = dF(dq, t, s)
    if d == 0:
        return s, False, 0
    for k in range(it):
        step = F(dq, t, s)[0] / d
        if abs(step) > 2.0 or abs(s.real - step.real - 0.5) > 1.5:
            return s, False, k + 1        # ### the corrector leaves the strip the evaluator serves (b667's T4 bound holds for |sigma - 1/2| <= 2)
        s = s - step
        if abs(step) < tol:
            return s, True, k + 1
        if k in (5, 12):
            d = dF(dq, t, s)
    return s, False, it


def trace(dq, s0, t0, deadline=None, state=None, max_steps=4000):
    """the trace of [P](0) from s0 at t0 toward 0: dict(end, t_last, s_last, steps, max_excess, points, seconds[, state])."""
    t1 = time.time()
    if state:
        t, dt, steps, mx, g0, spent = state['t'], state['dt'], state['steps'], state['mx'], state['g0'], state['seconds']
        s = complex(state['s'][0], state['s'][1])
        pts = [list(p) for p in state['pts']]
    else:
        s, ok, _k = newton(dq, t0, complex(s0))
        pts = [[t0, s.real, s.imag]]
        if not ok or s.real - 0.5 < TOL_RE:
            return dict(end='NO ZERO OFF THE LINE AT THE START' if ok else 'THE START DOES NOT SETTLE', t_last=t0, s_last=(s.real, s.imag), steps=0,
                        max_excess=s.real - 0.5, points=pts, seconds=time.time() - t1)
        t, dt, steps, mx, g0, spent = t0, -t0 / 40.0, 0, s.real - 0.5, s.imag, 0.0
    end = None
    while steps < max_steps:
        if s.real - 0.5 < TOL_RE:
            end = 'LINE'
            break
        if deadline is not None and time.time() > deadline:
            st = dict(t=t, dt=dt, steps=steps, mx=mx, g0=g0, s=[s.real, s.imag], pts=pts, seconds=spent + time.time() - t1)
            return dict(end='PAUSED', t_last=t, s_last=(s.real, s.imag), steps=steps, max_excess=mx, points=pts, seconds=st['seconds'], state=st)
        if abs(dt) < LEAST_DT:
            end = 'NOT TRACED: THE CORRECTION DOES NOT SETTLE AT THE LEAST STEP'
            break
        if abs(s.imag - g0) > 25:
            end = 'NOT TRACED: THE PATH LEAVES THE HEIGHTS SERVED'
            break
        tn = t + dt
        if tn <= 0:
            if t < 1e-9:
                end = 'NOT TRACED: NO MEETING FOR t > 0'
                break
            dt = -t / 2.0
            tn = t + dt
        b = F(dq, t, s)[1]
        d = dF(dq, t, s)
        sp = s - (b / d) * dt if d != 0 else s
        sn, ok, k = newton(dq, tn, sp, it=12, tol=1e-12)
        if ok and sn.real > 0.5 and abs(sn - s) < 0.3 and abs(sn - sp) < max(0.5 * abs(sp - s), 2e-4):
            s, t = sn, tn
            steps += 1
            mx = max(mx, s.real - 0.5)
            pts.append([t, s.real, s.imag])
            if k <= 4:
                dt = max(dt * 1.5, -t0 / 20.0)
        else:
            dt /= 2.0
    if end is None:
        end = 'NOT TRACED: THE STEPS RAN OUT'
    return dict(end=end, t_last=t, s_last=(s.real, s.imag), steps=steps, max_excess=mx, points=pts, seconds=spent + time.time() - t1)


def golden_ext(f, a, b, sign, tol=1e-7):
    """the extremum of f on [a, b]: sign +1 a minimum, -1 a maximum; (x, f(x))."""
    g = (math.sqrt(5) - 1) / 2
    h = lambda x: sign * f(x)   # noqa: E731
    c, d_ = b - g * (b - a), a + g * (b - a)
    fc, fd = h(c), h(d_)
    while b - a > tol:
        if fc < fd:
            b, d_, fd = d_, c, fc
            c = b - g * (b - a)
            fc = h(c)
        else:
            a, c, fc = c, d_, fd
            d_ = a + g * (b - a)
            fd = h(d_)
    x = (a + b) / 2
    return x, f(x)


def turning_points(f, lo, hi, n=40, tol=1e-7):
    """the turning points of f on [lo, hi] from a grid of n steps, each refined: [(x, f there, 'min' | 'max')]."""
    xs = [lo + (hi - lo) * k / n for k in range(n + 1)]
    vs = [f(x) for x in xs]
    out = []
    for k in range(1, n):
        if vs[k] < vs[k - 1] and vs[k] <= vs[k + 1]:
            x, v = golden_ext(f, xs[k - 1], xs[k + 1], +1, tol)
            out.append((x, v, 'min'))
        elif vs[k] > vs[k - 1] and vs[k] >= vs[k + 1]:
            x, v = golden_ext(f, xs[k - 1], xs[k + 1], -1, tol)
            out.append((x, v, 'max'))
    return out


def birth_at(dq, tr):
    """the birth read on the line at the trace's last height: (height, t*, kind, TRACED?, why)."""
    h = tr['s_last'][1]
    sp = spacing(dq, h)
    tps = turning_points(lambda r: R(dq, r)[0], h - sp / 3, h + sp / 3)
    if not tps:
        return None, None, None, False, 'NOT TRACED: NO TURNING POINT AT THE PATH`S END'
    x, v, kind = min(tps, key=lambda p: abs(p[0] - h))
    ts = -v
    tol = max(TOL_T[0] * abs(ts), TOL_T[1])
    ok = abs(x - h) <= sp / 4 and abs(ts - tr['t_last']) <= tol
    why = 'TRACED' if ok else 'NOT TRACED: THE TURNING POINT %s' % ('BEYOND A QUARTER SPACING' if abs(x - h) > sp / 4 else 'T* DIFFERS FROM THE LAST t')
    return x, ts, kind, ok, why


def is_zeta1(p):
    return p is not None and p[1] == 'a zero of zeta' and abs(p[0] - 14.134725141734693) < 1e-6


def kinds(pb, pa):
    k = lambda p: ('zeta' if p[1] == 'a zero of zeta' else 'L(chi_D)') if p else 'none'   # noqa: E731
    return '%s (height %s) ; %s (height %s)' % (k(pb), round(pb[0]) if pb else '-', k(pa), round(pa[0]) if pa else '-')


# ================================================================================ THE LIST: THE LOWEST PAIR AT A FIELD
SHIFTS = (0.0, 1.0, 4.0, 7.0)


def chain_any(dq, t_end, cap):
    """the chain under b789's tiling, and where a band ends INCOMPLETE (its off-line zeros short of its count), again under a tiling whose
    first band is shortened by 1, 4 or 7 (b800's mend after (T-5)'s first run: at -15 the lowest pair stands 0.04 above b789's band edge 12):
    (state, bands, the pair, top, shift)."""
    for sh in SHIFTS:
        st, bands, z, top = chain(dq, t_end, cap, sh)
        if st != 'INCOMPLETE':
            return st, bands, z, top, sh
    return st, bands, z, top, sh


def chain(dq, t_end, cap, shift=0.0):
    """b789's lowest_pair without its carry (setup has carried the engine, and at an even field set the evaluator); the first band shortened by shift."""
    SH[0] = shift
    lo, bands = LP.T_START, []
    while True:
        if float(lo) >= cap - 1e-5:
            return 'BEYOND REACH', bands, None, float(lo)
        hi = min(float(lo) + LP.W - (shift if not bands else 0.0), cap)
        hi_s = ('%.6f' % hi).rstrip('0').rstrip('.')
        r = LP.run_band(lo, hi_s, t_end)
        if isinstance(r, str):
            return r, bands, None, float(lo)
        bands.append(r)
        U = LP.units()
        if r['off']:
            z = min(U[('offline', r['key'])]['zeros'], key=lambda w: float(w['im']))
            return 'FOUND', bands, z, r['t_hi']
        lo = U[('count', r['key'])]['t_hi']


def field_unit(dq, t_end, pause_route):
    """one field: the lowest pair by the list, its trace from t = 1 (paused at the deadline and resumed), the birth and its parents.
    Returns a dict or the string 'BUDGET'."""
    t0 = time.time()
    ev = setup(dq)
    cap = max(8 * math.sqrt(dq), 40.0)
    st, bands, z, top, sh = chain_any(dq, t_end, cap)
    if st == 'BUDGET':
        return 'BUDGET'
    if st == 'BEYOND REACH':
        return dict(dq=dq, state='BEYOND REACH', evaluator=ev, bands=len(bands), top=top, cap=cap, shift=sh)
    if st != 'FOUND':
        return dict(dq=dq, state='NOT REACHED: THE BAND %s UNDER EACH TILING' % st, evaluator=ev, bands=len(bands), top=top, cap=cap, shift=sh)
    beta, gam = float(z['re']), float(z['im'])
    prev = [p for p in got(pause_route) if p['dq'] == dq]
    state = prev[-1]['state'] if prev else None
    tr = trace(dq, complex(beta, gam), 1.0, deadline=t_end + 60, state=state)
    if tr['end'] == 'PAUSED':
        put(pause_route, dict(dq=dq, state=tr['state']))
        print('### the trace at -%d PAUSED at t %s after %d steps -- call again' % (dq, sig4(tr['t_last']), tr['steps']))
        return 'BUDGET'
    put('trace', dict(tag='field_%d' % dq, dq=dq, end=tr['end'], t_last=tr['t_last'], s_last=list(tr['s_last']), steps=tr['steps'], points=tr['points']))
    x = ts = kind = None
    ok, why, pb, pa = False, tr['end'], None, None
    if tr['end'] == 'LINE':
        x, ts, kind, ok, why = birth_at(dq, tr)
        if x is not None:
            pb, pa = LP.parents(dq, x)
    dip = LP.dip_and_parents(dq, gam, level=1)[0]
    same = dip is not None and x is not None and abs(dip[0] - x) < 0.01
    return dict(dq=dq, state='FINISHED' if ok else 'NOT TRACED', evaluator=ev, bands=len(bands), cap=cap, beta=beta, gamma=gam, trace_end=tr['end'],
                steps=tr['steps'], t_last=tr['t_last'], birth=x, tstar=ts, kind=kind, why=why, parents=[pb, pa], success=bool(ok and (is_zeta1(pb) or is_zeta1(pa))),
                ratio=gam / math.sqrt(dq), dip=dip, dip_is_birth=same, trace_seconds=tr['seconds'], seconds=time.time() - t0, shift=sh)


def field_row(u):
    if u['state'] == 'BEYOND REACH' or u['state'].startswith('NOT REACHED'):
        return 'field -%d | %s | the evaluator %s | bands %d to height %d (cap %d) | %s' % (u['dq'], u['state'], u['evaluator'], u['bands'], round(u.get('top') or 0), round(u.get('cap') or 0), utc())
    pb, pa = u['parents']
    return ('field -%d | %s | the evaluator %s | the list in %d bands, the first shortened by %s | the lowest pair: height %d, real part %.4f | the trace from t = 1: %s, steps %d | the birth: height %s, t* %s | %s | '
            'the parents: %s | the lowest zero of zeta a parent: %s | BESIDE: ratio %.2f ; the lowest dip in (-1, 0) by b789`s route %s, %s the birth | %s') % (
        u['dq'], u['state'], u['evaluator'], u['bands'], u.get('shift', 0.0), round(u['gamma']), u['beta'], u['trace_end'], u['steps'], round(u['birth']) if u['birth'] is not None else '-',
        sig4(u['tstar']) if u['tstar'] is not None else '-', u['why'], kinds(pb, pa), 'YES' if u['success'] else 'NO', u['ratio'],
        ('at height %d' % round(u['dip'][0])) if u['dip'] else 'NONE', 'IS' if u['dip_is_birth'] else 'IS NOT', utc())


# ================================================================================ (T-3): THE DIRICHLET SERIES
def series_form(a, b, c, X=20000):
    """r(n) for the form a x^2 + b x y + c y^2 (positive definite), n <= X, by enumeration."""
    disc = 4 * a * c - b * b
    r = {}
    ymax = int(math.isqrt(4 * a * X // disc)) + 2
    for y in range(-ymax, ymax + 1):
        rem = 4 * a * X - disc * y * y
        if rem < 0:
            continue
        w = (math.sqrt(rem) + 2) / (2 * a)
        x0 = -b * y / (2.0 * a)
        for x in range(int(math.floor(x0 - w)), int(math.ceil(x0 + w)) + 1):
            q = a * x * x + b * x * y + c * y * y
            if 0 < q <= X:
                r[q] = r.get(q, 0) + 1
    return r


def series_val(coef, s, dq, X=20000, scale=1):
    """sum coef(n) n^-s, with b789 (C-5)'s tail for a count N(t) <= A t + B sqrt(t) + 1 (A = 8/sqrt|D|, B = 2 + 4/sqrt|D|) times `scale`."""
    tot = acb(0)
    for n, v in coef.items():
        if v:
            assert v == int(v)
            tot += int(v) * acb(n) ** (-s)
    sq = arb(dq).sqrt()
    A, B = 8 / sq, 2 + 4 / sq
    sg, Xa = s.real, arb(X)
    tail = (A * Xa + B * Xa.sqrt() + 1) * Xa ** (-sg) + A * sg * Xa ** (1 - sg) / (sg - 1) + B * sg * Xa ** (arb(1) / 2 - sg) / (2 * sg - 1)
    tb = arb(0, (tail * scale).upper())
    return tot + acb(tb, tb)


def principal(dq):
    return (1, 1, (1 + dq) // 4) if dq % 2 else (1, 0, dq // 4)


# ================================================================================ THE CONTROLS
def controls(part, *a):
    if not LP.free_ok():
        return 6
    t0 = time.time()
    if part == 't1':
        setup(23)
        b, g = SEEN_23
        prev = got('t1_pause')
        tr = trace(23, complex(0.5 + b, g), 2.0, deadline=t0 + BUDGET + 60, state=prev[-1]['state'] if prev else None)
        if tr['end'] == 'PAUSED':
            put('t1_pause', dict(state=tr['state']))
            print('### (T-1) the trace PAUSED at t %s after %d steps -- call `controls t1` again' % (sig4(tr['t_last']), tr['steps']))
            return 3
        put('trace', dict(tag='t1', dq=23, end=tr['end'], t_last=tr['t_last'], s_last=list(tr['s_last']), steps=tr['steps'], seconds=tr['seconds'], points=tr['points']))
        x, ts, kind, ok, why = birth_at(23, tr) if tr['end'] == 'LINE' else (None, None, None, False, tr['end'])
        pb, pa = LP.parents(23, x) if x is not None else (None, None)
        ok_t = ts is not None and sig4(ts) == sig4(SEEN_D[0])
        ok_d = x is not None and abs(x - DIP_C1) < 0.01
        okk = ok and ok_t and ok_d
        append(CTL, [
            '## (T-1) -23 (%s): the bank`s SEEN pair (data/b725_interference.txt :32, height %d, real part %.4f) traced from t = 2: %s, steps %d, the last t %s ; the birth: height %s, t* %s, a %s of R ; %s ; %d s' % (
                utc(), round(g), 0.5 + b, tr['end'], tr['steps'], sig4(tr['t_last']), round(x) if x is not None else '-', sig4(ts) if ts is not None else '-', kind, why, int(time.time() - t0)),
            '## (T-1) the bank`s SEEN t* (data/b764_navigator_predictions.txt :7, 0.1018) to four significant figures: %s ; the dip near 16 (b789`s (C-1), the bank`s :17 birth near 15.74) within 0.01: %s ; the parents %s' % (
                'YES' if ok_t else 'NO', 'YES' if ok_d else 'NO', kinds(pb, pa)),
            '## (T-1) %s' % ('AS WANTED' if okk else 'FAILED')])
        return 0
    if part == 't2':
        u = field_unit(24, t0 + BUDGET, 't2_pause')
        if u == 'BUDGET':
            print('### call `controls t2` again')
            return 3
        put('t2', u)
        ok_t = u.get('tstar') is not None and sig4(u['tstar']) == sig4(SEEN_24[0])
        ok_d = u.get('birth') is not None and abs(u['birth'] - DIP_C3) < 0.01
        okk = u['state'] == 'FINISHED' and ok_t and ok_d and u['success']
        append(CTL, [
            '## (T-2) -24 (%s): %s' % (utc(), field_row(u)),
            '## (T-2) TRACED: %s ; the bank`s SEEN t* (data/b764_navigator_predictions.txt :13, 0.0876) to four significant figures: %s ; the dip of (C-3) (data/b789_lowest_pair_controls.txt :1, 14.70) within 0.01: %s ; the lowest zero of zeta a parent: %s ; the call`s seconds %d, its trace %d' % (
                'YES' if u['state'] == 'FINISHED' else 'NO', 'YES' if ok_t else 'NO', 'YES' if ok_d else 'NO', 'YES' if u.get('success') else 'NO', int(time.time() - t0), int(u.get('trace_seconds') or 0)),
            '## (T-2) %s' % ('AS WANTED' if okk else 'FAILED')])
        return 0
    if part == 't3':
        L, okk, struck = [], True, []
        pts = ('0.0', '10.0', '40.0')
        # ### -23: zeta_K and L(s, psi) against the series of the two classes, P = (1, 1, 6) and Q = (2, 1, 3): zeta_K = (r_P + 2 r_Q)/2,
        # ### L(s, psi) = (r_P - r_Q)/2 (data/b725_interference.txt :8-:9); the member at t = 2 against 3/2 times the series of P
        setup(23)
        rP, rQ = series_form(1, 1, 6), series_form(2, 1, 3)
        ns = set(rP) | set(rQ)
        cK = dict((n, (rP.get(n, 0) + 2 * rQ.get(n, 0)) // 2) for n in ns)
        cL = dict((n, (rP.get(n, 0) - rQ.get(n, 0)) // 2) for n in ns)
        cF = dict((n, 3 * rP.get(n, 0) // 2) for n in rP)
        assert all((rP.get(n, 0) + 2 * rQ.get(n, 0)) % 2 == 0 and (rP.get(n, 0) - rQ.get(n, 0)) % 2 == 0 for n in ns) and all(v % 2 == 0 for v in rP.values())
        res = []
        for im_ in pts:
            ctx.prec = 200
            s = acb(arb('2.4'), arb(im_))
            zk = s.zeta() * s.dirichlet_l(chi(-23))
            z = CERT.zq(s, 200)
            lp = z * 3 / 4 - zk / 2
            fm = (1 - arb(2) / 2) * zk + (arb(3) * 2 / 4) * z
            res.append((bool(zk.overlaps(series_val(cK, s, 23, scale=1.5))), bool(lp.overlaps(series_val(cL, s, 23, scale=1.0))), bool(fm.overlaps(series_val(cF, s, 23, scale=1.5)))))
        ok23 = all(all(r) for r in res)
        okk = okk and ok23
        L.append('  (T-3) -23, Re s = 2.4, Im s = 0, 10, 40: zeta_K = zeta L(s, chi_-23) by Arb against (r_P + 2 r_Q)/2 ; L(s, psi) = 3Z/4 - zeta_K/2 (b667`s engine) against (r_P - r_Q)/2 ; the member at t = 2 against 3/2 the series of (1, 1, 6) ; P = (1, 1, 6), Q = (2, 1, 3), each to 20,000 with its tail: OVERLAP %s ; %s' % (
            res, 'AS WANTED' if ok23 else 'FAILED'))
        fund = lambda d: (d % 4 == 1) or (d % 4 == 0 and (d // 4) % 4 in (2, 3))   # noqa: E731
        for dq in sorted(GENUS18):
            d1, d2 = GENUS18[dq]
            prod_ok = d1 * d2 == -dq and fund(d1) and fund(d2)
            setup(dq)
            a_, b_, c_ = principal(dq)
            rr = series_form(a_, b_, c_)
            res = []
            for im_ in pts:
                ctx.prec = 200
                s = acb(arb('2.4'), arb(im_))
                m1 = s.zeta() * s.dirichlet_l(chi(-dq)) + s.dirichlet_l(chi(d1)) * s.dirichlet_l(chi(d2))
                ser = series_val(rr, s, dq)
                o = [bool(m1.overlaps(ser))]
                if dq % 2:
                    o.append(bool(CERT.zq(s, 200).overlaps(ser)))
                res.append(all(o))
            ok = prod_ok and all(res)
            okk = okk and ok
            if not ok:
                struck.append(dq)
            L.append('  (T-3) -%d = (%d)(%d): two fundamental discriminants of product -%d: %s ; the member at t = 1, zeta_K + G by Arb%s, against the series of the principal form (%d, %d, %d) to 20,000 with its tail at Re s = 2.4, Im s = 0, 10, 40: OVERLAP %s ; %s' % (
                dq, d1, d2, dq, prod_ok, ' and b667`s engine carried', a_, b_, c_, res, 'AS WANTED' if ok else 'FAILED -- THE ROW STRUCK, THE FIELD BEYOND REACH') if dq % 2 else
                '  (T-3) -%d = (%d)(%d): two fundamental discriminants of product -%d: %s ; the member at t = 1, zeta_K + G by Arb, against the series of the principal form (%d, %d, %d) to 20,000 with its tail at Re s = 2.4, Im s = 0, 10, 40: OVERLAP %s ; %s' % (
                dq, d1, d2, dq, prod_ok, a_, b_, c_, res, 'AS WANTED' if ok else 'FAILED -- THE ROW STRUCK, THE FIELD BEYOND REACH'))
        append(CTL, ['## (T-3) (%s): what a member is made of against a direct Dirichlet series at three points of real part 2.4' % utc()] + L + [
            '## (T-3) the rows struck: %s ; %d s' % (', '.join('-%d' % d for d in struck) or 'NONE', int(time.time() - t0)),
            '## (T-3) %s' % ('AS WANTED' if okk else 'FAILED')])
        return 0
    if part == 't4':
        L, okk = [], True
        for dq, s0 in ((23, complex(0.5 + SEEN_23[0], SEEN_23[1])), (24, complex(0.85, 14.7)), (15, complex(0.8, 12.04))):
            setup(dq)
            tr = trace(dq, s0, 0.0)
            none = tr['end'] in ('NO ZERO OFF THE LINE AT THE START', 'THE START DOES NOT SETTLE')
            okk = okk and none
            L.append('  (T-4) -%d at t = 0 from the point off the line at height %d, real part %.4f: %s ; a zero of the member off the line and a birth: %s' % (
                dq, round(s0.imag), s0.real, tr['end'], 'NONE' if none else 'FOUND'))
        append(CTL, ['## (T-4) (%s): at t = 0 a trace begun off the line returns no zero of the member off the line and no birth' % utc()] + L + [
            '## (T-4) %d s' % int(time.time() - t0), '## (T-4) %s' % ('AS WANTED' if okk else 'FAILED')])
        return 0
    if part == 't5':
        setup(15)
        st, bands, z, top, sh = chain_any(15, t0 + BUDGET, 40.0)
        if st == 'BUDGET':
            print('### call `controls t5` again')
            return 3
        ok = st == 'FOUND' and abs(float(z['re']) - B713_LOW[0]) < 1e-6 and abs(float(z['im']) - B713_LOW[1]) < 1e-6
        append(CTL, [
            '## (T-5) -15 (%s): the tool`s lowest pair %s, by b709`s band route over b667`s engine carried to sqrt(15), bands %d, the first shortened by %s ; the record`s least-height off-line row (data/b713_list.txt :18) height %d, real part %.4f ; EQUAL at 1e-6: %s ; %d s' % (
                utc(), ('height %d, real part %.4f' % (round(float(z['im'])), float(z['re']))) if z else st, len(bands), sh, round(B713_LOW[1]), B713_LOW[0], 'YES' if ok else 'NO', int(time.time() - t0)),
            '## (T-5) %s' % ('AS WANTED' if ok else 'FAILED')])
        return 0
    if part == 'a':
        return pa_controls()
    if part == 'd':
        return pd_controls()
    print('controls: t1 | t2 | t3 | t4 | t5 | a | d')
    return 2


# ================================================================================ PART C, THE PRICE
def control_pairs(hmax=325.0):
    """the control's certified off-line pairs (data/b725_interference.txt, complete to 445), height up to hmax, rising: [(gamma, beta - 1/2, name)]."""
    out = []
    for l in io.open(os.path.join(D, 'b725_interference.txt'), encoding='utf-8'):
        p = l.split()
        if p and p[0].startswith('off') and p[0][3:].isdigit():
            g = float(p[2])
            if g <= hmax:
                out.append((g, float(p[1]), p[0]))
    return sorted(out)


def price(part, *a):
    if not LP.free_ok():
        return 6
    t0 = time.time()
    if part == 'pe':
        u = [x for x in got('t2')]
        if not u:
            print('### (T-2) not banked')
            return 2
        u = u[-1]
        append(PRICE, ['## PART C, (P-e) (%s): one field, the control field -24 of (T-2): %d s, its trace %d s, bands %d (data/b800_pencil_controls.txt) ; the readings` bank data/b800_readings.txt (relay 60e72140) ; at that unit the seventeen fields %.2f h, the larger fields priced above it by their caps' % (
            utc(), int(u['seconds']), int(u['trace_seconds']), u['bands'], 17 * u['seconds'] / 3600)])
        return 0
    if part == 'pb':
        setup(23)
        hi = [p for p in control_pairs() if p[0] > 300]
        g2, b2, n2 = hi[0]
        tr = trace(23, complex(0.5 + b2, g2), 2.0, deadline=t0 + 480)
        s2 = time.time() - t0
        n = len(control_pairs()) - 1
        frac = (2.0 - tr['t_last']) / 2.0
        est = s2 / max(frac, 1e-6) if tr['end'] == 'PAUSED' else s2
        append(PRICE, ['## PART C, (P-b) (%s): one trace at a pair above height 300 (%s, height %d) from t = 2: %d s, steps %d, %s%s (no t* read here) ; the trace of (T-1) at the control`s pair, its steps in data/b800_pencil_controls.txt ; the readings` bank data/b800_readings.txt (relay 60e72140)' % (
            utc(), n2, round(g2), int(s2), tr['steps'], tr['end'], (' at t %s, so the whole trace near %d s' % (sig4(tr['t_last']), est)) if tr['end'] == 'PAUSED' else ''),
            '## PART C, (P-b): pairs of height up to 325 beside the SEEN pair %d ; at %d s a trace, in four processes at once %.2f h' % (n, est, n * est / 3600 / 4)])
        return 0
    if part == 'pa':
        setup(23)
        hi = [p for p in control_pairs() if p[0] > 300]
        g2, b2, n2 = hi[0]
        sp = spacing(23, g2)
        f = lambda r: realform(r, 'Z')[0]   # noqa: E731
        e = extremum(f, g2, sp)
        s1 = time.time() - t0
        n = len(control_pairs()) - 1
        append(PRICE, ['## PART C, (P-a) (%s): one extremum of the line function, at the pair %s (height %d), its curvature not taken: %d s ; the pairs %d, so near %.2f h with the curvatures ; the readings` bank data/b800_readings.txt (relay 60e72140)' % (
            utc(), n2, round(g2), int(s1), n, n * (s1 + 6 * s1 / 80) / 3600)])
        return 0
    if part == 'pd':
        setup(23)
        v = R(23, 444.9)
        s1 = time.time() - t0
        t1 = time.time()
        ch = chi(-23)
        for k in range(50):
            ch.hardy_z(acb(arb(440 + 0.05 * k)))
        s2 = (time.time() - t1) / 50
        append(PRICE, ['## PART C, (P-d) (%s): one value of the quotient near height 445: %.2f s (|Im/Re| %.1e) ; one value of the Hardy Z of L(s, chi_-23) there %.4f s ; the zeros of zeta_K to 445 near 690, so the ends and midpoints near %.2f h and the list near %.2f h ; the readings` bank data/b800_readings.txt (relay 60e72140)' % (
            utc(), s1, v[1], s2, 2 * 690 * s1 / 3600, (445 / 0.05 + 690 * 32) * s2 / 3600)])
        return 0
    print('price: pe | pb | pa | pd')
    return 2


# ================================================================================ (P-e) THE SEVENTEEN FIELDS
def pe(*a):
    if not LP.free_ok() or not guarded('pe'):
        return 6
    t0 = time.time()
    rows = read(BANK['pe'])
    ctl = read(CTL)
    for dq in TEST_PE:
        if ('field -%d |' % dq) in rows:
            continue
        if not rows:
            append(BANK['pe'], ['b800 -- (R410)(5), (P-e): THE SEVENTEEN FIELDS OF CLASS NUMBER 2 OTHER THAN -24, IN RISING |D|, ONE ROW A FIELD, appended and committed at each field by tools/b800_pencil.py `pe` (heights to the unit, real parts to four places, t* to four significant figures, ratios to two places; each field`s units data/b800_pu_*, quoted nowhere)', ''])
            rows = 'x'
        if ('  (T-3) -%d = ' % dq) in ctl and 'THE ROW STRUCK' in [l for l in ctl.split(NL) if l.startswith('  (T-3) -%d = ' % dq)][-1]:
            append(BANK['pe'], ['field -%d | BEYOND REACH | the row of the genus table struck by (T-3) | %s' % (dq, utc())])
            return 0
        u = field_unit(dq, t0 + BUDGET, 'pe_pause')
        if u == 'BUDGET':
            print('### THE CALL`S BUDGET inside field -%d -- call `pe` again' % dq)
            return 3
        put('pe', u)
        append(BANK['pe'], [field_row(u)])
        return 0      # ### one field a call: the seat commits the bank at each unit
    print('### (P-e): every field banked')
    return 0


# ================================================================================ (P-b) THE ORDER OF BIRTHS
def _pb_one(args):
    g, b, name, state, deadline = args
    setup(23)
    tr = trace(23, complex(0.5 + b, g), 2.0, deadline=deadline, state=state)
    if tr['end'] == 'PAUSED':
        return dict(name=name, paused=True, state=tr['state'], t_last=tr['t_last'], steps=tr['steps'])
    x = ts = kind = None
    ok, why = False, tr['end']
    if tr['end'] == 'LINE':
        x, ts, kind, ok, why = birth_at(23, tr)
    return dict(name=name, paused=False, gamma=g, excess=b, end=tr['end'], steps=tr['steps'], t_last=tr['t_last'], s_last=list(tr['s_last']), birth=x, tstar=ts,
                kind=kind, traced=ok, why=why, max_excess=tr['max_excess'], seconds=tr['seconds'], points=tr['points'])


def pb_row(u):
    return 'pair %s | height %d, real part at t = 2 %.4f | %s | steps %d | the birth: height %s, t* %s | the greatest distance from the line for 0 < t <= 2: %.4f | %d s | %s' % (
        u['name'], round(u['gamma']), 0.5 + u['excess'], u['why'], u['steps'], round(u['birth']) if u['birth'] is not None else '-',
        sig4(u['tstar']) if u['tstar'] is not None else '-', u['max_excess'], int(u['seconds']), utc())


def pb(procs='4', *a):
    import multiprocessing as mpr
    if not LP.free_ok() or not guarded('pb'):
        return 6
    t0 = time.time()
    rows = read(BANK['pb'])
    todo = [q for q in control_pairs() if q[2] != 'off0' and ('pair %s |' % q[2]) not in rows]
    if not todo:
        print('### (P-b): every pair banked')
        return 0
    if not rows:
        append(BANK['pb'], ['b800 -- (R410)(5), (P-b): THE CONTROL`S CERTIFIED PAIRS OFF THE LINE TO HEIGHT 325 (data/b725_interference.txt), THE SEEN PAIR LEFT OUT, EACH TRACED FROM t = 2 TOWARD 0, IN RISING HEIGHT, appended and committed at each call by tools/b800_pencil.py `pb` (heights to the unit, real parts to four places, t* to four significant figures; each trace`s points data/b800_pu_trace.jsonl, quoted nowhere)', ''])
    pause = {}
    for p in got('pb_pause'):
        pause[p['name']] = p['state']
    n = int(procs)
    batch = [(g, b, name, pause.get(name), t0 + 430) for g, b, name in todo[:n]]
    pool = mpr.Pool(n)
    try:
        res = pool.map(_pb_one, batch)
    finally:
        pool.close()
        pool.join()
    done = 0
    for u in res:
        if u['paused']:
            put('pb_pause', dict(name=u['name'], state=u['state']))
            print('  pair %s PAUSED at t %s, steps %d' % (u['name'], sig4(u['t_last']), u['steps']))
            continue
        put('trace', dict(tag='pb_%s' % u['name'], dq=23, end=u['end'], t_last=u['t_last'], s_last=u['s_last'], steps=u['steps'], points=u['points']))
        append(BANK['pb'], [pb_row(u)])
        done += 1
    print('### (P-b): %d pairs banked this call ; %d left ; %d s' % (done, len(todo) - done, int(time.time() - t0)))
    return 0 if done == len(todo) else 3


# ================================================================================ (P-a) VISIBILITY
H_C = 0.002


def extremum(f, g, sp, n=80):
    """the zero of f' nearest g on [g - sp, g + sp]: (r0, f(r0)) or None."""
    best = None
    for x, v, _k in turning_points(f, g - sp, g + sp, n=n, tol=1e-8):
        if best is None or abs(x - g) < abs(best[0] - g):
            best = (x, v)
    return best


def curvature(f, r0, h):
    return (f(r0 + h) - 2 * f(r0) + f(r0 - h)) / (h * h)


def pa_one(g, b, name):
    sp = spacing(23, g)
    f = lambda r: realform(r, 'Z')[0]   # noqa: E731
    e = extremum(f, g, sp)
    if e is None:
        return dict(name=name, gamma=g, excess=b, state='NOT QUALIFYING (no extremum of the line function within one spacing)')
    r0, v0 = e
    if abs(r0 - g) > sp / 2:
        return dict(name=name, gamma=g, excess=b, state='NOT QUALIFYING (the nearest extremum %.2f of a spacing away)' % (abs(r0 - g) / sp), r0=r0)
    c1, c2 = curvature(f, r0, H_C), curvature(f, r0, H_C / 2)
    stable = c2 != 0 and abs(c1 - c2) <= 5e-4 * abs(c2)
    if not stable:
        return dict(name=name, gamma=g, excess=b, state='LEFT OUT (the curvature at the steps %g and %g not agreeing to three figures)' % (H_C, H_C / 2), r0=r0)
    m, c = abs(v0), abs(c2)
    ratio = b / math.sqrt(2 * m / c)
    return dict(name=name, gamma=g, excess=b, state='QUALIFYING', r0=r0, m=m, c=c, ratio=ratio, inside=0.67 <= ratio <= 1.5)


def pa_row(u):
    if u['state'] != 'QUALIFYING':
        return 'pair %s | height %d, real part %.4f | %s | %s' % (u['name'], round(u['gamma']), 0.5 + u['excess'], u['state'], utc())
    return 'pair %s | height %d, real part %.4f | QUALIFYING | the extremum within %.2f of a spacing | the ratio %.2f, in [0.67, 1.5]: %s | %s' % (
        u['name'], round(u['gamma']), 0.5 + u['excess'], abs(u['r0'] - u['gamma']) / spacing(23, u['gamma']), u['ratio'], 'YES' if u['inside'] else 'NO', utc())


def pa_controls():
    setup(23)
    t0 = time.time()
    b, g = SEEN_23
    u = pa_one(g, b, 'off0')
    ok1 = u['state'] == 'QUALIFYING' and ('%.2f' % u['ratio']) == '0.93'
    t1 = time.time() - t0
    im = [realform(r, 'Z')[1] for r in (20.5, 150.5, 300.5)]
    ok2 = all(x < 1e-10 for x in im)
    pl = lambda r: 0.0371 + (2.9 / 2) * (r - 41.3) ** 2   # noqa: E731
    e = extremum(pl, 41.25, 0.3)
    c = curvature(pl, e[0], H_C / 2) if e else float('nan')
    ok3 = e is not None and abs(e[0] - 41.3) < 1e-6 and abs(e[1] - 0.0371) < 1e-9 and abs(c - 2.9) < 1e-5
    append(CTL, [
        '## (A-1) -23 (%s): at the SEEN pair (height %d) the ratio %s ; the bank`s SEEN figure (data/b764_navigator_predictions.txt :5, 0.93) to two places: %s ; one extremum with its curvature %.1f s' % (
            utc(), round(g), ('%.2f' % u['ratio']) if u.get('ratio') is not None else u['state'], 'YES' if ok1 else 'NO', t1),
        '## (A-1) %s' % ('AS WANTED' if ok1 else 'FAILED'),
        '## (A-2) the line function real on the line: |Im/Re| at heights 20, 150 and 300: %s ; each below 1e-10: %s' % (', '.join('%.1e' % x for x in im), 'YES' if ok2 else 'NO'),
        '## (A-2) %s' % ('AS WANTED' if ok2 else 'FAILED'),
        '## (A-3) a planted m + (c/2)(r - r0)^2 with r0 41.3, m 0.0371, c 2.9: returned r0 %.6f, m %.6f, c %.6f ; equal: %s' % (e[0], e[1], c, 'YES' if ok3 else 'NO') if e else '## (A-3) no extremum returned',
        '## (A-3) %s ; %d s' % ('AS WANTED' if ok3 else 'FAILED', int(time.time() - t0))])
    return 0


def pa(*a):
    if not LP.free_ok() or not guarded('pa'):
        return 6
    setup(23)
    t0 = time.time()
    rows = read(BANK['pa'])
    if not rows:
        append(BANK['pa'], ['b800 -- (R410)(5), (P-a): THE CONTROL`S CERTIFIED PAIRS TO HEIGHT 325, THE SEEN PAIR LEFT OUT, EACH WITH THE LINE FUNCTION`S NEAREST EXTREMUM, IN RISING HEIGHT, by tools/b800_pencil.py `pa` (the curvature by central differences at the steps 0.002 and 0.001, agreeing to three figures or the pair LEFT OUT; heights to the unit, real parts to four places, ratios to two places)', ''])
    n = 0
    for g, b, name in control_pairs():
        if name == 'off0' or ('pair %s |' % name) in rows:
            continue
        if time.time() - t0 > BUDGET:
            print('### call `pa` again')
            return 3
        u = pa_one(g, b, name)
        put('pa', u)
        append(BANK['pa'], [pa_row(u)])
        n += 1
    print('### (P-a): %d banked this call ; every pair banked' % n)
    return 0


# ================================================================================ (P-d) THE ROOM
def zeros_zeta(T):
    """the zeros of zeta on the line to T by Arb (acb.zeta_zeros, by index): [heights]."""
    out, n = [], 1
    ctx.prec = 64
    while True:
        for z in acb.zeta_zeros(n, 50):
            g = float(z.imag.mid())
            if g > T:
                return out
            out.append(g)
        n += 50


def theta_chi(t, q=23, a=1):
    ctx.prec = 96
    v = arb(t) / 2 * (arb(q) / arb.pi()).log() + acb(arb(0.5 + a) / 2, arb(t) / 2).lgamma().imag
    return float(v.mid())


def s_chi(t, chD, steps=600):
    """(1/pi) arg L(1/2 + it, chi) by continuous variation along Re s from 3 to 1/2."""
    ctx.prec = 96
    prev, tot = None, 0.0
    for k in range(steps + 1):
        v = acb(arb(3.0 - 2.5 * k / steps), arb(t)).dirichlet_l(chD)
        a_ = math.atan2(float(v.imag.mid()), float(v.real.mid()))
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


def zeros_chi(T, d=-23, step=0.05):
    """the zeros of L(s, chi_d) on the line to T by the sign of Arb's Hardy Z on a grid, each halved to 1e-9; the count's check
    N(T) = theta(T)/pi + S(T), S by continuous variation: (the list, theta/pi + S)."""
    ch = chi(d)
    ctx.prec = 64
    hz = lambda x: float(ch.hardy_z(acb(arb(x))).real.mid())   # noqa: E731
    out = []
    t, prev = 0.5, hz(0.5)
    while t < T:
        t2 = min(t + step, T)
        v = hz(t2)
        if prev * v < 0:
            a_, b_, fa = t, t2, prev
            while b_ - a_ > 1e-9:
                m = (a_ + b_) / 2
                fm = hz(m)
                if fa * fm <= 0:
                    b_ = m
                else:
                    a_, fa = m, fm
            out.append((a_ + b_) / 2)
        prev, t = v, t2
    return out, theta_chi(T) / math.pi + s_chi(T, ch)


def zero_list(T):
    zz = zeros_zeta(T)
    zc, want = zeros_chi(T)
    allz = sorted([(g, 'zeta') for g in zz] + [(g, 'L(chi_-23)') for g in zc])
    return dict(T=T, zeros=allz, n_zeta=len(zz), n_chi=len(zc), want=want)


def sgn(r):
    return 1 if realform(r)[0] > 0 else -1


def not_pole(x, d=1e-3):
    """no zero of L(s, psi)'s real form within d of x (a turning point, not the edge of a pole of R)."""
    return sgn(x - d) == sgn(x + d)


STEP_D = 0.05


def pair(r):
    """R and the sign of L(s, psi)'s real form at height r, from one evaluation."""
    ctx.prec = PREC
    s = acb(arb(1) / 2, arb(r))
    zk = s.zeta() * s.dirichlet_l(chi(-23))
    lp = CERT.zq(s, PREC) * 3 / 4 - zk / 2
    q = zk / lp
    v = CERT.logg_q(s).exp() * lp * ((arb.pi() * arb(r)).cosh() / arb.pi()).sqrt()
    return float(q.real.mid()), (1 if float(v.real.mid()) > 0 else -1)


def interval(k, allz, sgn_prev=None):
    """the interval between consecutive zeros k and k + 1 of zeta_K (b800's search after (D-2)'s runs, in the place of notes (ii)-(iv)'s
    one midpoint: R turns more than once in an interval, and an interval may hold more than one pole): a grid of steps at most STEP_D and at
    least 6 points, R and the sign of L(s, psi)'s real form at each; a pole of R read between two points where that sign changes; a birth read
    at each point where R's samples turn with the sign unchanged on both sides, its height and t* first read by the parabola through its
    three samples (refined where the run needs it)."""
    a_, ka = allz[k]
    b_, kb = allz[k + 1]
    n = max(6, int(math.ceil((b_ - a_) / STEP_D)))
    h = (b_ - a_) / n
    xs = [a_ + h * j for j in range(n + 1)]
    vals = []
    for j, x in enumerate(xs):
        if j == 0 and sgn_prev is not None:
            vals.append((0.0, sgn_prev))
            continue
        r_, s_ = pair(x)
        if (j == 0 and ka != 'none') or j == n:
            r_ = 0.0                    # ### a zero of zeta_K: R vanishes there
        vals.append((r_, s_))
    poles = sum(1 for j in range(n) if vals[j][1] != vals[j + 1][1])
    births = []
    for j in range(1, n):
        if not (vals[j - 1][1] == vals[j][1] == vals[j + 1][1]):
            continue
        r0, r1, r2 = vals[j - 1][0], vals[j][0], vals[j + 1][0]
        if (r1 < r0 and r1 <= r2) or (r1 > r0 and r1 >= r2):
            den = r0 - 2 * r1 + r2
            dx = 0.5 * h * (r0 - r2) / den if den else 0.0
            rv = r1 - (r0 - r2) ** 2 / (8 * den) if den else r1
            births.append(dict(j=j, lo=xs[j - 1], hi=xs[j + 1], h_est=xs[j] + dx, t_est=-rv, kind='min' if r1 < r0 else 'max'))
    return dict(k=k, lo=a_, hi=b_, kinds=[ka, kb], s_lo=vals[0][1], s_hi=vals[-1][1], n=n, poles=poles, births=births)


def refine(b):
    """a birth's turning point by golden section to 1e-9 inside its two grid steps: dict(height, tstar), None at an end of the bracket."""
    x, v = golden_ext(lambda r: R(23, r)[0], b['lo'], b['hi'], 1 if b['kind'] == 'min' else -1, tol=1e-9)
    if x - b['lo'] < 1e-6 or b['hi'] - x < 1e-6:
        return dict(height=None, tstar=None)
    return dict(height=x, tstar=-v)


def pd_controls():
    """(D-1) below 20: room+ and room- against the bank's SEEN figures; (D-2) below 20: the births from the intervals between zeros of zeta_K
    (the Wronskian's sign changes at their ends) against the turning points of b789's dips route over R and -R, both ways."""
    setup(23)
    t0 = time.time()
    Z = zero_list(20.0)
    allz = [(2.0, 'none')] + Z['zeros']
    ivs, sp = [], None
    for k in range(len(allz) - 1):
        iv = interval(k, allz, sp)
        sp = iv['s_hi']
        ivs.append(iv)
    B = []
    for iv in ivs:
        for b in iv['births']:
            r = refine(b)
            if r['height'] is not None:
                B.append(dict(b, kinds=iv['kinds'], **r))
    pos = [b['tstar'] for b in B if b['tstar'] > 0]
    neg = [-b['tstar'] for b in B if b['tstar'] < 0]
    rp, rm = (min(pos) if pos else None), (min(neg) if neg else None)
    ok1 = rp is not None and rm is not None and sig4(rp) == sig4(SEEN_D[0]) and sig4(rm) == sig4(SEEN_D[1])
    # ### every minimum the dips route refines (its third run, after its kept set, the minima below 0 alone, missed a birth of the other kind):
    # ### R and -R scaled by 1e-6, a positive factor moving no turning point, so that the route's coarse cutoff 0.5 drops none
    k1, a1, i1 = LP.dips(lambda t: (R(23, t)[0] * 1e-6, 0.0), 2.0, 20.0, -1e9, step=0.05, first=False)
    k2, a2, i2 = LP.dips(lambda t: (-R(23, t)[0] * 1e-6, 0.0), 2.0, 20.0, -1e9, step=0.05, first=False)
    raw = sorted([x for x, v in a1] + [x for x, v in a2])
    dx = [x for x in raw if not_pole(x)]
    bx = sorted(b['height'] for b in B)
    m1 = all(any(abs(x - y) < 0.01 for y in dx) for x in bx)
    m2 = all(any(abs(x - y) < 0.01 for y in bx) for x in dx)
    append(CTL, [
        '## (D-1) -23 (%s): below height 20, zeros of zeta %d and of L(s, chi_-23) %d (the count theta/pi + S %.3f), intervals from height 2 %d, with a pole of R %d (poles %d), each on a grid of steps at most %s ; births found %d, each refined ; room+ %s, room- %s ; the bank`s SEEN figures (data/b764_navigator_predictions.txt :11 and :17) to four significant figures: %s' % (
            utc(), Z['n_zeta'], Z['n_chi'], Z['want'], len(ivs), sum(1 for i in ivs if i['poles']), sum(i['poles'] for i in ivs), STEP_D, len(B), sig4(rp) if rp else '-', sig4(rm) if rm else '-', 'YES' if ok1 else 'NO'),
        '## (D-1) %s' % ('AS WANTED' if ok1 else 'FAILED'),
        '## (D-2) the births below 20 from the intervals (heights to the unit: %s) against the turning points of b789`s dips route over R and -R (every minimum it refines %d, of which at the edge of a pole of R by the sign of L(s, psi)`s real form %d, left: heights to the unit %s): each of the first within 0.01 of one of the second: %s ; each of the second within 0.01 of one of the first: %s' % (
            ', '.join(str(round(x)) for x in bx), len(raw), len(raw) - len(dx), ', '.join(str(round(x)) for x in dx), 'YES' if m1 else 'NO', 'YES' if m2 else 'NO'),
        '## (D-2) %s ; %d s' % ('AS WANTED' if (m1 and m2) else 'FAILED', int(time.time() - t0))])
    return 0


TS = (20.0, 50.0, 100.0, 200.0, 445.0)


def pd(*a):
    """(P-d) in stages, each banked in the unit files and resumed: the zeros of zeta_K to 445; each interval's ends and midpoint; the
    refinements of note (iii); then the bank's rows, written once."""
    if not LP.free_ok() or not guarded('pd'):
        return 6
    if 'room+(T)' in read(BANK['pd']):
        print('### (P-d): the bank written')
        return 0
    setup(23)
    t0 = time.time()
    Zs = got('pd_zeros')
    if not Zs:
        put('pd_zeros', zero_list(445.0))
        Zs = got('pd_zeros')
        print('  the zeros of zeta_K to 445 banked: %d s' % int(time.time() - t0), flush=True)
    Z = Zs[-1]
    allz = [tuple(z) for z in Z['zeros']]
    IV = dict((u['k'], u) for u in got('pd_iv'))
    sp = None
    for k in range(len(allz) - 1):
        if k in IV:
            sp = IV[k]['s_hi']
            continue
        if time.time() - t0 > BUDGET:
            print('### intervals banked %d of %d -- call `pd` again' % (len(IV), len(allz) - 1))
            return 3
        iv = interval(k, allz, sp)
        put('pd_iv', iv)
        IV[k] = iv
        sp = iv['s_hi']
    REF = dict((u['key'], u) for u in got('pd_ref'))
    BA = [(k, b) for k in sorted(IV) for b in IV[k]['births']]

    def get(k, b):
        key = '%d_%d' % (k, b['j'])
        if key not in REF:
            if time.time() - t0 > BUDGET:
                raise TimeoutError
            r = dict(refine(b), key=key)
            put('pd_ref', r)
            REF[key] = r
        return REF[key]
    res = {}
    try:
        for side in (+1, -1):
            cand = [(k, b) for k, b in BA if (b['t_est'] > 0 if side > 0 else b['t_est'] < 0)]
            for Tv in TS:
                c = sorted([x for x in cand if x[1]['h_est'] < Tv], key=lambda x: abs(x[1]['t_est']))
                best = None
                if c:
                    lim = 1.5 * abs(c[0][1]['t_est']) + 0.005
                    for k, b in c:
                        if abs(b['t_est']) > lim:
                            break
                        r = get(k, b)
                        if r['height'] is None or r['height'] >= Tv or (r['tstar'] > 0) != (side > 0):
                            continue
                        if best is None or abs(r['tstar']) < best:
                            best = abs(r['tstar'])
                res[(side, Tv)] = best
        for k, b in BA:
            if abs(b['t_est']) < 2e-3:
                get(k, b)
    except TimeoutError:
        print('### refinements banked %d -- call `pd` again' % len(REF))
        return 3
    small = []
    for k, b in BA:
        r = REF.get('%d_%d' % (k, b['j']))
        if r and r['height'] is not None and abs(r['tstar']) < 1e-3 and r['height'] < 445:
            small.append(dict(b, kinds=IV[k]['kinds'], **r))
    mixed = [b for b in small if set(b['kinds']) == {'zeta', 'L(chi_-23)'}]
    npole = sum(1 for k in IV if IV[k]['poles'])
    put('pd_final', dict(room=dict(('%d_%d' % (s_, int(t_)), v) for (s_, t_), v in res.items()), small=len(small), mixed=len(mixed),
                         refined=len(REF), intervals=len(IV), with_pole=npole, poles=sum(IV[k]['poles'] for k in IV), births=len(BA),
                         points=sum(IV[k]['n'] for k in IV)))
    head = ['b800 -- (R410)(5), (P-d): THE ROOM AT -23, THE BIRTHS OF THE PENCIL BELOW HEIGHT 445, by tools/b800_pencil.py `pd` (t* to four significant figures, heights to the unit; the intervals and refinements data/b800_pu_pd_*.jsonl, quoted nowhere) (%s)' % utc(), '']
    rows = ['## THE ZEROS OF zeta_K BELOW 445: of zeta %d (by Arb, by index) ; of L(s, chi_-23) %d by the sign of its Hardy Z, against theta(445)/pi + S(445) = %.4f: %s' % (
                Z['n_zeta'], Z['n_chi'], Z['want'], 'COMPLETE' if abs(Z['n_chi'] - Z['want']) < 0.05 else 'NOT COMPLETE'),
            '## THE SEARCH (b800`s grid, in the place of notes (ii)-(iv)`s one midpoint, after (D-2)): the intervals between consecutive zeros %d, each on a grid of steps at most %s and at least 6 points (points %d), R and the sign of L(s, psi)`s real form at each ; intervals with a pole of R %d (poles %d), every interval SEARCHED ; births read at the samples %d, each t* first by the parabola through its three samples ; refined by golden section to 1e-9 where the read |t*| is within 1.5 times the least on its side below T plus 0.005, or below 2e-3: %d ; a turning pair closer than one grid step NOT SEEN' % (
                len(IV), STEP_D, sum(IV[k]['n'] for k in IV), npole, sum(IV[k]['poles'] for k in IV), len(BA), len(REF))]
    for side, nm in ((+1, 'room+'), (-1, 'room-')):
        rows.append('## %s(T): %s' % (nm, ' ; '.join('T = %d: %s' % (Tv, sig4(res[(side, Tv)]) if res.get((side, Tv)) else 'NONE FOUND') for Tv in TS)))
    rows.append('## THE BIRTHS WITH |t*| BELOW 1e-3 AND HEIGHT BELOW 445: %d ; with one parent a zero of zeta and the other a zero of L(s, chi_-23): %d ; heights %s' % (
        len(small), len(mixed), ', '.join(str(round(b['height'])) for b in sorted(small, key=lambda b: b['height'])) or 'NONE'))
    append(BANK['pd'], head + rows + ['## %d s this call' % int(time.time() - t0)])
    return 0


def _offline_near(t, h, sp):
    """a zero of the member t off the line by Newton from 18 starts near height h: s or None (within one mean spacing of h)."""
    for d in (1e-4, 3e-4, 1e-3, 3e-3, 1e-2, 3e-2):
        for dh in (0.0, 0.01 * sp, -0.01 * sp):
            s, ok, k = newton(23, t, complex(0.5 + d, h + dh))
            if ok and s.real - 0.5 > 1e-7 and abs(s.imag - h) <= sp:
                return s
    return None


def pd_check(*a):
    """[P](d)'s CHECK, NO SCORE: at the member t = room+(445) raised by a tenth of itself, and likewise on the negative side, a pair off the line
    found by Newton within one mean spacing of the birth; beside it, its control, the same 18 starts at the member t* lowered by a tenth of itself."""
    if not LP.free_ok():
        return 6
    f = got('pd_final')
    if not f:
        print('### (P-d) not finished')
        return 2
    room = f[-1]['room']
    setup(23)
    t0 = time.time()
    REF = [u for u in got('pd_ref') if u['height'] is not None]
    rows = []
    for side, nm in ((1, 'room+'), (-1, 'room-')):
        v = room.get('%d_445' % side)
        if v is None:
            rows.append('## THE CHECK OF [P](d), NO SCORE, %s: no birth on this side' % nm)
            continue
        b = min(REF, key=lambda u: abs(abs(u['tstar']) - v) + (0 if (u['tstar'] > 0) == (side > 0) else 9))
        h, ts = b['height'], b['tstar']
        sp = spacing(23, h)
        up, dn = _offline_near(1.1 * ts, h, sp), _offline_near(0.9 * ts, h, sp)
        rows.append('## THE CHECK OF [P](d), NO SCORE, %s(445) %s: the birth at height %d, t* %s ; at the member t = %s (raised by a tenth of itself) a zero off the line by Newton within one mean spacing of the birth: %s ; ITS CONTROL at t = %s (lowered by a tenth of itself), the same 18 starts: %s' % (
            nm, sig4(v), round(h), sig4(ts), sig4(1.1 * ts), ('FOUND, height %d, real part %.4f' % (round(up.imag), up.real)) if up else 'NOT FOUND from 18 starts',
            sig4(0.9 * ts), ('a zero off the line FOUND, height %d, real part %.4f' % (round(dn.imag), dn.real)) if dn else 'NONE off the line, as wanted'))
    append(BANK['pd'], rows + ['## the check`s call %d s (%s)' % (int(time.time() - t0), utc())])
    return 0


# ================================================================================ (P-c) THE REACH READ, ITS LINE (i)
ONSET_C = 6.838396011      # ### b709's onset at the SEEN pair's family (data/b709_grid.txt :441), the member t = 2
LINES7 = '2026-12-12T11:33:46Z'   # ### the hour the lines of (7) begin by (data/b800_price.txt)


def _r_rate(N=2000000):
    """the representation counts r(n) of x^2 + xy + 6y^2 for n <= N by enumeration, timed: (N, seconds, total count)."""
    t0 = time.time()
    r = [0] * (N + 1)
    ym = int(math.sqrt(4 * N / 23.0)) + 1
    for y in range(-ym, ym + 1):
        c = 6 * y * y
        disc = y * y - 4 * (c - N)
        if disc < 0:
            continue
        sq = math.sqrt(disc)
        for x in range(int(math.floor((-y - sq) / 2)) - 1, int(math.ceil((-y + sq) / 2)) + 2):
            n = x * x + x * y + c
            if 0 < n <= N:
                r[n] += 1
    return N, time.time() - t0, sum(r)


def pc_reach(*a):
    """(P-c)'s reach read, its lines (i) to (iii), each printed and banked before any onset is computed; then the run's disposition."""
    rows = [l for l in read(BANK['pb']).split(NL) if l.startswith('pair ')]
    tr = [l for l in rows if '| TRACED |' in l]
    dist = lambda l: float(l.split('for 0 < t <= 2: ')[1].split(' ')[0])   # noqa: E731
    at01 = [l.split(' |')[0][5:] for l in tr if dist(l) >= 0.1]
    at45 = [l.split(' |')[0][5:] for l in tr if dist(l) >= 0.45]
    N, sec, tot = _r_rate()
    rate = N / max(sec, 1e-9)
    left = calendar.timegm(time.strptime(LINES7, '%Y-%m-%dT%H:%M:%SZ')) - time.time()
    amax = math.log(rate * max(left, 1.0))
    d0 = SEEN_23[0]
    need = dict((d, ONSET_C * d0 / d) for d in (0.1, 0.05, 0.02))
    st1 = len(at01) >= 3 and all(v <= amax for v in need.values())
    st2 = len(at45) >= 3
    L = ['b800 -- (R410)(5), (P-c): THE ONSET NEAR A BIRTH, THE REACH READ OF [P](c) BEFORE ANY ONSET IS COMPUTED, by tools/b800_pencil.py `pc_reach` (%s)' % utc(), '',
         '## (i) from the traces of (P-b) (data/b800_pb.txt): pairs traced %d ; births whose pair stands at 0.1 from the line for some 0 < t <= 2, so passing 0.02 to 0.1 on its path: %d ; at 0.45: %d (%s) ; statement two wants three births or more at 0.3, 0.375 and 0.45: %s' % (
             len(tr), len(at01), len(at45), ', '.join(at45) or 'NONE', 'REACHED' if st2 else 'NOT REACHED'),
         '## (ii) the largest radius at which the coefficient sum can be run: it takes the terms n <= e^a ; the representation counts of the control`s form alone, the cheapest part of a reading, enumerated to n = %d in %.1f s (%d representations), %.3g terms a second ; the time to the hour the lines of (7) begin (%s) %d s, the whole of the act`s clock before them and more than (P-c)`s share ; so the radius reached by the enumeration alone at most %.1f, and a reading of the form costs more than its enumeration' % (
             N, sec, tot, rate, LINES7, int(left), amax),
         '## (iii) THE NAVIGATOR`S ESTIMATE ([P](c), workspace grade): the onset at d = 0.05 near radius 40 or beyond, terms to e^40 ; THE SEAT`S ARITHMETIC beside it, from b709`s onset at the SEEN pair`s family (radius %.2f at its distance %.4f at t = 2, data/b709_grid.txt :441) if statement one`s product held: the radius at d = 0.1 %.0f, at 0.05 %.0f, at 0.02 %.0f, each against the %.1f of (ii): %s' % (
             ONSET_C, d0, need[0.1], need[0.05], need[0.02], amax, 'WITHIN' if all(v <= amax for v in need.values()) else 'BEYOND'),
         '## THE DISPOSITION ((3)(c), PART E): statement one %s ; statement two %s ; no onset of a member computed, tools/b800_onset.py not written, the controls (O-1) and (O-2) not run (no run for them to guard)' % (
             'within reach' if st1 else 'BEYOND REACH by (ii) and (iii)', 'within reach' if st2 else 'NOT REACHED by (i), %d birth%s at 0.45 where three are wanted' % (len(at45), '' if len(at45) == 1 else 's'))]
    v = 'NOT RUN' if not (st1 or st2) else 'REACHABLE'
    append(BANK['pc'], L + ['## (P-c) %s' % v])
    print(NL.join(L + ['## (P-c) %s' % v]))
    if v == 'NOT RUN':
        append(BANK['score'], ['(P-c) NOT RUN: the onset of a member near the line stands beyond the radius the coefficient side reaches (data/b800_pc.txt (i) to (iii): births at 0.45 %d where three are wanted ; the radius statement one wants at d = 0.02 near %.0f, the enumeration`s reach %.1f) ; the call waits on a route by the member`s zeros | %s' % (
            len(at45), need[0.02], amax, utc())])
    return 0


# ================================================================================ THE SCORE
def spearman(xs, ys):
    def rank(v):
        o = sorted(range(len(v)), key=lambda i: v[i])
        rk = [0.0] * len(v)
        i = 0
        while i < len(o):
            j = i
            while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]:
                j += 1
            for k in range(i, j + 1):
                rk[o[k]] = (i + j) / 2.0 + 1
            i = j + 1
        return rk
    a_, b_ = rank(xs), rank(ys)
    n = len(xs)
    ma, mb = sum(a_) / n, sum(b_) / n
    num = sum((a_[i] - ma) * (b_[i] - mb) for i in range(n))
    den = math.sqrt(sum((x - ma) ** 2 for x in a_) * sum((y - mb) ** 2 for y in b_))
    return num / den if den else float('nan')


def slope(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    return sum((xs[i] - mx) * (ys[i] - my) for i in range(n)) / sum((x - mx) ** 2 for x in xs)


def score(part, *a):
    L = []
    if part == 'pe':
        rows = [l for l in read(BANK['pe']).split(NL) if l.startswith('field -')]
        succ = [l for l in rows if 'the lowest zero of zeta a parent: YES' in l]
        left = len(TEST_PE) - len(rows)
        v = 'HELD' if len(succ) >= 9 else ('REFUTED' if len(succ) + left <= 8 else 'NOT RUN (%d fields not reached)' % left)
        L = ['(P-e) %s: fields banked %d of %d ; successes %d (%s) ; FINISHED %d ; NOT TRACED %d ; BEYOND REACH %d' % (
            v, len(rows), len(TEST_PE), len(succ), ', '.join(l.split(' |')[0][6:] for l in succ) or 'NONE', sum(1 for l in rows if '| FINISHED |' in l),
            sum(1 for l in rows if '| NOT TRACED |' in l), sum(1 for l in rows if '| BEYOND REACH |' in l))]
    elif part == 'pb':
        rows = [l for l in read(BANK['pb']).split(NL) if l.startswith('pair ')]
        tr = [l for l in rows if '| TRACED |' in l]
        ts = [float(l.split('t* ')[1].split(' ')[0]) for l in tr]
        ex = [float(l.split('real part at t = 2 ')[1].split(' ')[0]) - 0.5 for l in tr]
        rho = spearman(ts, ex) if len(tr) >= 2 else float('nan')
        rho_seen = spearman(ts + [SEEN_D[0]], ex + [SEEN_23[0]]) if len(tr) >= 1 else float('nan')
        v = 'NOT RUN (%d traced, under eight)' % len(tr) if len(tr) < 8 else ('HELD' if rho <= -0.5 else 'REFUTED')
        L = ['(P-b) %s: pairs banked %d of %d ; TRACED %d ; NOT TRACED %d ; Spearman of t* with beta - 1/2 at t = 2 %.2f ; BESIDE, with the SEEN pair counted %.2f' % (
            v, len(rows), len(control_pairs()) - 1, len(tr), len(rows) - len(tr), rho, rho_seen)]
    elif part == 'pa':
        rows = [l for l in read(BANK['pa']).split(NL) if l.startswith('pair ')]
        q = [l for l in rows if '| QUALIFYING |' in l]
        inn = [l for l in q if 'in [0.67, 1.5]: YES' in l]
        v = 'NOT RUN (%d qualify, under five)' % len(q) if len(q) < 5 else ('HELD' if 5 * len(inn) >= 4 * len(q) else 'REFUTED')
        L = ['(P-a) %s: pairs banked %d ; QUALIFYING %d ; NOT QUALIFYING %d ; LEFT OUT %d ; the ratio in [0.67, 1.5] at %d of %d' % (
            v, len(rows), len(q), sum(1 for l in rows if 'NOT QUALIFYING' in l), sum(1 for l in rows if 'LEFT OUT' in l), len(inn), len(q))]
    elif part == 'pd':
        f = got('pd_final')
        if not f:
            print('### (P-d) not finished')
            return 2
        f = f[-1]
        room = f['room']
        st1 = all(room.get('%d_445' % s_) is not None and 1e-8 <= room['%d_445' % s_] <= 1e-4 for s_ in (1, -1))
        sl = {}
        for s_, seen in ((1, 0.1018), (-1, 0.0271)):
            ys = [seen] + [room.get('%d_%d' % (s_, int(t_))) for t_ in TS[1:]]
            sl[s_] = slope([math.log(t_) for t_ in TS], [math.log(y) for y in ys]) if all(ys) else None
        st2 = all(sl[s_] is not None and -3.5 <= sl[s_] <= -1.5 for s_ in (1, -1))
        st3 = None if f['small'] < 5 else (5 * f['mixed'] >= 4 * f['small'])
        v = 'HELD' if (st1 and st2 and st3 is not False) else 'REFUTED (statement %s)' % ', '.join(str(i) for i, x in ((1, st1), (2, st2), (3, st3)) if x is False)
        L = ['(P-d) %s: (1) room+(445) %s, room-(445) %s, each in [1e-8, 1e-4]: %s ; (2) the least-squares slope of log room on log T at 20 (the SEEN 0.1018, 0.0271), 50, 100, 200, 445: room+ %s, room- %s, each in [-3.5, -1.5]: %s ; (3) births with |t*| below 1e-3 %d, of the two kinds %d: %s ; searched: every interval, %d of %d, on the grid' % (
            v, sig4(room['1_445']) if room.get('1_445') else '-', sig4(room['-1_445']) if room.get('-1_445') else '-', 'YES' if st1 else 'NO',
            ('%.2f' % sl[1]) if sl[1] is not None else '-', ('%.2f' % sl[-1]) if sl[-1] is not None else '-', 'YES' if st2 else 'NO', f['small'], f['mixed'],
            'NO CLAIM (under five)' if st3 is None else ('YES' if st3 else 'NO'), f['intervals'], f['intervals'])]
    else:
        print('score: pe | pb | pa | pd')
        return 2
    if not read(BANK['score']):
        L = ['b800 -- (R410)(5) PART E: THE SCORES, each by its banked falsifier as data/b800_readings.txt reads it, appended by tools/b800_pencil.py `score` (%s)' % utc(), ''] + L
    append(BANK['score'], [l + ' | ' + utc() if l.startswith('(P-') else l for l in L])
    return 0


ROUTES = dict(controls=controls, price=price, pe=pe, pb=pb, pa=pa, pd=pd, pd_check=pd_check, pc_reach=pc_reach, score=score)

if __name__ == '__main__':
    fn = ROUTES.get(sys.argv[1] if len(sys.argv) > 1 else '')
    if fn is None:
        print('usage: b800_pencil.py controls <t1|t2|t3|t4|t5|a|d> | price <pe|pb|pa|pd> | pe | pb [procs] | pa | pd | pc_reach | score <pe|pb|pa|pd>')
        sys.exit(2)
    r = fn(*sys.argv[2:])
    sys.exit(r if isinstance(r, int) else 0)
