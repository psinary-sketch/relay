# -*- coding: utf-8 -*-
"""b789_lowest_pair.py -- (R399)(4), THE REGISTRATION H-LOWEST-PAIR-C3 (relay data/b789_registration_lowest_pair_c3.txt, committed alone at
7b3298b1): THE LOWEST OFF-LINE PAIR OF THE PRINCIPAL FORM'S ZETA FUNCTION AT THE THIRTEEN FIELDS OF CLASS NUMBER 3, ITS LOWEST DIP OF THE
QUOTIENT AND THE DIP'S PARENTS.

### UNTRACKED WRITE: data/b789_lp_units* -- data/b789_lp_units_<DQ>_<band>.jsonl, one file per band (b709's SEG form), appended as each unit
### lands, resumable; declared by prefix.
### CARRIED FROM tools/b755_list.py (read through the Read tool :1-:505, left unedited) with the form's third coefficient (1 + DQ)/4 a
### parameter set per field, as b755 carried b717's: tools/b709_pairs.py IMPORTED UNEDITED -- its band route (the on-line scan, the count by
### b667's half path in twelve pieces per edge in the foreground, the on-line zeros by the certified sign of Lambda_Q halved to 1e-8, the
### off-line zeros by its Newton candidates, each band COMPLETE where N = on + 2 off) -- and b667's engine carried to sqrt(DQ) by b713's
### substitution (M_of, t4_bound, zq, tail_sum, logg_q, b671's _bessel), b709's right edge carried to Re s = 2 as b755 carried it. Two module
### constants of b709 set by name, printed: DELTA 0.02 -> 0.004 (a pair born near the line is kept where its real part exceeds 1/2 + DELTA/2;
### b709's lowest off-line real parts at -23 lay above 0.56) and, where a band's count exceeds on + 2 located, b709's own `fine` and `fine2`
### grids called in turn before the band is named INCOMPLETE.
### THE ADDITIONS ((4) PART A): (a) the list band by band from height 2 upward in bands of W = 10, each chained from the last band's top,
### stopping at the band in which the lowest off-line pair is found, or at 6 sqrt(|D|) (BEYOND REACH); (b) the quotient of [H]:
### Z_D = (2/3)(zeta_K + 2 L(s, psi)), zeta_K = zeta L(s, chi_D), L(s, psi) = (3/4) Z_D - zeta_K/2, q = zeta_K / L(s, psi) on the line (real
### there, the imaginary part printed as a check), scanned at step 0.1 from height 2 to two units above the lowest pair, each local minimum
### each local minimum of coarse value below 0.5 refined by golden section to 1e-5, the scan stopping at the first kept; THE LOWEST DIP the
### least-height minimum with value in (-2, 0) (level 2; level 1 at class number 2, (C-3): q = zeta_K / (the genus character's product), the
### interval (-1, 0)); THE PARENTS the consecutive zeros of zeta_K on the line on either side of the dip, on each side the nearer of the
### first sign change of zeta's Hardy Z and of L(s, chi_D)'s Hardy Z (Arb, dirichlet_char.hardy_z) stepping out from the dip at 0.05,
### halved to 1e-8, each named by its kind; THE CORRESPONDENCE: the pair's height inside [parent below - s, parent above + s], s = pi / log(sqrt(|D|) t / (2 pi))
### the mean spacing of zeta_K's zeros at the dip's height t (N_K(T) = (T/pi) log(sqrt(|D|) T/(2 pi e)) + O(log T)).
### chi_D's index found by matching the Kronecker symbol (D/n) for n < 3|D| (printed).
### THE CONTROLS ((4) PART B), `controls`: (C-1) at -23 the tool's lowest pair against data/b725_interference.txt's least-height off-line row,
### and the dip near 15.74 with its parents; (C-2) at -59 the tool's lowest pair against data/b755_list_59.txt's first off-line row; at -31,
### no certified list in the relay, the tool's own band the control; the three ratios printed, no score; (C-3) at -24 and -15, level 1, the
### lowest dip near 14.70 and 12.4 (within 0.05); (C-4) a planted quotient with its dip below -2 returns no dip and no pair; (C-5) the engine at
### each of the thirteen against the form's Dirichlet series at Re s = 2.4 (three points), the series to X = 20,000 by enumeration widened by
### the tail bound from N(t) <= A t + B sqrt(t) + 1 (A = 8/sqrt|D|, B = 2 + 4/sqrt|D|, data/b789_certificate.txt's proof).
### Routes: `controls <part>` (part c1 | c2 | c3c4 | c5; each resumable, each written to data/b789_lowest_pair_controls.txt by append once
### finished) ; `price` (one band at -907 timed -> data/b789_lowest_pair_price.txt) ; `field <|D|>` (resumable; on finishing appends the row to
### data/b789_lowest_pair.txt and writes the field's certified list to data/b789_list_<|D|>.json, a bank quoted nowhere) ; `score`.
### Printed values in the banks: heights to the unit, real parts to four places, ratios to two places; the lists' own banks excepted.
"""
import inspect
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

import b709_pairs as P9            # noqa: E402  ### b709's band route and chain, imported unedited (it imports b667 as CERT, b671 as N)
from flint import acb, arb, ctx, dirichlet_char   # noqa: E402

CERT, N = P9.CERT, P9.N
ACT = 'b789'
FIELDS = (83, 107, 139, 211, 283, 307, 331, 379, 499, 547, 643, 883, 907)
W = 10.0
T_START = '2'
SCAN = 0.1
HOLD_MB = 2560
BUDGET = 420                        # ### seconds per foreground call for the bands, the dip's scan after them inside the 600 s limit
P9.DELTA = '0.004'
OUT = os.path.join(D, 'b789_lowest_pair.txt')
CTL = os.path.join(D, 'b789_lowest_pair_controls.txt')
CUR = {'dq': None}

CARRY = (('CERT', 'M_of'), ('CERT', 't4_bound'), ('CERT', 'zq'), ('CERT', 'tail_sum'), ('CERT', 'logg_q'), ('N', '_bessel'))
SUBS = (('math.sqrt(23)', 'math.sqrt(DQ)'), ('arb(23).sqrt()', 'arb(DQ).sqrt()'))
ORIG = {}


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def carry_engine(dq):
    """b755's carry_engine: the six functions compiled from their own source with sqrt(23) -> sqrt(DQ), DQ set in both modules."""
    mods = dict(CERT=CERT, N=N)
    k = 0
    for mn, fn in CARRY:
        m = mods[mn]
        f = ORIG.setdefault((mn, fn), getattr(m, fn))
        src = inspect.getsource(f)
        for a, b in SUBS:
            k += src.count(a)
            src = src.replace(a, b)
        m.DQ = dq
        exec(compile(src, '<b789 carried %s.%s>' % (mn, fn), 'exec'), m.__dict__)
    CERT._bessel = N._bessel
    CUR['dq'] = dq
    return k


SIGMA_R = '2.0'
EDGE = ('_hp_task', 'half_path_pieces', '_w_tail')
ORIG_EDGE = {}


def carry_edge(sig):
    for fn in EDGE:
        f = ORIG_EDGE.setdefault(fn, getattr(P9, fn))
        src = inspect.getsource(f)
        P9.SIGMA_R = sig
        exec(compile(src.replace("arb('1.5')", 'arb(SIGMA_R)'), '<b789 carried P9.%s>' % fn, 'exec'), P9.__dict__)


carry_edge(SIGMA_R)
_P9_PIECES = P9.half_path_pieces


def half_path_pieces(U, key, t_lo, t_hi, parts=12, budget=300):
    return _P9_PIECES(U, '%s@%s' % (key, P9.SIGMA_R), t_lo, t_hi, parts, budget)


P9.half_path_pieces = half_path_pieces


def pfx():
    return '%s_lp_units_%d_' % (ACT, CUR['dq'])


def units():
    U = {}
    for f in sorted(f for f in os.listdir(D) if f.startswith(pfx()) and f.endswith('.jsonl')):
        for l in io.open(os.path.join(D, f), encoding='utf-8'):
            if l.strip():
                u = json.loads(l)
                U[(u['route'], u['key'])] = u
    return U


def put_unit(u):
    u['at'] = utc()
    path = os.path.join(D, '%s%s.jsonl' % (pfx(), P9.SEG or 'misc'))
    with open(path, 'ab') as fh:
        fh.write((json.dumps(u, ensure_ascii=False) + NL).encode('utf-8'))


P9.units, P9.put_unit = units, put_unit


def free_ok():
    f = CERT.free_mb()
    ok = f is not None and f >= HOLD_MB
    print('### FREE MEMORY %s MB against the hold %d : %s' % (f, HOLD_MB, 'ABOVE' if ok else 'BENEATH OR UNREAD -- NOTHING RUN'), flush=True)
    return ok


# ================================================================================ THE LIST FROM HEIGHT 2, BAND BY BAND
def band_row(U, lo):
    for b in P9._bands(U):
        if abs(b['t_lo'] - float(lo)) < 1e-9:
            return b
    return None


def run_band(lo, hi, t_end):
    """P9.band called until the band is COMPLETE, its count unread, or the off-line zeros short after the fine grids; resumable."""
    for _k in range(60):
        if time.time() > t_end:
            return 'BUDGET'
        U = units()
        b = band_row(U, lo)
        if b and b['complete']:
            return b
        if b is not None:
            key = b['key']
            off = U.get(('offline', key))
            if off is not None and not off.get('done'):
                top = key.split('_', 1)[1]
                if ('candidates2', key) not in U:
                    P9.SEG = key
                    if P9.candidates(lo, top, 'fine') is None:
                        continue
                    P9.T_CALL[:] = [time.time()]
                    P9.offline(lo, top)
                    continue
                if ('candidates3', key) not in U:
                    P9.SEG = key
                    if P9.candidates(lo, top, 'fine2') is None:
                        continue
                    P9.T_CALL[:] = [time.time()]
                    P9.offline(lo, top)
                    continue
                return 'INCOMPLETE'
        cnt = [u for (r, k), u in U.items() if r == 'count' and k.startswith('%s_' % lo) and u.get('count') is None and 'count' in u]
        if cnt:
            return 'UNREAD'
        P9.band(lo, hi)
    return 'STUCK'


def lowest_pair(dq, t_end, cap=None):
    """the chain from height 2: (state, bands, the lowest pair or None, the chain's top)."""
    carry_engine(dq)
    lim = cap if cap is not None else 6 * math.sqrt(dq)
    lo, bands = T_START, []
    while True:
        if float(lo) >= lim - 1e-5:     # ### b789 repair: a band's top banked to six places stands up to 5e-7 beneath the limit (at -283 a band of no width looped)
            return 'BEYOND REACH', bands, None, float(lo)
        hi = min(float(lo) + W, lim)
        hi_s = ('%.6f' % hi).rstrip('0').rstrip('.')
        r = run_band(lo, hi_s, t_end)
        if isinstance(r, str):
            return r, bands, None, float(lo)
        bands.append(r)
        U = units()
        if r['off']:
            offz = U[('offline', r['key'])]['zeros']
            z = min(offz, key=lambda w: float(w['im']))
            return 'FOUND', bands, z, r['t_hi']
        lo = U[('count', r['key'])]['t_hi']


# ================================================================================ THE QUOTIENT, THE DIP, THE PARENTS
def kron(d, n):
    if n == 1:
        return 1
    res = 1
    while n % 2 == 0:
        n //= 2
        if d % 2 == 0:
            return 0
        if d % 8 in (3, 5):
            res = -res
    a, m = d % n, n
    while a:
        while a % 2 == 0:
            a //= 2
            if m % 8 in (3, 5):
                res = -res
        a, m = m, a
        if a % 4 == 3 and m % 4 == 3:
            res = -res
        a %= m
    return res if m == 1 else 0


CHI = {}


def chi_of(d):
    """the Dirichlet character of the Kronecker symbol (d/.) mod |d|, its index found by matching values for n < 3|d|."""
    if d in CHI:
        return CHI[d]
    q = abs(d)
    ctx.prec = 64
    for idx in range(1, q):
        if math.gcd(idx, q) != 1:
            continue
        ch = dirichlet_char(q, idx)
        if all(abs(float(ch(n).real.mid()) - kron(d, n)) < 1e-9 and abs(float(ch(n).imag.mid())) < 1e-9 for n in range(1, 3 * q)):
            CHI[d] = (ch, idx)
            return CHI[d]
    raise ValueError('no index for %d' % d)


ZETA = dirichlet_char(1, 1)
GENUS = {15: (-3, 5), 24: (-3, 8)}      # ### the genus character's product at class number 2: L(s, chi_d1) L(s, chi_d2), d1 d2 = D


def q_at(dq, t, level):
    ctx.prec = 128
    s = acb(arb('0.5'), arb(t))
    chD = chi_of(-dq)[0]
    zk = s.zeta() * s.dirichlet_l(chD)
    if level == 1:
        d1, d2 = GENUS[dq]
        den = s.dirichlet_l(chi_of(d1)[0]) * s.dirichlet_l(chi_of(d2)[0])
    else:
        ctx.prec = CERT.PREC
        z = CERT.zq(s, CERT.PREC)
        ctx.prec = 128
        den = (z * 3) / 4 - zk / 2
    v = zk / den
    return float(v.real.mid()), float(v.imag.mid())


def golden(f, a, b, tol=1e-5):
    g = (math.sqrt(5) - 1) / 2
    c, d_ = b - g * (b - a), a + g * (b - a)
    fc, fd = f(c)[0], f(d_)[0]
    while b - a > tol:
        if fc < fd:
            b, d_, fd = d_, c, fc
            c = b - g * (b - a)
            fc = f(c)[0]
        else:
            a, c, fc = c, d_, fd
            d_ = a + g * (b - a)
            fd = f(d_)[0]
    tm = (a + b) / 2
    return tm, f(tm)[0]


def dips(f, t_lo, t_hi, lo_v, step=SCAN, first=True):
    """the scan of f upward from t_lo at the step; each local minimum whose coarse value is below 0.5 refined by golden section to 1e-5 and
    kept where its value lies in (lo_v, 0); with `first`, the scan stops at the first kept (the lowest dip is the least-height one).
    Returns (the kept minima [(t, value)], every refined minimum, the largest |imag/real| seen)."""
    ts, vs, imr = [], [], 0.0
    allm, kept = [], []
    t = t_lo
    while t <= t_hi + 1e-9:
        re_, im_ = f(t)
        ts.append(t)
        vs.append(re_)
        if re_ != 0:
            imr = max(imr, abs(im_ / re_))
        k = len(ts) - 2
        if k >= 1 and vs[k] < vs[k - 1] and vs[k] <= vs[k + 1] and vs[k] < 0.5:
            tm, vm = golden(f, ts[k - 1], ts[k + 1])
            allm.append((tm, vm))
            if lo_v < vm < 0:
                kept.append((tm, vm))
                if first:
                    break
        t = round(t + step, 6)
    return kept, allm, imr


def hz_near(hz, td, direction, step=0.05, reach=8.0):
    """the nearest sign change of a Hardy Z function from td in the direction (-1 below, +1 above), stepping out, halved to 1e-8;
    returns (t or None, the last point read)."""
    ctx.prec = 128
    v0 = lambda x: float(hz(acb(arb(repr(x)))).real.mid())
    t = td
    prev = v0(t)
    while abs(t - td) < reach and t > 0.5:
        t2 = round(t + direction * step, 6)
        v = v0(t2)
        if prev * v < 0:
            a, b, fa = (t, t2, prev) if t < t2 else (t2, t, v)
            while b - a > 2e-8:
                m = (a + b) / 2
                fm = v0(m)
                if fa * fm <= 0:
                    b = m
                else:
                    a, fa = m, fm
            return (a + b) / 2
        prev, t = v, t2
    return None


def parents(dq, td, d_main=None):
    """the consecutive zeros of zeta_K = zeta L(s, chi_D) on the line on either side of td: on each side the nearer of zeta's and L's."""
    chD = chi_of(-dq if d_main is None else d_main)[0]
    out = []
    for direction in (-1, 1):
        c = [(z, k) for z, k in ((hz_near(ZETA.hardy_z, td, direction), 'a zero of zeta'), (hz_near(chD.hardy_z, td, direction), 'a zero of L(s, chi_D)')) if z is not None]
        out.append(min(c, key=lambda x: abs(x[0] - td)) if c else None)
    return out[0], out[1]


def spacing(dq, t):
    return math.pi / math.log(math.sqrt(dq) * t / (2 * math.pi))


def dip_and_parents(dq, h, level=2, t_hi=None):
    lo_v = -2.0 if level == 2 else -1.0
    top = t_hi if t_hi is not None else (h + 2.0)
    kept, allm, imr = dips(lambda t: q_at(dq, t, level), float(T_START), top, lo_v)
    if not kept:
        return None, None, None, imr, allm
    td, vd = kept[0]
    pb, pa = parents(dq, td)
    return (td, vd), pb, pa, imr, allm


# ================================================================================ THE FIELD
def field(dq, *a):
    if not free_ok():
        return 6
    rows = io.open(OUT, encoding='utf-8').read() if os.path.exists(OUT) else ''
    if ('field -%d |' % dq) in rows:
        print('the field -%d is banked' % dq)
        return 0
    t0 = time.time()
    t_end = t0 + BUDGET
    st, bands, z, top = lowest_pair(dq, t_end)
    print('### FIELD -%d: %s ; bands %d ; the chain`s top %s ; %d s' % (dq, st, len(bands), top, int(time.time() - t0)), flush=True)
    if st in ('BUDGET',):
        print('### THE CALL`S BUDGET -- call `field %d` again to resume' % dq)
        return 3
    root = math.sqrt(dq)
    U = units()
    lst = dict(DQ=dq, form=[1, 1, (1 + dq) // 4], at=utc(), state=st, bands=bands,
               online={b['key']: U[('online', b['key'])]['zeros'] for b in bands}, offline={b['key']: (U.get(('offline', b['key'])) or {}).get('zeros', []) for b in bands})
    if st != 'FOUND':
        row = 'field -%d | %s | the chain from height 2 to %s in %d bands | the search limit 6 sqrt|D| = %.1f | %s' % (
            dq, 'BEYOND REACH' if st == 'BEYOND REACH' else 'NOT FINISHED: the band %s' % st, round(top), len(bands), 6 * root, utc())
    else:
        h, re_ = float(z['im']), float(z['re'])
        if h > 6 * root:
            st = 'BEYOND REACH'
        dp, pb, pa, imr, allm = dip_and_parents(dq, h)
        if dp is None:
            corr, kinds, dip_s = 'NO DIP in (-2, 0) from height 2 to %d' % round(h + 2), '-', '-'
        else:
            sp = spacing(dq, dp[0])
            inside = pb is not None and pa is not None and (pb[0] - sp) <= h <= (pa[0] + sp)
            corr = 'CORRESPOND' if inside else 'DO NOT CORRESPOND (the pair outside the parents by more than one mean spacing %.2f)' % sp
            kinds = '%s ; %s' % (pb[1] if pb else 'none below', pa[1] if pa else 'none above')
            dip_s = '%d (value %.2f)' % (round(dp[0]), dp[1])
        row = 'field -%d | %s | the lowest pair: height %d, real part %.4f | ratio %.2f | the lowest dip: height %s | the parents: %s | %s | bands %d | max |Im q/Re q| %.1e | %d s | %s' % (
            dq, 'FINISHED' if st == 'FOUND' else st, round(h), re_, h / root, dip_s, kinds, corr, len(bands), imr, int(time.time() - t0), utc())
        lst['dip'] = dp
        lst['parents'] = [pb, pa]
    p = os.path.join(D, 'b789_list_%d.json' % dq)
    with io.open(p, 'x', encoding='utf-8', newline=NL) as f:
        f.write(json.dumps(lst, indent=1) + NL)
    with io.open(OUT, 'a', encoding='utf-8', newline=NL) as f:
        if not rows:
            f.write('b789 -- (R399)(4) PART D: THE LOWEST OFF-LINE PAIR AT THE THIRTEEN FIELDS, ONE ROW PER FIELD IN RISING |D|, appended and committed at each '
                    'field by tools/b789_lowest_pair.py `field` (heights to the unit, real parts to four places, ratios to two places; each field`s certified '
                    'list a bank of its own, data/b789_list_<|D|>.json, quoted nowhere)' + NL + NL)
        f.write(row + NL)
    print(row)
    return 0


# ================================================================================ THE CONTROLS
def ctl_write(lines):
    with io.open(CTL, 'a', encoding='utf-8', newline=NL) as f:
        if os.path.getsize(CTL) == 0 if os.path.exists(CTL) else True:
            pass
        f.write(NL.join(lines) + NL)
    print(NL.join(lines))


def record_pair_23():
    best = None
    for l in io.open(os.path.join(D, 'b725_interference.txt'), encoding='utf-8'):
        p = l.split()
        if p and p[0].startswith('off') and p[0][3:].isdigit():
            b_, g_ = 0.5 + float(p[1]), float(p[2])
            if best is None or g_ < best[1]:
                best = (b_, g_)
    return best


def record_pair_59():
    for l in io.open(os.path.join(D, 'b755_list_59.txt'), encoding='utf-8'):
        if l.strip().startswith('band [') and "off-line 0 " not in l and "[('" in l:
            s = l.split("[('")[1].split("')]")[0].split("', '")
            return float(s[0]), float(s[1])
    return None


def controls(part, *a):
    if not free_ok():
        return 6
    t0 = time.time()
    t_end = t0 + BUDGET
    if part == 'c1':
        st, bands, z, top = lowest_pair(23, t_end, cap=6 * math.sqrt(23))
        if st == 'BUDGET':
            print('### call `controls c1` again')
            return 3
        rec = record_pair_23()
        ok_pair = st == 'FOUND' and abs(float(z['re']) - rec[0]) < 1e-6 and abs(float(z['im']) - rec[1]) < 2e-6
        dp, pb, pa, imr, allm = dip_and_parents(23, float(z['im']) if z else 20.0)
        ok_dip = dp is not None and abs(dp[0] - 15.74) < 0.01
        L = ['## (C-1) -23 (%s): the tool`s lowest pair %s ; the record`s least-height off-line row (data/b725_interference.txt) height %d, real part %.4f ; EQUAL at 1e-6: %s' % (
                utc(), ('height %d, real part %.4f' % (round(float(z['im'])), float(z['re']))) if z else st, round(rec[1]), rec[0], 'YES' if ok_pair else 'NO'),
             '## (C-1) the lowest dip: %s (wanted near 15.74: %s) ; its parents: below %s, above %s ; the Project page of 25 November is no bank of the relay or of '
             'PLACE-papers (data/b789_misses.txt (3)): the parents printed beside [H]`s words alone ; max |Im q/Re q| %.1e' % (
                 ('height %.2f, value %.2f' % dp) if dp else 'NONE', 'YES' if ok_dip else 'NO', pb[1] if pb else '-', pa[1] if pa else '-', imr),
             '## (C-1) %s ; %d s' % ('AS WANTED' if (ok_pair and ok_dip) else 'FAILED', int(time.time() - t0))]
        ctl_write(L)
        return 0
    if part in ('c2_59', 'c2_31'):
        dq = 59 if part == 'c2_59' else 31
        st, bands, z, top = lowest_pair(dq, t_end)
        if st == 'BUDGET':
            print('### call `controls %s` again' % part)
            return 3
        if dq == 59:
            rec = record_pair_59()
            ok = st == 'FOUND' and abs(float(z['re']) - rec[0]) < 1e-6 and abs(float(z['im']) - rec[1]) < 2e-6
            L = ['## (C-2) -59 (%s): the tool`s lowest pair %s ; data/b755_list_59.txt`s first off-line row height %d, real part %.4f ; EQUAL at 1e-6: %s ; ratio %s ; (C-2) -59 %s' % (
                utc(), ('height %d, real part %.4f' % (round(float(z['im'])), float(z['re']))) if z else st, round(rec[1]), rec[0], 'YES' if ok else 'NO',
                ('%.2f' % (float(z['im']) / math.sqrt(59))) if z else '-', 'AS WANTED' if ok else 'FAILED')]
        else:
            ok = st == 'FOUND' and all(b['complete'] for b in bands)
            L = ['## (C-2) -31 (%s): no certified list at -31 in the relay; the tool`s own bands from height 2, %d, each COMPLETE: %s ; its lowest pair %s ; ratio %s ; (C-2) -31 %s' % (
                utc(), len(bands), all(b['complete'] for b in bands), ('height %d, real part %.4f' % (round(float(z['im'])), float(z['re']))) if z else st,
                ('%.2f' % (float(z['im']) / math.sqrt(31))) if z else '-', 'AS WANTED' if ok else 'FAILED')]
        ctl_write(L)
        return 0
    if part == 'c3c4':
        L = []
        okk = True
        for dq, want in ((24, 14.70), (15, 12.4)):
            kept, allm, imr = dips(lambda t: q_at(dq, t, 1), float(T_START), want + 3.0, -1.0)
            td = kept[0] if kept else None
            ok = td is not None and abs(td[0] - want) < 0.05
            okk = okk and ok
            L.append('## (C-3) -%d, level 1, q = zeta_K / (L(s, chi_%d) L(s, chi_%d)) (%s): the lowest dip in (-1, 0) %s ; wanted near %.2f: %s ; max |Im q/Re q| %.1e' % (
                dq, GENUS[dq][0], GENUS[dq][1], utc(), ('height %.2f, value %.2f' % td) if td else 'NONE', want, 'YES' if ok else 'NO', imr))
        planted = lambda t: (-2.5 + 0.2 * (t - 10.0) ** 2 if abs(t - 10.0) < 3 else -0.7 + 0.0 * t, 0.0)
        kept, allm, imr = dips(planted, 5.0, 15.0, -2.0)
        ok4 = (not kept) and any(v < -2 for _t, v in allm)
        L.append('## (C-4) a planted quotient with its one minimum at -2.5 (height 10): minima found %d, of value below -2 %d ; dips in (-2, 0) %d -- no pair: %s' % (
            len(allm), sum(1 for _t, v in allm if v < -2), len(kept), 'YES' if ok4 else 'NO'))
        L.append('## (C-3) %s ; (C-4) %s' % ('AS WANTED' if okk else 'FAILED', 'AS WANTED' if ok4 else 'FAILED'))
        ctl_write(L)
        return 0
    if part == 'c5':
        L, okk = [], True
        X = 20000
        for dq in FIELDS:
            carry_engine(dq)
            c = (1 + dq) // 4
            r = {}
            ymax = int(math.isqrt(4 * X // dq)) + 2
            for y in range(-ymax, ymax + 1):
                rem = X - dq * y * y / 4.0
                if rem < 0:
                    continue
                w = math.sqrt(rem) + 2
                for x in range(int(math.floor(-y / 2.0 - w)), int(math.ceil(-y / 2.0 + w)) + 1):
                    qv = x * x + x * y + c * y * y
                    if 0 < qv <= X:
                        r[qv] = r.get(qv, 0) + 1
            RX = sum(r.values())
            res = []
            for im_ in ('0.0', '10.0', '40.0'):
                ctx.prec = CERT.PREC
                s = acb(arb('2.4'), arb(im_))
                zz = CERT.zq(s, CERT.PREC)
                tot = acb(0)
                for n, v in r.items():
                    tot += v * acb(n) ** (-s)
                sq = arb(dq).sqrt()
                A, B = 8 / sq, 2 + 4 / sq
                sg = arb('2.4')
                Xa = arb(X)
                tail = (A * Xa + B * Xa.sqrt() + 1 - RX) * Xa ** (-sg) + A * sg * Xa ** (1 - sg) / (sg - 1) + B * sg * Xa ** (arb(1) / 2 - sg) / (2 * sg - 1)
                tb = arb(0, tail.upper())
                ser = tot + acb(tb, tb)
                res.append(bool(zz.overlaps(ser)))
            okk = okk and all(res)
            L.append('  (C-5) -%d, the form (1, 1, %d), Re s = 2.4, Im s = 0, 10, 40: the engine against the series to %d with its tail: OVERLAP %s' % (dq, c, X, res))
        L = ['## (C-5) (%s): the engine at the thirteen against the form`s Dirichlet series' % utc()] + L + ['## (C-5) %s' % ('AS WANTED' if okk else 'FAILED')]
        ctl_write(L)
        return 0
    print('controls: c1 | c2_31 | c2_59 | c3c4 | c5')
    return 2


# ================================================================================ THE PRICE, THE SCORE
def price(*a):
    if not free_ok():
        return 6
    p = os.path.join(D, 'b789_lowest_pair_price.txt')
    if os.path.exists(p):
        sys.exit('data/b789_lowest_pair_price.txt STANDS')
    carry_engine(907)
    t0 = time.time()
    r = run_band(T_START, '12', t0 + BUDGET)
    sec = time.time() - t0
    U = units()
    b = band_row(U, T_START)
    L = ['b789 -- (R399)(4) PART C, THE PRICE: one band at -907 timed before the share is set against the thirteen fields, under the registration '
         'data/b789_registration_lowest_pair_c3.txt (committed alone at 7b3298b1), by tools/b789_lowest_pair.py `price` (%s)' % utc(), '',
         '  the band [2, 12] at -907: %s ; N %s, on-line %s, off-line %s ; %.0f s, %.1f s per unit of height' % (
             'COMPLETE' if (b and b['complete']) else r if isinstance(r, str) else 'NOT COMPLETE', b and b['N'], b and b['on'], b and b['off'], sec, sec / 10.0),
         '  the thirteen searches stop at 6 sqrt|D|, 1,492 units of height in all (data/b789_misses.txt (4)); at this band`s rate the whole search would take %.1f hours; '
         'the share is four hours and (3)(d) stops the run at the field it is in' % (1492 * sec / 10.0 / 3600)]
    with io.open(p, 'x', encoding='utf-8', newline=NL) as f:
        f.write(NL.join(L) + NL)
    print(NL.join(L))
    return 0


def score(*a):
    rows = [l for l in io.open(OUT, encoding='utf-8') if l.startswith('field -')]
    fin = [l for l in rows if '| FINISHED |' in l]
    ratios, hs, ds, zeta_par = [], [], [], 0
    for l in fin:
        dq = int(l.split('|')[0].split('-')[1])
        h = int(l.split('height ')[1].split(',')[0])
        rr = float(l.split('ratio ')[1].split(' ')[0])
        ratios.append((dq, rr))
        hs.append(h)
        ds.append(dq)
        if 'CORRESPOND |' in l and 'DO NOT' not in l and 'a zero of zeta' in l:
            zeta_par += 1
    beyond = [l for l in rows if 'BEYOND REACH' in l]
    in_band = sum(1 for _d, rr in ratios if 2.8 <= rr <= 3.8)
    corr_n = sum(1 for l in fin if 'CORRESPOND |' in l and 'DO NOT' not in l)

    def rank(x):
        o = sorted(range(len(x)), key=lambda i: x[i])
        rk = [0] * len(x)
        for k, i in enumerate(o):
            rk[i] = k + 1
        return rk
    rho = None
    if len(hs) >= 2:
        a_, b_ = rank(hs), rank(ds)
        n = len(hs)
        rho = 1 - 6 * sum((a_[i] - b_[i]) ** 2 for i in range(n)) / (n * (n * n - 1))
    print('fields finished %d ; beyond reach %d ; (i) in [2.8, 3.8] %d (falsifier: ten or fewer) ; (ii) Spearman %s ; (iii) a zero of zeta a parent %d of %d corresponding (falsifier: six or fewer)' % (
        len(fin), len(beyond), in_band, ('%.3f' % rho) if rho is not None else '-', zeta_par, corr_n))
    print('ratios', ratios)
    return 0


ROUTES = dict(field=lambda d, *a: field(int(d), *a), controls=controls, price=price, score=score)

if __name__ == '__main__':
    fn = ROUTES.get(sys.argv[1] if len(sys.argv) > 1 else '')
    if fn is None:
        print('usage: b789_lowest_pair.py controls <c1|c2_31|c2_59|c3c4|c5> | price | field <|D|> | score')
        sys.exit(2)
    sys.exit(fn(*sys.argv[2:]) or 0)
