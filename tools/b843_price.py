# -*- coding: utf-8 -*-
"""b843 step zero, (R453)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b842_price.py's form, its rows set to (R453)'s parts, priced from the step rows of b840 and b842 as (3)(a) names (b840: seven editions
by 26 keys, its three tools set at step zero, its record close; b842: twenty editions by 260 keys, the four checks of (5) over 239 keys of
group B, the search of (7), twenty gates, twenty entries with the one question of (6)(e) and its wait inside, its ledger part of (9) and its
record close). This act holds 17 editions by 57 keys, 39 of them of group C writing prose or a cell, its check of (5)(d) reading each of the
39 in five parts; no dated line of BIBLIOGRAPHY.md and no statement at this act. Each part is priced from its like rows, the seat's scale
printed where it scales, the like rows read from the step banks by their two rows' times and commits, never typed: THE THREE TOOLS of (2)(fo)
set and run dry from b842's rows 4 to 5; THE REST OF STEP ZERO from b842's rows 5 to 6 (the price table, the list of (3)(d), the ferry scan,
the intake, the readfirst); THE EDITIONS from b842's rows 10 to 17 (the keys tool set, the statements reader b843 does not run, the twenty
editions, the registry tool and blocks) by the seat's 0.85 (17 editions in place of 20); THE FOUR CHECKS from b842's rows 17 to 22 by the
seat's 0.6 (39 keys of group C in five parts in place of 239, the tools carried and run as before); THE SEARCH from b842's rows 22 to 23 at its
span; THE GATES from b842's rows 23 to 25 (the gate and reference tools set) and its rows 25 to 28 by 17 to 20; THE ENTRIES from b842's rows
27 to 34 less its wait of (6)(e) (142 s) by 17 to 20; THE LEDGER PART of (9) from b842's rows 38 to 41 by 17 to 20; THE RECORD CLOSE, the
larger of b840's rows 28 to 32 less its two waits (302 s) and b842's rows 44 to 48 less its root's wait (187 s). The shares of (3)(c) are the
ruling's: step zero whole before component 1, the last gate read of (6) begun by hour 2. Where the table's sum passes 4 hours, the sum is the
ceiling, to 5 hours and no further, and no miss is entered for the difference ((3)(b)). The root's wait and the wait of (6)(e) are set apart
and printed with their lengths; a pause the author asks for stops the clock; none stands at this table, the hours paused printed 0. No
module built, no toolchain called and no dispatch at this act ((15)): the cap 0. Writes data/b843_price.txt and data/b843_price.json, each
whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b843_price.py dry|write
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
PAUSED = 0.0
NPAPERS = 17
NKEYS = 57
NPROSE = 39
WAITS_840 = 161 + 141       # ### b840's two waits, (6)(e) 161 s and the root's 141 s (data/b840_closing.txt :7)
WAIT_6E_842 = 142           # ### b842's wait of (6)(e), asked 01:08:31Z, answered 01:10:53Z (data/b842_closing.txt :7)
ROOT_WAIT_842 = 187         # ### b842's root, asked 02:15:59Z, answered 02:19:06Z (data/b842_closing.txt :7)
EDS_SCALE = 0.85            # ### the seat's figure: seventeen editions by 57 keys in place of twenty by 260, the tools' setting the larger share
CHK_SCALE = 0.6             # ### the seat's figure: (5)(d) over 39 keys of group C in place of 239, the four tools carried and run as before
GATE_SCALE = 17.0 / 20.0    # ### seventeen gates in place of twenty
ENT_SCALE = 17.0 / 20.0     # ### seventeen entries in place of twenty
LEDGER_SCALE = 17.0 / 20.0  # ### seventeen dated lines and registry blocks in place of twenty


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


OPEN = rows('b843')[0]
assert OPEN['commit'].startswith('98d5dadf'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    tools842=span('b842', 4, 5),      # b842's close tool, ledger-lines tool and tool for ERRATA carried and set at step zero
    rest842=span('b842', 5, 6),       # b842's price table, list of (3)(d), ferry scan, intake and readfirst
    eds842=span('b842', 10, 17),      # b842's keys tool set, its statements reader, twenty editions, the registry tool and blocks
    chk842=span('b842', 17, 22),      # b842's re-pin reader, builder, reader's scan and the sentences check of (5)(d)
    srch842=span('b842', 22, 23),     # b842's search of (7)
    gtool842=span('b842', 23, 25),    # b842's gate tool and reference tool set, the reference bank
    gates842=span('b842', 25, 28),    # b842's twenty gate banks and the seat's twenty reads by hand
    ent842=span('b842', 27, 34),      # b842's entry tool, two entries, the question of (6)(e) and its wait, eighteen entries and the maps
    led842=span('b842', 38, 41),      # b842's ledger tool set, its twenty dated lines of ERRATA, [L1] and their banks
    rec840=span('b840', 28, 32),      # b840's close tool's chain reads to its closing page, both waits inside
    rec842=span('b842', 44, 48),      # b842's close tool's chain reads, the root's question and answer, to its closing page
)
CHK = (('tools842', 'dea1499d', '57d05782'), ('rest842', '57d05782', '240b8867'), ('eds842', '9c667c7a', '1b150ec1'),
       ('chk842', '1b150ec1', '54b5e317'), ('srch842', '54b5e317', 'd3e2e46a'), ('gtool842', 'd3e2e46a', 'f3261714'),
       ('gates842', 'f3261714', 'd8b57db6'), ('ent842', 'f0676f39', 'dcb4ad2f'), ('led842', 'a3e64592', '6747ff87'),
       ('rec840', 'e6806b26', '9315e8ef'), ('rec842', 'deec55f4', 'f668846a'))
for k, a_, b_ in CHK:
    assert LIKE[k]['ca'] == a_ and LIKE[k]['cb'] == b_, (k, LIKE[k])
CLOSE840 = round(LIKE['rec840']['hx'] - WAITS_840 / 3600.0, 2)
CLOSE842 = round(LIKE['rec842']['hx'] - ROOT_WAIT_842 / 3600.0, 2)
CLOSE = max(CLOSE840, CLOSE842)
TOOLS = round(LIKE['tools842']['hx'], 2)
REST_SZ = round(LIKE['rest842']['hx'], 2)
EDS_EST = round(EDS_SCALE * LIKE['eds842']['hx'], 2)
CHECK = round(CHK_SCALE * LIKE['chk842']['hx'], 2)
SEARCH7 = round(LIKE['srch842']['hx'], 2)
GATES = round(LIKE['gtool842']['hx'] + GATE_SCALE * LIKE['gates842']['hx'], 2)
ENTRIES = round(ENT_SCALE * (LIKE['ent842']['hx'] - WAIT_6E_842 / 3600.0), 2)
LEDGER = round(LEDGER_SCALE * LIKE['led842']['hx'], 2)
DISPATCH_CAP = 0
SZ = round(SPENT + REST_SZ + TOOLS, 2)
BEFORE_GATES = round(SZ + EDS_EST + CHECK + SEARCH7 + LIKE['gtool842']['hx'], 2)
LAST_GATE_AT = round(BEFORE_GATES + GATE_SCALE * LIKE['gates842']['hx'] * (NPAPERS - 1) / NPAPERS, 2)
LO = round(SZ + EDS_EST + CHECK + SEARCH7 + GATES + ENTRIES + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
LAST_GATE_BEGIN = min(LAST_GATE_BY, BEGIN_CLOSE)
L = []
L.append('b843 -- STEP ZERO, (R453)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b843_price.py, committed before its run, from the step rows of b840 and b842 ((3)(a), (b));')
L.append('### its json data/b843_price.json written by the same run. An estimate is the seat`s and printed so. No figure of the navigator`s workspace enters this table.')
L.append('### THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it, the root`s wait, the wait of (6)(e) and the hours' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### paused at the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('tools842', 'b842`s close tool, ledger-lines tool and tool for ERRATA carried and set at step zero'),
                ('rest842', 'b842`s price table, list of (3)(d), ferry scan, intake and readfirst'),
                ('eds842', 'b842`s keys tool set, its statements reader, twenty editions by 260 keys, the registry tool and blocks'),
                ('chk842', 'b842`s re-pin reader, builder, reader`s scan and the check of (5)(d) over 239 keys'),
                ('srch842', 'b842`s search of (7)'),
                ('gtool842', 'b842`s gate tool and reference tool set and the reference bank'),
                ('gates842', 'b842`s twenty gate banks and the seat`s twenty reads by hand'),
                ('ent842', 'b842`s entry tool, its entries, the question of (6)(e) with its wait inside, and the maps'),
                ('led842', 'b842`s ledger tool set, twenty dated lines of ERRATA, [L1] and their banks'),
                ('rec840', 'b840`s close tool`s chain reads to its closing page, both waits inside'),
                ('rec842', 'b842`s close tool`s chain reads, the root put and answered, to its closing page')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): the larger of b840`s and b842`s, each with its waits apart; the root`s question before the closing page ((14))')
L.append('  b840: %.2f h less its two waits of %d s = %.2f h ; b842: %.2f h less its root`s wait of %d s = %.2f h ; THE PRICE %.2f h' % (
    LIKE['rec840']['h'], WAITS_840, CLOSE840, LIKE['rec842']['h'], ROOT_WAIT_842, CLOSE842, CLOSE))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e): (4), THEN (5), THEN (7), THEN (6), THEN (9); THE SHARES OF (3)(c), THE RULING`S')
L.append('  (2)(fo) SZ  THE CLOSE TOOL, THE LEDGER-LINES TOOL AND THE TOOL FOR ERRATA set and run dry | %.2f h: b842`s' % TOOLS)
L.append('  (4)    C1  THE EDITIONS by the keys tool at %d keys in %d papers, each composition against part 2`s digest, written beside its source with its REGISTRY row, '
         'the papers` commit pushed and read back | %.2f h: b842`s (%.2f h) by the seat`s %.2f' % (NKEYS, NPAPERS, EDS_EST, LIKE['eds842']['h'], EDS_SCALE))
L.append('  (5)    C2  THE RE-PIN READER, THE BUILDER`S CHECK, THE READER`S SCAN with TABLE E, and THE SENTENCES CHECK of (5)(d) over the %d keys of group C in five parts | %.2f h: b842`s (%.2f h) by the seat`s %.1f' % (NPROSE, CHECK, LIKE['chk842']['h'], CHK_SCALE))
L.append('  (7)    C2  THE SEARCH OF THE TWENTY, one bank | %.2f h: b842`s' % SEARCH7)
L.append('  (6)    C3  THE GATE TOOLS AND THE SEVENTEEN GATES in part 2`s order, each read by hand, banked | %.2f h: b842`s tools (%.2f h) and its gates (%.2f h) by 17 to 20 ; '
         'THE LAST GATE READ BEGUN, AS PRICED, AT HOUR %.2f ; THE RULING`S HOUR %.2f, %s' % (GATES, LIKE['gtool842']['h'], LIKE['gates842']['h'], LAST_GATE_AT, LAST_GATE_BEGIN, at(LAST_GATE_BEGIN)))
L.append('  (6)    C3  THE ENTRIES, THE ONE QUESTION OF (6)(e) WHERE AN ITEM STANDS (its wait APART from the ceiling, printed), THE MAPS REBUILT AT THE LAST | %.2f h: b842`s (%.2f h less its wait of %d s) by 17 to 20' % (ENTRIES, LIKE['ent842']['h'], WAIT_6E_842))
L.append('  (9)    C4  THIS ACT`S [L1], THE SEVENTEEN DATED LINES OF ERRATA AND THE REGISTRY ROWS | %.2f h: b842`s (%.2f h) by 17 to 20' % (LEDGER, LIKE['led842']['h']))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO %.2f h, b842`s own span from its tools to its step-zero banks ; THE THREE TOOLS %.2f h' % (SPENT, REST_SZ, TOOLS))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R453)(3)(a), (b), (c)): 4 hours of the clock from the opening row, the root`s wait and the wait of (6)(e) apart, each printed with its length, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 4 hours end at %s with no pause and both waits apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + the editions %.2f + the four checks %.2f + the search %.2f + the gates %.2f + the entries %.2f '
         '+ the ledger, ERRATA and registry %.2f + the close %.2f = %.2f h against %d h -> %s' % (
             SZ, EDS_EST, CHECK, SEARCH7, GATES, ENTRIES, LEDGER, CLOSE, LO, CEIL,
             'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 5 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, to %s' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and both waits apart; a pause or a wait moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE SHARES ((3)(c)): STEP ZERO WHOLE BEFORE COMPONENT 1 ; THE LAST GATE READ BEGUN BY HOUR %.2f, %s (the ruling`s hour 2 or the close`s hour %.2f, whichever is sooner); '
         'a paper whose gate read has not begun by that hour is carried to the next act by one line of the closing, its edition written and unaltered, its predecessor standing inside; '
         'the order where the hour presses: A Place to Stand, the Alpoge paper, The Exclusion Argument, The Residue, The Control and The Pair {2, 3} before the rest' % (
             LAST_GATE_BEGIN, at(LAST_GATE_BEGIN), BEGIN_CLOSE))
L.append('    THE PRICE`S OWN HOUR FOR THE LAST GATE READ: %.2f, %s -- %s' % (LAST_GATE_AT, at(LAST_GATE_AT), 'BEFORE THE RULING`S HOUR' if LAST_GATE_AT <= LAST_GATE_BEGIN else 'AFTER THE RULING`S HOUR: A PAPER MAY BE CARRIED BY THE DEFAULT, THE ORDER OF (3)(c) GOVERNING'))
L.append('')
L.append('## THE DISPATCH CAP ((15)): %d, no module built, no toolchain called and no dispatch sent' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (the larger of b840`s and b842`s, the waits apart), BEGUN BY HOUR %.2f ; '
         'THE LAST GATE BEGUN BY HOUR %.2f (PRICED AT %.2f) ; THE SUM %.2f h AGAINST 4 h ; THE CEILING %.2f h ; BOTH WAITS APART ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (
             SPENT, CLOSE, BEGIN_CLOSE, LAST_GATE_BEGIN, LAST_GATE_AT, LO, CEIL_TAKEN))
text = NL.join(L) + NL
for v in LIKE.values():
    v.pop('hx')
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         close_record=dict(price=CLOSE, b840=CLOSE840, b842=CLOSE842, waits_840_s=WAITS_840, root_wait_842_s=ROOT_WAIT_842), begin_close_h=BEGIN_CLOSE,
         last_gate_begin_h=LAST_GATE_BEGIN, last_gate_priced_h=LAST_GATE_AT, tools_h=TOOLS, editions_h=EDS_EST,
         check_h=CHECK, gates_h=GATES, entries_h=ENTRIES, search7_h=SEARCH7, ledger_h=LEDGER, rest_sz_h=REST_SZ,
         scales=dict(editions=EDS_SCALE, checks=CHK_SCALE, gates=round(GATE_SCALE, 4), entries=round(ENT_SCALE, 4), ledger=round(LEDGER_SCALE, 4)),
         waits_apart=['root', '(6)(e)'], sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b843_price.txt', text), ('b843_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
