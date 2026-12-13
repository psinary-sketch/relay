# -*- coding: utf-8 -*-
"""b805 step zero, (R415)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b804_price.py's form ((R415)(2)(be): "the price tool" among b804's tools), set here to (R415)'s parts. THE RECORD CLOSE and THE DELIVERY
IN THE KERNEL are priced from b804's step rows ((3)(b): "the close and the delivery in the kernel from b804's step rows"), read by their rows'
times and commits, never typed: the close from its close tool committed (4d5f5dfb, row 34) to its closing page (ea2805f2, row 39), the root's
wait read from data/b804_author_answers.json (the call's ts and result_ts) and set apart as (3)(a) sets it; the delivery from its groups'
read (488ee1ee, row 22) to its order's line read back at the papers' remote (10527464, row 33): the print list, the build of it, the prints by
name, the tag and [O]. THE BUILD: the plan priced T2 at 634 lines in six groups, three to five dispatches and 5.6 to 7.3 hours with its close
(data/b791_family_plan.txt :67, as (3)(a) quotes it), printed beside; the table prices the build from b802's measured build of new mathematics
in this kernel (its dispatch tool's commit, ee51a33b, row 12, to its group (4)(d)'s read, b024d6c1, row 30; 1125 lines by six dispatches) as
the slower figure, and from the seat's estimate of the act's new lines (NEW_LINES, from (3)(a)'s 301 + 103 lines of Tier 1's two files and the
15 + 2 of the supply and the target, printed so) at b802's measured rate as the faster; b804's build, a restatement (c2341465, row 13, to
488ee1ee, row 22), is printed beside and not used. THE HOUR THE DELIVERY MUST BEGIN ((3)(b)) is printed; group (4)(c) is begun by hour 4, or by
that hour where it is sooner, or carried to the next act of the build by one line ((3)(c)). The ceiling is 6 hours from the opening row; where
the table's sum passes 6, the sum is the ceiling to 8 hours and no further ((3)(a)). The clock stops while the root's question waits; no pause
stands at this table, the hours paused printed 0. THE DISPATCH CAP is set here before any dispatch: 5, (N4)'s "five or fewer". Writes
data/b805_price.txt and data/b805_price.json, each whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b805_price.py dry|write
"""
import datetime as DT
import io
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
NL = '\n'
CEIL = 6.0
CEIL_MAX = 8.0
LAST_BY = 4.0
PAUSED = 0.0
DISPATCH_CAP = 5
REST_SZ = 0.40     # ### the seat's figure for the rest of step zero: the list of new files and the citation check of (3)(e), the list of (3)(d), the intake, the read-first and the banks
NEW_LINES = 450    # ### the seat's estimate: Tier 1's two files 301 + 103 ((3)(a)), the supply 15 and the target 2, the control and the heads; printed so
PLAN_LINES = 634   # ### (3)(a): "the plan priced T2 at 634 lines in six groups"
PLAN_H = (5.6, 7.3)
B802_LINES = 1125
GROUPS = (('(a)', 'the lattice at b = 0, [T](1), the eight fields other than the inversion, one new file'),
          ('(b)', 'the theta inversion at b = 0, [T](2), the field (ix), one new file'),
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


OPEN = rows('b805')[0]
assert OPEN['commit'].startswith('4122cd05') and OPEN['at'] == '2026-12-13T15:31:54Z', OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    rec804=span('b804', 34, 39),     # b804's record close: its close tool committed (4d5f5dfb) to its closing page (ea2805f2)
    del804=span('b804', 22, 33),     # b804's delivery in the kernel: its groups' read (488ee1ee) to its order's line read back (10527464)
    build802=span('b802', 12, 30),   # b802's build: its dispatch tool's commit (ee51a33b) to its group (4)(d)'s read (b024d6c1)
    build804=span('b804', 13, 22),   # b804's build, a restatement, printed beside: its dispatch tool's commit (c2341465) to its groups' read (488ee1ee)
)
assert LIKE['rec804']['ca'] == '4d5f5dfb' and LIKE['rec804']['cb'] == 'ea2805f2' and LIKE['rec804']['pb'] == 'closing', LIKE['rec804']
assert LIKE['del804']['ca'] == '488ee1ee' and LIKE['del804']['cb'] == '10527464', LIKE['del804']
assert LIKE['build802']['ca'] == 'ee51a33b' and LIKE['build802']['cb'] == 'b024d6c1', LIKE['build802']
assert LIKE['build804']['ca'] == 'c2341465' and LIKE['build804']['cb'] == '488ee1ee', LIKE['build804']
W804 = root_wait('b804')
assert LIKE['rec804']['at_a'] < W804[0] < W804[1] < LIKE['rec804']['at_b'], W804
CLOSE = round(LIKE['rec804']['h'] - W804[2], 2)
DELIVER = round(LIKE['del804']['h'], 2)
RATE802 = round(B802_LINES / LIKE['build802']['h'])
BUILD_SLOW = round(LIKE['build802']['h'], 2)
BUILD_FAST = round(NEW_LINES / RATE802, 2)
LO = round(SPENT + REST_SZ + max(BUILD_SLOW, BUILD_FAST) + DELIVER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_DELIVER_T = round(CEIL_TAKEN - CLOSE - DELIVER, 2)
LAST_BEGIN_T = min(LAST_BY, BEGIN_DELIVER_T)

L = []
L.append("b805 -- STEP ZERO, (R415)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)" % NOW.isoformat())
L.append('')
L.append("### written by tools/b805_price.py, committed before its run, from b804's step rows for the record close and the delivery in the kernel ((3)(b)),")
L.append("### its root's wait read from its answers bank and set apart, b802's rows for the build; its json data/b805_price.json written by the same run.")
L.append("### An estimate is the seat's and printed so. THE OPENING ROW is the act's first step row, relay %s at %sZ; every hour below counted from it," % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append("### the root's wait and the hours paused at the author's word printed apart.")
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('rec804', "b804's record close: its close tool committed, to its closing page"),
                ('del804', "b804's delivery in the kernel: its groups' read to its order's line read back (the print list, its build, the prints, the tag, [O])"),
                ('build802', "b802's build: its dispatch tool's commit to its group (4)(d)'s read, four groups by six dispatches, %d lines in five new files" % B802_LINES),
                ('build804', "b804's build, a restatement, beside and not used: its dispatch tool's commit to its groups' read")):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append("  the root's wait inside b804's close: asked %sZ, answered %sZ, %.2f h (data/b804_author_answers.json)" % W804)
L.append('')
L.append("## THE CLOSE, PRICED FIRST ((3)(b)), THE ROOT'S WAIT SET APART ((3)(a))")
L.append("  b804's %.2f h less its root's wait %.2f h = THE PRICE %.2f h" % (LIKE['rec804']['h'], W804[2], CLOSE))
L.append("  THE DELIVERY BEFORE IT ((5), (7)): b804's own, %.2f h, the print list, its build, the prints by name, the tag and the order's line in the same kernel" % DELIVER)
L.append("    THE HOUR THE DELIVERY MUST BEGIN ((3)(b)), for the act to end inside the ceiling taken: hour %.2f, %sZ (with no pause and the root's wait "
         "apart; each moves it by its own length)" % (BEGIN_DELIVER_T, (T0 + DT.timedelta(hours=BEGIN_DELIVER_T)).isoformat()))
L.append("    AT THAT HOUR the act stops building where it stands; what the last dispatch that returned green holds is what the act delivers ((3)(c)).")
L.append('')
L.append("## THE BUILD, (4), IN THE RULING'S ORDER")
for g, name in GROUPS:
    L.append("  group %s, %s" % (g, name))
L.append("  THE PLAN'S FIGURE, beside: %d lines in six groups, three to five dispatches, %.1f to %.1f h with its close (data/b791_family_plan.txt :67 by (3)(a))" % ((PLAN_LINES,) + PLAN_H))
L.append("  THE SLOWER FIGURE: b802's measured build of new mathematics, %.2f h for four groups in this kernel (the seat's like, printed so)" % BUILD_SLOW)
L.append("  THE FASTER FIGURE: the seat's %d lines for the three new files at b802's measured %d lines an hour, %.2f h" % (NEW_LINES, RATE802, BUILD_FAST))
L.append("  THE DISPATCHES: one a group ((2)(bf)), THE CAP %d ((N4): five or fewer)" % DISPATCH_CAP)
L.append("  GROUP (4)(c) BEGUN BY HOUR %.2f, %sZ: hour 4 or the delivery's hour %.2f, whichever is sooner ((3)(c)); not begun by then, "
         "carried to the next act of the build by one line" % (LAST_BEGIN_T, (T0 + DT.timedelta(hours=LAST_BEGIN_T)).isoformat(), BEGIN_DELIVER_T))
L.append("  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat's %.2f h in the sum, printed so" % (SPENT, REST_SZ))
L.append('')
L.append("## THE CEILING AND THE HOURS ((R415)(3)(a)): 6 hours of the clock from the opening row, the root's wait apart, a pause at the author's word apart")
L.append("  the opening row %sZ ; the 6 hours end at %sZ with no pause and no wait ; THE HOURS PAUSED TO THIS TABLE %.2f ; THE ROOT'S WAIT TO THIS TABLE 0.00" % (
    T0.isoformat(), (T0 + DT.timedelta(hours=CEIL)).isoformat(), PAUSED))
L.append('  THE SUM AT THE SLOWER FIGURE: step zero %.2f + %.2f + the build %.2f + the delivery %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    SPENT, REST_SZ, max(BUILD_SLOW, BUILD_FAST), DELIVER, CLOSE, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 8 HOURS ((3)(a)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, ending at %sZ with no pause and no wait' % (CEIL_TAKEN, (T0 + DT.timedelta(hours=CEIL_TAKEN)).isoformat()))
L.append('')
L.append("## THE DISPATCH CAP ((N4)): %d, set here before any dispatch; in SIDE-explicit-formula alone ((14)); a dispatch past it is printed and asks no question" % DISPATCH_CAP)
L.append('')
L.append("### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (b804's, its root's wait apart) ; THE DELIVERY %.2f h (b804's), "
         "BEGUN BY HOUR %.2f ; GROUP (4)(c) BEGUN BY HOUR %.2f ; THE BUILD %.2f TO %.2f h ; THE SUM %.2f h AGAINST 6 h ; THE CEILING %.2f h ; PAUSED 0.00 h ; "
         "THE DISPATCH CAP %d**" % (SPENT, CLOSE, DELIVER, BEGIN_DELIVER_T, LAST_BEGIN_T, min(BUILD_FAST, BUILD_SLOW), max(BUILD_FAST, BUILD_SLOW), LO,
                                    CEIL_TAKEN, DISPATCH_CAP))
text = NL.join(L) + NL
assert '`' not in text, 'a backtick in the table'
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         root_waits=dict(b804=W804), close_record=dict(b804=CLOSE, price=CLOSE), deliver_h=DELIVER, begin_deliver_h=BEGIN_DELIVER_T,
         last_begin_h=LAST_BEGIN_T, new_lines=NEW_LINES, plan_lines=PLAN_LINES, plan_h=PLAN_H, rate802=RATE802, build_slow_h=BUILD_SLOW,
         build_fast_h=BUILD_FAST, rest_step_zero_h=REST_SZ, sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b805_price.txt', text), ('b805_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
elif sys.argv[1:] != ['dry']:
    sys.exit(__doc__)
