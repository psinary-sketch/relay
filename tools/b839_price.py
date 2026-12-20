# -*- coding: utf-8 -*-
"""b839 step zero, (R449)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b837_price.py's form, its rows set to (R449)'s parts, priced from the step rows of b837 as (3)(a) names (seventeen editions by 76 keys,
the four checks of (5), the search of (7), seventeen gates, seventeen entries with the one question of (6)(e), closed at hour 5.57 with a
build beside). This act holds 17 editions by 266 keys, 248 of them writing prose, a cell or a heading read by (5)(d) and the gates by hand
(about four times what b837 read so, (3)(a)), and no build beside. Each part is priced from b837's like rows, the seat's scale printed where
it scales: THE SOURCES of (4)(e) from b837's rows 58 to 61 (its ERRATA and ledger-lines tools carried, lines appended to a file of the papers,
pushed and read back at the remote: the like of a section appended to BIBLIOGRAPHY.md and read back), the seat's figure; THE EDITIONS from
b837's rows 5 to 11 by the seat's scale of 2 (the keys tool carried and seventeen editions, the synthetic rows across lines run first, the
keys three and a half times as many but applied by the tool); THE FOUR CHECKS from b837's rows 11 to 13 at their span and its row 13 to 14
(the sentences of (5)(d) over its 58 keys of group Y) scaled by 248 to 58; THE SEARCH from b837's rows 14 to 15 at its span; THE GATES from
b837's rows 16 to 35 by the seat's scale of 2 (more sentences a gate reads by hand); THE ENTRIES WITH THE QUESTION from b837's rows 35 to 57 at
its span (the question of (6)(e) and its mends inside); THE LEDGER PART from b837's rows 57 to 61 by the seat's 4 to 3 ([L3] beside [L1] and
[L2], and the registry rows); THE RECORD CLOSE from b837's rows 61 to 69 less its root's wait (79 s, 22:02:08Z to 22:03:27Z). THE READ OF THE
AXIOMS of (3)(g) at step zero is the seat's figure: the call to its stop of 900 s and the bank, 0.30 h, and the wait for 5,500 MB free to its
30 minutes, 0.50 h, both inside the sum. The rest of step zero is b837's own span from its price tool's row to its step-zero commit (rows 4 to
5). The like rows are read from the step banks by their two rows' times and commits, never typed. The shares of (3)(c) are the ruling's:
step zero whole before component 1, the last gate read of (6) begun by hour 6. Where the table's sum passes 8 hours, the sum is the ceiling,
to 10 hours and no further, and no miss is entered for the difference ((3)(b)). A pause the author asks for stops the clock ((3)(a)); none
stands at this table, and the hours paused are printed 0. No dispatch and no module built at this act ((15)): the cap 0. Writes
data/b839_price.txt and data/b839_price.json, each whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b839_price.py dry|write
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
LAST_GATE_BY = 6.0
PAUSED = 0.0
NPAPERS = 17
NKEYS = 266
NPROSE = 248
ROOT_WAIT_837 = 79          # ### b837's root: asked 22:02:08Z, answered 22:03:27Z (data/b837_steps.json row 62)
KEY_SCALE = 2.0             # ### the seat's figure for the editions: 266 keys in place of 76, applied by the tool
SENT_SCALE = 248.0 / 58.0   # ### the sentences of (5)(d): 248 keys of group Z in place of b837's 58 of group Y
GATE_SCALE = 2.0            # ### the seat's figure for the gates: more sentences read by hand at each
LEDGER_SCALE = 4.0 / 3.0    # ### the seat's figure: [L1], [L2] and [L3] in place of [L1] and [L2]
AXIOMS_CALL = 0.30          # ### the seat's figure: the read of (3)(g) to its stop of 900 s, and its bank
AXIOMS_WAIT = 0.50          # ### the wait for 5,500 MB free, to the 30 minutes of (3)(g), counted inside


def rows(act):
    return json.load(io.open(os.path.join(D, '%s_steps.json' % act), encoding='utf-8'))['rows']


def t(s):
    return DT.datetime.strptime(s[:19], '%Y-%m-%dT%H:%M:%S')


def span(act, a, b):
    r = rows(act)
    x, y = r[a - 1], r[b - 1]
    h = (t(y['at']) - t(x['at'])).total_seconds() / 3600.0
    return dict(act=act, a=a, b=b, at_a=x['at'][11:19], at_b=y['at'][11:19], ca=x['commit'][:8], cb=y['commit'][:8], h=round(h, 2), hx=h)


def show(s):
    return '%s rows %d to %d, %s to %s, %.2f h (%s to %s)' % (s['act'], s['a'], s['b'], s['at_a'], s['at_b'], s['h'], s['ca'], s['cb'])


def at(h):
    return (T0 + DT.timedelta(hours=h)).isoformat() + 'Z'


OPEN = rows('b839')[0]
assert OPEN['commit'].startswith('0eeafa76'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    rest837=span('b837', 4, 5),       # b837's step zero from its price tool's commit to its step-zero commit
    src837=span('b837', 58, 61),      # b837's ERRATA and ledger-lines tools carried, lines appended to the papers, pushed and read back
    eds837=span('b837', 5, 11),       # b837's keys and registry tools carried, seventeen editions, the registry blocks and the banks
    chk837=span('b837', 11, 13),      # b837's re-pin reader, builder and plan tool carried and the checks of its (5)(a) to (c)
    sent837=span('b837', 13, 14),     # b837's check of (5)(d) over its 58 keys of group Y
    srch837=span('b837', 14, 15),     # b837's search of (7)
    gates837=span('b837', 16, 35),    # b837's gate and reference compare tools, its seventeen gates and the seat's read of each
    ent837=span('b837', 35, 57),      # b837's entry tool, its seventeen entries, the question of (6)(e) and its mends, the maps
    ledger837=span('b837', 57, 61),   # b837's ERRATA and ledger-lines tools, seventeen dated lines and [L1], [L2], pushed and read back
    rec837=span('b837', 61, 69),      # b837's record close: its last component-3 row to its act root
)
assert LIKE['rest837']['ca'] == '5e12ca50' and LIKE['rest837']['cb'] == 'e62c6eee', LIKE['rest837']
assert LIKE['src837']['ca'] == '68135f0d' and LIKE['src837']['cb'] == 'c013cce2', LIKE['src837']
assert LIKE['eds837']['ca'] == 'e62c6eee' and LIKE['eds837']['cb'] == '65f3eeaf', LIKE['eds837']
assert LIKE['chk837']['ca'] == '65f3eeaf' and LIKE['chk837']['cb'] == '86cf9ea0', LIKE['chk837']
assert LIKE['sent837']['ca'] == '86cf9ea0' and LIKE['sent837']['cb'] == '11d7ce85', LIKE['sent837']
assert LIKE['srch837']['ca'] == '11d7ce85' and LIKE['srch837']['cb'] == '25d95444', LIKE['srch837']
assert LIKE['gates837']['ca'] == 'f1ab2f8e' and LIKE['gates837']['cb'] == '2e9e7bd0', LIKE['gates837']
assert LIKE['ent837']['ca'] == '2e9e7bd0' and LIKE['ent837']['cb'] == 'c23af3a1', LIKE['ent837']
assert LIKE['ledger837']['ca'] == 'c23af3a1' and LIKE['ledger837']['cb'] == 'c013cce2', LIKE['ledger837']
assert LIKE['rec837']['ca'] == 'c013cce2' and LIKE['rec837']['cb'] == '644bc959', LIKE['rec837']
CLOSE = round(LIKE['rec837']['hx'] - ROOT_WAIT_837 / 3600.0, 2)
REST_SZ = round(LIKE['rest837']['hx'], 2)
AXIOMS = round(AXIOMS_CALL + AXIOMS_WAIT, 2)
SOURCES = round(LIKE['src837']['hx'], 2)
EDS_EST = round(KEY_SCALE * LIKE['eds837']['hx'], 2)
CHECK = round(LIKE['chk837']['hx'] + SENT_SCALE * LIKE['sent837']['hx'], 2)
SEARCH7 = round(LIKE['srch837']['hx'], 2)
GATES = round(GATE_SCALE * LIKE['gates837']['hx'], 2)
ENTRIES = round(LIKE['ent837']['hx'], 2)
LEDGER = round(LEDGER_SCALE * LIKE['ledger837']['hx'], 2)
DISPATCH_CAP = 0
SZ = round(SPENT + REST_SZ + AXIOMS, 2)
BEFORE_GATES = round(SZ + SOURCES + EDS_EST + CHECK + SEARCH7, 2)
LAST_GATE_AT = round(BEFORE_GATES + GATES * (NPAPERS - 1) / NPAPERS, 2)
LO = round(SZ + SOURCES + EDS_EST + CHECK + SEARCH7 + GATES + ENTRIES + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
LAST_GATE_BEGIN = min(LAST_GATE_BY, BEGIN_CLOSE)
L = []
L.append('b839 -- STEP ZERO, (R449)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b839_price.py, committed before its run, from the step rows of b837 ((3)(a), (b)); its json data/b839_price.json')
L.append('### written by the same run. An estimate is the seat`s and printed so. No figure of the navigator`s workspace enters this table.')
L.append('### THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it, the root`s wait and the hours paused at' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('rest837', 'b837`s step zero from its price tool`s commit to its step-zero commit'),
                ('src837', 'b837`s ERRATA and ledger-lines tools carried, its lines appended to the papers, pushed and read back (the like of the section of (4)(e))'),
                ('eds837', 'b837`s keys and registry tools carried to its seventeen editions by 76 keys, the registry blocks and the banks'),
                ('chk837', 'b837`s re-pin reader, builder and plan tool carried and the checks of its (5)(a) to (c)'),
                ('sent837', 'b837`s check of (5)(d) over its 58 keys of group Y'),
                ('srch837', 'b837`s search of (7)'),
                ('gates837', 'b837`s gate and reference compare tools, its seventeen gates and the seat`s read of each, banked'),
                ('ent837', 'b837`s entry tool, its seventeen entries, the question of (6)(e) put and answered and its mends, the maps rebuilt at the last'),
                ('ledger837', 'b837`s ERRATA and ledger-lines tools, seventeen dated lines and [L1], [L2], pushed and read back'),
                ('rec837', 'b837`s record close, from its last component-3 row to its act root, the root`s question, its close tools, the page and the act root inside it')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): b837`s, with its root`s wait apart; the root`s question before the closing page ((14))')
L.append('  b837: %.2f h less its root`s wait of %d s = %.2f h, THE PRICE' % (LIKE['rec837']['h'], ROOT_WAIT_837, CLOSE))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e): (4), THEN (5), THEN (7), THEN (6), THEN (9); WITHIN (4) THE SOURCES BEFORE THE EDITIONS; THE SHARES OF (3)(c), THE RULING`S')
L.append('  (3)(g) SZ  THE READ OF THE AXIOMS at step zero, alone, one attempt: the call to its stop of 900 s and its bank %.2f h, the wait for 5,500 MB free to 30 minutes %.2f h | %.2f h, the seat`s figure' % (AXIOMS_CALL, AXIOMS_WAIT, AXIOMS))
L.append('  (4)(e) C1  THE SOURCES SR-38 TO SR-46: each file found by size and digest, the section of BIBLIOGRAPHY.md appended, pushed and read back at the remote, banked | %.2f h: %s, the seat`s figure' % (SOURCES, show(LIKE['src837'])))
L.append('  (4)    C1  THE EDITIONS by the keys tool at %d keys in %d papers, the synthetic rows across lines run first, each composition against part 2`s digest, written beside its source with its REGISTRY block, '
         'the papers` commit pushed and read back | %.2f h: b837`s (%.2f h) by the seat`s %.1f' % (NKEYS, NPAPERS, EDS_EST, LIKE['eds837']['h'], KEY_SCALE))
L.append('  (5)    C1  THE RE-PIN READER, THE BUILDER`S CHECK, THE READER`S SCAN with TABLE E, and THE SENTENCES CHECK of (5)(d) over the %d keys of group Z | %.2f h: b837`s checks (%.2f h) and its sentences (%.2f h) by 248 to 58' % (NPROSE, CHECK, LIKE['chk837']['h'], LIKE['sent837']['h']))
L.append('  (7)    C1  THE SEARCH OF THE TWENTY, one bank, with the navigator`s needles | %.2f h: b837`s' % SEARCH7)
L.append('  (6)    C2  THE GATE TOOLS AND THE SEVENTEEN GATES in part 2`s order, each read by hand, banked | %.2f h: b837`s (%.2f h) by the seat`s %.1f ; '
         'THE LAST GATE READ BEGUN, AS PRICED, AT HOUR %.2f ; THE RULING`S HOUR %.2f, %s' % (GATES, LIKE['gates837']['h'], GATE_SCALE, LAST_GATE_AT, LAST_GATE_BEGIN, at(LAST_GATE_BEGIN)))
L.append('  (6)    C2  THE ENTRIES, THE ONE QUESTION OF (6)(e) WHERE AN ITEM STANDS (its wait inside the ceiling), THE MAPS REBUILT AT THE LAST | %.2f h: b837`s' % ENTRIES)
L.append('  (9)    C3  THE LEDGER LINES [L1], [L2] AND [L3], THE SEVENTEEN DATED LINES OF ERRATA, THE REGISTRY ROWS | %.2f h: b837`s (%.2f h) by the seat`s 4 to 3' % (LEDGER, LIKE['ledger837']['h']))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO %.2f h, b837`s own span from its price row to its step-zero commit ; THE READ OF (3)(g) %.2f h' % (SPENT, REST_SZ, AXIOMS))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R449)(3)(a), (b), (c)): 8 hours of the clock from the opening row, the root`s wait apart, the waits for the other answers inside it, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 8 hours end at %s with no pause and the root`s wait apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + the sources %.2f + the editions %.2f + the four checks %.2f + the search %.2f + the gates %.2f + the entries and the question %.2f '
         '+ the ledger, ERRATA and registry %.2f + the close %.2f = %.2f h against %d h -> %s' % (
             SZ, SOURCES, EDS_EST, CHECK, SEARCH7, GATES, ENTRIES, LEDGER, CLOSE, LO, CEIL,
             'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 10 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, to %s' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and the root`s wait apart; a pause moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE SHARES ((3)(c)): STEP ZERO WHOLE BEFORE COMPONENT 1 ; THE LAST GATE READ BEGUN BY HOUR %.2f, %s (the ruling`s hour 6 or the close`s hour %.2f, whichever is sooner); '
         'a paper whose gate read has not begun by that hour is carried to the next act by one line of the closing, its edition written and unaltered, its predecessor standing inside' % (
             LAST_GATE_BEGIN, at(LAST_GATE_BEGIN), BEGIN_CLOSE))
L.append('    THE PRICE`S OWN HOUR FOR THE LAST GATE READ: %.2f, %s -- %s' % (LAST_GATE_AT, at(LAST_GATE_AT), 'BEFORE THE RULING`S HOUR' if LAST_GATE_AT <= LAST_GATE_BEGIN else 'AFTER THE RULING`S HOUR: A PAPER MAY BE CARRIED BY THE DEFAULT'))
L.append('')
L.append('## THE DISPATCH CAP ((15)): %d, no module built and no dispatch sent; the one call of a toolchain the read of (3)(g), outside every repository' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (b837`s, the root`s wait apart), BEGUN BY HOUR %.2f ; '
         'THE LAST GATE BEGUN BY HOUR %.2f (PRICED AT %.2f) ; THE SUM %.2f h AGAINST 8 h ; THE CEILING %.2f h ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (
             SPENT, CLOSE, BEGIN_CLOSE, LAST_GATE_BEGIN, LAST_GATE_AT, LO, CEIL_TAKEN))
text = NL.join(L) + NL
for v in LIKE.values():
    v.pop('hx')
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         close_record=dict(price=CLOSE, act='b837', root_wait_s=ROOT_WAIT_837), begin_close_h=BEGIN_CLOSE,
         last_gate_begin_h=LAST_GATE_BEGIN, last_gate_priced_h=LAST_GATE_AT, axioms_h=AXIOMS, sources_h=SOURCES, editions_h=EDS_EST,
         check_h=CHECK, gates_h=GATES, entries_h=ENTRIES, search7_h=SEARCH7, ledger_h=LEDGER, rest_sz_h=REST_SZ,
         scales=dict(keys=KEY_SCALE, sentences=round(SENT_SCALE, 4), gates=GATE_SCALE, ledger=round(LEDGER_SCALE, 4)),
         sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b839_price.txt', text), ('b839_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
