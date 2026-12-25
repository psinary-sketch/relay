# -*- coding: utf-8 -*-
"""b853 step zero, (R463)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b852_price.py's form, priced from the step rows of b851 and b852 as (3)(a) names (b851: three editions by 9 keys, three gates, three
entries, the records made, its page at hour 3.72 with the waits apart; b852: sixteen editions by 164 keys, sixteen gates, sixteen entries,
the records made, its page at hour 5.83 with the waits apart). This act holds seven editions by 17 keys of groups B and V, the checks of
(5)(a) to (c) and (e), the search of (7), seven gates, then (5)(d) over the 9 keys of group B by b847's scratch, the lines of ERRATA, the
banks of the records over the twenty ((16)) and [L1]. EACH PART IS THE LARGER OF TWO PRICES: b852's span scaled to this act's count where
its part is a paper's or a key's (the editions, the gates, the entries, the ERRATA lines, (5)(d)), unscaled where it is a fixed procedure
or a walk of the twenty (the tools, the checks and search, the records, the ledger line, the close); and b851's span, unscaled where its
part is a fixed procedure and scaled a paper where its part is a paper's (the gates and the entries). The close is priced first, the larger
of b851's and b852's, each with its root's wait apart. Where the sum passes 6 hours, the sum is the ceiling, to 8 hours and no further,
with no miss entered ((3)(b)). The shares ((3)(c)): step zero whole before component 1; the gates the part after the editions, the checks
of (5)(a) to (c) and (e) and the search, ahead of every other; the last gate read begun by hour 3, with no default (a gate not begun by its
hour is gone on to and its hour printed); the last table of (16) begun by hour 5. The root's wait and the wait of (6)(e) are set apart; no
pause stands at this table. No module is built, no toolchain is called and no dispatch is priced ((15)).
Writes data/b853_price.txt and data/b853_price.json, each new.

  python -X utf8 -u tools/b853_price.py dry|write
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
LAST_GATE_BY = 3.0
LAST_TABLE_BY = 5.0
PAUSED = 0.0
NPAPERS = 7
NKEYS = 17
NKEYS_B = 9
NTOOLS = 14
ROOT_WAIT_851 = 812         # ### b851's root's wait (data/b851_closing.txt :7); b851 put no question of (6)(e)
ROOT_WAIT_852 = 8398        # ### b852's root's wait (data/b852_closing.txt :7)
QWAIT_852 = 1086            # ### b852's wait of (6)(e) (data/b852_closing.txt :7)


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


OPEN = rows('b853')[0]
assert OPEN['commit'].startswith('2978c573'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    tools851=span('b851', 4, 5),      # b851's price tool, its fourteen tools carried and set
    tools852=span('b852', 6, 10),     # b852's tools of b851 carried and set, the records tools' labels set (its registry note apart)
    rest851=span('b851', 5, 6),       # b851's list of (3)(d), ferry scan, intake and readfirst
    rest852=span('b852', 10, 11),     # b852's the same, with its events, defects, misses and step-zero banks
    eds851=span('b851', 6, 11),       # b851's keys and registry tools set, three editions, the registry blocks and their banks
    eds852=span('b852', 11, 16),      # b852's the same, sixteen editions
    chk851=span('b851', 11, 15),      # b851's re-pin, builder, plan, refcompare and glossary set, their banks and the search
    chk852=span('b852', 16, 20),      # b852's the same over the twenty, with the re-pin's rows set by declaration
    sent851=span('b851', 25, 26),     # b851's (5)(d), five keys of group N
    sent852=span('b852', 41, 42),     # b852's (5)(d), 147 keys of group A
    gtool851=span('b851', 16, 18),    # b851's gate tool set and the compare bank
    gtool852=span('b852', 20, 21),    # b852's gate and reference compare set to the sixteen
    gates851=span('b851', 18, 21),    # b851's three gate banks and reads by hand
    gates852=span('b852', 21, 37),    # b852's sixteen gate banks and reads by hand
    ent851=span('b851', 21, 25),      # b851's entry tool and its three entries
    ent852=span('b852', 37, 41),      # b852's entry tool, thirteen entries, the question of (6)(e) and its wait, three entries, the maps
    err851=span('b851', 26, 29),      # b851's three dated lines of ERRATA, its tool set
    err852=span('b852', 43, 46),      # b852's sixteen dated lines of ERRATA, its tool set
    records851=span('b851', 29, 36),  # b851's records of (16)
    records852=span('b852', 47, 55),  # b852's records of (16), the kernels to the matters
    ledger852=span('b852', 55, 58),   # b852's ledger tool set, its [L1] and its read-back
    close851=span('b851', 36, 39),    # b851's close tool set, the root's question and answer, to its closing page
    close852=span('b852', 58, 61),    # b852's close tool set, the root's question and answer, to its closing page
)
CHK = (('tools851', '52506bf0', 'b09f5327'), ('tools852', '90f81c65', 'f8d4ce9e'), ('rest851', 'b09f5327', '695c4f36'),
       ('rest852', 'f8d4ce9e', '85c7d33f'), ('eds851', '695c4f36', 'b3422842'), ('eds852', '85c7d33f', '87cb5b3c'),
       ('chk851', 'b3422842', '8ab18298'), ('chk852', '87cb5b3c', 'adc256c5'), ('sent851', '27897a7d', '988cb622'),
       ('sent852', '68440230', 'f2116235'), ('gtool851', 'f0dbf732', '90460bc9'), ('gtool852', 'adc256c5', '87076cc9'),
       ('gates851', '90460bc9', '274f5490'), ('gates852', '87076cc9', 'a8a230c4'), ('ent851', '274f5490', '27897a7d'),
       ('ent852', 'a8a230c4', '68440230'), ('err851', '988cb622', '8006e833'), ('err852', '5a327160', '5fdd242d'),
       ('records851', '8006e833', '3b7363ff'), ('records852', '1be3a166', '91333183'), ('ledger852', '91333183', '8f399022'),
       ('close851', '3b7363ff', 'd287c843'), ('close852', '8f399022', '6e12811e'))
for k, a_, b_ in CHK:
    assert LIKE[k]['ca'] == a_ and LIKE[k]['cb'] == b_, (k, LIKE[k])


def h(k, sc=1.0, w=0):
    return sc * (LIKE[k]['hx'] - w / 3600.0)


def larger(a, b):
    return round(max(a, b), 2)


CLOSE = larger(h('close851', 1.0, ROOT_WAIT_851), h('close852', 1.0, ROOT_WAIT_852))
TOOLS = larger(h('tools851'), h('tools852'))
REST_SZ = larger(h('rest851'), h('rest852'))
EDS_EST = larger(h('eds851'), h('eds852', NKEYS / 164.0))
CHECK = larger(h('chk851'), h('chk852'))
SENT = larger(h('sent851'), h('sent852', NKEYS_B / 147.0))
GT = larger(h('gtool851'), h('gtool852'))
GR_RATE = max(h('gates851') / 3.0, h('gates852') / 16.0)
GR = round(GR_RATE * NPAPERS, 2)
GATES = round(GT + GR, 2)
ENT_RATE = max(h('ent851') / 3.0, h('ent852', 1.0, QWAIT_852) / 16.0)
ENTRIES = round(ENT_RATE * NPAPERS, 2)
ERR = larger(h('err851'), h('err852', NPAPERS / 16.0))
LEDGER = round(ERR + h('ledger852'), 2)
RECORDS = larger(h('records851'), h('records852'))
DISPATCH_CAP = 0
SZ = round(SPENT + REST_SZ + TOOLS, 2)
BEFORE_GATES = round(SZ + EDS_EST + CHECK + GT, 2)
LAST_GATE_AT = round(BEFORE_GATES + GR * (NPAPERS - 1) / NPAPERS, 2)
AFTER_ERRATA = round(BEFORE_GATES + GR + ENTRIES + SENT + ERR, 2)
LAST_TABLE_AT = round(AFTER_ERRATA + RECORDS * 0.85, 2)
LO = round(SZ + EDS_EST + CHECK + GATES + ENTRIES + SENT + LEDGER + RECORDS + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
LAST_GATE_BEGIN = min(LAST_GATE_BY, BEGIN_CLOSE)
LAST_TABLE_BEGIN = min(LAST_TABLE_BY, BEGIN_CLOSE)


def both(k1, s1, k2, s2, w1=0, w2=0):
    return 'b851 %.2f by %.2f = %.2f, b852 %.2f by %.2f = %.2f' % (LIKE[k1]['h'], s1, h(k1, s1, w1), LIKE[k2]['h'], s2, h(k2, s2, w2))


L = []
L.append('b853 -- STEP ZERO, (R463)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b853_price.py, committed before its run, from the step rows of b851 and b852 ((3)(a), (b)),')
L.append('### each part the larger of b851`s span and b852`s span scaled to this act`s %d editions by %d keys where its part is a paper`s or a key`s; its json data/b853_price.json written by the same run.' % (NPAPERS, NKEYS))
L.append('### An estimate is the seat`s and printed so. THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it,' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### the root`s wait, the wait of (6)(e) and the hours paused at the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k in sorted(LIKE):
    L.append('  %-11s %s' % (k, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): the larger of b851`s and b852`s, each with its root`s wait apart; the root`s question before the closing page ((14))')
L.append('  b851: %.2f h less %d s = %.2f ; b852: %.2f h less %d s = %.2f ; THE PRICE %.2f h' % (
    LIKE['close851']['h'], ROOT_WAIT_851, h('close851', 1.0, ROOT_WAIT_851), LIKE['close852']['h'], ROOT_WAIT_852, h('close852', 1.0, ROOT_WAIT_852), CLOSE))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e): (4), THEN (5)(a) TO (c) AND (e), THEN (7), THEN (6), THEN (5)(d), THEN (9)`S ERRATA, THEN (16), THEN [L1]; EACH THE LARGER OF TWO')
L.append('  (2)(gs) SZ  THE %d TOOLS OF b852 CARRIED, SET AND RUN DRY, the records tool and its table of the rows beside the prints among them | %.2f h (%s)' % (NTOOLS, TOOLS, both('tools851', 1.0, 'tools852', 1.0)))
L.append('  (4)     C1  THE EDITIONS by the keys tool at %d keys in %d papers, written with their REGISTRY blocks, pushed and read back | %.2f h (%s)' % (NKEYS, NPAPERS, EDS_EST, both('eds851', 1.0, 'eds852', NKEYS / 164.0)))
L.append('  (5)(7)  C2  THE CHECKS OF (5)(a) TO (c) (re-pin, builder, reader`s scan) AND (e) (the twenty Glossaries) AND THE SEARCH OF (7) | %.2f h (%s)' % (CHECK, both('chk851', 1.0, 'chk852', 1.0)))
L.append('  (6)     C3  THE GATE TOOLS (%.2f h: %s) AND THE SEVEN GATES, each read by hand (%.2f h: the larger rate a paper, b851 %.3f, b852 %.3f, by %d), each read banked and pushed before the next is begun' % (
    GT, both('gtool851', 1.0, 'gtool852', 1.0), GR, h('gates851') / 3.0, h('gates852') / 16.0, NPAPERS))
L.append('  (6)     C3  THE ENTRIES, THE ONE QUESTION OF (6)(e) WHERE AN ITEM STANDS (its wait APART), THE MAPS REBUILT | %.2f h (the larger rate a paper, b851 %.3f, b852 %.3f with its wait of %d s apart, by %d)' % (
    ENTRIES, h('ent851') / 3.0, h('ent852', 1.0, QWAIT_852) / 16.0, QWAIT_852, NPAPERS))
L.append('  (5)(d)  C4  EACH SENTENCE AND CELL A KEY OF GROUP B WROTE SET BESIDE WHAT CARRIES IT, %d KEYS, BANKED AND PUSHED | %.2f h (%s)' % (NKEYS_B, SENT, both('sent851', 1.0, 'sent852', NKEYS_B / 147.0)))
L.append('  (9)     C4  THE SEVEN DATED LINES OF ERRATA AND THE REGISTRY ROWS, AND [L1] AFTER THE BANKS OF (16) | %.2f h (ERRATA %.2f: %s ; [L1] b852 %.2f)' % (
    LEDGER, ERR, both('err851', 1.0, 'err852', NPAPERS / 16.0), LIKE['ledger852']['h']))
L.append('  (16)    C5  THE BANKS OF (R434)(4) TO (7) UNDER THIS ACT`S NAME AND THE TABLE OF (16)(d) | %.2f h (%s, the same twenty) ; THE LAST TABLE BEGUN, AS PRICED, AT HOUR %.2f' % (RECORDS, both('records851', 1.0, 'records852', 1.0), LAST_TABLE_AT))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO %.2f h (%s) ; THE TOOLS %.2f h ; NO LEFTOVERS AT PLACE-papers' % (SPENT, REST_SZ, both('rest851', 1.0, 'rest852', 1.0), TOOLS))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R463)(3)(a), (b), (c)): 6 hours of the clock from the opening row, the root`s wait and the wait of (6)(e) apart, each printed with its length, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 6 hours end at %s with no pause and both waits apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + the editions %.2f + the checks and search %.2f + the gates %.2f + the entries %.2f + (5)(d) %.2f + the ERRATA, registry and ledger %.2f + the records %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    SZ, EDS_EST, CHECK, GATES, ENTRIES, SENT, LEDGER, RECORDS, CLOSE, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 8 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, to %s' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and both waits apart; a pause or a wait moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE SHARES ((3)(c)): STEP ZERO WHOLE BEFORE COMPONENT 1 ; THE GATES THE PART AFTER THE EDITIONS, THE CHECKS OF (5)(a) TO (c) AND (e) AND THE SEARCH, AHEAD OF EVERY OTHER ; '
         'THE LAST GATE READ BEGUN BY HOUR %.2f, %s ; THE LAST TABLE OF (16) BEGUN BY HOUR %.2f, %s (the ruling`s hours 3 and 5 or the close`s hour %.2f, whichever is sooner); '
         'A GATE READ HAS NO DEFAULT: each of the seven is made, and where one is not begun by its hour the seat goes on to it and prints the hour; '
         'a table of (16) not banked by the hour the close must begin is printed as NOT READ WITH ITS CAUSE; a reading of (5)(d) not made by that hour is printed NOT READ WITH ITS CAUSE' % (
             LAST_GATE_BEGIN, at(LAST_GATE_BEGIN), LAST_TABLE_BEGIN, at(LAST_TABLE_BEGIN), BEGIN_CLOSE))
L.append('    THE PRICE`S OWN HOUR FOR THE LAST GATE READ: %.2f, %s -- %s' % (LAST_GATE_AT, at(LAST_GATE_AT), 'BEFORE THE RULING`S HOUR' if LAST_GATE_AT <= LAST_GATE_BEGIN else 'AFTER THE RULING`S HOUR: THE GATE IS GONE ON TO, ITS HOUR PRINTED, NO DEFAULT'))
L.append('    THE PRICE`S OWN HOUR FOR THE LAST TABLE OF (16): %.2f, %s -- %s' % (LAST_TABLE_AT, at(LAST_TABLE_AT), 'BEFORE THE RULING`S HOUR' if LAST_TABLE_AT <= LAST_TABLE_BEGIN else 'AFTER THE RULING`S HOUR: A TABLE MAY BE PRINTED AS NOT READ WITH ITS CAUSE'))
L.append('')
L.append('## THE TOOLCHAIN ((15)): no module built, no toolchain called, no file of a kernel edited ; THE DISPATCH CAP %d' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (the larger of b851`s and b852`s, the waits apart), BEGUN BY HOUR %.2f ; '
         'THE LAST GATE BEGUN BY HOUR %.2f (PRICED AT %.2f), NO DEFAULT ; THE LAST TABLE OF (16) BY HOUR %.2f (PRICED AT %.2f) ; THE SUM %.2f h AGAINST 6 h ; THE CEILING %.2f h ; BOTH WAITS APART ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (
             SPENT, CLOSE, BEGIN_CLOSE, LAST_GATE_BEGIN, LAST_GATE_AT, LAST_TABLE_BEGIN, LAST_TABLE_AT, LO, CEIL_TAKEN))
TXT = NL.join(L) + NL
# ### b853 step zero: the json in b852's own keys (tools/b852_price.py :204), which tools/b853_close.py reads (ceiling_taken_h, begin_close_h,
# ### last_gate_begin_h); the first run wrote other keys, mended before any tool read the bank (defects (f))
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED,
         like={k: dict((a, b) for a, b in v.items() if a != 'hx') for k, v in LIKE.items()},
         close_record=dict(price=CLOSE, root_wait_851_s=ROOT_WAIT_851, root_wait_852_s=ROOT_WAIT_852), begin_close_h=BEGIN_CLOSE,
         last_gate_begin_h=LAST_GATE_BEGIN, last_gate_priced_h=LAST_GATE_AT, gate_default=None,
         last_table_begin_h=LAST_TABLE_BEGIN, last_table_priced_h=LAST_TABLE_AT, tools_h=TOOLS, leftovers_h=0.0, editions_h=EDS_EST, check_h=CHECK,
         sentences_h=SENT, gates_h=GATES, entries_h=ENTRIES, ledger_h=LEDGER, records_h=RECORDS, rest_sz_h=REST_SZ,
         scales=dict(editions=NKEYS / 164.0, sentences=NKEYS_B / 147.0, gates_papers=NPAPERS, entries_papers=NPAPERS, errata=NPAPERS / 16.0),
         waits_apart=['root', '(6)(e)'], sum_h=LO, dispatch_cap=DISPATCH_CAP)
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
print(TXT)
if sys.argv[1:] == ['write']:
    for name, body in (('b853_price.txt', TXT), ('b853_price.json', json.dumps(J, indent=1, ensure_ascii=False) + NL)):
        p = os.path.join(D, name)
        with io.open(p, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s %d bytes' % (name, len(body.encode('utf-8'))))
elif sys.argv[1:] != ['dry']:
    sys.exit('usage: dry|write')
