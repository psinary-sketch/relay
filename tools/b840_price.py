# -*- coding: utf-8 -*-
"""b840 step zero, (R450)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b839_price.py's form, its rows set to (R450)'s parts, priced from the step rows of b839 as (3)(a) names (seventeen editions by 266 keys,
the four checks of (5), the search of (7), seventeen gates, seventeen entries with the one question of (6)(e) and its wait of 3.67 h inside,
a close begun at hour 8.53). This act holds 7 editions by 26 keys, 18 of them writing prose, a cell or a reference line, and enters b839's
carried lines besides ((9)(a)). Each part is priced from b839's like rows, the seat's scale printed where it scales, the like rows read from
the step banks by their two rows' times and commits, never typed: THE CARRIED LINES of (9)(a) from b837's rows 57 to 61 (its ERRATA and
ledger-lines tools, seventeen dated lines and [L1], [L2], pushed and read back; b839 made none) by the seat's 4 to 3 ([L3] beside them);
THE EDITIONS from b839's rows 10 to 16 by the seat's 0.6 (the keys and registry tools carried, 7 editions in place of 17, one key spanning
lines); THE FOUR CHECKS from b839's rows 16 to 19 by the seat's 0.6 (18 keys read by (5)(d) in place of 248); THE SEARCH from b839's rows 19
to 20 at its span; THE GATES from b839's row 20 to 21 (the gate tools set) and its rows 21 to 38 by 7 to 17; THE ENTRIES from b839's row 38 to
39 (the entry tool) and its rows 39 to 53 by 7 to 14, the wait of (6)(e) apart; THE LEDGER PART of (9)(b) from b837's rows 57 to 61 by the
seat's 0.5 (one ledger line and seven dated lines); THE RECORD CLOSE from b839's rows 57 to 59 less its root's wait (1669 s, 13:58:54Z to
14:26:43Z), its close tool's setting inside. THE THREE TOOLS of (2)(ff) set and run dry at step zero: b839's close tool's setting at its
rows 57 to 58, by the seat's 2 (the ledger-lines tool and the tool for ERRATA beside it). The rest of step zero is b839's own span from its
price tool's row to its step-zero banks (rows 4 to 5). The shares of (3)(c) are the ruling's: step zero whole before component 1, the
carried lines read back before a key, the last gate read of (6) begun by hour 2. Where the table's sum passes 4 hours, the sum is the
ceiling, to 5 hours and no further, and no miss is entered for the difference ((3)(b)). The root's wait and the wait of (6)(e) are set apart
and printed with their lengths; a pause the author asks for stops the clock; none stands at this table, the hours paused printed 0. No
module built, no toolchain called and no dispatch at this act ((15)): the cap 0. Writes data/b840_price.txt and data/b840_price.json, each
whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b840_price.py dry|write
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
NPAPERS = 7
NKEYS = 26
NPROSE = 18
ROOT_WAIT_839 = 1669        # ### b839's root: asked 13:58:54Z, answered 14:26:43Z (data/b839_closing.txt :7)
CARRIED_SCALE = 4.0 / 3.0   # ### the seat's figure: [L1], [L2], [L3] and seventeen dated lines in place of b837's [L1], [L2] and seventeen
EDS_SCALE = 0.6             # ### the seat's figure: 7 editions by 26 keys in place of 17 by 266, the tools carried as at b839
CHK_SCALE = 0.6             # ### the seat's figure: the checks over 7 editions, (5)(d) over 18 keys in place of 248
GATE_SCALE = 7.0 / 17.0     # ### seven gates in place of seventeen
ENT_SCALE = 7.0 / 14.0      # ### seven entries in place of b839's fourteen before its question
LEDGER_SCALE = 0.5          # ### the seat's figure: [L1] and seven dated lines in place of b837's two lines and seventeen
TOOLS_SCALE = 2.0           # ### the seat's figure: the close tool, the ledger-lines tool and the tool for ERRATA in place of the close tool alone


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


OPEN = rows('b840')[0]
assert OPEN['commit'].startswith('ec994bbd'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    rest839=span('b839', 4, 5),       # b839's step zero from its price tool's commit to its step-zero banks
    tools839=span('b839', 57, 58),    # b839's close tool carried and set, committed before its run
    carried837=span('b837', 57, 61),  # b837's ERRATA and ledger-lines tools, seventeen dated lines and [L1], [L2], pushed and read back
    eds839=span('b839', 10, 16),      # b839's keys and registry tools carried, seventeen editions, the registry blocks and the banks
    chk839=span('b839', 16, 19),      # b839's re-pin reader and builder carried, the checks of (5)(a) to (d)
    srch839=span('b839', 19, 20),     # b839's search of (7)
    gtool839=span('b839', 20, 21),    # b839's gate tool and reference compare tool set
    gates839=span('b839', 21, 38),    # b839's seventeen gates, each read by hand and banked
    etool839=span('b839', 38, 39),    # b839's entry tool committed before its run
    ent839=span('b839', 39, 53),      # b839's fourteen entries before its question
    rec839=span('b839', 57, 59),      # b839's close tool set and its record close to its closing page, the root's wait inside
)
CHK = (('rest839', 'ac468f8b', 'aeca3061'), ('tools839', 'a3293cc9', '435c1b30'), ('carried837', 'c23af3a1', 'c013cce2'),
       ('eds839', 'f07875e0', '3965aad3'), ('chk839', '3965aad3', '368c41bc'), ('srch839', '368c41bc', '70e3feb4'),
       ('gtool839', '70e3feb4', 'a92e4c56'), ('gates839', 'a92e4c56', 'd57325a8'), ('etool839', 'd57325a8', '8fc5da80'),
       ('ent839', '8fc5da80', '8a61ddaa'), ('rec839', 'a3293cc9', 'be4e46d2'))
for k, a_, b_ in CHK:
    assert LIKE[k]['ca'] == a_ and LIKE[k]['cb'] == b_, (k, LIKE[k])
CLOSE = round(LIKE['rec839']['hx'] - ROOT_WAIT_839 / 3600.0, 2)
REST_SZ = round(LIKE['rest839']['hx'], 2)
TOOLS = round(TOOLS_SCALE * LIKE['tools839']['hx'], 2)
CARRIED = round(CARRIED_SCALE * LIKE['carried837']['hx'], 2)
EDS_EST = round(EDS_SCALE * LIKE['eds839']['hx'], 2)
CHECK = round(CHK_SCALE * LIKE['chk839']['hx'], 2)
SEARCH7 = round(LIKE['srch839']['hx'], 2)
GATES = round(LIKE['gtool839']['hx'] + GATE_SCALE * LIKE['gates839']['hx'], 2)
ENTRIES = round(LIKE['etool839']['hx'] + ENT_SCALE * LIKE['ent839']['hx'], 2)
LEDGER = round(LEDGER_SCALE * LIKE['carried837']['hx'], 2)
DISPATCH_CAP = 0
SZ = round(SPENT + REST_SZ + TOOLS, 2)
BEFORE_GATES = round(SZ + CARRIED + EDS_EST + CHECK + SEARCH7 + LIKE['gtool839']['hx'], 2)
LAST_GATE_AT = round(BEFORE_GATES + GATE_SCALE * LIKE['gates839']['hx'] * (NPAPERS - 1) / NPAPERS, 2)
LO = round(SZ + CARRIED + EDS_EST + CHECK + SEARCH7 + GATES + ENTRIES + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
LAST_GATE_BEGIN = min(LAST_GATE_BY, BEGIN_CLOSE)
L = []
L.append('b840 -- STEP ZERO, (R450)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b840_price.py, committed before its run, from the step rows of b839 (and of b837 for the ledger lines b839 did not make) ((3)(a), (b));')
L.append('### its json data/b840_price.json written by the same run. An estimate is the seat`s and printed so. No figure of the navigator`s workspace enters this table.')
L.append('### THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it, the root`s wait, the wait of (6)(e) and the hours' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### paused at the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('rest839', 'b839`s step zero from its price tool`s commit to its step-zero banks'),
                ('tools839', 'b839`s close tool carried and set, committed before its run'),
                ('carried837', 'b837`s ERRATA and ledger-lines tools, seventeen dated lines and [L1], [L2], pushed and read back (b839 made none)'),
                ('eds839', 'b839`s keys and registry tools carried to its seventeen editions by 266 keys, the registry blocks and the banks'),
                ('chk839', 'b839`s re-pin reader and builder carried and the checks of its (5)(a) to (d)'),
                ('srch839', 'b839`s search of (7)'),
                ('gtool839', 'b839`s gate tool and reference compare tool set'),
                ('gates839', 'b839`s seventeen gates, each read by hand and banked'),
                ('etool839', 'b839`s entry tool committed before its run'),
                ('ent839', 'b839`s fourteen entries before its question'),
                ('rec839', 'b839`s close tool set and its record close to its closing page, the root`s question and wait inside')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): b839`s, with its root`s wait apart; the root`s question before the closing page ((14))')
L.append('  b839: %.2f h less its root`s wait of %d s = %.2f h, THE PRICE (its close tool`s setting inside, set at this act at step zero)' % (LIKE['rec839']['h'], ROOT_WAIT_839, CLOSE))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e): (9)(a), THEN (4), THEN (5), THEN (7), THEN (6), THEN (9)(b); THE SHARES OF (3)(c), THE RULING`S')
L.append('  (2)(ff) SZ  THE CLOSE TOOL, THE LEDGER-LINES TOOL AND THE TOOL FOR ERRATA set and run dry | %.2f h: b839`s close tool (%.2f h) by the seat`s %.1f' % (TOOLS, LIKE['tools839']['h'], TOOLS_SCALE))
L.append('  (9)(a) C1  b839`S CARRIED LINES: [L1], [L2], [L3] and seventeen dated lines of ERRATA, pushed and read back before a key | %.2f h: b837`s (%.2f h) by the seat`s 4 to 3' % (CARRIED, LIKE['carried837']['h']))
L.append('  (4)    C2  THE EDITIONS by the keys tool at %d keys in %d papers, each composition against part 2`s digest, written beside its source with its REGISTRY row, '
         'the papers` commit pushed and read back | %.2f h: b839`s (%.2f h) by the seat`s %.1f' % (NKEYS, NPAPERS, EDS_EST, LIKE['eds839']['h'], EDS_SCALE))
L.append('  (5)    C2  THE RE-PIN READER, THE BUILDER`S CHECK, THE READER`S SCAN with TABLE E, and THE SENTENCES CHECK of (5)(d) over the %d keys of group A | %.2f h: b839`s (%.2f h) by the seat`s %.1f' % (NPROSE, CHECK, LIKE['chk839']['h'], CHK_SCALE))
L.append('  (7)    C2  THE SEARCH OF THE TWENTY, one bank | %.2f h: b839`s' % SEARCH7)
L.append('  (6)    C3  THE GATE TOOLS AND THE SEVEN GATES in part 2`s order, each read by hand, banked | %.2f h: b839`s tools (%.2f h) and its gates (%.2f h) by 7 to 17 ; '
         'THE LAST GATE READ BEGUN, AS PRICED, AT HOUR %.2f ; THE RULING`S HOUR %.2f, %s' % (GATES, LIKE['gtool839']['h'], LIKE['gates839']['h'], LAST_GATE_AT, LAST_GATE_BEGIN, at(LAST_GATE_BEGIN)))
L.append('  (6)    C3  THE ENTRIES, THE ONE QUESTION OF (6)(e) WHERE AN ITEM STANDS (its wait APART from the ceiling, printed), THE MAPS REBUILT AT THE LAST | %.2f h: b839`s tool (%.2f h) and its entries (%.2f h) by 7 to 14' % (ENTRIES, LIKE['etool839']['h'], LIKE['ent839']['h']))
L.append('  (9)(b) C4  THIS ACT`S [L1] AND THE SEVEN DATED LINES OF ERRATA | %.2f h: b837`s (%.2f h) by the seat`s %.1f' % (LEDGER, LIKE['carried837']['h'], LEDGER_SCALE))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO %.2f h, b839`s own span from its price row to its step-zero banks ; THE THREE TOOLS %.2f h' % (SPENT, REST_SZ, TOOLS))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R450)(3)(a), (b), (c)): 4 hours of the clock from the opening row, the root`s wait and the wait of (6)(e) apart, each printed with its length, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 4 hours end at %s with no pause and both waits apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + the carried lines %.2f + the editions %.2f + the four checks %.2f + the search %.2f + the gates %.2f + the entries %.2f '
         '+ the ledger and ERRATA %.2f + the close %.2f = %.2f h against %d h -> %s' % (
             SZ, CARRIED, EDS_EST, CHECK, SEARCH7, GATES, ENTRIES, LEDGER, CLOSE, LO, CEIL,
             'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 5 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, to %s' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and both waits apart; a pause or a wait moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE SHARES ((3)(c)): STEP ZERO WHOLE BEFORE COMPONENT 1 ; THE CARRIED LINES READ BACK BEFORE A KEY ; THE LAST GATE READ BEGUN BY HOUR %.2f, %s (the ruling`s hour 2 or the close`s hour %.2f, whichever is sooner); '
         'a paper whose gate read has not begun by that hour is carried to the next act by one line of the closing, its edition written and unaltered, its predecessor standing inside' % (
             LAST_GATE_BEGIN, at(LAST_GATE_BEGIN), BEGIN_CLOSE))
L.append('    THE PRICE`S OWN HOUR FOR THE LAST GATE READ: %.2f, %s -- %s' % (LAST_GATE_AT, at(LAST_GATE_AT), 'BEFORE THE RULING`S HOUR' if LAST_GATE_AT <= LAST_GATE_BEGIN else 'AFTER THE RULING`S HOUR: A PAPER MAY BE CARRIED BY THE DEFAULT'))
L.append('')
L.append('## THE DISPATCH CAP ((15)): %d, no module built, no toolchain called and no dispatch sent' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (b839`s, the root`s wait apart), BEGUN BY HOUR %.2f ; '
         'THE LAST GATE BEGUN BY HOUR %.2f (PRICED AT %.2f) ; THE SUM %.2f h AGAINST 4 h ; THE CEILING %.2f h ; BOTH WAITS APART ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (
             SPENT, CLOSE, BEGIN_CLOSE, LAST_GATE_BEGIN, LAST_GATE_AT, LO, CEIL_TAKEN))
text = NL.join(L) + NL
for v in LIKE.values():
    v.pop('hx')
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         close_record=dict(price=CLOSE, act='b839', root_wait_s=ROOT_WAIT_839), begin_close_h=BEGIN_CLOSE,
         last_gate_begin_h=LAST_GATE_BEGIN, last_gate_priced_h=LAST_GATE_AT, tools_h=TOOLS, carried_h=CARRIED, editions_h=EDS_EST,
         check_h=CHECK, gates_h=GATES, entries_h=ENTRIES, search7_h=SEARCH7, ledger_h=LEDGER, rest_sz_h=REST_SZ,
         scales=dict(carried=round(CARRIED_SCALE, 4), editions=EDS_SCALE, checks=CHK_SCALE, gates=round(GATE_SCALE, 4), entries=ENT_SCALE,
                     ledger=LEDGER_SCALE, tools=TOOLS_SCALE),
         waits_apart=['root', '(6)(e)'], sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b840_price.txt', text), ('b840_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
