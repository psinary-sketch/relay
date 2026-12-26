# -*- coding: utf-8 -*-
"""b855 step zero, (R465)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b854_price.py's form, priced from the step rows of b853 and b854 as (3)(a) names (b853: seven editions by 17 keys, seven gates,
seven entries, the records made, its page at hour 4.66 with the waits apart; b854: thirteen editions by 38 keys, thirteen gates, thirteen
entries, the records made, its page at hour 5.04 with the waits apart), and from the seat's own estimate of (17), which no act before has
priced. This act holds seven editions by 18 keys of groups D and V, the checks of (5)(a) to (c) and (e), the search of (7), seven gates,
then (5)(d) over the 10 keys of group D by b847's scratch, the lines of ERRATA, the banks of the records over the twenty ((16)), the work of
(17) (the one question on the three kernels and its three commits and tags, the licence files listed, the trial of the printable copy and
the twenty copies, the folders of the deposit and their bank and check) and [L1]. EACH PART IS THE LARGER OF TWO PRICES: b853's span and
b854's span, each scaled to this act's count where its part is a paper's or a key's (the editions by keys, the gates and the entries by
papers, the ERRATA lines by papers, (5)(d) by keys of its group), unscaled where it is a fixed procedure or a walk of the twenty (the tools,
the checks and search, the records, the ledger line, the close). b854's gate tools were set inside its step zero and its checks, so its
span for them is nought and b853's governs. The close is priced first, the larger of b853's and b854's, each with its root's wait apart.
Where the sum passes 8 hours, the sum is the ceiling, to 10 hours and no further, with no miss entered ((3)(b)). The shares ((3)(c)): step
zero whole before component 1; the gates the part after the editions, the checks of (5)(a) to (c) and (e) and the search, ahead of every
other; the last gate read begun by hour 3, with no default; the last table of (16) begun by hour 5; (17) begun by hour 5.5. The root's wait,
the wait of (6)(e) and the wait of (17)(a) are set apart; no pause stands at this table. No module is built, no toolchain is called and no
dispatch is priced ((15)).
Writes data/b855_price.txt and data/b855_price.json, each new.

  python -X utf8 -u tools/b855_price.py dry|write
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
LAST_GATE_BY = 3.0
LAST_TABLE_BY = 5.0
DEPOSIT_BY = 5.5
PAUSED = 0.0
NPAPERS = 7
NKEYS = 18
NKEYS_D = 10
NTOOLS = 14
ROOT_WAIT_853 = 1329        # ### b853's root's wait (data/b853_closing.txt :7); b853 put no question of (6)(e)
ROOT_WAIT_854 = 336         # ### b854's root's wait (data/b854_closing.txt :7); b854 put no question of (6)(e)
# ### (17), the seat's own estimate ((3)(a): "the seat's table, priced from the step rows of b853 and b854 and from its own estimate of
# ### (17), governs"): the question on the three kernels with its three commits, tags, pushes and read-backs and the bank of the trees 0.60 h;
# ### the licence files listed 0.10 h; the trial of the printable copy and the twenty copies 0.50 h; the folders of the deposit, one a record,
# ### with their bank and its check 0.70 h. Its wait apart.
DEPOSIT_PARTS = (('kernels', 0.60), ('licences', 0.10), ('copies', 0.50), ('folders', 0.70))
DEPOSIT = round(sum(v for _, v in DEPOSIT_PARTS), 2)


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


OPEN = rows('b855')[0]
assert OPEN['commit'].startswith('7e8bb63a'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    tools853=span('b853', 4, 7),      # b853's price tool and its mend, its fourteen tools carried and set
    tools854=span('b854', 4, 6),      # b854's price tool, its fourteen tools carried and set
    rest853=span('b853', 7, 8),       # b853's list of (3)(d), ferry scan, intake and readfirst, its dry runs
    rest854=span('b854', 6, 7),       # b854's the same
    eds853=span('b853', 8, 14),       # b853's keys and registry tools set, seven editions, the registry blocks, pushed
    eds854=span('b854', 7, 13),       # b854's the same, thirteen editions
    chk853=span('b853', 14, 16),      # b853's re-pin, builder, plan, refcompare and glossary banks and the search
    chk854=span('b854', 13, 14),      # b854's the same over the twenty
    sent853=span('b853', 35, 36),     # b853's (5)(d), 9 keys of group B
    sent854=span('b854', 43, 44),     # b854's (5)(d), 24 keys of group C
    gtool853=span('b853', 16, 19),    # b853's gate needle set and set back, and the reference compare
    gtool854=span('b854', 14, 14),    # b854's gate tools set inside its step zero and its checks: nought
    gates853=span('b853', 19, 26),    # b853's seven gate banks and reads by hand
    gates854=span('b854', 14, 27),    # b854's thirteen gate banks and reads by hand
    ent853=span('b853', 26, 35),      # b853's entry tool and its seven entries, the maps
    ent854=span('b854', 27, 42),      # b854's entry tool and its thirteen entries, the maps
    err853=span('b853', 36, 39),      # b853's seven dated lines of ERRATA, pushed
    err854=span('b854', 44, 47),      # b854's thirteen dated lines of ERRATA, pushed
    records853=span('b853', 39, 46),  # b853's records of (16), the kernels to the table of (16)(d)
    records854=span('b854', 47, 54),  # b854's records of (16), the kernels to the table of (16)(d)
    ledger853=span('b853', 46, 48),   # b853's [L1] and its banks
    ledger854=span('b854', 54, 57),   # b854's ledger tool's needle, its [L1] and its banks
    close853=span('b853', 48, 52),    # b853's close tool set, the scans, the root's question and answer, to its closing page
    close854=span('b854', 57, 61),    # b854's events, the close tool set, the scans, the root's question and answer, to its closing page
)
CHK = (('tools853', '62505c42', 'c4287482'), ('tools854', '894e46e3', '9763c1f5'), ('rest853', 'c4287482', '86cca564'),
       ('rest854', '9763c1f5', '2665eefd'), ('eds853', '86cca564', '45ce4476'), ('eds854', '2665eefd', '83536dfe'),
       ('chk853', '45ce4476', '8ab50244'), ('chk854', '83536dfe', 'c9f74013'), ('sent853', '2d911c8e', 'b1f0aff4'),
       ('sent854', 'a36da364', 'cd213f9e'), ('gtool853', '8ab50244', '5952144d'), ('gtool854', 'c9f74013', 'c9f74013'),
       ('gates853', '5952144d', '7ea47048'), ('gates854', 'c9f74013', 'b720e6d5'), ('ent853', '7ea47048', '2d911c8e'),
       ('ent854', 'b720e6d5', '4ad60b36'), ('err853', 'b1f0aff4', '14b8b864'), ('err854', 'cd213f9e', 'a3c5cbae'),
       ('records853', '14b8b864', '50794fb3'), ('records854', 'a3c5cbae', '8d9b29ad'), ('ledger853', '50794fb3', 'c5d80563'),
       ('ledger854', '8d9b29ad', '81ffc600'), ('close853', 'c5d80563', '42fec7bf'), ('close854', '81ffc600', '54f472c4'))
for k, a_, b_ in CHK:
    assert LIKE[k]['ca'] == a_ and LIKE[k]['cb'] == b_, (k, LIKE[k])


def h(k, sc=1.0, w=0):
    return sc * (LIKE[k]['hx'] - w / 3600.0)


def larger(a, b):
    return round(max(a, b), 2)


CLOSE = larger(h('close853', 1.0, ROOT_WAIT_853), h('close854', 1.0, ROOT_WAIT_854))
TOOLS = larger(h('tools853'), h('tools854'))
REST_SZ = larger(h('rest853'), h('rest854'))
EDS_EST = larger(h('eds853', NKEYS / 17.0), h('eds854', NKEYS / 38.0))
CHECK = larger(h('chk853'), h('chk854'))
SENT = larger(h('sent853', NKEYS_D / 9.0), h('sent854', NKEYS_D / 24.0))
GT = larger(h('gtool853'), h('gtool854'))
GR_RATE = max(h('gates853') / 7.0, h('gates854') / 13.0)
GR = round(GR_RATE * NPAPERS, 2)
GATES = round(GT + GR, 2)
ENT_RATE = max(h('ent853') / 7.0, h('ent854') / 13.0)
ENTRIES = round(ENT_RATE * NPAPERS, 2)
ERR = larger(h('err853', NPAPERS / 7.0), h('err854', NPAPERS / 13.0))
LEDGER = round(ERR + max(h('ledger853'), h('ledger854')), 2)
RECORDS = larger(h('records853'), h('records854'))
DISPATCH_CAP = 0
SZ = round(SPENT + REST_SZ + TOOLS, 2)
BEFORE_GATES = round(SZ + EDS_EST + CHECK + GT, 2)
LAST_GATE_AT = round(BEFORE_GATES + GR * (NPAPERS - 1) / NPAPERS, 2)
AFTER_ERRATA = round(BEFORE_GATES + GR + ENTRIES + SENT + ERR, 2)
LAST_TABLE_AT = round(AFTER_ERRATA + RECORDS * 0.85, 2)
DEPOSIT_AT = round(AFTER_ERRATA + RECORDS, 2)
LO = round(SZ + EDS_EST + CHECK + GATES + ENTRIES + SENT + LEDGER + RECORDS + DEPOSIT + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
LAST_GATE_BEGIN = min(LAST_GATE_BY, BEGIN_CLOSE)
LAST_TABLE_BEGIN = min(LAST_TABLE_BY, BEGIN_CLOSE)
DEPOSIT_BEGIN = min(DEPOSIT_BY, BEGIN_CLOSE)


def both(k1, s1, k2, s2, w1=0, w2=0):
    return 'b853 %.2f by %.2f = %.2f, b854 %.2f by %.2f = %.2f' % (LIKE[k1]['h'], s1, h(k1, s1, w1), LIKE[k2]['h'], s2, h(k2, s2, w2))


L = []
L.append('b855 -- STEP ZERO, (R465)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS AND THE SEAT`S ESTIMATE OF (17), THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b855_price.py, committed before its run, from the step rows of b853 and b854 ((3)(a), (b)),')
L.append('### each part the larger of b853`s span and b854`s span, each scaled to this act`s %d editions by %d keys where its part is a paper`s or a key`s; (17) by the seat`s own estimate; its json data/b855_price.json written by the same run.' % (NPAPERS, NKEYS))
L.append('### An estimate is the seat`s and printed so. THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it,' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### the root`s wait, the wait of (6)(e), the wait of (17)(a) and the hours paused at the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k in sorted(LIKE):
    L.append('  %-11s %s' % (k, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): the larger of b853`s and b854`s, each with its root`s wait apart; the root`s question before the closing page ((14))')
L.append('  b853: %.2f h less %d s = %.2f ; b854: %.2f h less %d s = %.2f ; THE PRICE %.2f h' % (
    LIKE['close853']['h'], ROOT_WAIT_853, h('close853', 1.0, ROOT_WAIT_853), LIKE['close854']['h'], ROOT_WAIT_854, h('close854', 1.0, ROOT_WAIT_854), CLOSE))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e): (4), THEN (5)(a) TO (c) AND (e), THEN (7), THEN (6), THEN (5)(d), THEN (9)`S ERRATA, THEN (16), THEN (17), THEN [L1]; EACH THE LARGER OF TWO, (17) THE SEAT`S ESTIMATE')
L.append('  (2)(gy) SZ  THE %d TOOLS OF b854 CARRIED, SET AND RUN DRY, the records tool and its table of the rows beside the prints among them, and the tool of (17) written | %.2f h (%s)' % (NTOOLS, TOOLS, both('tools853', 1.0, 'tools854', 1.0)))
L.append('  (4)     C1  THE EDITIONS by the keys tool at %d keys in %d papers, written with their REGISTRY blocks, pushed and read back | %.2f h (%s)' % (NKEYS, NPAPERS, EDS_EST, both('eds853', NKEYS / 17.0, 'eds854', NKEYS / 38.0)))
L.append('  (5)(7)  C2  THE CHECKS OF (5)(a) TO (c) (re-pin, builder, reader`s scan) AND (e) (the twenty Glossaries) AND THE SEARCH OF (7) | %.2f h (%s)' % (CHECK, both('chk853', 1.0, 'chk854', 1.0)))
L.append('  (6)     C3  THE GATE TOOLS (%.2f h: %s) AND THE SEVEN GATES, each read by hand (%.2f h: the larger rate a paper, b853 %.3f, b854 %.3f, by %d), each read banked and pushed before the next is begun' % (
    GT, both('gtool853', 1.0, 'gtool854', 1.0), GR, h('gates853') / 7.0, h('gates854') / 13.0, NPAPERS))
L.append('  (6)     C3  THE ENTRIES, THE ONE QUESTION OF (6)(e) WHERE AN ITEM STANDS (its wait APART), THE MAPS REBUILT | %.2f h (the larger rate a paper, b853 %.3f, b854 %.3f, by %d)' % (
    ENTRIES, h('ent853') / 7.0, h('ent854') / 13.0, NPAPERS))
L.append('  (5)(d)  C3  EACH SENTENCE AND CELL A KEY OF GROUP D WROTE SET BESIDE WHAT CARRIES IT, %d KEYS, BANKED AND PUSHED | %.2f h (%s)' % (NKEYS_D, SENT, both('sent853', NKEYS_D / 9.0, 'sent854', NKEYS_D / 24.0)))
L.append('  (9)     C4  THE SEVEN DATED LINES OF ERRATA AND THE REGISTRY ROWS, AND [L1] AFTER (17) | %.2f h (ERRATA %.2f: %s ; [L1] b853 %.2f, b854 %.2f)' % (
    LEDGER, ERR, both('err853', NPAPERS / 7.0, 'err854', NPAPERS / 13.0), LIKE['ledger853']['h'], LIKE['ledger854']['h']))
L.append('  (16)    C5  THE BANKS OF (R434)(4) TO (7) UNDER THIS ACT`S NAME AND THE TABLE OF (16)(d) | %.2f h (%s, the same twenty) ; THE LAST TABLE BEGUN, AS PRICED, AT HOUR %.2f' % (RECORDS, both('records853', 1.0, 'records854', 1.0), LAST_TABLE_AT))
L.append('  (17)    C5A THE DEPOSIT MADE READY, THE SEAT`S ESTIMATE, its question`s wait APART | %.2f h (%s) ; BEGUN, AS PRICED, AT HOUR %.2f' % (DEPOSIT, ', '.join('%s %.2f' % kv for kv in DEPOSIT_PARTS), DEPOSIT_AT))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO %.2f h (%s) ; THE TOOLS %.2f h ; NO LEFTOVERS AT PLACE-papers' % (SPENT, REST_SZ, both('rest853', 1.0, 'rest854', 1.0), TOOLS))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R465)(3)(a), (b), (c)): 8 hours of the clock from the opening row, the root`s wait and the waits of (6)(e) and (17)(a) apart, each printed with its length, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 8 hours end at %s with no pause and the waits apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + the editions %.2f + the checks and search %.2f + the gates %.2f + the entries %.2f + (5)(d) %.2f + the ERRATA, registry and ledger %.2f + the records %.2f + (17) %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    SZ, EDS_EST, CHECK, GATES, ENTRIES, SENT, LEDGER, RECORDS, DEPOSIT, CLOSE, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 10 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, to %s' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and the waits apart; a pause or a wait moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE SHARES ((3)(c)): STEP ZERO WHOLE BEFORE COMPONENT 1 ; THE GATES THE PART AFTER THE EDITIONS, THE CHECKS OF (5)(a) TO (c) AND (e) AND THE SEARCH, AHEAD OF EVERY OTHER ; '
         'THE LAST GATE READ BEGUN BY HOUR %.2f, %s ; THE LAST TABLE OF (16) BEGUN BY HOUR %.2f, %s ; (17) BEGUN BY HOUR %.2f, %s (the ruling`s hours 3, 5 and 5.5 or the close`s hour %.2f, whichever is sooner); '
         'A GATE READ HAS NO DEFAULT: each of the seven is made, and where one is not begun by its hour the seat goes on to it and prints the hour; '
         'a table of (16) not banked by the hour the close must begin is printed as NOT READ WITH ITS CAUSE; a reading of (5)(d) not made by that hour is printed NOT READ WITH ITS CAUSE; '
         'a folder of (17)(d) not made by that hour is printed NOT MADE WITH ITS CAUSE' % (
             LAST_GATE_BEGIN, at(LAST_GATE_BEGIN), LAST_TABLE_BEGIN, at(LAST_TABLE_BEGIN), DEPOSIT_BEGIN, at(DEPOSIT_BEGIN), BEGIN_CLOSE))
L.append('    THE PRICE`S OWN HOUR FOR THE LAST GATE READ: %.2f, %s -- %s' % (LAST_GATE_AT, at(LAST_GATE_AT), 'BEFORE THE RULING`S HOUR' if LAST_GATE_AT <= LAST_GATE_BEGIN else 'AFTER THE RULING`S HOUR: THE GATE IS GONE ON TO, ITS HOUR PRINTED, NO DEFAULT'))
L.append('    THE PRICE`S OWN HOUR FOR THE LAST TABLE OF (16): %.2f, %s -- %s' % (LAST_TABLE_AT, at(LAST_TABLE_AT), 'BEFORE THE RULING`S HOUR' if LAST_TABLE_AT <= LAST_TABLE_BEGIN else 'AFTER THE RULING`S HOUR: A TABLE MAY BE PRINTED AS NOT READ WITH ITS CAUSE'))
L.append('    THE PRICE`S OWN HOUR FOR (17): %.2f, %s -- %s' % (DEPOSIT_AT, at(DEPOSIT_AT), 'BEFORE THE RULING`S HOUR' if DEPOSIT_AT <= DEPOSIT_BEGIN else 'AFTER THE RULING`S HOUR: A FOLDER MAY BE PRINTED AS NOT MADE WITH ITS CAUSE'))
L.append('')
L.append('## THE TOOLCHAIN ((15)): no module built, no toolchain called, no Lean file of a kernel edited ; THE DISPATCH CAP %d' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (the larger of b853`s and b854`s, the waits apart), BEGUN BY HOUR %.2f ; '
         'THE LAST GATE BEGUN BY HOUR %.2f (PRICED AT %.2f), NO DEFAULT ; THE LAST TABLE OF (16) BY HOUR %.2f (PRICED AT %.2f) ; (17) BY HOUR %.2f (PRICED AT %.2f, %.2f h THE SEAT`S ESTIMATE) ; THE SUM %.2f h AGAINST 8 h ; THE CEILING %.2f h ; THE WAITS APART ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (
             SPENT, CLOSE, BEGIN_CLOSE, LAST_GATE_BEGIN, LAST_GATE_AT, LAST_TABLE_BEGIN, LAST_TABLE_AT, DEPOSIT_BEGIN, DEPOSIT_AT, DEPOSIT, LO, CEIL_TAKEN))
TXT = NL.join(L) + NL
# ### the json in b854's own keys (tools/b854_price.py), which the close tool reads (ceiling_taken_h, begin_close_h, last_gate_begin_h)
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED,
         like={k: dict((a, b) for a, b in v.items() if a != 'hx') for k, v in LIKE.items()},
         close_record=dict(price=CLOSE, root_wait_853_s=ROOT_WAIT_853, root_wait_854_s=ROOT_WAIT_854), begin_close_h=BEGIN_CLOSE,
         last_gate_begin_h=LAST_GATE_BEGIN, last_gate_priced_h=LAST_GATE_AT, gate_default=None,
         last_table_begin_h=LAST_TABLE_BEGIN, last_table_priced_h=LAST_TABLE_AT, deposit_begin_h=DEPOSIT_BEGIN, deposit_priced_h=DEPOSIT_AT,
         deposit_h=DEPOSIT, deposit_parts=dict(DEPOSIT_PARTS), tools_h=TOOLS, leftovers_h=0.0, editions_h=EDS_EST, check_h=CHECK,
         sentences_h=SENT, gates_h=GATES, entries_h=ENTRIES, ledger_h=LEDGER, records_h=RECORDS, rest_sz_h=REST_SZ,
         scales=dict(editions_853=NKEYS / 17.0, editions_854=NKEYS / 38.0, sentences_853=NKEYS_D / 9.0, sentences_854=NKEYS_D / 24.0,
                     gates_papers=NPAPERS, entries_papers=NPAPERS, errata_853=NPAPERS / 7.0, errata_854=NPAPERS / 13.0),
         waits_apart=['root', '(6)(e)', '(17)(a)'], sum_h=LO, dispatch_cap=DISPATCH_CAP)
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
print(TXT)
if sys.argv[1:] == ['write']:
    for name, body in (('b855_price.txt', TXT), ('b855_price.json', json.dumps(J, indent=1, ensure_ascii=False) + NL)):
        p = os.path.join(D, name)
        with io.open(p, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s %d bytes' % (name, len(body.encode('utf-8'))))
elif sys.argv[1:] != ['dry']:
    sys.exit('usage: dry|write')
