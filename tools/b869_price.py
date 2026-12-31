# -*- coding: utf-8 -*-
"""b869 step zero, (R479)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

Carried from tools/b864_price.py (data/b869_carry_price.txt) and written again whole for this act: (3)(a) says "the seat's table, priced
from the step rows of b864, governs by (b)", so each part is priced from b864's own step rows (data/b864_steps.json: three editions by
12 keys, three gates with items 0, three entries without a question, (5)(d) over 9 keys, three lines of ERRATA, the table of (17)(g),
its ledger line and its close), scaled to this act's count where the part is a paper's or a key's (the editions by keys, 11 of 12; the
gates, the entries and the ERRATA lines by papers, 2 of 3; (5)(d) by the keys of its group, 9 of 9), unscaled where it is a fixed
procedure or a walk of the twenty (the tools, the checks and the search, the table, the ledger line, the close). b864's kernels of (17)
and the row of [S] are no part of this act and are not priced. The seat's own estimate where no act before priced the part: the tool of
(5)(d) for the polynomials. The close is priced first, the larger of b864's and b867's. Where the sum passes 3 hours, the sum is the
ceiling, to 5 hours and no further, with no miss entered ((3)(b)). The shares ((3)(c)): step zero whole before component 1; the gates
the part after the editions, the checks of (5)(a) to (c) and (e) and the search, ahead of every other; the last gate read begun by hour 2,
with no default. The root's wait and the wait of (6)(e) are set apart; no pause stands at this table. No module is built, no toolchain
is called and no dispatch is priced ((15)). Writes data/b869_price.txt and data/b869_price.json, each new.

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
LAST_GATE_BY = 2.0
PAUSED = 0.0
NPAPERS = 2
NKEYS = 11
NKEYS_F = 9
EST = dict(
    rest_sz=0.15,     # the list of files written after the lock, the ferry scan, intake, readfirst, the step-zero, events and defects banks
    poly=0.15,        # (5)(d): the seat's tool for the five polynomials, written, committed and run
)
CLOSE_866 = 0.35      # ### b867's close as its price table priced it (data/b867_price.txt, the close 0.35 h)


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


OPEN = rows('b869')[0]
assert OPEN['commit'].startswith('0e6023d2'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    tools864=span('b864', 6, 11),     # b864's tools carried and set, the ledger tool of [S], the READMEs tool and the levelling route, the dry runs and intake
    eds864=span('b864', 12, 16),      # b864's source row, keys applied, three editions, the registry blocks, pushed and read back
    chk864=span('b864', 16, 18),      # b864's re-pin reader and builder check
    gates864=span('b864', 18, 21),    # b864's three gate reads, each banked and pushed
    ent864=span('b864', 21, 25),      # b864's safe tool set and its three entries without a question, the maps rebuilt
    scan864=span('b864', 25, 27),     # b864's glossary bank, reader's scan and search
    sent864=span('b864', 27, 28),     # b864's (5)(d) over the 9 keys of group E
    err864=span('b864', 28, 29),      # b864's three dated lines of ERRATA
    table864=span('b864', 34, 35),    # b864's table of (17)(g)
    ledger864=span('b864', 35, 36),   # b864's [L1]
    close864=span('b864', 36, 40),    # b864's close: the page, the root put before it, the step rows after
)
CHK = (('tools864', '1235e2be', 'd9b72114'), ('eds864', '5b995110', '7fc95ebe'), ('chk864', '7fc95ebe', 'f27b5033'),
       ('gates864', 'f27b5033', 'f0bd80d8'), ('ent864', 'f0bd80d8', 'f72351f5'), ('scan864', 'f72351f5', '3afb05f1'),
       ('sent864', '3afb05f1', 'a05dbdb1'), ('err864', 'a05dbdb1', '83b00533'), ('table864', '6bca7b77', '350c9f0f'),
       ('ledger864', '350c9f0f', '84757edd'), ('close864', '84757edd', 'a2095c1a'))
for k, a_, b_ in CHK:
    assert LIKE[k]['ca'] == a_ and LIKE[k]['cb'] == b_, (k, LIKE[k])


def h(k, sc=1.0):
    return sc * LIKE[k]['hx']


CLOSE = round(max(h('close864'), CLOSE_866), 2)
TOOLS = round(h('tools864'), 2)
EDS = round(h('eds864', NKEYS / 12.0), 2)
CHECK = round(h('chk864') + h('scan864'), 2)
GATES = round(h('gates864', NPAPERS / 3.0), 2)
ENTRIES = round(h('ent864', NPAPERS / 3.0), 2)
SENT = round(h('sent864', NKEYS_F / 9.0) + EST['poly'], 2)
ERR = round(h('err864', NPAPERS / 3.0), 2)
TABLE = round(h('table864'), 2)
LEDGER = round(h('ledger864'), 2)
SZ = round(SPENT + EST['rest_sz'] + TOOLS, 2)
BEFORE_GATES = round(SZ + EDS + CHECK, 2)
LAST_GATE_AT = round(BEFORE_GATES + GATES * (NPAPERS - 1) / NPAPERS, 2)
LO = round(SZ + EDS + CHECK + GATES + ENTRIES + SENT + ERR + TABLE + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
LAST_GATE_BEGIN = min(LAST_GATE_BY, BEGIN_CLOSE)

L = []
L.append('b869 -- STEP ZERO, (R479)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS AND THE SEAT`S ESTIMATES, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b869_price.py, committed before its run, from the step rows of b864 ((3)(a), (b)), with b867`s priced close beside b864`s,')
L.append('### each part scaled to this act`s %d editions by %d keys where its part is a paper`s or a key`s; the polynomials of (5)(d) by the seat`s own estimate; its json data/b869_price.json written by the same run.' % (NPAPERS, NKEYS))
L.append('### THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it; the root`s wait and the wait of (6)(e) printed apart and not counted.' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k in sorted(LIKE):
    L.append('  %-10s %s' % (k, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): the larger of b864`s and b867`s; the root`s question before the closing page ((14))')
L.append('  b864: %.2f h ; b867: %.2f h as priced ; THE PRICE %.2f h' % (LIKE['close864']['h'], CLOSE_866, CLOSE))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e): (4), THEN (5)(a) TO (c) AND (e), THEN (7), THEN (6), THEN (5)(d), THEN (9)`S ERRATA, THEN (17), THEN [L1]')
L.append('  (3)      SZ  STEP ZERO SPENT %.2f h to this table ; THE REST OF STEP ZERO %.2f h (the seat`s estimate)' % (SPENT, EST['rest_sz']))
L.append('  (2)(ii)  SZ  THE TOOLS OF b864 AND OF b867 CARRIED, SET AND RUN DRY | %.2f h (b864 %.2f, unscaled)' % (TOOLS, LIKE['tools864']['h']))
L.append('  (4)      C1  THE EDITIONS by the keys tool at %d keys in %d papers, with their REGISTRY blocks, pushed and read back | %.2f h (b864 %.2f by %d/12)' % (NKEYS, NPAPERS, EDS, LIKE['eds864']['h'], NKEYS))
L.append('  (5)(7)   C2  THE CHECKS OF (5)(a) TO (c) AND (e) AND THE SEARCH OF (7) | %.2f h (b864 %.2f and %.2f, unscaled)' % (CHECK, LIKE['chk864']['h'], LIKE['scan864']['h']))
L.append('  (6)      C3  THE TWO GATE READS, each banked and pushed before the next is begun | %.2f h (b864 %.2f by %d/3)' % (GATES, LIKE['gates864']['h'], NPAPERS))
L.append('  (6)      C3  THE ENTRIES, THE ONE QUESTION OF (6)(e) WHERE AN ITEM STANDS (its wait APART), THE MAPS REBUILT | %.2f h (b864 %.2f by %d/3)' % (ENTRIES, LIKE['ent864']['h'], NPAPERS))
L.append('  (5)(d)   C3  EACH SENTENCE, CELL AND LINE A KEY OF GROUP F WROTE SET BESIDE WHAT CARRIES IT, %d KEYS, THE POLYNOMIALS AMONG THEM | %.2f h (b864 %.2f by %d/9, and %.2f the seat`s estimate for the tool)' % (NKEYS_F, SENT, LIKE['sent864']['h'], NKEYS_F, EST['poly']))
L.append('  (9)      C4  THE TWO DATED LINES OF ERRATA | %.2f h (b864 %.2f by %d/3)' % (ERR, LIKE['err864']['h'], NPAPERS))
L.append('  (17)     C5  THE TABLE OF WHAT IS DEPOSITED BESIDE WHAT STANDS SINCE | %.2f h (b864 %.2f, unscaled)' % (TABLE, LIKE['table864']['h']))
L.append('  (9)      C6  [L1] TO OPEN_TRAILS, read back at the papers` remote | %.2f h (b864 %.2f)' % (LEDGER, LIKE['ledger864']['h']))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R479)(3)(a), (b), (c)): 3 hours of the clock from the opening row, the root`s wait and the wait of (6)(e) apart, each printed with its length, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 3 hours end at %s with no pause and the waits apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + the editions %.2f + the checks and search %.2f + the gates %.2f + the entries %.2f + (5)(d) %.2f + ERRATA %.2f + (17) %.2f + [L1] %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    SZ, EDS, CHECK, GATES, ENTRIES, SENT, ERR, TABLE, LEDGER, CLOSE, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 5 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, to %s' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and the waits apart; a pause or a wait moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE SHARES ((3)(c)): STEP ZERO WHOLE BEFORE COMPONENT 1 ; THE GATES THE PART AFTER THE EDITIONS, THE CHECKS OF (5)(a) TO (c) AND (e) AND THE SEARCH, AHEAD OF EVERY OTHER ; '
         'THE LAST GATE READ BEGUN BY HOUR %.2f, %s (the ruling`s hour 2 or the close`s hour %.2f, whichever is sooner); '
         'A GATE READ HAS NO DEFAULT: each of the two is made, and where one is not begun by its hour the seat goes on to it and prints the hour; '
         'a reading of (5)(d) not made by the hour the close must begin is printed NOT READ WITH ITS CAUSE' % (LAST_GATE_BEGIN, at(LAST_GATE_BEGIN), BEGIN_CLOSE))
L.append('    THE PRICE`S OWN HOUR FOR THE LAST GATE READ: %.2f, %s -- %s' % (LAST_GATE_AT, at(LAST_GATE_AT), 'BEFORE THE RULING`S HOUR' if LAST_GATE_AT <= LAST_GATE_BEGIN else 'AFTER THE RULING`S HOUR: THE GATE IS GONE ON TO, ITS HOUR PRINTED, NO DEFAULT'))
L.append('')
L.append('## THE TOOLCHAIN ((15)): no module built, no toolchain called, no Lean file in a commit ; THE DISPATCH CAP 0')
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (the larger of b864`s and b867`s), BEGUN BY HOUR %.2f ; '
         'THE LAST GATE BEGUN BY HOUR %.2f (PRICED AT %.2f), NO DEFAULT ; THE SUM %.2f h AGAINST 3 h ; THE CEILING %.2f h ; THE WAITS APART ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (
             SPENT, CLOSE, BEGIN_CLOSE, LAST_GATE_BEGIN, LAST_GATE_AT, LO, CEIL_TAKEN))
TXT = NL.join(L) + NL
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_max_h=CEIL_MAX, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED,
         like={k: dict((a, b) for a, b in v.items() if a != 'hx') for k, v in LIKE.items()},
         close_record=dict(price=CLOSE, close_866_h=CLOSE_866), begin_close_h=BEGIN_CLOSE,
         last_gate_begin_h=LAST_GATE_BEGIN, last_gate_priced_h=LAST_GATE_AT, gate_default=None,
         estimates=EST, tools_h=TOOLS, leftovers_h=0.0, table_h=TABLE,
         editions_h=EDS, check_h=CHECK, sentences_h=SENT, gates_h=GATES, entries_h=ENTRIES, errata_h=ERR, ledger_h=LEDGER,
         rest_sz_h=EST['rest_sz'], step_zero_whole_h=SZ,
         scales=dict(editions=NKEYS / 12.0, sentences=NKEYS_F / 9.0, gates=NPAPERS / 3.0, entries=NPAPERS / 3.0, errata=NPAPERS / 3.0),
         waits_apart=['root', '(6)(e)'], sum_h=LO, dispatch_cap=0)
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
