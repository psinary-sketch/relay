# -*- coding: utf-8 -*-
"""b854 step zero, (R464)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b853_price.py's form, priced from the step rows of b852 and b853 as (3)(a) names (b852: sixteen editions by 164 keys, sixteen gates,
sixteen entries, the records made, its page at hour 5.83 with the waits apart; b853: seven editions by 17 keys, seven gates, seven entries,
the records made, its page at hour 4.66 with the waits apart). This act holds thirteen editions by 38 keys of groups C and V, the checks of
(5)(a) to (c) and (e), the search of (7), thirteen gates, then (5)(d) over the 24 keys of group C by b847's scratch, the lines of ERRATA, the
banks of the records over the twenty ((16)) and [L1]. EACH PART IS THE LARGER OF TWO PRICES: b852's span scaled to this act's count where
its part is a paper's or a key's (the editions by keys, the gates and the entries by papers, the ERRATA lines by papers, (5)(d) by keys of
its group), unscaled where it is a fixed procedure or a walk of the twenty (the tools, the checks and search, the records, the ledger line,
the close); and b853's span, scaled the same way to this act's count. The close is priced first, the larger of b852's and b853's, each
with its root's wait apart. Where the sum passes 8 hours, the sum is the ceiling, to 10 hours and no further, with no miss entered
((3)(b)). The shares ((3)(c)): step zero whole before component 1; the gates the part after the editions, the checks of (5)(a) to (c) and
(e) and the search, ahead of every other; the last gate read begun by hour 5, with no default (a gate not begun by its hour is gone on to
and its hour printed); the last table of (16) begun by hour 7. The root's wait and the wait of (6)(e) are set apart; no pause stands at
this table. No module is built, no toolchain is called and no dispatch is priced ((15)).
Writes data/b854_price.txt and data/b854_price.json, each new.

  python -X utf8 -u tools/b854_price.py dry|write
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
LAST_TABLE_BY = 7.0
PAUSED = 0.0
NPAPERS = 13
NKEYS = 38
NKEYS_C = 24
NTOOLS = 14
ROOT_WAIT_852 = 8398        # ### b852's root's wait (data/b852_closing.txt :7)
QWAIT_852 = 1086            # ### b852's wait of (6)(e) (data/b852_closing.txt :7)
ROOT_WAIT_853 = 1329        # ### b853's root's wait (data/b853_closing.txt :7); b853 put no question of (6)(e)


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


OPEN = rows('b854')[0]
assert OPEN['commit'].startswith('89dc5ba5'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    tools852=span('b852', 6, 10),     # b852's tools of b851 carried and set, the records tools' labels set
    tools853=span('b853', 4, 7),      # b853's price tool and its mend, its fourteen tools carried and set
    rest852=span('b852', 10, 11),     # b852's list of (3)(d), ferry scan, intake and readfirst, its events, defects, misses and step-zero banks
    rest853=span('b853', 7, 8),       # b853's the same
    eds852=span('b852', 11, 16),      # b852's keys and registry tools set, sixteen editions, the registry blocks, pushed
    eds853=span('b853', 8, 14),       # b853's the same, seven editions
    chk852=span('b852', 16, 20),      # b852's re-pin, builder, plan, refcompare and glossary banks and the search
    chk853=span('b853', 14, 16),      # b853's the same over the twenty
    sent852=span('b852', 41, 42),     # b852's (5)(d), 147 keys of group A
    sent853=span('b853', 35, 36),     # b853's (5)(d), 9 keys of group B
    gtool852=span('b852', 20, 21),    # b852's gate and reference compare set to the sixteen
    gtool853=span('b853', 16, 19),    # b853's gate needle set and set back, and the reference compare
    gates852=span('b852', 21, 37),    # b852's sixteen gate banks and reads by hand
    gates853=span('b853', 19, 26),    # b853's seven gate banks and reads by hand
    ent852=span('b852', 37, 41),      # b852's entry tool, thirteen entries, the question of (6)(e) and its wait, three entries, the maps
    ent853=span('b853', 26, 35),      # b853's entry tool and its seven entries, the maps
    err852=span('b852', 43, 46),      # b852's sixteen dated lines of ERRATA, its tool set
    err853=span('b853', 36, 39),      # b853's seven dated lines of ERRATA, pushed
    records852=span('b852', 47, 55),  # b852's records of (16), the kernels to the matters
    records853=span('b853', 39, 46),  # b853's records of (16), the kernels to the table of (16)(d)
    ledger852=span('b852', 55, 58),   # b852's ledger tool set, its [L1] and its read-back
    ledger853=span('b853', 46, 48),   # b853's [L1] and its banks
    close852=span('b852', 58, 61),    # b852's close tool set, the root's question and answer, to its closing page
    close853=span('b853', 48, 52),    # b853's close tool set, the scans, the root's question and answer, to its closing page
)
CHK = (('tools852', '90f81c65', 'f8d4ce9e'), ('tools853', '62505c42', 'c4287482'), ('rest852', 'f8d4ce9e', '85c7d33f'),
       ('rest853', 'c4287482', '86cca564'), ('eds852', '85c7d33f', '87cb5b3c'), ('eds853', '86cca564', '45ce4476'),
       ('chk852', '87cb5b3c', 'adc256c5'), ('chk853', '45ce4476', '8ab50244'), ('sent852', '68440230', 'f2116235'),
       ('sent853', '2d911c8e', 'b1f0aff4'), ('gtool852', 'adc256c5', '87076cc9'), ('gtool853', '8ab50244', '5952144d'),
       ('gates852', '87076cc9', 'a8a230c4'), ('gates853', '5952144d', '7ea47048'), ('ent852', 'a8a230c4', '68440230'),
       ('ent853', '7ea47048', '2d911c8e'), ('err852', '5a327160', '5fdd242d'), ('err853', 'b1f0aff4', '14b8b864'),
       ('records852', '1be3a166', '91333183'), ('records853', '14b8b864', '50794fb3'), ('ledger852', '91333183', '8f399022'),
       ('ledger853', '50794fb3', 'c5d80563'), ('close852', '8f399022', '6e12811e'), ('close853', 'c5d80563', '42fec7bf'))
for k, a_, b_ in CHK:
    assert LIKE[k]['ca'] == a_ and LIKE[k]['cb'] == b_, (k, LIKE[k])


def h(k, sc=1.0, w=0):
    return sc * (LIKE[k]['hx'] - w / 3600.0)


def larger(a, b):
    return round(max(a, b), 2)


CLOSE = larger(h('close852', 1.0, ROOT_WAIT_852), h('close853', 1.0, ROOT_WAIT_853))
TOOLS = larger(h('tools852'), h('tools853'))
REST_SZ = larger(h('rest852'), h('rest853'))
EDS_EST = larger(h('eds852', NKEYS / 164.0), h('eds853', NKEYS / 17.0))
CHECK = larger(h('chk852'), h('chk853'))
SENT = larger(h('sent852', NKEYS_C / 147.0), h('sent853', NKEYS_C / 9.0))
GT = larger(h('gtool852'), h('gtool853'))
GR_RATE = max(h('gates852') / 16.0, h('gates853') / 7.0)
GR = round(GR_RATE * NPAPERS, 2)
GATES = round(GT + GR, 2)
ENT_RATE = max(h('ent852', 1.0, QWAIT_852) / 16.0, h('ent853') / 7.0)
ENTRIES = round(ENT_RATE * NPAPERS, 2)
ERR = larger(h('err852', NPAPERS / 16.0), h('err853', NPAPERS / 7.0))
LEDGER = round(ERR + max(h('ledger852'), h('ledger853')), 2)
RECORDS = larger(h('records852'), h('records853'))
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
    return 'b852 %.2f by %.2f = %.2f, b853 %.2f by %.2f = %.2f' % (LIKE[k1]['h'], s1, h(k1, s1, w1), LIKE[k2]['h'], s2, h(k2, s2, w2))


L = []
L.append('b854 -- STEP ZERO, (R464)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b854_price.py, committed before its run, from the step rows of b852 and b853 ((3)(a), (b)),')
L.append('### each part the larger of b852`s span and b853`s span, each scaled to this act`s %d editions by %d keys where its part is a paper`s or a key`s; its json data/b854_price.json written by the same run.' % (NPAPERS, NKEYS))
L.append('### An estimate is the seat`s and printed so. THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it,' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### the root`s wait, the wait of (6)(e) and the hours paused at the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k in sorted(LIKE):
    L.append('  %-11s %s' % (k, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): the larger of b852`s and b853`s, each with its root`s wait apart; the root`s question before the closing page ((14))')
L.append('  b852: %.2f h less %d s = %.2f ; b853: %.2f h less %d s = %.2f ; THE PRICE %.2f h' % (
    LIKE['close852']['h'], ROOT_WAIT_852, h('close852', 1.0, ROOT_WAIT_852), LIKE['close853']['h'], ROOT_WAIT_853, h('close853', 1.0, ROOT_WAIT_853), CLOSE))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e): (4), THEN (5)(a) TO (c) AND (e), THEN (7), THEN (6), THEN (5)(d), THEN (9)`S ERRATA, THEN (16), THEN [L1]; EACH THE LARGER OF TWO')
L.append('  (2)(gv) SZ  THE %d TOOLS OF b853 CARRIED, SET AND RUN DRY, the records tool and its table of the rows beside the prints among them | %.2f h (%s)' % (NTOOLS, TOOLS, both('tools852', 1.0, 'tools853', 1.0)))
L.append('  (4)     C1  THE EDITIONS by the keys tool at %d keys in %d papers, written with their REGISTRY blocks, pushed and read back | %.2f h (%s)' % (NKEYS, NPAPERS, EDS_EST, both('eds852', NKEYS / 164.0, 'eds853', NKEYS / 17.0)))
L.append('  (5)(7)  C2  THE CHECKS OF (5)(a) TO (c) (re-pin, builder, reader`s scan) AND (e) (the twenty Glossaries) AND THE SEARCH OF (7) | %.2f h (%s)' % (CHECK, both('chk852', 1.0, 'chk853', 1.0)))
L.append('  (6)     C3  THE GATE TOOLS (%.2f h: %s) AND THE THIRTEEN GATES, each read by hand (%.2f h: the larger rate a paper, b852 %.3f, b853 %.3f, by %d), each read banked and pushed before the next is begun' % (
    GT, both('gtool852', 1.0, 'gtool853', 1.0), GR, h('gates852') / 16.0, h('gates853') / 7.0, NPAPERS))
L.append('  (6)     C3  THE ENTRIES, THE ONE QUESTION OF (6)(e) WHERE AN ITEM STANDS (its wait APART), THE MAPS REBUILT | %.2f h (the larger rate a paper, b852 %.3f with its wait of %d s apart, b853 %.3f, by %d)' % (
    ENTRIES, h('ent852', 1.0, QWAIT_852) / 16.0, QWAIT_852, h('ent853') / 7.0, NPAPERS))
L.append('  (5)(d)  C4  EACH SENTENCE AND CELL A KEY OF GROUP C WROTE SET BESIDE WHAT CARRIES IT, %d KEYS, BANKED AND PUSHED | %.2f h (%s)' % (NKEYS_C, SENT, both('sent852', NKEYS_C / 147.0, 'sent853', NKEYS_C / 9.0)))
L.append('  (9)     C4  THE THIRTEEN DATED LINES OF ERRATA AND THE REGISTRY ROWS, AND [L1] AFTER THE BANKS OF (16) | %.2f h (ERRATA %.2f: %s ; [L1] b852 %.2f, b853 %.2f)' % (
    LEDGER, ERR, both('err852', NPAPERS / 16.0, 'err853', NPAPERS / 7.0), LIKE['ledger852']['h'], LIKE['ledger853']['h']))
L.append('  (16)    C5  THE BANKS OF (R434)(4) TO (7) UNDER THIS ACT`S NAME AND THE TABLE OF (16)(d) | %.2f h (%s, the same twenty) ; THE LAST TABLE BEGUN, AS PRICED, AT HOUR %.2f' % (RECORDS, both('records852', 1.0, 'records853', 1.0), LAST_TABLE_AT))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO %.2f h (%s) ; THE TOOLS %.2f h ; NO LEFTOVERS AT PLACE-papers' % (SPENT, REST_SZ, both('rest852', 1.0, 'rest853', 1.0), TOOLS))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R464)(3)(a), (b), (c)): 8 hours of the clock from the opening row, the root`s wait and the wait of (6)(e) apart, each printed with its length, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 8 hours end at %s with no pause and both waits apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + the editions %.2f + the checks and search %.2f + the gates %.2f + the entries %.2f + (5)(d) %.2f + the ERRATA, registry and ledger %.2f + the records %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    SZ, EDS_EST, CHECK, GATES, ENTRIES, SENT, LEDGER, RECORDS, CLOSE, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 10 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, to %s' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and both waits apart; a pause or a wait moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE SHARES ((3)(c)): STEP ZERO WHOLE BEFORE COMPONENT 1 ; THE GATES THE PART AFTER THE EDITIONS, THE CHECKS OF (5)(a) TO (c) AND (e) AND THE SEARCH, AHEAD OF EVERY OTHER ; '
         'THE LAST GATE READ BEGUN BY HOUR %.2f, %s ; THE LAST TABLE OF (16) BEGUN BY HOUR %.2f, %s (the ruling`s hours 5 and 7 or the close`s hour %.2f, whichever is sooner); '
         'A GATE READ HAS NO DEFAULT: each of the thirteen is made, and where one is not begun by its hour the seat goes on to it and prints the hour; '
         'a table of (16) not banked by the hour the close must begin is printed as NOT READ WITH ITS CAUSE; a reading of (5)(d) not made by that hour is printed NOT READ WITH ITS CAUSE' % (
             LAST_GATE_BEGIN, at(LAST_GATE_BEGIN), LAST_TABLE_BEGIN, at(LAST_TABLE_BEGIN), BEGIN_CLOSE))
L.append('    THE PRICE`S OWN HOUR FOR THE LAST GATE READ: %.2f, %s -- %s' % (LAST_GATE_AT, at(LAST_GATE_AT), 'BEFORE THE RULING`S HOUR' if LAST_GATE_AT <= LAST_GATE_BEGIN else 'AFTER THE RULING`S HOUR: THE GATE IS GONE ON TO, ITS HOUR PRINTED, NO DEFAULT'))
L.append('    THE PRICE`S OWN HOUR FOR THE LAST TABLE OF (16): %.2f, %s -- %s' % (LAST_TABLE_AT, at(LAST_TABLE_AT), 'BEFORE THE RULING`S HOUR' if LAST_TABLE_AT <= LAST_TABLE_BEGIN else 'AFTER THE RULING`S HOUR: A TABLE MAY BE PRINTED AS NOT READ WITH ITS CAUSE'))
L.append('')
L.append('## THE TOOLCHAIN ((15)): no module built, no toolchain called, no file of a kernel edited ; THE DISPATCH CAP %d' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (the larger of b852`s and b853`s, the waits apart), BEGUN BY HOUR %.2f ; '
         'THE LAST GATE BEGUN BY HOUR %.2f (PRICED AT %.2f), NO DEFAULT ; THE LAST TABLE OF (16) BY HOUR %.2f (PRICED AT %.2f) ; THE SUM %.2f h AGAINST 8 h ; THE CEILING %.2f h ; BOTH WAITS APART ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (
             SPENT, CLOSE, BEGIN_CLOSE, LAST_GATE_BEGIN, LAST_GATE_AT, LAST_TABLE_BEGIN, LAST_TABLE_AT, LO, CEIL_TAKEN))
TXT = NL.join(L) + NL
# ### the json in b853's own keys (tools/b853_price.py), which the close tool reads (ceiling_taken_h, begin_close_h, last_gate_begin_h)
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED,
         like={k: dict((a, b) for a, b in v.items() if a != 'hx') for k, v in LIKE.items()},
         close_record=dict(price=CLOSE, root_wait_852_s=ROOT_WAIT_852, root_wait_853_s=ROOT_WAIT_853), begin_close_h=BEGIN_CLOSE,
         last_gate_begin_h=LAST_GATE_BEGIN, last_gate_priced_h=LAST_GATE_AT, gate_default=None,
         last_table_begin_h=LAST_TABLE_BEGIN, last_table_priced_h=LAST_TABLE_AT, tools_h=TOOLS, leftovers_h=0.0, editions_h=EDS_EST, check_h=CHECK,
         sentences_h=SENT, gates_h=GATES, entries_h=ENTRIES, ledger_h=LEDGER, records_h=RECORDS, rest_sz_h=REST_SZ,
         scales=dict(editions_852=NKEYS / 164.0, editions_853=NKEYS / 17.0, sentences_852=NKEYS_C / 147.0, sentences_853=NKEYS_C / 9.0,
                     gates_papers=NPAPERS, entries_papers=NPAPERS, errata_852=NPAPERS / 16.0, errata_853=NPAPERS / 7.0),
         waits_apart=['root', '(6)(e)'], sum_h=LO, dispatch_cap=DISPATCH_CAP)
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
print(TXT)
if sys.argv[1:] == ['write']:
    for name, body in (('b854_price.txt', TXT), ('b854_price.json', json.dumps(J, indent=1, ensure_ascii=False) + NL)):
        p = os.path.join(D, name)
        with io.open(p, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s %d bytes' % (name, len(body.encode('utf-8'))))
elif sys.argv[1:] != ['dry']:
    sys.exit('usage: dry|write')
