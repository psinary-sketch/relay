# -*- coding: utf-8 -*-
"""tools/b773_rcurve.py -- b773, (R383)(5) [G9]: THE RERUN OF ENTRY (av), W-ORD-RCURVE-RERUN, entered as a control and not as a test:
the protocol of phase1.5/rcurve/R_CURVE_CRITERION.md :278 to :283 as printed. For each of the first 30 zeros, the R-curve through it tracked
by Newton iteration on Re xi(sigma + i t_R) = 0; sigma sampled from 0.51 to 0.99 in steps of 0.02; xi, xi' and xi'/xi computed at 50
digits by mpmath; at each sample point the sign of beta = Im xi', the sign of Re(xi'/xi) and the sign of V' = |xi'|^2 / beta (the paper's
Monotonicity Formula, :64) read; the counts of zeros, of curves and of points banked, with each exception at its point.

THE TWO FORMS: the paper prints xi as pi^(-s/2) Gamma(s/2) zeta(s) at :19, and its completion factor with s(s-1)/2 at :138 (and the P22
report at :61); the criterion of Lagarias it cites (:54) is stated for the entire xi. The run takes each form as printed, the entire
xi = s(s-1)/2 pi^(-s/2) Gamma(s/2) zeta(s) and the form of :19, and banks each; the verdict reads both.

THE TRACKING: from the zero (sigma 1/2, t = gamma_k, mpmath's zetazero at 50 digits), sigma stepped by 0.01 (the samples the odd
hundredths 0.51 to 0.99), each step predicted by the slope t' = alpha / beta (:72) and settled by Newton in t on Re F = 0
(t <- t + Re F / Im F'), to a step beneath 1e-40; the internal step is the tracking's and no sample.

Written by the Write tool and committed before its run (N2); its readers from tools/b773_errata.py and tools/b773_orders.py, imported and
not copied. No PLACE-papers file is written; the papers are read at HEAD through the readers.

  g9 dry|write   THE WRITE: data/b773_rcurve_rerun.txt (committed alone); the [G9] section of data/b773_fact_items_read.txt and its json.

THE SENTENCE FOR EACH OUTCOME (entry (av)): no exception: RERUN HELD with the three counts; an exception: EXCEPTION with the point, and the
act stops for the author; the run not completed: NOT RUN with the reason. A control not as wanted holds the write.
"""
import json
import os
import subprocess
import sys
import time

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b773_worklist as K   # noqa: E402
import b773_errata as E     # noqa: E402
import b773_orders as O3    # noqa: E402

ACT, NL, PP = 'b773', '\n', K.PP
ENTRIES, ENTRIES_SHA = os.path.join(D, 'b773_entries.txt'), 'd55b0c906c4339f2'
OT, MONO = 'OPEN_TRAILS.md', 'day1/A_Place_to_Stand.md'
RC, P22 = 'phase1.5/rcurve/R_CURVE_CRITERION.md', 'phase1.5/rcurve/P22_REPORT.md'
BANK = os.path.join(D, 'b773_rcurve_rerun.txt')
FBANK, FJSON = os.path.join(D, 'b773_fact_items_read.txt'), os.path.join(D, 'b773_fact_items_read.json')
PP_BEFORE, RELAY_BEFORE = 'f7d3d4ed', '61dbbbce'   # ### [G8]'s commits (steps 36, 37): N3, [G8] committed before [G9]
ORDER, LEFT = 'W-ORD-RCURVE-RERUN', 'W-ORD-ANNEX-D-SINGLE-ZERO'
NZ, DPS, TOL = 30, 50, 40
SAMPLES = [51 + 2 * i for i in range(25)]   # ### sigma in hundredths: 0.51, 0.53, ..., 0.99 (:281)
MONO_LINES = (40, 315, 319, 692, 1410, 1450, 1456, 1792, 1846)   # ### entry (av)'s nine lines of the pushed file
PLANTS = (('0.15', '0.2'), ('0.15', '-0.15'))   # ### beside, not gating: an off-line pair 1/2 +- a +- i(gamma_1 + db)


def mp():
    import mpmath as M
    M.mp.dps = DPS
    return M


def forms(M):
    LOGPI = M.log(M.pi)

    def lam19(s):
        G = M.power(M.pi, -s / 2) * M.gamma(s / 2)
        z, zp = M.zeta(s), M.zeta(s, 1, 1)
        return G * z, G * (z * (-LOGPI / 2 + M.digamma(s / 2) / 2) + zp)

    def xi(s):
        L, Lp = lam19(s)
        q = s * (s - 1) / 2
        return q * L, (2 * s - 1) / 2 * L + q * Lp
    return (('xi', 'the entire xi, s(s-1)/2 pi^(-s/2) Gamma(s/2) zeta(s) (:138, P22 :61; the criterion of :54)', xi),
            ('lam19', 'the form of :19, pi^(-s/2) Gamma(s/2) zeta(s)', lam19))


def planted(M, F, zs):
    def g(s):
        f, fp = F(s)
        P, Pp = M.mpf(1), M.mpf(0)
        for z in zs:
            Pp = Pp * (s - z) + P
            P = P * (s - z)
        return f * P, fp * P + f * Pp
    return g


def track(M, F, gamma):
    """### the R-curve from the zero 1/2 + i gamma: each sample point as a dict, the tracking's own figures beside"""
    t = M.mpf(gamma)
    a, b = M.mpf(0), M.mpf(1)
    out, worst_it, conv = [], 0, True
    tol = M.mpf(10) ** -TOL
    for j in range(1, 50):
        sig = M.mpf(50 + j) / 100
        if j > 1:
            t = t + (a / b) / 100
        ok = False
        for it in range(1, 61):
            f, fp = F(M.mpc(sig, t))
            dt = f.real / fp.imag
            t = t + dt
            if abs(dt) < tol:
                ok = True
                break
        worst_it = max(worst_it, it)
        conv = conv and ok
        f, fp = F(M.mpc(sig, t))
        a, b = fp.real, fp.imag
        if 50 + j in SAMPLES:
            V = f.imag
            L = fp / f
            out.append(dict(sig=sig, t=t, beta=b, ReL=L.real, ImL=L.imag, Vp=abs(fp) ** 2 / b, V=V, ok=ok,
                            res=abs(f.real) / abs(fp), bv=abs(b - V * L.real) / abs(b)))
    return out, worst_it, conv


def check(M, pts):
    """### the protocol's three conditions at each point: beta keeps the sign it has at sigma 0.51; Re(xi'/xi) > 0; V' keeps its sign"""
    if not pts:
        return [('-', 'no point')]
    s0, v0 = M.sign(pts[0]['beta']), M.sign(pts[0]['Vp'])
    ex = []
    for p in pts:
        for w, bad in (('beta changes sign', p['beta'] == 0 or M.sign(p['beta']) != s0),
                       ('Re(xi`/xi) not positive', not p['ReL'] > 0),
                       ('V` changes sign', M.sign(p['Vp']) != v0)):
            if bad:
                ex.append((p['sig'], w))
    return ex


def is_ancestor(repo, c):
    r = subprocess.run(['git', '-C', repo, 'merge-base', '--is-ancestor', c, 'HEAD'], capture_output=True)
    return r.returncode == 0


def g9(mode):
    from standing import orders as O
    t_start = time.time()
    M = mp()
    with open(ENTRIES, 'rb') as f:
        eb = f.read()
    pp_head = E.git(PP, 'rev-parse', 'HEAD').strip()
    relay_head = E.git(RELAY, 'rev-parse', 'HEAD').strip()
    chain = list(K.PP_CHAIN)
    base_o = E.at_head(OT)
    src = E.source()
    rows = []

    def prow(group, item, where, path, ln, anchor, kind='s'):
        v, how, line = O3.read_one(src, item, where, path, ln, anchor, kind)
        rows.append(dict(group=group, item=item, where=where, path=path, line=ln, anchor=anchor, verdict=v, how=how, line_text=line))
        return v
    # ### the entry and the lines it names
    prow('av', 'entry', 'relay', 'data/b773_entries.txt', 99, '(av) W-ORD-RCURVE-RERUN, ENTERED')
    for n in MONO_LINES:
        prow('av', 'the monograph', 'pp', MONO, n, '25,000')
    ML = src('pp', MONO) or []
    ten = [n for n in MONO_LINES if n <= len(ML) and '10,000' in ML[n - 1]]
    prow('av', 'the record`s run', 'pp', RC, 274, '30-zero / 25,000-point run at 50-digit precision')
    prow('av', 'the curves`s values', 'pp', RC, 281, 'giving approximately 25 sample points per R-curve')
    prow('av', 'the points', 'pp', RC, 285, 'Total sample points: approximately 25,000 across 30 R-curves.')
    prow('av', 'P22 prints no count of points', 'pp', P22, 0, 'points', 'x')
    # ### the protocol as printed
    prow('protocol', 'the zeros', 'pp', RC, 278, 'For each of the first 30 zeros:')
    prow('protocol', 'Newton', 'pp', RC, 280, 'Track R-curves by Newton iteration on $\\mathrm{Re}(\\xi(\\sigma + i t_R)) = 0$')
    prow('protocol', 'sigma', 'pp', RC, 281, 'Sample $\\sigma$ from $0.51$ to $0.99$ in steps of $0.02$')
    prow('protocol', 'precision', 'pp', RC, 282, 'Compute $\\xi$, $\\xi\'$, $\\xi\'/\\xi$ at 50-digit precision using mpmath')
    prow('protocol', 'the signs', 'pp', RC, 283, 'Verify $\\beta$ sign maintenance, $\\mathrm{Re}(\\xi\'/\\xi) > 0$, $V\'$ constant sign')
    # ### the definitions the protocol reads
    prow('defs', 'xi at :19', 'pp', RC, 19, '\\xi(s) = \\pi^{-s/2} \\Gamma(s/2) \\zeta(s)')
    prow('defs', 'the completion factor at :138', 'pp', RC, 138, '\\pi^{-s/2} \\Gamma(s/2) \\cdot s(s-1)/2')
    prow('defs', 'the completion factor in P22', 'pp', P22, 61, 'log(π^{-s/2}Γ(s/2)·s(s−1)/2)')
    prow('defs', 'the criterion of Lagarias', 'pp', RC, 54, 'RH is equivalent to $\\mathrm{Re}(\\xi\'/\\xi) > 0$ for all $s$ in')
    prow('defs', 'the R-curves', 'pp', RC, 40, 'The R-curves are the connected components of $\\{\\mathrm{Re}\\,\\xi = 0\\}$ that pass through nontrivial zeros')
    prow('defs', 'V', 'pp', RC, 50, 'V_k(\\sigma) = \\mathrm{Im}\\,\\xi(\\sigma + i t_k(\\sigma))')
    prow('defs', 'the Monotonicity Formula', 'pp', RC, 64, 'V_k\'(\\sigma) = \\frac{|\\xi\'(s(\\sigma))|^2}{\\beta_k(\\sigma)}')
    prow('defs', 'alpha and beta', 'pp', RC, 70, 'Writing $\\xi\'(s) = \\alpha + i\\beta$')
    prow('defs', 'the slope', 'pp', RC, 72, 't_k\'(\\sigma) = \\alpha / \\beta')
    prow('defs', 'the Beta-V Identity', 'pp', RC, 82, '\\beta_k = V_k \\cdot \\mathrm{Re}')
    prow('defs', 'the convention', 'pp', RC, 104, 'taking the convention that the R-curve enters the right half from the zero in the direction of increasing $V$')
    # ### the zeros
    zeros = [M.zetazero(k) for k in range(1, NZ + 1)]
    gam = [z.imag for z in zeros]
    FORMS = forms(M)
    run = {}
    for key, _desc, F in FORMS:
        curves = []
        for k in range(1, NZ + 1):
            g = gam[k - 1]
            f0, fp0 = F(zeros[k - 1])
            pts, wit, conv = track(M, F, g)
            ex = check(M, pts)
            vs = [p['V'] for p in pts]
            mono = all((vs[i + 1] - vs[i]) * M.sign(pts[0]['Vp']) > 0 for i in range(len(vs) - 1))
            lo = min(range(len(pts)), key=lambda i: pts[i]['ReL'])
            gap = min(([gam[k - 1] - gam[k - 2]] if k > 1 else []) + ([gam[k] - gam[k - 1]] if k < NZ else []))
            curves.append(dict(k=k, gamma=g, pts=pts, ex=ex, conv=conv, it=wit, mono=mono, start=abs(f0) / abs(fp0),
                               minReL=pts[lo]['ReL'], minReL_at=pts[lo]['sig'], exc=max(abs(p['t'] - g) for p in pts),
                               gap=gap, res=max(p['res'] for p in pts), bv=max(p['bv'] for p in pts),
                               sign=int(M.sign(pts[0]['beta']))))
        run[key] = curves
    # ### beside, not gating: the planted off-line pair, the entire xi's tracker and checker unchanged
    beside = []
    xiF = FORMS[0][2]
    for a_, db in PLANTS:
        a, bb = M.mpf(a_), gam[0] + M.mpf(db)
        zs = [M.mpc(M.mpf(1) / 2 + a, bb), M.mpc(M.mpf(1) / 2 - a, bb), M.mpc(M.mpf(1) / 2 + a, -bb), M.mpc(M.mpf(1) / 2 - a, -bb)]
        pts, _wit, conv = track(M, planted(M, xiF, zs), gam[0])
        ex = check(M, pts)
        near = min(abs(M.mpc(p['sig'], p['t']) - zs[0]) for p in pts)
        beside.append(dict(a=a_, db=db, b=bb, n=len(pts), ex=len(ex), conv=conv, near=near))
    # ### the checker's planted samples, through the same check()
    base = [dict(beta=M.mpf(1), ReL=M.mpf(2), Vp=M.mpf(3), sig=M.mpf(51 + 2 * i) / 100) for i in range(25)]

    def plant(field, val, at=12):
        q = [dict(p) for p in base]
        q[at][field] = val
        return check(M, q)
    plants = [('clean', check(M, base), 0), ('beta flipped at one point', plant('beta', M.mpf(-1)), 1),
              ('Re(xi`/xi) zero at one point', plant('ReL', M.mpf(0)), 1), ('V` flipped at one point', plant('Vp', M.mpf(-3)), 1)]
    plants_ok = all(len(got) == want for _w, got, want in plants)
    secs = time.time() - t_start
    # ### the counts and the verdict
    allex = [(key, c['k'], s, w) for key in run for c in run[key] for s, w in c['ex']]
    npts = {key: sum(len(c['pts']) for c in run[key]) for key in run}
    ncur = {key: len(run[key]) for key in run}
    conv_all = all(c['conv'] for key in run for c in run[key])
    verdict = ('EXCEPTION' if allex else 'RERUN HELD') if conv_all else 'NOT RUN'
    # ### the controls
    nag = sum(1 for r in rows if r['verdict'] == 'AGREES')
    ob = dict(O.read(base_o.split(NL)))
    st = (ob.get(ORDER) or {}).get('status')
    import mpmath as MM
    ctl = [('the entries at their amended bytes (sha256 %s), LF' % ENTRIES_SHA, E.sha(eb)[:16] == ENTRIES_SHA and b'\r' not in eb),
           ('the papers` HEAD %s, [G8]`s commit %s the last of the worklist`s PP_CHAIN (%s); the relay`s [G8] side %s an ancestor of HEAD %s '
            '(N3)' % (pp_head[:8], PP_BEFORE, chain[-1][1] if chain else 'none', RELAY_BEFORE, relay_head[:8]),
            pp_head.startswith(PP_BEFORE) and bool(chain) and chain[-1][1] == PP_BEFORE and is_ancestor(RELAY, RELAY_BEFORE)),
           ('the named lines read %d, AGREE %d' % (len(rows), nag), nag == len(rows)),
           ('entry (av)`s nine lines each hold 25,000, four of them 10,000 (%s)' % ', '.join(':%d' % n for n in ten), len(ten) == 4),
           ('mpmath %s at %d digits throughout (mp.dps %d)' % (MM.__version__, DPS, MM.mp.dps), MM.mp.dps == DPS),
           ('the zeros: %d, increasing, gamma_1 %s, gamma_30 %s, each a zero of both forms (|F|/|F`| at the zero at most %s)' % (
               len(gam), M.nstr(gam[0], 12), M.nstr(gam[-1], 12), M.nstr(max(c['start'] for key in run for c in run[key]), 3)),
            len(gam) == NZ and all(gam[i] < gam[i + 1] for i in range(NZ - 1)) and abs(gam[0] - M.mpf('14.134725141734693790')) < M.mpf(10) ** -15
            and max(c['start'] for key in run for c in run[key]) < M.mpf(10) ** -40),
           ('each curve tracked to every sample, Newton settling beneath 1e-%d (most iterations at a step %d)' % (
               TOL, max(c['it'] for key in run for c in run[key])), conv_all),
           ('each sample on Re F = 0: |Re F|/|F`| at most %s' % M.nstr(max(c['res'] for key in run for c in run[key]), 3),
            max(c['res'] for key in run for c in run[key]) < M.mpf(10) ** -35),
           ('the Beta-V Identity (:82) at each sample: |beta - V Re(F`/F)|/|beta| at most %s' % M.nstr(
               max(c['bv'] for key in run for c in run[key]), 3), max(c['bv'] for key in run for c in run[key]) < M.mpf(10) ** -35),
           ('each curve stays within half the gap to its neighbouring zeros (no curve taken for another)',
            all(c['exc'] < c['gap'] / 2 for key in run for c in run[key])),
           ('the counts: %s' % ' ; '.join('%s zeros %d, curves %d, points %d' % (key, NZ, ncur[key], npts[key]) for key in run),
            all(ncur[key] == NZ and npts[key] == NZ * len(SAMPLES) for key in run)),
           ('the checker`s planted samples through check(): %s' % ', '.join('%s %d' % (w, len(got)) for w, got, _n in plants), plants_ok),
           ('%s at the papers` HEAD by tools/standing/orders.py`s rule: %s (no line written by [G9])' % (ORDER, st), st == 'OPEN')]
    # ### the bank
    def fx(x, n=12):
        return M.nstr(x, n)
    Bk = ['%s -- (R383)(5) [G9]: THE RERUN OF ENTRY (av), %s, ENTERED AS A CONTROL AND NOT AS A TEST: THE PROTOCOL OF %s :278 TO :283 AS '
          'PRINTED (%s; mpmath %s at %d digits; the papers` HEAD %s; the relay`s HEAD %s)' % (
              ACT, ORDER, RC, E.utc(), MM.__version__, DPS, pp_head[:8], relay_head[:8]), '',
          '### written by tools/b773_rcurve.py g9, committed before its run (N2); this bank committed alone ((R383)(5) [G9]). The run computes no',
          '### figure the record lacks: it reproduces a computation whose result the record states, entered as a control and not as a test (entry (av)).',
          '', '## THE PROTOCOL AS PRINTED, AND THE LINES ENTRY (av) NAMES: [item] where | file :line | "the anchor" | verdict, how']
    for r in rows:
        Bk.append('  (%s) [%s] %s | %s :%s | "%s" | %s, %s' % (r['group'], r['item'], r['where'], r['path'], r['line'] or '-', r['anchor'],
                                                         r['verdict'], r['how']))
        if r['line_text'] is not None:
            n, _w = E.screened(r['line_text'])
            Bk.append('     THE LINE AS IT STANDS: %s' % ('<withheld: the screens flag it>' if n else r['line_text'].strip()[:400]))
    Bk += ['', '## THE RUN AS DONE',
           '  the zeros: mpmath`s zetazero(1) to zetazero(30) at %d digits; gamma_1 %s ; gamma_30 %s' % (DPS, fx(gam[0], 20), fx(gam[-1], 20)),
           '  the forms: %s' % ' ; '.join('%s: %s' % (k, d) for k, d, _F in FORMS),
           '  xi`, by xi` = xi (1/s + 1/(s-1) - log(pi)/2 + psi(s/2)/2 + zeta`/zeta), each term at 50 digits (mpmath`s zeta with its derivative, '
           'gamma and digamma); the form of :19 without the first two terms',
           '  the tracking: sigma from 1/2 by 0.01, the slope t` = alpha/beta (:72) predicting each step, Newton in t (t <- t + Re F / Im F`) '
           'to a step beneath 1e-%d; the samples at sigma 0.51, 0.53, ..., 0.99, %d on each curve (:281)' % (TOL, len(SAMPLES)),
           '  at each sample: beta = Im F`; Re(F`/F); V = Im F; V` = |F`|^2/beta (:64); the conditions of :283 read as: beta keeps the sign it '
           'has at sigma 0.51 and is not 0; Re(F`/F) > 0; V` keeps the sign it has at sigma 0.51',
           '  the orientation: the sign of beta at sigma 0.51 printed for each curve; by the convention of :104 a curve whose beta starts '
           'negative is read with V and beta negated, which leaves each of the three conditions as it is',
           '  the time of the run: %.0f s' % secs]
    for key, desc, _F in FORMS:
        Bk += ['', '## THE CURVES, %s (%s): k | gamma_k | points | the sign of beta at 0.51 | min Re(F`/F) at sigma | max |t_R - gamma_k| / '
               'gamma_k | V monotone across the samples | exceptions' % (key, desc)]
        for c in run[key]:
            Bk.append('  %2d | %s | %d | %s | %s at %s | %.3e | %s | %d' % (
                c['k'], fx(c['gamma'], 16), len(c['pts']), '+' if c['sign'] > 0 else '-', fx(c['minReL'], 8), fx(c['minReL_at'], 3),
                float(c['exc'] / c['gamma']), 'yes' if c['mono'] else 'NO', len(c['ex'])))
    Bk += ['', '## THE EXCEPTIONS, EACH AT ITS POINT: form | k | sigma | the condition']
    Bk += ['  %s | %d | %s | %s' % (key, k, fx(s, 3), w) for key, k, s, w in allex] or ['  NONE']
    Bk += ['', '## BESIDE, NOT GATING: THE SAME TRACKER AND CHECKER AT A FUNCTION WITH A PLANTED OFF-LINE PAIR',
           '  g = xi times the four factors (s - z), z at 1/2 +- a +- i b, b near gamma_1: g is real on the line and symmetric under s -> 1 - s, '
           'and has the pair off the line; the curve tracked from the line zero gamma_1 of g']
    for b_ in beside:
        Bk.append('  a %s, b gamma_1 %s %s: points %d, tracked %s, exceptions %d, the nearest sample %s from the planted zero 1/2 + a + i b' % (
            b_['a'], '+' if not b_['db'].startswith('-') else '-', b_['db'].lstrip('-'), b_['n'], 'yes' if b_['conv'] else 'NO', b_['ex'],
            fx(b_['near'], 4)))
    if all(b_['ex'] == 0 for b_ in beside):
        Bk.append('  THE READING, the seat`s: at these two placements the curve from the line zero does not reach the planted pair, and the '
                  'three conditions hold along it; the protocol reads the curves from the zeros on the line, so a pass is a pass of the '
                  'curves read, entered as a control as entry (av) enters it.')
    else:
        Bk.append('  THE READING, the seat`s: at %d of the two placements the checker finds an exception on the curve from the line zero.' % (
            sum(1 for b_ in beside if b_['ex'])))
    Bk += ['', '## THE CONTROLS'] + ['  %-150s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    Bk += ['', '## THE POINTS: form | k | sigma | t_R | Re(F`/F) | the sign of beta | the sign of V`']
    for key, _d, _F in FORMS:
        for c in run[key]:
            for p in c['pts']:
                Bk.append('  %s | %d | %s | %s | %s | %s | %s' % (key, c['k'], fx(p['sig'], 3), fx(p['t'], 16), fx(p['ReL'], 10),
                                                               '+' if p['beta'] > 0 else '-', '+' if p['Vp'] > 0 else '-'))
    head = ('ZEROS %d ; CURVES %d ; POINTS %d, ON EACH OF THE TWO FORMS' % (NZ, ncur['xi'], npts['xi']) if ncur['xi'] == ncur['lam19'] and
            npts['xi'] == npts['lam19'] else 'ZEROS %d ; CURVES %s ; POINTS %s' % (NZ, ncur, npts))
    Bk += ['', '## THE PAPER`S FIGURE BESIDE: 25,000 sample points (%s :285; %s at nine lines); the run as printed at :278 to :283 gives %d '
           'points on each form' % (RC, MONO, npts['xi'])]
    Bk += ['', '### ### **[G9] %s ; %s ; EXCEPTIONS %d ; CONTROLS %d OF %d AS WANTED.**' % (
        verdict, head, len(allex), sum(1 for _w, o in ctl if o), len(ctl))]
    btext = NL.join(Bk) + NL
    ok = all(o for _w, o in ctl)
    I = E.ids()
    idn = E.idcount(btext, I)
    scr, wr = E.screened(btext)
    ok2 = idn == 0 and scr == 0 and wr == 'READ' and btext.count(LEFT) == 0
    P = ['', '## [G9] THE RERUN OF ENTRY (av), READ %s by tools/b773_rcurve.py g9; the papers` repository at HEAD %s' % (E.utc(), pp_head[:8]),
         '### kinds: s a phrase of the line (relay exactly; papers normalised); x absent from the file', '', '## THE CONTROLS']
    P += ['  %-150s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    P += ['  %-150s %s' % ('the bank: the author`s identifiers %d, the card`s screens %d (the [Q] word %s), the order [G3] left out %d' % (
        idn, scr, wr, btext.count(LEFT)), 'AS WANTED' if ok2 else 'NOT AS WANTED')]
    P += ['', '## THE ROWS: group | [item] where | file :line | "the anchor" | verdict, how']
    for r in rows:
        P.append('  (%s) [%s] %s | %s :%s | "%s" | %s, %s' % (r['group'], r['item'], r['where'], r['path'], r['line'] or '-', r['anchor'],
                                                        r['verdict'], r['how']))
    P += ['', '## THE OUTCOME: %s ; %s ; EXCEPTIONS %d ; the bank data/b773_rcurve_rerun.txt' % (verdict, head, len(allex))]
    P += ['', '### ### **[G9] THE NAMED LINES: READ %d ; AGREE %d ; NOT AS NAMED %d ; NOT FOUND %d ; %s ; %s ; EXCEPTIONS %d ; CONTROLS %d OF '
          '%d AS WANTED ; %s.**' % (len(rows), nag, sum(1 for r in rows if r['verdict'] == 'NOT AS NAMED'),
                                    sum(1 for r in rows if r['verdict'] == 'NOT FOUND'), verdict, head, len(allex),
                                    sum(1 for _w, o in ctl if o) + (1 if ok2 else 0), len(ctl) + 1,
                                    ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok and ok2 else 'HELD')]
    sect = NL.join(P) + NL
    print(NL.join(Bk[:Bk.index('## THE POINTS: form | k | sigma | t_R | Re(F`/F) | the sign of beta | the sign of V`')]))
    print('## THE POINTS: %d lines, not printed here' % (npts['xi'] + npts['lam19']))
    print(sect)
    if mode == 'dry':
        return 0 if ok and ok2 else 1
    if not (ok and ok2):
        E.die('A CONTROL NOT AS WANTED')
    if os.path.exists(BANK):
        E.die('%s STANDS ALREADY' % os.path.basename(BANK))
    fb = open(FBANK, encoding='utf-8').read()
    fj = json.load(open(FJSON, encoding='utf-8'))
    if '## [G9] ' in fb or 'G9' in fj.get('groups', {}):
        E.die('THE READ BANK HOLDS A [G9] SECTION ALREADY')
    if E.idcount(sect, I) or E.screened(sect)[0]:
        E.die('AN IDENTIFIER, THE ACCOUNT OR A SCREENED LINE IN THE BANK`S SECTION')
    E.put(BANK, btext)
    E.put(FBANK, fb.rstrip(NL) + NL + sect)
    fj.setdefault('groups', {})['G9'] = dict(
        at=E.utc(), pp_head=pp_head, rows=rows, verdict=verdict, zeros=NZ, curves=ncur, points=npts, exceptions=[[k, n, str(s), w] for k, n, s, w in allex],
        bank=dict(path='data/b773_rcurve_rerun.txt', lines=btext.count(NL), sha256=E.sha(btext)), seconds=round(secs),
        mpmath=MM.__version__, dps=DPS, controls=[[w, o] for w, o in ctl])
    E.put(FJSON, json.dumps(fj, ensure_ascii=False, indent=1) + NL)
    print('written data/b773_rcurve_rerun.txt (%d lines, sha256 %s); the [G9] section of data/b773_fact_items_read.txt and .json' % (
        btext.count(NL), E.sha(btext)[:16]))
    return 0


def main(argv):
    if len(argv) == 2 and argv[0] == 'g9' and argv[1] in ('dry', 'write'):
        return g9(argv[1])
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
