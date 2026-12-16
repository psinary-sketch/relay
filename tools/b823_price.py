# -*- coding: utf-8 -*-
"""b823 step zero, (R433)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b822_price.py's form, its rows set to (R433)'s parts, priced as (3)(a) and (b) name: from b822's step rows (eight editions by 31 keys,
eight gates, three entries without a question and five on the answer of its (6)(e), closed at hour 2.84 of the clock, 2.77 of 4.00 with the
root's wait apart). THE RECORD CLOSE is priced from b822's rows from its close tool's commit (10ef192d, row 41) to its closing page (5d1c8b1c,
row 44), the root's question, its answer and the act root within it, less the root's wait (the question put at 21:11:46Z and answered at
21:15:47Z, data/b822_events.txt (36)). The like rows are read from the step bank by their two rows' times and commits, never typed; each
figure the seat sets is printed as the seat's, beside the rows it rests on. The gates are the tool carried once and b822's figure for one gate
times the five, with the seat's 0.02 h a gate for the search of (6)(b) for places that point to a changed sentence or section; the entries
b822's entry tool carried once and its figure for one entry on the answer times the five; the one question of (6)(e) b822's rows from the
last entry before it to the answer banked; the four checks of (5) b822's three with the seat's 0.10 h for the cells of (5)(d). The search of
the twenty is NOT RUN ((R433)(7)): no row. The shares of (3)(c) are the ruling's: step zero whole before component 1, the last gate read of
(6) begun by hour 2. Where the table's sum passes 3 hours, the sum is the ceiling, to 5 hours and no further, and no miss is entered for the
difference ((3)(b)). A pause the author asks for stops the clock ((3)(a)); none stands at this table, and the hours paused are printed 0. No
dispatch at this act ((15)): the cap 0. Writes data/b823_price.txt and data/b823_price.json, each whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b823_price.py dry|write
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
NPAPERS = 5
NKEYS = 14
NENTRIES_FILED = 0
ROOT_WAIT = dict(b822=241)   # ### data/b822_events.txt (36): the root's question put at 21:11:46Z, the answer at 21:15:47Z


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


OPEN = rows('b823')[0]
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    sz822=span('b822', 1, 6),          # b822's step zero, the opening row to its step-zero commit
    eds822=span('b822', 6, 11),        # b822's keys and registry tools carried, its eight editions, blocks, banks and the papers' push read back
    chk822=span('b822', 11, 13),       # b822's re-pin reader, builder and plan tool carried and the three checks of its (5), the reader's scan and table E
    gtools822=span('b822', 13, 14),    # b822's gate and refcompare tools carried and committed
    gates822=span('b822', 14, 22),     # b822's gates 1 to 8, eight gate reads banked one by one, each pushed
    etool822=span('b822', 22, 23),     # b822's entry tool carried and committed
    q822=span('b822', 26, 27),         # b822's one question of (6)(e) put and answered, from its third entry to the answer banked
    ent822=span('b822', 27, 32),       # b822's five entries on the answer, the maps rebuilt at the last
    ledger822=span('b822', 33, 40),    # b822's ERRATA and ledger-lines tools carried, eight dated lines and [D1], [L1], read back
    rec822=span('b822', 41, 44),       # b822's record close: its close tool committed (10ef192d) to its closing page (5d1c8b1c), the root's question and the act root inside
)
assert LIKE['sz822']['ca'] == '5b980f5b' and LIKE['sz822']['cb'] == 'c24b61f9', LIKE['sz822']
assert LIKE['eds822']['ca'] == 'c24b61f9' and LIKE['eds822']['cb'] == 'a3319b8d', LIKE['eds822']
assert LIKE['chk822']['cb'] == '9fcc8131', LIKE['chk822']
assert LIKE['gtools822']['cb'] == '7f206b82', LIKE['gtools822']
assert LIKE['gates822']['ca'] == '7f206b82' and LIKE['gates822']['cb'] == '119de188', LIKE['gates822']
assert LIKE['etool822']['cb'] == 'f5b888fe', LIKE['etool822']
assert LIKE['q822']['ca'] == '5872e563' and LIKE['q822']['cb'] == 'b43091aa', LIKE['q822']
assert LIKE['ent822']['ca'] == 'b43091aa' and LIKE['ent822']['cb'] == '4bdb6391', LIKE['ent822']
assert LIKE['ledger822']['ca'] == '9ec36af6' and LIKE['ledger822']['cb'] == 'd1f08792', LIKE['ledger822']
assert LIKE['rec822']['ca'] == '10ef192d' and LIKE['rec822']['cb'] == '5d1c8b1c', LIKE['rec822']
CLOSE = round(LIKE['rec822']['hx'] - ROOT_WAIT['b822'] / 3600.0, 2)
CLOSE_ACT = 'b822'
PER_GATE = LIKE['gates822']['hx'] / 8.0
PER_ENTRY = LIKE['ent822']['hx'] / 5.0
EDS_EST = round(LIKE['eds822']['hx'], 2)            # b822's editions (eight by 31 keys there; five by 14 here), not lowered
CELLS = 0.10          # the seat's figure for the check of (5)(d): the scratch committed, its run over the five cells and the paragraph, its bank
CHECK = round(LIKE['chk822']['hx'] + CELLS, 2)     # b822's three checks, the reader's scan and table E among them, with the cells of (5)(d)
POINTERS = 0.02       # the seat's figure for each gate's search of (6)(b) for places that point to a sentence or section a key changes
GATES = round(LIKE['gtools822']['hx'] + (PER_GATE + POINTERS) * NPAPERS, 2)
QUESTIONS = round(LIKE['q822']['hx'], 2)            # b822's one question of (6)(e) with its wait, inside the ceiling
ENTRIES = round(LIKE['etool822']['hx'] + PER_ENTRY * NPAPERS + 0.05, 2)   # b822's entry tool and its figure for one entry times the five, with the seat's 0.05 h for the maps
LEDGER = round(LIKE['ledger822']['hx'], 2)           # b822's ledger rows (eight dated lines and [D1] there; five dated lines and no [D1] here)
REST_SZ = 0.25        # the seat's figure for the rest of step zero: the list of (3)(d), the ferry scan, the intake, the misses, the read-first and step-zero banks, the events, the push
DISPATCH_CAP = 0
SZ = SPENT + REST_SZ
LO = round(SZ + EDS_EST + CHECK + GATES + QUESTIONS + ENTRIES + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
LAST_GATE_BEGIN = min(LAST_GATE_BY, BEGIN_CLOSE)
L = []
L.append('b823 -- STEP ZERO, (R433)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b823_price.py, committed before its run, from b822`s step rows ((3)(a), (b)); its json data/b823_price.json')
L.append('### written by the same run. An estimate is the seat`s and printed so. No figure of the navigator`s workspace enters this table.')
L.append('### THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it, the root`s wait and the hours paused at' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('sz822', 'b822`s step zero, the opening row to its step-zero commit'),
                ('eds822', 'b822`s keys and registry tools carried to its eight editions by 31 keys, blocks, banks and the papers` push read back'),
                ('chk822', 'b822`s re-pin reader, builder and plan tool carried, the three checks of its (5) over eight editions, the reader`s scan and table E'),
                ('gtools822', 'b822`s gate and refcompare tools carried and committed'),
                ('gates822', 'b822`s gates 1 to 8, eight reads banked and pushed one by one'),
                ('etool822', 'b822`s entry tool carried and committed'),
                ('q822', 'b822`s question of (6)(e) put and answered, from its third entry to the answer banked'),
                ('ent822', 'b822`s five entries on the answer, the maps rebuilt at the last'),
                ('ledger822', 'b822`s ERRATA and ledger-lines tools carried, eight dated lines and [D1], [L1], read back'),
                ('rec822', 'b822`s record close, its close tool committed to its closing page, the root`s question and the act root inside it')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): b822`s record close with its root`s wait apart; the root`s question before the closing page at this act ((2)(di))')
L.append('  b822: %.2f h less its root`s wait of %d s = %.2f h' % (LIKE['rec822']['h'], ROOT_WAIT['b822'], CLOSE))
L.append('  THE RECORD CLOSE: %.2f h, %s`s, THE PRICE' % (CLOSE, CLOSE_ACT))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e), AND THE SHARES OF (3)(c), THE RULING`S')
L.append('  (4)    C1  THE EDITIONS by the keys tool at %d keys in %d papers, the synthetic rows run first, each composition against part 2`s digest, written beside its source with its REGISTRY block, '
         'the papers` commit pushed and read back | %.2f h: b822`s, not lowered for the smaller count' % (NKEYS, NPAPERS, EDS_EST))
L.append('  (5)    C1  THE RE-PIN READER over the five editions, THE BUILDER`S CHECK, THE READER`S SCAN with TABLE E and THE CELLS SET BESIDE THE THEOREM | %.2f h: b822`s three (%.2f h) with the seat`s %.2f h for (5)(d)' % (
    CHECK, LIKE['chk822']['h'], CELLS))
L.append('  (6)    C2  THE FIVE GATES in part 2`s order, each read by hand beside its sections and searched for places that point to a changed sentence, banked and pushed | %.2f h: the tool carried once (%.2f h), '
         'b822`s figure for one gate (%.3f h) and the seat`s %.2f h for the search, times the five ; THE LAST GATE READ BEGUN BY HOUR %.2f, %s' % (
             GATES, LIKE['gtools822']['h'], PER_GATE, POINTERS, LAST_GATE_BEGIN, at(LAST_GATE_BEGIN)))
L.append('  (6)(e) C2  THE ONE QUESTION where an item stands, its wait inside the ceiling | %.2f h, b822`s (%s)' % (QUESTIONS, show(LIKE['q822'])))
L.append('  (6)    C2  THE ENTRY TOOL AND THE ENTRIES with the maps rebuilt at the last | %.2f h: b822`s tool (%.2f h) and %.3f h an entry times the five, with the seat`s 0.05 h for the maps' % (
    ENTRIES, LIKE['etool822']['h'], PER_ENTRY))
L.append('  (7)        THE SEARCH OF THE TWENTY: NOT RUN ((R433)(7)), no row')
L.append('  (9)    C3  THE LEDGER LINE [L1], THE FIVE DATED LINES, THE REGISTRY ROWS | %.2f h: b822`s' % LEDGER)
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat`s %.2f h in the sum, printed so (b822`s whole step zero: %.2f h)' % (SPENT, REST_SZ, LIKE['sz822']['h']))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R433)(3)(a), (b), (c)): 3 hours of the clock from the opening row, the root`s wait apart, the waits for the other answers inside it, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 3 hours end at %s with no pause and the root`s wait apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + the editions %.2f + the four checks %.2f + the gates %.2f + the question %.2f + the entry tool and the entries %.2f '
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
         last_gate_begin_h=LAST_GATE_BEGIN, per_gate_h=round(PER_GATE, 3), pointers_h=POINTERS, per_entry_h=round(PER_ENTRY, 3),
         editions_h=EDS_EST, check_h=CHECK, cells_h=CELLS, gates_h=GATES, questions_h=QUESTIONS, entries_h=ENTRIES, search7_h=None,
         ledger_h=LEDGER, sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b823_price.txt', text), ('b823_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
