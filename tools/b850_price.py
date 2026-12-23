# -*- coding: utf-8 -*-
"""b850 step zero, (R460)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b849_price.py's form, priced from the step rows of b849 as (3)(a) names (b849: one registered run, twelve editions by 50 keys, four
prints and the banks of the records made again, its page at hour 6.71 with its two waits apart). This act holds five editions by 15 keys
of groups M and V, the five checks of (5), the search of (7), five gates, the lines of ERRATA, the banks of the records over the twenty
((16)) and [L1]; no run and no prints. Each part is b849's span scaled to this act by the factor printed beside it (the factors the seat's
own). The close is priced first, b849's with its root's wait apart. Where the sum passes 5 hours, the sum is the ceiling, to 6 hours and no
further, with no miss entered ((3)(b)). The shares ((3)(c)): step zero whole before component 1; the last gate read begun by hour 2; the
last table of (16) begun by hour 4. The root's wait and the wait of (6)(e) are set apart; no pause stands at this table. No module is
built, no toolchain is called and no dispatch is priced ((15)).
Writes data/b850_price.txt and data/b850_price.json, each new.

  python -X utf8 -u tools/b850_price.py dry|write
"""
import datetime as DT
import io
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
NL = '\n'
CEIL = 5.0
CEIL_MAX = 6.0
LAST_GATE_BY = 2.0
LAST_TABLE_BY = 4.0
PAUSED = 0.0
NPAPERS = 5
NKEYS = 15
ROOT_WAIT_849 = 1101        # ### b849's root's wait (data/b849_closing.txt :7)
Q_WAIT_849 = 314            # ### b849's wait for the answer to its one question of (6)(e) (data/b849_closing.txt :7), inside its entries' span
TOOLS_SCALE = 0.8           # ### the seat's figure: b849's tools carried and set, without the run's and the prints' tools
EDS_SCALE = 0.45            # ### the seat's figure: five editions by 15 keys against twelve by 50, one part 2 and no part 3
CHK_SCALE = 0.6             # ### the seat's figure: the five checks over five editions and the fifteen that stand, (5)(d) over 15 keys against 37
GATE_SCALE = 1.0            # ### a gate of b849's a paper, five gates against twelve
ENT_SCALE = 5.0 / 12.0      # ### five entries against twelve, b849's question's wait taken out first
LEDGER_SCALE = 5.0 / 12.0   # ### five dated lines and registry blocks against twelve, no line of FINDINGS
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


OPEN = rows('b850')[0]
assert OPEN['commit'].startswith('9d9f6608'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    tools849=span('b849', 4, 5),      # b849's price tool, its fourteen tools carried and the records tool set
    rest849=span('b849', 5, 6),       # b849's list of (3)(d), ferry scan, intake and readfirst
    eds849=span('b849', 10, 15),      # b849's keys tool set, twelve editions, the registry blocks and their banks (after its run's bank)
    chk849=span('b849', 15, 22),      # b849's re-pin reader, builder, plan tool set, the checks of (5) and the search of (7)
    gtool849=span('b849', 22, 24),    # b849's gate tool and reference compare set, and the compare bank
    gates849=span('b849', 24, 36),    # b849's twelve gate banks and reads by hand
    ent849=span('b849', 36, 50),      # b849's entry tool, the twelve entries and its one question of (6)(e)
    led849=span('b849', 50, 52),      # b849's twelve dated lines of ERRATA and their bank
    records849=span('b849', 53, 61),  # b849's table tool set, the kernels, papers, monograph, relations, checks, matters, the table of (16)(d)
    ledger849=span('b849', 61, 65),   # b849's ledger tool set, its [L1] and its read-back
    rec849=span('b849', 65, 69),      # b849's close tool set, the root's question and answer, the scans, to its closing page
)
CHK = (('tools849', '5ea6e428', '4d9394b2'), ('rest849', '4d9394b2', '1e66a4ea'), ('eds849', '0c1ab65d', '42ac0372'),
       ('chk849', '42ac0372', 'c6bf6cec'), ('gtool849', 'c6bf6cec', '66387c7e'), ('gates849', '66387c7e', '675ff9d5'),
       ('ent849', '675ff9d5', '13869252'), ('led849', '13869252', '7ebdee82'), ('records849', 'a749636b', '13a91cad'),
       ('ledger849', '13a91cad', '15f450e1'), ('rec849', '15f450e1', '4cef2511'))
for k, a_, b_ in CHK:
    assert LIKE[k]['ca'] == a_ and LIKE[k]['cb'] == b_, (k, LIKE[k])


def pick(k, sc, w=0):
    return round(sc * (LIKE[k]['hx'] - w / 3600.0), 2)


CLOSE = pick('rec849', 1.0, ROOT_WAIT_849)
TOOLS = pick('tools849', TOOLS_SCALE)
REST_SZ = round(LIKE['rest849']['hx'], 2)
EDS_EST = pick('eds849', EDS_SCALE)
CHECK = pick('chk849', CHK_SCALE)
GT = pick('gtool849', 1.0)
GR = pick('gates849', GATE_SCALE * NPAPERS / 12.0)
GATES = round(GT + GR, 2)
ENTRIES = pick('ent849', ENT_SCALE, Q_WAIT_849)
LEDGER = round(pick('led849', LEDGER_SCALE) + pick('ledger849', 1.0), 2)
RECORDS = pick('records849', REC_SCALE)
DISPATCH_CAP = 0
SZ = round(SPENT + REST_SZ + TOOLS, 2)
BEFORE_GATES = round(SZ + EDS_EST + CHECK + GT, 2)
LAST_GATE_AT = round(BEFORE_GATES + GR * (NPAPERS - 1) / NPAPERS, 2)
AFTER_ERRATA = round(BEFORE_GATES + GR + ENTRIES + pick('led849', LEDGER_SCALE), 2)
LAST_TABLE_AT = round(AFTER_ERRATA + RECORDS * 0.85, 2)
LO = round(SZ + EDS_EST + CHECK + GATES + ENTRIES + LEDGER + RECORDS + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
LAST_GATE_BEGIN = min(LAST_GATE_BY, BEGIN_CLOSE)
LAST_TABLE_BEGIN = min(LAST_TABLE_BY, BEGIN_CLOSE)
L = []
L.append('b850 -- STEP ZERO, (R460)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b850_price.py, committed before its run, from the step rows of b849 ((3)(a), (b)),')
L.append('### each part b849`s span scaled to this act`s %d editions by %d keys; its json data/b850_price.json written by the same run.' % (NPAPERS, NKEYS))
L.append('### An estimate is the seat`s and printed so. THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it,' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### the root`s wait, the wait of (6)(e) and the hours paused at the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k in sorted(LIKE):
    L.append('  %-10s %s' % (k, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): b849`s, with its root`s wait apart; the root`s question before the closing page ((14))')
L.append('  b849: %.2f h less %d s ; THE PRICE %.2f h' % (LIKE['rec849']['h'], ROOT_WAIT_849, CLOSE))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e): (4), THEN (5), THEN (7), THEN (6), THEN (9), THEN (16); EACH b849`S, SCALED')
L.append('  (2)(gj) SZ  THE CLOSE TOOL, THE LEDGER-LINES TOOL AND THE TOOL FOR ERRATA, with the tools and the records tool carried, set and run dry | %.2f h (b849 %.2f by %.1f)' % (TOOLS, LIKE['tools849']['h'], TOOLS_SCALE))
L.append('  (4)    C1  THE EDITIONS by the keys tool at %d keys in %d papers, written with their REGISTRY blocks, pushed and read back | %.2f h (b849 %.2f by %.2f)' % (NKEYS, NPAPERS, EDS_EST, LIKE['eds849']['h'], EDS_SCALE))
L.append('  (5)(7) C2  THE FIVE CHECKS (re-pin, builder, reader`s scan, (5)(d) over the keys of groups M and V, (5)(e) over the twenty Glossaries) AND THE SEARCH OF (7) | %.2f h (b849 %.2f by %.1f)' % (CHECK, LIKE['chk849']['h'], CHK_SCALE))
L.append('  (6)    C3  THE GATE TOOLS (%.2f h) AND THE FIVE GATES in the order of part 2, A Place to Stand and Invariance Barriers ahead where the hour presses, each read by hand (%.2f h: b849 %.2f by %.2f a paper), each read pushed before the next | %.2f h ; THE LAST GATE READ BEGUN, AS PRICED, AT HOUR %.2f' % (GT, GR, LIKE['gates849']['h'], GATE_SCALE, GATES, LAST_GATE_AT))
L.append('  (6)    C3  THE ENTRIES, THE ONE QUESTION OF (6)(e) WHERE AN ITEM STANDS (its wait APART), THE MAPS REBUILT | %.2f h (b849 %.2f less %d s by %.2f)' % (ENTRIES, LIKE['ent849']['h'], Q_WAIT_849, ENT_SCALE))
L.append('  (9)    C4  THE FIVE DATED LINES OF ERRATA AND THE REGISTRY ROWS, AND [L1] AFTER THE BANKS OF (16) | %.2f h (b849 %.2f by %.2f and %.2f)' % (LEDGER, LIKE['led849']['h'], LEDGER_SCALE, LIKE['ledger849']['h']))
L.append('  (16)   C5  THE BANKS OF (R434)(4) TO (7) UNDER THIS ACT`S NAME AND THE TABLE OF (16)(d) | %.2f h (b849 %.2f by %.1f) ; THE LAST TABLE BEGUN, AS PRICED, AT HOUR %.2f' % (RECORDS, LIKE['records849']['h'], REC_SCALE, LAST_TABLE_AT))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO %.2f h ; THE TOOLS %.2f h' % (SPENT, REST_SZ, TOOLS))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R460)(3)(a), (b), (c)): 5 hours of the clock from the opening row, the root`s wait and the wait of (6)(e) apart, each printed with its length, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 5 hours end at %s with no pause and both waits apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + the editions %.2f + the checks and search %.2f + the gates %.2f + the entries %.2f + the ERRATA, registry and ledger %.2f + the records %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    SZ, EDS_EST, CHECK, GATES, ENTRIES, LEDGER, RECORDS, CLOSE, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 6 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, to %s' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and both waits apart; a pause or a wait moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE SHARES ((3)(c)): STEP ZERO WHOLE BEFORE COMPONENT 1 ; THE LAST GATE READ BEGUN BY HOUR %.2f, %s ; THE LAST TABLE OF (16) BEGUN BY HOUR %.2f, %s (the ruling`s hours 2 and 4 or the close`s hour %.2f, whichever is sooner); '
         'a paper whose gate read has not begun by its hour is carried to the next act by one line of the closing, its edition written and unaltered, its predecessor standing inside; '
         'a table of (16) not banked by the hour the close must begin is printed as NOT READ WITH ITS CAUSE; '
         'the order where the hour presses: A Place to Stand and Invariance Barriers in Analytic Number Theory ahead of the others' % (
             LAST_GATE_BEGIN, at(LAST_GATE_BEGIN), LAST_TABLE_BEGIN, at(LAST_TABLE_BEGIN), BEGIN_CLOSE))
L.append('    THE PRICE`S OWN HOUR FOR THE LAST GATE READ: %.2f, %s -- %s' % (LAST_GATE_AT, at(LAST_GATE_AT), 'BEFORE THE RULING`S HOUR' if LAST_GATE_AT <= LAST_GATE_BEGIN else 'AFTER THE RULING`S HOUR: A PAPER MAY BE CARRIED BY THE DEFAULT, THE ORDER OF (3)(c) GOVERNING'))
L.append('    THE PRICE`S OWN HOUR FOR THE LAST TABLE OF (16): %.2f, %s -- %s' % (LAST_TABLE_AT, at(LAST_TABLE_AT), 'BEFORE THE RULING`S HOUR' if LAST_TABLE_AT <= LAST_TABLE_BEGIN else 'AFTER THE RULING`S HOUR: A TABLE MAY BE PRINTED AS NOT READ BY THE DEFAULT'))
L.append('')
L.append('## THE TOOLCHAIN ((15)): no module built, no toolchain called, no file of a kernel edited ; THE DISPATCH CAP %d' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (b849`s, the waits apart), BEGUN BY HOUR %.2f ; '
         'THE LAST GATE BEGUN BY HOUR %.2f (PRICED AT %.2f) ; THE LAST TABLE OF (16) BY HOUR %.2f (PRICED AT %.2f) ; THE SUM %.2f h AGAINST 5 h ; THE CEILING %.2f h ; BOTH WAITS APART ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (
             SPENT, CLOSE, BEGIN_CLOSE, LAST_GATE_BEGIN, LAST_GATE_AT, LAST_TABLE_BEGIN, LAST_TABLE_AT, LO, CEIL_TAKEN))
text = NL.join(L) + NL
for v in LIKE.values():
    v.pop('hx')
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         close_record=dict(price=CLOSE, b849=CLOSE, root_wait_849_s=ROOT_WAIT_849), begin_close_h=BEGIN_CLOSE,
         last_gate_begin_h=LAST_GATE_BEGIN, last_gate_priced_h=LAST_GATE_AT,
         last_table_begin_h=LAST_TABLE_BEGIN, last_table_priced_h=LAST_TABLE_AT, tools_h=TOOLS, editions_h=EDS_EST, check_h=CHECK, gates_h=GATES,
         entries_h=ENTRIES, ledger_h=LEDGER, records_h=RECORDS, rest_sz_h=REST_SZ,
         scales=dict(tools=TOOLS_SCALE, editions=EDS_SCALE, checks=CHK_SCALE, gates=GATE_SCALE, entries=ENT_SCALE, ledger=LEDGER_SCALE,
                     records=REC_SCALE),
         waits_apart=['root', '(6)(e)'], sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b850_price.txt', text), ('b850_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
