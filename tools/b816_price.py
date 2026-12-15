# -*- coding: utf-8 -*-
"""b816 step zero, (R426)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b815_price.py's form (the papers act's), its rows set to (R426)'s parts, priced as (3)(a) and (b) name: from b815's step rows (the
papers act of seven editions before this one) and b812's. THE RECORD CLOSE is priced from each of the two acts' own rows, the root's wait
(each act's closing page) and the pause at the author's word set apart; the larger of the two is the price, the record having shown prices
low (data/b810_misses.txt (1)), and the hour the close must begin is printed. The like rows of the other parts are read from the acts' step
banks by their two rows' times and commits, never typed; each figure the seat sets is printed as the seat's, beside the rows it rests on.
The gate of this act is A Place to Stand alone, read by hand beside the list of data/b815_gate_read_APTS.txt; b815's gate of the same paper
(its rows 15 to 16) is its like row. The shares of (3)(c) are the ruling's: the one edition written and pushed inside the half hour that
follows step zero, the gate read begun by hour 1 or the close's hour where that is sooner. Where the table's sum passes 2 hours, the sum is
the ceiling, to 3 hours and no further, and no miss is entered for the difference ((3)(b)). A pause the author asks for stops the clock
((3)(a)); none stands at this table, and the hours paused are printed 0. No dispatch at this act ((15)): the cap 0. Writes
data/b816_price.txt and data/b816_price.json, each whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b816_price.py dry|write
"""
import datetime as DT
import io
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
NL = '\n'
CEIL = 2.0
CEIL_MAX = 3.0
EDITIONS_AFTER_SZ = 0.5
GATE_BY = 1.0
PAUSED = 0.0
NPAPERS = 1
NKEYS = 6
ROOT_WAIT = dict(b815=52,     # ### data/b815_closing.txt :8, THE ROOT`S WAIT: asked 22:31:58.972Z, answered 22:32:50.689Z, 52 s (0.01 h), apart
                 b812=1402)   # ### data/b812_closing.txt :9, THE ROOT`S WAIT: 1402 s (0.39 h), apart
PAUSE_812 = 157               # ### data/b812_closing.txt :7, paused 157 s (0.04 h) at the author`s word, apart


def rows(act):
    return json.load(io.open(os.path.join(D, '%s_steps.json' % act), encoding='utf-8'))['rows']


def t(s):
    return DT.datetime.strptime(s[:19], '%Y-%m-%dT%H:%M:%S')


def span(act, a, b):
    r = rows(act)
    x, y = r[a - 1], r[b - 1]
    h = (t(y['at']) - t(x['at'])).total_seconds() / 3600.0
    return dict(act=act, a=a, b=b, at_a=x['at'][11:19], at_b=y['at'][11:19], ca=x['commit'][:8], cb=y['commit'][:8], h=round(h, 2),
                hx=h, pa=x.get('phase'), pb=y.get('phase'))


def show(s):
    return '%s rows %d to %d, %s to %s, %.2f h (%s to %s)' % (s['act'], s['a'], s['b'], s['at_a'], s['at_b'], s['h'], s['ca'], s['cb'])


OPEN = rows('b816')[0]
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    rec815=span('b815', 35, 39),     # b815's record close: its close tool and remote-heads reader committed (e6a74f58) to its closing page (51db813d), the root's wait inside
    rec812=span('b812', 22, 29),     # b812's close begun (a8d7cda4) to its closing page (ebf01c1c), the root's wait and the pause inside
    eds815=span('b815', 7, 12),      # b815's keys and registry tools carried, from the read of Tate banked, to its seven editions, REGISTRY blocks, banks and the papers' push read back
    eds812=span('b812', 6, 10),      # b812's last step-zero commit to its two editions, REGISTRY blocks and editions bank
    chk815=span('b815', 12, 14),     # b815's re-pin reader and builder carried and run over seven editions
    chk812=span('b812', 10, 12),     # b812's re-pin reader and builder carried and run
    gtools815=span('b815', 14, 15),  # b815's gate and refcompare tools carried and committed
    gate815=span('b815', 15, 16),    # b815's gate 1 of 7, A Place to Stand v7.11, with its refcompare bank and the seat's read of four items
    gates812=span('b812', 13, 15),   # b812's two gate reads, the gate tools committed to the last read banked
    ent815=span('b815', 23, 25),     # b815's entry tool carried, to entry 1, A Place to Stand on the author's answer
    ent812=span('b812', 15, 18),     # b812's entry tool and its two entries without a question
    ledger815=span('b815', 31, 34),  # b815's ERRATA and ledger-lines tools to the banks of [L1], seven dated lines and the entry
    ledger812=span('b812', 18, 21),  # b812's ledger tools to the banks of its ledger line and dated lines of ERRATA
)
assert LIKE['rec815']['ca'] == 'e6a74f58' and LIKE['rec815']['cb'] == '51db813d', LIKE['rec815']
assert LIKE['rec812']['ca'] == 'a8d7cda4' and LIKE['rec812']['cb'] == 'ebf01c1c' and LIKE['rec812']['pb'] == 'closing', LIKE['rec812']
assert LIKE['eds815']['ca'] == 'c65de89c' and LIKE['eds815']['cb'] == '55d27542', LIKE['eds815']
assert LIKE['chk815']['cb'] == '0d0b0ede' and LIKE['gate815']['ca'] == 'a59d8131' and LIKE['gate815']['cb'] == 'e17d3d44', (LIKE['chk815'], LIKE['gate815'])
assert LIKE['ent815']['cb'] == '124ac6ae' and LIKE['ledger815']['cb'] == '9e5325b7', (LIKE['ent815'], LIKE['ledger815'])
assert LIKE['gates812']['ca'] == 'e5521d29' and LIKE['gates812']['cb'] == '7f33b38b', LIKE['gates812']
CLOSES = dict(
    b815=round(LIKE['rec815']['hx'] - ROOT_WAIT['b815'] / 3600.0, 2),
    b812=round(LIKE['rec812']['hx'] - ROOT_WAIT['b812'] / 3600.0 - PAUSE_812 / 3600.0, 2),
)
CLOSE_ACT = max(CLOSES, key=lambda k: CLOSES[k])
CLOSE = CLOSES[CLOSE_ACT]
BEGIN_CLOSE = round(CEIL - CLOSE, 2)
GATE_BEGIN = min(GATE_BY, BEGIN_CLOSE)
GATE_EST = round(max(LIKE['gate815']['hx'], LIKE['gates812']['hx'] / 2.0) + LIKE['gtools815']['hx'], 2)  # the larger of b815's APTS gate and b812's gate, with the tools carried as b815 carried them
EDS_EST = round(max(LIKE['eds815']['hx'], LIKE['eds812']['hx']), 2)   # the larger of the two acts' editions rows, the tools carried whole as at b815
CHECK = round(max(LIKE['chk815']['hx'], LIKE['chk812']['hx']), 2)     # the larger of the two acts' re-pin and builder rows
ENTRIES = round(max(LIKE['ent815']['hx'], LIKE['ent812']['hx'] / 2.0 + 0.05), 2)  # one entry, the tool carried and the maps rebuilt at it
LEDGER = round(max(LIKE['ledger815']['hx'], LIKE['ledger812']['hx']), 2)  # [L1], one dated line of ERRATA, no entry, and the registry row
REST_SZ = 0.20      # the seat's figure for the rest of step zero: the list of (3)(d), the ferry scan, the intake, the misses, the read-first and step-zero banks, the events, the push
QUESTIONS = 0.10    # the seat's figure for one question of (6)(e) where an item stands, its wait counted inside the ceiling; none where no item stands
DISPATCH_CAP = 0
L = []
L.append('b816 -- STEP ZERO, (R426)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b816_price.py, committed before its run, from b815`s step rows and b812`s ((3)(a), (b)); its json')
L.append('### data/b816_price.json written by the same run. An estimate is the seat`s and printed so. No figure of the navigator`s workspace enters this table.')
L.append('### THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it, the root`s wait and the hours paused at' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('rec815', 'b815`s record close, its close tool committed to its closing page, the root`s wait inside it'),
                ('rec812', 'b812`s record close, the close begun to its closing page, the root`s wait and the pause inside it'),
                ('eds815', 'b815`s keys and registry tools carried to its seven editions by 36 keys, their REGISTRY blocks, banks and the papers` push read back'),
                ('eds812', 'b812`s two editions with their REGISTRY blocks and editions bank, from its last step-zero commit'),
                ('chk815', 'b815`s re-pin reader and builder carried and run over seven editions'),
                ('chk812', 'b812`s re-pin reader and builder carried and run'),
                ('gtools815', 'b815`s gate and refcompare tools carried and committed'),
                ('gate815', 'b815`s gate 1 of 7, A Place to Stand v7.11, the refcompare bank and the seat`s read of four items'),
                ('gates812', 'b812`s two gate reads, the gate tools committed to the last read banked'),
                ('ent815', 'b815`s entry tool carried, to entry 1, A Place to Stand on the author`s answer'),
                ('ent812', 'b812`s entry tool and its two entries'),
                ('ledger815', 'b815`s ERRATA and ledger-lines tools to the banks of [L1], seven dated lines and the entry'),
                ('ledger812', 'b812`s ledger tools to the banks of its ledger line and dated lines of ERRATA')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): each act`s record close with its root`s wait and its pause apart; the larger the price')
L.append('  b815: %.2f h less its root`s wait of %d s = %.2f h' % (LIKE['rec815']['h'], ROOT_WAIT['b815'], CLOSES['b815']))
L.append('  b812: %.2f h less its root`s wait of %d s and its pause of %d s = %.2f h' % (LIKE['rec812']['h'], ROOT_WAIT['b812'], PAUSE_812, CLOSES['b812']))
L.append('  THE RECORD CLOSE: %.2f h, %s`s, THE PRICE' % (CLOSE, CLOSE_ACT))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside %d hours: hour %.2f, %sZ (with no pause and the root`s wait apart; a pause moves it by its own length)' % (
    CEIL, BEGIN_CLOSE, (T0 + DT.timedelta(hours=BEGIN_CLOSE)).isoformat()))
L.append('')
L.append('## THE SHARES OF (3)(c), THE RULING`S')
L.append('  (4)    C1  THE ONE EDITION by the keys tool at %d keys, the synthetic rows run first, the composition against part 2`s digest, '
         'written beside its source with its REGISTRY block, the papers` commit pushed and read back | inside the %.1f h after step zero`s last commit | %.2f h, the larger of %s and %s' % (
             NKEYS, EDITIONS_AFTER_SZ, EDS_EST, show(LIKE['eds815']), show(LIKE['eds812'])))
L.append('  (4)(d), (5) C1  THE RE-PIN READER over the edition and THE BUILDER`S CHECK | %.2f h, the larger of %s and %s' % (CHECK, show(LIKE['chk815']), show(LIKE['chk812'])))
L.append('  (6)    C2  THE ONE GATE, A Place to Stand v7.12, the read by hand beside the list of data/b815_gate_read_APTS.txt, banked and pushed | %.2f h: '
         'the larger of b815`s gate of the same paper (%.2f h) and half b812`s two (%.2f h), with the tools carried (%.2f h) ; THE GATE READ BEGUN BY HOUR %.2f, %sZ' % (
             GATE_EST, LIKE['gate815']['h'], LIKE['gates812']['hx'] / 2.0, LIKE['gtools815']['h'], GATE_BEGIN, (T0 + DT.timedelta(hours=GATE_BEGIN)).isoformat()))
L.append('  (6)    C2  THE ONE ENTRY with the maps rebuilt at it | %.2f h, the larger of %s and half of %s with 0.05 h' % (ENTRIES, show(LIKE['ent815']), show(LIKE['ent812'])))
L.append('  (6)(e) C2  THE ONE QUESTION where an item stands, its wait inside the ceiling | %.2f h, the seat`s figure' % QUESTIONS)
L.append('  (9)    C3  THE LEDGER LINE [L1], THE ONE DATED LINE OF ERRATA (NO ENTRY) AND THE REGISTRY ROW | %.2f h, the larger of %s and %s' % (LEDGER, show(LIKE['ledger815']), show(LIKE['ledger812'])))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat`s %.2f h in the sum, printed so' % (SPENT, REST_SZ))
L.append('')
SZ = SPENT + REST_SZ
LO = round(SZ + EDS_EST + CHECK + GATE_EST + ENTRIES + QUESTIONS + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
L.append('## THE CEILING AND THE HOURS ((R426)(3)(a), (b), (c)): 2 hours of the clock from the opening row, the root`s wait apart, the waits for the other answers inside it, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 2 hours end at %sZ with no pause and the root`s wait apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (
    T0.isoformat(), (T0 + DT.timedelta(hours=CEIL)).isoformat(), PAUSED))
L.append('  THE EDITION WRITTEN AND PUSHED INSIDE %.1f h OF STEP ZERO`S LAST COMMIT (by hour %.2f where step zero ends at the seat`s figure) ; THE GATE READ BEGUN BY HOUR %.2f, %sZ (hour 1 or the close`s hour %.2f, '
         'whichever is sooner); where the read has not begun by then the paper is carried by one line of the closing, its edition written and unaltered' % (
             EDITIONS_AFTER_SZ, SZ + EDITIONS_AFTER_SZ, GATE_BEGIN, (T0 + DT.timedelta(hours=GATE_BEGIN)).isoformat(), BEGIN_CLOSE))
L.append('  THE SUM: step zero %.2f h + the edition %.2f + the re-pin reader and the builder`s check %.2f + the gate %.2f + the entry %.2f + the question %.2f + the ledger, ERRATA and registry %.2f + the close %.2f '
         '= %.2f h against %d h -> %s' % (SZ, EDS_EST, CHECK, GATE_EST, ENTRIES, QUESTIONS, LEDGER, CLOSE, LO, CEIL,
                                         'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 3 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h' % CEIL_TAKEN)
L.append('')
L.append('## THE DISPATCH CAP ((15)): %d, nothing built and no dispatch sent' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (%s`s, the larger of two, the root`s wait and the pause apart), BEGUN BY HOUR %.2f ; THE EDITION INSIDE 0.5 h OF STEP ZERO ; '
         'THE GATE BEGUN BY HOUR %.2f ; THE SUM %.2f h AGAINST 2 h ; THE CEILING %.2f h ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (SPENT, CLOSE, CLOSE_ACT, BEGIN_CLOSE, GATE_BEGIN, LO, CEIL_TAKEN))
text = NL.join(L) + NL
for v in LIKE.values():
    v.pop('hx')
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         closes=CLOSES, close_record=dict(price=CLOSE, act=CLOSE_ACT, root_waits_s=ROOT_WAIT, pause_812_s=PAUSE_812), begin_close_h=BEGIN_CLOSE,
         editions_after_stepzero_h=EDITIONS_AFTER_SZ, gate_begin_h=GATE_BEGIN, gate_h=GATE_EST,
         editions_h=EDS_EST, check_h=CHECK, entries_h=ENTRIES, questions_h=QUESTIONS, ledger_h=LEDGER, sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b816_price.txt', text), ('b816_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
elif sys.argv[1:] != ['dry']:
    sys.exit(__doc__)
