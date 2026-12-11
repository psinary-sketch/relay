# -*- coding: utf-8 -*-
"""b799 step zero, (R409)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b798_price.py's form carried by (R409)(2)(am), its rows set to (R409)'s parts. THE RECORD CLOSE is priced from b798's step rows
((3)(b): "from b798's step rows"), read by its two rows' times and commits, never typed: its close tools committed (28340888, row 33) to its
closing page (0e800382, row 39), the root's wait read from data/b798_author_answers.json (the call's ts and result_ts) and set apart as
(R409)(3)(a) sets it. THE DELIVERY (the files differing, the prints, the tag, [O]) is priced by b798's own rows from group (4)(c)'s read
(row 24) to the ledger banks (row 32), the delivery b798 made in the same kernel by the same tools. THE BUILD is priced from the plan
(data/b791_family_plan.txt, its parts (3), (5) and (6)), read from the plan's own lines and asserted: groups 7 and 8 in the ruling's order
((4): the zeros, then the count), their Tier 1 lines at the slower and the faster of the four control acts' rates, b798's measured rate
printed beside and not used. THE HOUR THE DELIVERY MUST BEGIN ((3)(c)'s "the hour of (b)") is printed; the count group is begun by hour 4
or by that hour where it is sooner. The ceiling is 6 hours from the opening row; where the table's sum passes 6, the sum is the ceiling to
8 hours and no further ((3)(a)). The clock stops while the root's question waits; no pause stands at this table, the hours paused printed
0. The dispatch cap is set here before any dispatch: 5, (N4)'s. Writes data/b799_price.txt and data/b799_price.json, each whole, once
(mode x); `dry` writes nothing.

  python -X utf8 -u tools/b799_price.py dry|write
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


OPEN = rows('b799')[0]
assert OPEN['commit'].startswith('570473f4') and OPEN['at'] == '2026-12-11T23:26:11Z', OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    rec798=span('b798', 33, 39),     # b798's record close: its close and remote-heads tools committed (28340888) to its closing page (0e800382)
    del798=span('b798', 24, 32),     # b798's delivery: group (4)(c)'s read (18fcd6a5) to the ledger banks of its order line (f6dfcfc8)
    build798=span('b798', 11, 24),   # b798's build: the dispatch tool's commit (02916078) to group (4)(c)'s read (18fcd6a5)
    disp798=span('b798', 14, 16),    # b798's first dispatch: the row before the send (148851d2) to the group read (8c08b7b6)
)
assert LIKE['rec798']['ca'] == '28340888' and LIKE['rec798']['cb'] == '0e800382' and LIKE['rec798']['pb'] == 'closing', LIKE['rec798']
assert LIKE['del798']['ca'] == '18fcd6a5' and LIKE['del798']['cb'] == 'f6dfcfc8', LIKE['del798']
assert LIKE['build798']['ca'] == '02916078' and LIKE['disp798']['ca'] == '148851d2' and LIKE['disp798']['cb'] == '8c08b7b6', (LIKE['build798'], LIKE['disp798'])
W798 = root_wait('b798')
assert LIKE['rec798']['at_a'] < W798[0] < W798[1] < LIKE['rec798']['at_b'], W798
CLOSE = round(LIKE['rec798']['h'] - W798[2], 2)
DELIVER = round(LIKE['del798']['h'], 2)
RATE798 = round(1037 / LIKE['build798']['h'])

PL = io.open(os.path.join(D, 'b791_family_plan.txt'), encoding='utf-8').read().split('\n')
assert PL[63].startswith('  T1-c   1     groups 7, 8') and '544   2-4          5.3-6.8 INSIDE 10 h' in PL[63], PL[63]
assert PL[25].startswith('  THE RANGES: 166-305 lines an hour'), PL[25][:40]
GROUPS = []
for k, ln, name, part in ((7, 48, 'the zeros', '(4)(a), [T](1), [T](2), with the control [T](5)'),
                          (8, 50, 'the count', '(4)(b), [T](3), with the target [T](4)')):
    s = PL[ln]
    assert s.startswith('  %d %s' % (k, name)), s[:60]
    lines = int(s.split('|')[1].split()[0])
    disp = s.split('|')[1].split()[1]
    GROUPS.append(dict(group=k, name=name, part=part, lines=lines, disp=disp, plan_line=ln + 1))
PLAN_LINES = sum(g['lines'] for g in GROUPS)
assert PLAN_LINES == 544, PLAN_LINES
SLOW, FAST = 166.0, 305.0
for g in GROUPS:
    g['h_slow'] = round(g['lines'] / SLOW, 2)
    g['h_fast'] = round(g['lines'] / FAST, 2)
BUILD_SLOW = round(sum(g['h_slow'] for g in GROUPS), 2)
BUILD_FAST = round(sum(g['h_fast'] for g in GROUPS), 2)
REST_SZ = 0.40       # the seat's figure for the rest of step zero: the list of (3)(d), the new files' list, the citation check, the scans and intake, the banks
BEGIN_DELIVER = round(CEIL - CLOSE - DELIVER, 2)
LAST_BEGIN = min(LAST_BY, BEGIN_DELIVER)
LO = round(SPENT + REST_SZ + BUILD_SLOW + DELIVER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)

L = []
L.append("b799 -- STEP ZERO, (R409)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)" % NOW.isoformat())
L.append('')
L.append("### written by tools/b799_price.py, committed before its run, from b798's step rows ((3)(b)), its root's wait read from its answers bank and")
L.append("### set apart, b798's rows for the delivery in the same kernel, and the plan's own lines for the build; its json data/b799_price.json written")
L.append("### by the same run. An estimate is the seat's and printed so. THE OPENING ROW is the act's first step row, relay %s at %sZ; every hour" % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append("### below counted from it, the root's wait and the hours paused at the author's word printed apart.")
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('rec798', "b798's record close: its close and remote-heads tools committed to its closing page"),
                ('del798', "b798's delivery: group (4)(c)'s read to the ledger banks of its order line (the files differing, the prints, the tag, [O])"),
                ('build798', "b798's build: the dispatch tool's commit to group (4)(c)'s read, 1037 lines in three dispatches"),
                ('disp798', "b798's first dispatch: the row before the send to the group's read")):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append("  the root's wait inside b798's close: asked %sZ, answered %sZ, %.2f h (data/b798_author_answers.json)" % W798)
L.append('')
L.append("## THE CLOSE, PRICED FIRST ((3)(b)), THE ROOT'S WAIT SET APART ((3)(a))")
L.append("  b798's %.2f h less its root's wait %.2f h = THE PRICE %.2f h" % (LIKE['rec798']['h'], W798[2], CLOSE))
L.append("  THE DELIVERY BEFORE IT ((5), (7)): b798's own, %.2f h, the files differing, the print run, the tag and the order's line in the same kernel" % DELIVER)
L.append("    THE HOUR THE DELIVERY MUST BEGIN, (3)(c)'s hour of (b), for the act to end inside %d hours: hour %.2f, %sZ (with no pause and the root's wait "
         "apart; each moves it by its own length)" % (CEIL, BEGIN_DELIVER, (T0 + DT.timedelta(hours=BEGIN_DELIVER)).isoformat()))
L.append('    AT THAT HOUR the act stops building where it stands and delivers the last commit whose dispatch returned green ((3)(c), (10)).')
L.append('')
L.append("## THE BUILD, (4), BY THE PLAN'S OWN LINES (data/b791_family_plan.txt :26 the rates, :49 and :51 the groups, :64 T1-c), IN THE RULING'S ORDER")
for g in GROUPS:
    L.append('  group %d, %s, %s (plan :%d): %d lines, dispatches %s ; %.2f h at 166 lines an hour, %.2f h at 305' % (
        g['group'], g['name'], g['part'], g['plan_line'], g['lines'], g['disp'], g['h_slow'], g['h_fast']))
L.append("  THE TWO GROUPS: %d lines (the plan's T1-c 544) ; %.2f h at the slower rate, %.2f h at the faster ; "
         "the plan's 2 to 4 dispatches, THE CAP %d ((N4): five or fewer)" % (PLAN_LINES, BUILD_SLOW, BUILD_FAST, DISPATCH_CAP))
L.append("  BESIDE, NOT USED: b798's measured rate, 1037 lines over %.2f h of building, about %d lines an hour (the seat's figure)" % (LIKE['build798']['h'], RATE798))
L.append("  THE COUNT GROUP BEGUN BY HOUR %.2f, %sZ: hour 4 or the delivery's hour %.2f, whichever is sooner ((3)(c)); not begun by then, carried to T1-d by one line" % (
    LAST_BEGIN, (T0 + DT.timedelta(hours=LAST_BEGIN)).isoformat(), BEGIN_DELIVER))
L.append("  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat's %.2f h in the sum, printed so" % (SPENT, REST_SZ))
L.append('')
L.append("## THE CEILING AND THE HOURS ((R409)(3)(a)): 6 hours of the clock from the opening row, the root's wait apart, a pause at the author's word apart")
L.append("  the opening row %sZ ; the 6 hours end at %sZ with no pause and no wait ; THE HOURS PAUSED TO THIS TABLE %.2f ; THE ROOT'S WAIT TO THIS TABLE 0.00" % (
    T0.isoformat(), (T0 + DT.timedelta(hours=CEIL)).isoformat(), PAUSED))
L.append('  THE SUM AT THE SLOWER RATE: step zero %.2f + %.2f + the build %.2f + the delivery %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    SPENT, REST_SZ, BUILD_SLOW, DELIVER, CLOSE, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 8 HOURS ((3)(a)), %.2f h TAKEN' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h' % CEIL_TAKEN)
L.append('')
L.append("## THE DISPATCH CAP ((N4)): %d, set here before any dispatch; in SIDE-explicit-formula alone ((14)); a dispatch past it is printed and asks no question" % DISPATCH_CAP)
L.append('')
L.append("### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (b798's, its root's wait apart) ; THE DELIVERY %.2f h, "
         "BEGUN BY HOUR %.2f ; THE COUNT GROUP BEGUN BY HOUR %.2f ; THE BUILD %d LINES, %.2f TO %.2f h ; THE SUM %.2f h AGAINST 6 h ; THE CEILING %.2f h ; PAUSED 0.00 h ; "
         "THE DISPATCH CAP %d**" % (SPENT, CLOSE, DELIVER, BEGIN_DELIVER, LAST_BEGIN, PLAN_LINES, BUILD_FAST, BUILD_SLOW, LO, CEIL_TAKEN, DISPATCH_CAP))
text = NL.join(L) + NL
assert '`' not in text, 'a backtick in the table'
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         root_waits=dict(b798=W798), close_record=dict(b798=CLOSE, price=CLOSE), deliver_h=DELIVER,
         begin_deliver_h=BEGIN_DELIVER, last_begin_h=LAST_BEGIN, groups=GROUPS, plan_lines=PLAN_LINES, build_slow_h=BUILD_SLOW,
         build_fast_h=BUILD_FAST, rate798=RATE798, sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b799_price.txt', text), ('b799_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
elif sys.argv[1:] != ['dry']:
    sys.exit(__doc__)
