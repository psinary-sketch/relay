# -*- coding: utf-8 -*-
"""b847 step zero, (R457)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b846_price.py's form, priced from the step rows of b846 alone as (3)(a) names (b846: fifteen editions by 152 keys, its page at
hour 4.19 with its waits apart). This act holds 9 editions by 34 keys, 24 of groups T and R writing one line each (prose, a cell, an
entry or a heading); its check of (5)(d) reads the 24 in five parts, and its check of (5)(e) reads the 1 entry written. Each part is
priced as b846's span scaled to this act by the factor printed beside it (the factors the seat's own). The close is priced first, b846's
close with its root's wait apart. Where the sum passes 5 hours, the sum is the ceiling, to 6 hours and no further, with no miss entered
((3)(b)). The last gate read is begun by hour 3 ((3)(c)). The root's wait and the wait of (6)(e) are set apart; no pause stands at this
table. No module built, no toolchain called and no dispatch ((15)): the cap 0. Writes data/b847_price.txt and data/b847_price.json, each new.

  python -X utf8 -u tools/b847_price.py dry|write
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
LAST_GATE_BY = 3.0
PAUSED = 0.0
NPAPERS = 9
NKEYS = 34
NPROSE = 24
NGLOSS = 1
WAIT_6E_846 = 296           # ### b846's wait of (6)(e) (data/b846_closing.txt :7)
ROOT_WAIT_846 = 15046       # ### b846's root's wait (data/b846_closing.txt :7)
EDS_SCALE = 0.7             # ### the seat's figure: nine editions by 34 keys against fifteen by 152, the tools' setting the larger part
CHK_SCALE = 0.6             # ### the seat's figure: 24 keys of groups T and R against 136 of groups M, C and L, each one line, the kernel read for six rows
GATE_SCALE = 9.0 / 15.0     # ### nine gates against fifteen
ENT_SCALE = 9.0 / 15.0      # ### nine entries
LEDGER_SCALE = 9.0 / 15.0   # ### nine dated lines and registry blocks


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


OPEN = rows('b847')[0]
assert OPEN['commit'].startswith('cd3e2fe1'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    tools846=span('b846', 4, 5),      # b846's price tool, its eleven tools carried and set
    rest846=span('b846', 5, 6),       # b846's list of (3)(d), ferry scan, intake and readfirst
    eds846=span('b846', 6, 11),       # b846's keys and registry tools set, fifteen editions, the registry blocks and the editions bank
    chk846=span('b846', 11, 14),      # b846's re-pin reader, builder, plan tool and glossary tool set, the checks of (5) and the search of (7)
    gtool846=span('b846', 14, 16),    # b846's gate tool and reference compare set, the gate order
    gates846=span('b846', 16, 31),    # b846's fifteen gate banks and reads by hand
    ent846=span('b846', 31, 35),      # b846's entry tool, the question of (6)(e) and its wait, the fifteen entries, the maps, the events
    led846=span('b846', 35, 38),      # b846's ERRATA tool, fifteen dated lines, the ledger-lines tool, [L1] and their banks
    rec846=span('b846', 38, 42),      # b846's root's question and answer, the close tool, the scans, to its closing page
)
CHK = (('tools846', '12ec4449', '60ae64ba'), ('rest846', '60ae64ba', 'f145e669'), ('eds846', 'f145e669', 'd6df655b'),
       ('chk846', 'd6df655b', 'e25ce965'), ('gtool846', 'e25ce965', '2ee9be42'), ('gates846', '2ee9be42', 'a287ba94'),
       ('ent846', 'a287ba94', '472a6883'), ('led846', '472a6883', '4cec230a'), ('rec846', '4cec230a', 'c4469c78'))
for k, a_, b_ in CHK:
    assert LIKE[k]['ca'] == a_ and LIKE[k]['cb'] == b_, (k, LIKE[k])


def pick(k, sc, w=0):
    return round(sc * (LIKE[k + '846']['hx'] - w / 3600.0), 2)


CLOSE = pick('rec', 1.0, ROOT_WAIT_846)
TOOLS = round(LIKE['tools846']['hx'], 2)
REST_SZ = round(LIKE['rest846']['hx'], 2)
EDS_EST = pick('eds', EDS_SCALE)
CHECK = pick('chk', CHK_SCALE)
GT = pick('gtool', 1.0)
GR = pick('gates', GATE_SCALE)
GATES = round(GT + GR, 2)
ENTRIES = pick('ent', ENT_SCALE, WAIT_6E_846)
LEDGER = pick('led', LEDGER_SCALE)
DISPATCH_CAP = 0
SZ = round(SPENT + REST_SZ + TOOLS, 2)
BEFORE_GATES = round(SZ + EDS_EST + CHECK + GT, 2)
LAST_GATE_AT = round(BEFORE_GATES + GR * (NPAPERS - 1) / NPAPERS, 2)
LO = round(SZ + EDS_EST + CHECK + GATES + ENTRIES + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
LAST_GATE_BEGIN = min(LAST_GATE_BY, BEGIN_CLOSE)
L = []
L.append('b847 -- STEP ZERO, (R457)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b847_price.py, committed before its run, from the step rows of b846 ((3)(a), (b)), each part b846`s span')
L.append('### scaled to this act`s 9 editions by 34 keys; its json data/b847_price.json written by the same run. An estimate is the seat`s and printed so.')
L.append('### THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it, the root`s wait, the wait of (6)(e) and the hours' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### paused at the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k in sorted(LIKE):
    L.append('  %-9s %s' % (k, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): b846`s, with its root`s wait apart; the root`s question before the closing page ((14))')
L.append('  b846: %.2f h less %d s ; THE PRICE %.2f h' % (LIKE['rec846']['h'], ROOT_WAIT_846, CLOSE))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e): (4), THEN (5), THEN (7), THEN (6), THEN (9); EACH b846`S, SCALED')
L.append('  (2)(ga) SZ  THE CLOSE TOOL, THE LEDGER-LINES TOOL AND THE TOOL FOR ERRATA, with the eleven tools carried, set and run dry | %.2f h' % TOOLS)
L.append('  (4)    C1  THE EDITIONS by the keys tool at %d keys in %d papers, written with their REGISTRY blocks, pushed and read back | %.2f h (b846 %.2f by %.2f)' % (NKEYS, NPAPERS, EDS_EST, LIKE['eds846']['h'], EDS_SCALE))
L.append('  (5)(7) C2  THE FIVE CHECKS (re-pin, builder, reader`s scan, (5)(d) over %d keys of groups T and R, (5)(e) over the %d entry written) AND THE SEARCH OF (7) | %.2f h (b846 %.2f by %.1f)' % (NPROSE, NGLOSS, CHECK, LIKE['chk846']['h'], CHK_SCALE))
L.append('  (6)    C3  THE GATE TOOLS (%.2f h) AND THE NINE GATES in the order of part 2, A Place to Stand and The Residue ahead where the hour presses, each read by hand (%.2f h: b846 %.2f by %.2f), each read pushed before the next | %.2f h ; THE LAST GATE READ BEGUN, AS PRICED, AT HOUR %.2f' % (GT, GR, LIKE['gates846']['h'], GATE_SCALE, GATES, LAST_GATE_AT))
L.append('  (6)    C3  THE ENTRIES, THE ONE QUESTION OF (6)(e) WHERE AN ITEM STANDS (its wait APART), THE MAPS REBUILT | %.2f h (b846 %.2f less %d s, by %.2f)' % (ENTRIES, LIKE['ent846']['h'], WAIT_6E_846, ENT_SCALE))
L.append('  (9)    C4  [L1], THE NINE DATED LINES OF ERRATA AND THE REGISTRY ROWS | %.2f h (b846 %.2f by %.2f)' % (LEDGER, LIKE['led846']['h'], LEDGER_SCALE))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO %.2f h ; THE TOOLS %.2f h' % (SPENT, REST_SZ, TOOLS))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R457)(3)(a), (b), (c)): 5 hours of the clock from the opening row, the root`s wait and the wait of (6)(e) apart, each printed with its length, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 5 hours end at %s with no pause and both waits apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + the editions %.2f + the checks and search %.2f + the gates %.2f + the entries %.2f + the ledger, ERRATA and registry %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    SZ, EDS_EST, CHECK, GATES, ENTRIES, LEDGER, CLOSE, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 6 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, to %s' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and both waits apart; a pause or a wait moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE SHARES ((3)(c)): STEP ZERO WHOLE BEFORE COMPONENT 1 ; THE LAST GATE READ BEGUN BY HOUR %.2f, %s (the ruling`s hour 3 or the close`s hour %.2f, whichever is sooner); '
         'a paper whose gate read has not begun by that hour is carried to the next act by one line of the closing, its edition written and unaltered, its predecessor standing inside; '
         'the order where the hour presses: A Place to Stand and The Residue of the Riemann Hypothesis, which hold the items of b846, ahead of the others' % (
             LAST_GATE_BEGIN, at(LAST_GATE_BEGIN), BEGIN_CLOSE))
L.append('    THE PRICE`S OWN HOUR FOR THE LAST GATE READ: %.2f, %s -- %s' % (LAST_GATE_AT, at(LAST_GATE_AT), 'BEFORE THE RULING`S HOUR' if LAST_GATE_AT <= LAST_GATE_BEGIN else 'AFTER THE RULING`S HOUR: A PAPER MAY BE CARRIED BY THE DEFAULT, THE ORDER OF (3)(c) GOVERNING'))
L.append('')
L.append('## THE DISPATCH CAP ((15)): %d, no module built, no toolchain called and no dispatch sent' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (b846`s, the waits apart), BEGUN BY HOUR %.2f ; '
         'THE LAST GATE BEGUN BY HOUR %.2f (PRICED AT %.2f) ; THE SUM %.2f h AGAINST 5 h ; THE CEILING %.2f h ; BOTH WAITS APART ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (
             SPENT, CLOSE, BEGIN_CLOSE, LAST_GATE_BEGIN, LAST_GATE_AT, LO, CEIL_TAKEN))
text = NL.join(L) + NL
for v in LIKE.values():
    v.pop('hx')
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         close_record=dict(price=CLOSE, b846=CLOSE, root_wait_846_s=ROOT_WAIT_846), begin_close_h=BEGIN_CLOSE,
         last_gate_begin_h=LAST_GATE_BEGIN, last_gate_priced_h=LAST_GATE_AT, tools_h=TOOLS, editions_h=EDS_EST,
         check_h=CHECK, gates_h=GATES, entries_h=ENTRIES, ledger_h=LEDGER, rest_sz_h=REST_SZ,
         scales=dict(editions=EDS_SCALE, checks=CHK_SCALE, gates=GATE_SCALE, entries=ENT_SCALE, ledger=LEDGER_SCALE),
         waits_apart=['root', '(6)(e)'], sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b847_price.txt', text), ('b847_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
