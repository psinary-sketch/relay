# -*- coding: utf-8 -*-
"""b865 step zero, (R475)(3)(a), (b), (c): THE PRICE TABLE, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b864_price.py's frame. The close and the ledger line priced from banked step rows as b864 priced them (b862's and b863's closes,
the larger, each with its root's wait apart; b862's ledger line). The computing parts priced from b800's banked unit prices
(data/b800_pencil_price.txt :5, (P-d): one value of the quotient near height 445 0.17 s; one value of the Hardy Z of L(s, chi_-23)
there 0.0055 s; the zeros of zeta_K to 445 near 690, their list near 0.05 h), scaled to this act's counts: the zeros of L(s, psi) by sign
on a grid of step 0.0125 to 445 (35600 values), each zero halved to 1e-9 (about 30 values each); the turning points of the quotient at
each end, about 202 intervals, each on a grid of 12 points and a golden section to 1e-9 (about 45 values more), the controls C-1 to C-4
at about one end's tenth each. The tools written and the record's banks by the seat's own estimates. The record has shown prices low
(data/b810_misses.txt (1)): where the sum passes 5 hours, the sum is the ceiling, to 7 hours and no further, with no miss entered
((3)(b)). The shares ((3)(c)): step zero whole before component 1; (17)(a) at once after it and pushed before a datum; the field's end
by hour 2, the far end begun by hour 3. The root's wait is set apart; no pause stands at this table. No module is built, no toolchain
is called and no dispatch is priced ((15)). Writes data/b865_price.txt and data/b865_price.json, each new.

  python -X utf8 -u tools/b865_price.py dry|write
"""
import datetime as DT
import io
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
NL = '\n'
CEIL = 5.0
CEIL_MAX = 7.0
FIELD_BY = 2.0
FAR_BY = 3.0
PAUSED = 0.0
ROOT_WAIT_862 = 1241        # ### b862's root's wait (data/b862_closing.txt :7)
ROOT_WAIT_863 = 3508        # ### b863's root's wait (data/b863_closing.txt :7)
# ### b800's unit prices (data/b800_pencil_price.txt :5), in seconds
Q_S = 0.17                  # one value of the quotient near height 445
L_S = 0.0055                # one value of the Hardy Z of L there
ZK_LIST_H = 0.05            # the list of the zeros of zeta_K to 445
GRID = int(445 / 0.0125)    # the values of L on the grid of (2)(ic)
NL_ZEROS = 300              # ### the zeros of L(s, psi) below 445, the seat's round figure for the halvings' price
HALVE = 30                  # values to halve a sign change to 1e-9
INTERVALS = 202             # the intervals at an end ((R475) expectation (N7))
PER_INT = 12 + 45           # the grid of 12 and the golden section to 1e-9
EST = dict(
    rest_sz=0.25,       # the price, the intake, the ferry scan, the readfirst bank, the list of (3)(d), the step-zero and events banks, the push
    registration=0.20,  # (17)(a): [P] banked whole with the seat's row, the registration gate, committed and pushed, read back
    ends_tool=0.50,     # tools/b865_ends.py written, searched by its syntax tree, committed and run dry
    banks=0.10,         # each part's bank committed, the step rows, the relay pushed and read back, per part
    score=0.15,         # (17)(f): the six scored by [P](11)'s sentences, banked and pushed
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


OPEN = rows('b865')[0]
assert OPEN['commit'].startswith('97fbaf6d'), OPEN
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
ZEROS = round((GRID + NL_ZEROS * HALVE) * L_S / 3600.0 + ZK_LIST_H + EST['banks'], 2)
END = round(INTERVALS * PER_INT * Q_S / 3600.0, 2)
CONTROLS = round(0.4 * END + EST['banks'], 2)
FIELD = round(END + EST['banks'], 2)
FAR = round(END + EST['banks'], 2)
SZ = round(SPENT + EST['rest_sz'], 2)
FIELD_AT = round(SZ + EST['registration'] + EST['ends_tool'] + ZEROS + CONTROLS, 2)
FAR_AT = round(FIELD_AT + FIELD, 2)
LO = round(FAR_AT + FAR + EST['score'] + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
FIELD_BEGIN = min(FIELD_BY, BEGIN_CLOSE)
FAR_BEGIN = min(FAR_BY, BEGIN_CLOSE)

L = []
L.append('b865 -- STEP ZERO, (R475)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, b800`S UNIT PRICES AND THE SEAT`S ESTIMATES, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b865_price.py, committed before its run ; the close and the ledger line from the step rows of b862 and b863 ; the computing parts from')
L.append('### b800`s unit prices (data/b800_pencil_price.txt :5, (P-d)): the quotient %.2f s a value, L %.4f s a value, the list of the zeros of zeta_K %.2f h.' % (Q_S, L_S, ZK_LIST_H))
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
L.append('  (2)(ic)  C2  THE ENDS TOOL WRITTEN, SEARCHED BY ITS SYNTAX TREE, COMMITTED AND RUN DRY | %.2f h (the seat`s estimate)' % EST['ends_tool'])
L.append('  (17)(b)  C2  THE ZEROS BELOW 445: L(s, psi) on %d values and about %d halvings of %d values, at %.4f s ; zeta_K by b800`s route %.2f h ; the bank %.2f | %.2f h' % (
    GRID, NL_ZEROS, HALVE, L_S, ZK_LIST_H, EST['banks'], ZEROS))
L.append('  (17)(c)  C2  THE CONTROLS C-1 TO C-4, at about four tenths of one end, the bank %.2f | %.2f h' % (EST['banks'], CONTROLS))
L.append('  (17)(d)  C2  THE FIELD`S END: about %d intervals of %d values at %.2f s, %.2f h, the bank %.2f | %.2f h ; BEGUN, AS PRICED, AT HOUR %.2f' % (INTERVALS, PER_INT, Q_S, END, EST['banks'], FIELD, FIELD_AT))
L.append('  (17)(e)  C3  THE FAR END: the same, %.2f h, the bank %.2f | %.2f h ; BEGUN, AS PRICED, AT HOUR %.2f' % (END, EST['banks'], FAR, FAR_AT))
L.append('  (17)(f)  C3  THE SCORE BY [P](11)`S SENTENCES | %.2f h (the seat`s estimate)' % EST['score'])
L.append('  (9)      C4  [L1] TO OPEN_TRAILS, read back at the papers` remote | %.2f h (b862 %.2f)' % (LEDGER, LIKE['ledger862']['h']))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R475)(3)(a), (b), (c)): 5 hours of the clock from the opening row, the root`s wait apart, printed with its length, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 5 hours end at %s with no pause and the wait apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + the registration %.2f + the ends tool %.2f + the zeros %.2f + the controls %.2f + the field`s end %.2f + the far end %.2f + the score %.2f + [L1] %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    SZ, EST['registration'], EST['ends_tool'], ZEROS, CONTROLS, FIELD, FAR, EST['score'], LEDGER, CLOSE, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 7 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, to %s' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and the wait apart; a pause or a wait moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE SHARES ((3)(c)): STEP ZERO WHOLE BEFORE COMPONENT 1 ; (17)(a) AT ONCE AFTER IT, PUSHED BEFORE A DATUM ; THE FIELD`S END BY HOUR %.2f, %s ; THE FAR END BEGUN BY HOUR %.2f, %s '
         '(the ruling`s hours 2 and 3 or the close`s hour %.2f, whichever is sooner) ; A RUN NOT ENDED BY THE CLOSE`S HOUR is paused with its unit files banked, the six printed NOT SCORED, THE RUN NOT ENDED ((3)(c))' % (
             FIELD_BEGIN, at(FIELD_BEGIN), FAR_BEGIN, at(FAR_BEGIN), BEGIN_CLOSE))
L.append('    THE PRICE`S OWN HOUR FOR THE FIELD`S END: begun %.2f, ended %.2f, %s -- %s' % (FIELD_AT, FAR_AT, at(FAR_AT), 'BEFORE THE RULING`S HOUR' if FAR_AT <= FIELD_BEGIN else 'AFTER THE RULING`S HOUR'))
L.append('    THE PRICE`S OWN HOUR FOR THE FAR END: %.2f, %s -- %s' % (FAR_AT, at(FAR_AT), 'BEFORE THE RULING`S HOUR' if FAR_AT <= FAR_BEGIN else 'AFTER THE RULING`S HOUR'))
L.append('')
L.append('## THE TOOLCHAIN ((15)): no module built, no toolchain called, no Lean file in a commit ; THE DISPATCH CAP 0')
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (the larger of b862`s and b863`s, the waits apart), BEGUN BY HOUR %.2f ; '
         'THE FIELD`S END BY HOUR %.2f (PRICED TO END AT %.2f) ; THE FAR END BEGUN BY HOUR %.2f (PRICED AT %.2f) ; THE SUM %.2f h AGAINST 5 h ; THE CEILING %.2f h ; THE WAIT APART ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (
             SPENT, CLOSE, BEGIN_CLOSE, FIELD_BEGIN, FAR_AT, FAR_BEGIN, FAR_AT, LO, CEIL_TAKEN))
TXT = NL.join(L) + NL
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_max_h=CEIL_MAX, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED,
         like={k: dict((a, b) for a, b in v.items() if a != 'hx') for k, v in LIKE.items()},
         close_record=dict(price=CLOSE, root_wait_862_s=ROOT_WAIT_862, root_wait_863_s=ROOT_WAIT_863), begin_close_h=BEGIN_CLOSE,
         field_begin_h=FIELD_BEGIN, field_priced_h=FIELD_AT, far_begin_h=FAR_BEGIN, far_priced_h=FAR_AT,
         unit_prices=dict(quotient_s=Q_S, l_s=L_S, zk_list_h=ZK_LIST_H), estimates=EST, zeros_h=ZEROS, controls_h=CONTROLS,
         field_h=FIELD, far_h=FAR, ledger_h=LEDGER, step_zero_whole_h=SZ, waits_apart=['root'], sum_h=LO, dispatch_cap=0)
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
print(TXT)
if sys.argv[1:] == ['write']:
    for name, body in (('b865_price.txt', TXT), ('b865_price.json', json.dumps(J, indent=1, ensure_ascii=False) + NL)):
        p = os.path.join(D, name)
        with io.open(p, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s %d bytes' % (name, len(body.encode('utf-8'))))
elif sys.argv[1:] != ['dry']:
    sys.exit('usage: dry|write')
