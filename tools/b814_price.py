# -*- coding: utf-8 -*-
"""b814 step zero, (R424)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b812_price.py's form (the papers act's), its rows set to (R424)'s parts, priced as (3)(a) and (b) name: from b794's step rows (the
papers act of twenty editions before this one) and from b809's, b811's and b812's. THE RECORD CLOSE is priced from each of the four acts'
own rows, the root's wait (each act's closing page), the pause at the author's word and the hours stopped at the host's restart flag set
apart; the largest of the four is the price, the record having shown prices low (data/b810_misses.txt (1)), and the hour the close must
begin is printed. The like rows of the other parts are read from the acts' step banks by their two rows' times and commits, never typed;
each figure the seat sets is printed as the seat's, beside the rows it rests on. The shares of (3)(c) are the ruling's: the twenty editions
written and pushed inside the 1.5 hours that follow step zero, the last gate read begun by hour 5 or the close's hour where that is sooner.
Where the table's sum passes 8 hours, the sum is the ceiling, to 10 hours and no further, and no miss is entered for the difference ((3)(b)).
A pause the author asks for stops the clock ((3)(a)); none stands at this table, and the hours paused are printed 0. No dispatch at this act
((15)): the cap 0. Writes data/b814_price.txt and data/b814_price.json, each whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b814_price.py dry|write
"""
import datetime as DT
import io
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
NL = '\n'
CEIL = 8.0
CEIL_MAX = 10.0
EDITIONS_AFTER_SZ = 1.5
GATE_BY = 5.0
PAUSED = 0.0
NPAPERS = 20
ROOT_WAIT = dict(b794=1272,   # ### data/b794_closing.txt :48, put 2 (Next act): the wait 1272 s (0.35 h), apart
                 b809=2545,   # ### data/b809_closing.txt :9, THE ROOT`S WAIT: 2545 s (0.71 h), apart
                 b811=955,    # ### data/b811_closing.txt :9, THE ROOT`S WAIT: 955 s (0.27 h), apart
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


OPEN = rows('b814')[0]
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    rec794=span('b794', 46, 61),     # b794's record close: its close tools committed (4dc45388) to its closing page (6a7ff541)
    stop794=span('b794', 53, 54),    # the stop on the restart flag inside it: d4c6fbe1 to the row recorded after the restart, 9d7ff136
    rec809=span('b809', 25, 29),     # b809's record close: its remote-heads reader and close tool committed (0c1a2d8d) to its closing page (fc431403)
    rec811a=span('b811', 24, 27),    # b811's close begun (192cc7fc) to the root's answer banked (201e40ad), the root's wait inside
    rec811b=span('b811', 31, 35),    # b811's events after the root (9575f26e) to its closing page (6c484179), after the stops at the restart flag
    rec812=span('b812', 22, 29),     # b812's close begun (a8d7cda4) to its closing page (ebf01c1c), the root's wait and the pause inside
    eds794=span('b794', 4, 9),       # b794's price table to its twenty editions, REGISTRY blocks and the papers' push capture
    eds812=span('b812', 6, 10),      # b812's last step-zero commit to its two editions, REGISTRY blocks and editions bank
    chk794=span('b794', 9, 14),      # b794's three checks of its (5), the builder, the re-pin reader and the prints
    chk812=span('b812', 10, 12),     # b812's re-pin reader and builder carried and run
    gates794=span('b794', 16, 37),   # b794's twenty gate reads, the refcompare bank to the last read banked
    gates809=span('b809', 13, 16),   # b809's three gate reads, the gate tools committed to the last read banked
    gates812=span('b812', 13, 15),   # b812's two gate reads, the gate tools committed to the last read banked
    ent794=span('b794', 37, 40),     # b794's entry tool carried and mended to its thirteen entries without a question
    ent809=span('b809', 16, 20),     # b809's entry tool and its three entries without a question
    ent812=span('b812', 15, 18),     # b812's entry tool and its two entries without a question
    ledger794=span('b794', 43, 45),  # b794's ledger-lines tool to the papers' ledger commit d003355e
    ledger812=span('b812', 18, 21),  # b812's ledger tools to the banks of its ledger line and dated lines of ERRATA
)
assert LIKE['rec794']['ca'] == '4dc45388' and LIKE['rec794']['cb'] == '6a7ff541' and LIKE['rec794']['pb'] == 'closing', LIKE['rec794']
assert LIKE['stop794']['ca'] == 'd4c6fbe1' and LIKE['stop794']['cb'] == '9d7ff136', LIKE['stop794']
assert LIKE['rec809']['ca'] == '0c1a2d8d' and LIKE['rec809']['cb'] == 'fc431403' and LIKE['rec809']['pb'] == 'record', LIKE['rec809']
assert LIKE['rec811a']['ca'] == '192cc7fc' and LIKE['rec811a']['cb'] == '201e40ad' and LIKE['rec811a']['pb'] == 'root', LIKE['rec811a']
assert LIKE['rec811b']['ca'] == '9575f26e' and LIKE['rec811b']['cb'] == '6c484179' and LIKE['rec811b']['pb'] == 'closing', LIKE['rec811b']
assert LIKE['rec812']['ca'] == 'a8d7cda4' and LIKE['rec812']['cb'] == 'ebf01c1c' and LIKE['rec812']['pb'] == 'closing', LIKE['rec812']
assert LIKE['eds794']['cb'] == '546998ae' and LIKE['gates794']['ca'] == 'afff29db' and LIKE['gates794']['cb'] == '844934c6', (LIKE['eds794'], LIKE['gates794'])
assert LIKE['gates812']['ca'] == 'e5521d29' and LIKE['gates812']['cb'] == '7f33b38b', LIKE['gates812']
CLOSES = dict(
    b794=round(LIKE['rec794']['hx'] - ROOT_WAIT['b794'] / 3600.0 - LIKE['stop794']['hx'], 2),
    b809=round(LIKE['rec809']['hx'] - ROOT_WAIT['b809'] / 3600.0, 2),
    b811=round(LIKE['rec811a']['hx'] - ROOT_WAIT['b811'] / 3600.0 + LIKE['rec811b']['hx'], 2),
    b812=round(LIKE['rec812']['hx'] - ROOT_WAIT['b812'] / 3600.0 - PAUSE_812 / 3600.0, 2),
)
CLOSE_ACT = max(CLOSES, key=lambda k: CLOSES[k])
CLOSE = CLOSES[CLOSE_ACT]
BEGIN_CLOSE = round(CEIL - CLOSE, 2)
GATE_BEGIN = min(GATE_BY, BEGIN_CLOSE)
PER_GATE = dict(b794=round(LIKE['gates794']['hx'] / 20.0, 3), b809=round(LIKE['gates809']['hx'] / 3.0, 3), b812=round(LIKE['gates812']['hx'] / 2.0, 3))
RATE = max(max(PER_GATE.values()), 0.08)
GATES_EST = round(RATE * NPAPERS + 0.20, 2)   # twenty gates at the largest rate a gate of the three acts or the seat's floor of 0.08 h, with the gate tools carried and committed (the seat's 0.20 h)
EDS_EST = 0.40      # the seat's figure for the keys and registry tools carried with counts 20 and 464, the synthetic rows, the twenty editions, their REGISTRY blocks and the papers' push
CHECK = 0.30        # the seat's figure for the re-pin reader of (4)(d) over the twenty editions at v0.61 and the builder's check of (5)
REST_SZ = 0.35      # the seat's figure for the rest of step zero: the list of (3)(d), the ferry scan, the intake, the misses, the read-first and step-zero banks, the events, the push
ENTRIES = 0.60      # the seat's figure for the twenty entries of (6), each in its predecessor's place, and the two maps rebuilt at the last
QUESTIONS = 0.30    # the seat's figure for the questions of (6) put by the composer, their waits counted inside the ceiling
LEDGER = 0.40       # the seat's figure for [L1], twenty dated lines of ERRATA and the registry rows of (9)
DISPATCH_CAP = 0
L = []
L.append('b814 -- STEP ZERO, (R424)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b814_price.py, committed before its run, from b794`s step rows and b809`s, b811`s and b812`s ((3)(a), (b)); its json')
L.append('### data/b814_price.json written by the same run. An estimate is the seat`s and printed so. No figure of the navigator`s workspace enters this table.')
L.append('### THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it, the root`s wait and the hours paused at' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('rec794', 'b794`s record close, its close tools committed to its closing page, the root`s wait and the stop at the restart flag inside it'),
                ('stop794', 'b794`s stop at the restart flag inside its close'),
                ('rec809', 'b809`s record close, its close tools committed to its closing page, the root`s wait inside it'),
                ('rec811a', 'b811`s record close, its first span: the close begun to the root`s answer banked, the root`s wait inside it'),
                ('rec811b', 'b811`s record close, its second span after the stops at the restart flag'),
                ('rec812', 'b812`s record close, the close begun to its closing page, the root`s wait and the pause inside it'),
                ('eds794', 'b794`s twenty editions by 576 keys with their REGISTRY blocks and the papers` push, from its price table'),
                ('eds812', 'b812`s two editions with their REGISTRY blocks and editions bank, from its last step-zero commit'),
                ('chk794', 'b794`s three checks of its (5) over twenty editions'),
                ('chk812', 'b812`s re-pin reader and builder carried and run'),
                ('gates794', 'b794`s twenty gate reads, the refcompare bank to the last read banked'),
                ('gates809', 'b809`s three gate reads, the gate tools committed to the last read banked'),
                ('gates812', 'b812`s two gate reads, the gate tools committed to the last read banked'),
                ('ent794', 'b794`s entry tool carried and mended, to its thirteen entries without a question'),
                ('ent809', 'b809`s entry tool and its three entries'),
                ('ent812', 'b812`s entry tool and its two entries'),
                ('ledger794', 'b794`s ledger-lines tool to its ledger commit'),
                ('ledger812', 'b812`s ledger tools to the banks of its ledger line and dated lines of ERRATA')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): each act`s record close with its root`s wait, its pause and its stops apart; the largest the price')
L.append('  b794: %.2f h less its root`s wait of %d s and its stop at the flag of %.2f h = %.2f h' % (LIKE['rec794']['h'], ROOT_WAIT['b794'], LIKE['stop794']['h'], CLOSES['b794']))
L.append('  b809: %.2f h less its root`s wait of %d s = %.2f h' % (LIKE['rec809']['h'], ROOT_WAIT['b809'], CLOSES['b809']))
L.append('  b811: %.2f h less its root`s wait of %d s, with its second span %.2f h = %.2f h' % (LIKE['rec811a']['h'], ROOT_WAIT['b811'], LIKE['rec811b']['h'], CLOSES['b811']))
L.append('  b812: %.2f h less its root`s wait of %d s and its pause of %d s = %.2f h' % (LIKE['rec812']['h'], ROOT_WAIT['b812'], PAUSE_812, CLOSES['b812']))
L.append('  THE RECORD CLOSE: %.2f h, %s`s, THE PRICE' % (CLOSE, CLOSE_ACT))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside %d hours: hour %.2f, %sZ (with no pause and the root`s wait apart; a pause moves it by its own length)' % (
    CEIL, BEGIN_CLOSE, (T0 + DT.timedelta(hours=BEGIN_CLOSE)).isoformat()))
L.append('')
L.append('## THE SHARES OF (3)(c), THE RULING`S')
L.append('  (4)    C1  THE TWENTY EDITIONS by the keys tool at 464 keys, the synthetic rows run first, each composition against part 2`s digest, '
         'written beside its source with its REGISTRY block, the papers` commit pushed and read back | inside the %.1f h after step zero`s last commit | the seat`s %.2f h, beside %s and %s' % (
             EDITIONS_AFTER_SZ, EDS_EST, show(LIKE['eds794']), show(LIKE['eds812'])))
L.append('  (4)(d), (5) C1  THE RE-PIN READER over the twenty editions at v0.61 and THE BUILDER`S CHECK | %.2f h, the seat`s figure, beside %s and %s' % (CHECK, show(LIKE['chk794']), show(LIKE['chk812'])))
L.append('  (6)    C2  THE TWENTY GATES, in (6)`s order, each read banked and pushed before the next, the read by hand of every sentence the keys touch | %.2f h, the seat`s figure: '
         'twenty at %.3f h a gate (b794`s %.3f, b809`s %.3f, b812`s %.3f, or the seat`s floor 0.080, the largest), with the tools 0.20 ; THE LAST GATE READ BEGUN BY HOUR %.2f, %sZ' % (
             GATES_EST, RATE, PER_GATE['b794'], PER_GATE['b809'], PER_GATE['b812'], GATE_BEGIN, (T0 + DT.timedelta(hours=GATE_BEGIN)).isoformat()))
L.append('  (6)    C2  THE TWENTY ENTRIES with the maps rebuilt at the last | %.2f h, the seat`s figure, beside %s, %s and %s' % (ENTRIES, show(LIKE['ent794']), show(LIKE['ent809']), show(LIKE['ent812'])))
L.append('  (6)    C2  THE QUESTIONS, their waits inside the ceiling | %.2f h, the seat`s figure' % QUESTIONS)
L.append('  (9)    C3  THE LEDGER LINE [L1], THE DATED LINES OF ERRATA AND THE REGISTRY ROWS | %.2f h, the seat`s figure, beside %s and %s' % (LEDGER, show(LIKE['ledger794']), show(LIKE['ledger812'])))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat`s %.2f h in the sum, printed so' % (SPENT, REST_SZ))
L.append('')
SZ = SPENT + REST_SZ
LO = round(SZ + EDS_EST + CHECK + GATES_EST + ENTRIES + QUESTIONS + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
L.append('## THE CEILING AND THE HOURS ((R424)(3)(a), (b), (c)): 8 hours of the clock from the opening row, the root`s wait apart, the waits for the other answers inside it, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 8 hours end at %sZ with no pause and the root`s wait apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (
    T0.isoformat(), (T0 + DT.timedelta(hours=CEIL)).isoformat(), PAUSED))
L.append('  THE EDITIONS WRITTEN AND PUSHED INSIDE %.1f h OF STEP ZERO`S LAST COMMIT (by hour %.2f where step zero ends at the seat`s figure) ; THE LAST GATE READ BEGUN BY HOUR %.2f, %sZ (hour 5 or the close`s hour %.2f, '
         'whichever is sooner); a paper whose read has not begun by then carried by one line of the closing, its edition written and unaltered' % (
             EDITIONS_AFTER_SZ, SZ + EDITIONS_AFTER_SZ, GATE_BEGIN, (T0 + DT.timedelta(hours=GATE_BEGIN)).isoformat(), BEGIN_CLOSE))
L.append('  THE SUM: step zero %.2f h + the editions %.2f + the re-pin reader and the builder`s check %.2f + the gates %.2f + the entries %.2f + the questions %.2f + the ledger, ERRATA and registry %.2f + the close %.2f '
         '= %.2f h against %d h -> %s' % (SZ, EDS_EST, CHECK, GATES_EST, ENTRIES, QUESTIONS, LEDGER, CLOSE, LO, CEIL,
                                         'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 10 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h' % CEIL_TAKEN)
L.append('')
L.append('## THE DISPATCH CAP ((15)): %d, nothing built and no dispatch sent' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (%s`s, the largest of four, the root`s wait, the pause and the stops apart), BEGUN BY HOUR %.2f ; THE EDITIONS INSIDE 1.5 h OF STEP ZERO ; '
         'THE LAST GATE BEGUN BY HOUR %.2f ; THE SUM %.2f h AGAINST 8 h ; THE CEILING %.2f h ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (SPENT, CLOSE, CLOSE_ACT, BEGIN_CLOSE, GATE_BEGIN, LO, CEIL_TAKEN))
text = NL.join(L) + NL
for v in LIKE.values():
    v.pop('hx')
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         closes=CLOSES, close_record=dict(price=CLOSE, act=CLOSE_ACT, root_waits_s=ROOT_WAIT, pause_812_s=PAUSE_812), begin_close_h=BEGIN_CLOSE,
         editions_after_stepzero_h=EDITIONS_AFTER_SZ, gate_begin_h=GATE_BEGIN, per_gate_h=PER_GATE, gate_rate_h=RATE, gates_h=GATES_EST,
         editions_h=EDS_EST, check_h=CHECK, entries_h=ENTRIES, questions_h=QUESTIONS, ledger_h=LEDGER, sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b814_price.txt', text), ('b814_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
elif sys.argv[1:] != ['dry']:
    sys.exit(__doc__)
