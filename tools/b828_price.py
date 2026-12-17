# -*- coding: utf-8 -*-
"""b828 step zero, (R438)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b827_price.py's form, its rows set to (R438)'s parts, priced as (3)(a) and (b) name: from b827's step rows (three editions by 19 keys,
three gates, one question of (6)(e), three entries, closed at hour 1.72 of the clock with the root's wait apart). THE RECORD CLOSE is priced
from b827's rows from its last component-3 row (ec5ce3dc, row 22), so that the writing of its close tool is inside, through its closing page
(e0284d46, row 26), its act root (1831ead5, row 27) and its remote heads (04005494, row 28), the root's question and answer within it, less the
root's wait (asked 18:06:17Z and answered 18:12:23Z, 365 s, data/b827_closing.txt :7). b827 made its act root after its closing page, so the
close is priced to the remote heads and not to the page alone. The like rows are read from the step bank by their two rows' times and commits,
never typed; each figure the seat sets is printed as the seat's, beside the rows it rests on. The papers are two in place of three: b827's
gates are scaled by two thirds (the seat's figure, printed so), its gate tools, its one question of (6)(e), its entries and its ledger rows
taken whole and not lowered. The keys are 6 in place of 19: the editions not lowered. The check of (5)(d) sets four sentences beside their
rows in place of eleven: not lowered. The search of the twenty is NOT RUN ((R438)(7)): no row. The shares of (3)(c) are the ruling's: step
zero whole before component 1, the last gate read of (6) begun by hour 1. Where the table's sum passes 2 hours, the sum is the ceiling, to 4
hours and no further, and no miss is entered for the difference ((3)(b)). A pause the author asks for stops the clock ((3)(a)); none stands
at this table, and the hours paused are printed 0. No dispatch at this act ((15)): the cap 0. Writes data/b828_price.txt and
data/b828_price.json, each whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b828_price.py dry|write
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
CEIL_MAX = 4.0
LAST_GATE_BY = 1.0
PAUSED = 0.0
NPAPERS = 2
NKEYS = 6
NENTRIES_FILED = 0
ROOT_WAIT = dict(b827=365)   # ### data/b827_closing.txt :7: the root's question asked 18:06:17.962Z, answered 18:12:23.120Z, 365 s
GATE_SCALE = 2.0 / 3.0       # ### the seat's figure: two gates in place of b827's three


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


def at(h):
    return (T0 + DT.timedelta(hours=h)).isoformat() + 'Z'


OPEN = rows('b828')[0]
assert OPEN['commit'].startswith('feccf398'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    sz827=span('b827', 1, 5),          # b827's step zero, the opening row to its step-zero commit
    eds827=span('b827', 5, 9),         # b827's keys and registry tools carried, its three editions, the registry blocks, the editions bank
    chk827=span('b827', 9, 11),        # b827's re-pin reader, builder and plan tool carried and the four checks of its (5), the reader's scan and table E
    gtools827=span('b827', 11, 12),    # b827's gate and refcompare tools carried and set
    gates827=span('b827', 12, 15),     # b827's gates 1 to 3, three gate reads banked one by one
    q827=span('b827', 15, 16),         # b827's one question of (6)(e) put and answered, from its third gate to the answer banked
    ent827=span('b827', 16, 18),       # b827's entry tool carried and its three entries, the maps rebuilt at the last
    ledger827=span('b827', 18, 22),    # b827's ERRATA and ledger-lines tools carried, three dated lines and [L1], read back
    rec827=span('b827', 22, 28),       # b827's record close: from its last component-3 row to its remote heads, the close tool, the root, the page and the act root inside
)
assert LIKE['sz827']['ca'] == '72a55b78' and LIKE['sz827']['cb'] == 'd59fb975', LIKE['sz827']
assert LIKE['eds827']['cb'] == '8ff61549', LIKE['eds827']
assert LIKE['chk827']['cb'] == '2810c575', LIKE['chk827']
assert LIKE['gtools827']['cb'] == 'f9ee8fc2', LIKE['gtools827']
assert LIKE['gates827']['ca'] == 'f9ee8fc2' and LIKE['gates827']['cb'] == '37f412bc', LIKE['gates827']
assert LIKE['q827']['cb'] == '25c86cbf', LIKE['q827']
assert LIKE['ent827']['cb'] == '629f1efc', LIKE['ent827']
assert LIKE['ledger827']['ca'] == '629f1efc' and LIKE['ledger827']['cb'] == 'ec5ce3dc', LIKE['ledger827']
assert LIKE['rec827']['ca'] == 'ec5ce3dc' and LIKE['rec827']['cb'] == '04005494', LIKE['rec827']
CLOSE = round(LIKE['rec827']['hx'] - ROOT_WAIT['b827'] / 3600.0, 2)
CLOSE_ACT = 'b827'
EDS_EST = round(LIKE['eds827']['hx'], 2)               # b827's editions (three by 19 keys there; two by 6 here), not lowered
CHECK = round(LIKE['chk827']['hx'], 2)                 # b827's four checks (eleven sentences there; four here), not lowered
GATES = round(LIKE['gtools827']['hx'] + GATE_SCALE * LIKE['gates827']['hx'], 2)   # b827's gate tools whole, its three gates scaled to two
QUESTIONS = round(LIKE['q827']['hx'], 2)              # b827's one question of (6)(e) with its wait, inside the ceiling
ENTRIES = round(LIKE['ent827']['hx'], 2)               # b827's entry tool and entries with the maps
LEDGER = round(LIKE['ledger827']['hx'], 2)             # b827's ledger rows (three dated lines there; two here), not lowered
REST_SZ = 0.20        # the seat's figure for the rest of step zero: the list of (3)(d), the ferry scan, the intake, the misses, the read-first and step-zero banks, the events, the push
DISPATCH_CAP = 0
SZ = SPENT + REST_SZ
LO = round(SZ + EDS_EST + CHECK + GATES + QUESTIONS + ENTRIES + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
LAST_GATE_BEGIN = min(LAST_GATE_BY, BEGIN_CLOSE)
L = []
L.append('b828 -- STEP ZERO, (R438)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b828_price.py, committed before its run, from b827`s step rows ((3)(a), (b)); its json data/b828_price.json')
L.append('### written by the same run. An estimate is the seat`s and printed so. No figure of the navigator`s workspace enters this table.')
L.append('### THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it, the root`s wait and the hours paused at' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('sz827', 'b827`s step zero, the opening row to its step-zero commit'),
                ('eds827', 'b827`s keys and registry tools carried to its three editions by 19 keys, the registry blocks and the editions bank'),
                ('chk827', 'b827`s re-pin reader, builder and plan tool carried, the four checks of its (5), the reader`s scan and table E'),
                ('gtools827', 'b827`s gate and refcompare tools carried and set'),
                ('gates827', 'b827`s gates 1 to 3, three reads banked one by one'),
                ('q827', 'b827`s question of (6)(e) put and answered, from its third gate to the answer banked'),
                ('ent827', 'b827`s entry tool carried and its three entries on the answer, the maps rebuilt at the last'),
                ('ledger827', 'b827`s ERRATA and ledger-lines tools carried, three dated lines and [L1], read back'),
                ('rec827', 'b827`s record close, from its last component-3 row to its remote heads, its close tool, the root`s question, the page and the act root inside it')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): b827`s record close with its root`s wait apart; the root`s question before the closing page at this act ((2)(dx))')
L.append('  b827: %.2f h less its root`s wait of %d s = %.2f h' % (LIKE['rec827']['h'], ROOT_WAIT['b827'], CLOSE))
L.append('  THE RECORD CLOSE: %.2f h, %s`s, THE PRICE' % (CLOSE, CLOSE_ACT))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e), AND THE SHARES OF (3)(c), THE RULING`S')
L.append('  (4)    C1  THE EDITIONS by the keys tool at %d keys in %d papers, the synthetic rows run first, each composition against part 2`s digest, written beside its source with its REGISTRY block, '
         'the papers` commit pushed and read back | %.2f h: b827`s, not lowered for the fewer keys and papers' % (NKEYS, NPAPERS, EDS_EST))
L.append('  (5)    C1  THE RE-PIN READER over the two editions, THE BUILDER`S CHECK, THE READER`S SCAN with TABLE E and THE FOUR SENTENCES SET BESIDE THEIR ROWS | %.2f h: b827`s four, not lowered' % CHECK)
L.append('  (6)    C2  THE GATE TOOLS AND THE TWO GATES in part 2`s order, each read by hand at each sentence its keys wrote and at each place that points to a changed sentence, banked | %.2f h: b827`s tools (%.2f h) whole and its three gates (%.2f h) scaled to two by the seat`s two thirds ; '
         'THE LAST GATE READ BEGUN BY HOUR %.2f, %s' % (GATES, LIKE['gtools827']['h'], LIKE['gates827']['h'], LAST_GATE_BEGIN, at(LAST_GATE_BEGIN)))
L.append('  (6)(e) C2  THE ONE QUESTION where an item stands, its wait inside the ceiling | %.2f h, b827`s (%s)' % (QUESTIONS, show(LIKE['q827'])))
L.append('  (6)    C2  THE ENTRIES with the maps rebuilt at the last | %.2f h, b827`s' % ENTRIES)
L.append('  (7)        THE SEARCH OF THE TWENTY: NOT RUN ((R438)(7)), no row')
L.append('  (9)    C3  THE LEDGER LINE [L1], THE TWO DATED LINES, THE REGISTRY ROWS | %.2f h: b827`s, not lowered' % LEDGER)
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat`s %.2f h in the sum, printed so (b827`s whole step zero: %.2f h)' % (SPENT, REST_SZ, LIKE['sz827']['h']))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R438)(3)(a), (b), (c)): 2 hours of the clock from the opening row, the root`s wait apart, the waits for the other answers inside it, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 2 hours end at %s with no pause and the root`s wait apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + the editions %.2f + the four checks %.2f + the gates %.2f + the question %.2f + the entries %.2f '
         '+ the ledger, ERRATA and registry %.2f + the close %.2f = %.2f h against %d h -> %s' % (
             SZ, EDS_EST, CHECK, GATES, QUESTIONS, ENTRIES, LEDGER, CLOSE, LO, CEIL,
             'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 4 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, to %s' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and the root`s wait apart; a pause moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE SHARES ((3)(c)): STEP ZERO WHOLE BEFORE COMPONENT 1 ; THE LAST GATE READ BEGUN BY HOUR %.2f, %s (the ruling`s hour 1 or the close`s hour %.2f, whichever is sooner); '
         'a paper whose gate read has not begun by that hour is carried to the next act by one line of the closing, its edition written and unaltered, its predecessor standing inside' % (
             LAST_GATE_BEGIN, at(LAST_GATE_BEGIN), BEGIN_CLOSE))
L.append('')
L.append('## THE DISPATCH CAP ((15)): %d, nothing built and no dispatch sent' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (%s`s, the root`s wait apart), BEGUN BY HOUR %.2f ; '
         'THE LAST GATE BEGUN BY HOUR %.2f ; THE SUM %.2f h AGAINST 2 h ; THE CEILING %.2f h ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (
             SPENT, CLOSE, CLOSE_ACT, BEGIN_CLOSE, LAST_GATE_BEGIN, LO, CEIL_TAKEN))
text = NL.join(L) + NL
for v in LIKE.values():
    v.pop('hx')
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         close_record=dict(price=CLOSE, act=CLOSE_ACT, root_waits_s=ROOT_WAIT), begin_close_h=BEGIN_CLOSE,
         last_gate_begin_h=LAST_GATE_BEGIN, editions_h=EDS_EST, check_h=CHECK, gates_h=GATES, gate_scale=round(GATE_SCALE, 4), questions_h=QUESTIONS,
         entries_h=ENTRIES, search7_h=None, ledger_h=LEDGER, sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b828_price.txt', text), ('b828_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
