# -*- coding: utf-8 -*-
"""b836 step zero, (R446)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b835_price.py's form, its rows set to (R446)'s parts, priced as (3)(a) and (b) name: from the step rows of b814 (the last papers act of
twenty papers with a re-pin: twenty editions by 464 keys, twenty gates, twenty entries, closed at hour 4.19 of 8) and of b835 (six editions by
23 keys, the four checks of (5) with the sentences and the reader's scan, the search of (7), closed at hour 2.15 with the root's wait apart).
Each part is priced from the act whose rows hold the like work for twenty papers where one does, and otherwise from b835's scaled by twenty
sixths, the seat's figure printed so: THE EDITIONS from b814's rows 5 to 10 (its keys tool carried and mended, nineteen editions, the registry
blocks and the editions bank); THE FOUR CHECKS from b835's rows 9 to 12 by twenty sixths (b814's re-pin and builder, rows 10 to 12, read no
sentences and ran no scan); THE SEARCH from b835's rows 12 to 13 by twenty sixths (b814 ran none); THE GATES from b814's rows 12 to 37 (its gate
tools and twenty gates, an author's word and an edition written again inside them); THE ONE QUESTION of (6)(e) from b834's rows 21 to 22, as
b835 priced it; THE ENTRIES from b814's rows 37 to 58 (its entry tool and twenty entries); THE LEDGER PART the larger of b814's rows 59 to 63
(twenty dated lines and [L1]) and b835's rows 27 to 32; THE RECORD CLOSE the larger of b835's rows 32 to 38 less its root's wait (654 s,
data/b835_closing.txt :54) and b814's rows 63 to 70 less its root's wait (190 s, data/b814_closing.txt :78), so that the root's question, the
close tools, the scans, the closing page and the act root are inside. The rest of step zero is b835's own span from its price row to its
step-zero commit (rows 4 to 5). The like rows are read from the step banks by their two rows' times and commits, never typed. The shares of
(3)(c) are the ruling's: step zero whole before component 1, the last gate read of (6) begun by hour 5. Where the table's sum passes 8 hours,
the sum is the ceiling, to 10 hours and no further, and no miss is entered for the difference ((3)(b)). A pause the author asks for stops the
clock ((3)(a)); none stands at this table, and the hours paused are printed 0. No dispatch at this act ((15)): the cap 0. Writes
data/b836_price.txt and data/b836_price.json, each whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b836_price.py dry|write
"""
import datetime as DT
import io
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
NL = '\n'
CEIL = 8.0
CEIL_MAX = 10.0
LAST_GATE_BY = 5.0
PAUSED = 0.0
NPAPERS = 20
NKEYS = 439
ROOT_WAIT = dict(b835=654, b814=190)   # ### data/b835_closing.txt :54 (asked 01:08:13Z, answered 01:19:08Z) ; data/b814_closing.txt :78 (18:51:11Z to 18:54:20Z)
PAPER_SCALE = 20.0 / 6.0     # ### the seat's figure: twenty papers in place of b835's six, where b814's rows hold no like work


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


OPEN = rows('b836')[0]
assert OPEN['commit'].startswith('fcee800e'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    rest835=span('b835', 4, 5),        # b835's step zero from its price tool's commit to its step-zero commit
    eds814=span('b814', 5, 10),        # b814's keys and registry tools carried and mended, nineteen editions, the registry blocks, the editions bank
    chk835=span('b835', 9, 12),        # b835's re-pin reader, builder and plan tool carried and mended and the four checks of its (5)
    chk814=span('b814', 10, 12),       # b814's re-pin reader and builder carried and run (no sentences, no scan), beside
    srch835=span('b835', 12, 13),      # b835's search of (7) over its six editions
    gates814=span('b814', 12, 37),     # b814's gate and refcompare tools, its twenty gates and the seat's read of each
    q834=span('b834', 21, 22),         # b834's entry tool carried and its one question of (6)(e) put and answered
    ent814=span('b814', 37, 58),       # b814's entry tool carried and its twenty entries
    ledger814=span('b814', 59, 63),    # b814's ERRATA and ledger-lines tools, twenty dated lines and [L1], read back
    ledger835=span('b835', 27, 32),    # b835's ERRATA and ledger-lines tools, six dated lines and [L1], read back and pushed
    rec835=span('b835', 32, 38),       # b835's record close: its last component-3 row to its act root
    rec814=span('b814', 63, 70),       # b814's close: its last ledger bank to its closing page, the root and the act root inside
)
assert LIKE['rest835']['ca'] == '2c97feab' and LIKE['rest835']['cb'] == '30f4a1c9', LIKE['rest835']
assert LIKE['eds814']['ca'] == '68197708' and LIKE['eds814']['cb'] == '5faed420', LIKE['eds814']
assert LIKE['chk835']['ca'] == '0a309db3' and LIKE['chk835']['cb'] == 'f80ebd3c', LIKE['chk835']
assert LIKE['chk814']['cb'] == '5e7ef24c', LIKE['chk814']
assert LIKE['srch835']['cb'] == 'f84739c0', LIKE['srch835']
assert LIKE['gates814']['ca'] == '5e7ef24c' and LIKE['gates814']['cb'] == '09a17f11', LIKE['gates814']
assert LIKE['q834']['ca'] == 'f298d51d' and LIKE['q834']['cb'] == '4ba96d62', LIKE['q834']
assert LIKE['ent814']['ca'] == '09a17f11' and LIKE['ent814']['cb'] == 'a5eb9610', LIKE['ent814']
assert LIKE['ledger814']['ca'] == '649509ad' and LIKE['ledger814']['cb'] == '7ea8cb47', LIKE['ledger814']
assert LIKE['ledger835']['ca'] == 'a30a49e7' and LIKE['ledger835']['cb'] == '92d9ce99', LIKE['ledger835']
assert LIKE['rec835']['ca'] == '92d9ce99' and LIKE['rec835']['cb'] == '8a608949', LIKE['rec835']
assert LIKE['rec814']['ca'] == '7ea8cb47' and LIKE['rec814']['cb'] == '17150d0c', LIKE['rec814']
CL835 = LIKE['rec835']['hx'] - ROOT_WAIT['b835'] / 3600.0
CL814 = LIKE['rec814']['hx'] - ROOT_WAIT['b814'] / 3600.0
CLOSE_ACT = 'b835' if CL835 >= CL814 else 'b814'
CLOSE = round(max(CL835, CL814), 2)
REST_SZ = round(LIKE['rest835']['hx'], 2)
EDS_EST = round(LIKE['eds814']['hx'], 2)
CHECK = round(PAPER_SCALE * LIKE['chk835']['hx'], 2)
SEARCH7 = round(PAPER_SCALE * LIKE['srch835']['hx'], 2)
GATES = round(LIKE['gates814']['hx'], 2)
QUESTIONS = round(LIKE['q834']['hx'], 2)
ENTRIES = round(LIKE['ent814']['hx'], 2)
LEDGER = round(max(LIKE['ledger814']['hx'], LIKE['ledger835']['hx']), 2)
DISPATCH_CAP = 0
SZ = round(SPENT + REST_SZ, 2)
LO = round(SZ + EDS_EST + CHECK + SEARCH7 + GATES + QUESTIONS + ENTRIES + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
LAST_GATE_BEGIN = min(LAST_GATE_BY, BEGIN_CLOSE)
L = []
L.append('b836 -- STEP ZERO, (R446)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b836_price.py, committed before its run, from the step rows of b814 and of b835 ((3)(a), (b)); its json data/b836_price.json')
L.append('### written by the same run. An estimate is the seat`s and printed so. No figure of the navigator`s workspace enters this table.')
L.append('### THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it, the root`s wait and the hours paused at' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('rest835', 'b835`s step zero from its price tool`s commit to its step-zero commit'),
                ('eds814', 'b814`s keys and registry tools carried and mended to its nineteen editions by 464 keys, the registry blocks and the editions bank'),
                ('chk835', 'b835`s re-pin reader, builder and plan tool carried and mended, the four checks of its (5), the sentences and the scan among them'),
                ('chk814', 'b814`s re-pin reader and builder carried and run over its nineteen editions (no sentences, no scan), beside'),
                ('srch835', 'b835`s search of (7) over its six editions'),
                ('gates814', 'b814`s gate and refcompare tools, its twenty gates and the seat`s read of each, banked'),
                ('q834', 'b834`s entry tool carried and its one question of (6)(e) put and answered'),
                ('ent814', 'b814`s entry tool carried and its twenty entries, the maps rebuilt at the last'),
                ('ledger814', 'b814`s ERRATA and ledger-lines tools, twenty dated lines and [L1], read back'),
                ('ledger835', 'b835`s ERRATA and ledger-lines tools carried and set, six dated lines and [L1], read back and pushed'),
                ('rec835', 'b835`s record close, from its last component-3 row to its act root, the root`s question, its close tools, the page and the act root inside it'),
                ('rec814', 'b814`s close, from its last ledger bank to its closing page, the root`s question and the act root inside it')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): the larger of b835`s and b814`s, each with its root`s wait apart; the root`s question before the closing page at this act ((2)(ev))')
L.append('  b835: %.2f h less its root`s wait of %d s = %.2f h ; b814: %.2f h less its root`s wait of %d s = %.2f h' % (
    LIKE['rec835']['h'], ROOT_WAIT['b835'], CL835, LIKE['rec814']['h'], ROOT_WAIT['b814'], CL814))
L.append('  THE RECORD CLOSE: %.2f h, %s`s, THE PRICE' % (CLOSE, CLOSE_ACT))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e): (4), THEN (5), THEN (7), THEN (6), THEN (9); THE SHARES OF (3)(c), THE RULING`S')
L.append('  (4)    C1  THE EDITIONS by the keys tool at %d keys in %d papers, the synthetic rows run first, each composition against part 2`s digest, written beside its source with its REGISTRY block, '
         'the papers` commit pushed and read back | %.2f h: b814`s (%s)' % (NKEYS, NPAPERS, EDS_EST, show(LIKE['eds814'])))
L.append('  (5)    C1  THE RE-PIN READER over the twenty editions at v0.63 with its two controls, THE BUILDER`S CHECK with its two, THE READER`S SCAN with TABLE E and EACH CELL AND SENTENCE OF THE 22 KEYS OF GROUP X SET BESIDE ITS ROW AND THE KERNEL | %.2f h: b835`s (%.2f h) by the seat`s twenty sixths (b814`s re-pin and builder alone, %.2f h, beside)' % (CHECK, LIKE['chk835']['h'], LIKE['chk814']['h']))
L.append('  (7)    C1  THE SEARCH OF THE TWENTY EDITIONS, one bank | %.2f h: b835`s (%.2f h) by the seat`s twenty sixths' % (SEARCH7, LIKE['srch835']['h']))
L.append('  (6)    C2  THE GATE TOOLS AND THE TWENTY GATES in (6)`s order, each read by hand at each cell, sentence and entry its keys of groups X and S wrote, at each place that points to a changed sentence and at each line naming another tag, banked | %.2f h: b814`s (%s) ; '
         'THE LAST GATE READ BEGUN BY HOUR %.2f, %s' % (GATES, show(LIKE['gates814']), LAST_GATE_BEGIN, at(LAST_GATE_BEGIN)))
L.append('  (6)(e) C2  THE ONE QUESTION where an item stands, its wait inside the ceiling | %.2f h, b834`s (%s)' % (QUESTIONS, show(LIKE['q834'])))
L.append('  (6)    C2  THE ENTRIES with the maps rebuilt at the last | %.2f h: b814`s (%s)' % (ENTRIES, show(LIKE['ent814'])))
L.append('  (9)    C3  THE LEDGER LINE [L1], THE TWENTY DATED LINES, THE REGISTRY ROWS | %.2f h: the larger of b814`s (%.2f h) and b835`s (%.2f h)' % (LEDGER, LIKE['ledger814']['h'], LIKE['ledger835']['h']))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO %.2f h, b835`s own span from its price row to its step-zero commit' % (SPENT, REST_SZ))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R446)(3)(a), (b), (c)): 8 hours of the clock from the opening row, the root`s wait apart, the waits for the other answers inside it, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 8 hours end at %s with no pause and the root`s wait apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + the editions %.2f + the four checks %.2f + the search %.2f + the gates %.2f + the question %.2f + the entries %.2f '
         '+ the ledger, ERRATA and registry %.2f + the close %.2f = %.2f h against %d h -> %s' % (
             SZ, EDS_EST, CHECK, SEARCH7, GATES, QUESTIONS, ENTRIES, LEDGER, CLOSE, LO, CEIL,
             'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 10 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, to %s' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and the root`s wait apart; a pause moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE SHARES ((3)(c)): STEP ZERO WHOLE BEFORE COMPONENT 1 ; THE LAST GATE READ BEGUN BY HOUR %.2f, %s (the ruling`s hour 5 or the close`s hour %.2f, whichever is sooner); '
         'a paper whose gate read has not begun by that hour is carried to the next act by one line of the closing, its edition written and unaltered, its predecessor standing inside' % (
             LAST_GATE_BEGIN, at(LAST_GATE_BEGIN), BEGIN_CLOSE))
L.append('')
L.append('## THE DISPATCH CAP ((15)): %d, nothing built and no dispatch sent' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (%s`s, the root`s wait apart), BEGUN BY HOUR %.2f ; '
         'THE LAST GATE BEGUN BY HOUR %.2f ; THE SUM %.2f h AGAINST 8 h ; THE CEILING %.2f h ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (
             SPENT, CLOSE, CLOSE_ACT, BEGIN_CLOSE, LAST_GATE_BEGIN, LO, CEIL_TAKEN))
text = NL.join(L) + NL
for v in LIKE.values():
    v.pop('hx')
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         close_record=dict(price=CLOSE, act=CLOSE_ACT, root_waits_s=ROOT_WAIT), begin_close_h=BEGIN_CLOSE,
         last_gate_begin_h=LAST_GATE_BEGIN, editions_h=EDS_EST, check_h=CHECK, gates_h=GATES, paper_scale=round(PAPER_SCALE, 4),
         questions_h=QUESTIONS, entries_h=ENTRIES, search7_h=SEARCH7, ledger_h=LEDGER, rest_sz_h=REST_SZ,
         sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b836_price.txt', text), ('b836_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
