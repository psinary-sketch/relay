# -*- coding: utf-8 -*-
"""tools/b785_price.py -- b785 step zero, (R395)(3)(a), (b), (c), (d): THE PRICE TABLE from banked rates, b783's among them, THE CLOSE
PRICED BEFORE THE CEILING IS TAKEN (b783's table in its form, b784's close-first hour beside it, carried under this act's name).

(3)(a): "At step zero the seat prices each part of (4) in lines and dispatches from its banked rates, b783's among them, and prints the
table with both its sums." (3)(b): "the price table prices the close of a Lean act from b783's step rows, from its lock to its closing row,
with the idle stretches apart, and the seat prints the hour at which the close must begin for the act to end inside the ceiling; that hour,
and not the ceiling, is the hour by which the last part is begun." (3)(c): 16 hours from the opening row. (3)(d): "each part of (4) takes
a share the price table sets, Theorem A's no less than its lower figure ... Where the table's lower sum with the close exceeds the ceiling at
step zero, the seat carries (4)(f) and then (4)(e) by name before any part is begun and says so in one line."

THE OPENING ROW is the act's first step row, relay 822c607d at 2026-12-07T15:51:59Z; every hour is counted from it.
THE CLOSE: b783's lock (step row 113, relay 764cd801, 2026-12-06T22:34:46Z) to its closing row (row 121, relay 4b960ae5,
2026-12-07T03:35:14Z), 5.01 h, the lower figure; no idle stretch inside it (b783's events (171) to (189), data/b783_events_postseal.txt,
name the suite parts, the seal, the root and the record pushes in its two long gaps and no stop; its waits for the author 0.02 h, data/
b783_closing.txt :311), so nothing is set apart. Its upper figure, the seat's and no cap: b783's close from its first Component 5 row (row
35) to the closing row, less the idle 4.95 h from the login stop to the author's word (data/b783_ceiling.txt), its arms' one-time ports
inside it. THE HOUR THE CLOSE MUST BEGIN: the ceiling less the lower figure, as b784's table took its own.
THE RATES: Lean hand lines at b768's 330 an hour, the lower, and b770's 155, the upper (data/b774_price.txt :11, :13, as b783's table read
them); b783's own, its Lean rows 10 to 30 (2.17 h, 616 lines added in the three kernels with six dispatches inside, by git diff --shortstat
of each kernel's act commits), about 284 an hour all in, printed beside them; a dispatch at b783's run reads (data/b783_dispatch_rows.json,
the dispatch to the read): SIDE-explicit-formula 4.6 min, SIDE-kernel 4.1 min, SIDE-lv-conservation 2.8 min, the lower, and a module's
closure at tools/standing/dispatchrate.py's 18.9 min, the upper, as b783's table took it. THE LINES of each part are the seat's estimate.
THE SHARES ((3)(d)): ROOM is the hour the close must begin less the hour (4)(a) begins at the lower figures, less the lower figures of the
parts after it and of Component 4; Theorem A's share is its lower figure and half the slack above every lower figure; each other part's
share its lower figure and the other half of the slack in proportion to its own span from lower to upper, none above its upper figure, any
excess back to Theorem A. A part that reaches its share is stopped with its statements banked as they stand ((3)(d)).

Usage: python -X utf8 -u tools/b785_price.py write   -- writes data/b785_price.txt and data/b785_price.json (LF, no BOM), each once,
                                                        refused where either stands. No other mode; nothing else written."""
import datetime as dt
import io
import json
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OPEN = dt.datetime(2026, 12, 7, 15, 51, 59)
CEIL = 16.0
OUT_T, OUT_J = 'data/b785_price.txt', 'data/b785_price.json'
RATE_LO, RATE_HI, RATE_783 = 330.0, 155.0, 284.0
MIN_LO = {'EF': 4.6, 'SK': 4.1, 'LV': 2.8}
MIN_HI = 18.9
B783_IDLE = 4.95


def steps(act):
    with io.open(os.path.join(ROOT, 'data', '%s_steps.json' % act), encoding='utf-8') as f:
        return json.load(f)['rows']


def t(s):
    return dt.datetime.strptime(s[:19], '%Y-%m-%dT%H:%M:%S')


def span(act, a, b, less=0.0):
    st = steps(act)
    ra, rb = st[a - 1], st[b - 1]
    h = (t(rb['at']) - t(ra['at'])).total_seconds() / 3600 - less
    return dict(act=act, rows=[a, b], commits=[ra['commit'][:8], rb['commit'][:8]], hours=round(h, 2), less_h=less,
                span='%s rows %d to %d, %s to %s%s' % (act, a, b, ra['at'][5:19], rb['at'][5:19], (', less %.2f h idle' % less) if less else ''))


NONE_LIKE = dict(act='-', rows=[], commits=[], hours=None, span='no banked span; the rates above, the seat`s estimate of lines, printed so')
LIKE = dict(
    z=('b783`s step zero, its opening row to its last step-zero row: the carry, the price table, the kernel route at v1.40.5 and its banks', span('b783', 1, 9)),
    route=('b774`s kernel route: its planted control committed, the record section, the route at v1.40.1 and its control banked', span('b774', 8, 11)),
    tool=('b774`s dispatch tool for three kernels committed before its first run and its controls banked 18 of 18', span('b774', 12, 13)),
    c1=('b775`s step-zero banks to its weight and corrigendum commit (ten lines a to j)', span('b775', 8, 9)),
    ledg=('b774`s ledger tool, its second form, the papers` commit of the ledger lines and their bank', span('b774', 39, 42)),
    lean=('b783`s Lean rows, row 10 to row 30: ten parts, 616 lines added in three kernels, six dispatches', span('b783', 10, 30)),
    prints=('b774`s prints and tags: SIDE-kernel`s prints, the port and tag of SIDE-lv-conservation and its prints read', span('b774', 25, 36)),
    fact=('b779`s fact items tool, repaired once, the papers` commit of eight OPEN_TRAILS lines and its banks', span('b779', 41, 44)),
    close=('b783`s close as (3)(b) gives it: its lock (row 113) to its closing row (row 121), no idle stretch inside it', span('b783', 113, 121)),
    close_hi=('b783`s close from its first Component 5 row (row 35) to its closing row, the idle 4.95 h apart, its arms` one-time ports inside it', span('b783', 35, 121, B783_IDLE)),
)
assert LIKE['close'][1]['hours'] == 5.01, LIKE['close']
assert LIKE['close_hi'][1]['hours'] == 19.55, LIKE['close_hi']
assert LIKE['lean'][1]['hours'] == 2.17, LIKE['lean']
assert LIKE['z'][1]['commits'] == ['e5064199', '978f7abc'], LIKE['z']
CLOSE_LO, CLOSE_HI = LIKE['close'][1]['hours'], LIKE['close_hi'][1]['hours']
CLOSE_BEGIN_BY = round(CEIL - CLOSE_LO, 2)       # ### (3)(b): the hour the close must begin, the hour by which the last part is begun
rows = []


def add(key, comp, what, lines, lo, hi, like, kind='flat', disp=(0, 0), kernel='-'):
    L_ = LIKE[like][1] if like else NONE_LIKE
    rows.append(dict(key=key, component=comp, what=what, lines=lines, lo_h=round(lo, 2), hi_h=round(hi, 2), kind=kind, like=L_, dispatches=list(disp),
                     kernel=kernel, share_h=None, carried=False, summed=True))


def lean(key, comp, what, kernel, l_lo, l_hi, d_lo, d_hi):
    """a Lean row: its hand lines at the two rates, its dispatches at b783`s run minutes (the lower) and a module`s closure (the upper)."""
    lo = l_lo / RATE_LO + d_lo * MIN_LO[kernel] / 60.0
    hi = l_hi / RATE_HI + d_hi * MIN_HI / 60.0
    add(key, comp, what, '%d-%d lean' % (l_lo, l_hi), lo, hi, None, kind='lean', disp=(d_lo, d_hi), kernel=kernel)


add('step zero', '0', 'the rest of step zero: the citation sections with the new Lean files of (3)(f) skipped, the read-first bank and citation check, the ferry scan, this table, the intake, the misses, the SaltCheck list of (4)(c), Theorem A`s premises said, the step-zero, events and defects banks and the step-zero commit',
    'five banks by hand', 0.48, 1.25, 'z')
add('(3)(e)', '0', 'THE FILES WRITTEN AFTER THE LOCK: data/b785_writes_after_lock.txt, every file a tool of the act or of tools/standing writes between the lock and the closing commit, each with its step and whether written whole before the lock, appended after it, or across it by design',
    'one bank', 0.10, 0.35, None)
add('(2) route', '0', 'THE KERNEL ROUTE FOR b785 as a standing repair before any kernel write: tools/standing/commit.py opening b785 at SIDE-explicit-formula, SIDE-kernel and SIDE-lv-conservation, record.tpl`s STEP_REPOS, VERSION moved to v1.40.8; the control planted, committed before its run, and banked',
    '15-80 python', 0.18, 1.00, 'route')
add('tool', '0', 'THE DISPATCH TOOL carried from b783`s for the three kernels, its controls first, committed before the first dispatch',
    '20-120 python, carried', 0.18, 1.00, 'tool')
add('(1)', '0', 'b784 at its weight from its closing and banks, and the corrigendum (cd) to (cf), one line each in this act`s corrigendum bank, the corrigenda row for b784',
    '3 lines ; 1 row', 0.24, 0.50, 'c1')
add('(10)', '1', 'THE LEDGER LINES ((3)(g): entered and read back before (4)(a) is begun): [S] four source rows, each file found by its size and digest and read at the place the row names (SR-1 the image of p. 307, SR-2 eight pages, SR-3 pp. 128-129, SR-4 the text file at §4.12, Theorem 4.13 and §4.16), into data/b785_sources.txt and BIBLIOGRAPHY.md beside the rows it holds; one closing line on OPEN_TRAILS for each gate item of b784 a row closes; [O] one order; by a tool committed before its run, each read back at the papers` remote',
    '4 reads ; 5+ ledger lines', 0.60, 2.00, 'ledg')
lean('(4)(g)', '1', 'THE DOCSTRING OF THE SIGN COMPONENT that OPEN_TRAILS :12404 names: found in the kernel that holds it, its words brought to the statement beneath it, no statement changed and no comment removed; riding a later dispatch of its kernel',
     'EF', 1, 8, 0, 1)
lean('(4)(a)', '2', 'THEOREM A, SIDE-lv-conservation, beside PartialPositivity.lean (unedited): for T at least 14, from VerifiedZerosTo T (:76) and ZeroCountBound, every Li coefficient of index 1 to T^2 positive, the coefficient the limit of the symmetric sums over the zeros; Appendix A`s steps, the symmetries and the zero-free stretch below ordinate 14 derived or entered as named premises',
     'LV', 1500, 4000, 2, 6)
lean('(4)(b)', '3', 'THE BARRIER WITH GammaShape AND ToolsT, SIDE-explicit-formula, Schema/Barrier.lean, lines added beneath barrier_at_zeta: GammaShape G (q^(-s) Gammaℝ s or q^(-s) Gamma s), ToolsT, ToolsT at riemannZeta and at the control, and the list not deriving the line at riemannZeta',
     'EF', 40, 150, 1, 3)
lean('(4)(c)', '3', 'EACH HYPOTHESIS OF THE CRITERION DROPPED IN TURN, SIDE-explicit-formula, a new file beside Schema/Detector.lean: one row for each of one_le_mult, strip, reflect_mem, mult_reflect, finite_window, ef, count, target_iff and classK`s conjuncts, each a witness or the equivalence without it, or a SaltCheck statement cited; the control and zetaWeilConfig read beside each row; the fields each half`s proof term uses printed',
     'EF', 150, 600, 1, 4)
lean('(4)(d)', '3', 'THE FIXED POINT OF m TO x/m, SIDE-kernel, beside Kernel/Voice1.lean: x / m = m exactly when m = sqrt x for positive reals; x^(-u) = x^(-(1-u)) exactly when u = 1/2 for real x > 1',
     'SK', 15, 60, 1, 2)
lean('(4)(e)', '3', 'THE FIELD`S ZETA BESIDE THE CONTROL, SIDE-explicit-formula, Part 1 of the order beneath Seed 18`s successor: (i) the character modulo 23, primitive and not trivial; (ii) ζ_K`s configuration as ζ`s summed with the character`s, Weil-positive on classK exactly when RH and GRH at the character hold, by the product lemma; (iii) its prime side`s one sign beside Window.cQ_least_negative',
     'EF', 100, 400, 1, 3)
lean('(4)(f)(i)', '3', 'MULTIPLICATIVE COEFFICIENTS AND THE LOG-DERIVATIVE, FORWARD, SIDE-explicit-formula, a new file beside Schema/ZQ/LogDeriv.lean: (i) a multiplicative a gives c n = 0 off the prime powers; (iii) at the control, rQ/2 not multiplicative by cQ_six; (iv) at ζ, the constant 1',
     'EF', 60, 250, 1, 2)
lean('(4)(f)(ii)', '3', 'THE CONVERSE of (4)(f), built last of all the act`s parts: c n = 0 for every n at least 2 not a prime power gives a multiplicative',
     'EF', 60, 300, 1, 2)
add('(5) (6)', '4', 'THE TAGS AND THE PRINTS: each statement that compiles on its kernel`s print targets, printed at the tag of (5) (v0.49, v1.11, v0.17.0) with the seven names of (6)(a); one print dispatch in each kernel written',
    'the targets ; three tags', 0.30, 1.09, 'prints', disp=(3, 3))
add('(7)', '4', 'THE CELLS: data/b785_cells.txt, for each part that compiles the cell or sentence of each paper inside the gated repository that changes, with the declaration`s name, file and line at the tag; the fact item of a row HOLDS WITHOUT IT as an OPEN_TRAILS line',
    'a bank ; fact lines', 0.25, 0.75, 'fact')
add('close', '5', 'THE LEAN CLOSE AS b783`s ((2)): the record port of the act file and the worklist, the face, the gates, the lock, the seal, the root and its question, the record, the remote heads, the closing with (11)`s count and (8)`s carried lines',
    'the face ; the record ; the closing', CLOSE_LO, CLOSE_HI, 'close')
for r in rows:
    if r['key'] == 'close':
        r['like_hi'] = LIKE['close_hi'][1]

NOW = dt.datetime.utcnow().replace(microsecond=0)
spent = round((NOW - OPEN).total_seconds() / 3600, 2)
R = dict((r['key'], r) for r in rows)
ORDER = [r['key'] for r in rows]
PARTS = ['(4)(g)', '(4)(a)', '(4)(b)', '(4)(c)', '(4)(d)', '(4)(e)', '(4)(f)(i)', '(4)(f)(ii)']
OTHERS = PARTS[2:]
C4 = ['(5) (6)', '(7)']
assert [k for k in ORDER if k in PARTS] == PARTS, ORDER     # ### Component 1's docstring, then (a), then (b) to (f), the converse last
assert ORDER.index('(10)') < ORDER.index('(4)(a)')          # ### (3)(g): the ledger lines before (4)(a)


def sched(field, skip=()):
    h, out = spent, {}
    for k in ORDER:
        out[k] = round(h, 2)
        if k not in skip:
            h += R[k][field]
    return out, round(h, 2)


# ### (3)(d)'s carry, read first: the lower sum with the close against the ceiling, (4)(f) then (4)(e) carried by name where it exceeds
skip = []
CARRY_ORDER = [['(4)(f)(i)', '(4)(f)(ii)'], ['(4)(e)']]


def lo_sum_of(sk):
    return round(spent + sum(R[k]['lo_h'] for k in ORDER if k not in sk), 2)


carry_line = 'THE LOWER SUM WITH THE CLOSE %.2f h WITHIN THE CEILING %.0f h: NOTHING CARRIED BY (3)(d)' % (lo_sum_of(skip), CEIL)
for grp in CARRY_ORDER:
    if lo_sum_of(skip) > CEIL:
        for k in grp:
            R[k]['carried'], R[k]['summed'] = True, False
            skip.append(k)
if skip:
    carry_line = 'THE LOWER SUM WITH THE CLOSE OVER THE CEILING %.0f h: (3)(d) CARRIES %s BY NAME BEFORE ANY PART IS BEGUN, THE LOWER SUM AFTER IT %.2f h' % (
        CEIL, ', '.join(skip), lo_sum_of(skip))

# ### the shares
s0, _ = sched('lo_h', skip)
others = [k for k in OTHERS if k not in skip]
room = round(CLOSE_BEGIN_BY - s0['(4)(a)'] - sum(R[k]['lo_h'] for k in others + C4), 2)
slack = round(max(0.0, room - R['(4)(a)']['lo_h']), 2)
span_sum = sum(R[k]['hi_h'] - R[k]['lo_h'] for k in others) or 1.0
back = 0.0
for k in others:
    give = (slack / 2.0) * (R[k]['hi_h'] - R[k]['lo_h']) / span_sum
    sh = min(R[k]['hi_h'], R[k]['lo_h'] + give)
    back += R[k]['lo_h'] + give - sh
    R[k]['share_h'] = round(sh, 2)
R['(4)(a)']['share_h'] = round(max(R['(4)(a)']['lo_h'], R['(4)(a)']['lo_h'] + slack / 2.0 + back), 2)
R['(4)(g)']['share_h'] = R['(4)(g)']['hi_h']

# ### the schedule with each part at its share (the clock the defaults read), and at the two figures
s_lo, end_lo = sched('lo_h', skip)
s_hi, end_hi = sched('hi_h', skip)
for r in rows:
    r['at_share_h'] = r['share_h'] if r['share_h'] is not None else r['lo_h']
s_sh, end_sh = sched('at_share_h', skip)
built = [k for k in PARTS if k not in skip]
late_lo = [k for k in built if s_lo[k] > CLOSE_BEGIN_BY]
late_sh = [k for k in built if s_sh[k] > CLOSE_BEGIN_BY]
late_hi = [k for k in built if s_hi[k] > CLOSE_BEGIN_BY]
lo_sum = lo_sum_of(skip)
hi_sum = round(spent + sum(R[k]['hi_h'] for k in ORDER if k not in skip), 2)
d_lo = sum(R[k]['dispatches'][0] for k in ORDER if k not in skip)
d_hi = sum(R[k]['dispatches'][1] for k in ORDER if k not in skip)
by_k = {}
for k in ORDER:
    if k not in skip and R[k]['kernel'] in ('EF', 'SK', 'LV'):
        v = by_k.setdefault(R[k]['kernel'], [0, 0, []])
        v[0] += R[k]['dispatches'][0]
        v[1] += R[k]['dispatches'][1]
        v[2].append('%s %d-%d' % (k, R[k]['dispatches'][0], R[k]['dispatches'][1]))
by_k['each, prints'] = [3, 3, ['(5) (6) 3-3']]
lean_lo = sum(int(R[k]['lines'].split('-')[0]) for k in built if R[k]['kind'] == 'lean')
lean_hi = sum(int(R[k]['lines'].split('-')[1].split()[0]) for k in built if R[k]['kind'] == 'lean')
over_lo = round(lo_sum - CEIL, 2)


def fmt(h):
    return (OPEN + dt.timedelta(hours=h)).strftime('%Y-%m-%dT%H:%M:%SZ')


J = dict(at=NOW.strftime('%Y-%m-%dT%H:%M:%SZ'), ceiling_h=CEIL, close_begin_by_h=CLOSE_BEGIN_BY, close_begin_by=fmt(CLOSE_BEGIN_BY),
         opening_row='2026-12-07T15:51:59Z', opening_row_reading='the act`s first step row, relay 822c607d (the opening row, data/act_current.json committed there)',
         rates=dict(lean_lo=RATE_LO, lean_hi=RATE_HI, lean_b783_all_in=RATE_783, dispatch_min_lo=MIN_LO, dispatch_min_hi=MIN_HI),
         close=dict(lo_h=CLOSE_LO, hi_h=CLOSE_HI, idle_set_apart_h=0.0, like=LIKE['close'][1], like_hi=LIKE['close_hi'][1]),
         spent_h=spent, lo_sum_h=lo_sum, hi_sum_h=hi_sum, begin_lo=s_lo, begin_hi=s_hi, begin_at_shares=s_sh, end_lo_h=end_lo, end_hi_h=end_hi,
         end_at_shares_h=end_sh, late_lo=late_lo, late_at_shares=late_sh, late_hi=late_hi, room_h=room, slack_h=slack,
         shares=dict((k, R[k]['share_h']) for k in built), carried_by_3d=skip, carry_line=carry_line, dispatches=[d_lo, d_hi], max_dispatches=d_hi,
         dispatches_by_kernel=dict((k, v[:2]) for k, v in by_k.items()), lean_lines=[lean_lo, lean_hi], over_ceiling_lo_h=over_lo, rows=rows)
T = ['b785 -- STEP ZERO, (R395)(3): THE PRICE TABLE, FROM BANKED RATES, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%s)' % J['at'], '',
     '### written by tools/b785_price.py, committed before its run, from the step rows of b783, b774, b775 and b779 (data/<act>_steps.json)',
     '### its like rows name, b783`s dispatch reads (data/b783_dispatch_rows.json) and the rates of data/b774_price.txt :11, :13; its json',
     '### data/b785_price.json written by the same run. Rows are items: the key | the component | what it is | lines | dispatches | hours,',
     '### each beside what a like row took. The lines are the seat`s estimate, printed so; a row`s upper figure is the seat`s and no cap. The',
     '### navigator priced Theorem A at 4.66 h at its lower figure ((3)(c)); the seat`s table governs where it differs.',
     '### THE OPENING ROW is the act`s first step row, relay 822c607d at 15:51:59Z; every hour below counted from it.', '',
     '## THE BANKED TIMINGS AND RATES THE TABLE READS']
for nm, L_ in LIKE.values():
    T.append('  %s: %s, %.2f h (%s to %s)' % (nm, L_['span'], L_['hours'], L_['commits'][0], L_['commits'][1]))
T += ['  Lean hand lines: %d an hour (b768`s L11c), the lower ; %d an hour (b770`s whole span), the upper ; b783`s own, rows 10 to 30, %d an hour all in (616 lines in 2.17 h, six dispatches inside), printed beside them' % (RATE_LO, RATE_HI, RATE_783),
      '  a dispatch (b783`s run reads, the dispatch to the read): SIDE-explicit-formula %.1f min ; SIDE-kernel %.1f min ; SIDE-lv-conservation %.1f min ; the upper a module`s closure, %.1f min (tools/standing/dispatchrate.py)' % (
          MIN_LO['EF'], MIN_LO['SK'], MIN_LO['LV'], MIN_HI), '',
      '## THE CLOSE, PRICED FIRST ((3)(b))',
      '  THE LOWER FIGURE %.2f h: %s (%s to %s) ; the idle set apart inside it 0.00 h (b783`s events (171) to (189) name suite parts, the seal, the root and the record pushes in its gaps of 2.21 h and 1.50 h, and no stop ; its waits 0.02 h, data/b783_closing.txt :311)' % (
          CLOSE_LO, LIKE['close'][1]['span'], LIKE['close'][1]['commits'][0], LIKE['close'][1]['commits'][1]),
      '  THE UPPER FIGURE %.2f h, the seat`s, no cap: %s' % (CLOSE_HI, LIKE['close_hi'][1]['span']),
      '  THE HOUR THE CLOSE MUST BEGIN: hour %.2f (the ceiling %.0f h less %.2f h), %s -- THE HOUR BY WHICH THE LAST PART OF (4) IS BEGUN' % (
          CLOSE_BEGIN_BY, CEIL, CLOSE_LO, fmt(CLOSE_BEGIN_BY)), '',
      '## THE TABLE', '  STEP ZERO, SPENT   %.2f h from the opening row (relay 822c607d at 15:51:59Z) to this table' % spent]
for k in ORDER:
    r = R[k]
    lk = r['like']
    T.append('  %-10s C%s %s | %s | dispatches %d-%d | %.2f-%.2f h%s ; like %s, %s h | begins at hour %.2f-%.2f, at the shares %.2f%s' % (
        k, r['component'], r['what'][:220], r['lines'], r['dispatches'][0], r['dispatches'][1], r['lo_h'], r['hi_h'],
        (' ; SHARE %.2f h' % r['share_h']) if r['share_h'] is not None else '', lk['span'], '-' if lk.get('hours') is None else '%.2f' % lk['hours'],
        s_lo[k], s_hi[k], s_sh[k], ' ; CARRIED BY (3)(d) BY NAME WITH ITS PRICE, NOT BEGUN' if r['carried'] else ''))
T += ['  THE SUM            step zero spent %.2f + the table %.2f-%.2f = %.2f-%.2f h, the close inside it ; dispatches %d-%d ; Lean %d-%d lines in the parts built%s' % (
    spent, round(lo_sum - spent, 2), round(hi_sum - spent, 2), lo_sum, hi_sum, d_lo, d_hi, lean_lo, lean_hi,
    (' ; carried and not summed: %s' % ', '.join('%s at %.2f-%.2f h, %s lines' % (k, R[k]['lo_h'], R[k]['hi_h'], R[k]['lines']) for k in skip)) if skip else ''), '',
      '## (3)(d)`S CARRY, READ BEFORE ANY PART: %s' % carry_line, '',
      '## THE SHARES ((3)(d): "each part of (4) takes a share the price table sets, Theorem A`s no less than its lower figure")',
      '  (4)(a) begins at hour %.2f at the lower figures ; THE ROOM to the close`s hour %.2f, the lower figures of (4)(b) to (4)(f) and of Component 4 taken out: %.2f h ; THE SLACK above Theorem A`s lower figure %.2f h' % (
          s0['(4)(a)'], CLOSE_BEGIN_BY, room, slack),
      '  THEOREM A`S SHARE %.2f h (its lower figure %.2f h, %s at %d an hour with its dispatches, and half the slack, with any excess the other parts` uppers return)' % (
          R['(4)(a)']['share_h'], R['(4)(a)']['lo_h'], R['(4)(a)']['lines'], RATE_LO),
      '  THE OTHER PARTS` SHARES (each its lower figure and its part of the other half, none above its upper): %s ; the docstring`s, its upper figure, %.2f h' % (
          ' ; '.join('%s %.2f h' % (k, R[k]['share_h']) for k in others), R['(4)(g)']['share_h']), '',
      '## THE DISPATCHES BY KERNEL, AND THE CAP',
      '  %s' % ' ; '.join('%s %d-%d (%s)' % (k, v[0], v[1], ', '.join(v[2])) for k, v in by_k.items()),
      '  THE DISPATCH CAP: MAX_DISPATCHES %d (the table`s upper count over the parts built and the prints; the ruling names no figure; a dispatch past it is printed and asks no question)' % d_hi, '',
      '## THE CEILING ((R395)(3)(c)): 16 hours from the opening row, the waits for the author`s words inside it, a stop of the host or a hold of the record tool set apart with its two times',
      '  the opening row 2026-12-07T15:51:59Z ; THE CLOSE BEGUN NO LATER THAN %s (hour %.2f), THE LAST PART OF (4) BEGUN BY THEN ; the 16 hours end at %s' % (
          fmt(CLOSE_BEGIN_BY), CLOSE_BEGIN_BY, fmt(CEIL)),
      '  THE LOWER SUM %.2f h against 16 h -> %s ; the upper sum %.2f h beside it, the seat`s, no cap' % (
          lo_sum, ('WITHIN, BY %.2f h' % (CEIL - lo_sum)) if lo_sum <= CEIL else 'OVER, BY %.2f h' % over_lo, hi_sum),
      '  THE PARTS AT THE LOWER FIGURES: the last part begun, %s, at hour %.2f ; parts begun past hour %.2f: %s' % (
          built[-1], s_lo[built[-1]], CLOSE_BEGIN_BY, ', '.join(late_lo) or 'NONE'),
      '  THE PARTS AT THEIR SHARES: the last part begun, %s, at hour %.2f ; the close begun at hour %.2f ; parts begun past hour %.2f: %s' % (
          built[-1], s_sh[built[-1]], s_sh['close'], CLOSE_BEGIN_BY, ', '.join(late_sh) or 'NONE'),
      '  THE PARTS AT THE UPPER FIGURES: parts begun past hour %.2f: %s -- by (3)(d)`s default each such part, if the clock reaches the hour before it is begun, is not begun and is named in the closing as carried with its price' % (
          CLOSE_BEGIN_BY, ', '.join(late_hi) or 'NONE'),
      '  THE CLOSE at its lower figure from hour %.2f at the lower figures ends at hour %.2f ; at its upper from the upper schedule, hour %.2f' % (s_lo['close'], end_lo, end_hi), '',
      '### ### **THE PRICE TABLE: STEP ZERO %.2f h ; THE CLOSE %.2f-%.2f h, BEGUN BY HOUR %.2f (%s) ; THE LOWER SUM %.2f h AGAINST THE CEILING 16 h, %s ; THE UPPER SUM %.2f h ; DISPATCHES %d-%d, THE CAP %d ; LEAN %d-%d LINES ; SHARES (a) %.2f h, %s ; %s**' % (
          spent, CLOSE_LO, CLOSE_HI, CLOSE_BEGIN_BY, fmt(CLOSE_BEGIN_BY), lo_sum, ('WITHIN BY %.2f h' % (CEIL - lo_sum)) if lo_sum <= CEIL else 'OVER BY %.2f h' % over_lo,
          hi_sum, d_lo, d_hi, d_hi, lean_lo, lean_hi, R['(4)(a)']['share_h'], ', '.join('%s %.2f h' % (k[3:], R[k]['share_h']) for k in others),
          ('CARRIED BY (3)(d): %s' % ', '.join(skip)) if skip else 'NOTHING CARRIED BY (3)(d)'), '']
text = '\n'.join(T)


def main(argv):
    if argv[1:] != ['write']:
        sys.exit('### usage: python -X utf8 -u tools/b785_price.py write')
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
