# -*- coding: utf-8 -*-
"""b797 step zero, (R407)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b793_price.py's and tools/b796_price.py's form, its rows set to (R407)'s parts. THE RECORD CLOSE is priced from b793's and b796's step
rows ((3)(b)), each read by its two rows' times and commits, never typed, the root's wait of each read from its answers bank
(data/<act>_author_answers.json, the call's ts and result_ts) and set apart as (R407)(3)(a) sets it; the larger is the price. THE BUILD is
priced from the plan (data/b791_family_plan.txt, its parts (3), (5) and (6)), read from the plan's own lines and asserted: the four groups'
Tier 1 lines at the slower and the faster of the four control acts' rates. The tag, the prints and the order's line are priced beside
b791's tag rows, b793's print rows and b791's ledger rows. THE HOUR THE DELIVERY MUST BEGIN (the tag, the prints, [O] and the record close,
(3)(c)'s "the hour of (b)") is printed; group 4 is begun by hour 6 or by that hour where it is sooner. The ceiling is 8 hours from the
opening row; where the table's sum passes 8, the sum is the ceiling to 10 hours and no further ((3)(a)). The clock stops while the root's
question waits; no pause stands at this table, the hours paused printed 0. The dispatch cap is set here before any dispatch: 8, (N4)'s.
Writes data/b797_price.txt and data/b797_price.json, each whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b797_price.py dry|write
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
G4_BY = 6.0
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


OPEN = rows('b797')[0]
assert OPEN['commit'].startswith('ab787ec3') and OPEN['at'] == '2026-12-11T14:36:42Z', OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    rec793=span('b793', 42, 51),     # b793's record close: its close tool and remote-heads reader committed (eb74fe16) to its closing page (9d52a44a)
    rec796=span('b796', 26, 34),     # b796's record close: its close tools committed (15451a30) to its closing page (73ce25e2)
    tag791=span('b791', 31, 32),     # b791's ledger banks to the tag v0.50 cut at a0202fa4 and main read back
    prints793=span('b793', 11, 28),  # b793's prints in three kernels, each a print run dispatched, read and banked
    ledger791=span('b791', 28, 31),  # b791's ledger tool to its order line appended and its banks
    disp791=span('b791', 21, 23),    # b791's one build: the statement committed, dispatched and its run read
)
assert LIKE['rec793']['ca'] == 'eb74fe16' and LIKE['rec793']['cb'] == '9d52a44a' and LIKE['rec793']['pb'] == 'closing', LIKE['rec793']
assert LIKE['rec796']['ca'] == '15451a30' and LIKE['rec796']['cb'] == '73ce25e2' and LIKE['rec796']['pb'] == 'closing', LIKE['rec796']
assert LIKE['tag791']['cb'] == 'b68cbe1a' and LIKE['ledger791']['ca'] == '20e4284e', (LIKE['tag791'], LIKE['ledger791'])
W793, W796 = root_wait('b793'), root_wait('b796')
assert LIKE['rec793']['at_a'] < W793[0] < W793[1] < LIKE['rec793']['at_b'] and LIKE['rec796']['at_a'] < W796[0] < W796[1] < LIKE['rec796']['at_b'], (W793, W796)
C793 = round(LIKE['rec793']['h'] - W793[2], 2)
C796 = round(LIKE['rec796']['h'] - W796[2], 2)
CLOSE = max(C793, C796)

PL = io.open(os.path.join(D, 'b791_family_plan.txt'), encoding='utf-8').read().split('\n')
assert PL[61].startswith('  T1-a   1     groups 1, 2, 3, 4') and '756   3-6          6.0-8.1 INSIDE 10 h' in PL[61], PL[61]
assert PL[25].startswith('  THE RANGES: 166-305 lines an hour'), PL[25][:40]
GROUPS = []
for k, ln, name in ((1, 36, 'the lattice and convergence'), (2, 38, 'the theta inversion'), (3, 40, 'the continuation'), (4, 42, 'the real axis')):
    s = PL[ln]
    assert s.startswith('  %d %s' % (k, name)), s[:50]
    lines = int(s.split('|')[1].split()[0])
    disp = s.split('|')[1].split()[1]
    GROUPS.append(dict(group=k, name=name, lines=lines, disp=disp, plan_line=ln + 1))
PLAN_LINES = sum(g['lines'] for g in GROUPS)
SLOW, FAST = 166.0, 305.0
for g in GROUPS:
    g['h_slow'] = round(g['lines'] / SLOW, 2)
    g['h_fast'] = round(g['lines'] / FAST, 2)
BUILD_SLOW = round(sum(g['h_slow'] for g in GROUPS), 2)
BUILD_FAST = round(sum(g['h_fast'] for g in GROUPS), 2)
REST_SZ = 0.50       # the seat's figure for the rest of step zero: the list of (3)(d), the new files' list, the citation check, the scans and intake, the banks
PRINTS = round(LIKE['prints793']['h'] / 3.0, 2)   # one kernel's print run at b793's three kernels' mean
DIFFLIST = 0.15      # the seat's figure for the list of files differing from v0.51 and the print list's commit
TAG = LIKE['tag791']['h']
LEDGER = round(max(LIKE['ledger791']['h'], 0.10), 2)
DELIVER = round(DIFFLIST + PRINTS + TAG + LEDGER, 2)
BEGIN_DELIVER = round(CEIL - CLOSE - DELIVER, 2)
G4_BEGIN = min(G4_BY, BEGIN_DELIVER)
LO = round(SPENT + REST_SZ + BUILD_SLOW + DELIVER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)

L = []
L.append('b797 -- STEP ZERO, (R407)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b797_price.py, committed before its run, from b793`s and b796`s step rows (the two record closes (3)(b) names), each root`s')
L.append('### wait read from its answers bank and set apart, b791`s and b793`s rows for the tag, the prints and the order`s line, and the plan`s own lines for')
L.append('### the build; its json data/b797_price.json written by the same run. An estimate is the seat`s and printed so. THE OPENING ROW is the act`s first')
L.append('### step row, relay %s at %sZ; every hour below counted from it, the root`s wait and the hours paused at the author`s word printed apart.' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('rec793', 'b793`s record close: its close tool and remote-heads reader committed to its closing page'),
                ('rec796', 'b796`s record close: its close tools committed to its closing page'),
                ('tag791', 'b791`s ledger banks to the tag v0.50 cut and main read back'),
                ('prints793', 'b793`s prints in three kernels, each a print run dispatched, read and banked'),
                ('ledger791', 'b791`s ledger tool to its order line appended and its banks'),
                ('disp791', 'b791`s one build: the statement committed, dispatched and its run read')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('  the root`s wait inside b793`s close: asked %sZ, answered %sZ, %.2f h (data/b793_author_answers.json)' % W793)
L.append('  the root`s wait inside b796`s close: asked %sZ, answered %sZ, %.2f h (data/b796_author_answers.json)' % W796)
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)), THE ROOT`S WAIT SET APART ((3)(a))')
L.append('  b793`s %.2f h less its root`s wait %.2f h = %.2f h ; b796`s %.2f h less its root`s wait %.2f h = %.2f h ; THE PRICE, the larger: %.2f h' % (
    LIKE['rec793']['h'], W793[2], C793, LIKE['rec796']['h'], W796[2], C796, CLOSE))
L.append('  THE DELIVERY BEFORE IT ((5), (7)): the list of files differing from v0.51 and the print list`s commit the seat`s %.2f h ; one print run %.2f h '
         '(b793`s three at their mean) ; the tag %.2f h (b791`s) ; the order`s line %.2f h (b791`s, at least 0.10) ; IN ALL %.2f h' % (DIFFLIST, PRINTS, TAG, LEDGER, DELIVER))
L.append('    THE HOUR THE DELIVERY MUST BEGIN, (3)(c)`s hour of (b), for the act to end inside %d hours: hour %.2f, %sZ (with no pause and the root`s wait '
         'apart; each moves it by its own length)' % (CEIL, BEGIN_DELIVER, (T0 + DT.timedelta(hours=BEGIN_DELIVER)).isoformat()))
L.append('    AT THAT HOUR the act stops building where it stands and delivers the last commit whose dispatch returned green ((3)(c), (10)).')
L.append('')
L.append('## THE BUILD, (4), BY THE PLAN`S OWN LINES (data/b791_family_plan.txt :26 the rates, :37 to :43 the groups, :62 T1-a)')
for g in GROUPS:
    L.append('  group %d, %s (plan :%d): %d lines, dispatches %s ; %.2f h at 166 lines an hour, %.2f h at 305' % (
        g['group'], g['name'], g['plan_line'], g['lines'], g['disp'], g['h_slow'], g['h_fast']))
L.append('  THE FOUR GROUPS: %d lines (the plan`s T1-a 756) ; %.2f h at the slower rate, %.2f h at the faster ; the plan`s 3 to 6 dispatches, THE CAP %d' % (
    PLAN_LINES, BUILD_SLOW, BUILD_FAST, DISPATCH_CAP))
L.append('  GROUP 4 BEGUN BY HOUR %.2f, %sZ: hour 6 or the delivery`s hour %.2f, whichever is sooner ((3)(c)); not begun by then, carried to T1-b by one line' % (
    G4_BEGIN, (T0 + DT.timedelta(hours=G4_BEGIN)).isoformat(), BEGIN_DELIVER))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat`s %.2f h in the sum, printed so' % (SPENT, REST_SZ))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R407)(3)(a)): 8 hours of the clock from the opening row, the root`s wait apart, a pause at the author`s word apart')
L.append('  the opening row %sZ ; the 8 hours end at %sZ with no pause and no wait ; THE HOURS PAUSED TO THIS TABLE %.2f ; THE ROOT`S WAIT TO THIS TABLE 0.00' % (
    T0.isoformat(), (T0 + DT.timedelta(hours=CEIL)).isoformat(), PAUSED))
L.append('  THE SUM AT THE SLOWER RATE: step zero %.2f + %.2f + the build %.2f + the delivery %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    SPENT, REST_SZ, BUILD_SLOW, DELIVER, CLOSE, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 10 HOURS ((3)(a)), %.2f h TAKEN' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h' % CEIL_TAKEN)
L.append('')
L.append('## THE DISPATCH CAP ((N4)): %d, set here before any dispatch; in SIDE-explicit-formula alone ((14)); a dispatch past it is printed and asks no question' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (the larger of b793`s and b796`s, each root`s wait apart) ; THE DELIVERY %.2f h, '
         'BEGUN BY HOUR %.2f ; GROUP 4 BEGUN BY HOUR %.2f ; THE BUILD %d LINES, %.2f TO %.2f h ; THE SUM %.2f h AGAINST 8 h ; THE CEILING %.2f h ; PAUSED 0.00 h ; '
         'THE DISPATCH CAP %d**' % (SPENT, CLOSE, DELIVER, BEGIN_DELIVER, G4_BEGIN, PLAN_LINES, BUILD_FAST, BUILD_SLOW, LO, CEIL_TAKEN, DISPATCH_CAP))
text = NL.join(L) + NL
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         root_waits=dict(b793=W793, b796=W796), close_record=dict(b793=C793, b796=C796, price=CLOSE), deliver_h=DELIVER,
         begin_deliver_h=BEGIN_DELIVER, g4_begin_h=G4_BEGIN, groups=GROUPS, plan_lines=PLAN_LINES, build_slow_h=BUILD_SLOW,
         build_fast_h=BUILD_FAST, sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b797_price.txt', text), ('b797_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
elif sys.argv[1:] != ['dry']:
    sys.exit(__doc__)
