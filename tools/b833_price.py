# -*- coding: utf-8 -*-
"""b833 step zero, (R443)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b828_price.py's form, its rows set to (R443)'s parts, priced as (3)(a) and (b) name: from b828's step rows (two editions by 6 keys,
two gates, no question of (6)(e), two entries, closed at hour 1.42 of the clock with the root's wait apart). THE RECORD CLOSE is priced from
b828's rows from its last component-3 row (06b3a1a5, row 22), so that the root's question, the writing of its close tool, its closing page
(f2ef477c, row 26), its act root (1db44c0b, row 27) and its last step row (db6a4c25, row 28) are inside, less the root's wait (asked
19:57:55Z and answered 20:02:21Z, 267 s, data/b828_closing.txt :7). The like rows are read from the step bank by their two rows' times and
commits, never typed; each figure the seat sets is printed as the seat's, beside the rows it rests on. The papers are three in place of two:
b828's gates are scaled by three halves (the seat's figure, printed so), its gate tools taken whole. The keys are 32 in place of 6: b828's
editions scaled by three halves for the third paper (the seat's figure), the keys tool's run not lowered or raised by its count. The check of
(5)(d) sets 28 keys' sentences beside nine rows in place of b828's four: b828's checks scaled by two (the seat's figure). b828 put no question
of (6)(e): b827's one question (rows 15 to 16) priced in its place. THE SEARCH OF THE THREE EDITIONS ((7)) has no like row: the seat's 0.25 h,
printed so. The shares of (3)(c) are the ruling's: step zero whole before component 1, the last gate read of (6) begun by hour 2. Where the
table's sum passes 3 hours, the sum is the ceiling, to 5 hours and no further, and no miss is entered for the difference ((3)(b)). A pause
the author asks for stops the clock ((3)(a)); none stands at this table, and the hours paused are printed 0. No dispatch at this act ((15)):
the cap 0. Writes data/b833_price.txt and data/b833_price.json, each whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b833_price.py dry|write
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
NKEYS = 32
ROOT_WAIT = dict(b828=267)   # ### data/b828_closing.txt :7: the root's question asked 19:57:55.084Z, answered 20:02:21.985Z, 267 s
GATE_SCALE = 3.0 / 2.0       # ### the seat's figure: three gates in place of b828's two
EDS_SCALE = 3.0 / 2.0        # ### the seat's figure: three editions in place of b828's two
CHECK_SCALE = 2.0            # ### the seat's figure: 28 keys' sentences beside nine rows in place of b828's four sentences
SEARCH7 = 0.25               # ### the seat's figure: the search of the three editions ((7)), no like row
REST_SZ = 0.25               # ### the seat's figure: the rest of step zero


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


OPEN = rows('b833')[0]
assert OPEN['commit'].startswith('ced59c1d'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    sz828=span('b828', 1, 5),          # b828's step zero, the opening row to its step-zero commit
    eds828=span('b828', 5, 11),        # b828's keys and registry tools carried, its two editions, the registry blocks, the editions bank, the pushes
    chk828=span('b828', 11, 13),       # b828's re-pin reader, builder and plan tool carried and the four checks of its (5)
    gtools828=span('b828', 13, 14),    # b828's gate and refcompare tools carried and set
    gates828=span('b828', 14, 15),     # b828's two gates banked
    ent828=span('b828', 15, 17),       # b828's entry tool carried and its two entries, the maps rebuilt at the last
    ledger828=span('b828', 17, 22),    # b828's ERRATA and ledger-lines tools carried, two dated lines and [L1], read back
    rec828=span('b828', 22, 28),       # b828's record close: from its last component-3 row to its last step row, the root, the close tool, the page and the act root inside
    q827=span('b827', 15, 16),         # b827's one question of (6)(e) put and answered (b828 put none)
)
assert LIKE['sz828']['ca'] == 'feccf398' and LIKE['sz828']['cb'] == 'ecfeaaa7', LIKE['sz828']
assert LIKE['eds828']['cb'] == '77fbf018', LIKE['eds828']
assert LIKE['chk828']['cb'] == 'c86733b4', LIKE['chk828']
assert LIKE['gtools828']['cb'] == 'b745e541', LIKE['gtools828']
assert LIKE['gates828']['cb'] == '6f9c70c5', LIKE['gates828']
assert LIKE['ent828']['cb'] == 'bd0eba6a', LIKE['ent828']
assert LIKE['ledger828']['ca'] == 'bd0eba6a' and LIKE['ledger828']['cb'] == '06b3a1a5', LIKE['ledger828']
assert LIKE['rec828']['ca'] == '06b3a1a5' and LIKE['rec828']['cb'] == 'db6a4c25', LIKE['rec828']
assert LIKE['q827']['cb'] == '25c86cbf', LIKE['q827']
CLOSE = round(LIKE['rec828']['hx'] - ROOT_WAIT['b828'] / 3600.0, 2)
CLOSE_ACT = 'b828'
EDS_EST = round(EDS_SCALE * LIKE['eds828']['hx'], 2)
CHECK = round(CHECK_SCALE * LIKE['chk828']['hx'], 2)
GATES = round(LIKE['gtools828']['hx'] + GATE_SCALE * LIKE['gates828']['hx'], 2)
QUESTIONS = round(LIKE['q827']['hx'], 2)
ENTRIES = round(LIKE['ent828']['hx'], 2)
LEDGER = round(LIKE['ledger828']['hx'], 2)
DISPATCH_CAP = 0
SZ = SPENT + REST_SZ
LO = round(SZ + EDS_EST + CHECK + SEARCH7 + GATES + QUESTIONS + ENTRIES + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
LAST_GATE_BEGIN = min(LAST_GATE_BY, BEGIN_CLOSE)
L = []
L.append('b833 -- STEP ZERO, (R443)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b833_price.py, committed before its run, from b828`s step rows ((3)(a), (b)); its json data/b833_price.json')
L.append('### written by the same run. An estimate is the seat`s and printed so. No figure of the navigator`s workspace enters this table.')
L.append('### THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it, the root`s wait and the hours paused at' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('sz828', 'b828`s step zero, the opening row to its step-zero commit'),
                ('eds828', 'b828`s keys and registry tools carried to its two editions by 6 keys, the registry blocks, the editions bank and the pushes'),
                ('chk828', 'b828`s re-pin reader, builder and plan tool carried, the four checks of its (5)'),
                ('gtools828', 'b828`s gate and refcompare tools carried and set'),
                ('gates828', 'b828`s two gates, banked'),
                ('ent828', 'b828`s entry tool carried and its two entries, the maps rebuilt at the last'),
                ('ledger828', 'b828`s ERRATA and ledger-lines tools carried, two dated lines and [L1], read back'),
                ('rec828', 'b828`s record close, from its last component-3 row to its last step row, the root`s question, its close tool, the page and the act root inside it'),
                ('q827', 'b827`s question of (6)(e) put and answered (b828 put none)')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): b828`s record close with its root`s wait apart; the root`s question before the closing page at this act ((2)(em))')
L.append('  b828: %.2f h less its root`s wait of %d s = %.2f h' % (LIKE['rec828']['h'], ROOT_WAIT['b828'], CLOSE))
L.append('  THE RECORD CLOSE: %.2f h, %s`s, THE PRICE' % (CLOSE, CLOSE_ACT))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e): (4), THEN (5), THEN (7), THEN (6), THEN (9); THE SHARES OF (3)(c), THE RULING`S')
L.append('  (4)    C1  THE EDITIONS by the keys tool at %d keys in %d papers, the synthetic rows run first, each composition against part 2`s digest, written beside its source with its REGISTRY block, '
         'the papers` commit pushed and read back | %.2f h: b828`s (%.2f h) scaled by the seat`s three halves' % (NKEYS, NPAPERS, EDS_EST, LIKE['eds828']['h']))
L.append('  (5)    C1  THE RE-PIN READER over the three editions at three tags, THE BUILDER`S CHECK, THE READER`S SCAN with TABLE E and EACH SENTENCE OF THE 28 KEYS SET BESIDE ITS ROW | %.2f h: b828`s (%.2f h) scaled by the seat`s two' % (CHECK, LIKE['chk828']['h']))
L.append('  (7)    C1  THE SEARCH OF THE THREE EDITIONS, one bank | %.2f h: the seat`s, no like row' % SEARCH7)
L.append('  (6)    C2  THE GATE TOOLS AND THE THREE GATES in part 2`s order, each read by hand at each sentence its keys wrote and at each place that points to a changed sentence, banked | %.2f h: b828`s tools (%.2f h) whole and its two gates (%.2f h) scaled to three by the seat`s three halves ; '
         'THE LAST GATE READ BEGUN BY HOUR %.2f, %s' % (GATES, LIKE['gtools828']['h'], LIKE['gates828']['h'], LAST_GATE_BEGIN, at(LAST_GATE_BEGIN)))
L.append('  (6)(e) C2  THE ONE QUESTION where an item stands, its wait inside the ceiling | %.2f h, b827`s (%s)' % (QUESTIONS, show(LIKE['q827'])))
L.append('  (6)    C2  THE ENTRIES with the maps rebuilt at the last | %.2f h, b828`s' % ENTRIES)
L.append('  (9)    C3  THE LEDGER LINE [L1], THE THREE DATED LINES, THE REGISTRY ROWS | %.2f h: b828`s, not raised' % LEDGER)
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat`s %.2f h in the sum, printed so (b828`s whole step zero: %.2f h)' % (SPENT, REST_SZ, LIKE['sz828']['h']))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R443)(3)(a), (b), (c)): 3 hours of the clock from the opening row, the root`s wait apart, the waits for the other answers inside it, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 3 hours end at %s with no pause and the root`s wait apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + the editions %.2f + the four checks %.2f + the search %.2f + the gates %.2f + the question %.2f + the entries %.2f '
         '+ the ledger, ERRATA and registry %.2f + the close %.2f = %.2f h against %d h -> %s' % (
             SZ, EDS_EST, CHECK, SEARCH7, GATES, QUESTIONS, ENTRIES, LEDGER, CLOSE, LO, CEIL,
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
         last_gate_begin_h=LAST_GATE_BEGIN, editions_h=EDS_EST, check_h=CHECK, gates_h=GATES, gate_scale=round(GATE_SCALE, 4), questions_h=QUESTIONS,
         entries_h=ENTRIES, search7_h=SEARCH7, ledger_h=LEDGER, sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b833_price.txt', text), ('b833_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
