# -*- coding: utf-8 -*-
"""b848 step zero, (R458)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b847_price.py's form, priced from the step rows of b847 and of b824 as (3)(a) names (b847: nine editions by 34 keys, its page at
hour 3.63 with its waits apart; b824: the banks of the records, its page at hour 2.22, its records tool new there and mended twice). This
act holds 14 editions by 58 keys, 43 of groups A and H writing one line each (37 Status cells and six openings); its check of (5)(d) reads
the 37 names in the print of the build at v0.63 and the six openings whole, and its check of (5)(e) reads the twenty Glossaries. Part one
is priced as b847's spans scaled to this act by the factor printed beside each (the factors the seat's own); part two, the banks of (16),
as b824's span from its step zero's close to its matters banked, with the new table of (16)(d) priced apart by the seat. The close is
priced first, b847's close with its root's wait apart. Where the sum passes 8 hours, the sum is the ceiling, to 9 hours and no further,
with no miss entered ((3)(b)). The last gate read is begun by hour 4 and the last table of (16) by hour 6 ((3)(c)). The root's wait and
the wait of (6)(e) are set apart; no pause stands at this table. No module built, no toolchain called and no dispatch ((15)): the cap 0.
Writes data/b848_price.txt and data/b848_price.json, each new.

  python -X utf8 -u tools/b848_price.py dry|write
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
CEIL_MAX = 9.0
LAST_GATE_BY = 4.0
LAST_TABLE_BY = 6.0
PAUSED = 0.0
NPAPERS = 14
NKEYS = 58
NPROSE = 43
ROOT_WAIT_847 = 78          # ### b847's root's wait (data/b847_closing.txt :7); no question of its (6)(e) was put
TOOLS_SCALE = 1.3           # ### the seat's figure: b847's eleven tools carried and set, and b824's records tool carried with them
EDS_SCALE = 1.5             # ### the seat's figure: fourteen editions by 58 keys against nine by 34
CHK_SCALE = 1.8             # ### the seat's figure: 43 keys of groups A and H against 24, the print read for 37 names, six openings read whole
GATE_SCALE = 14.0 / 9.0     # ### fourteen gates against nine
ENT_SCALE = 14.0 / 9.0      # ### fourteen entries
LEDGER_SCALE = 14.0 / 9.0   # ### fourteen dated lines and registry blocks
REC_SCALE = 0.8             # ### the seat's figure: b824's records banks with its tool carried here and not new, its two mends not owed
TABLE_D = 1.0               # ### the seat's estimate: the new table of (16)(d), its reader new at this act, over the rows of the twenty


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


OPEN = rows('b848')[0]
assert OPEN['commit'].startswith('8f45538f'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    tools847=span('b847', 4, 5),      # b847's price tool, its eleven tools carried and set
    rest847=span('b847', 5, 6),       # b847's list of (3)(d), ferry scan, intake and readfirst
    eds847=span('b847', 6, 11),       # b847's keys and registry tools set, nine editions, the registry blocks and the editions bank
    chk847=span('b847', 11, 14),      # b847's re-pin reader, builder, plan tool set, the checks of (5) and the search of (7)
    gtool847=span('b847', 14, 15),    # b847's gate tool and reference compare set
    gates847=span('b847', 15, 24),    # b847's nine gate banks and reads by hand
    ent847=span('b847', 24, 35),      # b847's events of the gates, entry tool, the nine entries, the maps
    led847=span('b847', 35, 38),      # b847's [L1], nine dated lines of ERRATA, their banks and events
    rec847=span('b847', 38, 43),      # b847's root's question and answer, the close tool, the scans, to its closing page
    records824=span('b824', 5, 14),   # b824's records tool, the kernels, papers, monograph, relations, checks and matters banked
)
CHK = (('tools847', '0eea2c69', 'd870819a'), ('rest847', 'd870819a', 'd3828e59'), ('eds847', 'd3828e59', '488d2c36'),
       ('chk847', '488d2c36', '650831c2'), ('gtool847', '650831c2', '514118ef'), ('gates847', '514118ef', '7275e277'),
       ('ent847', '7275e277', 'b586c5c1'), ('led847', 'b586c5c1', '6eb723ac'), ('rec847', '6eb723ac', '73c3cb95'),
       ('records824', 'f4cc489f', 'e4bc5a7b'))
for k, a_, b_ in CHK:
    assert LIKE[k]['ca'] == a_ and LIKE[k]['cb'] == b_, (k, LIKE[k])


def pick(k, sc, w=0):
    return round(sc * (LIKE[k]['hx'] - w / 3600.0), 2)


CLOSE = pick('rec847', 1.0, ROOT_WAIT_847)
TOOLS = pick('tools847', TOOLS_SCALE)
REST_SZ = round(LIKE['rest847']['hx'], 2)
EDS_EST = pick('eds847', EDS_SCALE)
CHECK = pick('chk847', CHK_SCALE)
GT = pick('gtool847', 1.0)
GR = pick('gates847', GATE_SCALE)
GATES = round(GT + GR, 2)
ENTRIES = pick('ent847', ENT_SCALE)
LEDGER = pick('led847', LEDGER_SCALE)
REC_BANKS = pick('records824', REC_SCALE)
RECORDS = round(REC_BANKS + TABLE_D, 2)
DISPATCH_CAP = 0
SZ = round(SPENT + REST_SZ + TOOLS, 2)
BEFORE_GATES = round(SZ + EDS_EST + CHECK + GT, 2)
LAST_GATE_AT = round(BEFORE_GATES + GR * (NPAPERS - 1) / NPAPERS, 2)
BEFORE_REC = round(BEFORE_GATES + GR + ENTRIES + LEDGER, 2)
LAST_TABLE_AT = round(BEFORE_REC + REC_BANKS, 2)
LO = round(SZ + EDS_EST + CHECK + GATES + ENTRIES + LEDGER + RECORDS + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
LAST_GATE_BEGIN = min(LAST_GATE_BY, BEGIN_CLOSE)
LAST_TABLE_BEGIN = min(LAST_TABLE_BY, BEGIN_CLOSE)
L = []
L.append('b848 -- STEP ZERO, (R458)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b848_price.py, committed before its run, from the step rows of b847 and of b824 ((3)(a), (b)), each part of part one')
L.append('### b847`s span scaled to this act`s 14 editions by 58 keys, part two b824`s span; its json data/b848_price.json written by the same run.')
L.append('### An estimate is the seat`s and printed so. THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it,' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### the root`s wait, the wait of (6)(e) and the hours paused at the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k in sorted(LIKE):
    L.append('  %-10s %s' % (k, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): b847`s, with its root`s wait apart; the root`s question before the closing page ((14))')
L.append('  b847: %.2f h less %d s ; THE PRICE %.2f h' % (LIKE['rec847']['h'], ROOT_WAIT_847, CLOSE))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e): (4), THEN (5), THEN (7), THEN (6), THEN (9), THEN (16); EACH b847`S OR b824`S, SCALED')
L.append('  (2)(gd) SZ  THE CLOSE TOOL, THE LEDGER-LINES TOOL AND THE TOOL FOR ERRATA, with the eleven tools and the records tool carried, set and run dry | %.2f h (b847 %.2f by %.1f)' % (TOOLS, LIKE['tools847']['h'], TOOLS_SCALE))
L.append('  (4)    C1  THE EDITIONS by the keys tool at %d keys in %d papers, written with their REGISTRY blocks, pushed and read back | %.2f h (b847 %.2f by %.2f)' % (NKEYS, NPAPERS, EDS_EST, LIKE['eds847']['h'], EDS_SCALE))
L.append('  (5)(7) C2  THE FIVE CHECKS (re-pin, builder, reader`s scan, (5)(d) over %d keys of groups A and H, the print read for the 37 names, (5)(e) over the twenty Glossaries) AND THE SEARCH OF (7) | %.2f h (b847 %.2f by %.1f)' % (NPROSE, CHECK, LIKE['chk847']['h'], CHK_SCALE))
L.append('  (6)    C3  THE GATE TOOLS (%.2f h) AND THE FOURTEEN GATES in the order of part 2, the criterion paper, A Place to Stand and the Alpoge paper ahead where the hour presses, each read by hand (%.2f h: b847 %.2f by %.2f), each read pushed before the next | %.2f h ; THE LAST GATE READ BEGUN, AS PRICED, AT HOUR %.2f' % (GT, GR, LIKE['gates847']['h'], GATE_SCALE, GATES, LAST_GATE_AT))
L.append('  (6)    C3  THE ENTRIES, THE ONE QUESTION OF (6)(e) WHERE AN ITEM STANDS (its wait APART), THE MAPS REBUILT | %.2f h (b847 %.2f by %.2f)' % (ENTRIES, LIKE['ent847']['h'], ENT_SCALE))
L.append('  (9)    C4  THE FOURTEEN DATED LINES OF ERRATA AND THE REGISTRY ROWS, AND [L1] AFTER THE BANKS OF (16) | %.2f h (b847 %.2f by %.2f)' % (LEDGER, LIKE['led847']['h'], LEDGER_SCALE))
L.append('  (16)   C5  THE BANKS OF (R434)(4) TO (7) UNDER THIS ACT`S NAME (%.2f h: b824 %.2f by %.1f) AND THE TABLE OF (16)(d) (%.2f h, the seat`s estimate) | %.2f h ; THE LAST BANK BEFORE THE TABLE, AS PRICED, AT HOUR %.2f' % (REC_BANKS, LIKE['records824']['h'], REC_SCALE, TABLE_D, RECORDS, LAST_TABLE_AT))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO %.2f h ; THE TOOLS %.2f h' % (SPENT, REST_SZ, TOOLS))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R458)(3)(a), (b), (c)): 8 hours of the clock from the opening row, the root`s wait and the wait of (6)(e) apart, each printed with its length, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 8 hours end at %s with no pause and both waits apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + the editions %.2f + the checks and search %.2f + the gates %.2f + the entries %.2f + the ERRATA, registry and ledger %.2f + the records %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    SZ, EDS_EST, CHECK, GATES, ENTRIES, LEDGER, RECORDS, CLOSE, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 9 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, to %s' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and both waits apart; a pause or a wait moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE SHARES ((3)(c)): STEP ZERO WHOLE BEFORE COMPONENT 1 ; THE LAST GATE READ BEGUN BY HOUR %.2f, %s ; THE LAST TABLE OF (16) BEGUN BY HOUR %.2f, %s (the ruling`s hours 4 and 6 or the close`s hour %.2f, whichever is sooner); '
         'a paper whose gate read has not begun by its hour is carried to the next act by one line of the closing, its edition written and unaltered, its predecessor standing inside; '
         'a table of (16) not banked by the hour the close must begin is printed as NOT READ WITH ITS CAUSE; '
         'the order where the hour presses: the criterion paper, A Place to Stand and the Alpoge paper ahead of the others' % (
             LAST_GATE_BEGIN, at(LAST_GATE_BEGIN), LAST_TABLE_BEGIN, at(LAST_TABLE_BEGIN), BEGIN_CLOSE))
L.append('    THE PRICE`S OWN HOUR FOR THE LAST GATE READ: %.2f, %s -- %s' % (LAST_GATE_AT, at(LAST_GATE_AT), 'BEFORE THE RULING`S HOUR' if LAST_GATE_AT <= LAST_GATE_BEGIN else 'AFTER THE RULING`S HOUR: A PAPER MAY BE CARRIED BY THE DEFAULT, THE ORDER OF (3)(c) GOVERNING'))
L.append('    THE PRICE`S OWN HOUR FOR THE LAST TABLE OF (16): %.2f, %s -- %s' % (LAST_TABLE_AT, at(LAST_TABLE_AT), 'BEFORE THE RULING`S HOUR' if LAST_TABLE_AT <= LAST_TABLE_BEGIN else 'AFTER THE RULING`S HOUR: A TABLE MAY BE PRINTED AS NOT READ BY THE DEFAULT'))
L.append('')
L.append('## THE DISPATCH CAP ((15)): %d, no module built, no toolchain called and no dispatch sent' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (b847`s, the waits apart), BEGUN BY HOUR %.2f ; '
         'THE LAST GATE BEGUN BY HOUR %.2f (PRICED AT %.2f) ; THE LAST TABLE OF (16) BY HOUR %.2f (PRICED AT %.2f) ; THE SUM %.2f h AGAINST 8 h ; THE CEILING %.2f h ; BOTH WAITS APART ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (
             SPENT, CLOSE, BEGIN_CLOSE, LAST_GATE_BEGIN, LAST_GATE_AT, LAST_TABLE_BEGIN, LAST_TABLE_AT, LO, CEIL_TAKEN))
text = NL.join(L) + NL
for v in LIKE.values():
    v.pop('hx')
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         close_record=dict(price=CLOSE, b847=CLOSE, root_wait_847_s=ROOT_WAIT_847), begin_close_h=BEGIN_CLOSE,
         last_gate_begin_h=LAST_GATE_BEGIN, last_gate_priced_h=LAST_GATE_AT, last_table_begin_h=LAST_TABLE_BEGIN,
         last_table_priced_h=LAST_TABLE_AT, tools_h=TOOLS, editions_h=EDS_EST, check_h=CHECK, gates_h=GATES, entries_h=ENTRIES,
         ledger_h=LEDGER, records_h=RECORDS, records_banks_h=REC_BANKS, table_d_h=TABLE_D, rest_sz_h=REST_SZ,
         scales=dict(tools=TOOLS_SCALE, editions=EDS_SCALE, checks=CHK_SCALE, gates=GATE_SCALE, entries=ENT_SCALE, ledger=LEDGER_SCALE,
                     records=REC_SCALE),
         waits_apart=['root', '(6)(e)'], sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b848_price.txt', text), ('b848_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
