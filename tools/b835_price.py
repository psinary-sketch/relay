# -*- coding: utf-8 -*-
"""b835 step zero, (R445)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b834_price.py's form, its rows set to (R445)'s parts, priced as (3)(a) and (b) name: from b834's step rows (seven editions by 42
keys, seven gates, one question of (6)(e), seven entries, closed at hour 3.93 of the clock, 2.66 with the root's wait apart). THE RECORD
CLOSE is priced from b834's rows from its last component-3 row (66383ce0, row 31) to its last step row (b168e9f2, row 37), so that the
root's question, the close tools, the close scans, the closing page (afcaa71a, row 35) and the act root are inside, less the root's wait
(asked 20:37:47Z and answered 21:54:09Z, 4583 s, data/b834_closing.txt :67). The like rows are read from the step bank by their two rows'
times and commits, never typed; each figure the seat sets is printed as the seat's, beside the rows it rests on. The papers are six in
place of seven: b834's editions, checks, search, gates and entries scaled by six sevenths (the seat's figure, printed so), its tools carried
whole. The ledger part writes six dated lines and six registry rows in place of seven: b834's scaled by six sevenths (the seat's figure).
The rest of step zero is b834's own span from its price row to its step-zero commit (rows 4 to 5). b834's one question of (6)(e) (rows 21
to 22, the entry tool's carry inside) priced in its place. The shares of (3)(c) are the ruling's: step zero whole before component 1, the
last gate read of (6) begun by hour 2. Where the table's sum passes 3 hours, the sum is the ceiling, to 5 hours and no further, and no
miss is entered for the difference ((3)(b)). A pause the author asks for stops the clock ((3)(a)); none stands at this table, and the
hours paused are printed 0. No dispatch at this act ((15)): the cap 0. Writes data/b835_price.txt and data/b835_price.json, each whole,
once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b835_price.py dry|write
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
NPAPERS = 6
NKEYS = 23
ROOT_WAIT = dict(b834=4583)   # ### data/b834_closing.txt :67: the root's question asked 20:37:47.281Z, answered 21:54:09.933Z, 4583 s
PAPER_SCALE = 6.0 / 7.0      # ### the seat's figure: six papers in place of b834's seven
LEDGER_SCALE = 6.0 / 7.0     # ### the seat's figure: six dated lines and registry rows in place of seven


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


OPEN = rows('b835')[0]
assert OPEN['commit'].startswith('b9dc6e63'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    sz834=span('b834', 1, 5),          # b834's step zero, the opening row to its step-zero commit
    rest834=span('b834', 4, 5),        # b834's step zero from its price tool's commit to its step-zero commit
    eds834=span('b834', 5, 9),         # b834's keys and registry tools carried, its seven editions, the registry blocks, the editions bank
    chk834=span('b834', 9, 11),        # b834's re-pin reader, builder and plan tool carried and the four checks of its (5)
    srch834=span('b834', 11, 12),      # b834's search of (7) over its seven editions
    gtools834=span('b834', 12, 13),    # b834's gate and reference compare tools carried and set
    gates834=span('b834', 13, 20),     # b834's reference compare, its seven gates and the seat's read of each
    q834=span('b834', 21, 22),         # b834's entry tool carried and its one question of (6)(e) put and answered
    ent834=span('b834', 22, 24),       # b834's entries, the maps rebuilt at the last
    ledger834=span('b834', 24, 31),    # b834's ERRATA and ledger-lines tools carried and mended, seven dated lines and [L1], read back
    rec834=span('b834', 31, 37),       # b834's record close: from its last component-3 row to its last step row, the root, the close tools, the page and the act root inside
)
assert LIKE['sz834']['ca'] == 'f05f8a94' and LIKE['sz834']['cb'] == 'e9e2bab4', LIKE['sz834']
assert LIKE['rest834']['ca'] == '157f3387', LIKE['rest834']
assert LIKE['eds834']['cb'] == '26498bcf', LIKE['eds834']
assert LIKE['chk834']['cb'] == '93feea7d', LIKE['chk834']
assert LIKE['srch834']['cb'] == '1f283518', LIKE['srch834']
assert LIKE['gtools834']['cb'] == 'c0ad9b31', LIKE['gtools834']
assert LIKE['gates834']['cb'] == 'af3a0036', LIKE['gates834']
assert LIKE['q834']['ca'] == 'f298d51d' and LIKE['q834']['cb'] == '4ba96d62', LIKE['q834']
assert LIKE['ent834']['cb'] == '15c93292', LIKE['ent834']
assert LIKE['ledger834']['ca'] == '15c93292' and LIKE['ledger834']['cb'] == '66383ce0', LIKE['ledger834']
assert LIKE['rec834']['ca'] == '66383ce0' and LIKE['rec834']['cb'] == 'b168e9f2', LIKE['rec834']
CLOSE = round(LIKE['rec834']['hx'] - ROOT_WAIT['b834'] / 3600.0, 2)
CLOSE_ACT = 'b834'
REST_SZ = round(LIKE['rest834']['hx'], 2)
EDS_EST = round(PAPER_SCALE * LIKE['eds834']['hx'], 2)
CHECK = round(PAPER_SCALE * LIKE['chk834']['hx'], 2)
SEARCH7 = round(PAPER_SCALE * LIKE['srch834']['hx'], 2)
GATES = round(LIKE['gtools834']['hx'] + PAPER_SCALE * LIKE['gates834']['hx'], 2)
QUESTIONS = round(LIKE['q834']['hx'], 2)
ENTRIES = round(PAPER_SCALE * LIKE['ent834']['hx'], 2)
LEDGER = round(LEDGER_SCALE * LIKE['ledger834']['hx'], 2)
DISPATCH_CAP = 0
SZ = round(SPENT + REST_SZ, 2)
LO = round(SZ + EDS_EST + CHECK + SEARCH7 + GATES + QUESTIONS + ENTRIES + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
LAST_GATE_BEGIN = min(LAST_GATE_BY, BEGIN_CLOSE)
L = []
L.append('b835 -- STEP ZERO, (R445)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b835_price.py, committed before its run, from b834`s step rows ((3)(a), (b)); its json data/b835_price.json')
L.append('### written by the same run. An estimate is the seat`s and printed so. No figure of the navigator`s workspace enters this table.')
L.append('### THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it, the root`s wait and the hours paused at' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('sz834', 'b834`s step zero, the opening row to its step-zero commit'),
                ('rest834', 'b834`s step zero from its price tool`s commit to its step-zero commit'),
                ('eds834', 'b834`s keys and registry tools carried to its seven editions by 42 keys, the registry blocks and the editions bank'),
                ('chk834', 'b834`s re-pin reader, builder and plan tool carried, the four checks of its (5)'),
                ('srch834', 'b834`s search of (7) over its seven editions'),
                ('gtools834', 'b834`s gate and reference compare tools carried and set'),
                ('gates834', 'b834`s reference compare, its seven gates and the seat`s read of each, banked'),
                ('q834', 'b834`s entry tool carried and its one question of (6)(e) put and answered'),
                ('ent834', 'b834`s seven entries, the maps rebuilt at the last'),
                ('ledger834', 'b834`s ERRATA and ledger-lines tools carried and mended, seven dated lines and [L1], read back'),
                ('rec834', 'b834`s record close, from its last component-3 row to its last step row, the root`s question, its close tools, the page and the act root inside it')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): b834`s record close with its root`s wait apart; the root`s question before the closing page at this act ((2)(es))')
L.append('  b834: %.2f h less its root`s wait of %d s = %.2f h' % (LIKE['rec834']['h'], ROOT_WAIT['b834'], CLOSE))
L.append('  THE RECORD CLOSE: %.2f h, %s`s, THE PRICE' % (CLOSE, CLOSE_ACT))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e): (4), THEN (5), THEN (7), THEN (6), THEN (9); THE SHARES OF (3)(c), THE RULING`S')
L.append('  (4)    C1  THE EDITIONS by the keys tool at %d keys in %d papers, the synthetic rows run first, each composition against part 2`s digest, written beside its source with its REGISTRY block, '
         'the papers` commit pushed and read back | %.2f h: b834`s (%.2f h) scaled by the seat`s six sevenths' % (NKEYS, NPAPERS, EDS_EST, LIKE['eds834']['h']))
L.append('  (5)    C1  THE RE-PIN READER over the six editions at three tags, THE BUILDER`S CHECK, THE READER`S SCAN with TABLE E and EACH SENTENCE AND CELL OF THE 16 KEYS OF GROUP W SET BESIDE ITS ROW, (ii) AT EVERY KEY | %.2f h: b834`s (%.2f h) scaled by the seat`s six sevenths' % (CHECK, LIKE['chk834']['h']))
L.append('  (7)    C1  THE SEARCH OF THE SIX EDITIONS, one bank | %.2f h: b834`s (%.2f h) scaled by the seat`s six sevenths' % (SEARCH7, LIKE['srch834']['h']))
L.append('  (6)    C2  THE GATE TOOLS AND THE SIX GATES in part 2`s order, each read by hand at each sentence its keys wrote and at each place that points to a changed sentence, banked | %.2f h: b834`s tools (%.2f h) whole and its gates (%.2f h) by six sevenths ; '
         'THE LAST GATE READ BEGUN BY HOUR %.2f, %s' % (GATES, LIKE['gtools834']['h'], LIKE['gates834']['h'], LAST_GATE_BEGIN, at(LAST_GATE_BEGIN)))
L.append('  (6)(e) C2  THE ONE QUESTION where an item stands, its wait inside the ceiling | %.2f h, b834`s (%s)' % (QUESTIONS, show(LIKE['q834'])))
L.append('  (6)    C2  THE ENTRIES with the maps rebuilt at the last | %.2f h: b834`s (%.2f h) scaled by the seat`s six sevenths' % (ENTRIES, LIKE['ent834']['h']))
L.append('  (9)    C3  THE LEDGER LINE [L1], THE SIX DATED LINES, THE REGISTRY ROWS | %.2f h: b834`s (%.2f h) scaled by the seat`s six sevenths' % (LEDGER, LIKE['ledger834']['h']))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO %.2f h, b834`s own span from its price row to its step-zero commit (b834`s whole step zero: %.2f h)' % (SPENT, REST_SZ, LIKE['sz834']['h']))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R445)(3)(a), (b), (c)): 3 hours of the clock from the opening row, the root`s wait apart, the waits for the other answers inside it, a pause at the author`s word outside it')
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
         last_gate_begin_h=LAST_GATE_BEGIN, editions_h=EDS_EST, check_h=CHECK, gates_h=GATES, paper_scale=round(PAPER_SCALE, 4),
         ledger_scale=round(LEDGER_SCALE, 4), questions_h=QUESTIONS, entries_h=ENTRIES, search7_h=SEARCH7, ledger_h=LEDGER, rest_sz_h=REST_SZ,
         sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b835_price.txt', text), ('b835_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
