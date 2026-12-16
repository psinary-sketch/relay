# -*- coding: utf-8 -*-
"""b822 step zero, (R432)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b821_price.py's form, its rows set to (R432)'s parts, priced as (3)(a) and (b) name: from b821's step rows (ten editions by 23 keys,
ten gates, closed at hour 3.19 of 4.19 at its page with the wait of its (6)(e) inside). THE RECORD CLOSE is priced from b821's rows from its
close tool's commit (f0e866c7) to its act root (2d159671), the root's question, the closing page and the act root within it, since at this
act the root's question goes before the closing page ((R432)(2)(df)); b821's root was not answered (no wait). The like rows are read from the
step bank by their two rows' times and commits, never typed; each figure the seat sets is printed as the seat's, beside the rows it rests on.
The gates are the tool carried once and b821's figure for one gate times the eight, with the seat's 0.02 h a gate for the search of (6)(b) for
places that point to a changed sentence or section; the search of the twenty of (7) takes the seat's figure; the entries b821's figure for one
entry times the eight, the tool carried once; the one question of (6)(e) b821's rows from the tool to the answer banked. The shares of (3)(c)
are the ruling's: step zero whole before component 1, the last gate read of (6) begun by hour 3. Where the table's sum passes 4 hours, the sum
is the ceiling, to 6 hours and no further, and no miss is entered for the difference ((3)(b)). A pause the author asks for stops the clock
((3)(a)); none stands at this table, and the hours paused are printed 0. No dispatch at this act ((15)): the cap 0. Writes
data/b822_price.txt and data/b822_price.json, each whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b822_price.py dry|write
"""
import datetime as DT
import io
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
NL = '\n'
CEIL = 4.0
CEIL_MAX = 6.0
LAST_GATE_BY = 3.0
PAUSED = 0.0
NPAPERS = 8
NKEYS = 31
NENTRIES_FILED = 0
ROOT_WAIT = dict(b821=0)   # ### data/b821_closing.txt :171: the root not answered at the page; the default of (11); no wait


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


OPEN = rows('b822')[0]
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    sz821=span('b821', 1, 5),          # b821's step zero, the opening row to its last step-zero commit
    eds821=span('b821', 5, 11),        # b821's keys and registry tools carried, its ten editions, blocks, banks and the papers' push read back
    chk821=span('b821', 11, 14),       # b821's re-pin reader, builder and plan tool carried and the three checks of its (5), the reader's scan and table E
    gtools821=span('b821', 14, 15),    # b821's gate and refcompare tools carried and committed
    gates821=span('b821', 15, 25),     # b821's gates 1 to 10, ten gate reads banked one by one, each pushed
    q821=span('b821', 26, 28),         # b821's entry tool carried and its question of (6)(e) put and answered
    ent821=span('b821', 28, 38),       # b821's ten entries, seven without a question and three on the answer
    ledger821=span('b821', 38, 42),    # b821's ERRATA and ledger-lines tools carried, [L1], eleven dated lines and four entries read back
    rec821=span('b821', 43, 48),       # b821's record close: its close tool committed (f0e866c7) to its act root (2d159671), the closing page and the root inside
)
assert LIKE['sz821']['ca'] == '3f45b790' and LIKE['sz821']['cb'] == '734f507e', LIKE['sz821']
assert LIKE['eds821']['ca'] == '734f507e' and LIKE['eds821']['cb'] == '9a0a8614', LIKE['eds821']
assert LIKE['chk821']['cb'] == '9bd94148', LIKE['chk821']
assert LIKE['gtools821']['cb'] == 'd6013e2b', LIKE['gtools821']
assert LIKE['gates821']['ca'] == 'd6013e2b' and LIKE['gates821']['cb'] == '013236ed', LIKE['gates821']
assert LIKE['q821']['ca'] == 'a230da75' and LIKE['q821']['cb'] == '1dc57813', LIKE['q821']
assert LIKE['ent821']['ca'] == '1dc57813' and LIKE['ent821']['cb'] == '07e4de8d', LIKE['ent821']
assert LIKE['ledger821']['ca'] == '07e4de8d' and LIKE['ledger821']['cb'] == '558709a9', LIKE['ledger821']   # ### mended forward at b822 step zero: row 42 is the ledger-line bank's commit 558709a9 (058e610b, row 41, the papers' commit); the first run refused here, nothing written
assert LIKE['rec821']['ca'] == 'f0e866c7' and LIKE['rec821']['cb'] == '2d159671', LIKE['rec821']
CLOSE = round(LIKE['rec821']['hx'] - ROOT_WAIT['b821'] / 3600.0, 2)
CLOSE_ACT = 'b821'
PER_GATE = LIKE['gates821']['hx'] / 10.0
PER_ENTRY = LIKE['ent821']['hx'] / 10.0
EDS_EST = round(LIKE['eds821']['hx'] + 0.10, 2)    # b821's editions, with the seat's 0.10 h for the larger count of keys (31 against 23)
CHECK = round(LIKE['chk821']['hx'], 2)             # b821's checks, the reader's scan and table E among them
POINTERS = 0.02       # the seat's figure for each gate's search of (6)(b) for places that point to a sentence or section a key changes
GATES = round(LIKE['gtools821']['hx'] + (PER_GATE + POINTERS) * NPAPERS, 2)
SEARCH7 = 0.35        # the seat's figure for the search of the twenty of (7): the scratch committed, its run over the twenty, each place read and given its reading, the bank
QUESTIONS = round(LIKE['q821']['hx'], 2)            # b821's entry tool carried and its one question of (6)(e) with its wait, inside the ceiling
ENTRIES = round(PER_ENTRY * NPAPERS + 0.05, 2)       # b821's figure for one entry times the eight, with the seat's 0.05 h for the maps rebuilt at the last
LEDGER = round(LIKE['ledger821']['hx'], 2)           # b821's ledger rows (eleven dated lines and four entries there; eight dated lines, [D1] and no entry here)
REST_SZ = 0.25        # the seat's figure for the rest of step zero: the list of (3)(d), the ferry scan, the intake, the misses, the read-first and step-zero banks, the events, the push
DISPATCH_CAP = 0
SZ = SPENT + REST_SZ
LO = round(SZ + EDS_EST + CHECK + GATES + QUESTIONS + ENTRIES + SEARCH7 + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
LAST_GATE_BEGIN = min(LAST_GATE_BY, BEGIN_CLOSE)
L = []
L.append('b822 -- STEP ZERO, (R432)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b822_price.py, committed before its run, from b821`s step rows ((3)(a), (b)); its json data/b822_price.json')
L.append('### written by the same run. An estimate is the seat`s and printed so. No figure of the navigator`s workspace enters this table.')
L.append('### THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it, the root`s wait and the hours paused at' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('sz821', 'b821`s step zero, the opening row to its last step-zero commit'),
                ('eds821', 'b821`s keys and registry tools carried to its ten editions by 23 keys, blocks, banks and the papers` push read back'),
                ('chk821', 'b821`s re-pin reader, builder and plan tool carried, the three checks of its (5) over ten editions, the reader`s scan and table E'),
                ('gtools821', 'b821`s gate and refcompare tools carried and committed'),
                ('gates821', 'b821`s gates 1 to 10, ten reads banked and pushed one by one'),
                ('q821', 'b821`s entry tool carried and its question of (6)(e) put and answered'),
                ('ent821', 'b821`s ten entries, seven without a question and three on the answer'),
                ('ledger821', 'b821`s ERRATA and ledger-lines tools carried, [L1], eleven dated lines and four entries read back'),
                ('rec821', 'b821`s record close, its close tool committed to its act root, the closing page and the root inside it')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): b821`s record close with its root`s wait apart (none: its root not answered); the root`s question before the closing page at this act ((2)(df))')
L.append('  b821: %.2f h less its root`s wait of %d s = %.2f h' % (LIKE['rec821']['h'], ROOT_WAIT['b821'], CLOSE))
L.append('  THE RECORD CLOSE: %.2f h, %s`s, THE PRICE' % (CLOSE, CLOSE_ACT))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e), AND THE SHARES OF (3)(c), THE RULING`S')
L.append('  (4)    C1  THE EDITIONS by the keys tool at %d keys in %d papers, the synthetic rows run first, each composition against part 2`s digest, written beside its source with its REGISTRY block, '
         'the papers` commit pushed and read back | %.2f h: b821`s (%.2f h), with the seat`s 0.10 h for the larger count of keys' % (NKEYS, NPAPERS, EDS_EST, LIKE['eds821']['h']))
L.append('  (5)    C1  THE RE-PIN READER over the eight editions, THE BUILDER`S CHECK and THE READER`S SCAN with TABLE E | %.2f h, b821`s' % CHECK)
L.append('  (6)    C2  THE EIGHT GATES in part 2`s order, each read by hand beside its sections and searched for places that point to a changed sentence, banked and pushed | %.2f h: the tool carried once (%.2f h), '
         'b821`s figure for one gate (%.3f h) and the seat`s %.2f h for the search, times the eight ; THE LAST GATE READ BEGUN BY HOUR %.2f, %s' % (
             GATES, LIKE['gtools821']['h'], PER_GATE, POINTERS, LAST_GATE_BEGIN, at(LAST_GATE_BEGIN)))
L.append('  (6)(e) C2  THE ENTRY TOOL AND THE ONE QUESTION where an item stands, its wait inside the ceiling | %.2f h, b821`s (%s)' % (QUESTIONS, show(LIKE['q821'])))
L.append('  (6)    C2  THE ENTRIES with the maps rebuilt at the last | %.2f h: b821`s %.3f h an entry times the eight, with the seat`s 0.05 h for the maps' % (ENTRIES, PER_ENTRY))
L.append('  (7)    C2  THE SEARCH OF THE TWENTY, each place read and given one of the three readings, data/b822_remnants.txt | %.2f h, the seat`s figure' % SEARCH7)
L.append('  (9)    C3  THE LEDGER LINE [L1], THE EIGHT DATED LINES AND [D1], THE REGISTRY ROWS | %.2f h: b821`s' % LEDGER)
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat`s %.2f h in the sum, printed so (b821`s whole step zero: %.2f h)' % (SPENT, REST_SZ, LIKE['sz821']['h']))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R432)(3)(a), (b), (c)): 4 hours of the clock from the opening row, the root`s wait apart, the waits for the other answers inside it, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 4 hours end at %s with no pause and the root`s wait apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + the editions %.2f + the three checks %.2f + the gates %.2f + the entry tool and the question %.2f + the entries %.2f + the search of (7) %.2f '
         '+ the ledger, ERRATA and registry %.2f + the close %.2f = %.2f h against %d h -> %s' % (
             SZ, EDS_EST, CHECK, GATES, QUESTIONS, ENTRIES, SEARCH7, LEDGER, CLOSE, LO, CEIL,
             'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 6 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, to %s' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and the root`s wait apart; a pause moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE SHARES ((3)(c)): STEP ZERO WHOLE BEFORE COMPONENT 1 ; THE LAST GATE READ BEGUN BY HOUR %.2f, %s (the ruling`s hour 3 or the close`s hour %.2f, whichever is sooner); '
         'a paper whose gate read has not begun by that hour is carried to the next act by one line of the closing, its edition written and unaltered, its predecessor standing inside' % (
             LAST_GATE_BEGIN, at(LAST_GATE_BEGIN), BEGIN_CLOSE))
L.append('')
L.append('## THE DISPATCH CAP ((15)): %d, nothing built and no dispatch sent' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (%s`s, the root`s wait apart), BEGUN BY HOUR %.2f ; '
         'THE LAST GATE BEGUN BY HOUR %.2f ; THE SUM %.2f h AGAINST 4 h ; THE CEILING %.2f h ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (
             SPENT, CLOSE, CLOSE_ACT, BEGIN_CLOSE, LAST_GATE_BEGIN, LO, CEIL_TAKEN))
text = NL.join(L) + NL
for v in LIKE.values():
    v.pop('hx')
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         close_record=dict(price=CLOSE, act=CLOSE_ACT, root_waits_s=ROOT_WAIT), begin_close_h=BEGIN_CLOSE,
         last_gate_begin_h=LAST_GATE_BEGIN, per_gate_h=round(PER_GATE, 3), pointers_h=POINTERS, per_entry_h=round(PER_ENTRY, 3),
         editions_h=EDS_EST, check_h=CHECK, gates_h=GATES, questions_h=QUESTIONS, entries_h=ENTRIES, search7_h=SEARCH7,
         ledger_h=LEDGER, sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b822_price.txt', text), ('b822_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
