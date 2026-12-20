# -*- coding: utf-8 -*-
"""b842 step zero, (R452)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b840_price.py's form, its rows set to (R452)'s parts, priced from the step rows of b839 and b840 as (3)(a) names (b839: seventeen
editions by 266 keys, the four checks of (5), the search of (7), seventeen gates, seventeen entries with the one question of (6)(e) and its
wait inside, a close begun at hour 8.53; b840: seven editions by 26 keys, its three tools of (2)(ff) set at step zero, its ledger part of
(9)(b), its record close), and from b837's rows for the statements printed whole of (4)(f), which neither b839 nor b840 made. This act holds
20 editions by 260 keys, 239 of them of group B writing prose, a cell or a section, its check of (5)(d) reading each of the 239 in five parts.
Each part is priced from its like rows, the seat's scale printed where it scales, the like rows read from the step banks by their two rows'
times and commits, never typed: THE THREE TOOLS of (2)(fl) set and run dry from b840's rows 5 to 7 (set and mended); THE REST OF STEP ZERO
from b840's rows 7 to 8 (the price table, the list of (3)(d), the ferry scan, the intake, the readfirst); THE DATED LINE of (4)(e) from
b839's rows 7 to 10 (its sources tool and nine rows of block [S]) by the seat's 0.4 (one dated line); THE EDITIONS from b839's rows 10 to 16
by 20 to 17 (the keys and registry tools carried, 260 keys in place of 266); THE STATEMENTS of (4)(f) from b837's rows 6 to 8 (its reader set
and its place control) at its span; THE FOUR CHECKS from b839's rows 16 to 19 by the seat's 1.2 (239 keys in five parts in place of 248);
THE SEARCH from b839's rows 19 to 20 at its span; THE GATES from b839's row 20 to 21 (the gate tools set) and its rows 21 to 38 by 20 to 17;
THE ENTRIES from b839's row 38 to 39 (the entry tool) and its rows 39 to 53 by 20 to 14, the wait of (6)(e) apart; THE LEDGER PART of (9)
from b840's rows 25 to 27 (its registry tool, [L1], seven dated lines and seven registry blocks) by 20 to 7; THE RECORD CLOSE, the larger of
b839's rows 57 to 59 less its root's wait (1669 s) and b840's rows 28 to 32 less its two waits (302 s). The shares of (3)(c) are the
ruling's: step zero whole before component 1, the dated line read back before a key, the last gate read of (6) begun by hour 5. Where the
table's sum passes 8 hours, the sum is the ceiling, to 10 hours and no further, and no miss is entered for the difference ((3)(b)). The
root's wait and the wait of (6)(e) are set apart and printed with their lengths; a pause the author asks for stops the clock; none stands
at this table, the hours paused printed 0. No module built, no toolchain called and no dispatch at this act ((15)): the cap 0. Writes
data/b842_price.txt and data/b842_price.json, each whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b842_price.py dry|write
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
NKEYS = 260
NPROSE = 239
ROOT_WAIT_839 = 1669        # ### b839's root: asked 13:58:54Z, answered 14:26:43Z (data/b839_closing.txt :7)
WAITS_840 = 161 + 141       # ### b840's two waits, (6)(e) 161 s and the root's 141 s (data/b840_closing.txt :7)
BIB_SCALE = 0.4             # ### the seat's figure: one dated line in place of b839's nine rows of block [S]
EDS_SCALE = 20.0 / 17.0     # ### twenty editions in place of seventeen, 260 keys in place of 266
CHK_SCALE = 1.2             # ### the seat's figure: (5)(d) over 239 keys in five parts in place of 248 keys
GATE_SCALE = 20.0 / 17.0    # ### twenty gates in place of seventeen
ENT_SCALE = 20.0 / 14.0     # ### twenty entries in place of b839's fourteen before its question
LEDGER_SCALE = 20.0 / 7.0   # ### twenty dated lines and registry blocks in place of b840's seven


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


OPEN = rows('b842')[0]
assert OPEN['commit'].startswith('14e5fd97'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    tools840=span('b840', 5, 7),      # b840's close tool, ledger-lines tool and tool for ERRATA set at step zero, and the ERRATA tool mended
    rest840=span('b840', 7, 8),       # b840's price table, list of (3)(d), ferry scan, intake and readfirst
    bib839=span('b839', 7, 10),       # b839's sources tool of (4)(e) and its nine rows of block [S], banked
    eds839=span('b839', 10, 16),      # b839's keys and registry tools carried, seventeen editions, the registry blocks and the banks
    stm837=span('b837', 6, 8),        # b837's statements reader of (4)(e) set and its place control
    chk839=span('b839', 16, 19),      # b839's re-pin reader and builder carried, the checks of (5)(a) to (d)
    srch839=span('b839', 19, 20),     # b839's search of (7)
    gtool839=span('b839', 20, 21),    # b839's gate tool and reference compare tool set
    gates839=span('b839', 21, 38),    # b839's seventeen gates, each read by hand and banked
    etool839=span('b839', 38, 39),    # b839's entry tool committed before its run
    ent839=span('b839', 39, 53),      # b839's fourteen entries before its question
    led840=span('b840', 25, 27),      # b840's registry tool, its [L1], seven dated lines and seven registry blocks, banked
    rec839=span('b839', 57, 59),      # b839's close tool set and its record close to its closing page, the root's wait inside
    rec840=span('b840', 28, 32),      # b840's close tool's chain reads to its closing page, the root's wait inside
)
CHK = (('tools840', '816684c9', '85129503'), ('rest840', '85129503', '3ffb061d'), ('bib839', 'b788ed7b', 'f07875e0'),
       ('eds839', 'f07875e0', '3965aad3'), ('stm837', '34f240f6', '8f390dd9'), ('chk839', '3965aad3', '368c41bc'),
       ('srch839', '368c41bc', '70e3feb4'), ('gtool839', '70e3feb4', 'a92e4c56'), ('gates839', 'a92e4c56', 'd57325a8'),
       ('etool839', 'd57325a8', '8fc5da80'), ('ent839', '8fc5da80', '8a61ddaa'), ('led840', '77e0f96d', 'da3babcf'),
       ('rec839', 'b23fa702', 'be4e46d2'), ('rec840', 'e6806b26', '9315e8ef'))
for k, a_, b_ in CHK:
    assert LIKE[k]['ca'] == a_ and LIKE[k]['cb'] == b_, (k, LIKE[k])
CLOSE839 = round(LIKE['rec839']['hx'] - ROOT_WAIT_839 / 3600.0, 2)
CLOSE840 = round(LIKE['rec840']['hx'] - WAITS_840 / 3600.0, 2)
CLOSE = max(CLOSE839, CLOSE840)
TOOLS = round(LIKE['tools840']['hx'], 2)
REST_SZ = round(LIKE['rest840']['hx'], 2)
BIB = round(BIB_SCALE * LIKE['bib839']['hx'], 2)
EDS_EST = round(EDS_SCALE * LIKE['eds839']['hx'], 2)
STM = round(LIKE['stm837']['hx'], 2)
CHECK = round(CHK_SCALE * LIKE['chk839']['hx'], 2)
SEARCH7 = round(LIKE['srch839']['hx'], 2)
GATES = round(LIKE['gtool839']['hx'] + GATE_SCALE * LIKE['gates839']['hx'], 2)
ENTRIES = round(LIKE['etool839']['hx'] + ENT_SCALE * LIKE['ent839']['hx'], 2)
LEDGER = round(LEDGER_SCALE * LIKE['led840']['hx'], 2)
DISPATCH_CAP = 0
SZ = round(SPENT + REST_SZ + TOOLS, 2)
BEFORE_GATES = round(SZ + BIB + EDS_EST + STM + CHECK + SEARCH7 + LIKE['gtool839']['hx'], 2)
LAST_GATE_AT = round(BEFORE_GATES + GATE_SCALE * LIKE['gates839']['hx'] * (NPAPERS - 1) / NPAPERS, 2)
LO = round(SZ + BIB + EDS_EST + STM + CHECK + SEARCH7 + GATES + ENTRIES + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
LAST_GATE_BEGIN = min(LAST_GATE_BY, BEGIN_CLOSE)
L = []
L.append('b842 -- STEP ZERO, (R452)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b842_price.py, committed before its run, from the step rows of b839 and b840 (and of b837 for the statements of (4)(f), which neither made) ((3)(a), (b));')
L.append('### its json data/b842_price.json written by the same run. An estimate is the seat`s and printed so. No figure of the navigator`s workspace enters this table.')
L.append('### THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it, the root`s wait, the wait of (6)(e) and the hours' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### paused at the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('tools840', 'b840`s close tool, ledger-lines tool and tool for ERRATA set at step zero, and the ERRATA tool mended'),
                ('rest840', 'b840`s price table, list of (3)(d), ferry scan, intake and readfirst'),
                ('bib839', 'b839`s sources tool of (4)(e) and its nine rows of block [S], banked'),
                ('eds839', 'b839`s keys and registry tools carried to its seventeen editions by 266 keys, the registry blocks and the banks'),
                ('stm837', 'b837`s statements reader set and its place control'),
                ('chk839', 'b839`s re-pin reader and builder carried and the checks of its (5)(a) to (d)'),
                ('srch839', 'b839`s search of (7)'),
                ('gtool839', 'b839`s gate tool and reference compare tool set'),
                ('gates839', 'b839`s seventeen gates, each read by hand and banked'),
                ('etool839', 'b839`s entry tool committed before its run'),
                ('ent839', 'b839`s fourteen entries before its question'),
                ('led840', 'b840`s registry tool, its [L1], seven dated lines of ERRATA and seven registry blocks, banked'),
                ('rec839', 'b839`s close tool set and its record close to its closing page, the root`s question and wait inside'),
                ('rec840', 'b840`s close tool`s chain reads to its closing page, the root`s question and wait inside')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): the larger of b839`s and b840`s, each with its waits apart; the root`s question before the closing page ((14))')
L.append('  b839: %.2f h less its root`s wait of %d s = %.2f h ; b840: %.2f h less its two waits of %d s = %.2f h ; THE PRICE %.2f h' % (
    LIKE['rec839']['h'], ROOT_WAIT_839, CLOSE839, LIKE['rec840']['h'], WAITS_840, CLOSE840, CLOSE))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e): (4)(e), THEN (4) WITH (4)(f), THEN (5), THEN (7), THEN (6), THEN (9); THE SHARES OF (3)(c), THE RULING`S')
L.append('  (2)(fl) SZ  THE CLOSE TOOL, THE LEDGER-LINES TOOL AND THE TOOL FOR ERRATA set and run dry | %.2f h: b840`s' % TOOLS)
L.append('  (4)(e) C1  THE DATED LINE OF BIBLIOGRAPHY.md, [SR-47], entered and read back at the papers` remote before a key | %.2f h: b839`s (%.2f h) by the seat`s %.1f' % (BIB, LIKE['bib839']['h'], BIB_SCALE))
L.append('  (4)    C2  THE EDITIONS by the keys tool at %d keys in %d papers, each composition against part 2`s digest, written beside its source with its REGISTRY row, '
         'the papers` commit pushed and read back | %.2f h: b839`s (%.2f h) by 20 to 17' % (NKEYS, NPAPERS, EDS_EST, LIKE['eds839']['h']))
L.append('  (4)(f) C2  THE TWO STATEMENTS PRINTED WHOLE by b837`s reader, its control first | %.2f h: b837`s' % STM)
L.append('  (5)    C2  THE RE-PIN READER, THE BUILDER`S CHECK, THE READER`S SCAN with TABLE E, and THE SENTENCES CHECK of (5)(d) over the %d keys of group B in five parts | %.2f h: b839`s (%.2f h) by the seat`s %.1f' % (NPROSE, CHECK, LIKE['chk839']['h'], CHK_SCALE))
L.append('  (7)    C2  THE SEARCH OF THE TWENTY, one bank | %.2f h: b839`s' % SEARCH7)
L.append('  (6)    C3  THE GATE TOOLS AND THE TWENTY GATES in part 2`s order, each read by hand, banked | %.2f h: b839`s tools (%.2f h) and its gates (%.2f h) by 20 to 17 ; '
         'THE LAST GATE READ BEGUN, AS PRICED, AT HOUR %.2f ; THE RULING`S HOUR %.2f, %s' % (GATES, LIKE['gtool839']['h'], LIKE['gates839']['h'], LAST_GATE_AT, LAST_GATE_BEGIN, at(LAST_GATE_BEGIN)))
L.append('  (6)    C3  THE ENTRIES, THE ONE QUESTION OF (6)(e) WHERE AN ITEM STANDS (its wait APART from the ceiling, printed), THE MAPS REBUILT AT THE LAST | %.2f h: b839`s tool (%.2f h) and its entries (%.2f h) by 20 to 14' % (ENTRIES, LIKE['etool839']['h'], LIKE['ent839']['h']))
L.append('  (9)    C4  THIS ACT`S [L1], THE TWENTY DATED LINES OF ERRATA AND THE REGISTRY ROWS | %.2f h: b840`s (%.2f h) by 20 to 7' % (LEDGER, LIKE['led840']['h']))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO %.2f h, b840`s own span from its tools to its step-zero banks ; THE THREE TOOLS %.2f h' % (SPENT, REST_SZ, TOOLS))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R452)(3)(a), (b), (c)): 8 hours of the clock from the opening row, the root`s wait and the wait of (6)(e) apart, each printed with its length, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 8 hours end at %s with no pause and both waits apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + the dated line %.2f + the editions %.2f + the statements %.2f + the four checks %.2f + the search %.2f + the gates %.2f + the entries %.2f '
         '+ the ledger, ERRATA and registry %.2f + the close %.2f = %.2f h against %d h -> %s' % (
             SZ, BIB, EDS_EST, STM, CHECK, SEARCH7, GATES, ENTRIES, LEDGER, CLOSE, LO, CEIL,
             'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 10 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, to %s' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and both waits apart; a pause or a wait moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE SHARES ((3)(c)): STEP ZERO WHOLE BEFORE COMPONENT 1 ; THE DATED LINE READ BACK BEFORE A KEY ; THE LAST GATE READ BEGUN BY HOUR %.2f, %s (the ruling`s hour 5 or the close`s hour %.2f, whichever is sooner); '
         'a paper whose gate read has not begun by that hour is carried to the next act by one line of the closing, its edition written and unaltered, its predecessor standing inside; '
         'the order where the hour presses: A Place to Stand, The Instructions, Which Structure Confines the Zeros?, the Alpoge paper, The Control and The Residue before the rest' % (
             LAST_GATE_BEGIN, at(LAST_GATE_BEGIN), BEGIN_CLOSE))
L.append('    THE PRICE`S OWN HOUR FOR THE LAST GATE READ: %.2f, %s -- %s' % (LAST_GATE_AT, at(LAST_GATE_AT), 'BEFORE THE RULING`S HOUR' if LAST_GATE_AT <= LAST_GATE_BEGIN else 'AFTER THE RULING`S HOUR: A PAPER MAY BE CARRIED BY THE DEFAULT, THE ORDER OF (3)(c) GOVERNING'))
L.append('')
L.append('## THE DISPATCH CAP ((15)): %d, no module built, no toolchain called and no dispatch sent' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (the larger of b839`s and b840`s, the waits apart), BEGUN BY HOUR %.2f ; '
         'THE LAST GATE BEGUN BY HOUR %.2f (PRICED AT %.2f) ; THE SUM %.2f h AGAINST 8 h ; THE CEILING %.2f h ; BOTH WAITS APART ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (
             SPENT, CLOSE, BEGIN_CLOSE, LAST_GATE_BEGIN, LAST_GATE_AT, LO, CEIL_TAKEN))
text = NL.join(L) + NL
for v in LIKE.values():
    v.pop('hx')
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         close_record=dict(price=CLOSE, b839=CLOSE839, b840=CLOSE840, root_wait_839_s=ROOT_WAIT_839, waits_840_s=WAITS_840), begin_close_h=BEGIN_CLOSE,
         last_gate_begin_h=LAST_GATE_BEGIN, last_gate_priced_h=LAST_GATE_AT, tools_h=TOOLS, bib_h=BIB, editions_h=EDS_EST, statements_h=STM,
         check_h=CHECK, gates_h=GATES, entries_h=ENTRIES, search7_h=SEARCH7, ledger_h=LEDGER, rest_sz_h=REST_SZ,
         scales=dict(bib=BIB_SCALE, editions=round(EDS_SCALE, 4), checks=CHK_SCALE, gates=round(GATE_SCALE, 4), entries=round(ENT_SCALE, 4),
                     ledger=round(LEDGER_SCALE, 4)),
         waits_apart=['root', '(6)(e)'], sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b842_price.txt', text), ('b842_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
