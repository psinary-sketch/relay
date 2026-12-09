"""b791 (R401)(4)(d): THE PLAN AND ITS PRICE, data/b791_family_plan.txt, in the form of data/b730_continuation_plan.txt,
data/b731_logderiv_plan.txt and data/b685_count_plan.txt. Every figure is read from its bank here: the census foot
(data/b791_family_census.txt), the three design points (data/b791_design_points.txt), the four build acts' step and dispatch rows
(data/b730, b731, b733, b735 _steps.json and _dispatch_rows.json, the banked rates), the price table's Lean close (data/b791_price.json),
the statement's runs (data/b791_dispatch_rows.json) and the kernel at the act's branch. The factors by class and tier are the seat's,
unmeasured, printed as such. Nothing is built or dispatched here.

  python -X utf8 -u tools/b791_plan.py [dry]   -- prints, and banks data/b791_family_plan.txt unless `dry`
"""
import calendar, io, json, math, os, re, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
KERNEL = 'D:/SIDE-explicit-formula'
BRANCH_TIP = 'a0202fa4e4820da50a656eab64db6a046ea8f87c'
NAV_FIGURE = 8000   # ### OPEN_TRAILS :17716, the navigator's figure ((R401)(4)(d), part 2 [P](0))
CLASSES = ('FORM-FREE', 'DISCRIMINANT', 'SHAPE', 'BOUND -23', 'OUTSIDE')
# ### the ten groups of (R401)(4)(d), in the order the ruling names them, each with its modules (census rows)
GROUPS = (('1 the lattice and convergence', ['ZQ/Lattice.lean'], 'form'),
          ('2 the theta inversion', ['ZQ/Theta.lean'], 'form'),
          ('3 the continuation', ['ZQ/FEPair.lean', 'ZQ/Continuation.lean'], 'consumer'),
          ('4 the real axis', ['ZQ/RealAxis.lean'], 'form'),
          ('5 growth', ['ZQ/Growth.lean'], 'form'),
          ('6 the bound and the half-plane with no zero', ['ZQ/Bound.lean'], 'form'),
          ('7 the zeros', ['ZQ/Zeros.lean'], 'consumer'),
          ('8 the count', ['ZQ/Count.lean'], 'consumer'),
          ('9 the logarithmic derivative', ['ZQ/LogDeriv.lean'], 'form'),
          ('10 the explicit formula`s contour chain', ['ZQ/EF/Xi.lean', 'ZQ/EF/Landau.lean', 'ZQ/EF/Heights.lean', 'ZQ/EF/Contour.lean',
                                                       'ZQ/EF/Lines.lean', 'ZQ/EF/FullLine.lean', 'ZQ/EF/ZeroSum.lean', 'ZQ/EF/Main.lean'], 'consumer'))
# ### THE SEAT'S FACTORS, UNMEASURED: lines written in the build per census line of each class.
# ### Tier 1 from v0.49; Tiers 2 and 3 as increments over the tier before, in the groups whose proofs rest on the form ('form' groups);
# ### the 'consumer' groups read the strip and the coefficients through the parameters Tier 1 writes, and are carried.
F1 = {'FORM-FREE': 0.0, 'DISCRIMINANT': 1.0, 'SHAPE': 1.0, 'BOUND -23': None, 'OUTSIDE': 0.5}   # BOUND: 1.5 in a 'form' group, 1.0 in a 'consumer'
F1_BOUND = {'form': 1.5, 'consumer': 1.0}
F2 = {'SHAPE': 1.0, 'BOUND -23': 1.0}
F3 = {'SHAPE': 2.0, 'BOUND -23': 2.0}
ACT_RATE_ACTS = ('b730', 'b731', 'b733', 'b735')
ACT_LINES = {'b730': ['ZQ/Lattice.lean', 'ZQ/Theta.lean', 'ZQ/FEPair.lean', 'ZQ/Continuation.lean'],
             'b731': ['ZQ/Bound.lean', 'ZQ/LogDeriv.lean', 'ZQ/Zeros.lean'],
             'b733': ['ZQ/Growth.lean', 'ZQ/Count.lean'],
             'b735': ['ZQ/EF/Xi.lean', 'ZQ/EF/Lines.lean', 'ZQ/EF/Heights.lean', 'ZQ/EF/Contour.lean', 'ZQ/EF/Landau.lean',
                      'ZQ/EF/FullLine.lean', 'ZQ/EF/ZeroSum.lean', 'ZQ/EF/Main.lean']}
# ### the cut: (act, tier, groups or ('increment', groups)); each act one group, or groups of one tier, inside ten hours with its close
CUT = (('T1-a', 1, ['1 the lattice and convergence', '2 the theta inversion', '3 the continuation', '4 the real axis']),
       ('T1-b', 1, ['5 growth', '6 the bound and the half-plane with no zero', '9 the logarithmic derivative']),
       ('T1-c', 1, ['7 the zeros', '8 the count']),
       ('T1-d', 1, ['10a the contour chain`s first half']),
       ('T1-e', 1, ['10b the contour chain`s second half']),
       ('T2', 2, ['1 the lattice and convergence', '2 the theta inversion', '4 the real axis', '5 growth',
                  '6 the bound and the half-plane with no zero', '9 the logarithmic derivative']),
       ('T3-a', 3, ['1 the lattice and convergence', '2 the theta inversion', '4 the real axis']),
       ('T3-b', 3, ['5 growth', '6 the bound and the half-plane with no zero', '9 the logarithmic derivative']))
EF_HALVES = {'10a the contour chain`s first half': ['ZQ/EF/Xi.lean', 'ZQ/EF/Landau.lean', 'ZQ/EF/Heights.lean', 'ZQ/EF/Contour.lean'],
             '10b the contour chain`s second half': ['ZQ/EF/Lines.lean', 'ZQ/EF/FullLine.lean', 'ZQ/EF/ZeroSum.lean', 'ZQ/EF/Main.lean']}


def tsec(s):
    return calendar.timegm(time.strptime(s[:19], '%Y-%m-%dT%H:%M:%S'))


def census_foot():
    L = io.open(os.path.join(D, 'b791_family_census.txt'), encoding='utf-8').read().split('\n')
    rows, at = {}, {}
    for i, l in enumerate(L, 1):
        m = re.match(r'^  (\S+\.lean)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)$', l)
        if m:
            rows[m.group(1)] = dict(zip(CLASSES + ('TOTAL',), [int(x) for x in m.groups()[1:]]))
            at[m.group(1)] = i
    return rows, at


def design_lines():
    L = io.open(os.path.join(D, 'b791_design_points.txt'), encoding='utf-8').read().split('\n')

    def find(pat):
        for i, l in enumerate(L, 1):
            if re.search(pat, l):
                return i, l.strip()
        return None, None
    return dict(one_a=find(r'YIELD \d+ declarations, \d+ lines'), one_b=find(r'^\s+YIELD \d+$'),
                two=find(r'over the \d+ files of Schema/Wide.*YIELD \d+ declarations'), two_b=find(r'\\\.strip\\b.*YIELD \d+ lines'),
                three_pin=find(r'the pin: lake-manifest'), three_ctl=find(r'THE POSITIVE CONTROL'),
                three_j2=find(r'jacobiTheta₂_functional_equation.*YIELD'), three_q=find(r'QuadraticForm.*YIELD'),
                three_ef=find(r'evenKernel_functional_equation\\b" .*YIELD'))


def yld(line):
    """mended forward at its dry ((R401)(2)(w), (y)): the bank line's own yield clause, whole, not a cut of its last characters"""
    m = re.search(r'YIELD \d+[^\[-]*', line)   # ### second mend at its dry: the clause stops before the path, printed once from `tail`
    tail = re.search(r'-- (Mathlib/\S+)$', line)
    return (m.group(0).strip() if m else line[:60]) + ((' -- ' + tail.group(1)) if tail else '')


def rates():
    out = {}
    for a in ACT_RATE_ACTS:
        st = json.load(io.open(os.path.join(D, a + '_steps.json'), encoding='utf-8'))
        st = st if isinstance(st, list) else st.get('rows', [])
        ats = [r.get('at') for r in st if r.get('at')]
        dr = json.load(io.open(os.path.join(D, a + '_dispatch_rows.json'), encoding='utf-8'))
        dr = dr if isinstance(dr, list) else dr.get('rows', [])
        out[a] = dict(first=min(ats), last=max(ats), h=(tsec(max(ats)) - tsec(min(ats))) / 3600.0,
                      dispatches=len([r for r in dr if r.get('kind') == 'dispatch']))
    return out


def statement_runs():
    rows = json.load(io.open(os.path.join(D, 'b791_dispatch_rows.json'), encoding='utf-8'))
    return [r for r in rows if r.get('kind') in ('dispatch', 'read')]


def git(*a):
    return subprocess.run(['git', '-C', KERNEL] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace').stdout


def main(dry):
    foot, foot_at = census_foot()
    dl = design_lines()
    rt = rates()
    pr = json.load(io.open(os.path.join(D, 'b791_price.json'), encoding='utf-8'))
    close_h = pr['close_lean'][0]
    # ---- the act lines and the rates
    act_lines = dict((a, sum(foot[m]['TOTAL'] for m in ms)) for a, ms in ACT_LINES.items())
    lph = dict((a, act_lines[a] / rt[a]['h']) for a in ACT_RATE_ACTS)
    lpd = dict((a, act_lines[a] / rt[a]['dispatches']) for a in ACT_RATE_ACTS)
    lph_lo, lph_hi = min(lph.values()), max(lph.values())
    lpd_lo, lpd_hi = min(lpd.values()), max(lpd.values())
    cap_lines = (10.0 - close_h) * lph_lo
    # ---- the lines per group and tier
    def t1(m, kind):
        r = foot[m]
        return sum(r[c] * F1[c] for c in ('FORM-FREE', 'DISCRIMINANT', 'SHAPE', 'OUTSIDE')) + r['BOUND -23'] * F1_BOUND[kind]

    def inc(m, F):
        r = foot[m]
        return sum(r[c] * F[c] for c in F)
    G = {}
    for name, mods, kind in GROUPS:
        G[name] = dict(mods=mods, kind=kind, t1=sum(t1(m, kind) for m in mods),
                       t2=sum(inc(m, F2) for m in mods) if kind == 'form' else 0.0,
                       t3=sum(inc(m, F3) for m in mods) if kind == 'form' else 0.0,
                       census=sum(foot[m]['TOTAL'] for m in mods))
    for h, mods in EF_HALVES.items():
        G[h] = dict(mods=mods, kind='consumer', t1=sum(t1(m, 'consumer') for m in mods), t2=0.0, t3=0.0, census=sum(foot[m]['TOTAL'] for m in mods))
    tier = dict((k, sum(G[n][k] for n, _m, _k in GROUPS)) for k in ('t1', 't2', 't3'))
    three = tier['t1'] + tier['t2'] + tier['t3']

    def disp(lines):
        return (int(math.ceil(lines / lpd_hi)) if lines else 0, int(math.ceil(lines / lpd_lo)) if lines else 0)

    def hours(lines):
        return (lines / lph_hi, lines / lph_lo)
    runs = statement_runs()
    reads = [r for r in runs if r.get('kind') == 'read']
    fam = [r for r in reads if r.get('item') == 'family']
    built = bool(fam) and fam[-1].get('build_exit') == '0' and fam[-1].get('verdict') == 'KERNEL' and not fam[-1].get('sorry_warnings')
    fam_lines = git('show', BRANCH_TIP + ':SIDEExplicitFormula/Schema/ZQ/Family.lean').count('\n')
    L = []
    A = L.append
    A('b791 -- THE PLAN AND ITS PRICE FOR W-ORD-ZQ-FAMILY, (R401)(4)(d): WRITTEN BY tools/b791_plan.py FROM ITS BANKS; NOTHING OF THE BUILD BEGUN. Pins read: '
      'SIDE-explicit-formula v0.49 (6bd94cbf) and the act`s branch push-b791-family at %s; Mathlib de5ce8a9a66a (the kernel`s pin, data/b791_design_points.txt :%d). '
      'No lean on this host; every module read at the tag by git, the statement built by dispatch.' % (BRANCH_TIP[:8], dl['three_pin'][0]))
    A('')
    A('## (1) THE TARGETS')
    A('  THE STATEMENT, COMPILED AT THIS ACT AS A DEFINITION (SIDEExplicitFormula/Schema/ZQ/Family.lean, %d lines, at %s):' % (fam_lines, BRANCH_TIP[:8]))
    A('    def SIDEExplicitFormula.Schema.ZQFamily.FamilyStatement : Prop := ∀ Q : BinForm, FamilyBody Q')
    A('    FamilyBody Q: ∃ zq Z, FamContinuation Q zq ∧ FamZeros zq Z ∧ (∃ A₀, famHCount Z A₀) ∧ (famR Q 1 ≠ 0 → ∃ c, (∃ σ₁, the logarithmic derivative`s series on σ₁ ≤ Re s) ∧ FamExplicitFormula Q Z c)')
    A('    theorem familyBody_control : FamilyBody control   -- at (1, 1, 6), from the theorems at v0.49; proved at no other form')
    A('  THE BUILD`S TARGETS, ONE PER TIER, EACH A THEOREM OVER THE COMPILED DEFINITION (names the plan`s; none written at this act):')
    A('    family_tier1 : ∀ Q : BinForm, Q.a = 1 → Q.b = 1 → FamilyBody Q          (Tier 1: x² + xy + cy², c ≥ 1, D = 1 − 4c; the control c = 6, the order`s −31 and −55 at c = 8 and c = 14)')
    A('    family_tier2 : ∀ Q : BinForm, Q.a = 1 → Q.b = 0 → FamilyBody Q          (Tier 2: x² + cy², c ≥ 1, D = −4c)')
    A('    family_all   : FamilyStatement                                          (Tier 3: every form (a, b, c))')
    A('  The order`s sentence stands until a target compiles: no sentence says the count and the explicit formula hold for every zeta function of a positive definite binary form.')
    A('')
    A('## (2) THE THREE DESIGN POINTS, EACH ANSWERED IN ONE SENTENCE BESIDE THE PRINTED READ IT RESTS ON')
    A('  ONE: The statement of record is the explicit formula for the forms that represent 1, with the count for every form, written as the hypothesis famR Q 1 ≠ 0 on the logarithmic derivative and the explicit formula alone,'
      ' since the recursion for the coefficients divides by r_Q(1). [data/b791_design_points.txt :%d %s ; :%d the seat`s grounds naming r_Q(1) %s]' % (
          dl['one_a'][0], dl['one_a'][1], dl['one_b'][0], dl['one_b'][1]))
    A('  TWO: The strip is carried as a half-plane that depends on the form, the configuration`s two numbers replaced by a parameter (FamConfig, 1 − edge < Re ρ < edge, and the logarithmic derivative on some σ₁ ≤ Re s),'
      ' since the bound Z_Q(3/2) < 4 is a fact of the control alone. [:%d the Wide directory`s readers of the strip`s two numbers, %s ; :%d every reader of a strip field, %s]' % (
          dl['two'][0], yld(dl['two'][1]), dl['two_b'][0], yld(dl['two_b'][1])))
    A('  THREE: Every tier rests on kernels found at the pin: Tier 1 the even kernel at the shift n/2 and its inversion, Tier 2 the even kernel at the shift 0, Tier 3 the even kernel at the shift nb/(2a) (the inversion stands for every shift in UnitAddCircle)'
      ' with the two-variable theta`s inversion at a complex argument for the second sum; no theta of a general quadratic form stands at the pin, and none is needed. [:%d %s ; :%d %s ; :%d %s ; :%d %s]' % (
          dl['three_ef'][0], 'the inversion, ' + yld(dl['three_ef'][1]), dl['three_j2'][0], 'the two-variable inversion, ' + yld(dl['three_j2'][1]),
          dl['three_q'][0], 'a general form`s theta, ' + yld(dl['three_q'][1]), dl['three_ctl'][0], dl['three_ctl'][1]))
    A('  NO POINT IS LEFT FOR THE BUILD`S OPENING STEP: each is answered from the kernel as it stands and the pin`s Mathlib.')
    A('')
    A('## (3) THE RATES, BANKED: THE FOUR ACTS THAT BUILT THE CONTROL`S MODULES (their step rows first to last, their dispatch rows; lines from the census foot)')
    A('  act   modules                                           lines    hours   dispatches   lines/hour   lines/dispatch')
    for a in ACT_RATE_ACTS:
        A('  %-5s %-48s %6d   %6.2f   %6d       %8.0f     %8.0f' % (a, ', '.join(x.replace('ZQ/', '').replace('.lean', '') for x in ACT_LINES[a])[:48], act_lines[a], rt[a]['h'], rt[a]['dispatches'], lph[a], lpd[a]))
    A('  THE RANGES: %.0f-%.0f lines an hour ; %.0f-%.0f lines a dispatch. THE CLOSE: %.2f h, the Lean close of b785 (data/b791_price.json close_lean).' % (lph_lo, lph_hi, lpd_lo, lpd_hi, close_h))
    A('  THE ACT`S CEILING: an act inside ten hours with its close holds at most %.0f lines at the slower rate ((10 − %.2f) h x %.0f lines an hour).' % (cap_lines, close_h, lph_lo))
    A('  Each of the four acts had a compiled control to follow; the family`s build has the control itself to follow, and the rates are read as its floor and ceiling, not as a bound.')
    A('')
    A('## (4) THE SEAT`S FACTORS, UNMEASURED (lines the build writes per census line of each class)')
    A('  TIER 1, from v0.49: FORM-FREE 0 (carried as it stands) ; BY THE DISCRIMINANT 1.0 (written again, the form a parameter) ; BY THE FORM`S SHAPE 1.0 (a = 1 and b = 1 kept, c a parameter, r_Q(1) a parameter: 2, or 6 at c = 1) ;'
      ' BY A BOUND AT −23 1.5 where the group proves the bound (the half-plane σ_Q, Σ_{n≥2} r_Q(n) n^(−σ_Q) < r_Q(1), a new proof in c) and 1.0 where it only reads the strip ; OUTSIDE 0.5 (headers and imports anew).')
    A('  TIER 2, the increment over Tier 1, in the groups whose proofs rest on the form (1, 2, 4, 5, 6, 9): BY THE FORM`S SHAPE 1.0 and BY A BOUND AT −23 1.0 (b = 0: the square m² + cn², no character, the shift 0); the other groups carried.')
    A('  TIER 3, the increment over Tiers 1 and 2, in the same groups: BY THE FORM`S SHAPE 2.0 and BY A BOUND AT −23 2.0 (the shift nb/(2a), the scale a, the second sum by the two-variable inversion).')
    A('')
    A('## (5) THE ROUTE PER GROUP, EACH TIER APART: ITS MODULES, ITS CENSUS LINES BY CLASS, ITS LINES AND DISPATCHES (the seat`s; dispatches at %.0f-%.0f lines each)' % (lpd_lo, lpd_hi))
    A('  group                                          census  FF   DISC  SHAPE  BOUND  OUT   | Tier 1 lines disp | Tier 2 lines disp | Tier 3 lines disp')
    for name, mods, kind in GROUPS:
        g = G[name]
        cs = [sum(foot[m][c] for m in mods) for c in CLASSES]
        A('  %-45s %6d %4d %5d %6d %6d %4d   | %8.0f %4s     | %8.0f %4s     | %8.0f %4s' % (
            name, g['census'], cs[0], cs[1], cs[2], cs[3], cs[4], g['t1'], '%d-%d' % disp(g['t1']), g['t2'], '%d-%d' % disp(g['t2']), g['t3'], '%d-%d' % disp(g['t3'])))
        A('      modules: %s ; %s' % (', '.join(mods), 'proofs rest on the form' if kind == 'form' else 'reads the strip and the coefficients through the parameters, carried after Tier 1'))
    A('  THE STATEMENT`S OWN MODULE, Schema/EpsteinZQ.lean (census %d lines, :%d of the census), is written for the family at this act as Schema/ZQ/Family.lean (%d lines) and is in no group.' % (
        foot['EpsteinZQ.lean']['TOTAL'], foot_at['EpsteinZQ.lean'], fam_lines))
    A('  ROUTE BY GROUP: 1 the box and the Gaussian sum with the form`s coefficients ; 2 the sum in m by the even kernel at the form`s shift and its inversion, then the sum in n ; 3 the FE pair and the continuation with the base 2π/√|D| ;'
      ' 4 no real zero beyond 1, from the form`s least value ; 5 the lower bound on the right half-plane from r_Q(1) ; 6 the half-plane σ_Q in place of Z_Q(3/2) < 4 ; 7 the zeros as a FamConfig at edge σ_Q ;'
      ' 8 the halving over the family`s configuration and the count ; 9 the recursion from r_Q(1) and the series on σ₁ ≤ Re s ; 10 the completed function, Landau, the good heights, the rectangle, the lines and the zero sum, at the form`s base.')
    A('')
    A('## (6) THE CUT INTO ACTS, EACH ONE TIER, NONE PAST %.0f LINES (inside ten hours with its close at the slower rate)' % cap_lines)
    A('  act    tier  groups                                                                     lines   dispatches   hours with close (fast-slow)')
    for act, tr, gs in CUT:
        key = 't%d' % tr
        ln = sum(G[g][key] for g in gs)
        h0, h1 = hours(ln)
        A('  %-6s %-4d  %-74s %6.0f   %-10s   %.1f-%.1f %s' % (act, tr, 'groups ' + ', '.join(g.split(' ')[0] for g in gs), ln, '%d-%d' % disp(ln), h0 + close_h, h1 + close_h,
                                                                'INSIDE 10 h' if h1 + close_h <= 10.0 else 'PAST 10 h AT THE SLOWER RATE'))
    A('  THE OPENING ACT: T1-a, Tier 1`s lattice, theta inversion, continuation and real axis, delivering family_tier1`s FamContinuation for every Tier 1 form.')
    A('')
    A('## (7) THE ACT THAT DELIVERS A STATEMENT THE COMPUTING SEAT`S TOOL FOR A GENERAL MEMBER CAN REST ON')
    A('  T1-c: the zeros as a configuration and the local count for every Tier 1 form (FamContinuation, FamZeros, famHCount over x² + xy + cy²), the count a tool listing a general member`s zeros rests on;'
      ' T1-e completes the body with the logarithmic derivative and the explicit formula for every Tier 1 form, each of which represents 1.')
    A('')
    A('## (8) BOTH SUMS, WITH THE NAVIGATOR`S FIGURE BESIDE (OPEN_TRAILS :17716, a seen figure, printed as a control)')
    A('  TIER 1: %.0f lines, %s dispatches, %.1f-%.1f hours of building before the closes, %d acts.' % (tier['t1'], '%d-%d' % disp(tier['t1']), hours(tier['t1'])[0], hours(tier['t1'])[1], len([c for c in CUT if c[1] == 1])))
    A('  THE THREE TIERS TOGETHER: %.0f lines (Tier 1 %.0f, Tier 2 %.0f, Tier 3 %.0f), %s dispatches, %d acts.' % (three, tier['t1'], tier['t2'], tier['t3'], '%d-%d' % disp(three), len(CUT)))
    A('  THE NAVIGATOR`S FIGURE: %d lines. The plan`s three tiers read %s it by %.0f lines.' % (NAV_FIGURE, 'BELOW' if three < NAV_FIGURE else 'ABOVE', abs(NAV_FIGURE - three)))
    A('  WHAT THE SUMS REST ON: the census`s lines (measured), the four acts` rates (banked) and the factors of (4) (the seat`s, unmeasured). A Tier 3 route by reduction, every form representing 1 being equivalent to one of Tiers 1 and 2,'
      ' would move the explicit formula`s cost out of Tier 3 and leave it the continuation, the zeros and the count; it is not priced here.')
    A('')
    A('## (9) THE STATEMENT`S OUTCOME AT THIS ACT, (R401)(4)(c), BY [P](7)')
    for r in runs:
        if r.get('kind') == 'dispatch':
            A('  dispatch %s: %s at %s, run %s, the restore %s, %s' % (r.get('n'), r.get('item'), str(r.get('sha'))[:8], r.get('run'), r.get('restore'), r.get('at')))
        else:
            A('  read %s: run %s, build exit %s, verdict %s, sorry warnings %s ; %s' % (r.get('n'), r.get('run'), r.get('build_exit'), r.get('verdict'), r.get('sorry_warnings'),
                  'the print step importing the one module and stopped at 100 unknown names outside it, the act`s 31 names unprinted there (the prints are (6)`s)'
                  if r.get('item') == 'family' else 'axiom lines %s, within the standard three %s, outside %s' % (r.get('axiom_lines'), r.get('axiom_within'), len(r.get('axiom_outside') or {}))))
    if built:
        A('  "The statement of the family`s theorem is compiled as a definition, and it holds at the control by the theorems already at the tag; it is proved at no other form."')
    else:
        A('  "The statement is drafted and banked as it stands; the build begins by compiling it."')
    A('  Its prints at the tag are (R401)(6)`s, read in data/b791_dispatch_rows.json from the run of printsEF.')
    A('')
    A('### ### **THE PLAN: THE STATEMENT %s ; THREE DESIGN POINTS ANSWERED, NONE LEFT FOR AN OPENING STEP ; TEN GROUPS, THREE TIERS ; %d ACTS, THE OPENING ACT T1-a ; TIER 1 %.0f LINES ; THE THREE TIERS %.0f LINES ; THE NAVIGATOR`S %d BESIDE ; NOTHING OF THE BUILD BEGUN**' % (
        'COMPILED WITH ITS INSTANCE' if built else 'DRAFTED', len(CUT), tier['t1'], three, NAV_FIGURE))
    print('\n'.join(L))
    if not dry:
        with io.open(os.path.join(D, 'b791_family_plan.txt'), 'x', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(L) + '\n')
        print('WRITTEN data/b791_family_plan.txt')
    else:
        print('DRY, NOTHING WRITTEN')


if __name__ == '__main__':
    main('dry' in sys.argv[1:])
