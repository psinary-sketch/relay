# -*- coding: utf-8 -*-
"""b826 step zero, (R436)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b823_price.py's form, its rows set to (R436)'s parts, priced as (3)(a) and (b) name: from b823's step rows (five editions by 14 keys,
five gates, five entries without a question, no question of (6)(e), closed at hour 2.55 of the clock with the root's wait apart). THE RECORD
CLOSE is priced from b823's rows from its last component-3 row (b93b97a7, row 30), so that the writing of its close tool is inside, to its
closing page (d4b1244a, row 40), the root's question, its answer and the act root within it, less the root's wait (the question put at
23:44:26Z and answered at 23:50:34Z, data/b823_events.txt (32)). The like rows are read from the step bank by their two rows' times and
commits, never typed; each figure the seat sets is printed as the seat's, beside the rows it rests on. The gates are the tool carried once and
b823's figure for one gate, with the seat's 0.02 h a gate for the places that point to a changed sentence or section and the seat's 0.05 h a
gate for the larger prose of this act's keys (a section of the monograph among it), times the three; the entries b823's entry tool carried
once and its figure for one entry times the three, with the seat's 0.05 h for the maps; the one question of (6)(e) b822's rows (b823 put
none), from the last entry before it to the answer banked; the four checks of (5) b823's four with the seat's 0.10 h for the six rows of
(5)(d); the editions b823's with the seat's 0.10 h for 41 keys in place of 14 and the nine keys whose NEW holds line ends. The search of the
twenty is NOT RUN ((R436)(7)): no row. The shares of (3)(c) are the ruling's: step zero whole before component 1, the last gate read of (6)
begun by hour 2. Where the table's sum passes 3 hours, the sum is the ceiling, to 5 hours and no further, and no miss is entered for the
difference ((3)(b)). A pause the author asks for stops the clock ((3)(a)); none stands at this table, and the hours paused are printed 0. No
dispatch at this act ((15)): the cap 0. Writes data/b826_price.txt and data/b826_price.json, each whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b826_price.py dry|write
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
NKEYS = 41
NENTRIES_FILED = 0
ROOT_WAIT = dict(b823=368)   # ### data/b823_events.txt (32): the root's question put at 23:44:26Z, the answer at 23:50:34Z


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


OPEN = rows('b826')[0]
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    sz823=span('b823', 1, 5),          # b823's step zero, the opening row to its step-zero commit
    eds823=span('b823', 5, 10),        # b823's keys and registry tools carried, its five editions, blocks, banks and the papers' push read back
    chk823=span('b823', 10, 12),       # b823's re-pin reader, builder and plan tool carried and the four checks of its (5), the reader's scan and table E
    gtools823=span('b823', 12, 13),    # b823's gate and refcompare tools carried and committed
    gates823=span('b823', 13, 18),     # b823's gates 1 to 5, five gate reads banked one by one, each pushed
    etool823=span('b823', 18, 19),     # b823's entry tool carried and committed
    ent823=span('b823', 19, 24),       # b823's five entries without a question, the maps rebuilt at the last
    ledger823=span('b823', 24, 30),    # b823's ERRATA and ledger-lines tools carried, five dated lines and [L1], read back, its events of component 3
    rec823=span('b823', 30, 40),       # b823's record close: from its last component-3 row (b93b97a7) to its closing page (d4b1244a), its close tool, the root's question and the act root inside
    q822=span('b822', 26, 27),         # b822's one question of (6)(e) put and answered, from its third entry to the answer banked (b823 put none)
)
assert LIKE['sz823']['ca'] == '58ec8bde' and LIKE['sz823']['cb'] == '1a957b03', LIKE['sz823']
assert LIKE['eds823']['ca'] == '1a957b03' and LIKE['eds823']['cb'] == 'd4a46a37', LIKE['eds823']
assert LIKE['chk823']['cb'] == 'd3f1b613', LIKE['chk823']
assert LIKE['gtools823']['cb'] == '77b6b577', LIKE['gtools823']
assert LIKE['gates823']['ca'] == '77b6b577' and LIKE['gates823']['cb'] == '1bb7d89d', LIKE['gates823']
assert LIKE['etool823']['cb'] == 'ae0cfbcd', LIKE['etool823']
assert LIKE['ent823']['ca'] == 'ae0cfbcd' and LIKE['ent823']['cb'] == '897920e8', LIKE['ent823']
assert LIKE['ledger823']['ca'] == '897920e8' and LIKE['ledger823']['cb'] == 'b93b97a7', LIKE['ledger823']
assert LIKE['rec823']['ca'] == 'b93b97a7' and LIKE['rec823']['cb'] == 'd4b1244a', LIKE['rec823']
assert LIKE['q822']['ca'] == '5872e563' and LIKE['q822']['cb'] == 'b43091aa', LIKE['q822']
CLOSE = round(LIKE['rec823']['hx'] - ROOT_WAIT['b823'] / 3600.0, 2)
CLOSE_ACT = 'b823'
PER_GATE = LIKE['gates823']['hx'] / 5.0
PER_ENTRY = LIKE['ent823']['hx'] / 5.0
KEYS_MORE = 0.10      # the seat's figure for 41 keys in place of 14, nine of them with a NEW that holds line ends
EDS_EST = round(LIKE['eds823']['hx'] + KEYS_MORE, 2)   # b823's editions (five by 14 keys there; three by 41 here), not lowered for the fewer papers
CELLS = 0.10          # the seat's figure for the check of (5)(d): the scratch committed, its run over the six rows, its bank data/b826_rows.txt
CHECK = round(LIKE['chk823']['hx'] + CELLS, 2)     # b823's four checks, the reader's scan and table E among them, with the six rows of (5)(d)
POINTERS = 0.02       # the seat's figure for each gate's search of (6)(b) for places that point to a sentence or section a key changes
PROSE = 0.05          # the seat's figure for each gate's larger prose (this act writes more new prose than b823, a section of the monograph among it)
GATES = round(LIKE['gtools823']['hx'] + (PER_GATE + POINTERS + PROSE) * NPAPERS, 2)
QUESTIONS = round(LIKE['q822']['hx'], 2)            # b822's one question of (6)(e) with its wait, inside the ceiling (b823 put none)
ENTRIES = round(LIKE['etool823']['hx'] + PER_ENTRY * NPAPERS + 0.05, 2)   # b823's entry tool and its figure for one entry times the three, with the seat's 0.05 h for the maps
LEDGER = round(LIKE['ledger823']['hx'], 2)           # b823's ledger rows (five dated lines there; three here), not lowered
REST_SZ = 0.25        # the seat's figure for the rest of step zero: the list of (3)(d), the ferry scan, the intake, the misses, the read-first and step-zero banks, the events, the push
DISPATCH_CAP = 0
SZ = SPENT + REST_SZ
LO = round(SZ + EDS_EST + CHECK + GATES + QUESTIONS + ENTRIES + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
LAST_GATE_BEGIN = min(LAST_GATE_BY, BEGIN_CLOSE)
L = []
L.append('b826 -- STEP ZERO, (R436)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b826_price.py, committed before its run, from b823`s step rows ((3)(a), (b)) and b822`s for the one question; its json data/b826_price.json')
L.append('### written by the same run. An estimate is the seat`s and printed so. No figure of the navigator`s workspace enters this table.')
L.append('### THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it, the root`s wait and the hours paused at' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('sz823', 'b823`s step zero, the opening row to its step-zero commit'),
                ('eds823', 'b823`s keys and registry tools carried to its five editions by 14 keys, blocks, banks and the papers` push read back'),
                ('chk823', 'b823`s re-pin reader, builder and plan tool carried, the four checks of its (5) over five editions, the reader`s scan and table E'),
                ('gtools823', 'b823`s gate and refcompare tools carried and committed'),
                ('gates823', 'b823`s gates 1 to 5, five reads banked and pushed one by one'),
                ('etool823', 'b823`s entry tool carried and committed'),
                ('ent823', 'b823`s five entries without a question, the maps rebuilt at the last'),
                ('ledger823', 'b823`s ERRATA and ledger-lines tools carried, five dated lines and [L1], read back, its events of component 3'),
                ('rec823', 'b823`s record close, from its last component-3 row to its closing page, its close tool, the root`s question and the act root inside it'),
                ('q822', 'b822`s question of (6)(e) put and answered, from its third entry to the answer banked (b823 put none)')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): b823`s record close with its root`s wait apart; the root`s question before the closing page at this act ((2)(dr))')
L.append('  b823: %.2f h less its root`s wait of %d s = %.2f h' % (LIKE['rec823']['h'], ROOT_WAIT['b823'], CLOSE))
L.append('  THE RECORD CLOSE: %.2f h, %s`s, THE PRICE' % (CLOSE, CLOSE_ACT))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e), AND THE SHARES OF (3)(c), THE RULING`S')
L.append('  (4)    C1  THE EDITIONS by the keys tool at %d keys in %d papers, the synthetic rows run first, each composition against part 2`s digest, written beside its source with its REGISTRY block, '
         'the papers` commit pushed and read back | %.2f h: b823`s (%.2f h), not lowered for the fewer papers, with the seat`s %.2f h for the keys' % (NKEYS, NPAPERS, EDS_EST, LIKE['eds823']['h'], KEYS_MORE))
L.append('  (5)    C1  THE RE-PIN READER over the three editions, THE BUILDER`S CHECK, THE READER`S SCAN with TABLE E and THE SIX ROWS SET BESIDE THE KERNEL AT v0.62 | %.2f h: b823`s four (%.2f h) with the seat`s %.2f h for (5)(d)' % (
    CHECK, LIKE['chk823']['h'], CELLS))
L.append('  (6)    C2  THE THREE GATES in part 2`s order, each read by hand at each sentence its keys wrote and at each place that points to a changed sentence, banked and pushed | %.2f h: the tool carried once (%.2f h), '
         'b823`s figure for one gate (%.3f h), the seat`s %.2f h for the places and %.2f h for the larger prose, times the three ; THE LAST GATE READ BEGUN BY HOUR %.2f, %s' % (
             GATES, LIKE['gtools823']['h'], PER_GATE, POINTERS, PROSE, LAST_GATE_BEGIN, at(LAST_GATE_BEGIN)))
L.append('  (6)(e) C2  THE ONE QUESTION where an item stands, its wait inside the ceiling | %.2f h, b822`s (%s)' % (QUESTIONS, show(LIKE['q822'])))
L.append('  (6)    C2  THE ENTRY TOOL AND THE ENTRIES with the maps rebuilt at the last | %.2f h: b823`s tool (%.2f h) and %.3f h an entry times the three, with the seat`s 0.05 h for the maps' % (
    ENTRIES, LIKE['etool823']['h'], PER_ENTRY))
L.append('  (7)        THE SEARCH OF THE TWENTY: NOT RUN ((R436)(7)), no row')
L.append('  (9)    C3  THE LEDGER LINE [L1], THE THREE DATED LINES, THE REGISTRY ROWS | %.2f h: b823`s' % LEDGER)
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat`s %.2f h in the sum, printed so (b823`s whole step zero: %.2f h)' % (SPENT, REST_SZ, LIKE['sz823']['h']))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R436)(3)(a), (b), (c)): 3 hours of the clock from the opening row, the root`s wait apart, the waits for the other answers inside it, a pause at the author`s word outside it')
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
         last_gate_begin_h=LAST_GATE_BEGIN, per_gate_h=round(PER_GATE, 3), pointers_h=POINTERS, prose_h=PROSE, per_entry_h=round(PER_ENTRY, 3),
         editions_h=EDS_EST, keys_more_h=KEYS_MORE, check_h=CHECK, cells_h=CELLS, gates_h=GATES, questions_h=QUESTIONS, entries_h=ENTRIES, search7_h=None,
         ledger_h=LEDGER, sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b826_price.txt', text), ('b826_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
