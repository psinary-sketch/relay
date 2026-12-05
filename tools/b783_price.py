# -*- coding: utf-8 -*-
"""tools/b783_price.py -- b783 step zero, (R393)(3): THE PRICE TABLE from banked rates, before Component 1 (b782's form, its like rows read
from the step rows of b774, the last Lean act, of b775, the last act closed by the full close, and of b779, an act of fact items).

(3): "At step zero the seat prices each part of (4) in lines and dispatches from its banked rates and prints the table with both its sums.
THE CEILING: 14 hours from the opening row; the last part of (4) is begun by hour 9. ... Theorem A and the barrier are built last, each with a
share the price table sets, so that a part which outruns its share is carried and the rows the papers wait on are not. THE DEFAULT IN PLACE
OF A QUESTION: a part not begun by that hour is not begun, whatever the table's lower sum said, and is named in the closing as carried, with
its price; a part that reaches its share is stopped with its statements banked as they stand, and the act goes on to the next. The ledger
lines of (10) and the list of (9) are done before (4)(g) ... The order of the rows is (4)'s."

THE OPENING ROW is the act's first step row, relay e5064199 at 2026-12-05T23:08:49Z, data/act_current.json committed there; every hour of
this table is counted from it. THE RATES (each read from a bank, named in the table): Lean hand lines at b768's L11c rate, 330 an hour (114
lines in 0.35 h), the lower, and at b770's whole span, about 155 an hour (325 lines in 2.10 h), the upper (data/b774_price.txt :11, :13); a
drafted file at b774's own rate, 1,060 drafted lines compiled in its rows 14 to 23 (1.34 h), about 791 an hour, the lower; a dispatch at
b774's run reads (data/b774_dispatch_rows.json): SIDE-explicit-formula 4.0 min with its cache warm and 45.6 min with the prefix restore,
SIDE-kernel 1.9 min, SIDE-lv-conservation 3.4 min, the lower, and a module's closure at tools/standing/dispatchrate.py's 18.9 min, the upper
of any later dispatch. THE LINES of each row are the seat's estimate, read from the size of the file the row's clause names as its form at
its pin (scratch lean783.py, read-only): ResidueDischarge.lean 49 lines for row 12, Bridge/SIDEBridge.lean 98 for row 14, the draft of part 2
57 for row 11, Kernel/Cascade/InvarianceBarrier.lean 66 for the barrier; Theorem A from Appendix A of The Residue of the Riemann Hypothesis
v2.4 (:162-:201), seven steps and two inputs from outside, read at step zero.

THE SHARES: the room from (4)(g)'s beginning at the lower figures to hour 9 is split between (g) and (h) in the order they are built: the
barrier's share its upper price, no more than the room; Theorem A's share the rest. A part whose lower price exceeds its share is priced
beyond its share and is carried by name with its price, not begun ((4)(g): "Priced over the ceiling: carried by name with its price, and the
written proof stands"; (4)(h) "Over the ceiling: carried by name with its price"); the part after it begins at its place. THE CLOSE is not a
part of (4): it is priced beside the parts and printed against the ceiling; no clause of (R393) carries it.

Usage: python -X utf8 -u tools/b783_price.py write   -- writes data/b783_price.txt and data/b783_price.json (LF, no BOM), each once,
                                                        refused where either stands. No other mode; nothing else written."""
import datetime as dt
import io
import json
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OPEN = dt.datetime(2026, 12, 5, 23, 8, 49)
CEIL, BEGIN_BY = 14.0, 9.0
OUT_T, OUT_J = 'data/b783_price.txt', 'data/b783_price.json'
RATE_LO, RATE_HI, RATE_DRAFT = 330.0, 155.0, 791.0
MIN_LO = {'EF': 4.0, 'SK': 1.9, 'LV': 3.4}
MIN_EF_FIRST_HI, MIN_HI = 45.6, 18.9


def steps(act):
    with io.open(os.path.join(ROOT, 'data', '%s_steps.json' % act), encoding='utf-8') as f:
        return json.load(f)['rows']


def t(s):
    return dt.datetime.strptime(s[:19], '%Y-%m-%dT%H:%M:%S')


def span(act, a, b):
    st = steps(act)
    ra, rb = st[a - 1], st[b - 1]
    return dict(act=act, rows=[a, b], commits=[ra['commit'][:8], rb['commit'][:8]], hours=round((t(rb['at']) - t(ra['at'])).total_seconds() / 3600, 2),
                span='%s rows %d to %d, %s to %s' % (act, a, b, ra['at'][5:19], rb['at'][5:19]))


NONE_LIKE = dict(act='-', rows=[], commits=[], hours=None, span='no banked span; the rates above, the seat`s estimate of lines, printed so')
LIKE = dict(
    z=('b774`s step zero from its citation sections to its STEPZERO set, the price table, intake, misses and banks between', span('b774', 3, 6)),
    route=('b774`s kernel route: its planted control committed, the record section, the route at v1.40.1 and its control banked', span('b774', 8, 11)),
    tool=('b774`s dispatch tool for three kernels committed before its first run and its controls banked 18 of 18', span('b774', 12, 13)),
    c1=('b775`s step-zero banks to its weight and corrigendum commit (ten lines a to j)', span('b775', 8, 9)),
    lean=('b774`s Lean rows from row 1 to the read of rows 4, 2, 3 and 5 (1,060 drafted lines, two repairs, four dispatches)', span('b774', 14, 23)),
    pole=('b775`s fields tool committed, its prints read at the tags, a second form and the read again', span('b775', 20, 23)),
    ledg=('b774`s ledger tool, its second form, the papers` commit of the ledger lines and their bank', span('b774', 39, 42)),
    prints=('b774`s prints and tags: SIDE-kernel`s prints, the port and tag of SIDE-lv-conservation and its prints read', span('b774', 25, 36)),
    fact=('b779`s fact items tool, repaired once, the papers` commit of eight OPEN_TRAILS lines and its banks', span('b779', 41, 44)),
    close=('b774`s close, from its first Component 4 row (the ledger tool) to its closing commit: the record port, the face, the gates, the lock, the seal, the root, the record and the closing', span('b774', 39, 91)),
    close_hi=('b775`s close, from its first Component 4 row to its closing commit, the full close with seventeen summaries restated', span('b775', 107, 175)),
)
assert LIKE['close'][1]['hours'] == 12.73, LIKE['close']
assert LIKE['close_hi'][1]['hours'] == 15.61, LIKE['close_hi']
assert LIKE['lean'][1]['hours'] == 1.34, LIKE['lean']
rows = []


def add(key, comp, what, lines, lo, hi, like, kind='flat', disp=(0, 0), kernel='-', share=None):
    L_ = LIKE[like][1] if like else NONE_LIKE
    rows.append(dict(key=key, component=comp, what=what, lines=lines, lo_h=round(lo, 2), hi_h=round(hi, 2), kind=kind, like=L_, dispatches=list(disp),
                     kernel=kernel, share_h=share, carried=False, summed=True))


def lean(key, comp, what, kernel, l_lo, l_hi, d_lo, d_hi, first=False, drafted=None):
    """a Lean row: its hand lines at the two rates (a drafted row at b774`s drafted rate, the lower), its dispatches at b774`s run minutes."""
    lo = (l_lo / (RATE_DRAFT if drafted else RATE_LO)) + d_lo * MIN_LO[kernel] / 60.0
    hi = (l_hi / RATE_HI) + ((MIN_EF_FIRST_HI if first and kernel == 'EF' else MIN_HI) + max(d_hi - 1, 0) * MIN_HI) / 60.0 if d_hi else l_hi / RATE_HI
    add(key, comp, what, '%d-%d lean%s' % (l_lo, l_hi, (' (%d drafted)' % drafted) if drafted else ''), lo, hi, None, kind='lean', disp=(d_lo, d_hi), kernel=kernel)


add('step zero', '0', 'the rest of step zero: the citation sections, the read-first bank and citation check, the ferry scan and the ruled read, this table, the intake, the misses, the premises of Theorem A said and the import read for the barrier, the step-zero, events and defects banks and the step-zero commit',
    'five banks by hand', 0.48, 1.25, 'z')
add('(2) route', '0', 'THE KERNEL ROUTE FOR b783 as a standing repair before any kernel write: tools/standing/commit.py opening b783 at SIDE-explicit-formula, SIDE-kernel and SIDE-lv-conservation, and SIDE-fano-darkness at a push branch and its tag with no commit ((4)(k), (15)); VERSION moved; the control planted and banked',
    '15-80 python', 0.18, 1.00, 'route')
add('tool', '0', 'THE DISPATCH TOOL carried from b774`s for the three kernels, its controls first, committed before the first dispatch',
    '20-120 python, carried', 0.18, 1.00, 'tool')
add('(1)', '0', 'b782 at its weight from its closing and banks, and the corrigendum (br) to (bu), one line each in this act`s corrigendum bank, the corrigenda row for b782',
    '4 lines ; 1 row', 0.24, 0.50, 'c1')
lean('(4)(a)', '1', 'ROW 12, SIDE-explicit-formula: is_xi_zero and NontrivialZeroExistsInStrip restated, nontrivialZeroExistsInStrip from zeta_box at real part 1/2, in ResidueDischarge.lean`s form (49 lines)',
     'EF', 30, 70, 1, 2, first=True)
lean('(4)(b)', '1', 'ROW 13, SIDE-lv-conservation: channelInequality_to_positivity_of_decomp and the three facts restated without that premise, added to ZeroActingPartial.lean (127 lines)',
     'LV', 15, 60, 1, 2)
lean('(4)(c)', '1', 'ROW 8, SIDE-explicit-formula: Part A, a WideConfig with a point off the line and liCoeff at or above 0 to N = 1 (four points); Part B at the control, rQ natural and zq_offline_zero; riding row 12`s dispatch, its repairs apart',
     'EF', 60, 250, 0, 2)
lean('(4)(d)', '1', 'ROW 14, SIDE-kernel: Bridge/SIDEBridgeAtZeta.lean, SIDEBridge.lean`s definitions and statements (98 lines) at completedRiemannZeta, the file`s case splits',
     'SK', 90, 160, 1, 2)
lean('(4)(e)', '1', 'ROW 10, SIDE-kernel: the two couplings as universal interfaces on the spectral parameter, (i) by adelic_norm_cpow_eq_one and (ii) at integers, each silent by silence_universal; riding row 14`s dispatch',
     'SK', 30, 90, 0, 1)
lean('(4)(f)', '1', 'ROW 11, SIDE-kernel: Kernel/EuclidSolids.lean from part 2`s draft, five statements kept as written, the proof repaired where it does not compile; riding row 14`s dispatch',
     'SK', 57, 110, 0, 1, drafted=57)
lean('(4)(i)', '2', 'THE POINTER: one comment line in Kernel/Cascade/SieveCeilingWitness.lean naming allOnLine_separates and ceiling_of_related; riding row 14`s dispatch',
     'SK', 1, 1, 0, 0)
lean('(4)(j)', '2', 'THE DOCSTRING LINES: one line beneath Kernel/StructuralCount.lean :113-:120 and Bridge/CartanBBridge.lean :181, and Keiper`s source line at GammaRZetaValues; riding their kernels` dispatches',
     'SK', 3, 3, 0, 0)
add('(4)(k)', '2', 'SIDE-fano-darkness at the seat: FanoTwoDarkness.lean (116 lines, vanilla Lean, no Mathlib) built at 0f6ce5b with v4.29.0-rc8 (installed at the seat), the axioms of five statements printed from a check file kept in the relay, the tag v0.1.0 cut at 0f6ce5b; no commit, no dispatch',
    'a check file of about 10 lines', 0.10, 0.60, None, kernel='FD')
add('(9)', '2', 'THE POLE VALUES: for each Lean statement a paper inside the gated repository cites in a Correspondence row from the three kernels, each use in its file of div_zero, inv_zero, Complex.Gamma_zero, riemannZeta_one or a like lemma, inside a proof or in a cited type; data/b783_pole_values.txt by a tool committed before its run',
    'a tool ; one line a use', 0.25, 1.50, 'pole')
add('(10)', '2', 'THE LEDGER LINES: [S] six sources found by size and digest into data/b783_sources.txt and BIBLIOGRAPHY.md, [X] the canon`s line, [O] two orders and [F] two lines on OPEN_TRAILS, [C] in the corrigendum bank; by a tool committed before its run, each read back at the papers` remote',
    '11 ledger lines ; 1 bank', 0.19, 1.25, 'ledg')
lean('(4)(g)', '3', 'THEOREM A, SIDE-lv-conservation, beside PartialPositivity.lean: from VerifiedZerosTo T and ZeroCountBound, every Li coefficient of index 1 to T^2 positive, the coefficient the limit of the symmetric sums over the zeros; Appendix A`s seven steps (the angle, the modulus, the pairs, E small, H large, partial summation with the zero count, the comparison) and the symmetries of (I1)',
     'LV', 1500, 4000, 2, 6)
lean('(4)(h)', '3', 'THE BARRIER, SIDE-explicit-formula beside Schema/EpsteinZQ.lean: a predicate Tools holding at riemannZeta and at the control, and the list not deriving that every zero has real part 1/2, by derivability_barrier restated (the two kernels sharing no toolchain) and zq_offline_zero',
     'EF', 60, 200, 1, 3)
add('(5) (6)', '4', 'THE TAGS AND THE PRINTS: each statement that compiles on its kernel`s print targets with the names (6)(a) lists from the papers inside, printed at main, the tags v0.48, v1.10 and v0.16.0 cut after main reads back; one print dispatch in each kernel',
    'the targets ; three tags', 0.30, 1.09, 'prints', disp=(3, 3))
add('(7) (8a)', '4', 'THE CELLS of (7) named in the closing, and THE FACT ITEMS [L1] to [L7] as OPEN_TRAILS lines by a tool committed before its run',
    '7 ledger lines', 0.25, 0.75, 'fact')
add('close', '5', 'THE LEAN CLOSE AS b774`s ((2)): the record port of the act file and the worklist to a Lean close, the face, the gates, the lock, the seal, the root and its question, the record, the remote heads in the post-push suite`s place, the closing with (11)`s count and (8)`s carried lines',
    'the face ; the record ; the closing', LIKE['close'][1]['hours'], LIKE['close_hi'][1]['hours'], 'close')
CAT = {}
for r in rows:
    if r['key'] == 'close':
        r['like_hi'] = LIKE['close_hi'][1]

NOW = dt.datetime.utcnow().replace(microsecond=0)
spent = round((NOW - OPEN).total_seconds() / 3600, 2)
R = dict((r['key'], r) for r in rows)
ORDER = [r['key'] for r in rows]
PARTS = ['(4)(a)', '(4)(b)', '(4)(c)', '(4)(d)', '(4)(e)', '(4)(f)', '(4)(i)', '(4)(j)', '(4)(k)', '(4)(g)', '(4)(h)']
assert [k for k in ORDER if k in PARTS] == PARTS, ORDER     # ### (4)'s order: (a) to (f), then (i) to (k), then (g), then (h)
assert ORDER.index('(9)') < ORDER.index('(4)(g)') and ORDER.index('(10)') < ORDER.index('(4)(g)')


def sched(field, skip=()):
    h, out = spent, {}
    for k in ORDER:
        out[k] = round(h, 2)
        if k not in skip:
            h += R[k][field]
    return out, round(h, 2)


s0, _e0 = sched('lo_h')
room = round(max(0.0, BEGIN_BY - s0['(4)(g)']), 2)
share_h = round(min(R['(4)(h)']['hi_h'], room), 2)
share_g = round(max(0.0, room - share_h), 2)
R['(4)(g)']['share_h'], R['(4)(h)']['share_h'] = share_g, share_h
skip = []
if R['(4)(g)']['lo_h'] > share_g:
    R['(4)(g)']['carried'] = True
    R['(4)(g)']['summed'] = False
    skip.append('(4)(g)')
s_lo, end_lo = sched('lo_h', skip)
s_hi, end_hi = sched('hi_h', skip)
if R['(4)(h)']['lo_h'] > share_h or s_lo['(4)(h)'] > BEGIN_BY:
    R['(4)(h)']['carried'] = True
    R['(4)(h)']['summed'] = False
    skip.append('(4)(h)')
    s_lo, end_lo = sched('lo_h', skip)
    s_hi, end_hi = sched('hi_h', skip)
late_lo = [k for k in PARTS if k not in skip and s_lo[k] > BEGIN_BY]
late_hi = [k for k in PARTS if k not in skip and s_hi[k] > BEGIN_BY]
lo_sum = round(spent + sum(R[k]['lo_h'] for k in ORDER if k not in skip), 2)
hi_sum = round(spent + sum(R[k]['hi_h'] for k in ORDER if k not in skip), 2)
d_lo = sum(R[k]['dispatches'][0] for k in ORDER if k not in skip)
d_hi = sum(R[k]['dispatches'][1] for k in ORDER if k not in skip)
by_k = {}
for k in ORDER:
    if k not in skip and R[k]['kernel'] in ('EF', 'SK', 'LV') or (k == '(5) (6)'):
        kk = R[k]['kernel'] if R[k]['kernel'] in ('EF', 'SK', 'LV') else 'each'
        by_k.setdefault(kk, [0, 0, []])
        by_k[kk][0] += R[k]['dispatches'][0]
        by_k[kk][1] += R[k]['dispatches'][1]
        by_k[kk][2].append('%s %d-%d' % (k, R[k]['dispatches'][0], R[k]['dispatches'][1]))
lean_lo = sum(int(R[k]['lines'].split('-')[0]) for k in PARTS if R[k]['kind'] == 'lean' and k not in skip)
lean_hi = sum(int(R[k]['lines'].split('-')[1].split()[0]) for k in PARTS if R[k]['kind'] == 'lean' and k not in skip)
parts_end_lo = round(s_lo['(5) (6)'], 2)
over_lo = round(lo_sum - CEIL, 2)


def fmt(h):
    return (OPEN + dt.timedelta(hours=h)).strftime('%Y-%m-%dT%H:%M:%SZ')


J = dict(at=NOW.strftime('%Y-%m-%dT%H:%M:%SZ'), ceiling_h=CEIL, begin_by_h=BEGIN_BY, opening_row='2026-12-05T23:08:49Z',
         opening_row_reading='the act`s first step row, relay e5064199 (the opening row, data/act_current.json committed there)',
         rates=dict(lean_lo=RATE_LO, lean_hi=RATE_HI, drafted_lo=RATE_DRAFT, dispatch_min_lo=MIN_LO, ef_first_min_hi=MIN_EF_FIRST_HI, dispatch_min_hi=MIN_HI),
         spent_h=spent, lo_sum_h=lo_sum, hi_sum_h=hi_sum, begin_lo=s_lo, begin_hi=s_hi, end_lo_h=end_lo, end_hi_h=end_hi, late_lo=late_lo, late_hi=late_hi,
         room_for_g_and_h_h=room, share_g_h=share_g, share_h_h=share_h, carried_by_share=skip, dispatches=[d_lo, d_hi], max_dispatches=d_hi,
         dispatches_by_kernel=dict((k, v[:2]) for k, v in by_k.items()), lean_lines=[lean_lo, lean_hi], over_ceiling_lo_h=over_lo, rows=rows)
T = ['b783 -- STEP ZERO, (R393)(3): THE PRICE TABLE, FROM BANKED RATES, BEFORE COMPONENT 1 (%s)' % J['at'], '',
     '### written by tools/b783_price.py, committed before its run, from the step rows of b774, b775 and b779 (data/<act>_steps.json) its like',
     '### rows name, b774`s dispatch reads (data/b774_dispatch_rows.json) and the rates of data/b774_price.txt :11, :13; its json data/b783_price.json',
     '### written by the same run. Rows are items: the key | the component | what it is | lines | dispatches | hours, each priced beside what a',
     '### like row took, its two step rows and commits named. The lines are the seat`s estimate, printed so; a row`s upper figure is the seat`s',
     '### and no cap. No figure of the navigator`s workspace enters this table: the navigator priced the eleven parts with their close at 12',
     '### hours and the prints of (6)(a), the list of (9) and the ledger lines of (10) at 2 ((3)); the seat`s table governs where it differs.',
     '### THE OPENING ROW is the act`s first step row, relay e5064199 at 23:08:49Z; every hour below counted from it.', '',
     '## THE BANKED TIMINGS AND RATES THE TABLE READS']
for nm, L_ in LIKE.values():
    T.append('  %s: %s, %.2f h (%s to %s)' % (nm, L_['span'], L_['hours'], L_['commits'][0], L_['commits'][1]))
T += ['  Lean hand lines: %d an hour (b768`s L11c, 114 lines in 0.35 h), the lower ; %d an hour (b770`s 325 lines in 2.10 h), the upper ; a drafted file %d an hour (b774`s 1,060 drafted lines, rows 14 to 23, 1.34 h), the lower' % (RATE_LO, RATE_HI, RATE_DRAFT),
      '  a dispatch (b774`s run reads): SIDE-explicit-formula %.1f min warm, %.1f min with the prefix restore (its first) ; SIDE-kernel %.1f min ; SIDE-lv-conservation %.1f min ; a later dispatch`s upper a module`s closure, %.1f min (tools/standing/dispatchrate.py)' % (
          MIN_LO['EF'], MIN_EF_FIRST_HI, MIN_LO['SK'], MIN_LO['LV'], MIN_HI), '',
      '## THE TABLE', '  STEP ZERO, SPENT   %.2f h from the opening row (relay e5064199 at 23:08:49Z) to this table' % spent]
for k in ORDER:
    r = R[k]
    lk = r['like']
    T.append('  %-9s C%s %s | %s | dispatches %d-%d | %.2f-%.2f h%s ; like %s, %s h | begins at hour %.2f-%.2f%s' % (
        k, r['component'], r['what'][:200], r['lines'], r['dispatches'][0], r['dispatches'][1], r['lo_h'], r['hi_h'],
        (' ; SHARE %.2f h' % r['share_h']) if r['share_h'] is not None else '', lk['span'], '-' if lk.get('hours') is None else '%.2f' % lk['hours'],
        s_lo[k], s_hi[k], ' ; PRICED BEYOND ITS SHARE, CARRIED BY NAME WITH ITS PRICE, NOT BEGUN' if r['carried'] else ''))
T += ['  THE SUM            step zero spent %.2f + the table %.2f-%.2f = %.2f-%.2f h ; dispatches %d-%d ; Lean %d-%d lines in the rows built%s' % (
    spent, round(lo_sum - spent, 2), round(hi_sum - spent, 2), lo_sum, hi_sum, d_lo, d_hi, lean_lo, lean_hi,
    (' ; carried and not summed: %s at %s' % (', '.join(skip), ', '.join('%.2f-%.2f h, %s lines' % (R[k]['lo_h'], R[k]['hi_h'], R[k]['lines']) for k in skip))) if skip else ''), '',
      '## THE SHARES ((3): "Theorem A and the barrier are built last, each with a share the price table sets")',
      '  (4)(g) begins at hour %.2f at the lower figures, after (9) and (10) ; THE ROOM TO HOUR 9: %.2f h ; THE BARRIER`S SHARE %.2f h (its upper price, no more than the room) ; THEOREM A`S SHARE %.2f h (the rest)' % (
          s0['(4)(g)'], room, share_h, share_g),
      '  THEOREM A AT ITS LOWER PRICE %.2f h (%s at %d an hour, its dispatches at their minutes) %s ITS SHARE %.2f h -> %s' % (
          R['(4)(g)']['lo_h'], R['(4)(g)']['lines'], RATE_LO, '>' if R['(4)(g)']['lo_h'] > share_g else '<=', share_g,
          'PRICED BEYOND ITS SHARE: CARRIED BY NAME WITH ITS PRICE, NOT BEGUN, AND THE WRITTEN PROOF STANDS ((4)(g))' if R['(4)(g)']['carried'] else 'BUILT WITHIN ITS SHARE, STOPPED WITH ITS STATEMENTS BANKED WHERE IT REACHES IT'),
      '  THE BARRIER AT ITS LOWER PRICE %.2f h %s ITS SHARE %.2f h, BEGUN AT HOUR %.2f -> %s' % (
          R['(4)(h)']['lo_h'], '>' if R['(4)(h)']['lo_h'] > share_h else '<=', share_h, s_lo['(4)(h)'],
          'CARRIED BY NAME WITH ITS PRICE ((4)(h))' if R['(4)(h)']['carried'] else 'BUILT WITHIN ITS SHARE, STOPPED WITH ITS STATEMENTS BANKED WHERE IT REACHES IT ((3))'), '',
      '## THE DISPATCHES BY KERNEL, AND THE CAP',
      '  %s' % ' ; '.join('%s %d-%d (%s)' % (k, v[0], v[1], ', '.join(v[2])) for k, v in by_k.items()),
      '  THE DISPATCH CAP: MAX_DISPATCHES %d (the table`s upper count over the rows built; the ruling names no figure; a row past its upper count is printed and asks no question) ; SIDE-fano-darkness built at the seat, no dispatch' % d_hi, '',
      '## THE CEILING ((R393)(3)): 14 hours from the opening row; the last part of (4) begun by hour 9',
      '  the opening row 2026-12-05T23:08:49Z ; THE LAST PART BEGUN NO LATER THAN %s (hour 9) ; the 14 hours end at %s' % (fmt(BEGIN_BY), fmt(CEIL)),
      '  THE LOWER SUM %.2f h against 14 h -> %s ; the upper sum %.2f h beside it, the seat`s, no cap' % (
          lo_sum, ('WITHIN, BY %.2f h' % (CEIL - lo_sum)) if lo_sum <= CEIL else 'OVER, BY %.2f h' % over_lo, hi_sum),
      '  THE PARTS AT THE LOWER FIGURES: the last part begun, %s, at hour %.2f ; the parts done and the tags and prints begun at hour %.2f ; parts begun past hour 9: %s' % (
          [k for k in PARTS if k not in skip][-1], s_lo[[k for k in PARTS if k not in skip][-1]], parts_end_lo, ', '.join(late_lo) or 'NONE'),
      '  THE PARTS AT THE UPPER FIGURES: parts begun past hour 9: %s -- by (3)`s default each such part, if the clock reaches hour 9 before it is begun, is not begun and is named in the closing as carried with its price' % (', '.join(late_hi) or 'NONE'),
      '  THE CLOSE: begun at hour %.2f-%.2f, at b774`s %.2f h to b775`s %.2f h, ending at hour %.2f-%.2f -- PAST THE CEILING at both figures; (R393) carries parts and not the close, so the close is run as (2) orders it and its hours past the 14 are printed in the closing; (12): "Over the ceiling, the order of (3)", which carries parts not begun by hour 9 and names no other cut' % (
          s_lo['close'], s_hi['close'], R['close']['lo_h'], R['close']['hi_h'], end_lo, end_hi),
      '  (3)`s DEFAULT, READ AT STEP ZERO: %s' % ('; '.join(x for x in (
          ('%s priced beyond its share, carried by name with its price and not begun' % ', '.join(skip)) if skip else '',
          ('parts begun past hour 9 at the lower figures, carried: %s' % ', '.join(late_lo)) if late_lo else 'every other part of (4) begun by hour 9 at the lower figures, NONE CARRIED BY THE HOUR') if x)), '',
      '### ### **THE PRICE TABLE: STEP ZERO %.2f h ; THE LOWER SUM %.2f h AGAINST THE CEILING 14 h, %s ; THE UPPER SUM %.2f h ; DISPATCHES %d-%d, THE CAP %d ; LEAN %d-%d LINES IN THE ROWS BUILT ; SHARES (g) %.2f h, (h) %.2f h ; %s ; THE LAST PART BEGUN BY %s ; THE CLOSE AT %.2f-%.2f h PAST THE 14 HOURS, PRINTED, NO QUESTION PUT**' % (
          spent, lo_sum, ('WITHIN BY %.2f h' % (CEIL - lo_sum)) if lo_sum <= CEIL else 'OVER BY %.2f h' % over_lo, hi_sum, d_lo, d_hi, d_hi, lean_lo, lean_hi,
          share_g, share_h, ('CARRIED BY ITS SHARE %s' % ', '.join(skip)) if skip else 'NONE CARRIED BY A SHARE', fmt(BEGIN_BY), R['close']['lo_h'], R['close']['hi_h']), '']
text = '\n'.join(T)


def main(argv):
    if argv[1:] != ['write']:
        sys.exit('### usage: python -X utf8 -u tools/b783_price.py write')
    for p_ in (OUT_T, OUT_J):
        if os.path.exists(os.path.join(ROOT, p_)):
            sys.exit('### %s STANDS -- NOTHING WRITTEN' % p_)
    jt = json.dumps(J, indent=1, ensure_ascii=False) + '\n'
    json.loads(jt)
    print(text)
    for p_, s_ in ((OUT_J, jt), (OUT_T, text)):
        tmp = os.path.join(ROOT, p_ + '.tmp')
        with open(tmp, 'wb') as fh:
            fh.write(s_.encode('utf-8'))
        os.replace(tmp, os.path.join(ROOT, p_))
        back = open(os.path.join(ROOT, p_), 'rb').read()
        print('WRITTEN %s (%d bytes, read back %s)' % (p_, len(back), 'EQUAL' if back == s_.encode('utf-8') else 'DIFFERS'))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
