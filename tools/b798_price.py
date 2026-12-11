# -*- coding: utf-8 -*-
"""b798 step zero, (R408)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b797_price.py's form carried by (R408)(2)(ak), its rows set to (R408)'s parts. THE RECORD CLOSE is priced from b797's step rows
((3)(b): "from b797's step rows"), read by its two rows' times and commits, never typed: its close tools committed (5ed56eeb, row 38) to its
closing page (ab9bda17, row 44), the root's wait read from data/b797_author_answers.json (the call's ts and result_ts) and set apart as
(R408)(3)(a) sets it. THE DELIVERY (the files differing, the prints, the tag, [O]) is priced by b797's own rows from group 4's read (row 30)
to the ledger banks (row 37), the delivery b797 made in the same kernel by the same tools. THE BUILD is priced from the plan
(data/b791_family_plan.txt, its parts (3), (5) and (6)), read from the plan's own lines and asserted: groups 6, 9 and 5 in the ruling's order
((4): Bound, then LogDeriv, then Growth), their Tier 1 lines at the slower and the faster of the four control acts' rates, b797's measured
rate printed beside and not used. THE HOUR THE DELIVERY MUST BEGIN ((3)(c)'s "the hour of (b)") is printed; the last group, the growth bound,
is begun by hour 5 or by that hour where it is sooner. The ceiling is 8 hours from the opening row; where the table's sum passes 8, the sum is
the ceiling to 10 hours and no further ((3)(a)). The clock stops while the root's question waits; no pause stands at this table, the hours
paused printed 0. The dispatch cap is set here before any dispatch: 8, (N4)'s. Writes data/b798_price.txt and data/b798_price.json, each
whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b798_price.py dry|write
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


OPEN = rows('b798')[0]
assert OPEN['commit'].startswith('19be16cb') and OPEN['at'] == '2026-12-11T20:11:09Z', OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    rec797=span('b797', 38, 44),     # b797's record close: its close and remote-heads tools committed (5ed56eeb) to its closing page (ab9bda17)
    del797=span('b797', 30, 37),     # b797's delivery: group 4's read (3a0f1703) to the ledger banks of its order line (6725d706)
    build797=span('b797', 12, 30),   # b797's build: the dispatch tool's commit (19aa8729) to group 4's read (3a0f1703)
    disp797=span('b797', 15, 17),    # b797's first dispatch: the row before the send (dfa0285d) to the group read (36507344)
)
assert LIKE['rec797']['ca'] == '5ed56eeb' and LIKE['rec797']['cb'] == 'ab9bda17' and LIKE['rec797']['pb'] == 'closing', LIKE['rec797']
assert LIKE['del797']['ca'] == '3a0f1703' and LIKE['del797']['cb'] == '6725d706', LIKE['del797']
assert LIKE['build797']['ca'] == '19aa8729' and LIKE['disp797']['ca'] == 'dfa0285d' and LIKE['disp797']['cb'] == '36507344', (LIKE['build797'], LIKE['disp797'])
W797 = root_wait('b797')
assert LIKE['rec797']['at_a'] < W797[0] < W797[1] < LIKE['rec797']['at_b'], W797
CLOSE = round(LIKE['rec797']['h'] - W797[2], 2)
DELIVER = round(LIKE['del797']['h'], 2)
RATE797 = round(959 / LIKE['build797']['h'])

PL = io.open(os.path.join(D, 'b791_family_plan.txt'), encoding='utf-8').read().split('\n')
assert PL[62].startswith('  T1-b   1     groups 5, 6, 9') and '1004   4-8          6.8-9.6 INSIDE 10 h' in PL[62], PL[62]
assert PL[25].startswith('  THE RANGES: 166-305 lines an hour'), PL[25][:40]
GROUPS = []
for k, ln, name, part in ((6, 46, 'the bound and the half-plane with no zero', '(4)(a), [T](1), [T](2), with the control [T](5)'),
                          (9, 52, 'the logarithmic derivative', '(4)(b), [T](3), the target'),
                          (5, 44, 'growth', '(4)(c), [T](4)')):
    s = PL[ln]
    assert s.startswith('  %d %s' % (k, name)), s[:60]
    lines = int(s.split('|')[1].split()[0])
    disp = s.split('|')[1].split()[1]
    GROUPS.append(dict(group=k, name=name, part=part, lines=lines, disp=disp, plan_line=ln + 1))
PLAN_LINES = sum(g['lines'] for g in GROUPS)
assert PLAN_LINES == 1006, PLAN_LINES
SLOW, FAST = 166.0, 305.0
for g in GROUPS:
    g['h_slow'] = round(g['lines'] / SLOW, 2)
    g['h_fast'] = round(g['lines'] / FAST, 2)
BUILD_SLOW = round(sum(g['h_slow'] for g in GROUPS), 2)
BUILD_FAST = round(sum(g['h_fast'] for g in GROUPS), 2)
REST_SZ = 0.50       # the seat's figure for the rest of step zero: the list of (3)(d), the new files' list, the citation check, the scans and intake, the banks
BEGIN_DELIVER = round(CEIL - CLOSE - DELIVER, 2)
LAST_BEGIN = min(LAST_BY, BEGIN_DELIVER)
LO = round(SPENT + REST_SZ + BUILD_SLOW + DELIVER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)

L = []
L.append('b798 -- STEP ZERO, (R408)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b798_price.py, committed before its run, from b797`s step rows ((3)(b)), its root`s wait read from its answers bank and')
L.append('### set apart, b797`s rows for the delivery in the same kernel, and the plan`s own lines for the build; its json data/b798_price.json written')
L.append('### by the same run. An estimate is the seat`s and printed so. THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### below counted from it, the root`s wait and the hours paused at the author`s word printed apart.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('rec797', 'b797`s record close: its close and remote-heads tools committed to its closing page'),
                ('del797', 'b797`s delivery: group 4`s read to the ledger banks of its order line (the files differing, the prints, the tag, [O])'),
                ('build797', 'b797`s build: the dispatch tool`s commit to group 4`s read, 959 lines in four dispatches'),
                ('disp797', 'b797`s first dispatch: the row before the send to the group`s read')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('  the root`s wait inside b797`s close: asked %sZ, answered %sZ, %.2f h (data/b797_author_answers.json)' % W797)
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)), THE ROOT`S WAIT SET APART ((3)(a))')
L.append('  b797`s %.2f h less its root`s wait %.2f h = THE PRICE %.2f h' % (LIKE['rec797']['h'], W797[2], CLOSE))
L.append('  THE DELIVERY BEFORE IT ((5), (7)): b797`s own, %.2f h, the files differing, the print run, the tag and the order`s line in the same kernel' % DELIVER)
L.append('    THE HOUR THE DELIVERY MUST BEGIN, (3)(c)`s hour of (b), for the act to end inside %d hours: hour %.2f, %sZ (with no pause and the root`s wait '
         'apart; each moves it by its own length)' % (CEIL, BEGIN_DELIVER, (T0 + DT.timedelta(hours=BEGIN_DELIVER)).isoformat()))
L.append('    AT THAT HOUR the act stops building where it stands and delivers the last commit whose dispatch returned green ((3)(c), (10)).')
L.append('')
L.append('## THE BUILD, (4), BY THE PLAN`S OWN LINES (data/b791_family_plan.txt :26 the rates, :45 to :54 the groups, :63 T1-b), IN THE RULING`S ORDER')
for g in GROUPS:
    L.append('  group %d, %s, %s (plan :%d): %d lines, dispatches %s ; %.2f h at 166 lines an hour, %.2f h at 305' % (
        g['group'], g['name'], g['part'], g['plan_line'], g['lines'], g['disp'], g['h_slow'], g['h_fast']))
L.append('  THE THREE GROUPS: %d lines (the plan`s T1-b 1004, its rows 1006, each rounded apart) ; %.2f h at the slower rate, %.2f h at the faster ; '
         'the plan`s 4 to 8 dispatches, THE CAP %d' % (PLAN_LINES, BUILD_SLOW, BUILD_FAST, DISPATCH_CAP))
L.append('  BESIDE, NOT USED: b797`s measured rate, 959 lines over %.2f h of building, about %d lines an hour (the seat`s figure)' % (LIKE['build797']['h'], RATE797))
L.append('  THE GROWTH BOUND BEGUN BY HOUR %.2f, %sZ: hour 5 or the delivery`s hour %.2f, whichever is sooner ((3)(c)); not begun by then, carried to T1-c by one line' % (
    LAST_BEGIN, (T0 + DT.timedelta(hours=LAST_BEGIN)).isoformat(), BEGIN_DELIVER))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat`s %.2f h in the sum, printed so' % (SPENT, REST_SZ))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R408)(3)(a)): 8 hours of the clock from the opening row, the root`s wait apart, a pause at the author`s word apart')
L.append('  the opening row %sZ ; the 8 hours end at %sZ with no pause and no wait ; THE HOURS PAUSED TO THIS TABLE %.2f ; THE ROOT`S WAIT TO THIS TABLE 0.00' % (
    T0.isoformat(), (T0 + DT.timedelta(hours=CEIL)).isoformat(), PAUSED))
L.append('  THE SUM AT THE SLOWER RATE: step zero %.2f + %.2f + the build %.2f + the delivery %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    SPENT, REST_SZ, BUILD_SLOW, DELIVER, CLOSE, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 10 HOURS ((3)(a)), %.2f h TAKEN' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h' % CEIL_TAKEN)
L.append('')
L.append('## THE DISPATCH CAP ((N4)): %d, set here before any dispatch; in SIDE-explicit-formula alone ((14)); a dispatch past it is printed and asks no question' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (b797`s, its root`s wait apart) ; THE DELIVERY %.2f h, '
         'BEGUN BY HOUR %.2f ; THE GROWTH BOUND BEGUN BY HOUR %.2f ; THE BUILD %d LINES, %.2f TO %.2f h ; THE SUM %.2f h AGAINST 8 h ; THE CEILING %.2f h ; PAUSED 0.00 h ; '
         'THE DISPATCH CAP %d**' % (SPENT, CLOSE, DELIVER, BEGIN_DELIVER, LAST_BEGIN, PLAN_LINES, BUILD_FAST, BUILD_SLOW, LO, CEIL_TAKEN, DISPATCH_CAP))
text = NL.join(L) + NL
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         root_waits=dict(b797=W797), close_record=dict(b797=CLOSE, price=CLOSE), deliver_h=DELIVER,
         begin_deliver_h=BEGIN_DELIVER, last_begin_h=LAST_BEGIN, groups=GROUPS, plan_lines=PLAN_LINES, build_slow_h=BUILD_SLOW,
         build_fast_h=BUILD_FAST, rate797=RATE797, sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b798_price.txt', text), ('b798_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
elif sys.argv[1:] != ['dry']:
    sys.exit(__doc__)
