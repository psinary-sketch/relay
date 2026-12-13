# -*- coding: utf-8 -*-
"""b807 step zero, (R417)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b805_price.py's form ((R417)(2)(bk): "the price tool" among b805's tools), set here to (R417)'s parts. THE RECORD CLOSE and THE DELIVERY
IN THE KERNEL are priced from b805's step rows ((3)(b): "the close and the delivery in the kernel from b805's step rows"), read by their rows'
times and commits, never typed: the close from its close tool committed (c8f4d738, row 30) to its closing page (36e2a951, row 34), the root's
wait read from data/b805_author_answers.json (the call's ts and result_ts) and set apart as (3)(a) sets it; the delivery from its groups'
read (5c004f80, row 20) to its order's line read back at the papers' remote (b0bcece3, row 29): the print list, the build of it, the prints by
name, the tag and [O], its prints dispatch sent with the restore on. THE BUILD FROM SOURCE ((3)(b): "the build from source from the banked
times of a run with the restore off") is priced from the run minutes of the banked runs with the restore off that returned KERNEL by the route
b767 made (data/b767_controls.txt dispatches 2 and 17; data/b768_controls.txt dispatch 14, beside, a later and larger kernel), read from
their lines by run number, never typed; the largest taken, and ADDED to b805's delivery whole (the restored prints dispatch's own span is kept
in it as the send and the read, so the figure is the higher one). THE BUILD: from b805's measured build of the same three files for two
families (its dispatch tool's commit, 777408f7, row 10, to its group (4)(c)'s read, 5c004f80, row 20; 448 lines by (3)(a)) and from b802's
measured build of new mathematics in this kernel (ee51a33b, row 12, to b024d6c1, row 30; 1125 lines by six dispatches) as the slower figure;
the seat's estimate of this act's new lines (NEW_LINES, printed so) at b805's rate printed beside. THE HOUR THE DELIVERY MUST BEGIN ((3)(b))
is printed; group (4)(c) is begun by hour 4, or by that hour where it is sooner, or carried to the next act of the build by one line ((3)(c)).
The ceiling is 6 hours from the opening row; where the table's sum passes 6, the sum is the ceiling to 8 hours and no further ((3)(a)). The
clock stops while the root's question waits; no pause stands at this table, the hours paused printed 0. THE DISPATCH CAP is set here before
any dispatch: 6, (N4)'s "six or fewer". Writes data/b807_price.txt and data/b807_price.json, each whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b807_price.py dry|write
"""
import datetime as DT
import io
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
NL = '\n'
CEIL = 6.0
CEIL_MAX = 8.0
LAST_BY = 4.0
PAUSED = 0.0
DISPATCH_CAP = 6
REST_SZ = 0.40     # ### the seat's figure for the rest of step zero: the kernel route and its control (b805's took 0.13 h, rows 3 to 5), the list of new files of (3)(e), the list of (3)(d), the intake, the read-first and the banks
NEW_LINES = 700    # ### the seat's estimate: b805's 448 for the same three files, the general bound, the box of side 2(a + c)k and the character e(nkb/(2a)) adding to each; inside (N4)'s 350 to 1100; printed so
B805_LINES = 448   # ### (3)(a): "b805 wrote the lattice and the inversion for one family in 448 lines of three new files"
B802_LINES = 1125
SOURCE_RUNS = (('b767', '45179932496'), ('b767', '45236921224'), ('b768', '45521560784'))
GROUPS = (('(a)', 'the lattice of every form, [T](1), the seven fields (i) to (iv) and (vi) to (viii), one new file'),
          ('(b)', 'the inversion of every form, [T](2), the field (ix), one new file'),
          ('(c)', 'the supply [T](3), the target [T](4) and the control [T](5), one new file'))


def rows(act):
    return json.load(io.open(os.path.join(D, '%s_steps.json' % act), encoding='utf-8'))['rows']


def t(s):
    return DT.datetime.strptime(s[:19], '%Y-%m-%dT%H:%M:%S')


def span(act, a, b):
    r = rows(act)
    x, y = r[a - 1], r[b - 1]
    h = (t(y['at']) - t(x['at'])).total_seconds() / 3600.0
    return dict(act=act, a=a, b=b, at_a=x['at'][11:19], at_b=y['at'][11:19], ca=x['commit'][:8], cb=y['commit'][:8], h=round(h, 3),
                pa=x.get('phase'), pb=y.get('phase'))


def show(s):
    return '%s rows %d to %d, %s to %s, %.2f h (%s to %s)' % (s['act'], s['a'], s['b'], s['at_a'], s['at_b'], s['h'], s['ca'], s['cb'])


def root_wait(act):
    j = json.load(io.open(os.path.join(D, '%s_author_answers.json' % act), encoding='utf-8'))
    assert len(j['calls']) == 1, (act, len(j['calls']))
    c = j['calls'][0]
    return c['ts'][11:19], c['result_ts'][11:19], round((t(c['result_ts']) - t(c['ts'])).total_seconds() / 3600.0, 3)


def source_run(act, run):
    hits = [l for l in io.open(os.path.join(D, '%s_controls.txt' % act), encoding='utf-8').read().split(NL)
            if re.match(r'^\s+\d+ \| ', l) and ('| run %s |' % run) in l]
    assert len(hits) == 1, (act, run, len(hits))
    l = hits[0]
    assert '| restore off |' in l and '| lane source |' in l and '| KERNEL, exit 0,' in l, l[:200]
    m = re.search(r'minutes (\d+\.\d) \(build (\d+\.\d)\)', l)
    return dict(act=act, run=run, item=l.split('|')[1].strip(), minutes=float(m.group(1)), build=float(m.group(2)), line=l.strip()[:120])


OPEN = rows('b807')[0]
assert OPEN['commit'].startswith('2ce6aaa2') and OPEN['at'] == '2026-12-13T19:46:07Z', OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    rec805=span('b805', 30, 34),     # b805's record close: its close tool committed (c8f4d738) to its closing page (36e2a951)
    del805=span('b805', 20, 29),     # b805's delivery in the kernel: its groups' read (5c004f80) to its order's line read back (b0bcece3)
    prints805=span('b805', 23, 24),  # b805's prints dispatch, the restore on: its row's commit (13d3370f) to its read (819cbef6), inside del805
    build805=span('b805', 10, 20),   # b805's build: its dispatch tool's commit (777408f7) to its group (4)(c)'s read (5c004f80)
    build802=span('b802', 12, 30),   # b802's build: its dispatch tool's commit (ee51a33b) to its group (4)(d)'s read (b024d6c1)
)
assert LIKE['rec805']['ca'] == 'c8f4d738' and LIKE['rec805']['cb'] == '36e2a951' and LIKE['rec805']['pb'] == 'record', LIKE['rec805']
assert LIKE['del805']['ca'] == '5c004f80' and LIKE['del805']['cb'] == 'b0bcece3', LIKE['del805']
assert LIKE['prints805']['ca'] == '13d3370f' and LIKE['prints805']['cb'] == '819cbef6', LIKE['prints805']
assert LIKE['build805']['ca'] == '777408f7' and LIKE['build805']['cb'] == '5c004f80', LIKE['build805']
assert LIKE['build802']['ca'] == 'ee51a33b' and LIKE['build802']['cb'] == 'b024d6c1', LIKE['build802']
W805 = root_wait('b805')
assert LIKE['rec805']['at_a'] < W805[0] < W805[1] < LIKE['rec805']['at_b'], W805
SRC = [source_run(a, r) for a, r in SOURCE_RUNS]
SRC_H = round(max(s['minutes'] for s in SRC) / 60.0, 2)
CLOSE = round(LIKE['rec805']['h'] - W805[2], 2)
DELIVER = round(LIKE['del805']['h'] + SRC_H, 2)
RATE805 = round(B805_LINES / LIKE['build805']['h'])
RATE802 = round(B802_LINES / LIKE['build802']['h'])
BUILD_SLOW = round(LIKE['build802']['h'], 2)
BUILD_FAST = round(NEW_LINES / RATE805, 2)
LO = round(SPENT + REST_SZ + max(BUILD_SLOW, BUILD_FAST) + DELIVER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_DELIVER_T = round(CEIL_TAKEN - CLOSE - DELIVER, 2)
LAST_BEGIN_T = min(LAST_BY, BEGIN_DELIVER_T)


def clock(h):
    return (T0 + DT.timedelta(hours=h)).isoformat()


L = []
L.append("b807 -- STEP ZERO, (R417)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)" % NOW.isoformat())
L.append('')
L.append("### written by tools/b807_price.py, committed before its run, from b805's step rows for the record close and the delivery in the kernel ((3)(b)),")
L.append("### its root's wait read from its answers bank and set apart; the build from source from the banked restore-off runs by b767's route, read")
L.append("### from the controls banks by run number; b805's and b802's rows for the build; its json data/b807_price.json written by the same run.")
L.append("### An estimate is the seat's and printed so. THE OPENING ROW is the act's first step row, relay %s at %sZ; every hour below counted from it," % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append("### the root's wait and the hours paused at the author's word printed apart.")
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('rec805', "b805's record close: its close tool committed, to its closing page"),
                ('del805', "b805's delivery in the kernel: its groups' read to its order's line read back (the print list, its build, the prints, the tag, [O])"),
                ('prints805', "b805's prints dispatch inside it, the restore on: its row's commit to its read"),
                ('build805', "b805's build: its dispatch tool's commit to its group (4)(c)'s read, three groups by three dispatches, %d lines in three new files" % B805_LINES),
                ('build802', "b802's build: its dispatch tool's commit to its group (4)(d)'s read, four groups by six dispatches, %d lines in five new files" % B802_LINES)):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append("  the root's wait inside b805's close: asked %sZ, answered %sZ, %.2f h (data/b805_author_answers.json)" % W805)
for s in SRC:
    L.append("  the build from source, %s run %s (%s), the restore off, lane source, KERNEL exit 0: %.1f minutes, the build %.1f (data/%s_controls.txt)" % (
        s['act'], s['run'], s['item'], s['minutes'], s['build'], s['act']))
L.append('')
L.append("## THE CLOSE, PRICED FIRST ((3)(b)), THE ROOT'S WAIT SET APART ((3)(a))")
L.append("  b805's %.2f h less its root's wait %.2f h = THE PRICE %.2f h" % (LIKE['rec805']['h'], W805[2], CLOSE))
L.append("  THE DELIVERY BEFORE IT ((5), (7)): b805's own %.2f h, the print list, its build, the prints by name, the tag and the order's line in the same kernel," % LIKE['del805']['h'])
L.append("    with THE BUILD FROM SOURCE added whole, the largest banked restore-off run %.2f h (b805's restored prints span %.2f h kept in it as the send and the read): %.2f h" % (
    SRC_H, LIKE['prints805']['h'], DELIVER))
L.append("    THE HOUR THE DELIVERY MUST BEGIN ((3)(b)), for the act to end inside the ceiling taken: hour %.2f, %sZ (with no pause and the root's wait "
         "apart; each moves it by its own length)" % (BEGIN_DELIVER_T, clock(BEGIN_DELIVER_T)))
L.append("    AT THAT HOUR the act stops building where it stands; what the last dispatch that returned green holds is what the act delivers ((3)(c)).")
L.append("    THE RUN FROM SOURCE that stops under the hold (the banked stops at 12 to 18 minutes) or is late: the prints by one dispatch with the restore on, the tag on it ((5)).")
L.append('')
L.append("## THE BUILD, (4), IN THE RULING'S ORDER")
for g, name in GROUPS:
    L.append("  group %s, %s" % (g, name))
L.append("  THE SLOWER FIGURE: b802's measured build of new mathematics, %.2f h for four groups in this kernel at %d lines an hour (the seat's like, printed so)" % (BUILD_SLOW, RATE802))
L.append("  THE FASTER FIGURE: the seat's %d lines for the three new files at b805's measured %d lines an hour, %.2f h" % (NEW_LINES, RATE805, BUILD_FAST))
L.append("  THE DISPATCHES: one a group ((2)(bl)) and the prints at the commit to be tagged, THE CAP %d ((N4): six or fewer)" % DISPATCH_CAP)
L.append("  GROUP (4)(c) BEGUN BY HOUR %.2f, %sZ: hour 4 or the delivery's hour %.2f, whichever is sooner ((3)(c)); not begun by then, "
         "carried to the next act of the build by one line" % (LAST_BEGIN_T, clock(LAST_BEGIN_T), BEGIN_DELIVER_T))
L.append("  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat's %.2f h in the sum, printed so" % (SPENT, REST_SZ))
L.append('')
L.append("## THE CEILING AND THE HOURS ((R417)(3)(a)): 6 hours of the clock from the opening row, the root's wait apart, a pause at the author's word apart")
L.append("  the opening row %sZ ; the 6 hours end at %sZ with no pause and no wait ; THE HOURS PAUSED TO THIS TABLE %.2f ; THE ROOT'S WAIT TO THIS TABLE 0.00" % (
    T0.isoformat(), clock(CEIL), PAUSED))
L.append('  THE SUM AT THE SLOWER FIGURE: step zero %.2f + %.2f + the build %.2f + the delivery %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    SPENT, REST_SZ, max(BUILD_SLOW, BUILD_FAST), DELIVER, CLOSE, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 8 HOURS ((3)(a)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, ending at %sZ with no pause and no wait' % (CEIL_TAKEN, clock(CEIL_TAKEN)))
L.append('')
L.append("## THE DISPATCH CAP ((N4)): %d, set here before any dispatch; in SIDE-explicit-formula alone ((14)); a dispatch past it is printed and asks no question" % DISPATCH_CAP)
L.append('')
L.append("### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (b805's, its root's wait apart) ; THE DELIVERY %.2f h (b805's with the "
         "build from source %.2f h), BEGUN BY HOUR %.2f ; GROUP (4)(c) BEGUN BY HOUR %.2f ; THE BUILD %.2f TO %.2f h ; THE SUM %.2f h AGAINST 6 h ; THE CEILING %.2f h ; "
         "PAUSED 0.00 h ; THE DISPATCH CAP %d**" % (SPENT, CLOSE, DELIVER, SRC_H, BEGIN_DELIVER_T, LAST_BEGIN_T, min(BUILD_FAST, BUILD_SLOW),
                                                  max(BUILD_FAST, BUILD_SLOW), LO, CEIL_TAKEN, DISPATCH_CAP))
text = NL.join(L) + NL
assert '`' not in text, 'a backtick in the table'
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         root_waits=dict(b805=W805), source_runs=SRC, source_h=SRC_H, close_record=dict(b805=CLOSE, price=CLOSE), deliver_h=DELIVER,
         begin_deliver_h=BEGIN_DELIVER_T, begin_deliver_at=clock(BEGIN_DELIVER_T) + 'Z', last_begin_h=LAST_BEGIN_T,
         last_begin_at=clock(LAST_BEGIN_T) + 'Z', new_lines=NEW_LINES, b805_lines=B805_LINES, rate805=RATE805, rate802=RATE802,
         build_slow_h=BUILD_SLOW, build_fast_h=BUILD_FAST, rest_step_zero_h=REST_SZ, sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b807_price.txt', text), ('b807_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
elif sys.argv[1:] != ['dry']:
    sys.exit(__doc__)
