# -*- coding: utf-8 -*-
"""b834 step zero, (R444)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b833_price.py's form, its rows set to (R444)'s parts, priced as (3)(a) and (b) name: from b833's step rows (three editions by 32
keys, three gates, no question of (6)(e), three entries, closed at hour 1.83 of the clock, 1.73 with the root's wait apart). THE RECORD
CLOSE is priced from b833's rows from its last component-3 row (094d4ed0, row 21) to its last step row (fdb17c16, row 27), so that the
root's question, the close tool, the remote-heads reader, the close scans, the closing page (855a8b98, row 26) and the act root are inside,
less the root's wait (asked 16:59:05Z and answered 17:05:25Z, 380 s, data/b833_closing.txt :7). The like rows are read from the step bank by
their two rows' times and commits, never typed; each figure the seat sets is printed as the seat's, beside the rows it rests on. The papers
are seven in place of three: b833's editions, checks, search, gates and entries scaled by seven thirds (the seat's figure, printed so), its
tools carried whole. The ledger part writes seven dated lines and seven registry rows in place of three: b833's scaled by three halves (the
seat's figure; the tools and the ledger line are not per paper). The rest of step zero is b833's own span from its price row to its
step-zero commit (rows 4 to 5). b833 put no question of (6)(e): b827's one question (rows 15 to 16) priced in its place. The shares of (3)(c)
are the ruling's: step zero whole before component 1, the last gate read of (6) begun by hour 3. Where the table's sum passes 4 hours, the
sum is the ceiling, to 6 hours and no further, and no miss is entered for the difference ((3)(b)). A pause the author asks for stops the
clock ((3)(a)); none stands at this table, and the hours paused are printed 0. No dispatch at this act ((15)): the cap 0. Writes
data/b834_price.txt and data/b834_price.json, each whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b834_price.py dry|write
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
NPAPERS = 7
NKEYS = 42
ROOT_WAIT = dict(b833=380)   # ### data/b833_closing.txt :7: the root's question asked 16:59:05.804Z, answered 17:05:25.654Z, 380 s
PAPER_SCALE = 7.0 / 3.0      # ### the seat's figure: seven papers in place of b833's three
LEDGER_SCALE = 3.0 / 2.0     # ### the seat's figure: seven dated lines and registry rows in place of three, the tools and [L1] not per paper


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


OPEN = rows('b834')[0]
assert OPEN['commit'].startswith('f05f8a94'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    sz833=span('b833', 1, 5),          # b833's step zero, the opening row to its step-zero commit
    rest833=span('b833', 4, 5),        # b833's step zero from its price tool's commit to its step-zero commit
    eds833=span('b833', 5, 9),         # b833's keys and registry tools carried, its three editions, the registry blocks, the editions bank
    chk833=span('b833', 9, 11),        # b833's re-pin reader, builder and plan tool carried and the four checks of its (5)
    srch833=span('b833', 11, 12),      # b833's search of (7) over its three editions
    gtools833=span('b833', 12, 13),    # b833's gate and reference compare tools carried and set
    gates833=span('b833', 13, 16),     # b833's reference compare, its three gates and the seat's read of each
    ent833=span('b833', 16, 17),       # b833's entry tool carried and its three entries, the maps rebuilt at the last
    ledger833=span('b833', 17, 21),    # b833's ERRATA and ledger-lines tools carried, three dated lines and [L1], read back
    rec833=span('b833', 21, 27),       # b833's record close: from its last component-3 row to its last step row, the root, the close tools, the page and the act root inside
    q827=span('b827', 15, 16),         # b827's one question of (6)(e) put and answered (b833 put none)
)
assert LIKE['sz833']['ca'] == 'ced59c1d' and LIKE['sz833']['cb'] == 'f3e4c189', LIKE['sz833']
assert LIKE['rest833']['ca'] == 'f41d2748', LIKE['rest833']
assert LIKE['eds833']['cb'] == 'a1a282ab', LIKE['eds833']
assert LIKE['chk833']['cb'] == 'c96ff3bc', LIKE['chk833']
assert LIKE['srch833']['cb'] == '31bcded5', LIKE['srch833']
assert LIKE['gtools833']['cb'] == 'd2fe49ff', LIKE['gtools833']
assert LIKE['gates833']['cb'] == 'd7f20514', LIKE['gates833']
assert LIKE['ent833']['cb'] == 'efdfa4e9', LIKE['ent833']
assert LIKE['ledger833']['ca'] == 'efdfa4e9' and LIKE['ledger833']['cb'] == '094d4ed0', LIKE['ledger833']
assert LIKE['rec833']['ca'] == '094d4ed0' and LIKE['rec833']['cb'] == 'fdb17c16', LIKE['rec833']
assert LIKE['q827']['cb'] == '25c86cbf', LIKE['q827']
CLOSE = round(LIKE['rec833']['hx'] - ROOT_WAIT['b833'] / 3600.0, 2)
CLOSE_ACT = 'b833'
REST_SZ = round(LIKE['rest833']['hx'], 2)
EDS_EST = round(PAPER_SCALE * LIKE['eds833']['hx'], 2)
CHECK = round(PAPER_SCALE * LIKE['chk833']['hx'], 2)
SEARCH7 = round(PAPER_SCALE * LIKE['srch833']['hx'], 2)
GATES = round(LIKE['gtools833']['hx'] + PAPER_SCALE * LIKE['gates833']['hx'], 2)
QUESTIONS = round(LIKE['q827']['hx'], 2)
ENTRIES = round(PAPER_SCALE * LIKE['ent833']['hx'], 2)
LEDGER = round(LEDGER_SCALE * LIKE['ledger833']['hx'], 2)
DISPATCH_CAP = 0
SZ = round(SPENT + REST_SZ, 2)
LO = round(SZ + EDS_EST + CHECK + SEARCH7 + GATES + QUESTIONS + ENTRIES + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
LAST_GATE_BEGIN = min(LAST_GATE_BY, BEGIN_CLOSE)
L = []
L.append('b834 -- STEP ZERO, (R444)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b834_price.py, committed before its run, from b833`s step rows ((3)(a), (b)); its json data/b834_price.json')
L.append('### written by the same run. An estimate is the seat`s and printed so. No figure of the navigator`s workspace enters this table.')
L.append('### THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it, the root`s wait and the hours paused at' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('sz833', 'b833`s step zero, the opening row to its step-zero commit'),
                ('rest833', 'b833`s step zero from its price tool`s commit to its step-zero commit'),
                ('eds833', 'b833`s keys and registry tools carried to its three editions by 32 keys, the registry blocks and the editions bank'),
                ('chk833', 'b833`s re-pin reader, builder and plan tool carried, the four checks of its (5)'),
                ('srch833', 'b833`s search of (7) over its three editions'),
                ('gtools833', 'b833`s gate and reference compare tools carried and set'),
                ('gates833', 'b833`s reference compare, its three gates and the seat`s read of each, banked'),
                ('ent833', 'b833`s entry tool carried and its three entries, the maps rebuilt at the last'),
                ('ledger833', 'b833`s ERRATA and ledger-lines tools carried, three dated lines and [L1], read back'),
                ('rec833', 'b833`s record close, from its last component-3 row to its last step row, the root`s question, its close tools, the page and the act root inside it'),
                ('q827', 'b827`s question of (6)(e) put and answered (b833 put none)')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): b833`s record close with its root`s wait apart; the root`s question before the closing page at this act ((2)(ep))')
L.append('  b833: %.2f h less its root`s wait of %d s = %.2f h' % (LIKE['rec833']['h'], ROOT_WAIT['b833'], CLOSE))
L.append('  THE RECORD CLOSE: %.2f h, %s`s, THE PRICE' % (CLOSE, CLOSE_ACT))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e): (4), THEN (5), THEN (7), THEN (6), THEN (9); THE SHARES OF (3)(c), THE RULING`S')
L.append('  (4)    C1  THE EDITIONS by the keys tool at %d keys in %d papers, the synthetic rows run first, each composition against part 2`s digest, written beside its source with its REGISTRY block, '
         'the papers` commit pushed and read back | %.2f h: b833`s (%.2f h) scaled by the seat`s seven thirds' % (NKEYS, NPAPERS, EDS_EST, LIKE['eds833']['h']))
L.append('  (5)    C1  THE RE-PIN READER over the seven editions at three tags, THE BUILDER`S CHECK, THE READER`S SCAN with TABLE E and EACH SENTENCE OF THE 34 KEYS SET BESIDE ITS ROW | %.2f h: b833`s (%.2f h) scaled by the seat`s seven thirds' % (CHECK, LIKE['chk833']['h']))
L.append('  (7)    C1  THE SEARCH OF THE SEVEN EDITIONS, one bank | %.2f h: b833`s (%.2f h) scaled by the seat`s seven thirds' % (SEARCH7, LIKE['srch833']['h']))
L.append('  (6)    C2  THE GATE TOOLS AND THE SEVEN GATES in part 2`s order, each read by hand at each sentence its keys wrote and at each place that points to a changed sentence, banked | %.2f h: b833`s tools (%.2f h) whole and its three gates (%.2f h) scaled to seven by the seat`s seven thirds ; '
         'THE LAST GATE READ BEGUN BY HOUR %.2f, %s' % (GATES, LIKE['gtools833']['h'], LIKE['gates833']['h'], LAST_GATE_BEGIN, at(LAST_GATE_BEGIN)))
L.append('  (6)(e) C2  THE ONE QUESTION where an item stands, its wait inside the ceiling | %.2f h, b827`s (%s)' % (QUESTIONS, show(LIKE['q827'])))
L.append('  (6)    C2  THE ENTRIES with the maps rebuilt at the last | %.2f h: b833`s (%.2f h) scaled by the seat`s seven thirds' % (ENTRIES, LIKE['ent833']['h']))
L.append('  (9)    C3  THE LEDGER LINE [L1], THE SEVEN DATED LINES, THE REGISTRY ROWS | %.2f h: b833`s (%.2f h) scaled by the seat`s three halves' % (LEDGER, LIKE['ledger833']['h']))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO %.2f h, b833`s own span from its price row to its step-zero commit (b833`s whole step zero: %.2f h)' % (SPENT, REST_SZ, LIKE['sz833']['h']))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R444)(3)(a), (b), (c)): 4 hours of the clock from the opening row, the root`s wait apart, the waits for the other answers inside it, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 4 hours end at %s with no pause and the root`s wait apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + the editions %.2f + the four checks %.2f + the search %.2f + the gates %.2f + the question %.2f + the entries %.2f '
         '+ the ledger, ERRATA and registry %.2f + the close %.2f = %.2f h against %d h -> %s' % (
             SZ, EDS_EST, CHECK, SEARCH7, GATES, QUESTIONS, ENTRIES, LEDGER, CLOSE, LO, CEIL,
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
         last_gate_begin_h=LAST_GATE_BEGIN, editions_h=EDS_EST, check_h=CHECK, gates_h=GATES, paper_scale=round(PAPER_SCALE, 4),
         ledger_scale=LEDGER_SCALE, questions_h=QUESTIONS, entries_h=ENTRIES, search7_h=SEARCH7, ledger_h=LEDGER, rest_sz_h=REST_SZ,
         sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b834_price.txt', text), ('b834_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
