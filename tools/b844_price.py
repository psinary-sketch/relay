# -*- coding: utf-8 -*-
"""b844 step zero, (R454)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b843_price.py's form, priced from the step rows of b842 and b843 as (3)(a) names (b842: twenty editions by 260 keys, its page at
hour 3.37; b843: seventeen editions by 57 keys, its page at hour 2.76). This act holds 20 editions by 144 keys, 80 of group D writing
prose, a cell or a row and 43 of group G entering Glossary entries; its check of (5)(d) reads the 80 in five parts and its check of
(5)(e) compares the 43. Each part is priced as the larger of b842's span and b843's span, each scaled to this act by the factor printed
beside it (the check's factors the seat's own). The close is priced first, the larger of the two acts' closes each with its root's wait
apart. Where the sum passes 5 hours, the sum is the ceiling, to 6 hours and no further, with no miss entered ((3)(b)). The last gate read
is begun by hour 3 ((3)(c)). The root's wait and the wait of (6)(e) are set apart; no pause stands at this table. No module built, no
toolchain called and no dispatch ((15)): the cap 0. Writes data/b844_price.txt and data/b844_price.json, each new.

  python -X utf8 -u tools/b844_price.py dry|write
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
NPAPERS = 20
NKEYS = 144
NPROSE = 80
NGLOSS = 43
WAIT_6E_842 = 142           # ### b842's wait of (6)(e) (data/b842_closing.txt :7)
ROOT_WAIT_842 = 187         # ### b842's root's wait (data/b842_closing.txt :7)
WAIT_6E_843 = 862           # ### b843's wait of (6)(e) (data/b843_closing.txt :7)
ROOT_WAIT_843 = 3592        # ### b843's root's wait (data/b843_closing.txt :7)
EDS_SCALE = (1.0, 20.0 / 17.0)      # ### b842 twenty editions by 260 keys as they stand ; b843 seventeen by 57, scaled to twenty
CHK_SCALE = (0.7, 2.0)              # ### the seat's figures: b842's checks over 239 keys, b843's over 39, to 80 of group D and 43 of group G
GATE_SCALE = (1.0, 20.0 / 17.0)     # ### twenty gates
ENT_SCALE = (1.0, 20.0 / 17.0)      # ### twenty entries
LEDGER_SCALE = (1.0, 20.0 / 17.0)   # ### twenty dated lines and registry blocks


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


OPEN = rows('b844')[0]
assert OPEN['commit'].startswith('4150a4c1'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    tools842=span('b842', 4, 5),      # b842's close tool, ledger-lines tool and tool for ERRATA carried and set at step zero
    rest842=span('b842', 5, 6),       # b842's price table, list of (3)(d), ferry scan, intake and readfirst
    eds842=span('b842', 10, 17),      # b842's keys tool set, its statements reader, twenty editions, the registry tool and blocks
    chk842=span('b842', 17, 23),      # b842's re-pin reader, builder, reader's scan, the check of (5)(d) and the search of (7)
    gtool842=span('b842', 23, 25),    # b842's gate tool and reference tool set, the reference bank
    gates842=span('b842', 25, 28),    # b842's twenty gate banks and the seat's twenty reads by hand
    ent842=span('b842', 27, 34),      # b842's entry tool, the entries, the question of (6)(e) and its wait, the maps
    led842=span('b842', 38, 41),      # b842's ledger tool set, its twenty dated lines of ERRATA, [L1] and their banks
    rec842=span('b842', 44, 48),      # b842's close tool's chain reads, the root's question and answer, to its closing page
    tools843=span('b843', 4, 6),      # b843's price tool, its eleven tools carried and set, the close tool mended
    rest843=span('b843', 6, 7),       # b843's price table, list of (3)(d), ferry scan, intake and readfirst
    eds843=span('b843', 7, 12),       # b843's keys tool set, seventeen editions, the registry tool, blocks and bank
    chk843=span('b843', 12, 14),      # b843's re-pin reader, builder, plan tool set, the four checks and the search of (7)
    gtool843=span('b843', 15, 17),    # b843's gate, refcompare and entry tools set and the reference bank
    gates843=span('b843', 17, 19),    # b843's seventeen gate banks and reads by hand
    ent843=span('b843', 19, 27),      # b843's entry words, the entries, the question of (6)(e) and its wait, the maps
    led843=span('b843', 27, 30),      # b843's ERRATA tool, seventeen dated lines, [L1] and their banks
    rec843=span('b843', 30, 35),      # b843's close tool line, events, the root's question and answer, to its closing page
)
CHK = (('tools842', 'dea1499d', '57d05782'), ('rest842', '57d05782', '240b8867'), ('eds842', '9c667c7a', '1b150ec1'),
       ('gtool842', 'd3e2e46a', 'f3261714'), ('gates842', 'f3261714', 'd8b57db6'), ('ent842', 'f0676f39', 'dcb4ad2f'),
       ('led842', 'a3e64592', '6747ff87'), ('rec842', 'deec55f4', 'f668846a'),
       ('tools843', 'eb510190', '59a1d08d'), ('rest843', '59a1d08d', '1815648b'), ('eds843', '1815648b', '5c5482e9'),
       ('chk843', '5c5482e9', 'ff85887f'), ('gtool843', '5dde5ba2', 'e2a4db9d'), ('gates843', 'e2a4db9d', '162c5e48'),
       ('ent843', '162c5e48', 'c14fb5cf'), ('led843', 'c14fb5cf', '56e76b6d'), ('rec843', '56e76b6d', 'c3b623f6'))
for k, a_, b_ in CHK:
    assert LIKE[k]['ca'] == a_ and LIKE[k]['cb'] == b_, (k, LIKE[k])


def pick(k, sc, w2=0, w3=0):
    x = sc[0] * (LIKE[k + '842']['hx'] - w2 / 3600.0)
    y = sc[1] * (LIKE[k + '843']['hx'] - w3 / 3600.0)
    return round(max(x, y), 2), round(x, 2), round(y, 2)


CLOSE, CLOSE842, CLOSE843 = pick('rec', (1.0, 1.0), ROOT_WAIT_842, ROOT_WAIT_843)
TOOLS = round(max(LIKE['tools842']['hx'], LIKE['tools843']['hx']), 2)
REST_SZ = round(max(LIKE['rest842']['hx'], LIKE['rest843']['hx']), 2)
EDS_EST, E2, E3 = pick('eds', EDS_SCALE)
CHECK, C2, C3 = pick('chk', CHK_SCALE)
GT, GT2, GT3 = pick('gtool', (1.0, 1.0))
GR, G2, G3 = pick('gates', GATE_SCALE)
GATES = round(GT + GR, 2)
ENTRIES, N2, N3 = pick('ent', ENT_SCALE, WAIT_6E_842, WAIT_6E_843)
LEDGER, D2, D3 = pick('led', LEDGER_SCALE)
DISPATCH_CAP = 0
SZ = round(SPENT + REST_SZ + TOOLS, 2)
BEFORE_GATES = round(SZ + EDS_EST + CHECK + GT, 2)
LAST_GATE_AT = round(BEFORE_GATES + GR * (NPAPERS - 1) / NPAPERS, 2)
LO = round(SZ + EDS_EST + CHECK + GATES + ENTRIES + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
LAST_GATE_BEGIN = min(LAST_GATE_BY, BEGIN_CLOSE)
L = []
L.append('b844 -- STEP ZERO, (R454)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b844_price.py, committed before its run, from the step rows of b842 and b843 ((3)(a), (b)), each part the larger of the two acts` spans')
L.append('### scaled to this act`s 20 editions by 144 keys; its json data/b844_price.json written by the same run. An estimate is the seat`s and printed so.')
L.append('### THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it, the root`s wait, the wait of (6)(e) and the hours' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### paused at the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k in sorted(LIKE):
    L.append('  %-9s %s' % (k, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): the larger of b842`s and b843`s, each with its root`s wait apart; the root`s question before the closing page ((14))')
L.append('  b842: %.2f h less %d s = %.2f h ; b843: %.2f h less %d s = %.2f h ; THE PRICE %.2f h' % (
    LIKE['rec842']['h'], ROOT_WAIT_842, CLOSE842, LIKE['rec843']['h'], ROOT_WAIT_843, CLOSE843, CLOSE))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e): (4), THEN (5), THEN (7), THEN (6), THEN (9); EACH THE LARGER OF b842`S AND b843`S, SCALED')
L.append('  (2)(fr) SZ  THE CLOSE TOOL, THE LEDGER-LINES TOOL AND THE TOOL FOR ERRATA, with the eleven tools carried, set and run dry | %.2f h' % TOOLS)
L.append('  (4)    C1  THE EDITIONS by the keys tool at %d keys in %d papers, written with their REGISTRY blocks, pushed and read back | %.2f h (b842 %.2f by %.2f ; b843 %.2f by %.2f)' % (NKEYS, NPAPERS, EDS_EST, E2, EDS_SCALE[0], E3, EDS_SCALE[1]))
L.append('  (5)(7) C2  THE FIVE CHECKS (re-pin, builder, reader`s scan, (5)(d) over %d keys of group D, (5)(e) over %d of group G) AND THE SEARCH OF (7) | %.2f h (b842 %.2f by %.1f ; b843 %.2f by %.1f)' % (NPROSE, NGLOSS, CHECK, C2, CHK_SCALE[0], C3, CHK_SCALE[1]))
L.append('  (6)    C3  THE GATE TOOLS (%.2f h: b842 %.2f ; b843 %.2f) AND THE TWENTY GATES in part 2`s order, each read by hand (%.2f h: b842 %.2f ; b843 %.2f by 20 to 17) | %.2f h ; THE LAST GATE READ BEGUN, AS PRICED, AT HOUR %.2f' % (GT, GT2, GT3, GR, G2, G3, GATES, LAST_GATE_AT))
L.append('  (6)    C3  THE ENTRIES, THE ONE QUESTION OF (6)(e) WHERE AN ITEM STANDS (its wait APART), THE MAPS REBUILT | %.2f h (b842 %.2f less %d s ; b843 %.2f less %d s, by 20 to 17)' % (ENTRIES, N2, WAIT_6E_842, N3, WAIT_6E_843))
L.append('  (9)    C4  [L1], THE TWENTY DATED LINES OF ERRATA AND THE REGISTRY ROWS | %.2f h (b842 %.2f ; b843 %.2f by 20 to 17)' % (LEDGER, D2, D3))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO %.2f h ; THE TOOLS %.2f h' % (SPENT, REST_SZ, TOOLS))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R454)(3)(a), (b), (c)): 5 hours of the clock from the opening row, the root`s wait and the wait of (6)(e) apart, each printed with its length, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 5 hours end at %s with no pause and both waits apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + the editions %.2f + the checks and search %.2f + the gates %.2f + the entries %.2f + the ledger, ERRATA and registry %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    SZ, EDS_EST, CHECK, GATES, ENTRIES, LEDGER, CLOSE, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 6 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, to %s' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and both waits apart; a pause or a wait moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE SHARES ((3)(c)): STEP ZERO WHOLE BEFORE COMPONENT 1 ; THE LAST GATE READ BEGUN BY HOUR %.2f, %s (the ruling`s hour 3 or the close`s hour %.2f, whichever is sooner); '
         'a paper whose gate read has not begun by that hour is carried to the next act by one line of the closing, its edition written and unaltered, its predecessor standing inside; '
         'the order where the hour presses: A Place to Stand, The Control, The Residue, Which Structure Confines the Zeros?, The Unconditional Surround, the criterion paper and the Alpoge paper before the rest' % (
             LAST_GATE_BEGIN, at(LAST_GATE_BEGIN), BEGIN_CLOSE))
L.append('    THE PRICE`S OWN HOUR FOR THE LAST GATE READ: %.2f, %s -- %s' % (LAST_GATE_AT, at(LAST_GATE_AT), 'BEFORE THE RULING`S HOUR' if LAST_GATE_AT <= LAST_GATE_BEGIN else 'AFTER THE RULING`S HOUR: A PAPER MAY BE CARRIED BY THE DEFAULT, THE ORDER OF (3)(c) GOVERNING'))
L.append('')
L.append('## THE DISPATCH CAP ((15)): %d, no module built, no toolchain called and no dispatch sent' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (the larger of b842`s and b843`s, the waits apart), BEGUN BY HOUR %.2f ; '
         'THE LAST GATE BEGUN BY HOUR %.2f (PRICED AT %.2f) ; THE SUM %.2f h AGAINST 5 h ; THE CEILING %.2f h ; BOTH WAITS APART ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (
             SPENT, CLOSE, BEGIN_CLOSE, LAST_GATE_BEGIN, LAST_GATE_AT, LO, CEIL_TAKEN))
text = NL.join(L) + NL
for v in LIKE.values():
    v.pop('hx')
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         close_record=dict(price=CLOSE, b842=CLOSE842, b843=CLOSE843, root_wait_842_s=ROOT_WAIT_842, root_wait_843_s=ROOT_WAIT_843), begin_close_h=BEGIN_CLOSE,
         last_gate_begin_h=LAST_GATE_BEGIN, last_gate_priced_h=LAST_GATE_AT, tools_h=TOOLS, editions_h=EDS_EST,
         check_h=CHECK, gates_h=GATES, entries_h=ENTRIES, ledger_h=LEDGER, rest_sz_h=REST_SZ,
         scales=dict(editions=EDS_SCALE, checks=CHK_SCALE, gates=GATE_SCALE, entries=ENT_SCALE, ledger=LEDGER_SCALE),
         waits_apart=['root', '(6)(e)'], sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b844_price.txt', text), ('b844_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
