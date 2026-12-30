# -*- coding: utf-8 -*-
"""b866 step zero, (R476)(3)(a), (b), (c): THE PRICE TABLE, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b865_price.py's frame. The close and the ledger line priced from banked step rows as b865 priced them (b862's and b863's closes,
the larger, each with its root's wait apart; b862's ledger line). The computing parts priced from b755's banked unit (data/b755_walk.txt
:234: the coefficients of one member to 90000 at sixteen fields in 177 s, about 1.2e-4 s a coefficient in whole numbers), taken here at
twenty times that a coefficient for the rationals and the ball signs, and scaled to this act's counts: the grid G of (17)(b), 5591
members a field (4999 + 400 + 96 + 95 + the far member), each read to its least negative index, the seat's round figure 40 indices a
member on the mean, the members at t = 2 and t = 0 to 3000; at five fields. The tool written and the banks by the seat's own estimates.
The record has shown prices low (data/b810_misses.txt (1)): where the sum passes 3 hours, the sum is the ceiling, to 4 hours and no
further, with no miss entered ((3)(b)). The shares ((3)(c)): step zero whole before component 1; (17)(a) at once after it and pushed
before the members tool computes a datum of the four fields; the control field begun by hour 1.5, the four fields by hour 2. The root's
wait is set apart; no pause stands at this table. No module is built, no toolchain is called and no dispatch is priced ((15)). Writes
data/b866_price.txt and data/b866_price.json, each new.

  python -X utf8 -u tools/b866_price.py dry|write
"""
import datetime as DT
import io
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
NL = '\n'
CEIL = 3.0
CEIL_MAX = 4.0
CONTROL_BY = 1.5
FIELDS_BY = 2.0
PAUSED = 0.0
ROOT_WAIT_862 = 1241        # ### b862's root's wait (data/b862_closing.txt :7)
ROOT_WAIT_863 = 3508        # ### b863's root's wait (data/b863_closing.txt :7)
COEF_S = 20 * 177.0 / (16 * 90000)   # ### b755's unit, twenty times over for the rationals and the ball signs
MEMBERS = 4999 + 400 + 96 + 95 + 1   # ### the grid G of (17)(b)
MEAN_IDX = 40               # ### the seat's round figure: indices read a member on the mean
FIELD_COEFS = MEMBERS * MEAN_IDX + 2 * 3000
EST = dict(
    rest_sz=0.25,       # the price, the intake, the ferry scan, the readfirst bank, the list of (3)(d), the step-zero and events banks, the push
    registration=0.20,  # (17)(a): [P] banked whole with the seat's row, the registration gate, committed and pushed, read back
    members_tool=0.45,  # (17)(b): tools/b866_members.py written, searched by its syntax tree, committed and run dry
    banks=0.08,         # each part's bank committed, the step rows, the relay pushed and read back, per part
    score=0.12,         # (17)(f): the four scored by [P](11)'s sentences, banked and pushed
)


def rows(act):
    return json.load(io.open(os.path.join(D, '%s_steps.json' % act), encoding='utf-8'))['rows']


def t(s):
    return DT.datetime.strptime(s[:19], '%Y-%m-%dT%H:%M:%S')


def span(act, a, b):
    r = rows(act)
    x, y = r[a - 1], r[b - 1]
    h = (t(y['at']) - t(x['at'])).total_seconds() / 3600.0
    return dict(act=act, a=a, b=b, at_a=x['at'][11:19], at_b=y['at'][11:19], ca=x['commit'][:8], cb=y['commit'][:8], h=round(h, 2), hx=h)


def show(s):
    return '%s rows %d to %d, %s to %s, %.2f h (%s to %s)' % (s['act'], s['a'], s['b'], s['at_a'], s['at_b'], s['h'], s['ca'], s['cb'])


def at(h):
    return (T0 + DT.timedelta(hours=h)).isoformat() + 'Z'


OPEN = rows('b866')[0]
assert OPEN['commit'].startswith('3eb7c4ea'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    ledger862=span('b862', 14, 16),   # b862's ledger-lines tool set, its [L1] pushed and read back
    close862=span('b862', 16, 20),    # b862's close: the close set, the scans, the root's question and answer, the page
    close863=span('b863', 14, 15),    # b863's close: the same
)
CHK = (('ledger862', 'bf62547e', 'c05457a5'), ('close862', 'c05457a5', '8986053f'), ('close863', '1faabadc', '25c7b56f'))
for k, a_, b_ in CHK:
    assert LIKE[k]['ca'] == a_ and LIKE[k]['cb'] == b_, (k, LIKE[k])


def h(k, w=0):
    return LIKE[k]['hx'] - w / 3600.0


CLOSE = round(max(h('close862', ROOT_WAIT_862), h('close863', ROOT_WAIT_863)), 2)
LEDGER = round(h('ledger862'), 2)
FIELD_RUN = FIELD_COEFS * COEF_S / 3600.0
CONTROLS = round(2 * FIELD_RUN + EST['banks'], 2)          # ### K-1 to K-5: five fields' counts to 3000 and two members, about two fields' run
CONTROL_FIELD = round(FIELD_RUN + EST['banks'], 2)
FOUR = round(4 * FIELD_RUN + EST['banks'], 2)
SZ = round(SPENT + EST['rest_sz'], 2)
CONTROL_AT = round(SZ + EST['registration'] + EST['members_tool'] + CONTROLS, 2)
FOUR_AT = round(CONTROL_AT + CONTROL_FIELD, 2)
LO = round(FOUR_AT + FOUR + EST['score'] + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
CONTROL_BEGIN = min(CONTROL_BY, BEGIN_CLOSE)
FOUR_BEGIN = min(FIELDS_BY, BEGIN_CLOSE)

L = []
L.append('b866 -- STEP ZERO, (R476)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, b755`S UNIT AND THE SEAT`S ESTIMATES, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b866_price.py, committed before its run ; the close and the ledger line from the step rows of b862 and b863 ; the computing parts from')
L.append('### b755`s unit (data/b755_walk.txt :234), taken at twenty times over: %.5f s a coefficient ; G %d members a field, %d indices a member on the mean.' % (COEF_S, MEMBERS, MEAN_IDX))
L.append('### THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it; the root`s wait printed apart and not counted.' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k in sorted(LIKE):
    L.append('  %-10s %s' % (k, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): the larger of b862`s and b863`s, each with its root`s wait apart; the root`s question before the closing page ((14))')
L.append('  b862: %.2f h less %d s = %.2f ; b863: %.2f h less %d s = %.2f ; THE PRICE %.2f h' % (
    LIKE['close862']['h'], ROOT_WAIT_862, h('close862', ROOT_WAIT_862), LIKE['close863']['h'], ROOT_WAIT_863, h('close863', ROOT_WAIT_863), CLOSE))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e): (17)(a) TO (f), THEN (9)`S LEDGER LINE')
L.append('  (3)      SZ  STEP ZERO SPENT %.2f h to this table ; THE REST OF STEP ZERO %.2f h (the seat`s estimate)' % (SPENT, EST['rest_sz']))
L.append('  (17)(a)  C1  THE REGISTRATION, [P] WHOLE WITH THE SEAT`S ROW, ITS GATE, PUSHED AND READ BACK | %.2f h (the seat`s estimate)' % EST['registration'])
L.append('  (17)(b)  C2  THE MEMBERS TOOL WRITTEN, SEARCHED BY ITS SYNTAX TREE, COMMITTED AND RUN DRY | %.2f h (the seat`s estimate)' % EST['members_tool'])
L.append('  (17)(c)  C2  THE CONTROLS K-1 TO K-5, about two fields` run, the bank %.2f | %.2f h' % (EST['banks'], CONTROLS))
L.append('  (17)(d)  C2  THE CONTROL FIELD AT -23: about %d coefficients, %.2f h, the bank %.2f | %.2f h ; BEGUN, AS PRICED, AT HOUR %.2f' % (FIELD_COEFS, FIELD_RUN, EST['banks'], CONTROL_FIELD, CONTROL_AT))
L.append('  (17)(e)  C3  THE FOUR FIELDS: four times that, the bank %.2f | %.2f h ; BEGUN, AS PRICED, AT HOUR %.2f' % (EST['banks'], FOUR, FOUR_AT))
L.append('  (17)(f)  C3  THE SCORE BY [P](11)`S SENTENCES | %.2f h (the seat`s estimate)' % EST['score'])
L.append('  (9)      C4  [L1] TO OPEN_TRAILS, read back at the papers` remote | %.2f h (b862 %.2f)' % (LEDGER, LIKE['ledger862']['h']))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R476)(3)(a), (b), (c)): 3 hours of the clock from the opening row, the root`s wait apart, printed with its length, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 3 hours end at %s with no pause and the wait apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + the registration %.2f + the members tool %.2f + the controls %.2f + the control field %.2f + the four fields %.2f + the score %.2f + [L1] %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    SZ, EST['registration'], EST['members_tool'], CONTROLS, CONTROL_FIELD, FOUR, EST['score'], LEDGER, CLOSE, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 4 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, to %s' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and the wait apart; a pause or a wait moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE SHARES ((3)(c)): STEP ZERO WHOLE BEFORE COMPONENT 1 ; (17)(a) AT ONCE AFTER IT, PUSHED BEFORE A DATUM OF THE FOUR FIELDS ; THE CONTROL FIELD BEGUN BY HOUR %.2f, %s ; THE FOUR FIELDS BEGUN BY HOUR %.2f, %s '
         '(the ruling`s hours 1.5 and 2 or the close`s hour %.2f, whichever is sooner) ; A RUN NOT ENDED BY THE CLOSE`S HOUR is paused with its unit files banked, the four printed NOT SCORED, THE RUN NOT ENDED ((3)(c))' % (
             CONTROL_BEGIN, at(CONTROL_BEGIN), FOUR_BEGIN, at(FOUR_BEGIN), BEGIN_CLOSE))
L.append('    THE PRICE`S OWN HOUR FOR THE CONTROL FIELD: %.2f, %s -- %s' % (CONTROL_AT, at(CONTROL_AT), 'BEFORE THE RULING`S HOUR' if CONTROL_AT <= CONTROL_BEGIN else 'AFTER THE RULING`S HOUR'))
L.append('    THE PRICE`S OWN HOUR FOR THE FOUR FIELDS: %.2f, %s -- %s' % (FOUR_AT, at(FOUR_AT), 'BEFORE THE RULING`S HOUR' if FOUR_AT <= FOUR_BEGIN else 'AFTER THE RULING`S HOUR'))
L.append('')
L.append('## THE TOOLCHAIN ((15)): no module built, no toolchain called, no Lean file in a commit ; THE DISPATCH CAP 0')
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (the larger of b862`s and b863`s, the waits apart), BEGUN BY HOUR %.2f ; '
         'THE CONTROL FIELD BEGUN BY HOUR %.2f (PRICED AT %.2f) ; THE FOUR FIELDS BEGUN BY HOUR %.2f (PRICED AT %.2f) ; THE SUM %.2f h AGAINST 3 h ; THE CEILING %.2f h ; THE WAIT APART ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (
             SPENT, CLOSE, BEGIN_CLOSE, CONTROL_BEGIN, CONTROL_AT, FOUR_BEGIN, FOUR_AT, LO, CEIL_TAKEN))
TXT = NL.join(L) + NL
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_max_h=CEIL_MAX, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED,
         like={k: dict((a, b) for a, b in v.items() if a != 'hx') for k, v in LIKE.items()},
         close_record=dict(price=CLOSE, root_wait_862_s=ROOT_WAIT_862, root_wait_863_s=ROOT_WAIT_863), begin_close_h=BEGIN_CLOSE,
         control_begin_h=CONTROL_BEGIN, control_priced_h=CONTROL_AT, four_begin_h=FOUR_BEGIN, four_priced_h=FOUR_AT,
         unit=dict(coef_s=COEF_S, members=MEMBERS, mean_idx=MEAN_IDX), estimates=EST, controls_h=CONTROLS,
         control_field_h=CONTROL_FIELD, four_h=FOUR, ledger_h=LEDGER, step_zero_whole_h=SZ, waits_apart=['root'], sum_h=LO, dispatch_cap=0)
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
print(TXT)
if sys.argv[1:] == ['write']:
    for name, body in (('b866_price.txt', TXT), ('b866_price.json', json.dumps(J, indent=1, ensure_ascii=False) + NL)):
        p = os.path.join(D, name)
        with io.open(p, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s %d bytes' % (name, len(body.encode('utf-8'))))
elif sys.argv[1:] != ['dry']:
    sys.exit('usage: dry|write')
