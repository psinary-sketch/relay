# -*- coding: utf-8 -*-
"""b813 step zero, (R423)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b808_price.py's form ((R423)(2)(cc): b808's and b810's tools are this act's), set here to (R423)'s parts. THE RECORD CLOSE and THE
DELIVERY IN THE KERNEL are priced from b808's step rows ((3)(b): "the close and the delivery in the kernel from b808's step rows"), read by
their rows' times and commits, never typed: the close from its close tool committed (44d30052, row 38) to its closing page (56267ab3, row
43), the root's wait read from data/b808_author_answers.json (the call's ts and result_ts) and set apart as (3)(a) sets it; the delivery
from its group (4)(d)'s read (632bf34e, row 27) to its order's line read back at the papers' remote (bc70a90e, row 36): the reads of (5),
the prints, the tag and [O]. b808's prints dispatch with the restore on (d9bc7a25, row 29, to 9248c601, row 31) is TAKEN OUT of it, the
prints of this act being read from the run from source's own axioms file ((5)(iii)). THE RUN FROM SOURCE is priced from b810's banked times
((3)(b)): its completed dispatch built for 146.1 minutes and ran 149.7 (data/b810_closing.txt :51, read here by its line), over a closure of
530 modules (:53); this act's commit holds five more ((3)(a): "a few more modules"), and the run is scaled by the modules, printed so. THE
BUILD: from b808's measured build in this kernel (its dispatch tool's commit, c4e978da, row 12, to its group (4)(d)'s read with the target,
632bf34e, row 27; 542 lines added and 173 removed in 16 files) and from b802's measured build of new mathematics in this kernel (884 lines an
hour, b808's table, data/b808_price.json) for the seat's estimate of this act's added lines (NEW_LINES, printed so); and the seat's own
slower figure for new mathematics written with no local compile and repaired by dispatch (SEAT_BUILD, printed so). THE HOUR THE RUN FROM
SOURCE MUST BE SENT ((3)(b)) is printed; group (4)(c) is begun by hour 3, or by that hour where it is sooner, or carried to the next act of
the build by one line ((3)(c)). The ceiling is 7 hours from the opening row; where the table's sum passes 7, the seat's table governs to 9
hours and no further, with no miss entered for the difference ((3)(a)). The clock stops while the root's question waits; no pause stands at
this table, the hours paused printed 0. THE DISPATCH CAP is set here before any dispatch: 6, (N4)'s "at most 6 dispatches". Writes
data/b813_price.txt and data/b813_price.json, each whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b813_price.py dry|write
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
CEIL = 7.0
CEIL_MAX = 9.0
LAST_BY = 3.0
PAUSED = 0.0
DISPATCH_CAP = 6
REST_SZ = 0.60     # ### the seat's figure for the rest of step zero: the kernel route and its control (b808's took 0.25 h, rows 6 to 8), the list of (3)(d), the ferry scan, the intake, the read-first, the route read of (3)(f) and the banks (b808's rows 9 to 11 took 0.31 h with a census this act has not)
NEW_LINES = 750    # ### the seat's estimate of the lines added: the scale map with the window split and the count carried (about 330), the two halves and their equivalence (about 170), the positive control (about 40), the criterion and the target (about 130), the control at (1, 1, 6) (about 60), and the print list's names; inside (N4)'s 400 to 1,800; printed so
SEAT_BUILD = 2.50  # ### the seat's own slower figure for the build: new mathematics written with no local compile, five build dispatches or fewer beside the one run from source, each read about 0.10 h (b808's dispatches 1 to 4 read 0.10 h each, rows 15 to 27), a repair between; printed so
MODULES_B810 = 530
MODULES_NEW = 5
B808_ADDED, B808_REMOVED, B808_FILES = 542, 173, 16
GROUPS = (('(a)', 'the scale map with a whole factor N and the family\'s configuration carried to the schema\'s strip with its count, [T](1)'),
          ('(b)', 'the two halves over the family\'s configuration (fam_detector, fam_online_nonneg), their equivalence fam_config_criterion, and the positive control pcConfig by ofWide, [T](2) and [T](5)(ii)'),
          ('(c)', 'the criterion at a form with its explicit formula fam_weil_criterion, the target fam_criterion_of_represents_one, and the control at (1, 1, 6), [T](3), [T](4) and [T](5)(i)'))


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


OPEN = rows('b813')[0]
assert OPEN['commit'].startswith('e019aef8') and OPEN['at'] == '2026-12-15T03:14:37Z', OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    rec808=span('b808', 38, 43),     # b808's record close: its close tool committed (44d30052) to its closing page (56267ab3)
    del808=span('b808', 27, 36),     # b808's delivery in the kernel: its group (4)(d)'s read (632bf34e) to its order's line read back (bc70a90e)
    prints808=span('b808', 29, 31),  # b808's prints dispatch with the restore on: its row before (d9bc7a25) to its read (9248c601), TAKEN OUT
    build808=span('b808', 12, 27),   # b808's build: its dispatch tool's commit (c4e978da) to its group (4)(d)'s read with the target (632bf34e)
    disp808=span('b808', 15, 16),    # b808's dispatch 1: its row before (4a539f6d) to its read (83e1fcbe)
)
assert LIKE['rec808']['ca'] == '44d30052' and LIKE['rec808']['cb'] == '56267ab3' and LIKE['rec808']['pb'] == 'record', LIKE['rec808']
assert LIKE['del808']['ca'] == '632bf34e' and LIKE['del808']['cb'] == 'bc70a90e', LIKE['del808']
assert LIKE['prints808']['ca'] == 'd9bc7a25' and LIKE['prints808']['cb'] == '9248c601', LIKE['prints808']
assert LIKE['build808']['ca'] == 'c4e978da' and LIKE['build808']['cb'] == '632bf34e', LIKE['build808']
assert LIKE['disp808']['ca'] == '4a539f6d' and LIKE['disp808']['cb'] == '83e1fcbe', LIKE['disp808']
W808 = root_wait('b808')
assert LIKE['rec808']['at_a'] < W808[0] or W808[0] < LIKE['rec808']['at_b'], W808
CL810 = io.open(os.path.join(D, 'b810_closing.txt'), encoding='utf-8').read().split(NL)
m = re.search(r'dispatch 2, source, run (\d+), sent (\S+), the restore off.*?: KERNEL ; build exit 0 ; .*? ; build ([0-9.]+) min, run ([0-9.]+) min ; stops 0, restarts 0', CL810[50])
assert m, CL810[50][:200]
m2 = re.search(r'the closure of the target (\d+) modules', CL810[52])
assert m2 and int(m2.group(1)) == MODULES_B810, CL810[52][:200]
RUN810_ID, RUN810_SENT, BUILD810_MIN, RUN810_MIN = m.group(1), m.group(2), float(m.group(3)), float(m.group(4))
assert (BUILD810_MIN, RUN810_MIN) == (146.1, 149.7), (BUILD810_MIN, RUN810_MIN)
SOURCE = round(RUN810_MIN * (MODULES_B810 + MODULES_NEW) / MODULES_B810 / 60.0, 2)
CLOSE = round(LIKE['rec808']['h'] - W808[2], 2)
DELIVER_REST = round(LIKE['del808']['h'] - LIKE['prints808']['h'], 2)
DELIVER = round(DELIVER_REST + SOURCE, 2)
RATE808 = round((B808_ADDED + B808_REMOVED) / LIKE['build808']['h'])
RATE802 = json.load(io.open(os.path.join(D, 'b808_price.json'), encoding='utf-8'))['rate802']
BUILD_FAST = round(NEW_LINES / RATE802, 2)
BUILD_MID = round(NEW_LINES / RATE808, 2)
BUILD_SLOW = max(SEAT_BUILD, BUILD_MID, BUILD_FAST)
LO = round(SPENT + REST_SZ + BUILD_SLOW + DELIVER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
SEND_T = round(CEIL_TAKEN - CLOSE - DELIVER, 2)
LAST_BEGIN_T = min(LAST_BY, SEND_T)


def clock(h):
    return (T0 + DT.timedelta(hours=h)).isoformat()


L = []
L.append("b813 -- STEP ZERO, (R423)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)" % NOW.isoformat())
L.append('')
L.append("### written by tools/b813_price.py, committed before its run, from b808's step rows for the record close and the delivery in the kernel ((3)(b)),")
L.append("### its root's wait read from its answers bank and set apart, its prints dispatch taken out; the run from source from b810's banked times")
L.append("### (data/b810_closing.txt :51 and :53, read by their lines); b808's rows and b802's rate for the build; its json data/b813_price.json written by the same run.")
L.append("### An estimate is the seat's and printed so. THE OPENING ROW is the act's first step row, relay %s at %sZ; every hour below counted from it," % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append("### the root's wait and the hours paused at the author's word printed apart.")
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('rec808', "b808's record close: its close tool committed, to its closing page"),
                ('del808', "b808's delivery in the kernel: its group (4)(d)'s read to its order's line read back (the reads of (5), the prints, the tag, [O])"),
                ('prints808', "b808's prints dispatch inside it, the restore on: its row before to its read (TAKEN OUT: this act reads its prints from the run from source)"),
                ('build808', "b808's build: its dispatch tool's commit to its group (4)(d)'s read with the target, %d lines added and %d removed in %d files" % (B808_ADDED, B808_REMOVED, B808_FILES)),
                ('disp808', "b808's dispatch 1 with the restore on: its row before to its read (one group's dispatch)")):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append("  the root's wait inside b808's close: asked %sZ, answered %sZ, %.2f h (data/b808_author_answers.json)" % W808)
L.append("  b810's run from source: run %s sent %s, the restore off, KERNEL, build %.1f min, run %.1f min, stops 0, restarts 0, over %d modules (data/b810_closing.txt :51, :53)" % (
    RUN810_ID, RUN810_SENT, BUILD810_MIN, RUN810_MIN, MODULES_B810))
L.append('')
L.append("## THE CLOSE, PRICED FIRST ((3)(b)), THE ROOT'S WAIT SET APART ((3)(a))")
L.append("  b808's %.2f h less its root's wait %.2f h = THE PRICE %.2f h" % (LIKE['rec808']['h'], W808[2], CLOSE))
L.append("  THE RUN FROM SOURCE ((5)(ii)): b810's %.1f min run scaled by %d modules to %d, = %.2f h, the restore off, four at a time, the workflow at main" % (
    RUN810_MIN, MODULES_B810, MODULES_B810 + MODULES_NEW, SOURCE))
L.append("  THE DELIVERY AROUND IT ((5), (7)): b808's own %.2f h less its prints dispatch %.2f h = %.2f h, the files differing from v0.60 printed, the prints by name read, the reads before the tag, the merge, the tag, main brought forward and [L1]; with the run, %.2f h" % (
    LIKE['del808']['h'], LIKE['prints808']['h'], DELIVER_REST, DELIVER))
L.append("    THE HOUR THE RUN FROM SOURCE MUST BE SENT ((3)(b)), for the tag and the close to stand inside the ceiling taken: hour %.2f, %sZ (with no pause and the root's wait "
         "apart; each moves it by its own length)" % (SEND_T, clock(SEND_T)))
L.append("    AT THAT HOUR the act stops building where it stands; what the last dispatch that returned green holds is sent to the run from source, by (5), where it holds the target; a dispatch still out is read when it returns and printed, nothing built or tagged on it; a file not built green stays on the act's branch, named in the closing, merged nowhere ((3)(c)).")
L.append('')
L.append("## THE BUILD, (4), IN THE RULING'S ORDER")
for g, name in GROUPS:
    L.append("  group %s, %s" % (g, name))
L.append("  THE FASTER FIGURE: the seat's %d lines added at b802's measured %d lines an hour for new mathematics in this kernel, %.2f h" % (NEW_LINES, RATE802, BUILD_FAST))
L.append("  THE MIDDLE FIGURE: the same lines at b808's measured %d lines changed an hour in this kernel, %.2f h" % (RATE808, BUILD_MID))
L.append("  THE SLOWER FIGURE, THE SEAT'S OWN: %.2f h for new mathematics written with no local compile and repaired by dispatch, each dispatch read in about %.2f h (b808's dispatch 1), printed so" % (SEAT_BUILD, LIKE['disp808']['h']))
L.append("  THE DISPATCHES: one a group with the restore on, a repair dispatch where one fails, and the one run from source with the restore off, THE CAP %d ((N4): at most 6)" % DISPATCH_CAP)
L.append("  GROUP (4)(c) BEGUN BY HOUR %.2f, %sZ: hour 3 or the hour of (b) %.2f, whichever is sooner ((3)(c)); not begun by then, "
         "carried to the next act of the build by one line" % (LAST_BEGIN_T, clock(LAST_BEGIN_T), SEND_T))
L.append("  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat's %.2f h in the sum, printed so" % (SPENT, REST_SZ))
L.append('')
L.append("## THE CEILING AND THE HOURS ((R423)(3)(a)): 7 hours of the clock from the opening row, the root's wait apart, a pause at the author's word apart; the seat's table governs to 9")
L.append("  the opening row %sZ ; the 7 hours end at %sZ with no pause and no wait ; THE HOURS PAUSED TO THIS TABLE %.2f ; THE ROOT'S WAIT TO THIS TABLE 0.00" % (
    T0.isoformat(), clock(CEIL), PAUSED))
L.append('  THE SUM AT THE SLOWER FIGURE: step zero %.2f + %.2f + the build %.2f + the delivery %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    SPENT, REST_SZ, BUILD_SLOW, DELIVER, CLOSE, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SEAT\'S TABLE GOVERNS TO 9 HOURS ((3)(a)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, ending at %sZ with no pause and no wait' % (CEIL_TAKEN, clock(CEIL_TAKEN)))
L.append('')
L.append("## THE DISPATCH CAP ((N4)): %d, set here before any dispatch; in SIDE-explicit-formula alone ((14)); the groups' dispatches with the restore on, the run from source with it off ((5)); a dispatch past it is not sent, and the act goes on by (3)(c)" % DISPATCH_CAP)
L.append('')
L.append("### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (b808's, its root's wait apart) ; THE RUN FROM SOURCE %.2f h (b810's, scaled) ; "
         "THE DELIVERY %.2f h WITH IT ; THE RUN SENT BY HOUR %.2f ; GROUP (4)(c) BEGUN BY HOUR %.2f ; THE BUILD %.2f TO %.2f h ; THE SUM %.2f h AGAINST 7 h ; "
         "THE CEILING %.2f h ; PAUSED 0.00 h ; THE DISPATCH CAP %d**" % (SPENT, CLOSE, SOURCE, DELIVER, SEND_T, LAST_BEGIN_T, BUILD_FAST, BUILD_SLOW, LO,
                                                                     CEIL_TAKEN, DISPATCH_CAP))
text = NL.join(L) + NL
assert '`' not in text, 'a backtick in the table'
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         root_waits=dict(b808=W808), close_record=dict(b808=CLOSE, price=CLOSE), source_h=SOURCE, deliver_rest_h=DELIVER_REST, deliver_h=DELIVER,
         send_source_h=SEND_T, send_source_at=clock(SEND_T) + 'Z', last_begin_h=LAST_BEGIN_T,
         last_begin_at=clock(LAST_BEGIN_T) + 'Z', new_lines=NEW_LINES, rate808=RATE808, rate802=RATE802,
         build_fast_h=BUILD_FAST, build_mid_h=BUILD_MID, build_slow_h=BUILD_SLOW, rest_step_zero_h=REST_SZ, sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b813_price.txt', text), ('b813_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
elif sys.argv[1:] != ['dry']:
    sys.exit(__doc__)
