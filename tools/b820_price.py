# -*- coding: utf-8 -*-
"""b820 step zero, (R430)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b817_price.py's form, its rows set to (R430)'s parts, priced as (3)(a) and (b) name: from b815's step rows (seven editions by 36 keys,
seven gates, closed at hour 2.39 of 4) and b814's (twenty editions by 464 keys, twenty gates, closed at hour 4.19 of 8), the larger of the
two where both hold a like row, the record having shown prices low (data/b810_misses.txt (1)). THE RECORD CLOSE is priced from each act's
rows from its close tool's commit to its closing page, each with its root's wait apart (each act's closing page :8 or :9); the larger is the
price, and the hour the close must begin is printed. The like rows are read from the acts' step banks by their two rows' times and commits,
never typed; each figure the seat sets is printed as the seat's, beside the rows it rests on. The copy of (7) has no like row but b815's read
of (4)(e) banked before its keys tool's dry run, with the seat's figure for the scan of four scripts beside; the reader's scan of (5)(c) and
table E have no like row in b815 or b814, and take the seat's figure, printed so. The gates are b814's tools carried once and the larger of
the two acts' figure for one gate times the twenty, with the seat's figure for the read of each note of group M beside its entry and of each
key of group N; the nine entries of ERRATA take the seat's figure each for the setting beside its source, on the larger of the two acts' ledger
rows. The shares of (3)(c) are the ruling's: step zero whole before component 1, the copy of (7) before the keys tool's dry run, the last gate
read of (6) begun by hour 5. Where the table's sum passes 6 hours, the sum is the ceiling, to 8 hours and no further, and no miss is entered
for the difference ((3)(b)). A pause the author asks for stops the clock ((3)(a)); none stands at this table, and the hours paused are printed
0. No dispatch at this act ((15)): the cap 0. Writes data/b820_price.txt and data/b820_price.json, each whole, once (mode x); `dry` writes
nothing.

  python -X utf8 -u tools/b820_price.py dry|write
"""
import datetime as DT
import io
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
NL = '\n'
CEIL = 6.0
CEIL_MAX = 8.0
LAST_GATE_BY = 5.0
PAUSED = 0.0
NPAPERS = 20
NKEYS = 74
NGROUP_M = 7
NGROUP_N = 3
NENTRIES = 9
ROOT_WAIT = dict(b814=190,    # ### data/b814_closing.txt :9, THE ROOT`S WAIT: asked 18:51:11.075Z, answered 18:54:20.819Z, 190 s (0.05 h), apart
                 b815=52)     # ### data/b815_closing.txt :8, THE ROOT`S WAIT: asked 22:31:58.972Z, answered 22:32:50.689Z, 52 s (0.01 h), apart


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


OPEN = rows('b820')[0]
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    sz815=span('b815', 1, 6),         # b815's step zero, the opening row to its last step-zero commit
    copy815=span('b815', 6, 7),       # b815's read of (4)(e) banked before its keys tool's dry run (the like of (7)'s copy before the keys)
    eds815=span('b815', 7, 12),       # b815's keys and registry tools carried, its seven editions, blocks, banks and the papers' push read back
    eds814=span('b814', 5, 10),       # b814's keys and registry tools carried and mended once, its nineteen editions, blocks and banks
    chk815=span('b815', 12, 14),      # b815's re-pin reader and builder carried and run over its seven editions
    chk814=span('b814', 10, 12),      # b814's re-pin reader and builder carried and run over its nineteen editions
    gtools814=span('b814', 12, 13),   # b814's gate and refcompare tools carried and committed
    gates814=span('b814', 21, 37),    # b814's gates 4 to 20, sixteen gate reads banked one by one, each pushed
    gates815=span('b815', 16, 22),    # b815's gates 1 to 7 less the first, six gate reads banked one by one, each pushed
    ent814=span('b814', 37, 58),      # b814's entry tool carried and its twenty entries, the maps rebuilt at the last
    ledger814=span('b814', 59, 63),   # b814's ledger-lines and ERRATA tools carried and mended once, [L1] and twenty dated lines read back
    ledger815=span('b815', 31, 34),   # b815's ledger-lines and ERRATA tools carried, [L1], seven dated lines and one entry read back
    rec814=span('b814', 64, 70),      # b814's record close: its close tool committed (be5401f0) to its closing page (17150d0c), the root's wait inside
    rec815=span('b815', 35, 39),      # b815's record close: its close tool committed (e6a74f58) to its closing page (51db813d), the root's wait inside
)
assert LIKE['sz815']['ca'] == 'adf66709' and LIKE['sz815']['cb'] == '29ca6011', LIKE['sz815']
assert LIKE['copy815']['cb'] == 'c65de89c' and LIKE['eds815']['cb'] == '55d27542', (LIKE['copy815'], LIKE['eds815'])
assert LIKE['eds814']['ca'] == '68197708' and LIKE['eds814']['cb'] == '5faed420', LIKE['eds814']
assert LIKE['chk815']['cb'] == '0d0b0ede' and LIKE['chk814']['cb'] == '5e7ef24c', (LIKE['chk815'], LIKE['chk814'])
assert LIKE['gtools814']['cb'] == 'a38a301f', LIKE['gtools814']
assert LIKE['gates814']['ca'] == '95e9aea5' and LIKE['gates814']['cb'] == '09a17f11', LIKE['gates814']
assert LIKE['gates815']['ca'] == 'e17d3d44' and LIKE['gates815']['cb'] == 'd7ad86da', LIKE['gates815']
assert LIKE['ent814']['ca'] == '09a17f11' and LIKE['ent814']['cb'] == 'a5eb9610', LIKE['ent814']
assert LIKE['ledger814']['ca'] == '649509ad' and LIKE['ledger814']['cb'] == '7ea8cb47', LIKE['ledger814']
assert LIKE['ledger815']['ca'] == 'bc180bb9' and LIKE['ledger815']['cb'] == '9e5325b7', LIKE['ledger815']
assert LIKE['rec814']['ca'] == 'be5401f0' and LIKE['rec814']['cb'] == '17150d0c', LIKE['rec814']
assert LIKE['rec815']['ca'] == 'e6a74f58' and LIKE['rec815']['cb'] == '51db813d', LIKE['rec815']
CLOSES = dict(
    b814=round(LIKE['rec814']['hx'] - ROOT_WAIT['b814'] / 3600.0, 2),
    b815=round(LIKE['rec815']['hx'] - ROOT_WAIT['b815'] / 3600.0, 2),
)
CLOSE_ACT = max(CLOSES, key=lambda k: CLOSES[k])
CLOSE = CLOSES[CLOSE_ACT]
PER_GATE = dict(b814=LIKE['gates814']['hx'] / 16.0, b815=LIKE['gates815']['hx'] / 6.0)
GATE_ACT = max(PER_GATE, key=lambda k: PER_GATE[k])
COPY = round(LIKE['copy815']['hx'] + 0.10, 2)                                          # b815's read banked before its keys, with the seat's 0.10 h for the scan of four scripts and the copy's commit and push
EDS_EST = round(max(LIKE['eds815']['hx'], LIKE['eds814']['hx']) + 0.15, 2)           # the larger of the two acts' editions, with the seat's 0.15 h for the synthetic rows of the new kind and the anchors of group M
CHECK = round(max(LIKE['chk815']['hx'], LIKE['chk814']['hx']), 2)                       # the larger of the two acts' re-pin reader and builder's check
READER = 0.40         # the seat's figure for the reader's scan of (5)(c): the plan tool carried for its tables D and E, its kinds widened, its control first, both tables banked
GATES = round(LIKE['gtools814']['hx'] + PER_GATE[GATE_ACT] * NPAPERS + 0.03 * NGROUP_M + 0.02 * NGROUP_N, 2)   # the tools carried once, the larger figure for one gate times the twenty, the seat's 0.03 h a note of group M and 0.02 h a key of group N
ENTRIES = round(LIKE['ent814']['hx'], 2)                                                # b814's entry tool and twenty entries with the maps rebuilt
QUESTIONS = 0.10      # the seat's figure for one question of (6)(e) where an item stands, its wait counted inside the ceiling; none where no item stands
LEDGER = round(max(LIKE['ledger814']['hx'], LIKE['ledger815']['hx']) + 0.03 * NENTRIES, 2)   # the larger of the two acts' ledger rows, with the seat's 0.03 h for each of the nine entries set beside its source before filing
REST_SZ = 0.25        # the seat's figure for the rest of step zero: the list of (3)(d), the ferry scan, the intake, the misses, the read-first and step-zero banks, the events, the push
DISPATCH_CAP = 0
SZ = SPENT + REST_SZ
LO = round(SZ + COPY + EDS_EST + CHECK + READER + GATES + ENTRIES + QUESTIONS + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
LAST_GATE_BEGIN = min(LAST_GATE_BY, BEGIN_CLOSE)
L = []
L.append('b820 -- STEP ZERO, (R430)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b820_price.py, committed before its run, from b815`s and b814`s step rows ((3)(a), (b)); its json data/b820_price.json')
L.append('### written by the same run. An estimate is the seat`s and printed so. No figure of the navigator`s workspace enters this table.')
L.append('### THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it, the root`s wait and the hours paused at' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('sz815', 'b815`s step zero, the opening row to its last step-zero commit'),
                ('copy815', 'b815`s read of (4)(e) banked before its keys tool`s dry run'),
                ('eds815', 'b815`s keys and registry tools carried to its seven editions by 36 keys, blocks, banks and the papers` push read back'),
                ('eds814', 'b814`s keys and registry tools carried and mended once to its nineteen editions, blocks and banks'),
                ('chk815', 'b815`s re-pin reader and builder carried and run over seven editions'),
                ('chk814', 'b814`s re-pin reader and builder carried and run over nineteen editions'),
                ('gtools814', 'b814`s gate and refcompare tools carried and committed'),
                ('gates814', 'b814`s gates 4 to 20, sixteen reads banked and pushed one by one'),
                ('gates815', 'b815`s gates 2 to 7, six reads banked and pushed one by one'),
                ('ent814', 'b814`s entry tool carried and its twenty entries, the maps rebuilt at the last'),
                ('ledger814', 'b814`s ledger-lines and ERRATA tools carried and mended once, [L1] and twenty dated lines read back'),
                ('ledger815', 'b815`s ledger-lines and ERRATA tools carried, [L1], seven dated lines and one entry read back'),
                ('rec814', 'b814`s record close, its close tool committed to its closing page, the root`s wait inside it'),
                ('rec815', 'b815`s record close, its close tool committed to its closing page, the root`s wait inside it')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): each act`s record close with its root`s wait apart; the larger the price')
L.append('  b814: %.2f h less its root`s wait of %d s = %.2f h' % (LIKE['rec814']['h'], ROOT_WAIT['b814'], CLOSES['b814']))
L.append('  b815: %.2f h less its root`s wait of %d s = %.2f h' % (LIKE['rec815']['h'], ROOT_WAIT['b815'], CLOSES['b815']))
L.append('  THE RECORD CLOSE: %.2f h, %s`s, THE PRICE' % (CLOSE, CLOSE_ACT))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e), AND THE SHARES OF (3)(c), THE RULING`S')
L.append('  (7)    C1  THE SCAN AND THE COPY OF THE FOUR SCRIPTS, committed, pushed and read back, BEFORE THE KEYS TOOL`S DRY RUN | %.2f h: %s, with the seat`s 0.10 h for the scan of four scripts' % (COPY, show(LIKE['copy815'])))
L.append('  (4)    C1  THE EDITIONS by the keys tool at %d keys in %d papers, the synthetic rows run first, each composition against part 2`s digest, written beside its source with its REGISTRY block, '
         'the papers` commit pushed and read back | %.2f h: the larger of b815`s (%.2f h) and b814`s (%.2f h), with the seat`s 0.15 h for the synthetic rows of the new kind' % (
             NKEYS, NPAPERS, EDS_EST, LIKE['eds815']['h'], LIKE['eds814']['h']))
L.append('  (5)(a), (b) C1  THE RE-PIN READER over the twenty editions and THE BUILDER`S CHECK | %.2f h, the larger of b815`s (%.2f h) and b814`s (%.2f h)' % (CHECK, LIKE['chk815']['h'], LIKE['chk814']['h']))
L.append('  (5)(c) C1  THE READER`S SCAN by the plan tool`s table D, its kinds widened, its control first, and TABLE E | %.2f h, the seat`s figure (no like row in b815 or b814)' % READER)
L.append('  (6)    C2  THE TWENTY GATES in part 2`s order, each read by hand beside its rows, banked and pushed | %.2f h: the tools carried once (%.2f h), %s`s figure for one gate (%.2f h, the larger of b814`s %.3f and b815`s %.3f) '
         'times the twenty, with the seat`s 0.03 h for each of the %d notes of group M set beside its entry and 0.02 h for each of the %d keys of group N ; THE LAST GATE READ BEGUN BY HOUR %.2f, %s' % (
             GATES, LIKE['gtools814']['h'], GATE_ACT, PER_GATE[GATE_ACT], PER_GATE['b814'], PER_GATE['b815'], NGROUP_M, NGROUP_N, LAST_GATE_BEGIN, at(LAST_GATE_BEGIN)))
L.append('  (6)    C2  THE ENTRIES with the maps rebuilt at the last | %.2f h, %s' % (ENTRIES, show(LIKE['ent814'])))
L.append('  (6)(e) C2  THE ONE QUESTION where an item stands, its wait inside the ceiling | %.2f h, the seat`s figure' % QUESTIONS)
L.append('  (9)    C3  THE LEDGER LINE [L1], THE TWENTY DATED LINES AND THE NINE ENTRIES OF ERRATA, THE REGISTRY ROWS | %.2f h: the larger of b814`s (%.2f h) and b815`s (%.2f h), with the seat`s 0.03 h for each of the nine entries set beside its source' % (
    LEDGER, LIKE['ledger814']['h'], LIKE['ledger815']['h']))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat`s %.2f h in the sum, printed so (b815`s whole step zero: %.2f h)' % (SPENT, REST_SZ, LIKE['sz815']['h']))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R430)(3)(a), (b), (c)): 6 hours of the clock from the opening row, the root`s wait apart, the waits for the other answers inside it, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 6 hours end at %s with no pause and the root`s wait apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + the copy %.2f + the editions %.2f + the re-pin reader and the builder`s check %.2f + the reader`s scan %.2f + the gates %.2f + the entries %.2f + the question %.2f '
         '+ the ledger, ERRATA and registry %.2f + the close %.2f = %.2f h against %d h -> %s' % (
             SZ, COPY, EDS_EST, CHECK, READER, GATES, ENTRIES, QUESTIONS, LEDGER, CLOSE, LO, CEIL,
             'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 8 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, to %s' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and the root`s wait apart; a pause moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE SHARES ((3)(c)): STEP ZERO WHOLE BEFORE COMPONENT 1 ; THE COPY OF (7) BEFORE THE KEYS TOOL`S DRY RUN ; THE LAST GATE READ BEGUN BY HOUR %.2f, %s (the ruling`s hour 5 or the close`s hour %.2f, whichever is sooner); '
         'a paper whose gate read has not begun by that hour is carried to the next act by one line of the closing, its edition written and unaltered, its predecessor standing inside' % (
             LAST_GATE_BEGIN, at(LAST_GATE_BEGIN), BEGIN_CLOSE))
L.append('')
L.append('## THE DISPATCH CAP ((15)): %d, nothing built and no dispatch sent' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (%s`s, the larger of two, the root`s wait apart), BEGUN BY HOUR %.2f ; THE COPY BEFORE THE KEYS ; '
         'THE LAST GATE BEGUN BY HOUR %.2f ; THE SUM %.2f h AGAINST 6 h ; THE CEILING %.2f h ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (
             SPENT, CLOSE, CLOSE_ACT, BEGIN_CLOSE, LAST_GATE_BEGIN, LO, CEIL_TAKEN))
text = NL.join(L) + NL
for v in LIKE.values():
    v.pop('hx')
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         closes=CLOSES, close_record=dict(price=CLOSE, act=CLOSE_ACT, root_waits_s=ROOT_WAIT), begin_close_h=BEGIN_CLOSE,
         last_gate_begin_h=LAST_GATE_BEGIN, per_gate_h={k: round(v, 3) for k, v in PER_GATE.items()}, copy_h=COPY, editions_h=EDS_EST,
         check_h=CHECK, reader_h=READER, gates_h=GATES, entries_h=ENTRIES, questions_h=QUESTIONS, ledger_h=LEDGER, sum_h=LO,
         dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b820_price.txt', text), ('b820_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
elif sys.argv[1:] != ['dry']:
    sys.exit(__doc__)
