# -*- coding: utf-8 -*-
"""b846 step zero, (R456)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b845_price.py's form, priced from the step rows of b844 and b845 as (3)(a) names (b844: twenty editions by 144 keys, its page at
hour 4.21; b845: twenty editions by 179 keys, its page at hour 4.60). This act holds 15 editions by 152 keys, 136 of groups M, C and L
writing or removing prose, a cell or a row, many of the 90 of group C a whole paragraph; its check of (5)(d) reads the 136 in five parts,
a paragraph sentence by sentence, and its check of (5)(e) reads the 2 entries written. Each part is priced as the larger of b844's span and
b845's span, each scaled to this act by the factor printed beside it (the factors the seat's own). The close is priced first, the larger of
the two acts' closes each with its root's wait apart. Where the sum passes 6 hours, the sum is the ceiling, to 7 hours and no further, with
no miss entered ((3)(b)). The last gate read is begun by hour 4 ((3)(c)). The root's wait and the wait of (6)(e) are set apart; no pause
stands at this table. No module built, no toolchain called and no dispatch ((15)): the cap 0. Writes data/b846_price.txt and
data/b846_price.json, each new.

  python -X utf8 -u tools/b846_price.py dry|write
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
CEIL_MAX = 7.0
LAST_GATE_BY = 4.0
PAUSED = 0.0
NPAPERS = 15
NKEYS = 152
NPROSE = 136
NGLOSS = 2
WAIT_6E_844 = 233           # ### b844's wait of (6)(e) (data/b844_closing.txt :7)
ROOT_WAIT_844 = 542         # ### b844's root's wait (data/b844_closing.txt :7)
WAIT_6E_845 = 338           # ### b845's wait of (6)(e) (data/b845_closing.txt :7)
ROOT_WAIT_845 = 104         # ### b845's root's wait (data/b845_closing.txt :7)
EDS_SCALE = (152.0 / 144.0, 152.0 / 179.0)      # ### b844 twenty editions by 144 keys, b845 twenty by 179, each scaled to 152 keys
CHK_SCALE = (1.7, 1.4)              # ### the seat's figures: b844's checks over 80 of group D and 43 of group G, b845's over 141 of group H and 17 of group K, to 136 of groups M, C and L, many a whole paragraph read sentence by sentence
GATE_SCALE = (15.0 / 19.0 * 1.5, 15.0 / 20.0 * 1.4)     # ### fifteen gates, each with more to read by hand (90 keys of group C, many a whole paragraph)
ENT_SCALE = (15.0 / 19.0, 15.0 / 20.0)      # ### fifteen entries
LEDGER_SCALE = (15.0 / 20.0, 15.0 / 20.0)   # ### fifteen dated lines and registry blocks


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


OPEN = rows('b846')[0]
assert OPEN['commit'].startswith('414f3775'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    tools844=span('b844', 4, 5),      # b844's price tool, its eleven tools carried and set
    rest844=span('b844', 5, 6),       # b844's price table, list of (3)(d), ferry scan, intake and readfirst
    eds844=span('b844', 6, 11),       # b844's keys tool set, twenty editions, the registry tool, blocks and bank
    chk844=span('b844', 11, 18),      # b844's re-pin reader, builder, plan tool set, the checks of (5)(d) and (5)(e) and the search of (7)
    gtool844=span('b844', 18, 19),    # b844's gate and refcompare tools set
    gates844=span('b844', 19, 38),    # b844's nineteen gate banks and reads by hand, with their amendments
    ent844=span('b844', 38, 43),      # b844's entry tool, the entries, the question of (6)(e) and its wait, the maps
    led844=span('b844', 43, 49),      # b844's ERRATA tool, twenty dated lines, the ledger-lines tool, [L1] and their banks
    rec844=span('b844', 49, 53),      # b844's events and defects, the close tool, the root's question and answer, to its closing page
    tools845=span('b845', 4, 6),      # b845's price tool, its eleven tools carried and set, the close tool's root option set
    rest845=span('b845', 6, 7),       # b845's list of (3)(d), ferry scan, intake and readfirst
    eds845=span('b845', 7, 11),       # b845's keys tool set, twenty editions, the registry blocks and the editions bank
    chk845=span('b845', 11, 15),      # b845's banks made appends, re-pin reader, builder, plan tool, the checks of (5)(d) and (5)(e) and the search of (7)
    gtool845=span('b845', 15, 17),    # b845's gate tool set and its control 18
    gates845=span('b845', 17, 37),    # b845's twenty gate banks and reads by hand
    ent845=span('b845', 37, 43),      # b845's entry tool, the entries, the question of (6)(e) and its wait, the eight entries on its answer
    led845=span('b845', 43, 50),      # b845's events of component 3, the ledger-lines and ERRATA tools, twenty dated lines, [L1] and their banks
    rec845=span('b845', 50, 55),      # b845's root's question and answer, the close tool, the scans, to its closing page
)
CHK = (('tools844', '008c5425', '59951a62'), ('rest844', '59951a62', '8eed591f'), ('eds844', '8eed591f', '50a91de4'),
       ('chk844', '50a91de4', '23ed63bd'), ('gtool844', '23ed63bd', 'e76a5441'), ('gates844', 'e76a5441', 'f55bc800'),
       ('ent844', 'f55bc800', '7b6dfdba'), ('led844', '7b6dfdba', 'b9af9238'), ('rec844', 'b9af9238', '7c0d8159'),
       ('tools845', '4af1ad3f', '8e795196'), ('rest845', '8e795196', '5999cdad'), ('eds845', '5999cdad', '5fd2cdcf'),
       ('chk845', '5fd2cdcf', '0ec61e2e'), ('gtool845', '0ec61e2e', '9bba8b2c'), ('gates845', '9bba8b2c', '2e544cc5'),
       ('ent845', '2e544cc5', '17103e9d'), ('led845', '17103e9d', '8b8d2eee'), ('rec845', '8b8d2eee', 'f7e1b5bb'))
for k, a_, b_ in CHK:
    assert LIKE[k]['ca'] == a_ and LIKE[k]['cb'] == b_, (k, LIKE[k])


def pick(k, sc, w2=0, w3=0):
    x = sc[0] * (LIKE[k + '844']['hx'] - w2 / 3600.0)
    y = sc[1] * (LIKE[k + '845']['hx'] - w3 / 3600.0)
    return round(max(x, y), 2), round(x, 2), round(y, 2)


CLOSE, CLOSE844, CLOSE845 = pick('rec', (1.0, 1.0), ROOT_WAIT_844, ROOT_WAIT_845)
TOOLS = round(max(LIKE['tools844']['hx'], LIKE['tools845']['hx']), 2)
REST_SZ = round(max(LIKE['rest844']['hx'], LIKE['rest845']['hx']), 2)
EDS_EST, E2, E3 = pick('eds', EDS_SCALE)
CHECK, C2, C3 = pick('chk', CHK_SCALE)
GT, GT2, GT3 = pick('gtool', (1.0, 1.0))
GR, G2, G3 = pick('gates', GATE_SCALE)
GATES = round(GT + GR, 2)
ENTRIES, N2, N3 = pick('ent', ENT_SCALE, WAIT_6E_844, WAIT_6E_845)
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
L.append('b846 -- STEP ZERO, (R456)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b846_price.py, committed before its run, from the step rows of b844 and b845 ((3)(a), (b)), each part the larger of the two acts` spans')
L.append('### scaled to this act`s 15 editions by 152 keys; its json data/b846_price.json written by the same run. An estimate is the seat`s and printed so.')
L.append('### THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it, the root`s wait, the wait of (6)(e) and the hours' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### paused at the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k in sorted(LIKE):
    L.append('  %-9s %s' % (k, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): the larger of b844`s and b845`s, each with its root`s wait apart; the root`s question before the closing page ((14))')
L.append('  b844: %.2f h less %d s = %.2f h ; b845: %.2f h less %d s = %.2f h ; THE PRICE %.2f h' % (
    LIKE['rec844']['h'], ROOT_WAIT_844, CLOSE844, LIKE['rec845']['h'], ROOT_WAIT_845, CLOSE845, CLOSE))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e): (4), THEN (5), THEN (7), THEN (6), THEN (9); EACH THE LARGER OF b844`S AND b845`S, SCALED')
L.append('  (2)(fx) SZ  THE CLOSE TOOL, THE LEDGER-LINES TOOL AND THE TOOL FOR ERRATA, with the eleven tools carried, set and run dry | %.2f h' % TOOLS)
L.append('  (4)    C1  THE EDITIONS by the keys tool at %d keys in %d papers, written with their REGISTRY blocks, pushed and read back | %.2f h (b844 %.2f by %.2f ; b845 %.2f by %.2f)' % (NKEYS, NPAPERS, EDS_EST, E2, EDS_SCALE[0], E3, EDS_SCALE[1]))
L.append('  (5)(7) C2  THE FIVE CHECKS (re-pin, builder, reader`s scan, (5)(d) over %d keys of groups M, C and L, (5)(e) over the %d entries written) AND THE SEARCH OF (7) | %.2f h (b844 %.2f by %.1f ; b845 %.2f by %.1f)' % (NPROSE, NGLOSS, CHECK, C2, CHK_SCALE[0], C3, CHK_SCALE[1]))
L.append('  (6)    C3  THE GATE TOOLS (%.2f h: b844 %.2f ; b845 %.2f) AND THE FIFTEEN GATES in the order of (3)(c), each read by hand (%.2f h: b844 %.2f ; b845 %.2f, each by its factor) | %.2f h ; THE LAST GATE READ BEGUN, AS PRICED, AT HOUR %.2f' % (GT, GT2, GT3, GR, G2, G3, GATES, LAST_GATE_AT))
L.append('  (6)    C3  THE ENTRIES, THE ONE QUESTION OF (6)(e) WHERE AN ITEM STANDS (its wait APART), THE MAPS REBUILT | %.2f h (b844 %.2f less %d s ; b845 %.2f less %d s, each by its factor)' % (ENTRIES, N2, WAIT_6E_844, N3, WAIT_6E_845))
L.append('  (9)    C4  [L1], THE FIFTEEN DATED LINES OF ERRATA AND THE REGISTRY ROWS | %.2f h (b844 %.2f ; b845 %.2f, each by its factor)' % (LEDGER, D2, D3))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO %.2f h ; THE TOOLS %.2f h' % (SPENT, REST_SZ, TOOLS))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R456)(3)(a), (b), (c)): 6 hours of the clock from the opening row, the root`s wait and the wait of (6)(e) apart, each printed with its length, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 6 hours end at %s with no pause and both waits apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + the editions %.2f + the checks and search %.2f + the gates %.2f + the entries %.2f + the ledger, ERRATA and registry %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    SZ, EDS_EST, CHECK, GATES, ENTRIES, LEDGER, CLOSE, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 7 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, to %s' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and both waits apart; a pause or a wait moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE SHARES ((3)(c)): STEP ZERO WHOLE BEFORE COMPONENT 1 ; THE LAST GATE READ BEGUN BY HOUR %.2f, %s (the ruling`s hour 4 or the close`s hour %.2f, whichever is sooner); '
         'a paper whose gate read has not begun by that hour is carried to the next act by one line of the closing, its edition written and unaltered, its predecessor standing inside; '
         'the order where the hour presses: the five papers of the catalogue`s passages first, A Place to Stand, The Instructions, The Exclusion Argument, Exhaustive Enumeration and The Unconditional Surround, then Paths to the Critical Line, The Residue and the Alpoge paper before the rest' % (
             LAST_GATE_BEGIN, at(LAST_GATE_BEGIN), BEGIN_CLOSE))
L.append('    THE PRICE`S OWN HOUR FOR THE LAST GATE READ: %.2f, %s -- %s' % (LAST_GATE_AT, at(LAST_GATE_AT), 'BEFORE THE RULING`S HOUR' if LAST_GATE_AT <= LAST_GATE_BEGIN else 'AFTER THE RULING`S HOUR: A PAPER MAY BE CARRIED BY THE DEFAULT, THE ORDER OF (3)(c) GOVERNING'))
L.append('')
L.append('## THE DISPATCH CAP ((15)): %d, no module built, no toolchain called and no dispatch sent' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (the larger of b844`s and b845`s, the waits apart), BEGUN BY HOUR %.2f ; '
         'THE LAST GATE BEGUN BY HOUR %.2f (PRICED AT %.2f) ; THE SUM %.2f h AGAINST 6 h ; THE CEILING %.2f h ; BOTH WAITS APART ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (
             SPENT, CLOSE, BEGIN_CLOSE, LAST_GATE_BEGIN, LAST_GATE_AT, LO, CEIL_TAKEN))
text = NL.join(L) + NL
for v in LIKE.values():
    v.pop('hx')
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         close_record=dict(price=CLOSE, b844=CLOSE844, b845=CLOSE845, root_wait_844_s=ROOT_WAIT_844, root_wait_845_s=ROOT_WAIT_845), begin_close_h=BEGIN_CLOSE,
         last_gate_begin_h=LAST_GATE_BEGIN, last_gate_priced_h=LAST_GATE_AT, tools_h=TOOLS, editions_h=EDS_EST,
         check_h=CHECK, gates_h=GATES, entries_h=ENTRIES, ledger_h=LEDGER, rest_sz_h=REST_SZ,
         scales=dict(editions=EDS_SCALE, checks=CHK_SCALE, gates=GATE_SCALE, entries=ENT_SCALE, ledger=LEDGER_SCALE),
         waits_apart=['root', '(6)(e)'], sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b846_price.txt', text), ('b846_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
