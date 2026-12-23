# -*- coding: utf-8 -*-
"""b849 step zero, (R459)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b848_price.py's form, priced from the step rows of b848 and of b847 and from the routes of (18) as (3)(a) names (b848: fourteen
editions by 58 keys, the banks of the records made again, its page at hour 6.68 with its root's wait apart). This act holds one registered
run ((17)), 12 editions by 50 keys or 49 by the verdict, most of whose keys write a sentence of a body (the check of (5)(d) reading them at
more length than b848 read a cell), four prints ((18)) and the records made again ((16)). Each part is b848's span scaled to this act by the
factor printed beside it (the factors the seat's own); the run of (17) and the prints of (18) priced apart by the seat from b787's run and
from the routes read at step zero (the kernels' own builds at the tags, standing; a trace check that builds nothing, then the tag's check
file at SIDE-explicit-formula v0.63 and one check file of the relay's at SIDE-kernel v1.12). The close is priced first, b848's with its
root's wait apart. Where the sum passes 9 hours, the sum is the ceiling, to 10 hours and no further, with no miss entered ((3)(b)). The
shares ((3)(c)): the run of (17) banked before the keys' dry run; the last gate read begun by hour 5; the bank of (18) committed by hour 6;
the last table of (16) begun by hour 7. The root's wait and the wait of (6)(e) are set apart; no pause stands at this table. No module is
built for a tag; a toolchain is called for the prints of (18) alone, at most two calls a name's kernel, no dispatch priced.
Writes data/b849_price.txt and data/b849_price.json, each new.

  python -X utf8 -u tools/b849_price.py dry|write
"""
import datetime as DT
import io
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
NL = '\n'
CEIL = 9.0
CEIL_MAX = 10.0
LAST_GATE_BY = 5.0
PRINTS_BY = 6.0
LAST_TABLE_BY = 7.0
PAUSED = 0.0
NPAPERS = 12
NKEYS = '50 or 49'
ROOT_WAIT_848 = 262         # ### b848's root's wait (data/b848_closing.txt :7); no question of its (6)(e) was put
TOOLS_SCALE = 1.2           # ### the seat's figure: b848's tools carried and set, with the run's script and the five-part check of b847 carried
EDS_SCALE = 1.2             # ### the seat's figure: twelve editions by 50 keys against fourteen by 58, two files of part 3 and its verdict
CHK_SCALE = 2.0             # ### the seat's figure: 46 keys of groups F, G and Q read beside what carries each in five parts, against 43 cells
GATE_SCALE = 1.3            # ### the seat's figure: twelve gates against fourteen, each read of a body sentence with its neighbours
ENT_SCALE = 12.0 / 14.0     # ### twelve entries
LEDGER_SCALE = 1.0          # ### twelve dated lines and registry blocks, one line of FINDINGS beside them
REC_SCALE = 0.6             # ### the seat's figure: b848's records banks with its tool carried and its five mends not owed
RUN17 = 0.60                # ### the seat's estimate: the registration alone, its definitions, the script from b787's, its run (b787's like ran in minutes), its bank
PRINTS18 = 0.50             # ### the seat's estimate: the trace checks, the check file at v0.63 and the one name at v1.12, the bank of (18)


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


OPEN = rows('b849')[0]
assert OPEN['commit'].startswith('069067eb'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    tools848=span('b848', 4, 5),      # b848's price tool, its eleven tools and the records tool carried and set
    rest848=span('b848', 5, 6),       # b848's list of (3)(d), ferry scan, intake and readfirst
    eds848=span('b848', 6, 11),       # b848's keys and registry tools set, fourteen editions, the registry blocks and the editions bank
    chk848=span('b848', 11, 17),      # b848's re-pin reader, builder, plan tool set, the checks of (5) and the search of (7)
    gtool848=span('b848', 17, 18),    # b848's gate tool and reference compare set
    gates848=span('b848', 18, 32),    # b848's fourteen gate banks and reads by hand
    ent848=span('b848', 32, 49),      # b848's events of the gates, entry tool, the fourteen entries
    led848=span('b848', 49, 51),      # b848's fourteen dated lines of ERRATA and their bank
    records848=span('b848', 51, 64),  # b848's records tool mended five times, the kernels, papers, monograph, relations, checks, matters, the table of (16)(d)
    ledger848=span('b848', 65, 69),   # b848's ledger tool set, its [L1] and its read-back
    rec848=span('b848', 69, 75),      # b848's close tool set, the root's question and answer, the scans, to its closing page
)
CHK = (('tools848', 'd706ae6e', '01216c05'), ('rest848', '01216c05', 'f2e95dda'), ('eds848', 'f2e95dda', 'f679fce8'),
       ('chk848', 'f679fce8', '5031abf4'), ('gtool848', '5031abf4', 'b767e0d9'), ('gates848', 'b767e0d9', '5d9fee5c'),
       ('ent848', '5d9fee5c', '8663d6d5'), ('led848', '8663d6d5', '721e9dbd'), ('records848', '721e9dbd', '7b4e9702'),
       ('ledger848', '611f02c2', '80b32265'), ('rec848', '80b32265', 'eeaff308'))
for k, a_, b_ in CHK:
    assert LIKE[k]['ca'] == a_ and LIKE[k]['cb'] == b_, (k, LIKE[k])


def pick(k, sc, w=0):
    return round(sc * (LIKE[k]['hx'] - w / 3600.0), 2)


CLOSE = pick('rec848', 1.0, ROOT_WAIT_848)
TOOLS = pick('tools848', TOOLS_SCALE)
REST_SZ = round(LIKE['rest848']['hx'], 2)
EDS_EST = pick('eds848', EDS_SCALE)
CHECK = pick('chk848', CHK_SCALE)
GT = pick('gtool848', 1.0)
GR = pick('gates848', GATE_SCALE * NPAPERS / 14.0)
GATES = round(GT + GR, 2)
ENTRIES = pick('ent848', ENT_SCALE)
LEDGER = round(pick('led848', LEDGER_SCALE) + pick('ledger848', 1.0), 2)
RECORDS = pick('records848', REC_SCALE)
DISPATCH_CAP = 0
SZ = round(SPENT + REST_SZ + TOOLS, 2)
AFTER_RUN = round(SZ + RUN17, 2)
BEFORE_GATES = round(AFTER_RUN + EDS_EST + CHECK + GT, 2)
LAST_GATE_AT = round(BEFORE_GATES + GR * (NPAPERS - 1) / NPAPERS, 2)
AFTER_ERRATA = round(BEFORE_GATES + GR + ENTRIES + pick('led848', LEDGER_SCALE), 2)
PRINTS_AT = round(AFTER_ERRATA + PRINTS18, 2)
LAST_TABLE_AT = round(PRINTS_AT + RECORDS * 0.85, 2)
LO = round(SZ + RUN17 + EDS_EST + CHECK + GATES + ENTRIES + LEDGER + PRINTS18 + RECORDS + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
LAST_GATE_BEGIN = min(LAST_GATE_BY, BEGIN_CLOSE)
PRINTS_BEGIN = min(PRINTS_BY, BEGIN_CLOSE)
LAST_TABLE_BEGIN = min(LAST_TABLE_BY, BEGIN_CLOSE)
L = []
L.append('b849 -- STEP ZERO, (R459)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b849_price.py, committed before its run, from the step rows of b848 ((3)(a), (b)) and the routes of (18) read at step zero,')
L.append('### each part b848`s span scaled to this act`s 12 editions by %s keys; its json data/b849_price.json written by the same run.' % NKEYS)
L.append('### An estimate is the seat`s and printed so. THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it,' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### the root`s wait, the wait of (6)(e) and the hours paused at the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k in sorted(LIKE):
    L.append('  %-10s %s' % (k, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): b848`s, with its root`s wait apart; the root`s question before the closing page ((14))')
L.append('  b848: %.2f h less %d s ; THE PRICE %.2f h' % (LIKE['rec848']['h'], ROOT_WAIT_848, CLOSE))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e): (17), THEN (4), THEN (5), THEN (7), THEN (6), THEN (9), THEN (18), THEN (16); EACH b848`S, SCALED, OR THE SEAT`S')
L.append('  (2)(gg) SZ  THE CLOSE TOOL, THE LEDGER-LINES TOOL AND THE TOOL FOR ERRATA, with the tools and the records tool carried, set and run dry | %.2f h (b848 %.2f by %.1f)' % (TOOLS, LIKE['tools848']['h'], TOOLS_SCALE))
L.append('  (17)   C1  THE REGISTRATION ALONE, ITS DEFINITIONS, THE SCRIPT FROM b787`S, ITS RUN AND ITS BANK WITH THE VERDICT, BEFORE THE KEYS` DRY RUN | %.2f h (the seat`s estimate) ; BANKED, AS PRICED, BY HOUR %.2f' % (RUN17, AFTER_RUN))
L.append('  (4)    C1  THE EDITIONS by the keys tool at %s keys in %d papers, written with their REGISTRY blocks, pushed and read back | %.2f h (b848 %.2f by %.2f)' % (NKEYS, NPAPERS, EDS_EST, LIKE['eds848']['h'], EDS_SCALE))
L.append('  (5)(7) C2  THE FIVE CHECKS (re-pin, builder, reader`s scan, (5)(d) over the keys of groups F, G and Q in five parts, (5)(e) over the twenty Glossaries) AND THE SEARCH OF (7) | %.2f h (b848 %.2f by %.1f)' % (CHECK, LIKE['chk848']['h'], CHK_SCALE))
L.append('  (6)    C3  THE GATE TOOLS (%.2f h) AND THE TWELVE GATES in the order of part 2, A Place to Stand, The Residue and Invariance Barriers ahead where the hour presses, each read by hand (%.2f h: b848 %.2f by %.2f a paper), each read pushed before the next | %.2f h ; THE LAST GATE READ BEGUN, AS PRICED, AT HOUR %.2f' % (GT, GR, LIKE['gates848']['h'], GATE_SCALE, GATES, LAST_GATE_AT))
L.append('  (6)    C3  THE ENTRIES, THE ONE QUESTION OF (6)(e) WHERE AN ITEM STANDS (its wait APART), THE MAPS REBUILT | %.2f h (b848 %.2f by %.2f)' % (ENTRIES, LIKE['ent848']['h'], ENT_SCALE))
L.append('  (9)    C4  THE TWELVE DATED LINES OF ERRATA, THE REGISTRY ROWS AND THE LINE OF FINDINGS, AND [L1] AFTER THE BANKS OF (16) | %.2f h (b848 %.2f and %.2f)' % (LEDGER, LIKE['led848']['h'], LIKE['ledger848']['h']))
L.append('  (18)   C5  THE FOUR PRINTS: a trace check building nothing, the tag`s own check file at SIDE-explicit-formula v0.63, one check file of the relay`s at SIDE-kernel v1.12, the bank | %.2f h (the seat`s estimate) ; COMMITTED, AS PRICED, BY HOUR %.2f' % (PRINTS18, PRINTS_AT))
L.append('  (16)   C5  THE BANKS OF (R434)(4) TO (7) UNDER THIS ACT`S NAME AND THE TABLE OF (16)(d) | %.2f h (b848 %.2f by %.1f) ; THE LAST TABLE BEGUN, AS PRICED, AT HOUR %.2f' % (RECORDS, LIKE['records848']['h'], REC_SCALE, LAST_TABLE_AT))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO %.2f h ; THE TOOLS %.2f h' % (SPENT, REST_SZ, TOOLS))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R459)(3)(a), (b), (c)): 9 hours of the clock from the opening row, the root`s wait and the wait of (6)(e) apart, each printed with its length, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 9 hours end at %s with no pause and both waits apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + the run %.2f + the editions %.2f + the checks and search %.2f + the gates %.2f + the entries %.2f + the ERRATA, registry, FINDINGS and ledger %.2f + the prints %.2f + the records %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    SZ, RUN17, EDS_EST, CHECK, GATES, ENTRIES, LEDGER, PRINTS18, RECORDS, CLOSE, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 10 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, to %s' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and both waits apart; a pause or a wait moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE SHARES ((3)(c)): STEP ZERO WHOLE BEFORE COMPONENT 1 ; THE RUN OF (17) BANKED BEFORE THE KEYS TOOL`S DRY RUN ; THE LAST GATE READ BEGUN BY HOUR %.2f, %s ; THE BANK OF (18) COMMITTED BY HOUR %.2f, %s ; THE LAST TABLE OF (16) BEGUN BY HOUR %.2f, %s (the ruling`s hours 5, 6 and 7 or the close`s hour %.2f, whichever is sooner); '
         'a paper whose gate read has not begun by its hour is carried to the next act by one line of the closing, its edition written and unaltered, its predecessor standing inside; '
         'a print of (18) not banked by its hour is NOT PRINTED WITH ITS CAUSE; a table of (16) not banked by the hour the close must begin is printed as NOT READ WITH ITS CAUSE; '
         'the order where the hour presses: A Place to Stand, The Residue of the Riemann Hypothesis and Invariance Barriers in Analytic Number Theory ahead of the others' % (
             LAST_GATE_BEGIN, at(LAST_GATE_BEGIN), PRINTS_BEGIN, at(PRINTS_BEGIN), LAST_TABLE_BEGIN, at(LAST_TABLE_BEGIN), BEGIN_CLOSE))
L.append('    THE PRICE`S OWN HOUR FOR THE LAST GATE READ: %.2f, %s -- %s' % (LAST_GATE_AT, at(LAST_GATE_AT), 'BEFORE THE RULING`S HOUR' if LAST_GATE_AT <= LAST_GATE_BEGIN else 'AFTER THE RULING`S HOUR: A PAPER MAY BE CARRIED BY THE DEFAULT, THE ORDER OF (3)(c) GOVERNING'))
L.append('    THE PRICE`S OWN HOUR FOR THE BANK OF (18): %.2f, %s -- %s' % (PRINTS_AT, at(PRINTS_AT), 'BEFORE THE RULING`S HOUR' if PRINTS_AT <= PRINTS_BEGIN else 'AFTER THE RULING`S HOUR: THE PRINTS MAY BE BEGUN BESIDE THE PARTS BEFORE THEM BY (3)(e)'))
L.append('    THE PRICE`S OWN HOUR FOR THE LAST TABLE OF (16): %.2f, %s -- %s' % (LAST_TABLE_AT, at(LAST_TABLE_AT), 'BEFORE THE RULING`S HOUR' if LAST_TABLE_AT <= LAST_TABLE_BEGIN else 'AFTER THE RULING`S HOUR: A TABLE MAY BE PRINTED AS NOT READ BY THE DEFAULT'))
L.append('')
L.append('## THE TOOLCHAIN ((15), (18)(b)): no module built for a tag ; a toolchain called for the four prints of (18) alone, in the kernels` own trees at their tags, no file of a kernel edited ; THE DISPATCH CAP %d' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (b848`s, the waits apart), BEGUN BY HOUR %.2f ; THE RUN OF (17) BY HOUR %.2f ; '
         'THE LAST GATE BEGUN BY HOUR %.2f (PRICED AT %.2f) ; THE BANK OF (18) BY HOUR %.2f (PRICED AT %.2f) ; THE LAST TABLE OF (16) BY HOUR %.2f (PRICED AT %.2f) ; THE SUM %.2f h AGAINST 9 h ; THE CEILING %.2f h ; BOTH WAITS APART ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (
             SPENT, CLOSE, BEGIN_CLOSE, AFTER_RUN, LAST_GATE_BEGIN, LAST_GATE_AT, PRINTS_BEGIN, PRINTS_AT, LAST_TABLE_BEGIN, LAST_TABLE_AT, LO, CEIL_TAKEN))
text = NL.join(L) + NL
for v in LIKE.values():
    v.pop('hx')
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         close_record=dict(price=CLOSE, b848=CLOSE, root_wait_848_s=ROOT_WAIT_848), begin_close_h=BEGIN_CLOSE, run17_h=RUN17, run17_by_h=AFTER_RUN,
         last_gate_begin_h=LAST_GATE_BEGIN, last_gate_priced_h=LAST_GATE_AT, prints_begin_h=PRINTS_BEGIN, prints_priced_h=PRINTS_AT,
         last_table_begin_h=LAST_TABLE_BEGIN, last_table_priced_h=LAST_TABLE_AT, tools_h=TOOLS, editions_h=EDS_EST, check_h=CHECK, gates_h=GATES,
         entries_h=ENTRIES, ledger_h=LEDGER, prints_h=PRINTS18, records_h=RECORDS, rest_sz_h=REST_SZ,
         scales=dict(tools=TOOLS_SCALE, editions=EDS_SCALE, checks=CHK_SCALE, gates=GATE_SCALE, entries=ENT_SCALE, ledger=LEDGER_SCALE,
                     records=REC_SCALE),
         waits_apart=['root', '(6)(e)'], sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b849_price.txt', text), ('b849_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
