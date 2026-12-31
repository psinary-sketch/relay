# -*- coding: utf-8 -*-
"""b869 step zero, (R479)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

Carried from tools/b867_price.py (data/b869_carry_price.txt) and written again whole for this act: (3)(a) says "the seat's table, priced
from the step rows of b867, governs by (b)", so each part is priced from b867's own step rows (data/b867_steps.json: one edition by 3
keys, one gate with items 0, one entry without a question, the checks and the search, one line of ERRATA, the table of (17), its ledger
line and its close), scaled to this act's count where the part is a key's or a read of the paper (the edition by keys, 10 of 3; the gate
read by the edition's length, v1.32 beside v3.25), unscaled where it is a fixed procedure or a walk of the twenty (the tools, the checks
and the search, the entry, the line of ERRATA, the table, the ledger line). The close is priced first: b867's own close from its step
rows with its root's wait set apart, beside b867's priced close, the larger. The seat's own estimate where b867 had no such part: the
read of (4)(f) at the page's image, the run of (4)(g), the check of (5)(d) over 9 keys of group G, the row of BIBLIOGRAPHY. Where the sum
passes 3 hours, the sum is the ceiling, to 5 hours and no further, with no miss entered ((3)(b)). The shares ((3)(c)): step zero whole
before component 1; the gate the part after the edition, the checks of (5) and the search, ahead of every other, its read begun by hour 2,
with no default. The root's wait, the wait of (6)(e) and the wait for the file of (4)(f) are set apart; no pause stands at this table. No
module is built, no toolchain is called and no dispatch is priced ((15)). Writes data/b869_price.txt and data/b869_price.json, each new.

  python -X utf8 -u tools/b869_price.py dry|write
"""
import datetime as DT
import io
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
NL = '\n'
CEIL = 3.0
CEIL_MAX = 5.0
GATE_BY = 2.0
PAUSED = 0.0
NKEYS = 10
NKEYS_867 = 3
LEN_EDITION = 124284     # ### v1.32, part 2's target
LEN_867 = 40566          # ### b867's edition v3.25
EST = dict(
    rest_sz=0.15,     # the list of files written after the lock, the ferry scan, intake, readfirst, the step-zero, events and defects banks
    watkins=0.30,     # (4)(f): the file found by its digest, copied apart, page 30 drawn by b776's means and its six rows read and banked
    poly=0.05,        # (4)(g): part 3 run once as committed, its print banked whole
    sent=0.30,        # (5)(d): each sentence of the 9 keys of group G set beside what carries it, the five parts apart
    bib=0.10,         # (9): the row of BIBLIOGRAPHY for Watkins, appended and read back
)
CLOSE_867_PRICED = 0.35   # ### b867's close as its price table priced it (data/b867_price.txt)
ROOT_WAIT_867 = 1485      # ### b867's root's wait, set apart (data/b867_closing.txt :6)


def rows(act):
    return json.load(io.open(os.path.join(D, '%s_steps.json' % act), encoding='utf-8'))['rows']


def t(s):
    return DT.datetime.strptime(s[:19], '%Y-%m-%dT%H:%M:%S')


def span(act, a, b, apart=0):
    r = rows(act)
    x, y = r[a - 1], r[b - 1]
    h = ((t(y['at']) - t(x['at'])).total_seconds() - apart) / 3600.0
    return dict(act=act, a=a, b=b, at_a=x['at'][11:19], at_b=y['at'][11:19], ca=x['commit'][:8], cb=y['commit'][:8], h=round(h, 2), hx=h, apart=apart)


def show(s):
    return '%s rows %d to %d, %s to %s, %.2f h (%s to %s)%s' % (s['act'], s['a'], s['b'], s['at_a'], s['at_b'], s['h'], s['ca'], s['cb'],
                                                              (' ; %d s of the root`s wait set apart' % s['apart']) if s['apart'] else '')


def at(h):
    return (T0 + DT.timedelta(hours=h)).isoformat() + 'Z'


OPEN = rows('b869')[0]
assert OPEN['commit'].startswith('dbf3d7bd'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    tools867=span('b867', 3, 9),      # b867's tools carried and set, the polynomials tool, the read-first bank, the list, the ferry scan, intake
    eds867=span('b867', 9, 12),       # b867's edition by 3 keys at part 2's digest, its REGISTRY block, pushed and read back
    chk867=span('b867', 12, 15),      # b867's re-pin reader, builder, reader's scan, glossary and search
    gate867=span('b867', 15, 16),     # b867's gate read of the criterion paper, banked and pushed
    ent867=span('b867', 16, 18),      # b867's safe tool set and its entry without a question, the maps rebuilt
    err867=span('b867', 18, 20),      # b867's dated line of ERRATA
    table867=span('b867', 20, 23),    # b867's table of (17), its tool mended twice, and its reader
    ledger867=span('b867', 23, 25),   # b867's [L1]
    close867=span('b867', 26, 29, ROOT_WAIT_867),   # b867's close: the page, the root put before it, the step rows after, the root's wait apart
)
CHK = (('tools867', 'a3c1914d', 'f6dad46c'), ('eds867', 'f6dad46c', '287dbe15'), ('chk867', '287dbe15', 'c0a15dc9'),
       ('gate867', 'c0a15dc9', '8c92a7ce'), ('ent867', '8c92a7ce', '7adae026'), ('err867', '7adae026', '416d5275'),
       ('table867', '416d5275', 'c7f8bacc'), ('ledger867', 'c7f8bacc', '5373152f'), ('close867', 'e3b8c066', '93862103'))
for k, a_, b_ in CHK:
    assert LIKE[k]['ca'] == a_ and LIKE[k]['cb'] == b_, (k, LIKE[k])


def h(k, sc=1.0):
    return sc * LIKE[k]['hx']


CLOSE = round(max(h('close867'), CLOSE_867_PRICED), 2)
TOOLS = round(h('tools867'), 2)
WATKINS = EST['watkins']
POLY = EST['poly']
EDS = round(h('eds867', NKEYS / float(NKEYS_867)), 2)
CHECK = round(h('chk867'), 2)
SENT = EST['sent']
GATE = round(h('gate867', LEN_EDITION / float(LEN_867)), 2)
ENTRY = round(h('ent867'), 2)
ERR = round(h('err867') + EST['bib'], 2)
TABLE = round(h('table867'), 2)
LEDGER = round(h('ledger867'), 2)
SZ = round(max(SPENT, 0.0) + EST['rest_sz'] + (0.0 if SPENT >= TOOLS else TOOLS - SPENT), 2)
GATE_AT = round(SZ + WATKINS + POLY + EDS + CHECK + SENT, 2)
LO = round(SZ + WATKINS + POLY + EDS + CHECK + SENT + GATE + ENTRY + ERR + TABLE + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
GATE_BEGIN = min(GATE_BY, BEGIN_CLOSE)

L = []
L.append('b869 -- STEP ZERO, (R479)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS AND THE SEAT`S ESTIMATES, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b869_price.py, committed before its run, from the step rows of b867 ((3)(a), (b)), with b867`s priced close beside its banked one,')
L.append('### the edition scaled by keys (%d of %d) and the gate read by the edition`s length (%d bytes beside %d); the parts b867 had not by the seat`s estimates; its json data/b869_price.json written by the same run.' % (NKEYS, NKEYS_867, LEN_EDITION, LEN_867))
L.append('### THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it; the root`s wait, the wait of (6)(e) and the wait for the file of (4)(f) printed apart and not counted.' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k in sorted(LIKE):
    L.append('  %-10s %s' % (k, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): the larger of b867`s banked close with its root`s wait apart and b867`s priced close; the root`s question before the closing page ((14))')
L.append('  b867 banked: %.2f h ; b867 priced: %.2f h ; THE PRICE %.2f h' % (LIKE['close867']['h'], CLOSE_867_PRICED, CLOSE))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e): (4)(f), (4)(g), (4)(a) TO (e), (5), (7), (6), (9)`S ERRATA AND BIBLIOGRAPHY, (17), [L1]')
L.append('  (3)      SZ  STEP ZERO SPENT %.2f h to this table ; THE REST OF STEP ZERO %.2f h (the seat`s estimate) ; b867`s tools part %.2f h, %s' % (
    SPENT, EST['rest_sz'], TOOLS, 'within the hours spent' if SPENT >= TOOLS else 'its remainder added'))
L.append('  (4)(f)   C1  THE ROWS OF WATKINS`S TABLE 4 READ AT THE PAGE`S IMAGE | %.2f h (the seat`s estimate)' % WATKINS)
L.append('  (4)(g)   C1  THE CONTROL OF THE POLYNOMIALS, PART 3 RUN ONCE | %.2f h (the seat`s estimate)' % POLY)
L.append('  (4)      C2  THE EDITION by the keys tool at %d keys, the synthetic rows, the REGISTRY block, pushed and read back | %.2f h (b867 %.2f by %d/%d)' % (NKEYS, EDS, LIKE['eds867']['h'], NKEYS, NKEYS_867))
L.append('  (5)(7)   C3  THE CHECKS OF (5)(a) TO (c) AND (e) AND THE SEARCH OF (7) | %.2f h (b867 %.2f, unscaled)' % (CHECK, LIKE['chk867']['h']))
L.append('  (5)(d)   C3  EACH SENTENCE A KEY OF GROUP G WROTE SET BESIDE WHAT CARRIES IT, 9 KEYS, THE FIVE PARTS APART | %.2f h (the seat`s estimate)' % SENT)
L.append('  (6)      C4  THE GATE READ, banked and pushed | %.2f h (b867 %.2f by %d/%d)' % (GATE, LIKE['gate867']['h'], LEN_EDITION, LEN_867))
L.append('  (6)      C4  THE ENTRY, OR THE ONE QUESTION OF (6)(e) WHERE AN ITEM STANDS (its wait APART), THE MAPS REBUILT | %.2f h (b867 %.2f)' % (ENTRY, LIKE['ent867']['h']))
L.append('  (9)      C5  THE DATED LINE OF ERRATA AND THE ROW OF BIBLIOGRAPHY | %.2f h (b867 %.2f, and %.2f the seat`s estimate for the row)' % (ERR, LIKE['err867']['h'], EST['bib']))
L.append('  (17)     C6  THE TABLE OF WHAT IS DEPOSITED BESIDE WHAT STANDS SINCE, AND ITS READER | %.2f h (b867 %.2f, unscaled)' % (TABLE, LIKE['table867']['h']))
L.append('  (9)      C7  [L1] TO OPEN_TRAILS, read back at the papers` remote | %.2f h (b867 %.2f)' % (LEDGER, LIKE['ledger867']['h']))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R479)(3)(a), (b), (c)): 3 hours of the clock from the opening row, the three waits apart, each printed with its length, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 3 hours end at %s with no pause and the waits apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + (4)(f) %.2f + (4)(g) %.2f + the edition %.2f + the checks and search %.2f + (5)(d) %.2f + the gate %.2f + the entry %.2f + ERRATA and BIBLIOGRAPHY %.2f + (17) %.2f + [L1] %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    SZ, WATKINS, POLY, EDS, CHECK, SENT, GATE, ENTRY, ERR, TABLE, LEDGER, CLOSE, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 5 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, to %s' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and the waits apart; a pause or a wait moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE SHARES ((3)(c)): STEP ZERO WHOLE BEFORE COMPONENT 1 ; THE GATE THE PART AFTER THE EDITION, THE CHECKS OF (5) AND THE SEARCH, AHEAD OF EVERY OTHER ; '
         'THE GATE READ BEGUN BY HOUR %.2f, %s (the ruling`s hour 2 or the close`s hour %.2f, whichever is sooner); '
         'THE GATE READ HAS NO DEFAULT: it is made, and where it is not begun by its hour the seat goes on to it and prints the hour; '
         'a reading of (5)(d) not made by the hour the gate read must begin is printed NOT READ WITH ITS CAUSE' % (GATE_BEGIN, at(GATE_BEGIN), BEGIN_CLOSE))
L.append('    THE PRICE`S OWN HOUR FOR THE GATE READ: %.2f, %s -- %s' % (GATE_AT, at(GATE_AT), 'BEFORE THE RULING`S HOUR' if GATE_AT <= GATE_BEGIN else 'AFTER THE RULING`S HOUR: WHERE THE HOUR PRESSES THE GATE READ IS BEGUN AHEAD OF WHAT IT DOES NOT NEED, ITS HOUR PRINTED, NO DEFAULT'))
L.append('')
L.append('## THE TOOLCHAIN ((15)): no module built, no toolchain called, no Lean file in a commit ; THE DISPATCH CAP 0')
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h, BEGUN BY HOUR %.2f ; '
         'THE GATE READ BEGUN BY HOUR %.2f (PRICED AT %.2f), NO DEFAULT ; THE SUM %.2f h AGAINST 3 h ; THE CEILING %.2f h ; THE WAITS APART ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (
             SPENT, CLOSE, BEGIN_CLOSE, GATE_BEGIN, GATE_AT, LO, CEIL_TAKEN))
TXT = NL.join(L) + NL
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_max_h=CEIL_MAX, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED,
         like={k: dict((a, b) for a, b in v.items() if a != 'hx') for k, v in LIKE.items()},
         close_record=dict(price=CLOSE, close_867_priced_h=CLOSE_867_PRICED, root_wait_867_s=ROOT_WAIT_867), begin_close_h=BEGIN_CLOSE,
         gate_begin_h=GATE_BEGIN, gate_priced_h=GATE_AT, gate_default=None,
         estimates=EST, tools_h=TOOLS, watkins_h=WATKINS, poly_h=POLY, editions_h=EDS, check_h=CHECK, sentences_h=SENT, gate_h=GATE,
         entry_h=ENTRY, errata_bib_h=ERR, table_h=TABLE, ledger_h=LEDGER, step_zero_whole_h=SZ,
         scales=dict(editions=NKEYS / float(NKEYS_867), gate=LEN_EDITION / float(LEN_867)),
         waits_apart=['root', '(6)(e)', '(4)(f) file'], sum_h=LO, dispatch_cap=0)
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
print(TXT)
if sys.argv[1:] == ['write']:
    for name, body in (('b869_price.txt', TXT), ('b869_price.json', json.dumps(J, indent=1, ensure_ascii=False) + NL)):
        p = os.path.join(D, name)
        with io.open(p, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s %d bytes' % (name, len(body.encode('utf-8'))))
elif sys.argv[1:] != ['dry']:
    sys.exit('usage: dry|write')
