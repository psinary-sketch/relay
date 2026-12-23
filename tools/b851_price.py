# -*- coding: utf-8 -*-
"""b851 step zero, (R461)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b850_price.py's form, priced from the step rows of b850 as (3)(a) names (b850: five editions by 15 keys, the checks of (5), the
search of (7), four gates read and one carried, four entries, five lines of ERRATA, the banks of the records over the twenty and [L1], its
page at hour 3.94 with its root's wait apart). This act holds three editions by 9 keys of groups N and V, the checks of (5)(a) to (c) and
(e), the search of (7), three gates with The Third Identity Element ahead, then (5)(d) with its two readings at Tate's thesis (SRC-32),
the lines of ERRATA, the banks of the records over the twenty ((16)) and [L1]; no run and no prints. Each part is b850's span scaled to this
act by the factor printed beside it (the factors the seat's own). The close is priced first, b850's with its root's wait apart. Where the
sum passes 4 hours, the sum is the ceiling, to 5 hours and no further, with no miss entered ((3)(b)). The shares ((3)(c)): step zero whole
before component 1; the gates the part after the editions, the checks of (5)(a) to (c) and (e) and the search, ahead of every other; the
last gate read begun by hour 2, with no default (a gate not begun by its hour is gone on to and its hour printed); the last table of (16)
begun by hour 3. The root's wait and the wait of (6)(e) are set apart; no pause stands at this table. No module is built, no toolchain is
called and no dispatch is priced ((15)).
Writes data/b851_price.txt and data/b851_price.json, each new.

  python -X utf8 -u tools/b851_price.py dry|write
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
CEIL_MAX = 5.0
LAST_GATE_BY = 2.0
LAST_TABLE_BY = 3.0
PAUSED = 0.0
NPAPERS = 3
NKEYS = 9
ROOT_WAIT_850 = 2576        # ### b850's root's wait (data/b850_closing.txt :7); b850 put no question of (6)(e)
TOOLS_SCALE = 0.9           # ### the seat's figure: b850's fourteen tools carried and set, three papers for five
EDS_SCALE = 0.6             # ### the seat's figure: three editions by 9 keys against five by 15
CHK_SCALE = 0.8             # ### the seat's figure: the checks of (5)(a) to (c) and (e) and the search, over the same twenty
SENT_SCALE = 1.2            # ### the seat's figure: (5)(d) over 5 keys of group N against 9 of M, with the two readings at Tate's thesis opened
GATE_SCALE = 1.0            # ### a gate of b850's a paper, three gates against four read
ENT_SCALE = 3.0 / 4.0       # ### three entries against four
LEDGER_SCALE = 3.0 / 5.0    # ### three dated lines against five, no line of FINDINGS
REC_SCALE = 1.0             # ### the seat's figure: the banks of the records over the same twenty, the tool carried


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


OPEN = rows('b851')[0]
assert OPEN['commit'].startswith('264082e8'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    tools850=span('b850', 4, 5),      # b850's price tool, its fourteen tools carried and the close, ledger-lines and ERRATA tools set
    rest850=span('b850', 5, 6),       # b850's list of (3)(d), ferry scan, intake and readfirst
    eds850=span('b850', 6, 11),       # b850's keys tool set, five editions, the registry blocks and their banks
    chk850=span('b850', 11, 14),      # b850's re-pin reader, builder and plan tool set, the re-pin, builder and reader's scan banks
    sent850=span('b850', 14, 15),     # b850's (5)(d), the sentences bank
    gls850=span('b850', 15, 18),      # b850's glossary tool and bank of (5)(e) and the search of (7)
    gtool850=span('b850', 18, 20),    # b850's gate tool and reference compare set, and the compare bank
    gates850=span('b850', 20, 24),    # b850's four gate banks and reads by hand
    ent850=span('b850', 24, 30),      # b850's entry tool, the four entries and the maps
    led850=span('b850', 30, 34),      # b850's five dated lines of ERRATA and their bank
    records850=span('b850', 34, 41),  # b850's records of (16), the kernels, papers, monograph, relations, checks, matters, the table of (16)(d)
    ledger850=span('b850', 42, 45),   # b850's ledger tool set, its [L1] and its read-back
    rec850=span('b850', 45, 48),      # b850's close tool set, the root's question and answer, to its closing page
)
CHK = (('tools850', '3aa43dd6', '8f050a86'), ('rest850', '8f050a86', '3d4db99a'), ('eds850', '3d4db99a', '704cfff5'),
       ('chk850', '704cfff5', 'ded4c256'), ('sent850', 'ded4c256', 'c58eee49'), ('gls850', 'c58eee49', 'd8b131f2'),
       ('gtool850', 'd8b131f2', '694a645b'), ('gates850', '694a645b', '13f8e521'), ('ent850', '13f8e521', '5e0b7bf8'),
       ('led850', '5e0b7bf8', '3758ead4'), ('records850', '3758ead4', 'cc098134'), ('ledger850', '4d5f3d8f', 'e4533000'),
       ('rec850', 'e4533000', '2a4ee361'))
for k, a_, b_ in CHK:
    assert LIKE[k]['ca'] == a_ and LIKE[k]['cb'] == b_, (k, LIKE[k])


def pick(k, sc, w=0):
    return round(sc * (LIKE[k]['hx'] - w / 3600.0), 2)


CLOSE = pick('rec850', 1.0, ROOT_WAIT_850)
TOOLS = pick('tools850', TOOLS_SCALE)
REST_SZ = round(LIKE['rest850']['hx'], 2)
EDS_EST = pick('eds850', EDS_SCALE)
CHECK = round(pick('chk850', CHK_SCALE) + pick('gls850', CHK_SCALE), 2)
SENT = pick('sent850', SENT_SCALE)
GT = pick('gtool850', 1.0)
GR = pick('gates850', GATE_SCALE * NPAPERS / 4.0)
GATES = round(GT + GR, 2)
ENTRIES = pick('ent850', ENT_SCALE)
LEDGER = round(pick('led850', LEDGER_SCALE) + pick('ledger850', 1.0), 2)
RECORDS = pick('records850', REC_SCALE)
DISPATCH_CAP = 0
SZ = round(SPENT + REST_SZ + TOOLS, 2)
BEFORE_GATES = round(SZ + EDS_EST + CHECK + GT, 2)
LAST_GATE_AT = round(BEFORE_GATES + GR * (NPAPERS - 1) / NPAPERS, 2)
AFTER_ERRATA = round(BEFORE_GATES + GR + ENTRIES + SENT + pick('led850', LEDGER_SCALE), 2)
LAST_TABLE_AT = round(AFTER_ERRATA + RECORDS * 0.85, 2)
LO = round(SZ + EDS_EST + CHECK + GATES + ENTRIES + SENT + LEDGER + RECORDS + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
LAST_GATE_BEGIN = min(LAST_GATE_BY, BEGIN_CLOSE)
LAST_TABLE_BEGIN = min(LAST_TABLE_BY, BEGIN_CLOSE)
L = []
L.append('b851 -- STEP ZERO, (R461)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b851_price.py, committed before its run, from the step rows of b850 ((3)(a), (b)),')
L.append('### each part b850`s span scaled to this act`s %d editions by %d keys; its json data/b851_price.json written by the same run.' % (NPAPERS, NKEYS))
L.append('### An estimate is the seat`s and printed so. THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it,' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### the root`s wait, the wait of (6)(e) and the hours paused at the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k in sorted(LIKE):
    L.append('  %-10s %s' % (k, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): b850`s, with its root`s wait apart; the root`s question before the closing page ((14))')
L.append('  b850: %.2f h less %d s ; THE PRICE %.2f h' % (LIKE['rec850']['h'], ROOT_WAIT_850, CLOSE))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e): (4), THEN (5)(a) TO (c) AND (e), THEN (7), THEN (6), THEN (5)(d), THEN (9)`S ERRATA, THEN (16), THEN [L1]; EACH b850`S, SCALED')
L.append('  (2)(gm) SZ  THE CLOSE TOOL, THE LEDGER-LINES TOOL AND THE TOOL FOR ERRATA, with the tools and the records tool carried, set and run dry | %.2f h (b850 %.2f by %.1f)' % (TOOLS, LIKE['tools850']['h'], TOOLS_SCALE))
L.append('  (4)     C1  THE EDITIONS by the keys tool at %d keys in %d papers, written with their REGISTRY blocks, pushed and read back | %.2f h (b850 %.2f by %.2f)' % (NKEYS, NPAPERS, EDS_EST, LIKE['eds850']['h'], EDS_SCALE))
L.append('  (5)(7)  C2  THE CHECKS OF (5)(a) TO (c) (re-pin, builder, reader`s scan) AND (e) (the twenty Glossaries) AND THE SEARCH OF (7) | %.2f h (b850 %.2f and %.2f by %.1f)' % (CHECK, LIKE['chk850']['h'], LIKE['gls850']['h'], CHK_SCALE))
L.append('  (6)     C3  THE GATE TOOLS (%.2f h) AND THE THREE GATES, The Third Identity Element ahead, each read by hand (%.2f h: b850 %.2f by %.2f a paper), each read banked and pushed before the next is begun' % (GT, GR, LIKE['gates850']['h'], GATE_SCALE))
L.append('  (6)     C3  THE ENTRIES, THE ONE QUESTION OF (6)(e) WHERE AN ITEM STANDS (its wait APART), THE MAPS REBUILT | %.2f h (b850 %.2f by %.2f)' % (ENTRIES, LIKE['ent850']['h'], ENT_SCALE))
L.append('  (5)(d)  C4  EACH SENTENCE A KEY OF GROUP N WROTE SET BESIDE WHAT CARRIES IT, AND THE TWO READINGS AT TATE`S THESIS (SRC-32), BANKED AND PUSHED | %.2f h (b850 %.2f by %.1f)' % (SENT, LIKE['sent850']['h'], SENT_SCALE))
L.append('  (9)     C4  THE THREE DATED LINES OF ERRATA AND THE REGISTRY ROWS, AND [L1] AFTER THE BANKS OF (16) | %.2f h (b850 %.2f by %.2f and %.2f)' % (LEDGER, LIKE['led850']['h'], LEDGER_SCALE, LIKE['ledger850']['h']))
L.append('  (16)    C5  THE BANKS OF (R434)(4) TO (7) UNDER THIS ACT`S NAME AND THE TABLE OF (16)(d) | %.2f h (b850 %.2f by %.1f) ; THE LAST TABLE BEGUN, AS PRICED, AT HOUR %.2f' % (RECORDS, LIKE['records850']['h'], REC_SCALE, LAST_TABLE_AT))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO %.2f h ; THE TOOLS %.2f h' % (SPENT, REST_SZ, TOOLS))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R461)(3)(a), (b), (c)): 4 hours of the clock from the opening row, the root`s wait and the wait of (6)(e) apart, each printed with its length, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 4 hours end at %s with no pause and both waits apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + the editions %.2f + the checks and search %.2f + the gates %.2f + the entries %.2f + (5)(d) %.2f + the ERRATA, registry and ledger %.2f + the records %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    SZ, EDS_EST, CHECK, GATES, ENTRIES, SENT, LEDGER, RECORDS, CLOSE, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 5 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, to %s' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and both waits apart; a pause or a wait moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE SHARES ((3)(c)): STEP ZERO WHOLE BEFORE COMPONENT 1 ; THE GATES THE PART AFTER THE EDITIONS, THE CHECKS OF (5)(a) TO (c) AND (e) AND THE SEARCH, AHEAD OF EVERY OTHER, '
         'THE THIRD IDENTITY ELEMENT AHEAD OF THE TWO OTHERS ; THE LAST GATE READ BEGUN BY HOUR %.2f, %s ; THE LAST TABLE OF (16) BEGUN BY HOUR %.2f, %s (the ruling`s hours 2 and 3 or the close`s hour %.2f, whichever is sooner); '
         'A GATE READ HAS NO DEFAULT: each of the three is made, and where one is not begun by its hour the seat goes on to it and prints the hour; '
         'a table of (16) not banked by the hour the close must begin is printed as NOT READ WITH ITS CAUSE; a reading of (5)(d) not made by that hour is printed NOT READ WITH ITS CAUSE' % (
             LAST_GATE_BEGIN, at(LAST_GATE_BEGIN), LAST_TABLE_BEGIN, at(LAST_TABLE_BEGIN), BEGIN_CLOSE))
L.append('    THE PRICE`S OWN HOUR FOR THE LAST GATE READ: %.2f, %s -- %s' % (LAST_GATE_AT, at(LAST_GATE_AT), 'BEFORE THE RULING`S HOUR' if LAST_GATE_AT <= LAST_GATE_BEGIN else 'AFTER THE RULING`S HOUR: THE GATE IS GONE ON TO, ITS HOUR PRINTED, NO DEFAULT'))
L.append('    THE PRICE`S OWN HOUR FOR THE LAST TABLE OF (16): %.2f, %s -- %s' % (LAST_TABLE_AT, at(LAST_TABLE_AT), 'BEFORE THE RULING`S HOUR' if LAST_TABLE_AT <= LAST_TABLE_BEGIN else 'AFTER THE RULING`S HOUR: A TABLE MAY BE PRINTED AS NOT READ WITH ITS CAUSE'))
L.append('')
L.append('## THE TOOLCHAIN ((15)): no module built, no toolchain called, no file of a kernel edited ; THE DISPATCH CAP %d' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (b850`s, the waits apart), BEGUN BY HOUR %.2f ; '
         'THE LAST GATE BEGUN BY HOUR %.2f (PRICED AT %.2f), NO DEFAULT ; THE LAST TABLE OF (16) BY HOUR %.2f (PRICED AT %.2f) ; THE SUM %.2f h AGAINST 4 h ; THE CEILING %.2f h ; BOTH WAITS APART ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (
             SPENT, CLOSE, BEGIN_CLOSE, LAST_GATE_BEGIN, LAST_GATE_AT, LAST_TABLE_BEGIN, LAST_TABLE_AT, LO, CEIL_TAKEN))
text = NL.join(L) + NL
for v in LIKE.values():
    v.pop('hx')
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         close_record=dict(price=CLOSE, b850=CLOSE, root_wait_850_s=ROOT_WAIT_850), begin_close_h=BEGIN_CLOSE,
         last_gate_begin_h=LAST_GATE_BEGIN, last_gate_priced_h=LAST_GATE_AT, gate_default=None,
         last_table_begin_h=LAST_TABLE_BEGIN, last_table_priced_h=LAST_TABLE_AT, tools_h=TOOLS, editions_h=EDS_EST, check_h=CHECK, sentences_h=SENT,
         gates_h=GATES, entries_h=ENTRIES, ledger_h=LEDGER, records_h=RECORDS, rest_sz_h=REST_SZ,
         scales=dict(tools=TOOLS_SCALE, editions=EDS_SCALE, checks=CHK_SCALE, sentences=SENT_SCALE, gates=GATE_SCALE, entries=ENT_SCALE,
                     ledger=LEDGER_SCALE, records=REC_SCALE),
         waits_apart=['root', '(6)(e)'], sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b851_price.txt', text), ('b851_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
