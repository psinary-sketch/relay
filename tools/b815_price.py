# -*- coding: utf-8 -*-
"""b815 step zero, (R425)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b814_price.py's form (the papers act's), its rows set to (R425)'s parts, priced as (3)(a) and (b) name: from b814's step rows (the
papers act of twenty editions before this one) and b812's. THE RECORD CLOSE is priced from each of the two acts' own rows, the root's wait
(each act's closing page) and the pause at the author's word set apart; the larger of the two is the price, the record having shown prices
low (data/b810_misses.txt (1)), and the hour the close must begin is printed. The like rows of the other parts are read from the acts' step
banks by their two rows' times and commits, never typed; each figure the seat sets is printed as the seat's, beside the rows it rests on.
The read of Tate's thesis of (4)(e) has no like row in either act and is the seat's figure alone, printed so. The shares of (3)(c) are the
ruling's: the seven editions written and pushed inside the hour that follows step zero, the last gate read begun by hour 3 or the close's
hour where that is sooner. Where the table's sum passes 4 hours, the sum is the ceiling, to 6 hours and no further, and no miss is entered
for the difference ((3)(b)). A pause the author asks for stops the clock ((3)(a)); none stands at this table, and the hours paused are
printed 0. No dispatch at this act ((15)): the cap 0. Writes data/b815_price.txt and data/b815_price.json, each whole, once (mode x); `dry`
writes nothing.

  python -X utf8 -u tools/b815_price.py dry|write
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
CEIL_MAX = 6.0
EDITIONS_AFTER_SZ = 1.0
GATE_BY = 3.0
PAUSED = 0.0
NPAPERS = 7
NKEYS = 36
ROOT_WAIT = dict(b814=190,    # ### data/b814_closing.txt :9, THE ROOT`S WAIT: asked 18:51:11.075Z, answered 18:54:20.819Z, 190 s (0.05 h), apart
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


OPEN = rows('b815')[0]
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    rec814=span('b814', 64, 70),     # b814's record close: its close tool and remote-heads reader committed (be5401f0) to its closing page (17150d0c), the root's wait inside
    rec812=span('b812', 22, 29),     # b812's close begun (a8d7cda4) to its closing page (ebf01c1c), the root's wait and the pause inside
    eds814=span('b814', 5, 10),      # b814's last step-zero commit to its nineteen editions, REGISTRY blocks and the editions and registry banks
    eds812=span('b812', 6, 10),      # b812's last step-zero commit to its two editions, REGISTRY blocks and editions bank
    chk814=span('b814', 10, 12),     # b814's re-pin reader and builder carried and run over nineteen editions
    chk812=span('b812', 10, 12),     # b812's re-pin reader and builder carried and run
    gates814=span('b814', 21, 37),   # b814's gates 4 to 20, sixteen reads after the author's word [W9], gate 4's bank to gate 20's
    gtools814=span('b814', 12, 13),  # b814's gate and refcompare tools carried and committed
    gates812=span('b812', 13, 15),   # b812's two gate reads, the gate tools committed to the last read banked
    ent814=span('b814', 37, 58),     # b814's entry tool carried and committed, to its twenty entries without a question
    ent812=span('b812', 15, 18),     # b812's entry tool and its two entries without a question
    ledger814=span('b814', 59, 63),  # b814's ERRATA and ledger-lines tools to the banks of [L1] and twenty dated lines
    ledger812=span('b812', 18, 21),  # b812's ledger tools to the banks of its ledger line and dated lines of ERRATA
)
assert LIKE['rec814']['ca'] == 'be5401f0' and LIKE['rec814']['cb'] == '17150d0c' and LIKE['rec814']['pb'] == 'closing', LIKE['rec814']
assert LIKE['rec812']['ca'] == 'a8d7cda4' and LIKE['rec812']['cb'] == 'ebf01c1c' and LIKE['rec812']['pb'] == 'closing', LIKE['rec812']
assert LIKE['eds814']['ca'] == '68197708' and LIKE['eds814']['cb'] == '5faed420', LIKE['eds814']
assert LIKE['chk814']['cb'] == '5e7ef24c' and LIKE['gates814']['ca'] == '95e9aea5' and LIKE['gates814']['cb'] == '09a17f11', (LIKE['chk814'], LIKE['gates814'])
assert LIKE['gtools814']['cb'] == 'a38a301f' and LIKE['ent814']['cb'] == 'a5eb9610' and LIKE['ledger814']['cb'] == '7ea8cb47', (LIKE['gtools814'], LIKE['ent814'], LIKE['ledger814'])
assert LIKE['gates812']['ca'] == 'e5521d29' and LIKE['gates812']['cb'] == '7f33b38b', LIKE['gates812']
CLOSES = dict(
    b814=round(LIKE['rec814']['hx'] - ROOT_WAIT['b814'] / 3600.0, 2),
    b812=round(LIKE['rec812']['hx'] - ROOT_WAIT['b812'] / 3600.0 - PAUSE_812 / 3600.0, 2),
)
CLOSE_ACT = max(CLOSES, key=lambda k: CLOSES[k])
CLOSE = CLOSES[CLOSE_ACT]
BEGIN_CLOSE = round(CEIL - CLOSE, 2)
GATE_BEGIN = min(GATE_BY, BEGIN_CLOSE)
PER_GATE = dict(b814=round(LIKE['gates814']['hx'] / 16.0, 3), b812=round(LIKE['gates812']['hx'] / 2.0, 3))
RATE = max(max(PER_GATE.values()), 0.08)
GATES_EST = round(RATE * NPAPERS + 0.20, 2)   # seven gates at the larger rate a gate of the two acts or the seat's floor of 0.08 h, with the gate tools carried and committed (the seat's 0.20 h)
TATE = 0.25         # the seat's figure for the read of (4)(e): the file of SRC-32 found by its size and digest, the place read, the bank written and committed
EDS_EST = 0.35      # the seat's figure for the keys and registry tools carried with counts 7 and 36, the synthetic rows, the seven editions, their REGISTRY blocks and the papers' push
CHECK = 0.20        # the seat's figure for the re-pin reader of (4)(d) over the seven editions and the builder's check of (5)
REST_SZ = 0.30      # the seat's figure for the rest of step zero: the list of (3)(d), the ferry scan, the intake, the misses, the read-first and step-zero banks, the events, the push
ENTRIES = 0.45      # the seat's figure for the seven entries of (6), each in its predecessor's place, and the two maps rebuilt at the last, the entry tool carried
QUESTIONS = 0.20    # the seat's figure for the one question of (6)(e) where an item stands, its wait counted inside the ceiling
LEDGER = 0.40       # the seat's figure for [L1], seven dated lines of ERRATA, the entry [E1] and the registry rows of (9)
DISPATCH_CAP = 0
L = []
L.append('b815 -- STEP ZERO, (R425)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b815_price.py, committed before its run, from b814`s step rows and b812`s ((3)(a), (b)); its json')
L.append('### data/b815_price.json written by the same run. An estimate is the seat`s and printed so. No figure of the navigator`s workspace enters this table.')
L.append('### THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it, the root`s wait and the hours paused at' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('rec814', 'b814`s record close, its close tool committed to its closing page, the root`s wait inside it'),
                ('rec812', 'b812`s record close, the close begun to its closing page, the root`s wait and the pause inside it'),
                ('eds814', 'b814`s nineteen editions by 464 keys with their REGISTRY blocks and banks, from its last step-zero commit'),
                ('eds812', 'b812`s two editions with their REGISTRY blocks and editions bank, from its last step-zero commit'),
                ('chk814', 'b814`s re-pin reader and builder carried and run over nineteen editions'),
                ('chk812', 'b812`s re-pin reader and builder carried and run'),
                ('gates814', 'b814`s gates 4 to 20, sixteen reads after the word [W9], each banked and pushed'),
                ('gtools814', 'b814`s gate and refcompare tools carried and committed'),
                ('gates812', 'b812`s two gate reads, the gate tools committed to the last read banked'),
                ('ent814', 'b814`s entry tool carried, to its twenty entries without a question and the maps rebuilt'),
                ('ent812', 'b812`s entry tool and its two entries'),
                ('ledger814', 'b814`s ERRATA and ledger-lines tools to the banks of [L1] and twenty dated lines'),
                ('ledger812', 'b812`s ledger tools to the banks of its ledger line and dated lines of ERRATA')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): each act`s record close with its root`s wait and its pause apart; the larger the price')
L.append('  b814: %.2f h less its root`s wait of %d s = %.2f h' % (LIKE['rec814']['h'], ROOT_WAIT['b814'], CLOSES['b814']))
L.append('  b812: %.2f h less its root`s wait of %d s and its pause of %d s = %.2f h' % (LIKE['rec812']['h'], ROOT_WAIT['b812'], PAUSE_812, CLOSES['b812']))
L.append('  THE RECORD CLOSE: %.2f h, %s`s, THE PRICE' % (CLOSE, CLOSE_ACT))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside %d hours: hour %.2f, %sZ (with no pause and the root`s wait apart; a pause moves it by its own length)' % (
    CEIL, BEGIN_CLOSE, (T0 + DT.timedelta(hours=BEGIN_CLOSE)).isoformat()))
L.append('')
L.append('## THE SHARES OF (3)(c), THE RULING`S')
L.append('  (4)(e) C1  THE READ OF TATE`S THESIS at the file of SRC-32, found by its size and digest, before the keys tool`s dry run, banked | %.2f h, the seat`s figure, no like row in either act' % TATE)
L.append('  (4)    C1  THE SEVEN EDITIONS by the keys tool at %d keys, the synthetic rows run first, each composition against part 2`s digest, '
         'written beside its source with its REGISTRY block, the papers` commit pushed and read back | inside the %.1f h after step zero`s last commit | the seat`s %.2f h, beside %s and %s' % (
             NKEYS, EDITIONS_AFTER_SZ, EDS_EST, show(LIKE['eds814']), show(LIKE['eds812'])))
L.append('  (4)(d), (5) C1  THE RE-PIN READER over the seven editions and THE BUILDER`S CHECK | %.2f h, the seat`s figure, beside %s and %s' % (CHECK, show(LIKE['chk814']), show(LIKE['chk812'])))
L.append('  (6)    C2  THE SEVEN GATES, in (6)`s order, each read banked and pushed before the next, the read by hand of every sentence the keys wrote | %.2f h, the seat`s figure: '
         'seven at %.3f h a gate (b814`s %.3f, b812`s %.3f, or the seat`s floor 0.080, the largest), with the tools 0.20 ; THE LAST GATE READ BEGUN BY HOUR %.2f, %sZ' % (
             GATES_EST, RATE, PER_GATE['b814'], PER_GATE['b812'], GATE_BEGIN, (T0 + DT.timedelta(hours=GATE_BEGIN)).isoformat()))
L.append('  (6)    C2  THE SEVEN ENTRIES with the maps rebuilt at the last | %.2f h, the seat`s figure, beside %s and %s' % (ENTRIES, show(LIKE['ent814']), show(LIKE['ent812'])))
L.append('  (6)(e) C2  THE ONE QUESTION where an item stands, its wait inside the ceiling | %.2f h, the seat`s figure' % QUESTIONS)
L.append('  (9)    C3  THE LEDGER LINE [L1], THE DATED LINES OF ERRATA, THE ENTRY [E1] AND THE REGISTRY ROWS | %.2f h, the seat`s figure, beside %s and %s' % (LEDGER, show(LIKE['ledger814']), show(LIKE['ledger812'])))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat`s %.2f h in the sum, printed so' % (SPENT, REST_SZ))
L.append('')
SZ = SPENT + REST_SZ
LO = round(SZ + TATE + EDS_EST + CHECK + GATES_EST + ENTRIES + QUESTIONS + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
L.append('## THE CEILING AND THE HOURS ((R425)(3)(a), (b), (c)): 4 hours of the clock from the opening row, the root`s wait apart, the waits for the other answers inside it, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 4 hours end at %sZ with no pause and the root`s wait apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (
    T0.isoformat(), (T0 + DT.timedelta(hours=CEIL)).isoformat(), PAUSED))
L.append('  THE EDITIONS WRITTEN AND PUSHED INSIDE %.1f h OF STEP ZERO`S LAST COMMIT (by hour %.2f where step zero ends at the seat`s figure) ; THE LAST GATE READ BEGUN BY HOUR %.2f, %sZ (hour 3 or the close`s hour %.2f, '
         'whichever is sooner); a paper whose read has not begun by then carried by one line of the closing, its edition written and unaltered' % (
             EDITIONS_AFTER_SZ, SZ + EDITIONS_AFTER_SZ, GATE_BEGIN, (T0 + DT.timedelta(hours=GATE_BEGIN)).isoformat(), BEGIN_CLOSE))
L.append('  THE SUM: step zero %.2f h + the read of Tate %.2f + the editions %.2f + the re-pin reader and the builder`s check %.2f + the gates %.2f + the entries %.2f + the question %.2f + the ledger, ERRATA and registry %.2f + the close %.2f '
         '= %.2f h against %d h -> %s' % (SZ, TATE, EDS_EST, CHECK, GATES_EST, ENTRIES, QUESTIONS, LEDGER, CLOSE, LO, CEIL,
                                         'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 6 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h' % CEIL_TAKEN)
L.append('')
L.append('## THE DISPATCH CAP ((15)): %d, nothing built and no dispatch sent' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (%s`s, the larger of two, the root`s wait and the pause apart), BEGUN BY HOUR %.2f ; THE EDITIONS INSIDE 1 h OF STEP ZERO ; '
         'THE LAST GATE BEGUN BY HOUR %.2f ; THE SUM %.2f h AGAINST 4 h ; THE CEILING %.2f h ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (SPENT, CLOSE, CLOSE_ACT, BEGIN_CLOSE, GATE_BEGIN, LO, CEIL_TAKEN))
text = NL.join(L) + NL
for v in LIKE.values():
    v.pop('hx')
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         closes=CLOSES, close_record=dict(price=CLOSE, act=CLOSE_ACT, root_waits_s=ROOT_WAIT, pause_812_s=PAUSE_812), begin_close_h=BEGIN_CLOSE,
         editions_after_stepzero_h=EDITIONS_AFTER_SZ, gate_begin_h=GATE_BEGIN, per_gate_h=PER_GATE, gate_rate_h=RATE, gates_h=GATES_EST,
         tate_h=TATE, editions_h=EDS_EST, check_h=CHECK, entries_h=ENTRIES, questions_h=QUESTIONS, ledger_h=LEDGER, sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b815_price.txt', text), ('b815_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
elif sys.argv[1:] != ['dry']:
    sys.exit(__doc__)
