# -*- coding: utf-8 -*-
"""b821 step zero, (R431)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b820_price.py's form, its rows set to (R431)'s parts, priced as (3)(a) and (b) name: from b815's step rows (seven editions by 36 keys,
seven gates, closed at hour 2.39 of 4) and b820's (twenty editions by 74 keys, twenty gates, closed at hour 5.19 of 6 with two waits inside),
the larger of the two where both hold a like row, the record having shown prices low (data/b810_misses.txt (1)). THE RECORD CLOSE is priced
from each act's rows from its close tool's commit to its closing page, each with its root's wait apart (b815's closing :8, b820's :7); the
larger is the price, and the hour the close must begin is printed. The like rows are read from the acts' step banks by their two rows' times
and commits, never typed; each figure the seat sets is printed as the seat's, beside the rows it rests on. (R431) has no copy of scripts. The
gates are the tools carried once and the larger of the two acts' figure for one gate times the ten; the eight rows of (7) take the seat's
figure; the entries the larger figure for one entry times the ten, the tool carried once; the four entries of ERRATA take the seat's figure
each for the setting beside its section, on the larger of the two acts' ledger rows. The shares of (3)(c) are the ruling's: step zero whole
before component 1, the last gate read of (6) begun by hour 3. Where the table's sum passes 4 hours, the sum is the ceiling, to 6 hours and
no further, and no miss is entered for the difference ((3)(b)). A pause the author asks for stops the clock ((3)(a)); none stands at this
table, and the hours paused are printed 0. No dispatch at this act ((15)): the cap 0. Writes data/b821_price.txt and data/b821_price.json,
each whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b821_price.py dry|write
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
NPAPERS = 10
NKEYS = 23
NROWS7 = 8
NENTRIES = 4
ROOT_WAIT = dict(b815=52,     # ### data/b815_closing.txt :8, THE ROOT`S WAIT: asked 22:31:58.972Z, answered 22:32:50.689Z, 52 s (0.01 h), apart
                 b820=2699)   # ### data/b820_closing.txt :7, THE WAITS: the root`s asked 12:50:39.241Z, answered 13:35:37.748Z, 2699 s (0.75 h), apart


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


OPEN = rows('b821')[0]
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    sz815=span('b815', 1, 6),         # b815's step zero, the opening row to its last step-zero commit
    sz820=span('b820', 1, 5),         # b820's step zero, the opening row to its last step-zero commit
    eds815=span('b815', 7, 12),       # b815's keys and registry tools carried, its seven editions, blocks, banks and the papers' push read back
    eds820=span('b820', 6, 10),       # b820's keys and registry tools carried, its twenty editions, blocks and the editions bank
    chk815=span('b815', 12, 14),      # b815's re-pin reader and builder carried and run over its seven editions
    chk820=span('b820', 10, 12),      # b820's re-pin reader, builder and plan tool carried and the three checks of its (5) run over twenty editions
    gtools820=span('b820', 12, 13),   # b820's gate and reference tools carried and committed
    gates820=span('b820', 13, 33),    # b820's gates 1 to 20, twenty gate reads banked one by one, each pushed
    gates815=span('b815', 16, 22),    # b815's gates 1 to 7 less the first, six gate reads banked one by one, each pushed
    ent820=span('b820', 33, 48),      # b820's entry tool carried and its fourteen entries without a question
    ledger820=span('b820', 55, 60),   # b820's ERRATA and ledger-lines tools carried, [L1], twenty dated lines and nine entries read back, the papers' push capture
    ledger815=span('b815', 31, 34),   # b815's ledger-lines and ERRATA tools carried, [L1], seven dated lines and one entry read back
    rec820=span('b820', 62, 68),      # b820's record close: its close tool committed (071202ef) to its closing page (8c241eb6), the root's wait inside
    rec815=span('b815', 35, 39),      # b815's record close: its close tool committed (e6a74f58) to its closing page (51db813d), the root's wait inside
)
assert LIKE['sz815']['ca'] == 'adf66709' and LIKE['sz815']['cb'] == '29ca6011', LIKE['sz815']
assert LIKE['sz820']['ca'] == 'a9f2c7a8' and LIKE['sz820']['cb'] == '8fd43fe6', LIKE['sz820']
assert LIKE['eds815']['cb'] == '55d27542', LIKE['eds815']
assert LIKE['eds820']['ca'] == '76e8d515' and LIKE['eds820']['cb'] == 'fe32a6ba', LIKE['eds820']
assert LIKE['chk815']['cb'] == '0d0b0ede' and LIKE['chk820']['cb'] == '2f722d01', (LIKE['chk815'], LIKE['chk820'])
assert LIKE['gtools820']['cb'] == 'bc254bbd', LIKE['gtools820']
assert LIKE['gates820']['ca'] == 'bc254bbd' and LIKE['gates820']['cb'] == 'ccd9f5ff', LIKE['gates820']
assert LIKE['gates815']['ca'] == 'e17d3d44' and LIKE['gates815']['cb'] == 'd7ad86da', LIKE['gates815']
assert LIKE['ent820']['ca'] == 'ccd9f5ff' and LIKE['ent820']['cb'] == 'f1fe67ba', LIKE['ent820']
assert LIKE['ledger820']['ca'] == '9af8575a' and LIKE['ledger820']['cb'] == '41b1af2d', LIKE['ledger820']
assert LIKE['ledger815']['ca'] == 'bc180bb9' and LIKE['ledger815']['cb'] == '9e5325b7', LIKE['ledger815']
assert LIKE['rec820']['ca'] == '071202ef' and LIKE['rec820']['cb'] == '8c241eb6', LIKE['rec820']
assert LIKE['rec815']['ca'] == 'e6a74f58' and LIKE['rec815']['cb'] == '51db813d', LIKE['rec815']
CLOSES = dict(
    b815=round(LIKE['rec815']['hx'] - ROOT_WAIT['b815'] / 3600.0, 2),
    b820=round(LIKE['rec820']['hx'] - ROOT_WAIT['b820'] / 3600.0, 2),
)
CLOSE_ACT = max(CLOSES, key=lambda k: CLOSES[k])
CLOSE = CLOSES[CLOSE_ACT]
PER_GATE = dict(b820=LIKE['gates820']['hx'] / 20.0, b815=LIKE['gates815']['hx'] / 6.0)
GATE_ACT = max(PER_GATE, key=lambda k: PER_GATE[k])
PER_ENTRY = LIKE['ent820']['hx'] / 14.0
EDS_EST = round(max(LIKE['eds815']['hx'], LIKE['eds820']['hx']) + 0.15, 2)           # the larger of the two acts' editions, with the seat's 0.15 h for the synthetic rows, the REPLACE-LINE kind among them
CHECK = round(max(LIKE['chk815']['hx'], LIKE['chk820']['hx']), 2)                       # the larger of the two acts' checks (b820's holding its reader's scan and table E)
READER = 0.15         # the seat's figure for the reader's scan of (5)(c) beyond b820's row: its control first, both tables banked, the read by hand of its residue
GATES = round(LIKE['gtools820']['hx'] + PER_GATE[GATE_ACT] * NPAPERS, 2)               # the tools carried once, the larger figure for one gate times the ten
ROWS7 = round(0.04 * NROWS7, 2)   # the seat's 0.04 h for each row of (7), read by section at the place it names and banked
ENTRIES = round(0.10 + PER_ENTRY * NPAPERS, 2)                                          # the seat's 0.10 h for the entry tool carried, b820's figure for one entry times the ten, the maps rebuilt at the last
QUESTIONS = 0.10      # the seat's figure for one question of (6)(e) where an item stands, its wait counted inside the ceiling; none where no item stands
LEDGER = round(max(LIKE['ledger820']['hx'], LIKE['ledger815']['hx']) + 0.05 * NENTRIES, 2)   # the larger of the two acts' ledger rows, with the seat's 0.05 h for each of the four entries set beside its section before filing
REST_SZ = 0.25        # the seat's figure for the rest of step zero: the list of (3)(d), the ferry scan, the intake, the misses, the read-first and step-zero banks, the events, the push
DISPATCH_CAP = 0
SZ = SPENT + REST_SZ
LO = round(SZ + EDS_EST + CHECK + READER + GATES + ROWS7 + ENTRIES + QUESTIONS + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
LAST_GATE_BEGIN = min(LAST_GATE_BY, BEGIN_CLOSE)
L = []
L.append('b821 -- STEP ZERO, (R431)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b821_price.py, committed before its run, from b815`s and b820`s step rows ((3)(a), (b)); its json data/b821_price.json')
L.append('### written by the same run. An estimate is the seat`s and printed so. No figure of the navigator`s workspace enters this table.')
L.append('### THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it, the root`s wait and the hours paused at' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('sz815', 'b815`s step zero, the opening row to its last step-zero commit'),
                ('sz820', 'b820`s step zero, the opening row to its last step-zero commit'),
                ('eds815', 'b815`s keys and registry tools carried to its seven editions by 36 keys, blocks, banks and the papers` push read back'),
                ('eds820', 'b820`s keys and registry tools carried to its twenty editions by 74 keys, blocks and the editions bank'),
                ('chk815', 'b815`s re-pin reader and builder carried and run over seven editions'),
                ('chk820', 'b820`s re-pin reader, builder and plan tool carried, the three checks of its (5) over twenty editions'),
                ('gtools820', 'b820`s gate and reference tools carried and committed'),
                ('gates820', 'b820`s gates 1 to 20, twenty reads banked and pushed one by one'),
                ('gates815', 'b815`s gates 2 to 7, six reads banked and pushed one by one'),
                ('ent820', 'b820`s entry tool carried and its fourteen entries without a question'),
                ('ledger820', 'b820`s ERRATA and ledger-lines tools carried, [L1], twenty dated lines and nine entries read back, the push capture'),
                ('ledger815', 'b815`s ledger-lines and ERRATA tools carried, [L1], seven dated lines and one entry read back'),
                ('rec820', 'b820`s record close, its close tool committed to its closing page, the root`s wait inside it'),
                ('rec815', 'b815`s record close, its close tool committed to its closing page, the root`s wait inside it')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): each act`s record close with its root`s wait apart; the larger the price')
L.append('  b815: %.2f h less its root`s wait of %d s = %.2f h' % (LIKE['rec815']['h'], ROOT_WAIT['b815'], CLOSES['b815']))
L.append('  b820: %.2f h less its root`s wait of %d s = %.2f h' % (LIKE['rec820']['h'], ROOT_WAIT['b820'], CLOSES['b820']))
L.append('  THE RECORD CLOSE: %.2f h, %s`s, THE PRICE' % (CLOSE, CLOSE_ACT))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e), AND THE SHARES OF (3)(c), THE RULING`S')
L.append('  (4)    C1  THE EDITIONS by the keys tool at %d keys in %d papers, the synthetic rows run first, each composition against part 2`s digest, written beside its source with its REGISTRY block, '
         'the papers` commit pushed and read back | %.2f h: the larger of b815`s (%.2f h) and b820`s (%.2f h), with the seat`s 0.15 h for the synthetic rows' % (
             NKEYS, NPAPERS, EDS_EST, LIKE['eds815']['h'], LIKE['eds820']['h']))
L.append('  (5)(a), (b) C1  THE RE-PIN READER over the ten editions and THE BUILDER`S CHECK | %.2f h, the larger of b815`s (%.2f h) and b820`s (%.2f h)' % (CHECK, LIKE['chk815']['h'], LIKE['chk820']['h']))
L.append('  (5)(c) C1  THE READER`S SCAN with its control first, the read by hand of its residue, and TABLE E | %.2f h, the seat`s figure beyond b820`s row' % READER)
L.append('  (6)    C2  THE TEN GATES in part 2`s order, each read by hand beside its sections, banked and pushed | %.2f h: the tools carried once (%.2f h), %s`s figure for one gate (%.3f h, the larger of b820`s %.3f and b815`s %.3f) '
         'times the ten ; THE LAST GATE READ BEGUN BY HOUR %.2f, %s' % (
             GATES, LIKE['gtools820']['h'], GATE_ACT, PER_GATE[GATE_ACT], PER_GATE['b820'], PER_GATE['b815'], LAST_GATE_BEGIN, at(LAST_GATE_BEGIN)))
L.append('  (7)    C2  THE EIGHT ROWS read by section at the places named, each HELD THERE or NOT HELD THERE, banked | %.2f h, the seat`s 0.04 h a row' % ROWS7)
L.append('  (6)    C2  THE ENTRIES with the maps rebuilt at the last | %.2f h: the seat`s 0.10 h for the tool carried and b820`s %.3f h an entry (%s) times the ten' % (ENTRIES, PER_ENTRY, show(LIKE['ent820'])))
L.append('  (6)(e) C2  THE ONE QUESTION where an item stands, its wait inside the ceiling | %.2f h, the seat`s figure' % QUESTIONS)
L.append('  (9)    C3  THE LEDGER LINE [L1], THE TEN DATED LINES AND [D1], THE FOUR ENTRIES OF ERRATA, THE REGISTRY ROWS | %.2f h: the larger of b820`s (%.2f h) and b815`s (%.2f h), with the seat`s 0.05 h for each of the four entries set beside its section' % (
    LEDGER, LIKE['ledger820']['h'], LIKE['ledger815']['h']))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat`s %.2f h in the sum, printed so (b815`s whole step zero: %.2f h ; b820`s: %.2f h)' % (SPENT, REST_SZ, LIKE['sz815']['h'], LIKE['sz820']['h']))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R431)(3)(a), (b), (c)): 4 hours of the clock from the opening row, the root`s wait apart, the waits for the other answers inside it, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 4 hours end at %s with no pause and the root`s wait apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + the editions %.2f + the re-pin reader and the builder`s check %.2f + the reader`s scan %.2f + the gates %.2f + the rows of (7) %.2f + the entries %.2f + the question %.2f '
         '+ the ledger, ERRATA and registry %.2f + the close %.2f = %.2f h against %d h -> %s' % (
             SZ, EDS_EST, CHECK, READER, GATES, ROWS7, ENTRIES, QUESTIONS, LEDGER, CLOSE, LO, CEIL,
             'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 6 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, to %s' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and the root`s wait apart; a pause moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE SHARES ((3)(c)): STEP ZERO WHOLE BEFORE COMPONENT 1 ; THE LAST GATE READ BEGUN BY HOUR %.2f, %s (the ruling`s hour 3 or the close`s hour %.2f, whichever is sooner); '
         'a paper whose gate read has not begun by that hour is carried to the next act by one line of the closing, its edition written and unaltered, its predecessor standing inside' % (
             LAST_GATE_BEGIN, at(LAST_GATE_BEGIN), BEGIN_CLOSE))
L.append('')
L.append('## THE DISPATCH CAP ((15)): %d, nothing built and no dispatch sent' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (%s`s, the larger of two, the root`s wait apart), BEGUN BY HOUR %.2f ; '
         'THE LAST GATE BEGUN BY HOUR %.2f ; THE SUM %.2f h AGAINST 4 h ; THE CEILING %.2f h ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (
             SPENT, CLOSE, CLOSE_ACT, BEGIN_CLOSE, LAST_GATE_BEGIN, LO, CEIL_TAKEN))
text = NL.join(L) + NL
for v in LIKE.values():
    v.pop('hx')
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         closes=CLOSES, close_record=dict(price=CLOSE, act=CLOSE_ACT, root_waits_s=ROOT_WAIT), begin_close_h=BEGIN_CLOSE,
         last_gate_begin_h=LAST_GATE_BEGIN, per_gate_h={k: round(v, 3) for k, v in PER_GATE.items()}, per_entry_h=round(PER_ENTRY, 3),
         editions_h=EDS_EST, check_h=CHECK, reader_h=READER, gates_h=GATES, rows7_h=ROWS7, entries_h=ENTRIES, questions_h=QUESTIONS,
         ledger_h=LEDGER, sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b821_price.txt', text), ('b821_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
