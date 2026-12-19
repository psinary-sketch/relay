# -*- coding: utf-8 -*-
"""b837 step zero, (R447)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b836_price.py's form, its rows set to (R447)'s parts, priced as (3)(a) names: from the step rows of b836 (twenty editions by 439 keys,
the four checks of (5), the search of (7), twenty gates, twenty entries, closed at hour 4.50 with the root's wait apart) and of b835 (six
editions by 23 keys, closed at hour 2.15). This act holds 17 editions by 76 keys and 17 gates. Each part is priced from b836's like rows,
scaled by seventeen twentieths where the work goes a paper at a time, the seat's figure printed so: THE EDITIONS from b836's rows 6 to 10 at
its whole span (its keys tool carried and twenty editions; the table of (4)(e) and its reader inside the figure, the keys fewer); THE FOUR
CHECKS from b836's rows 10 to 12 by seventeen twentieths; THE SEARCH from b836's rows 12 to 13 by seventeen twentieths; THE GATES from b836's
rows 14 to 35 at its whole span (its gate tools and twenty gates; (3)(a) gives this act more body sentences to read by hand, the monograph
among the seventeen, and the build beside on the same host); THE ONE QUESTION of (6)(e) from b834's rows 21 to 22, as b836 priced it (neither
b836 nor b835 put one); THE ENTRIES from b836's rows 36 to 56 by seventeen twentieths; THE LEDGER PART the larger of b836's rows 56 to 65 (its
ERRATA and ledger tools, twenty dated lines and [L1], pushed and read back) and b835's rows 27 to 32; THE RECORD CLOSE the larger of b836's
rows 66 to 74 less its root's wait (24508 s, data/b836_closing.txt :96) and b835's rows 32 to 38 less its root's wait (654 s,
data/b835_closing.txt :54), the root's question, the close tools, the scans, the page and the act root inside, the build's read of (9) with
it. The rest of step zero is b836's own span from its price row to its step-zero commit (rows 5 to 6). The like rows are read from the step
banks by their two rows' times and commits, never typed. The shares of (3)(c) are the ruling's: step zero whole before component 1, the last
gate read of (6) begun by hour 4. Where the table's sum passes 6 hours, the sum is the ceiling, to 8 hours and no further, and no miss is
entered for the difference ((3)(b)). A pause the author asks for stops the clock ((3)(a)); none stands at this table, and the hours paused are
printed 0. No dispatch at this act ((15)): the cap 0; the one build is that of (3)(g), outside every repository, beside the parts and not a
part of the sum. Writes data/b837_price.txt and data/b837_price.json, each whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b837_price.py dry|write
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
LAST_GATE_BY = 4.0
PAUSED = 0.0
NPAPERS = 17
NKEYS = 76
ROOT_WAIT = dict(b836=24508, b835=654)   # ### data/b836_closing.txt :96 (asked 08:02:04Z, answered 14:50:31Z) ; data/b835_closing.txt :54
PAPER_SCALE = 17.0 / 20.0    # ### the seat's figure: seventeen papers in place of b836's twenty, where the work goes a paper at a time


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


OPEN = rows('b837')[0]
assert OPEN['commit'].startswith('bbcbf0fa'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    rest836=span('b836', 5, 6),        # b836's step zero from its price tool's commit to its step-zero commit
    eds836=span('b836', 6, 10),        # b836's keys and registry tools carried, twenty editions, the registry blocks and the editions bank
    chk836=span('b836', 10, 12),       # b836's re-pin reader, builder and plan tool carried and the four checks of its (5)
    srch836=span('b836', 12, 13),      # b836's search of (7) over its twenty editions
    gates836=span('b836', 14, 35),     # b836's gate and refcompare tools, its twenty gates and the seat's read of each
    q834=span('b834', 21, 22),         # b834's entry tool carried and its one question of (6)(e) put and answered
    ent836=span('b836', 36, 56),       # b836's twenty entries, the maps rebuilt at the last
    ledger836=span('b836', 56, 65),    # b836's ERRATA and ledger-lines tools, twenty dated lines and [L1], pushed and read back
    ledger835=span('b835', 27, 32),    # b835's ERRATA and ledger-lines tools, six dated lines and [L1], read back and pushed
    rec836=span('b836', 66, 74),       # b836's record close: its last component-3 row to its act root
    rec835=span('b835', 32, 38),       # b835's record close: its last component-3 row to its act root
)
assert LIKE['rest836']['ca'] == 'c1364a12' and LIKE['rest836']['cb'] == 'fac3ae30', LIKE['rest836']
assert LIKE['eds836']['ca'] == 'fac3ae30' and LIKE['eds836']['cb'] == '9e0cfe12', LIKE['eds836']
assert LIKE['chk836']['ca'] == '9e0cfe12' and LIKE['chk836']['cb'] == '91441a57', LIKE['chk836']
assert LIKE['srch836']['ca'] == '91441a57' and LIKE['srch836']['cb'] == '7aaf731b', LIKE['srch836']
assert LIKE['gates836']['ca'] == 'e18df8be' and LIKE['gates836']['cb'] == 'b98b247e', LIKE['gates836']
assert LIKE['q834']['ca'] == 'f298d51d' and LIKE['q834']['cb'] == '4ba96d62', LIKE['q834']
assert LIKE['ent836']['ca'] == '3da4347c' and LIKE['ent836']['cb'] == '619799b0', LIKE['ent836']
assert LIKE['ledger836']['ca'] == '619799b0' and LIKE['ledger836']['cb'] == '7bb039e1', LIKE['ledger836']
assert LIKE['ledger835']['ca'] == 'a30a49e7' and LIKE['ledger835']['cb'] == '92d9ce99', LIKE['ledger835']
assert LIKE['rec836']['ca'] == '3f1cf310' and LIKE['rec836']['cb'] == 'ff59eec8', LIKE['rec836']
assert LIKE['rec835']['ca'] == '92d9ce99' and LIKE['rec835']['cb'] == '8a608949', LIKE['rec835']
CL836 = LIKE['rec836']['hx'] - ROOT_WAIT['b836'] / 3600.0
CL835 = LIKE['rec835']['hx'] - ROOT_WAIT['b835'] / 3600.0
CLOSE_ACT = 'b836' if CL836 >= CL835 else 'b835'
CLOSE = round(max(CL836, CL835), 2)
REST_SZ = round(LIKE['rest836']['hx'], 2)
EDS_EST = round(LIKE['eds836']['hx'], 2)
CHECK = round(PAPER_SCALE * LIKE['chk836']['hx'], 2)
SEARCH7 = round(PAPER_SCALE * LIKE['srch836']['hx'], 2)
GATES = round(LIKE['gates836']['hx'], 2)
QUESTIONS = round(LIKE['q834']['hx'], 2)
ENTRIES = round(PAPER_SCALE * LIKE['ent836']['hx'], 2)
LEDGER = round(max(LIKE['ledger836']['hx'], LIKE['ledger835']['hx']), 2)
DISPATCH_CAP = 0
SZ = round(SPENT + REST_SZ, 2)
LO = round(SZ + EDS_EST + CHECK + SEARCH7 + GATES + QUESTIONS + ENTRIES + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
LAST_GATE_BEGIN = min(LAST_GATE_BY, BEGIN_CLOSE)
L = []
L.append('b837 -- STEP ZERO, (R447)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b837_price.py, committed before its run, from the step rows of b836 and of b835 ((3)(a), (b)); its json data/b837_price.json')
L.append('### written by the same run. An estimate is the seat`s and printed so. No figure of the navigator`s workspace enters this table.')
L.append('### THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it, the root`s wait and the hours paused at' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('rest836', 'b836`s step zero from its price tool`s commit to its step-zero commit'),
                ('eds836', 'b836`s keys and registry tools carried to its twenty editions by 439 keys, the registry blocks and the editions bank'),
                ('chk836', 'b836`s re-pin reader, builder and plan tool carried, the four checks of its (5), the sentences and the scan among them'),
                ('srch836', 'b836`s search of (7) over its twenty editions'),
                ('gates836', 'b836`s gate and refcompare tools, its twenty gates and the seat`s read of each, banked'),
                ('q834', 'b834`s entry tool carried and its one question of (6)(e) put and answered'),
                ('ent836', 'b836`s entry tool carried and its twenty entries, the maps rebuilt at the last'),
                ('ledger836', 'b836`s ERRATA and ledger-lines tools carried and mended, twenty dated lines and [L1], pushed and read back'),
                ('ledger835', 'b835`s ERRATA and ledger-lines tools carried and set, six dated lines and [L1], read back and pushed'),
                ('rec836', 'b836`s record close, from its last component-3 row to its act root, the root`s question, its close tools, the page and the act root inside it'),
                ('rec835', 'b835`s record close, from its last component-3 row to its act root, the root`s question, its close tools, the page and the act root inside it')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): the larger of b836`s and b835`s, each with its root`s wait apart; the root`s question before the closing page ((14)); the build`s read of (9) inside it')
L.append('  b836: %.2f h less its root`s wait of %d s = %.2f h ; b835: %.2f h less its root`s wait of %d s = %.2f h' % (
    LIKE['rec836']['h'], ROOT_WAIT['b836'], CL836, LIKE['rec835']['h'], ROOT_WAIT['b835'], CL835))
L.append('  THE RECORD CLOSE: %.2f h, %s`s, THE PRICE' % (CLOSE, CLOSE_ACT))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e): (4), THEN (5), THEN (7), THEN (6), THEN (9); THE SHARES OF (3)(c), THE RULING`S')
L.append('  (4)    C1  THE EDITIONS by the keys tool at %d keys in %d papers, the synthetic rows run first, each composition against part 2`s digest, written beside its source with its REGISTRY block, '
         'the table of (4)(e) by the seat`s reader with its control, the papers` commit pushed and read back | %.2f h: b836`s whole span (%s), the seat`s figure' % (NKEYS, NPAPERS, EDS_EST, show(LIKE['eds836'])))
L.append('  (5)    C1  THE RE-PIN READER over the seventeen editions at v0.63 with its two controls, THE BUILDER`S CHECK with its two, THE READER`S SCAN with TABLE E and THE SENTENCES CHECK of (5)(d) | %.2f h: b836`s (%.2f h) by the seat`s seventeen twentieths' % (CHECK, LIKE['chk836']['h']))
L.append('  (7)    C1  THE SEARCH OF THE SEVENTEEN EDITIONS, one bank, with the navigator`s counts | %.2f h: b836`s (%.2f h) by the seat`s seventeen twentieths' % (SEARCH7, LIKE['srch836']['h']))
L.append('  (6)    C2  THE GATE TOOLS AND THE SEVENTEEN GATES in (6)`s order, each read by hand, banked | %.2f h: b836`s whole span (%s), the seat`s figure for more body sentences ; '
         'THE LAST GATE READ BEGUN BY HOUR %.2f, %s' % (GATES, show(LIKE['gates836']), LAST_GATE_BEGIN, at(LAST_GATE_BEGIN)))
L.append('  (6)(e) C2  THE ONE QUESTION where an item stands, its wait inside the ceiling | %.2f h, b834`s (%s)' % (QUESTIONS, show(LIKE['q834'])))
L.append('  (6)    C2  THE ENTRIES with the maps rebuilt at the last | %.2f h: b836`s (%.2f h) by the seat`s seventeen twentieths' % (ENTRIES, LIKE['ent836']['h']))
L.append('  (9)    C3  THE LEDGER LINES [L1] AND [L2], THE SEVENTEEN DATED LINES, THE REGISTRY ROWS | %.2f h: the larger of b836`s (%.2f h) and b835`s (%.2f h)' % (LEDGER, LIKE['ledger836']['h'], LIKE['ledger835']['h']))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO %.2f h, b836`s own span from its price row to its step-zero commit' % (SPENT, REST_SZ))
L.append('  THE BUILD OF (3)(g): detached, beside the parts, not a part of the sum; the close waits on it to the ceiling and no further')
L.append('')
L.append('## THE CEILING AND THE HOURS ((R447)(3)(a), (b), (c)): 6 hours of the clock from the opening row, the root`s wait apart, the waits for the other answers inside it, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 6 hours end at %s with no pause and the root`s wait apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + the editions %.2f + the four checks %.2f + the search %.2f + the gates %.2f + the question %.2f + the entries %.2f '
         '+ the ledger, ERRATA and registry %.2f + the close %.2f = %.2f h against %d h -> %s' % (
             SZ, EDS_EST, CHECK, SEARCH7, GATES, QUESTIONS, ENTRIES, LEDGER, CLOSE, LO, CEIL,
             'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 8 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, to %s' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and the root`s wait apart; a pause moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE SHARES ((3)(c)): STEP ZERO WHOLE BEFORE COMPONENT 1 ; THE LAST GATE READ BEGUN BY HOUR %.2f, %s (the ruling`s hour 4 or the close`s hour %.2f, whichever is sooner); '
         'a paper whose gate read has not begun by that hour is carried to the next act by one line of the closing, its edition written and unaltered, its predecessor standing inside' % (
             LAST_GATE_BEGIN, at(LAST_GATE_BEGIN), BEGIN_CLOSE))
L.append('')
L.append('## THE DISPATCH CAP ((15)): %d, no kernel built and no dispatch sent; the one build that of (3)(g), outside every repository' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (%s`s, the root`s wait apart), BEGUN BY HOUR %.2f ; '
         'THE LAST GATE BEGUN BY HOUR %.2f ; THE SUM %.2f h AGAINST 6 h ; THE CEILING %.2f h ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (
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
    for name, body in (('b837_price.txt', text), ('b837_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
