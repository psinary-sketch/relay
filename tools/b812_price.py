# -*- coding: utf-8 -*-
"""b812 step zero, (R422)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b811_price.py's form (the papers act's), its rows set to (R422)'s parts. THE RECORD CLOSE is priced from b811's own step rows ((3)(b)):
its close ran in two spans with the act stopped between them at the host's restart flag, the hours stopped not a price of the close: rows 24
(the close begun, 15:51:03Z) to 27 (the root's answer banked, 16:19:07Z) with the root's wait of 955 s (data/b811_closing.txt :9) set apart, as
(R422)(3)(a) sets the root's wait apart, and rows 31 (the events after the root, 18:54:33Z) to 35 (its closing page, 19:04:56Z); the hour the
close must begin is printed. The like rows of the other parts are read from data/b811_steps.json (its editions, check, gates, question with
entries, and ledger lines) by their two rows' times and commits, never typed. The shares of (3)(c) are the ruling's: the two editions written
and pushed inside the opening half hour, the last gate read begun by hour 1 or the close's hour where that is sooner. Where the table's sum
passes 2 hours, the sum is the ceiling, to 3 hours and no further, and no miss is entered for the difference ((3)(b)). A pause the author asks
for stops the clock ((3)(a)); none stands at this table, and the hours paused are printed 0. No dispatch at this act ((15)): the cap 0.
Writes data/b812_price.txt and data/b812_price.json, each whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b812_price.py dry|write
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
EDITIONS_BY = 0.5
GATE_BY = 1.0
PAUSED = 0.0
ROOT_WAIT_811 = 955   # ### data/b811_closing.txt :9, THE ROOT`S WAIT: 955 s (0.27 h), apart


def rows(act):
    return json.load(io.open(os.path.join(D, '%s_steps.json' % act), encoding='utf-8'))['rows']


def t(s):
    return DT.datetime.strptime(s[:19], '%Y-%m-%dT%H:%M:%S')


def span(act, a, b):
    r = rows(act)
    x, y = r[a - 1], r[b - 1]
    h = (t(y['at']) - t(x['at'])).total_seconds() / 3600.0
    return dict(act=act, a=a, b=b, at_a=x['at'][11:19], at_b=y['at'][11:19], ca=x['commit'][:8], cb=y['commit'][:8], h=round(h, 2),
                pa=x.get('phase'), pb=y.get('phase'))


def show(s):
    return '%s rows %d to %d, %s to %s, %.2f h (%s to %s)' % (s['act'], s['a'], s['b'], s['at_a'], s['at_b'], s['h'], s['ca'], s['cb'])


OPEN = rows('b812')[0]
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    rec811a=span('b811', 24, 27),    # b811's close begun (192cc7fc) to the root's answer banked (201e40ad), the root's wait inside, set apart below
    rec811b=span('b811', 31, 35),    # b811's events after the root (9575f26e) to its closing page (6c484179), after the stops at the restart flag
    eds811=span('b811', 6, 10),      # b811's last step-zero commit to its two editions, REGISTRY blocks and editions bank
    chk811=span('b811', 10, 12),     # b811's re-pin reader and builder carried and run
    gates811=span('b811', 13, 16),   # b811's two gate reads, the gate tools committed to the seat's read of both
    ent811=span('b811', 16, 20),     # b811's one question of (6)(e), its wait, and its two entries
    ledger811=span('b811', 20, 23),  # b811's ledger tools to the banks of its ledger line and dated lines of ERRATA
)
assert LIKE['rec811a']['ca'] == '192cc7fc' and LIKE['rec811a']['cb'] == '201e40ad' and LIKE['rec811a']['pb'] == 'root', LIKE['rec811a']
assert LIKE['rec811b']['ca'] == '9575f26e' and LIKE['rec811b']['cb'] == '6c484179' and LIKE['rec811b']['pb'] == 'closing', LIKE['rec811b']
assert LIKE['gates811']['ca'] == '53c9c372' and LIKE['gates811']['cb'] == 'a8307b6e', LIKE['gates811']
CLOSE = round(LIKE['rec811a']['h'] - ROOT_WAIT_811 / 3600.0 + LIKE['rec811b']['h'], 2)
BEGIN_CLOSE = round(CEIL - CLOSE, 2)
GATE_BEGIN = min(GATE_BY, BEGIN_CLOSE)
PER_GATE = round(LIKE['gates811']['h'] / 2.0, 3)
GATES_EST = round(max(PER_GATE, 0.08) * 2 + 0.20, 2)   # two gates at b811's rate a gate or the seat's floor of 0.08 h, whichever is larger, with the gate tools carried and committed (the seat's 0.20 h)
EDS_EST = 0.25      # the seat's figure for the keys tool carried with its counts 2 and 4 and its synthetic rows, the two editions at 4 keys, their REGISTRY rows and the papers' push
REPIN = 0.15        # the seat's figure for the re-pin reader of (4)(d) carried as b811 set it, nothing of it edited
CHECK = 0.10        # the seat's figure for the builder's check of (5) over the two editions
REST_SZ = 0.25      # the seat's figure for the rest of step zero: the list of (3)(d), the ferry scan, the intake, the misses, the read-first and step-zero banks, the push
QUESTIONS = 0.30    # the seat's figure for the one question of (6)(e) at most, its wait counted inside the ceiling, and the two entries with the maps rebuilt
LEDGER = 0.20       # the seat's figure for [L1] and the dated lines of the two editions in ERRATA
DISPATCH_CAP = 0
L = []
L.append('b812 -- STEP ZERO, (R422)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b812_price.py, committed before its run, from b811`s step rows (the record close (3)(b) names, and its editions, check,')
L.append('### gates, question with entries, and ledger lines); its json data/b812_price.json written by the same run. An estimate is the seat`s and printed so.')
L.append('### No figure of the navigator`s workspace enters this table. THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### from it, the root`s wait and the hours paused at the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('rec811a', 'b811`s record close, its first span: the close begun to the root`s answer banked, the root`s wait inside it'),
                ('rec811b', 'b811`s record close, its second span after the stops at the restart flag: the events after the root to its closing page'),
                ('eds811', 'b811`s two editions with their REGISTRY blocks and editions bank, from its last step-zero commit'),
                ('chk811', 'b811`s re-pin reader and builder carried and run'),
                ('gates811', 'b811`s two gate reads, the gate tools committed to the seat`s read of both'),
                ('ent811', 'b811`s one question of (6)(e), its wait of 257 s, and its two entries'),
                ('ledger811', 'b811`s ledger tools to the banks of its ledger line and dated lines of ERRATA')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b))')
L.append('  THE RECORD CLOSE: b811`s first span %.2f h less its root`s wait of %d s (%.2f h), with its second span %.2f h (the hours stopped between them not a price), %.2f h, THE PRICE' % (
    LIKE['rec811a']['h'], ROOT_WAIT_811, ROOT_WAIT_811 / 3600.0, LIKE['rec811b']['h'], CLOSE))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside %d hours: hour %.2f, %sZ (with no pause and the root`s wait apart; a pause moves it by its own length)' % (
    CEIL, BEGIN_CLOSE, (T0 + DT.timedelta(hours=BEGIN_CLOSE)).isoformat()))
L.append('')
L.append('## THE SHARES OF (3)(c), THE RULING`S')
L.append('  (4)    C1  THE TWO EDITIONS by the keys tool at 4 keys, the synthetic rows run first, each composition against part 2`s digest, '
         'written beside its source with its REGISTRY row, the papers` commit pushed and read back | inside the opening %.1f h, by %sZ | the seat`s %.2f h, beside %s' % (
             EDITIONS_BY, (T0 + DT.timedelta(hours=EDITIONS_BY)).isoformat(), EDS_EST, show(LIKE['eds811'])))
L.append('  (4)(d) C1  THE RE-PIN READER over both editions at v0.60, as b811 set it | %.2f h, the seat`s figure' % REPIN)
L.append('  (5)    C1  THE BUILDER`S CHECK over the two editions | %.2f h, the seat`s figure, beside %s' % (CHECK, show(LIKE['chk811'])))
L.append('  (6)    C2  THE TWO GATES, in (6)`s order, each read banked and pushed before the next, the read by hand of every sentence on the family | %.2f h, the seat`s figure: two at %.3f h a gate (b811`s %.3f, %s, '
         'or the seat`s floor 0.080, the larger), with the tools ; THE LAST GATE READ BEGUN BY HOUR %.2f, %sZ' % (
             GATES_EST, max(PER_GATE, 0.08), PER_GATE, show(LIKE['gates811']), GATE_BEGIN, (T0 + DT.timedelta(hours=GATE_BEGIN)).isoformat()))
L.append('  (6)(e) C2  ONE QUESTION AT MOST, its wait, and the two entries with the maps rebuilt | %.2f h, the seat`s figure, beside %s' % (QUESTIONS, show(LIKE['ent811'])))
L.append('  (9)    C3  THE LEDGER LINE [L1] AND THE DATED LINES OF ERRATA | %.2f h, the seat`s figure, beside %s' % (LEDGER, show(LIKE['ledger811'])))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat`s %.2f h in the sum, printed so' % (SPENT, REST_SZ))
L.append('')
SZ = SPENT + REST_SZ
LO = round(SZ + EDS_EST + REPIN + CHECK + GATES_EST + QUESTIONS + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
L.append('## THE CEILING AND THE HOURS ((R422)(3)(a), (b), (c)): 2 hours of the clock from the opening row, the root`s wait apart, the waits for the other answers inside it, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 2 hours end at %sZ with no pause and the root`s wait apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (
    T0.isoformat(), (T0 + DT.timedelta(hours=CEIL)).isoformat(), PAUSED))
L.append('  THE EDITIONS WRITTEN AND PUSHED BY HOUR %.1f, %sZ ; THE LAST GATE READ BEGUN BY HOUR %.2f, %sZ (hour 1 or the close`s hour %.2f, '
         'whichever is sooner); a paper whose read has not begun by then carried by one line of the closing, its edition written and unaltered' % (
             EDITIONS_BY, (T0 + DT.timedelta(hours=EDITIONS_BY)).isoformat(), GATE_BEGIN, (T0 + DT.timedelta(hours=GATE_BEGIN)).isoformat(), BEGIN_CLOSE))
L.append('  THE SUM: step zero %.2f h + the editions %.2f + the re-pin reader %.2f + the builder`s check %.2f + the gates %.2f + the question and the entries %.2f + the ledger line and dated lines %.2f + the close %.2f '
         '= %.2f h against %d h -> %s' % (SZ, EDS_EST, REPIN, CHECK, GATES_EST, QUESTIONS, LEDGER, CLOSE, LO, CEIL,
                                         'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 3 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h' % CEIL_TAKEN)
L.append('')
L.append('## THE DISPATCH CAP ((15)): %d, nothing built and no dispatch sent' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (b811`s two spans, the root`s wait and the stops apart), BEGUN BY HOUR %.2f ; THE EDITIONS BY HOUR 0.5 ; THE LAST GATE '
         'BEGUN BY HOUR %.2f ; THE SUM %.2f h AGAINST 2 h ; THE CEILING %.2f h ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (SPENT, CLOSE, BEGIN_CLOSE, GATE_BEGIN, LO, CEIL_TAKEN))
text = NL.join(L) + NL
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         close_record=dict(price=CLOSE, root_wait_s=ROOT_WAIT_811), begin_close_h=BEGIN_CLOSE, editions_by_h=EDITIONS_BY,
         gate_begin_h=GATE_BEGIN, gates_h=GATES_EST, editions_h=EDS_EST, repin_h=REPIN, check_h=CHECK, questions_h=QUESTIONS,
         ledger_h=LEDGER, sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b812_price.txt', text), ('b812_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
elif sys.argv[1:] != ['dry']:
    sys.exit(__doc__)
