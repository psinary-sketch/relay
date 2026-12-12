# -*- coding: utf-8 -*-
"""b802 step zero, (R412)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b801_price.py carried by (R412)(2)(av) (fold.py carry, data/b802_carry_price.txt), the newest price tool that ran, and its rows set
here to (R412)'s parts for a build in one kernel. THE RECORD CLOSE is priced from the step rows of the newest record close, b801's ((3)(b)),
read by its two rows' times and commits, never typed: its close tool carried and committed (17c7e4a1, row 37) to its closing page (79f94b81,
row 45), the root's wait read from data/b801_author_answers.json (the call's ts and result_ts) and set apart as (R412)(3)(a) sets it. THE
DELIVERY IN THE KERNEL (the files differing, the prints, the tag, [O] read back) is priced from b801's rows ((3)(b): "the delivery in the
kernel from b801's"): its group (4)(d)'s read (bbe688ea, row 29) to its order's line banked and read back (edc7963d, row 36). THE BUILD is
priced from the plan (data/b791_family_plan.txt :66, T1-e: 620 lines, 3 to 5 dispatches) at the slower and the faster of the plan's rates
(:26, 166 and 305 lines an hour), split over the four groups of (4) in the proportion of the control's four files ((3)(a): Lines.lean 351,
ZeroSum.lean 158, FullLine.lean 213 and Main.lean 212 lines, 934 in all, read at v0.55), the split the seat's and printed so; b801's measured
build (1556 lines, its dispatch tool's commit, d9e20ffd, row 13, to its group (4)(d)'s read, bbe688ea, row 29) and its four dispatches
printed beside and not used, as (3)(a) asks ("the seat sets them beside these in the price table"). THE HOUR THE DELIVERY MUST BEGIN ((3)(b))
is printed; the explicit formula's group (4)(d) is begun by hour 5, or by that hour where it is sooner, or carried to the next act of the
build by one line ((3)(c)). The ceiling is 8 hours from the opening row; where the table's sum passes 8, the sum is the ceiling to 10 hours
and no further ((3)(a)). The clock stops while the root's question waits; no pause stands at this table, the hours paused printed 0. THE
DISPATCH CAP is set here before any dispatch: 7, (N4)'s "seven or fewer". Writes data/b802_price.txt and data/b802_price.json, each whole,
once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b802_price.py dry|write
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
DISPATCH_CAP = 7
REST_SZ = 0.40     # ### the seat's figure for the rest of step zero: the lists of (3)(d) and (3)(e), the citation check, the scans and intake, the banks
PLAN_T1E = 620
SLOW, FAST = 166.0, 305.0
CONTROL = (('(a)', 'the lines, with the control [T](6)', 'Lines.lean', 351),
           ('(b)', 'the zero sum', 'ZeroSum.lean', 158),
           ('(c)', 'the full line', 'FullLine.lean', 213),
           ('(d)', 'the explicit formula, the body and the target [T](5)', 'Main.lean', 212))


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


OPEN = rows('b802')[0]
assert OPEN['commit'].startswith('bc6557f0') and OPEN['at'] == '2026-12-12T17:24:44Z', OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    rec801=span('b801', 37, 45),     # b801's record close: its close tool carried and committed (17c7e4a1) to its closing page (79f94b81)
    del801=span('b801', 29, 36),     # b801's delivery in the kernel: its group (4)(d)'s read (bbe688ea) to its order's line read back (edc7963d)
)
assert LIKE['rec801']['ca'] == '17c7e4a1' and LIKE['rec801']['cb'] == '79f94b81' and LIKE['rec801']['pb'] == 'closing', LIKE['rec801']
assert LIKE['del801']['ca'] == 'bbe688ea' and LIKE['del801']['cb'] == 'edc7963d', LIKE['del801']
W801 = root_wait('b801')
assert LIKE['rec801']['at_a'] < W801[0] < W801[1] < LIKE['rec801']['at_b'], W801
CLOSE = round(LIKE['rec801']['h'] - W801[2], 2)
DELIVER = round(LIKE['del801']['h'], 2)
B801 = span('b801', 13, 29)
assert B801['ca'] == 'd9e20ffd' and B801['cb'] == 'bbe688ea', B801
RATE801 = round(1556 / B801['h'])

PL = io.open(os.path.join(D, 'b791_family_plan.txt'), encoding='utf-8').read().split('\n')
assert PL[65].startswith('  T1-e   1     groups 10b') and '620   3-5          5.5-7.2 INSIDE 10 h' in PL[65], PL[65]
assert PL[25].startswith('  THE RANGES: 166-305 lines an hour'), PL[25][:40]
CTRL_LINES = sum(c[3] for c in CONTROL)
assert CTRL_LINES == 934, CTRL_LINES
GROUPS = []
for g, name, f, n in CONTROL:
    lines = round(PLAN_T1E * n / CTRL_LINES)
    GROUPS.append(dict(group=g, name=name, control_file=f, control_lines=n, lines=lines, h_slow=round(lines / SLOW, 2), h_fast=round(lines / FAST, 2)))
BUILD_SLOW = round(sum(g['h_slow'] for g in GROUPS), 2)
BUILD_FAST = round(sum(g['h_fast'] for g in GROUPS), 2)
LO = round(SPENT + REST_SZ + BUILD_SLOW + DELIVER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_DELIVER_T = round(CEIL_TAKEN - CLOSE - DELIVER, 2)
LAST_BEGIN_T = min(LAST_BY, BEGIN_DELIVER_T)

L = []
L.append("b802 -- STEP ZERO, (R412)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)" % NOW.isoformat())
L.append('')
L.append("### written by tools/b802_price.py, committed before its run, from b801's step rows for the record close ((3)(b)), its root's wait read from its")
L.append("### answers bank and set apart, b801's rows for the delivery in the kernel, and the plan's own lines for the build; its json data/b802_price.json")
L.append("### written by the same run. An estimate is the seat's and printed so. THE OPENING ROW is the act's first step row, relay %s at %sZ; every" % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append("### hour below counted from it, the root's wait and the hours paused at the author's word printed apart.")
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('rec801', "b801's record close: its close tool carried and committed, to its closing page"),
                ('del801', "b801's delivery in the kernel: its group (4)(d)'s read to its order's line banked and read back (the files differing, the prints, the tag, [O])")):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append("  the root's wait inside b801's close: asked %sZ, answered %sZ, %.2f h (data/b801_author_answers.json)" % W801)
L.append("  BESIDE, NOT USED ((3)(a)): b801's build, %s, 1556 lines in six new files by 4 dispatches, about %d lines an hour (the seat's figure), "
         "where the plan priced 907 lines and the control's four files held 1015" % (show(B801), RATE801))
L.append('')
L.append("## THE CLOSE, PRICED FIRST ((3)(b)), THE ROOT'S WAIT SET APART ((3)(a))")
L.append("  b801's %.2f h less its root's wait %.2f h = THE PRICE %.2f h" % (LIKE['rec801']['h'], W801[2], CLOSE))
L.append("  THE DELIVERY BEFORE IT ((5), (7)): b801's own, %.2f h, the files differing, the print run, the tag and the order's line in the same kernel" % DELIVER)
L.append("    THE HOUR THE DELIVERY MUST BEGIN ((3)(b)), for the act to end inside the ceiling taken: hour %.2f, %sZ (with no pause and the root's wait "
         "apart; each moves it by its own length)" % (BEGIN_DELIVER_T, (T0 + DT.timedelta(hours=BEGIN_DELIVER_T)).isoformat()))
L.append("    AT THAT HOUR the act stops building where it stands and delivers what the last dispatch that returned green holds ((3)(c), (5)).")
L.append('')
L.append("## THE BUILD, (4), BY THE PLAN'S OWN LINES (data/b791_family_plan.txt :26 the rates, :66 T1-e), IN THE RULING'S ORDER, SPLIT BY THE CONTROL'S FILES")
for g in GROUPS:
    L.append("  group %s, %s (the control's %s, %d lines): %d lines, the seat's split ; %.2f h at 166 lines an hour, %.2f h at 305" % (
        g['group'], g['name'], g['control_file'], g['control_lines'], g['lines'], g['h_slow'], g['h_fast']))
L.append("  THE FOUR GROUPS: the plan's %d lines (the control's %d) ; %.2f h at the slower rate, %.2f h at the faster ; the plan's 3 to 5 dispatches, "
         "THE CAP %d ((N4): seven or fewer)" % (PLAN_T1E, CTRL_LINES, BUILD_SLOW, BUILD_FAST, DISPATCH_CAP))
L.append("  THE EXPLICIT FORMULA'S GROUP (4)(d) BEGUN BY HOUR %.2f, %sZ: hour 5 or the delivery's hour %.2f, whichever is sooner ((3)(c)); not begun by then, "
         "carried to the next act of the build by one line" % (LAST_BEGIN_T, (T0 + DT.timedelta(hours=LAST_BEGIN_T)).isoformat(), BEGIN_DELIVER_T))
L.append("  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat's %.2f h in the sum, printed so" % (SPENT, REST_SZ))
L.append('')
L.append("## THE CEILING AND THE HOURS ((R412)(3)(a)): 8 hours of the clock from the opening row, the root's wait apart, a pause at the author's word apart")
L.append("  the opening row %sZ ; the 8 hours end at %sZ with no pause and no wait ; THE HOURS PAUSED TO THIS TABLE %.2f ; THE ROOT'S WAIT TO THIS TABLE 0.00" % (
    T0.isoformat(), (T0 + DT.timedelta(hours=CEIL)).isoformat(), PAUSED))
L.append('  THE SUM AT THE SLOWER RATE: step zero %.2f + %.2f + the build %.2f + the delivery %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    SPENT, REST_SZ, BUILD_SLOW, DELIVER, CLOSE, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 10 HOURS ((3)(a)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, ending at %sZ with no pause and no wait' % (CEIL_TAKEN, (T0 + DT.timedelta(hours=CEIL_TAKEN)).isoformat()))
L.append('')
L.append("## THE DISPATCH CAP ((N4)): %d, set here before any dispatch; in SIDE-explicit-formula alone ((14)); a dispatch past it is printed and asks no question" % DISPATCH_CAP)
L.append('')
L.append("### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (b801's, its root's wait apart) ; THE DELIVERY %.2f h, "
         "BEGUN BY HOUR %.2f ; GROUP (4)(d) BEGUN BY HOUR %.2f ; THE BUILD %d LINES, %.2f TO %.2f h ; THE SUM %.2f h AGAINST 8 h ; THE CEILING %.2f h ; PAUSED 0.00 h ; "
         "THE DISPATCH CAP %d**" % (SPENT, CLOSE, DELIVER, BEGIN_DELIVER_T, LAST_BEGIN_T, PLAN_T1E, BUILD_FAST, BUILD_SLOW, LO, CEIL_TAKEN, DISPATCH_CAP))
text = NL.join(L) + NL
assert '`' not in text, 'a backtick in the table'
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         root_waits=dict(b801=W801), close_record=dict(b801=CLOSE, price=CLOSE), deliver_h=DELIVER, begin_deliver_h=BEGIN_DELIVER_T,
         last_begin_h=LAST_BEGIN_T, groups=GROUPS, plan_lines=PLAN_T1E, control_lines=CTRL_LINES, build_slow_h=BUILD_SLOW,
         build_fast_h=BUILD_FAST, build801=B801, rate801=RATE801, rest_step_zero_h=REST_SZ, sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b802_price.txt', text), ('b802_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
elif sys.argv[1:] != ['dry']:
    sys.exit(__doc__)
