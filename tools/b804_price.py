# -*- coding: utf-8 -*-
"""b804 step zero, (R414)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b802_price.py's form ((R414)(2)(bb): "the price tool" among b802's tools for the kernel), set here to (R414)'s parts for a restatement in
one kernel. THE RECORD CLOSE is priced from the step rows of the newest record close, b803's ((3)(b)), read by its two rows' times and commits,
never typed: its close tools committed (d3900f4a, row 42) to its closing page (dfd6088b, row 46), the root's wait read from
data/b803_author_answers.json (the call's ts and result_ts) and set apart as (R414)(3)(a) sets it. THE DELIVERY IN THE KERNEL (the files
differing, the prints, the tag, [O] read back) is priced from b802's rows ((3)(b): "the delivery in the kernel from b802's"): its group (4)(d)'s
read (b024d6c1, row 30) to its order's line committed and read back (82176166, row 37). THE BUILD: no plan priced this act ((3)(a)); it is
priced from b802's measured build, four groups dispatched in the same kernel (its dispatch tool's commit, ee51a33b, row 12, to its group
(4)(d)'s read, b024d6c1, row 30; 1125 lines by six dispatches), as the slower figure, and from the ruling's count of lines that name the pair
(794, (3)(a)) with the seat's estimate of the new file (REST_NEW, printed so) at b802's measured rate as the faster; each the seat's and printed
so. THE HOUR THE DELIVERY MUST BEGIN ((3)(b)) is printed; group (4)(d) is begun by hour 5, or by that hour where it is sooner, or carried to the
next act of the build by one line ((3)(c)). The ceiling is 8 hours from the opening row; where the table's sum passes 8, the sum is the ceiling
to 10 hours and no further ((3)(a)). The clock stops while the root's question waits; no pause stands at this table, the hours paused printed 0.
THE DISPATCH CAP is set here before any dispatch: 8, (N4)'s "eight or fewer". Writes data/b804_price.txt and data/b804_price.json, each whole,
once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b804_price.py dry|write
"""
import datetime as DT
import io
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
NL = '\n'
CEIL = 8.0
CEIL_MAX = 10.0
LAST_BY = 5.0
PAUSED = 0.0
DISPATCH_CAP = 8
REST_SZ = 0.50     # ### the seat's figure for the rest of step zero: the census of (3)(e), the list of (3)(d), the intake, the read-first and the banks
PAIR_LINES = 794   # ### (R414)(3)(a): "of which 794 lines name the pair of hypotheses"
REST_NEW = 150     # ### the seat's estimate of the new file of (4)(a), [T](1) and [T](2), and of [T](4) in (4)(d)
B802_LINES = 1125
GROUPS = (('(a)', 'the bundle and Tier 1`s supply, [T](1) and [T](2), one new file'),
          ('(b)', 'the files of Schema/ZQ after FamTheta.lean restated, [T](3)'),
          ('(c)', 'the files of Schema/ZQ/EF restated, [T](3)'),
          ('(d)', 'the target [T](4), the theorem of Tier 1 again [T](5) and the controls [T](6)'))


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


OPEN = rows('b804')[0]
assert OPEN['commit'].startswith('7de38d94') and OPEN['at'] == '2026-12-13T04:48:58Z', OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    rec803=span('b803', 42, 46),     # b803's record close: its close tools committed (d3900f4a) to its closing page (dfd6088b)
    del802=span('b802', 30, 37),     # b802's delivery in the kernel: its group (4)(d)'s read (b024d6c1) to its order's line read back (82176166)
    build802=span('b802', 12, 30),   # b802's build: its dispatch tool's commit (ee51a33b) to its group (4)(d)'s read (b024d6c1)
)
assert LIKE['rec803']['ca'] == 'd3900f4a' and LIKE['rec803']['cb'] == 'dfd6088b' and LIKE['rec803']['pb'] == 'closing', LIKE['rec803']
assert LIKE['del802']['ca'] == 'b024d6c1' and LIKE['del802']['cb'] == '82176166', LIKE['del802']
assert LIKE['build802']['ca'] == 'ee51a33b' and LIKE['build802']['cb'] == 'b024d6c1', LIKE['build802']
W803 = root_wait('b803')
assert LIKE['rec803']['at_a'] < W803[0] < W803[1] < LIKE['rec803']['at_b'], W803
CLOSE = round(LIKE['rec803']['h'] - W803[2], 2)
DELIVER = round(LIKE['del802']['h'], 2)
RATE802 = round(B802_LINES / LIKE['build802']['h'])
BUILD_SLOW = round(LIKE['build802']['h'], 2)
BUILD_FAST = round((PAIR_LINES + REST_NEW) / RATE802, 2)
LO = round(SPENT + REST_SZ + max(BUILD_SLOW, BUILD_FAST) + DELIVER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_DELIVER_T = round(CEIL_TAKEN - CLOSE - DELIVER, 2)
LAST_BEGIN_T = min(LAST_BY, BEGIN_DELIVER_T)

L = []
L.append("b804 -- STEP ZERO, (R414)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)" % NOW.isoformat())
L.append('')
L.append("### written by tools/b804_price.py, committed before its run, from b803's step rows for the record close ((3)(b)), its root's wait read from its")
L.append("### answers bank and set apart, b802's rows for the delivery in the kernel and for the build; its json data/b804_price.json written by the same")
L.append("### run. No plan priced this act ((3)(a)); an estimate is the seat's and printed so. THE OPENING ROW is the act's first step row, relay %s at %sZ;" % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append("### every hour below counted from it, the root's wait and the hours paused at the author's word printed apart.")
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('rec803', "b803's record close: its close tools committed, to its closing page"),
                ('del802', "b802's delivery in the kernel: its group (4)(d)'s read to its order's line committed and read back (the files differing, the prints, the tag, [O])"),
                ('build802', "b802's build: its dispatch tool's commit to its group (4)(d)'s read, four groups by six dispatches, %d lines in five new files" % B802_LINES)):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append("  the root's wait inside b803's close: asked %sZ, answered %sZ, %.2f h (data/b803_author_answers.json)" % W803)
L.append('')
L.append("## THE CLOSE, PRICED FIRST ((3)(b)), THE ROOT'S WAIT SET APART ((3)(a))")
L.append("  b803's %.2f h less its root's wait %.2f h = THE PRICE %.2f h" % (LIKE['rec803']['h'], W803[2], CLOSE))
L.append("  THE DELIVERY BEFORE IT ((5), (7)): b802's own, %.2f h, the files differing, the print run, the tag and the order's line in the same kernel" % DELIVER)
L.append("    THE HOUR THE DELIVERY MUST BEGIN ((3)(b)), for the act to end inside the ceiling taken: hour %.2f, %sZ (with no pause and the root's wait "
         "apart; each moves it by its own length)" % (BEGIN_DELIVER_T, (T0 + DT.timedelta(hours=BEGIN_DELIVER_T)).isoformat()))
L.append("    AT THAT HOUR the act stops building where it stands; the kernel's main stays at the last tag unless the whole chain has built green on the act's branch ((3)(c)).")
L.append('')
L.append("## THE BUILD, (4), IN THE RULING'S ORDER, NO PLAN PRICING IT ((3)(a))")
for g, name in GROUPS:
    L.append("  group %s, %s" % (g, name))
L.append("  THE SLOWER FIGURE: b802's measured build, %.2f h for four groups in this kernel (the seat's like, printed so)" % BUILD_SLOW)
L.append("  THE FASTER FIGURE: the ruling's %d lines naming the pair and the seat's %d for the new file and the target, %d lines at b802's measured %d lines an hour, %.2f h"
         % (PAIR_LINES, REST_NEW, PAIR_LINES + REST_NEW, RATE802, BUILD_FAST))
L.append("  THE DISPATCHES: one a group at the least ([T](7)(iv)), THE CAP %d ((N4): eight or fewer)" % DISPATCH_CAP)
L.append("  GROUP (4)(d) BEGUN BY HOUR %.2f, %sZ: hour 5 or the delivery's hour %.2f, whichever is sooner ((3)(c)); not begun by then, "
         "carried to the next act of the build by one line" % (LAST_BEGIN_T, (T0 + DT.timedelta(hours=LAST_BEGIN_T)).isoformat(), BEGIN_DELIVER_T))
L.append("  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat's %.2f h in the sum, printed so" % (SPENT, REST_SZ))
L.append('')
L.append("## THE CEILING AND THE HOURS ((R414)(3)(a)): 8 hours of the clock from the opening row, the root's wait apart, a pause at the author's word apart")
L.append("  the opening row %sZ ; the 8 hours end at %sZ with no pause and no wait ; THE HOURS PAUSED TO THIS TABLE %.2f ; THE ROOT'S WAIT TO THIS TABLE 0.00" % (
    T0.isoformat(), (T0 + DT.timedelta(hours=CEIL)).isoformat(), PAUSED))
L.append('  THE SUM AT THE SLOWER FIGURE: step zero %.2f + %.2f + the build %.2f + the delivery %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    SPENT, REST_SZ, max(BUILD_SLOW, BUILD_FAST), DELIVER, CLOSE, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 10 HOURS ((3)(a)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, ending at %sZ with no pause and no wait' % (CEIL_TAKEN, (T0 + DT.timedelta(hours=CEIL_TAKEN)).isoformat()))
L.append('')
L.append("## THE DISPATCH CAP ((N4)): %d, set here before any dispatch; in SIDE-explicit-formula alone ((14)); a dispatch past it is printed and asks no question" % DISPATCH_CAP)
L.append('')
L.append("### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (b803's, its root's wait apart) ; THE DELIVERY %.2f h (b802's), "
         "BEGUN BY HOUR %.2f ; GROUP (4)(d) BEGUN BY HOUR %.2f ; THE BUILD %.2f TO %.2f h ; THE SUM %.2f h AGAINST 8 h ; THE CEILING %.2f h ; PAUSED 0.00 h ; "
         "THE DISPATCH CAP %d**" % (SPENT, CLOSE, DELIVER, BEGIN_DELIVER_T, LAST_BEGIN_T, min(BUILD_FAST, BUILD_SLOW), max(BUILD_FAST, BUILD_SLOW), LO,
                                    CEIL_TAKEN, DISPATCH_CAP))
text = NL.join(L) + NL
assert '`' not in text.replace('Tier 1`s', ''), 'a backtick in the table'
text = text.replace('Tier 1`s', "Tier 1's")
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         root_waits=dict(b803=W803), close_record=dict(b803=CLOSE, price=CLOSE), deliver_h=DELIVER, begin_deliver_h=BEGIN_DELIVER_T,
         last_begin_h=LAST_BEGIN_T, pair_lines=PAIR_LINES, rest_new=REST_NEW, rate802=RATE802, build_slow_h=BUILD_SLOW,
         build_fast_h=BUILD_FAST, rest_step_zero_h=REST_SZ, sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b804_price.txt', text), ('b804_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
elif sys.argv[1:] != ['dry']:
    sys.exit(__doc__)
