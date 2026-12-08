# -*- coding: utf-8 -*-
"""tools/b787_right_of_1.py -- b787, (R397)(4): THE CONTROL'S ZEROS TO THE RIGHT OF 1, under the registration [Z] committed alone at relay
945c32e5 (data/b787_registration_right_of_1.txt). Written by the Write tool and committed before its run.

PART A, THE TOOL. tools/b755_zlist.py is left unedited; its prime_set, tail, f_and_df and newton are imported unedited. The new mode: the
scan at -23 over heights H0 to H1 by 0.01 and real parts 0.98 to 1.30 by 0.01 (33), the modulus of 1 + 2 exp(-3 T_P(s)) at P = 10^4 with no
tail (b755's scan stage, its function unchanged; the phases exp(-i t log p) formed once per height and shared by the 33 real parts), each
local minimum under 0.3 (eight neighbours, the edges included) refined by the imported Newton step at P = 3 x 10^5 with the tail, a root
kept where the modulus falls under 1e-9, roots within 1e-6 one root. The grid is cut into pieces of 250 units, each widened by 5 steps at
both ends, and run on WORKERS processes; a root is kept in the segment whose heights [H0, H1) hold it.
(K2) and (K3) use b755's mode "scan" as it stands: its functions scan(), banked_list() and match(), imported and called unedited. The mode's
main() is not run, because it writes b755's banks data/b755_cand_h_scan_<|D|>.txt and .json, and (R397)(13) edits no banked list.

  controls 1          (K1), (K2), (K3); appended to data/b787_right_of_1_controls.txt
  controls 2          (K4), (K5), (K6) on WORKERS processes; appended there, with (K5)'s root and timing to _controls.jsonl
  certtime            PART C: the record's evaluator (tools/b667_epstein_certify.py zq_point) timed at (K5)'s root, one point; appended
  certprice           PART C: the price of the winding count at that root (added after certtime, see certprice()); appended
  cert k7             PART C, (K7): the winding count of the evaluator's balls on the circle about (K5)'s root, by its inscribed polygon
                      (the vertices on the circle; radius, sides and depth read from PART D's committed file); appended to
                      data/b787_right_of_1_zeros.txt, the list's own bank
  cert scan <secs>    PART E: the same at each scan root of real part 1 or more not yet certified, while <secs> last
  scan <H0> <H1>      PART E: one segment of the scan, refused unless every control held, PART D's file is committed at HEAD with
                      H1 <= its H, and H0 is 5000 or the last segment's H1; appended to data/b787_right_of_1_scan.txt and _scan.jsonl

No value of a zero is printed by any mode but in the list banks (_zeros.txt, _controls.jsonl, _scan.jsonl): elsewhere a root is given by
its height to the unit and its real part to four places ((R397)(4) PART E, [Z]). No git write; nothing fetched.
"""
import json
import math
import multiprocessing as mpr
import os
import re
import subprocess
import sys
import time

import numpy as np

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
DATA = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
from b755_zlist import prime_set, tail, f_and_df, newton   # noqa: E402,F401  PART A: imported unedited
import b755_zlist as Z755   # noqa: E402  (K2), (K3): scan(), banked_list(), match() of the banked mode, called unedited

FIELD = -23
P_SCAN, P_NEWTON = 10 ** 4, 3 * 10 ** 5
SIG = [round(0.98 + 0.01 * j, 2) for j in range(33)]
STEP = 0.01
PIECE, OVER, CHUNK = 25000, 5, 2000
WORKERS = 4
NWORK = WORKERS
HOLD_MB, WORKER_MB = 2560, 150
CTL, CTLJ = os.path.join(DATA, 'b787_right_of_1_controls.txt'), os.path.join(DATA, 'b787_right_of_1_controls.jsonl')
SCAN, SCANJ = os.path.join(DATA, 'b787_right_of_1_scan.txt'), os.path.join(DATA, 'b787_right_of_1_scan.jsonl')
ZEROS = os.path.join(DATA, 'b787_right_of_1_zeros.txt')
PARTD_REL = 'data/b787_right_of_1_partd.txt'
REG_REL, REG_SHA = 'data/b787_registration_right_of_1.txt', '945c32e5'
# ### (K2): the compiled located zero, as the Residue paper's section 5 locates it (relay data/b549_residue_reads.txt :3), matched within 0.001
K2_LOC = (0.9533, 16.290)
# ### (K5): the root of (h), the bank's figure at P = 3 x 10^5 (relay data/b755_census_from_primes.txt :17), matched within 0.001
K5_BANK = (1.015735, 650.966413)
K1_NAV = '1.0670264'
CP_PREC = 3072   # ### PART C's price: the least of 1600, 2048, 3072 at which the seat's probe found zq`s point value at the root's height exclude 0
Z3_CENTRES = (('the direct case', 294.8, 290.7), ('the mirror case', 65.2, 69.3))
Z3_TOL = (20.0, 28.0)
NL = '\n'


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def git(*a):
    r = subprocess.run(['git', '-C', RELAY] + list(a), capture_output=True)
    return r.stdout.decode('utf-8', 'replace'), r.returncode


def free_mb():
    r = subprocess.run(['powershell', '-NoProfile', '-Command',
                        '[math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1024)'], capture_output=True, text=True)
    try:
        return int(r.stdout.strip())
    except ValueError:
        return None


def shown(z):
    """a root as [Z] lets it be given outside the list banks: its height to the unit, its real part to four places."""
    return 'height %d, real part %.4f' % (int(round(z.imag)), z.real)


def args23(z):
    return (math.degrees(-z.imag * math.log(2)) % 360.0, math.degrees(-z.imag * math.log(3)) % 360.0)


def cdist(a, b):
    d = abs(a - b) % 360.0
    return min(d, 360.0 - d)


def z3_case(a2, a3):
    for name, c2, c3 in Z3_CENTRES:
        if cdist(a2, c2) <= Z3_TOL[0] and cdist(a3, c3) <= Z3_TOL[1]:
            return name
    return None


class Out:
    def __init__(self, path):
        self.path, self.lines = path, []

    def say(self, s=''):
        print(s, flush=True)
        self.lines.append(s)

    def append(self):
        with open(self.path, 'a', encoding='utf-8', newline='\n') as f:
            f.write(NL.join(self.lines) + NL)


def jl_append(path, obj):
    with open(path, 'a', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(obj) + NL)


def jl_read(path):
    if not os.path.exists(path):
        return []
    return [json.loads(l) for l in open(path, encoding='utf-8') if l.strip()]


def text_of(path):
    return open(path, encoding='utf-8').read() if os.path.exists(path) else ''


# ### ---------------------------------------------------------------- the new mode (workers)
_SETS = {}


def _sets(drop2):
    if drop2 not in _SETS:
        sel_s, ls, _ws = prime_set(FIELD, P_SCAN)
        sel_n, ln, wn = prime_set(FIELD, P_NEWTON)
        if drop2:
            ks, kn = sel_s != 2, sel_n != 2
            ls, ln, wn, sel_s = ls[ks], ln[kn], wn[kn], sel_s[ks]
        _SETS[drop2] = dict(ls=ls, ln=ln, wn=wn, n_scan=int(len(ls)), n_newton=int(len(ln)), has2=bool((sel_s == 2).any()))
    return _SETS[drop2]


def _minima(task):
    k_lo, k_hi, drop2 = task
    S = _sets(drop2)
    ls = S['ls']
    ts = np.arange(k_lo, k_hi + 1) * STEP
    n = len(ts)
    M = np.empty((len(SIG), n))
    A = [np.exp(-sg * ls) for sg in SIG]
    for c0 in range(0, n, CHUNK):
        tt = ts[c0:c0 + CHUNK]
        ph = np.exp(-1j * np.outer(tt, ls))
        for j, a in enumerate(A):
            x = a[None, :] * ph
            Tt = np.sum(-np.log1p(-x) + np.log1p(-x ** 3) / 3, axis=1)
            M[j, c0:c0 + CHUNK] = np.abs(1 + 2 * np.exp(-3 * Tt))
    pad = np.pad(M, 1, constant_values=np.inf)
    core = pad[1:-1, 1:-1]
    ismin = np.ones_like(M, dtype=bool)
    for dj in (-1, 0, 1):
        for dk in (-1, 0, 1):
            if dj or dk:
                ismin &= core <= pad[1 + dj:1 + dj + M.shape[0], 1 + dk:1 + dk + M.shape[1]]
    ismin &= M < 0.3
    return [(SIG[j], float(ts[k])) for j, k in zip(*np.nonzero(ismin))]


def _newton(task):
    s_re, s_im, drop2 = task
    S = _sets(drop2)
    r, res = newton(FIELD, complex(s_re, s_im), S['ln'], S['wn'], P_NEWTON, True)
    return (r.real, r.imag, res)


def route(pool, H0, H1, drop2=False):
    k0, k1 = int(round(H0 / STEP)), int(round(H1 / STEP))
    tasks = [(max(a - OVER, 1), min(a + PIECE, k1) + OVER, drop2) for a in range(k0, k1, PIECE)]
    t0 = time.time()
    seeds = sorted(set(s for L in pool.map(_minima, tasks) for s in L))
    t1 = time.time()
    outs = pool.map(_newton, [(a, b, drop2) for a, b in seeds], chunksize=4)
    t2 = time.time()
    roots = []
    for re_, im_, res in outs:
        if res < 1e-9:
            z = complex(re_, im_)
            if not any(abs(z - q) < 1e-6 for q in roots):
                roots.append(z)
    roots = sorted((z for z in roots if H0 <= z.imag < H1), key=lambda z: z.imag)
    S = _sets(drop2)
    return dict(roots=roots, seeds=len(seeds), pieces=len(tasks), s_scan=t1 - t0, s_newton=t2 - t1, units=H1 - H0,
                n_scan=S['n_scan'], n_newton=S['n_newton'], has2=S['has2'])


def pool_or_stop(o):
    # ### mended after the refusal of 20:55:07Z (3154 MB against 3160 for four): the processes are as many as the free memory allows above
    # ### the hold, WORKER_MB each, at most WORKERS and at least 2
    global NWORK
    fm = free_mb()
    n = min(WORKERS, (fm - HOLD_MB) // WORKER_MB) if fm is not None else 0
    o.say('### free memory %s MB before the pool (hold %d MB, %d MB a process allowed): %d processes' % (fm, HOLD_MB, WORKER_MB, max(n, 0)))
    if n < 2:
        o.say('### ### **THE POOL NOT STARTED: FREE MEMORY UNDER THE HOLD AND TWO PROCESSES -- NOTHING RUN.**')
        o.append()
        raise SystemExit(1)
    NWORK = n
    return mpr.Pool(n)


# ### ---------------------------------------------------------------- the controls
def reg_check(o):
    reg = git('log', '--format=%H', '--', REG_REL)[0].split()
    ok = [x[:8] for x in reg] == [REG_SHA]
    o.say('### the registration [Z] %s: its commits %s ; wanted the one commit %s ; %s' % (
        REG_REL, ' '.join(x[:8] for x in reg) or 'none', REG_SHA, 'AS WANTED' if ok else 'NOT AS WANTED'))
    return ok


def controls1():
    if '## PART B, (K1) TO (K3)' in text_of(CTL):
        raise SystemExit('### (K1) to (K3) STAND IN THE BANK ALREADY -- NOTHING RUN')
    o = Out(CTL)
    o.say('b787 -- (R397)(4) PART B: THE CONTROLS OF [Z], RUN AND PRINTED BEFORE A HEIGHT ABOVE 5,000 IS SCANNED (tools/b787_right_of_1.py)')
    o.say('')
    o.say('## PART B, (K1) TO (K3), RUN %s' % utc())
    okr = reg_check(o)
    o.say('  (K1) the edge code on Bombieri and Ghosh`s Theorem 7 at xi = 0, in print 1.067026 (data/b755_literature.txt T1.h): the navigator`s '
          'figure %s, printed as such; the edge code is not rebuilt at this act. PRINTED' % K1_NAV)
    # ### (K2)
    t0 = time.time()
    oz = Z755.scan(-23, 445.0, Z755.P_NEWTON[-23])
    roots = [complex(*r) for r in oz['roots']]
    ge1 = [r for r in roots if r.real >= 1]
    loc = [r for r in roots if abs(r.real - K2_LOC[0]) <= 0.001 and abs(r.imag - K2_LOC[1]) <= 0.001]
    zs, _top = Z755.banked_list(-23)
    m = Z755.match(zs, roots, 445.0)
    ok2 = not ge1 and len(loc) == 1
    o.say('  (K2) b755`s mode "scan" as it stands (its scan(), banked_list(), match()), at -23 over heights 2 to 445, real parts 0.80 to 1.30: '
          'roots %d ; with real part 1 or more %d ; the root matching the compiled located zero within 0.001 in each coordinate: %d (%s) ; '
          'b755`s match against data/b725_interference.txt: %s, pairs %d ; %.0f s ; %s' % (
              len(roots), len(ge1), len(loc), shown(loc[0]) if loc else 'none', 'ONE TO ONE' if m['held'] else 'NOT ONE TO ONE', m['pairs'],
              time.time() - t0, 'HOLDS' if ok2 else 'FAILS'))
    # ### (K3)
    t0 = time.time()
    o15 = Z755.scan(-15, 199.0, Z755.P_NEWTON[-15])
    r15 = [complex(*r) for r in o15['roots']]
    z15, _t = Z755.banked_list(-15)
    Lz = [z for z in z15 if z.real >= 1 and 2 <= z.imag <= 199.0]
    Lr = [r for r in r15 if r.real >= 1 and 2 <= r.imag <= 199.0]
    pairs = sorted((abs(z - r), i, j) for i, z in enumerate(Lz) for j, r in enumerate(Lr) if abs(z - r) <= 0.01)
    ui, uj, P = set(), set(), []
    for d, i, j in pairs:
        if i not in ui and j not in uj:
            ui.add(i)
            uj.add(j)
            P.append((Lz[i], d))
    ok3 = len(Lz) >= 1 and len(P) == len(Lz) == len(Lr)
    m15 = Z755.match(z15, r15, 199.0)
    o.say('  (K3) the same mode at -15 over heights 2 to 199: the certified list`s zeros with real part 1 or more %d (%s) ; the roots with real '
          'part 1 or more %d ; paired one to one within 0.01: %d, the worst %s ; b755`s match against data/b713_list.txt: %s ; %.0f s ; %s' % (
              len(Lz), ', '.join(shown(z) for z in Lz) or 'none', len(Lr), len(P), ('%.1e' % max(d for _z, d in P)) if P else '-',
              'ONE TO ONE' if m15['held'] else 'NOT ONE TO ONE', time.time() - t0, 'HOLDS' if ok3 else 'FAILS'))
    allok = okr and ok2 and ok3
    o.say('')
    o.say('### ### **PART B, (K1) TO (K3): (K1) PRINTED ; (K2) %s ; (K3) %s ; %s.**' % (
        'HOLDS' if ok2 else 'FAILS', 'HOLDS' if ok3 else 'FAILS', 'ALL AS WANTED' if allok else 'A CONTROL FAILS: NOTHING ABOVE 5,000 RUNS'))
    o.say('')
    o.append()
    return 0 if allok else 1


def controls2():
    t = text_of(CTL)
    if '(K1) TO (K3): (K1) PRINTED ; (K2) HOLDS ; (K3) HOLDS ; ALL AS WANTED' not in t:
        raise SystemExit('### (K1) to (K3) not banked as holding -- NOTHING RUN')
    # ### mended after the refusal of 20:55:07Z: the guard reads the verdict line, which a refused pool does not write
    if '### ### **PART B, (K4) TO (K6):' in t:
        raise SystemExit('### (K4) to (K6) STAND IN THE BANK ALREADY -- NOTHING RUN')
    o = Out(CTL)
    o.say('## PART B, (K4) TO (K6), RUN %s' % utc())
    pool = pool_or_stop(o)
    try:
        # ### (K4)
        a = route(pool, 445.0, 2000.0, False)
        b = route(pool, 445.0, 2000.0, True)
        ka = set((round(z.real, 4), round(z.imag, 4)) for z in a['roots'])
        kb = set((round(z.real, 4), round(z.imag, 4)) for z in b['roots'])
        ok4 = a['has2'] and not b['has2'] and ka != kb
        o.say('  (K4) the new mode over heights 445 to 2,000, with the set and with the prime 2 taken out of it (scan primes %d and %d ; Newton '
              'primes %d and %d): roots %d and %d ; the roots of the one list not in the other (to four places) %d and %d ; %.0f s and %.0f s ; %s' % (
                  a['n_scan'], b['n_scan'], a['n_newton'], b['n_newton'], len(a['roots']), len(b['roots']), len(ka - kb), len(kb - ka),
                  a['s_scan'] + a['s_newton'], b['s_scan'] + b['s_newton'], 'THE LISTS DIFFER, HOLDS' if ok4 else 'THE LISTS DO NOT DIFFER, FAILS'))
        # ### (K5)
        c = route(pool, 445.0, 5000.0, False)
        ge1 = [z for z in c['roots'] if z.real >= 1]
        hit = [z for z in ge1 if abs(z.real - K5_BANK[0]) <= 0.001 and abs(z.imag - K5_BANK[1]) <= 0.001]
        ok5 = len(ge1) == 1 and len(hit) == 1
        secs = c['s_scan'] + c['s_newton']
        rate = secs / c['units']
        o.say('  (K5) the new mode over heights 445 to 5,000 (%d pieces on %d processes, minima %d): roots %d ; with real part 1 or more %d (%s) ; '
              'within 0.001 of the bank`s figure (data/b755_census_from_primes.txt :17) in each coordinate: %d, the differences %s ; scan %.0f s, '
              'Newton %.0f s: %.4f s per unit of height ; %s' % (
                  c['pieces'], NWORK, c['seeds'], len(c['roots']), len(ge1), '; '.join(shown(z) for z in ge1) or 'none', len(hit),
                  ('%.1e and %.1e' % (abs(hit[0].real - K5_BANK[0]), abs(hit[0].imag - K5_BANK[1]))) if hit else '-',
                  c['s_scan'], c['s_newton'], rate, 'HOLDS' if ok5 else 'FAILS'))
        # ### (K6)
        ok6, case = False, None
        if hit:
            a2, a3 = args23(hit[0])
            case = z3_case(a2, a3)
            ok6 = case == 'the mirror case'
            o.say('  (K6) at that root the argument of 2^(-rho) %.1f degrees and of 3^(-rho) %.1f degrees: %s of (Z3) (%.1f and %.1f degrees from '
                  '65.2 and 69.3 ; the navigator`s arithmetic, inside 3 and 5) ; seen data, a control of (Z3) and no test ; %s' % (
                      a2, a3, case or 'neither case', cdist(a2, 65.2), cdist(a3, 69.3), 'HOLDS' if ok6 else 'FAILS'))
        else:
            o.say('  (K6) no root of (h) to read: FAILS')
        jl_append(CTLJ, dict(at=utc(), k5_root=[hit[0].real, hit[0].imag] if hit else None, k5_seconds=secs, k5_units=c['units'],
                             k5_seconds_per_unit=rate, workers=NWORK, k5_roots_ge1=len(ge1), k4_differ=ok4, k6_case=case))
    finally:
        pool.close()
        pool.join()
    allok = ok4 and ok5 and ok6
    o.say('')
    o.say('### ### **PART B, (K4) TO (K6): (K4) %s ; (K5) %s ; (K6) %s ; %s.**' % (
        'HOLDS' if ok4 else 'FAILS', 'HOLDS' if ok5 else 'FAILS', 'HOLDS' if ok6 else 'FAILS',
        'ALL AS WANTED' if allok else 'A CONTROL FAILS: NOTHING ABOVE 5,000 RUNS'))
    o.say('')
    o.append()
    return 0 if allok else 1


def controls_hold():
    t = text_of(CTL)
    return ('(K1) TO (K3): (K1) PRINTED ; (K2) HOLDS ; (K3) HOLDS ; ALL AS WANTED' in t
            and '(K4) TO (K6): (K4) HOLDS ; (K5) HOLDS ; (K6) HOLDS ; ALL AS WANTED' in t)


def k5_root():
    J = [x for x in jl_read(CTLJ) if x.get('k5_root')]
    if not J:
        raise SystemExit('### no root of (K5) banked -- NOTHING RUN')
    return complex(*J[-1]['k5_root'])


# ### ---------------------------------------------------------------- PART C, the certificate
def certtime():
    if '## PART C, THE TIMING' in text_of(CTL):
        raise SystemExit('### PART C`s timing STANDS IN THE BANK ALREADY -- NOTHING RUN')
    import b667_epstein_certify as C
    from flint import acb, arb
    z = k5_root()
    o = Out(CTL)
    o.say('## PART C, THE TIMING, RUN %s' % utc())
    secs, rel = [], None
    for _ in range(2):
        t0 = time.time()
        v = C.zq_point(acb(arb(repr(z.real)), arb(repr(z.imag))))
        secs.append(time.time() - t0)
        rel = float(v.rad()) / float(abs(v.mid()))
    o.say('  the record`s evaluator (tools/b667_epstein_certify.py zq_point, Arb balls at %d bits, re-taken at %d) at the root of (h) (%s), one '
          'point taken twice: %.1f s and %.1f s ; the value`s ball relative radius %.1e ; M = %d terms of its Bessel sum at that height' % (
              C.PREC, C.PREC_RUNG, shown(z), secs[0], secs[1], rel, C.M_of(z.imag, C.PREC)))
    o.say('')
    o.say('### ### **PART C, THE TIMING: %.1f s A POINT AT THE ROOT OF (h).**' % (sum(secs) / 2))
    o.say('')
    o.append()
    return 0


def certprice():
    """PART C's price, added after the timing of 21:04:17Z printed a ball containing 0 at the evaluator's own precisions (the seat's scratch
    probes after that timing, exploratory, in no bank): zq_point at the root (200, re-taken at 400 bits); zq at CP_PREC bits, its precision
    argument, 0.002 off the root in real part, a point and a ball of half-width 1e-6; from them the winding count's cost on any circle about
    the root. A chord's ball is accepted by b667's rule (radius at most half the modulus); its radius grows as c times the ball's half-width
    and the modulus on a circle of radius r as |Z'| r, so the accepted chords number 2 pi c / |Z'| on any r, each with about two ball
    evaluations and one point value; the hours against the two of PART C, on WORKERS processes at best."""
    if '## PART C, THE PRICE' in text_of(CTL):
        raise SystemExit('### PART C`s price STANDS IN THE BANK ALREADY -- NOTHING RUN')
    import b667_epstein_certify as C
    from flint import acb, arb, ctx
    z = k5_root()
    o = Out(CTL)
    o.say('## PART C, THE PRICE OF THE CERTIFICATE, RUN %s' % utc())
    t0 = time.time()
    v0 = C.zq_point(acb(arb(repr(z.real)), arb(repr(z.imag))))
    s0 = time.time() - t0
    o.say('  zq_point at the root of (h), the evaluator at its own precisions (%d, re-taken at %d bits): the ball contains 0 %s, its radius %s ; '
          '%.1f s' % (C.PREC, C.PREC_RUNG, v0.contains(0), v0.rad().str(3), s0))
    ctx.prec = CP_PREC
    p = acb(arb(repr(z.real + 0.002)), arb(repr(z.imag)))
    t0 = time.time()
    v = C.zq(p, CP_PREC)
    s1 = time.time() - t0
    fa = float(abs(v.mid()))
    ctx.prec = CP_PREC
    t0 = time.time()
    w = C.zq(acb(arb(repr(z.real + 0.002), '1e-6'), arb(repr(z.imag), '1e-6')), CP_PREC)
    s2 = time.time() - t0
    c = float(w.rad()) / 1e-6
    fprime = fa / 0.002
    nseg = 2 * math.pi * c / fprime
    evals = 3 * nseg
    secs = (s1 + s2) / 2
    hours1 = evals * secs / 3600
    hours4 = hours1 / WORKERS
    fits = hours4 <= 2.0
    o.say('  zq at %d bits (its precision argument), 0.002 off the root in real part: the point`s relative radius %s, |Z_Q| about %.2e, %.1f s ; '
          'a ball of half-width 1e-6 there: radius %.2e, %.1f s' % (CP_PREC, (v.rad() / abs(v.mid())).str(3), fa, s1, float(w.rad()), s2))
    o.say('  the enclosure`s growth c = %.0f a unit of half-width ; |Z`| about %.2f ; accepted chords on any circle about the root 2 pi c / |Z`| = '
          '%.0f ; evaluations about %.0f at %.1f s: %.1f hours on one process, %.1f on %d at best, against the two hours of PART C' % (
              c, fprime, nseg, evals, secs, hours1, hours4, WORKERS))
    o.say('')
    if fits:
        o.say('### ### **PART C, THE PRICE: %.1f HOURS ON %d PROCESSES: THE CERTIFICATE FITS.**' % (hours4, WORKERS))
    else:
        o.say('### ### **PART C, THE PRICE: %.1f HOURS ON %d PROCESSES: THE CERTIFICATE DOES NOT FIT THE TWO HOURS. [Z] FOR NO CERTIFICATE: THE '
              'ROOT STAYS A ROOT OF THE PRIME SUM, UNCERTIFIED, AND NO PAPER TAKES A LINE FROM IT.**' % (hours4, WORKERS))
    o.say('')
    o.append()
    jl_append(CTLJ, dict(at=utc(), certprice=dict(prec=CP_PREC, c=c, fprime=fprime, chords=nseg, evals=evals, seconds_each=secs,
                                                  hours_one=hours1, hours_best=hours4, fits=fits)))
    return 0


def partd():
    blob, rc = git('show', 'HEAD:%s' % PARTD_REL)
    if rc != 0:
        raise SystemExit('### PART D`s file is not committed at HEAD -- NOTHING RUN')
    work = open(os.path.join(RELAY, *PARTD_REL.split('/')), encoding='utf-8').read() if os.path.exists(os.path.join(RELAY, *PARTD_REL.split('/'))) else ''
    if work.replace('\r', '') != blob.replace('\r', ''):
        raise SystemExit('### PART D`s working file is not its committed text -- NOTHING RUN')
    if REG_REL not in blob:
        raise SystemExit('### PART D`s file does not name [Z]`s file beside its choice -- NOTHING RUN')
    g = dict((k, re.search(r'^%s = (\S+)$' % k, blob, re.M)) for k in ('H', 'RADIUS', 'SIDES', 'DEPTH'))
    if not all(g.values()):
        raise SystemExit('### PART D`s file lacks a line of H, RADIUS, SIDES or DEPTH -- NOTHING RUN')
    return dict(H=float(g['H'].group(1)), RADIUS=g['RADIUS'].group(1), SIDES=int(g['SIDES'].group(1)), DEPTH=int(g['DEPTH'].group(1)))


def cert_count(z, radius, sides, depth):
    import b667_epstein_certify as C
    from flint import acb, arb, ctx
    ctx.prec = C.PREC
    c = acb(arb(repr(z.real)), arb(repr(z.imag)))
    r = arb(radius)
    vs = [c + r * acb(0, 2 * arb.pi() * j / sides).exp() for j in range(sides)]
    vs.append(vs[0])
    st, cache, tot = C._stats(), {}, arb(0)
    t0 = time.time()
    for j in range(sides):
        d = C.segment(C.zq, vs[j], vs[j + 1], 0, depth, cache, st)
        ctx.prec = C.PREC
        if d is None:
            return None, None, st, time.time() - t0
        tot += d
    cb = tot / (2 * arb.pi())
    return C._count(cb), cb.str(6), st, time.time() - t0


def certified_keys():
    return set(re.findall(r'^  \[([^\]]+)\] COUNT 1 ', text_of(ZEROS), re.M))


def cert_one(key, z, D, label):
    n, cb, st, secs = cert_count(z, D['RADIUS'], D['SIDES'], D['DEPTH'])
    head = not os.path.exists(ZEROS)
    o = Out(ZEROS)
    if head:
        o.say('b787 -- (R397)(4) PARTS C AND E: THE CERTIFIED ZEROS OF THE EPSTEIN CONTROL WITH REAL PART 1 OR MORE, THE LIST`S OWN BANK')
        o.say('### by tools/b787_right_of_1.py cert: the record`s evaluator in balls (tools/b667_epstein_certify.py, its zq and segment) along the')
        o.say('### polygon inscribed in the circle of radius %s about each root, %d sides, bisection depth %d (PART D); a count of 1 with every' % (
            D['RADIUS'], D['SIDES'], D['DEPTH']))
        o.say('### segment`s ball excluding zero certifies one zero of Z_Q inside the polygon. The centre is the route`s root (a root of the prime sum).')
        o.say('')
    word = 'COUNT %s' % (n if n is not None else 'UNRESOLVED')
    o.say('  [%s] %s %s ; the count ball %s ; segments %d, at the rung %d, depth reached %d, unresolved %d ; %.0f s ; the centre %r + %r i ; %s' % (
        key, word, label, cb, st['segments'], st['rung_segments'], st['max_depth'], len(st['unresolved']), secs, z.real, z.imag, utc()))
    o.append()
    print('  [%s] %s at %s ; %.0f s' % (key, word, shown(z), secs))
    return n


def cert(argv):
    D = partd()
    if not controls_hold():
        raise SystemExit('### the controls are not banked as holding -- NOTHING RUN')
    done = certified_keys()
    if argv[:1] == ['k7'] and len(argv) == 1:
        if 'k7' in done:
            raise SystemExit('### (K7) STANDS CERTIFIED ALREADY -- NOTHING RUN')
        n = cert_one('k7', k5_root(), D, '(K7), the root of (h), below 5,000')
        return 0 if n == 1 else 1
    if argv[:1] == ['scan'] and len(argv) == 2:
        budget, t0 = float(argv[1]), time.time()
        todo = [(x['key'], complex(*x['root'])) for seg in jl_read(SCANJ) for x in seg['roots'] if x['root'][0] >= 1 and x['key'] not in done]
        tried = 0
        for key, z in todo:
            if time.time() - t0 > budget:
                break
            cert_one(key, z, D, 'a scan root above 5,000')
            tried += 1
        print('### ### **CERT SCAN: %d TRIED OF %d WAITING ; %.0f s.**' % (tried, len(todo), time.time() - t0))
        return 0
    raise SystemExit('usage: cert k7 | cert scan <seconds>')


# ### ---------------------------------------------------------------- PART E, the scan
def scan(H0, H1):
    D = partd()
    if not controls_hold():
        raise SystemExit('### the controls are not banked as holding: nothing above 5,000 runs ((4) PART B)')
    segs = jl_read(SCANJ)
    want0 = segs[-1]['H1'] if segs else 5000.0
    if H0 != want0 or not (H0 < H1 <= D['H']):
        raise SystemExit('### the segment [%s, %s] is not the next one ([%s, ...], to H = %s at most) -- NOTHING RUN' % (H0, H1, want0, D['H']))
    o = Out(SCAN)
    if not segs:
        o.say('b787 -- (R397)(4) PART E: THE SCAN FROM 5,000 TO H = %d, BY SEGMENTS, EACH APPENDED AND COMMITTED ((2)(i))' % D['H'])
        o.say('### by tools/b787_right_of_1.py scan; each root given by its height to the unit and its real part to four places, with the arguments')
        o.say('### of 2^(-rho) and 3^(-rho) in degrees and its case of (Z3); its value stands in data/b787_right_of_1_scan.jsonl alone.')
        o.say('')
    o.say('## SEGMENT %d: HEIGHTS [%d, %d), RUN %s' % (len(segs) + 1, H0, H1, utc()))
    pool = pool_or_stop(o)
    try:
        r = route(pool, H0, H1, False)
    finally:
        pool.close()
        pool.join()
    rows = []
    for i, z in enumerate(r['roots']):
        a2, a3 = args23(z)
        key = 's%d-%d' % (len(segs) + 1, i + 1)
        rows.append(dict(key=key, root=[z.real, z.imag], a2=a2, a3=a3, case=z3_case(a2, a3)))
    ge1 = [x for x in rows if x['root'][0] >= 1]
    o.say('  pieces %d on %d processes, minima %d ; roots %d, with real part 1 or more %d ; scan %.0f s, Newton %.0f s, %.4f s per unit' % (
        r['pieces'], NWORK, r['seeds'], len(rows), len(ge1), r['s_scan'], r['s_newton'], (r['s_scan'] + r['s_newton']) / r['units']))
    for x in rows:
        z = complex(*x['root'])
        line = '    [%s] %s ; arguments %.1f and %.1f degrees ; %s%s' % (
            x['key'], shown(z), x['a2'], x['a3'], x['case'] or 'NEITHER CASE OF (Z3)', '' if z.real >= 1 else ' (real part under 1, not scored)')
        # ### mended after segment 1 (21:09:10Z): a root under real part 1 goes to the bank alone, not to the console; the bank's rows unchanged
        if z.real >= 1:
            o.say(line)
        else:
            o.lines.append(line)
    o.say('### ### **SEGMENT %d [%d, %d): ROOTS WITH REAL PART 1 OR MORE %d.**' % (len(segs) + 1, H0, H1, len(ge1)))
    o.say('')
    o.append()
    jl_append(SCANJ, dict(at=utc(), H0=H0, H1=H1, roots=rows, seconds=r['s_scan'] + r['s_newton'], seeds=r['seeds'], workers=NWORK))
    return 0


# ### ---------------------------------------------------------------- PART F, the score (added during the scan, committed before its run)
Z1_RANGES = {10000.0: (0, 4, 0.6), 30000.0: (0, 10, 3.1), 100000.0: (4, 25, 11.9)}
Z2_BAR, EDGE = 1.03, 1.1384
SCORE = os.path.join(DATA, 'b787_right_of_1_score.txt')


def score():
    if os.path.exists(SCORE):
        raise SystemExit('### data/b787_right_of_1_score.txt STANDS ALREADY -- NOTHING RUN')
    D = partd()
    segs = jl_read(SCANJ)
    contiguous = bool(segs) and segs[0]['H0'] == 5000.0 and all(a['H1'] == b['H0'] for a, b in zip(segs, segs[1:]))
    top = segs[-1]['H1'] if segs else None
    done = contiguous and top == D['H']
    rows = [x for s in segs for x in s['roots'] if x['root'][0] >= 1]
    cert = certified_keys()
    n_c = sum(1 for x in rows if x['key'] in cert)
    n_u = len(rows) - n_c
    n = len(rows)
    lo, hi, exp = Z1_RANGES[D['H']]
    z1 = lo <= n <= hi
    big = max((x['root'][0] for x in rows), default=None)
    z2 = all(x['root'][0] < Z2_BAR for x in rows)
    edge = all(x['root'][0] <= EDGE for x in rows)
    out3 = [x for x in rows if not x['case']]
    z3 = not out3
    o = Out(SCORE)
    o.say('b787 -- (R397)(4) PART F: THE SCORE OF (Z1), (Z2) AND (Z3) ON THE ROOTS FOUND ABOVE 5,000 (tools/b787_right_of_1.py score, %s)' % utc())
    o.say('### the roots by their height to the unit and their real part to four places; their values stand in data/b787_right_of_1_scan.jsonl')
    o.say('')
    o.say('  the scan: segments %d, from 5,000 to %s, contiguous %s ; H of PART D %d ; %s' % (
        len(segs), top, contiguous, D['H'], 'THE SCAN REACHES H' if done else 'THE SCAN DOES NOT REACH H'))
    o.say('  the roots with real part 1 or more above 5,000: %d ; certified %d ; roots of the prime sum, uncertified, %d (no certificate ran: PART C`s '
          'price, data/b787_right_of_1_controls.txt) ; the score read on their sum' % (n, n_c, n_u))
    for x in rows:
        z = complex(*x['root'])
        o.say('    [%s] %s ; arguments %.1f and %.1f degrees ; %s ; %s' % (
            x['key'], shown(z), x['a2'], x['a3'], x['case'] or 'NEITHER CASE', 'certified' if x['key'] in cert else 'uncertified'))
    o.say('')
    o.say('  (Z1) THE COUNT: %d between heights 5,000 and %d ; expected %.1f, the registered range %d to %d ; %s' % (
        n, D['H'], exp, lo, hi, 'HELD' if z1 else ('REFUTED LOW' if n < lo else 'REFUTED HIGH')))
    o.say('  (Z2) THE PLACE: the largest real part %s, every one below %.2f: %s ; none above the edge %.4f: %s ; %s' % (
        ('%.4f' % big) if big is not None else '-', Z2_BAR, z2, EDGE, edge, 'HELD' if z2 else 'REFUTED'))
    o.say('  (Z3) THE PHASES: inside the direct case %d, inside the mirror case %d, outside both %d ; %s' % (
        sum(1 for x in rows if x['case'] == 'the direct case'), sum(1 for x in rows if x['case'] == 'the mirror case'), len(out3),
        'HELD' if z3 else 'REFUTED'))
    o.say('  THE ARGUMENT PRINCIPLE on the rectangle from real part 1 to 1.3 was not run; the scan`s step of 0.01 in both coordinates is the '
          'support that none was passed over, and each root stands as a root of the prime sum ([Z], BEYOND REACH)')
    o.say('')
    o.say('### ### **PART F: ROOTS %d (CERTIFIED %d, UNCERTIFIED %d) ; (Z1) %s ; (Z2) %s ; (Z3) %s ; %s.**' % (
        n, n_c, n_u, 'HELD' if z1 else ('REFUTED LOW' if n < lo else 'REFUTED HIGH'), 'HELD' if z2 else 'REFUTED', 'HELD' if z3 else 'REFUTED',
        'THE SCAN REACHES H' if done else 'THE SCAN DOES NOT REACH H'))
    o.append()
    return 0


def main(argv):
    if argv == ['score']:
        return score()
    if argv == ['controls', '1']:
        return controls1()
    if argv == ['controls', '2']:
        return controls2()
    if argv == ['certtime']:
        return certtime()
    if argv == ['certprice']:
        return certprice()
    if argv[:1] == ['cert']:
        return cert(argv[1:])
    if argv[:1] == ['scan'] and len(argv) == 3:
        return scan(float(argv[1]), float(argv[2]))
    raise SystemExit(__doc__)


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    mpr.freeze_support()
    sys.exit(main(sys.argv[1:]))
