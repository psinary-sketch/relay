# -*- coding: utf-8 -*-
"""b819 step zero, (R429)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b818_price.py's form, its rows set to (R429)'s parts, priced as (3)(a) and (b) name, from b818's step rows ("The seat's table, priced
from b818's step rows, governs"): b818's step zero (rows 1 to 4); its list banked to its print and dispatch tools carried with their controls
(rows 6 to 8), for this act's reads of (4), the print tool set to the one kernel and its four controls; its rows before the send to its prints
banked (rows 10 to 13), for one dispatch at the tag's commit read to its print; its table (rows 14 to 15) for the row of (7); its ledger line
(rows 15 to 17) for the line of (9). THE RECORD CLOSE is priced from b818's own rows (its close tool committed to its closing page, rows 18 to
21) and b817's (rows 25 to 29), each with its root's wait apart; the larger is the price, the record having shown prices low
(data/b810_misses.txt (1)), and the hour the close must begin is printed. The like rows are read from the acts' step banks by their two rows'
times and commits, never typed; each figure the seat sets is printed as the seat's, beside the rows it rests on. This act sends one run, and a
second by (5)(d) alone: the second is priced as the first and carried in the sum, printed so. The shares of (3)(c) are the ruling's: step zero
whole before component 1; the dispatch of (5) begun by hour 1, the dispatch being begun when its row is committed. Where the table's sum passes
2 hours, the sum is the ceiling, to 3 hours and no further, and no miss is entered for the difference ((3)(b)). A pause the author asks for
stops the clock ((3)(a)); none stands at this table, and the hours paused are printed 0. The dispatch cap 2 ((15)). Writes data/b819_price.txt
and data/b819_price.json, each whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b819_price.py dry|write
"""
import datetime as DT
import io
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
NL = '\n'
CEIL = 2.0
CEIL_MAX = 3.0
DISPATCH_BY = 1.0
PAUSED = 0.0
NDISPATCH = 2
ROOT_WAIT = dict(b818=423,    # ### data/b818_closing.txt, THE ROOT`S WAIT: asked 05:20:02.287Z, answered 05:27:05.661Z, 423 s, apart
                 b817=198)    # ### data/b817_put_1.json and data/b817_closing.txt: asked 03:00:22Z, answered 03:03:40Z, 198 s, apart


def rows(act):
    return json.load(io.open(os.path.join(D, '%s_steps.json' % act), encoding='utf-8'))['rows']


def t(s):
    return DT.datetime.strptime(s[:19], '%Y-%m-%dT%H:%M:%S')


def span(act, a, b):
    r = rows(act)
    x, y = r[a - 1], r[b - 1]
    h = (t(y['at']) - t(x['at'])).total_seconds() / 3600.0
    return dict(act=act, a=a, b=b, at_a=x['at'][11:19], at_b=y['at'][11:19], ca=x['commit'][:8], cb=y['commit'][:8], h=round(h, 2),
                hx=h, pa=x.get('phase'), pb=y.get('phase'))


def show(s):
    return '%s rows %d to %d, %s to %s, %.2f h (%s to %s)' % (s['act'], s['a'], s['b'], s['at_a'], s['at_b'], s['h'], s['ca'], s['cb'])


OPEN = rows('b819')[0]
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    sz818=span('b818', 1, 4),        # b818's step zero, the opening row to its last step-zero commit
    tools818=span('b818', 6, 8),     # b818's list banked to its dispatch tool carried and its controls banked (print tool 3 of 3, dispatch tool 31 of 31)
    disp818=span('b818', 10, 13),    # b818's rows before the send to its prints banked: the dispatch at a tag's commit read to its print
    table818=span('b818', 14, 15),   # b818's reads of (6) to its table of (7) banked, its tool written and run
    ledger818=span('b818', 15, 17),  # b818's ledger-line tool to its line read back and its bank
    rec818=span('b818', 18, 21),     # b818's record close: its close tool committed (2aee275d) to its closing page (30d8a8a7), the root's wait inside
    rec817=span('b817', 25, 29),     # b817's record close: its close tool committed (303a01c2) to its closing page (176f5fc6), the root's wait inside
)
assert LIKE['sz818']['ca'] == '0d1f7c56' and LIKE['sz818']['cb'] == 'e04c80e6', LIKE['sz818']
assert LIKE['tools818']['ca'] == 'b1db8f7d' and LIKE['tools818']['cb'] == '81ac9059', LIKE['tools818']
assert LIKE['disp818']['ca'] == 'c67139a6' and LIKE['disp818']['cb'] == 'd9a985a4', LIKE['disp818']
assert LIKE['table818']['ca'] == 'd1e97ace' and LIKE['table818']['cb'] == '691eafd3', LIKE['table818']
assert LIKE['ledger818']['ca'] == '691eafd3' and LIKE['ledger818']['cb'] == '9f8db83a', LIKE['ledger818']
assert LIKE['rec818']['ca'] == '2aee275d' and LIKE['rec818']['cb'] == '30d8a8a7', LIKE['rec818']
assert LIKE['rec817']['ca'] == '303a01c2' and LIKE['rec817']['cb'] == '176f5fc6', LIKE['rec817']
CLOSES = dict(
    b818=round(LIKE['rec818']['hx'] - ROOT_WAIT['b818'] / 3600.0, 2),
    b817=round(LIKE['rec817']['hx'] - ROOT_WAIT['b817'] / 3600.0, 2),
)
CLOSE_ACT = max(CLOSES, key=lambda k: CLOSES[k])
CLOSE = CLOSES[CLOSE_ACT]
BEGIN_CLOSE = round(CEIL - CLOSE, 2)
READS4 = 0.10                                                                   # the seat's figure for the reads of (4): the tag at the remote, the lakefile and the workflow's import line at the tag's commit
TOOLS = round(LIKE['tools818']['hx'], 2)                                        # b818's tools carried and their controls banked, for the print and dispatch tools under b819 with the fourth control
DISPATCH = round(LIKE['disp818']['hx'], 2)                                      # b818's rows before the send to its prints banked, for one run to its print
SECOND = DISPATCH                                                               # the second course of (5)(d), priced as the first and carried in the sum
TABLE = round(LIKE['table818']['hx'], 2)                                        # b818's table, for the one row of (7) and its foot
LEDGER = round(LIKE['ledger818']['hx'], 2)                                      # b818's ledger line, for the line of (9)
REST_SZ = 0.20        # the seat's figure for the rest of step zero: the list of (3)(d), the ferry scan, the intake, the misses, the read-first and step-zero banks, the events, the push
DISPATCH_CAP = NDISPATCH
DISPATCH_BEGIN = min(DISPATCH_BY, BEGIN_CLOSE)
L = []
L.append('b819 -- STEP ZERO, (R429)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b819_price.py, committed before its run, from b818`s and b817`s step rows ((3)(a), (b)); its json data/b819_price.json')
L.append('### written by the same run. An estimate is the seat`s and printed so. No figure of the navigator`s workspace enters this table.')
L.append('### THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it, the root`s wait and the hours paused at' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('sz818', 'b818`s step zero, the opening row to its last step-zero commit'),
                ('tools818', 'b818`s list banked to its dispatch tool carried and its controls banked'),
                ('disp818', 'b818`s rows before the send to its prints banked, a dispatch at a tag`s commit read to its print'),
                ('table818', 'b818`s reads of (6) to its table of (7) banked'),
                ('ledger818', 'b818`s ledger-line tool to its line read back and banked'),
                ('rec818', 'b818`s record close, its close tool committed to its closing page, the root`s wait inside it'),
                ('rec817', 'b817`s record close, its close tool committed to its closing page, the root`s wait inside it')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): each act`s record close with its root`s wait apart; the larger the price')
L.append('  b818: %.2f h less its root`s wait of %d s = %.2f h' % (LIKE['rec818']['h'], ROOT_WAIT['b818'], CLOSES['b818']))
L.append('  b817: %.2f h less its root`s wait of %d s = %.2f h' % (LIKE['rec817']['h'], ROOT_WAIT['b817'], CLOSES['b817']))
L.append('  THE RECORD CLOSE: %.2f h, %s`s, THE PRICE' % (CLOSE, CLOSE_ACT))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside %d hours: hour %.2f, %sZ (with no pause and the root`s wait apart; a pause moves it by its own length)' % (
    CEIL, BEGIN_CLOSE, (T0 + DT.timedelta(hours=BEGIN_CLOSE)).isoformat()))
L.append('')
L.append('## THE PARTS AND THE SHARES OF (3)(c), THE RULING`S, IN THE ORDER OF (3)(e)')
L.append('  (4)     C1  THE NAME AND ITS CAUSE: the tag at the remote, the lakefile and the workflow`s import line at the tag`s commit | %.2f h, the seat`s figure' % READS4)
L.append('  (2)(cu) C1  THE PRINT AND DISPATCH TOOLS UNDER b819 AND THE FOUR CONTROLS | %.2f h: %s' % (TOOLS, show(LIKE['tools818'])))
L.append('  (5)(a)  C1  THE ONE RUN at the tag`s commit with the kernel`s modules as its target, its row committed and pushed before its send, read to its print | %.2f h: %s ; '
         'THE DISPATCH BEGUN BY HOUR %.2f, %sZ (its row committed)' % (DISPATCH, show(LIKE['disp818']), DISPATCH_BEGIN, (T0 + DT.timedelta(hours=DISPATCH_BEGIN)).isoformat()))
L.append('  (5)(d)  C1  THE SECOND COURSE, where (5)(c)`s last case is met and in no other | %.2f h: priced as the first, carried in the sum' % SECOND)
L.append('  (7)     C2  THE ROW OF THE TABLE AND THE TABLE`S FOOT | %.2f h: %s' % (TABLE, show(LIKE['table818'])))
L.append('  (9)     C2  THE LEDGER LINE [L1], READ BACK | %.2f h: %s' % (LEDGER, show(LIKE['ledger818'])))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat`s %.2f h in the sum, printed so (b818`s whole step zero: %.2f h)' % (SPENT, REST_SZ, LIKE['sz818']['h']))
L.append('')
SZ = SPENT + REST_SZ
LO = round(SZ + READS4 + TOOLS + DISPATCH + SECOND + TABLE + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
L.append('## THE CEILING AND THE HOURS ((R429)(3)(a), (b), (c)): 2 hours of the clock from the opening row, the root`s wait apart, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 2 hours end at %sZ with no pause and the root`s wait apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (
    T0.isoformat(), (T0 + DT.timedelta(hours=CEIL)).isoformat(), PAUSED))
L.append('  STEP ZERO WHOLE BEFORE COMPONENT 1 ; THE DISPATCH OF (5) BEGUN BY HOUR %.2f, %sZ, its row committed ; a run not returned when the close must begin is left to '
         'finish, its row standing, the name NOT PRINTED, THE RUN NOT RETURNED with the run`s number, and the next act reads it' % (
             DISPATCH_BEGIN, (T0 + DT.timedelta(hours=DISPATCH_BEGIN)).isoformat()))
L.append('  THE SUM: step zero %.2f h + the reads of (4) %.2f + the tools and controls %.2f + the run %.2f + the second course %.2f + the row of (7) %.2f '
         '+ the ledger line %.2f + the close %.2f = %.2f h against %d h -> %s' % (
             SZ, READS4, TOOLS, DISPATCH, SECOND, TABLE, LEDGER, CLOSE, LO, CEIL,
             'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 3 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h' % CEIL_TAKEN)
L.append('')
L.append('## THE DISPATCH CAP ((15)): %d, in SIDE-grh-transfer alone, each at the commit its cited tag names, the second by (5)(d) alone; nothing built at the seat' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (%s`s, the larger of two, the root`s wait apart), BEGUN BY HOUR %.2f ; '
         'THE DISPATCH BEGUN BY HOUR %.2f ; THE SUM %.2f h AGAINST 2 h ; THE CEILING %.2f h ; PAUSED 0.00 h ; THE DISPATCH CAP %d**' % (
             SPENT, CLOSE, CLOSE_ACT, BEGIN_CLOSE, DISPATCH_BEGIN, LO, CEIL_TAKEN, DISPATCH_CAP))
text = NL.join(L) + NL
for v in LIKE.values():
    v.pop('hx')
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         closes=CLOSES, close_record=dict(price=CLOSE, act=CLOSE_ACT, root_waits_s=ROOT_WAIT), begin_close_h=BEGIN_CLOSE,
         dispatch_begin_h=DISPATCH_BEGIN, reads4_h=READS4, tools_h=TOOLS, dispatch_h=DISPATCH, second_h=SECOND, table_h=TABLE,
         ledger_h=LEDGER, sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b819_price.txt', text), ('b819_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
elif sys.argv[1:] != ['dry']:
    sys.exit(__doc__)
