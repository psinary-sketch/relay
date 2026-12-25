# -*- coding: utf-8 -*-
"""b852 step zero, (R462)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b851_price.py's form, priced from the step rows of b846 and b851 as (3)(a) names (b846: fifteen editions by 152 keys, fifteen gates
read, fifteen entries, its page at hour 4.19 with the waits apart and no records made; b851: three editions by 9 keys, three gates, three
entries, the records made, its page at hour 3.72 with the waits apart). This act holds sixteen editions by 164 keys of groups A and V, two
of them large, the checks of (5)(a) to (c) and (e), the search of (7), sixteen gates with A Place to Stand and Paths to the Critical Line
ahead, then (5)(d) over the keys of group A by b847's scratch, the lines of ERRATA, the banks of the records over the twenty ((16)) and
[L1]. EACH PART IS THE LARGER OF TWO PRICES: b846's span scaled to this act's count (b846 the act of this act's size), and b851's span,
unscaled where its part is a fixed procedure and scaled a paper where its part is a paper's (the gates and the entries). The parts b846
did not make (the records of (16)) are b851's. (5)(d) over 147 keys of group A has no banked span of its size: b851's span over five keys
of group N by the seat's factor printed beside it. The close is priced first, the larger of b846's and b851's, each with its root's wait
apart. Where the sum passes 10 hours, the sum is the ceiling, to 12 hours and no further, with no miss entered ((3)(b)). The shares
((3)(c)): step zero whole before component 1; the gates the part after the editions, the checks of (5)(a) to (c) and (e) and the search,
ahead of every other, A Place to Stand and Paths to the Critical Line ahead; the last gate read begun by hour 6, with no default (a gate
not begun by its hour is gone on to and its hour printed); the last table of (16) begun by hour 8. The root's wait and the wait of (6)(e)
are set apart; no pause stands at this table. No module is built, no toolchain is called and no dispatch is priced ((15)).
Writes data/b852_price.txt and data/b852_price.json, each new.

  python -X utf8 -u tools/b852_price.py dry|write
"""
import datetime as DT
import io
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
NL = '\n'
CEIL = 10.0
CEIL_MAX = 12.0
LAST_GATE_BY = 6.0
LAST_TABLE_BY = 8.0
PAUSED = 0.0
NPAPERS = 16
NKEYS = 164
NKEYS_A = 147
NTOOLS = 14
ROOT_WAIT_846 = 15046       # ### b846's root's wait (data/b846_closing.txt :7)
QWAIT_846 = 296             # ### b846's wait of (6)(e) (data/b846_closing.txt :7)
ROOT_WAIT_851 = 812         # ### b851's root's wait (data/b851_closing.txt :7); b851 put no question of (6)(e)
SENT_FACTOR = 5.0           # ### the seat's figure: (5)(d) over 147 keys of group A by b847's scratch against b851's five of group N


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


OPEN = rows('b852')[0]
assert OPEN['commit'].startswith('5b2769e6'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    tools846=span('b846', 4, 5),      # b846's price tool, its eleven tools carried and set
    tools851=span('b851', 4, 5),      # b851's price tool, its fourteen tools carried and set
    rest846=span('b846', 5, 6),       # b846's list of (3)(d), ferry scan, intake and readfirst
    rest851=span('b851', 5, 6),       # b851's the same
    eds846=span('b846', 6, 11),       # b846's keys and registry tools set, fifteen editions, the registry blocks and their banks
    eds851=span('b851', 6, 11),       # b851's the same, three editions
    chk846=span('b846', 11, 14),      # b846's re-pin, builder and plan tools set, the glossary tool, the five checks of (5) and the search of (7)
    chk851=span('b851', 11, 15),      # b851's re-pin, builder, plan, refcompare and glossary set, the re-pin, builder, scan, glossary banks and the search
    sent851=span('b851', 25, 26),     # b851's (5)(d), the sentences bank, five keys of group N
    gtool846=span('b846', 14, 16),    # b846's gate tool and reference compare set, the gate order and the compare bank
    gtool851=span('b851', 16, 18),    # b851's gate tool set and the compare bank
    gates846=span('b846', 16, 31),    # b846's fifteen gate banks and reads by hand
    gates851=span('b851', 18, 21),    # b851's three gate banks and reads by hand
    ent846=span('b846', 31, 34),      # b846's entry tool, its question of (6)(e) and its wait, the fifteen entries and the maps
    ent851=span('b851', 21, 25),      # b851's entry tool and its three entries, each pushed and read back
    err846=span('b846', 35, 36),      # b846's fifteen dated lines of ERRATA
    err851=span('b851', 26, 29),      # b851's three dated lines of ERRATA, its tool set
    ledger846=span('b846', 36, 38),   # b846's ledger tool set, its [L1] and its read-back
    records851=span('b851', 29, 36),  # b851's records of (16), the kernels, papers, monograph, relations, checks, the table of (16)(d), matters
    close846=span('b846', 38, 42),    # b846's root's question and answer, the scans, to its closing page
    close851=span('b851', 36, 39),    # b851's close tool set, the root's question and answer, to its closing page
)
CHK = (('tools846', '12ec4449', '60ae64ba'), ('tools851', '52506bf0', 'b09f5327'), ('rest846', '60ae64ba', 'f145e669'),
       ('rest851', 'b09f5327', '695c4f36'), ('eds846', 'f145e669', 'd6df655b'), ('eds851', '695c4f36', 'b3422842'),
       ('chk846', 'd6df655b', 'e25ce965'), ('chk851', 'b3422842', '8ab18298'), ('sent851', '27897a7d', '988cb622'),
       ('gtool846', 'e25ce965', '2ee9be42'), ('gtool851', 'f0dbf732', '90460bc9'), ('gates846', '2ee9be42', 'a287ba94'),
       ('gates851', '90460bc9', '274f5490'), ('ent846', 'a287ba94', 'a138b9cd'), ('ent851', '274f5490', '27897a7d'),
       ('err846', '472a6883', '924935f7'), ('err851', '988cb622', '8006e833'), ('ledger846', '924935f7', '4cec230a'),
       ('records851', '8006e833', '3b7363ff'), ('close846', '4cec230a', 'c4469c78'), ('close851', '3b7363ff', 'd287c843'))
for k, a_, b_ in CHK:
    assert LIKE[k]['ca'] == a_ and LIKE[k]['cb'] == b_, (k, LIKE[k])


def h(k, sc=1.0, w=0):
    return sc * (LIKE[k]['hx'] - w / 3600.0)


def larger(a, b):
    return round(max(a, b), 2)


CLOSE = larger(h('close846', 1.0, ROOT_WAIT_846), h('close851', 1.0, ROOT_WAIT_851))
TOOLS = larger(h('tools846', NTOOLS / 11.0), h('tools851'))
REST_SZ = larger(h('rest846'), h('rest851'))
LEFT = round(h('ledger846'), 2)    # ### the leftovers at PLACE-papers at this step zero: b851's [L1] and the registry's dated note, priced as b846's ledger line
EDS_EST = larger(h('eds846', NKEYS / 152.0), h('eds851'))
CHECK = larger(h('chk846', NPAPERS / 15.0), h('chk851'))
SENT = round(h('sent851', SENT_FACTOR), 2)
GT = larger(h('gtool846'), h('gtool851'))
GR_RATE = max(h('gates846') / 15.0, h('gates851') / 3.0)
GR = round(GR_RATE * NPAPERS, 2)
GATES = round(GT + GR, 2)
ENT_RATE = max(h('ent846', 1.0, QWAIT_846) / 15.0, h('ent851') / 3.0)
ENTRIES = round(ENT_RATE * NPAPERS, 2)
ERR = larger(h('err846', NPAPERS / 15.0), h('err851'))
LEDGER = round(ERR + h('ledger846'), 2)
RECORDS = round(h('records851'), 2)
DISPATCH_CAP = 0
SZ = round(SPENT + REST_SZ + TOOLS + LEFT, 2)
BEFORE_GATES = round(SZ + EDS_EST + CHECK + GT, 2)
LAST_GATE_AT = round(BEFORE_GATES + GR * (NPAPERS - 1) / NPAPERS, 2)
AFTER_ERRATA = round(BEFORE_GATES + GR + ENTRIES + SENT + ERR, 2)
LAST_TABLE_AT = round(AFTER_ERRATA + RECORDS * 0.85, 2)
LO = round(SZ + EDS_EST + CHECK + GATES + ENTRIES + SENT + LEDGER + RECORDS + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
LAST_GATE_BEGIN = min(LAST_GATE_BY, BEGIN_CLOSE)
LAST_TABLE_BEGIN = min(LAST_TABLE_BY, BEGIN_CLOSE)


def both(k6, s6, k1, s1, w6=0, w1=0):
    return 'b846 %.2f by %.2f = %.2f, b851 %.2f by %.2f = %.2f' % (LIKE[k6]['h'], s6, h(k6, s6, w6), LIKE[k1]['h'], s1, h(k1, s1, w1))


L = []
L.append('b852 -- STEP ZERO, (R462)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b852_price.py, committed before its run, from the step rows of b846 and b851 ((3)(a), (b)),')
L.append('### each part the larger of b846`s span scaled to this act`s %d editions by %d keys and b851`s span; its json data/b852_price.json written by the same run.' % (NPAPERS, NKEYS))
L.append('### An estimate is the seat`s and printed so. THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it,' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### the root`s wait, the wait of (6)(e) and the hours paused at the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k in sorted(LIKE):
    L.append('  %-11s %s' % (k, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): the larger of b846`s and b851`s, each with its root`s wait apart; the root`s question before the closing page ((14))')
L.append('  b846: %.2f h less %d s = %.2f ; b851: %.2f h less %d s = %.2f ; THE PRICE %.2f h' % (
    LIKE['close846']['h'], ROOT_WAIT_846, h('close846', 1.0, ROOT_WAIT_846), LIKE['close851']['h'], ROOT_WAIT_851, h('close851', 1.0, ROOT_WAIT_851), CLOSE))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e): (4), THEN (5)(a) TO (c) AND (e), THEN (7), THEN (6), THEN (5)(d), THEN (9)`S ERRATA, THEN (16), THEN [L1]; EACH THE LARGER OF TWO')
L.append('  (2)(gp) SZ  THE %d TOOLS OF b851 CARRIED, SET AND RUN DRY, the records tool and its table of the rows beside the prints among them | %.2f h (%s)' % (NTOOLS, TOOLS, both('tools846', NTOOLS / 11.0, 'tools851', 1.0)))
L.append('  (1)     SZ  THE LEFTOVERS AT PLACE-papers: b851`s [L1] and the registry`s dated note, each pushed and read back | %.2f h (b846`s ledger line %.2f)' % (LEFT, LIKE['ledger846']['h']))
L.append('  (4)     C1  THE EDITIONS by the keys tool at %d keys in %d papers, written with their REGISTRY blocks, pushed and read back | %.2f h (%s)' % (NKEYS, NPAPERS, EDS_EST, both('eds846', NKEYS / 152.0, 'eds851', 1.0)))
L.append('  (5)(7)  C2  THE CHECKS OF (5)(a) TO (c) (re-pin, builder, reader`s scan) AND (e) (the twenty Glossaries) AND THE SEARCH OF (7) | %.2f h (%s)' % (CHECK, both('chk846', NPAPERS / 15.0, 'chk851', 1.0)))
L.append('  (6)     C3  THE GATE TOOLS (%.2f h: %s) AND THE SIXTEEN GATES, A Place to Stand and Paths to the Critical Line ahead, each read by hand (%.2f h: the larger rate a paper, b846 %.3f, b851 %.3f, by %d), each read banked and pushed before the next is begun' % (
    GT, both('gtool846', 1.0, 'gtool851', 1.0), GR, h('gates846') / 15.0, h('gates851') / 3.0, NPAPERS))
L.append('  (6)     C3  THE ENTRIES, THE ONE QUESTION OF (6)(e) WHERE AN ITEM STANDS (its wait APART), THE MAPS REBUILT | %.2f h (the larger rate a paper, b846 %.3f with its wait of %d s apart, b851 %.3f, by %d)' % (
    ENTRIES, h('ent846', 1.0, QWAIT_846) / 15.0, QWAIT_846, h('ent851') / 3.0, NPAPERS))
L.append('  (5)(d)  C4  EACH SENTENCE AND CELL A KEY OF GROUP A WROTE SET BESIDE WHAT CARRIES IT, %d KEYS, BANKED AND PUSHED | %.2f h (b851 %.2f by %.1f, the seat`s factor: no banked span of this size)' % (NKEYS_A, SENT, LIKE['sent851']['h'], SENT_FACTOR))
L.append('  (9)     C4  THE SIXTEEN DATED LINES OF ERRATA AND THE REGISTRY ROWS, AND [L1] AFTER THE BANKS OF (16) | %.2f h (ERRATA %.2f: %s ; [L1] b846 %.2f)' % (
    LEDGER, ERR, both('err846', NPAPERS / 15.0, 'err851', 1.0), LIKE['ledger846']['h']))
L.append('  (16)    C5  THE BANKS OF (R434)(4) TO (7) UNDER THIS ACT`S NAME AND THE TABLE OF (16)(d) | %.2f h (b851 %.2f, the same twenty; b846 made none) ; THE LAST TABLE BEGUN, AS PRICED, AT HOUR %.2f' % (RECORDS, LIKE['records851']['h'], LAST_TABLE_AT))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO %.2f h (%s) ; THE TOOLS %.2f h ; THE LEFTOVERS %.2f h' % (SPENT, REST_SZ, both('rest846', 1.0, 'rest851', 1.0), TOOLS, LEFT))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R462)(3)(a), (b), (c)): 10 hours of the clock from the opening row, the root`s wait and the wait of (6)(e) apart, each printed with its length, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 10 hours end at %s with no pause and both waits apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + the editions %.2f + the checks and search %.2f + the gates %.2f + the entries %.2f + (5)(d) %.2f + the ERRATA, registry and ledger %.2f + the records %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    SZ, EDS_EST, CHECK, GATES, ENTRIES, SENT, LEDGER, RECORDS, CLOSE, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 12 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, to %s' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and both waits apart; a pause or a wait moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE SHARES ((3)(c)): STEP ZERO WHOLE BEFORE COMPONENT 1 ; THE GATES THE PART AFTER THE EDITIONS, THE CHECKS OF (5)(a) TO (c) AND (e) AND THE SEARCH, AHEAD OF EVERY OTHER, '
         'A PLACE TO STAND AND PATHS TO THE CRITICAL LINE AHEAD OF THE OTHERS ; THE LAST GATE READ BEGUN BY HOUR %.2f, %s ; THE LAST TABLE OF (16) BEGUN BY HOUR %.2f, %s (the ruling`s hours 6 and 8 or the close`s hour %.2f, whichever is sooner); '
         'A GATE READ HAS NO DEFAULT: each of the sixteen is made, and where one is not begun by its hour the seat goes on to it and prints the hour; '
         'a table of (16) not banked by the hour the close must begin is printed as NOT READ WITH ITS CAUSE; a reading of (5)(d) not made by that hour is printed NOT READ WITH ITS CAUSE' % (
             LAST_GATE_BEGIN, at(LAST_GATE_BEGIN), LAST_TABLE_BEGIN, at(LAST_TABLE_BEGIN), BEGIN_CLOSE))
L.append('    THE PRICE`S OWN HOUR FOR THE LAST GATE READ: %.2f, %s -- %s' % (LAST_GATE_AT, at(LAST_GATE_AT), 'BEFORE THE RULING`S HOUR' if LAST_GATE_AT <= LAST_GATE_BEGIN else 'AFTER THE RULING`S HOUR: THE GATE IS GONE ON TO, ITS HOUR PRINTED, NO DEFAULT'))
L.append('    THE PRICE`S OWN HOUR FOR THE LAST TABLE OF (16): %.2f, %s -- %s' % (LAST_TABLE_AT, at(LAST_TABLE_AT), 'BEFORE THE RULING`S HOUR' if LAST_TABLE_AT <= LAST_TABLE_BEGIN else 'AFTER THE RULING`S HOUR: A TABLE MAY BE PRINTED AS NOT READ WITH ITS CAUSE'))
L.append('')
L.append('## THE TOOLCHAIN ((15)): no module built, no toolchain called, no file of a kernel edited ; THE DISPATCH CAP %d' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (the larger of b846`s and b851`s, the waits apart), BEGUN BY HOUR %.2f ; '
         'THE LAST GATE BEGUN BY HOUR %.2f (PRICED AT %.2f), NO DEFAULT ; THE LAST TABLE OF (16) BY HOUR %.2f (PRICED AT %.2f) ; THE SUM %.2f h AGAINST 10 h ; THE CEILING %.2f h ; BOTH WAITS APART ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (
             SPENT, CLOSE, BEGIN_CLOSE, LAST_GATE_BEGIN, LAST_GATE_AT, LAST_TABLE_BEGIN, LAST_TABLE_AT, LO, CEIL_TAKEN))
text = NL.join(L) + NL
for v in LIKE.values():
    v.pop('hx')
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         close_record=dict(price=CLOSE, root_wait_846_s=ROOT_WAIT_846, root_wait_851_s=ROOT_WAIT_851), begin_close_h=BEGIN_CLOSE,
         last_gate_begin_h=LAST_GATE_BEGIN, last_gate_priced_h=LAST_GATE_AT, gate_default=None,
         last_table_begin_h=LAST_TABLE_BEGIN, last_table_priced_h=LAST_TABLE_AT, tools_h=TOOLS, leftovers_h=LEFT, editions_h=EDS_EST, check_h=CHECK,
         sentences_h=SENT, gates_h=GATES, entries_h=ENTRIES, ledger_h=LEDGER, records_h=RECORDS, rest_sz_h=REST_SZ,
         scales=dict(tools=NTOOLS / 11.0, editions=NKEYS / 152.0, checks=NPAPERS / 15.0, sentences=SENT_FACTOR, gates_papers=NPAPERS,
                     entries_papers=NPAPERS, errata=NPAPERS / 15.0),
         waits_apart=['root', '(6)(e)'], sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b852_price.txt', text), ('b852_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
