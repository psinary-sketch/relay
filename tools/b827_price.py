# -*- coding: utf-8 -*-
"""b827 step zero, (R437)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b826_price.py's form, its rows set to (R437)'s parts, priced as (3)(a) and (b) name: from b826's step rows (three editions by 41 keys,
three gates, one question of (6)(e), three entries, closed at hour 1.93 of the clock with the root's wait apart). THE RECORD CLOSE is priced
from b826's rows from its last component-3 row (0c992465, row 23), so that the writing of its close tool is inside, through its closing page
(543f473b, row 27), its act root (7cbed4c9, row 28) and its remote heads (94f3c06f, row 29), the root's question and answer within it, less the
root's wait (asked 15:45:33Z and answered 15:50:57Z, 324 s, data/b826_closing.txt :7). b826 made its act root after its closing page, so the
close is priced to the remote heads and not to the page alone. The like rows are read from the step bank by their two rows' times and commits,
never typed; each figure the seat sets is printed as the seat's, beside the rows it rests on. The papers are three, as at b826, so each of
b826's parts is taken whole and not scaled: its gates (the tools carried and mended, then three gates), its one question of (6)(e), its three
entries, its ledger rows. The keys are 19 in place of 41: the editions not lowered. The check of (5)(d) sets eleven sentences beside their
rows in place of six rows: the seat's 0.05 h more. The search of the twenty is NOT RUN ((R437)(7)): no row. The shares of (3)(c) are the
ruling's: step zero whole before component 1, the last gate read of (6) begun by hour 2. Where the table's sum passes 3 hours, the sum is the
ceiling, to 5 hours and no further, and no miss is entered for the difference ((3)(b)). A pause the author asks for stops the clock ((3)(a));
none stands at this table, and the hours paused are printed 0. No dispatch at this act ((15)): the cap 0. Writes data/b827_price.txt and
data/b827_price.json, each whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b827_price.py dry|write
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
CEIL_MAX = 5.0
LAST_GATE_BY = 2.0
PAUSED = 0.0
NPAPERS = 3
NKEYS = 19
NENTRIES_FILED = 0
ROOT_WAIT = dict(b826=324)   # ### data/b826_closing.txt :7: the root's question asked 15:45:33.698Z, answered 15:50:57.516Z, 324 s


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


OPEN = rows('b827')[0]
assert OPEN['commit'].startswith('72a55b78'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    sz826=span('b826', 1, 5),          # b826's step zero, the opening row to its step-zero commit
    eds826=span('b826', 5, 10),        # b826's keys and registry tools carried, its three editions, the registry mended, blocks, the editions bank
    chk826=span('b826', 10, 12),       # b826's re-pin reader, builder and plan tool carried and the four checks of its (5), the reader's scan and table E
    gtools826=span('b826', 12, 14),    # b826's gate and refcompare tools carried, set and mended
    gates826=span('b826', 14, 17),     # b826's gates 1 to 3, three gate reads banked one by one
    q826=span('b826', 17, 18),         # b826's one question of (6)(e) put and answered, from its third gate to the answer banked
    ent826=span('b826', 18, 19),       # b826's three entries on the answer, the maps rebuilt at the last
    ledger826=span('b826', 19, 23),    # b826's ERRATA and ledger-lines tools carried, three dated lines and [L1], read back
    rec826=span('b826', 23, 29),       # b826's record close: from its last component-3 row to its remote heads, the close tool, the root, the page and the act root inside
)
assert LIKE['sz826']['ca'] == 'f55ac99d' and LIKE['sz826']['cb'] == '794e0302', LIKE['sz826']
assert LIKE['eds826']['cb'] == '3fb8de84', LIKE['eds826']
assert LIKE['chk826']['cb'] == '2af0f2dd', LIKE['chk826']
assert LIKE['gtools826']['cb'] == 'b1765513', LIKE['gtools826']
assert LIKE['gates826']['ca'] == 'b1765513' and LIKE['gates826']['cb'] == '89153c99', LIKE['gates826']
assert LIKE['q826']['cb'] == '936e3765', LIKE['q826']
assert LIKE['ent826']['cb'] == 'a832cd88', LIKE['ent826']
assert LIKE['ledger826']['ca'] == 'a832cd88' and LIKE['ledger826']['cb'] == '0c992465', LIKE['ledger826']
assert LIKE['rec826']['ca'] == '0c992465' and LIKE['rec826']['cb'] == '94f3c06f', LIKE['rec826']
CLOSE = round(LIKE['rec826']['hx'] - ROOT_WAIT['b826'] / 3600.0, 2)
CLOSE_ACT = 'b826'
EDS_EST = round(LIKE['eds826']['hx'], 2)               # b826's editions (three by 41 keys there; three by 19 here), not lowered
SENTENCES = 0.05      # the seat's figure for the check of (5)(d): eleven sentences beside their rows in place of six rows
CHECK = round(LIKE['chk826']['hx'] + SENTENCES, 2)
GATES = round(LIKE['gtools826']['hx'] + LIKE['gates826']['hx'], 2)   # b826's gate tools carried and mended, and its three gates, whole
QUESTIONS = round(LIKE['q826']['hx'], 2)              # b826's one question of (6)(e) with its wait, inside the ceiling
ENTRIES = round(LIKE['ent826']['hx'], 2)               # b826's three entries with the maps
LEDGER = round(LIKE['ledger826']['hx'], 2)             # b826's ledger rows (three dated lines there and here)
REST_SZ = 0.20        # the seat's figure for the rest of step zero: the list of (3)(d), the ferry scan, the intake, the misses, the read-first and step-zero banks, the events, the push
DISPATCH_CAP = 0
SZ = SPENT + REST_SZ
LO = round(SZ + EDS_EST + CHECK + GATES + QUESTIONS + ENTRIES + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
LAST_GATE_BEGIN = min(LAST_GATE_BY, BEGIN_CLOSE)
L = []
L.append('b827 -- STEP ZERO, (R437)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b827_price.py, committed before its run, from b826`s step rows ((3)(a), (b)); its json data/b827_price.json')
L.append('### written by the same run. An estimate is the seat`s and printed so. No figure of the navigator`s workspace enters this table.')
L.append('### THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it, the root`s wait and the hours paused at' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('sz826', 'b826`s step zero, the opening row to its step-zero commit'),
                ('eds826', 'b826`s keys and registry tools carried to its three editions by 41 keys, the registry mended, blocks and the editions bank'),
                ('chk826', 'b826`s re-pin reader, builder and plan tool carried, the four checks of its (5), the reader`s scan and table E'),
                ('gtools826', 'b826`s gate and refcompare tools carried, set and mended'),
                ('gates826', 'b826`s gates 1 to 3, three reads banked one by one'),
                ('q826', 'b826`s question of (6)(e) put and answered, from its third gate to the answer banked'),
                ('ent826', 'b826`s three entries on the answer, the maps rebuilt at the last'),
                ('ledger826', 'b826`s ERRATA and ledger-lines tools carried, three dated lines and [L1], read back'),
                ('rec826', 'b826`s record close, from its last component-3 row to its remote heads, its close tool, the root`s question, the page and the act root inside it')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): b826`s record close with its root`s wait apart; the root`s question before the closing page at this act ((2)(du))')
L.append('  b826: %.2f h less its root`s wait of %d s = %.2f h' % (LIKE['rec826']['h'], ROOT_WAIT['b826'], CLOSE))
L.append('  THE RECORD CLOSE: %.2f h, %s`s, THE PRICE' % (CLOSE, CLOSE_ACT))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e), AND THE SHARES OF (3)(c), THE RULING`S')
L.append('  (4)    C1  THE EDITIONS by the keys tool at %d keys in %d papers, the synthetic rows run first, each composition against part 2`s digest, written beside its source with its REGISTRY block, '
         'the papers` commit pushed and read back | %.2f h: b826`s, not lowered for the fewer keys' % (NKEYS, NPAPERS, EDS_EST))
L.append('  (5)    C1  THE RE-PIN READER over the three editions, THE BUILDER`S CHECK, THE READER`S SCAN with TABLE E and THE ELEVEN SENTENCES SET BESIDE THEIR ROWS | %.2f h: b826`s four (%.2f h) with the seat`s %.2f h for (5)(d)' % (
    CHECK, LIKE['chk826']['h'], SENTENCES))
L.append('  (6)    C2  THE GATE TOOLS AND THE THREE GATES in part 2`s order, each read by hand at each sentence its keys wrote and at each place that points to a changed sentence, banked | %.2f h: b826`s tools (%.2f h) and three gates (%.2f h), whole ; '
         'THE LAST GATE READ BEGUN BY HOUR %.2f, %s' % (GATES, LIKE['gtools826']['h'], LIKE['gates826']['h'], LAST_GATE_BEGIN, at(LAST_GATE_BEGIN)))
L.append('  (6)(e) C2  THE ONE QUESTION where an item stands, its wait inside the ceiling | %.2f h, b826`s (%s)' % (QUESTIONS, show(LIKE['q826'])))
L.append('  (6)    C2  THE ENTRIES with the maps rebuilt at the last | %.2f h, b826`s' % ENTRIES)
L.append('  (7)        THE SEARCH OF THE TWENTY: NOT RUN ((R437)(7)), no row')
L.append('  (9)    C3  THE LEDGER LINE [L1], THE THREE DATED LINES, THE REGISTRY ROWS | %.2f h: b826`s' % LEDGER)
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat`s %.2f h in the sum, printed so (b826`s whole step zero: %.2f h)' % (SPENT, REST_SZ, LIKE['sz826']['h']))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R437)(3)(a), (b), (c)): 3 hours of the clock from the opening row, the root`s wait apart, the waits for the other answers inside it, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 3 hours end at %s with no pause and the root`s wait apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + the editions %.2f + the four checks %.2f + the gates %.2f + the question %.2f + the entries %.2f '
         '+ the ledger, ERRATA and registry %.2f + the close %.2f = %.2f h against %d h -> %s' % (
             SZ, EDS_EST, CHECK, GATES, QUESTIONS, ENTRIES, LEDGER, CLOSE, LO, CEIL,
             'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 5 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, to %s' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and the root`s wait apart; a pause moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE SHARES ((3)(c)): STEP ZERO WHOLE BEFORE COMPONENT 1 ; THE LAST GATE READ BEGUN BY HOUR %.2f, %s (the ruling`s hour 2 or the close`s hour %.2f, whichever is sooner); '
         'a paper whose gate read has not begun by that hour is carried to the next act by one line of the closing, its edition written and unaltered, its predecessor standing inside' % (
             LAST_GATE_BEGIN, at(LAST_GATE_BEGIN), BEGIN_CLOSE))
L.append('')
L.append('## THE DISPATCH CAP ((15)): %d, nothing built and no dispatch sent' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (%s`s, the root`s wait apart), BEGUN BY HOUR %.2f ; '
         'THE LAST GATE BEGUN BY HOUR %.2f ; THE SUM %.2f h AGAINST 3 h ; THE CEILING %.2f h ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (
             SPENT, CLOSE, CLOSE_ACT, BEGIN_CLOSE, LAST_GATE_BEGIN, LO, CEIL_TAKEN))
text = NL.join(L) + NL
for v in LIKE.values():
    v.pop('hx')
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         close_record=dict(price=CLOSE, act=CLOSE_ACT, root_waits_s=ROOT_WAIT), begin_close_h=BEGIN_CLOSE,
         last_gate_begin_h=LAST_GATE_BEGIN, editions_h=EDS_EST, check_h=CHECK, sentences_h=SENTENCES, gates_h=GATES, questions_h=QUESTIONS,
         entries_h=ENTRIES, search7_h=None, ledger_h=LEDGER, sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b827_price.txt', text), ('b827_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
