# -*- coding: utf-8 -*-
"""b809 step zero, (R419)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b806_price.py's form (the papers act's), its rows set to (R419)'s parts. THE RECORD CLOSE is priced from b806's own step rows ((3)(b)):
rows 28 (its close tools, 19:15:27Z) to 32 (its closing page, 19:31:40Z), with the root's wait of 124 s (data/b806_closing.txt :9) set apart,
as (R419)(3)(a) sets the root's wait apart; the hour the close must begin is printed. The like rows of the other parts are read from
data/b806_steps.json (its editions, check, gates, entries and ledger lines) by their two rows' times and commits, never typed. The shares of
(3)(c) are the ruling's: the three editions written and pushed inside the opening hour, the last gate read begun by hour 3 or the close's
hour where that is sooner. Where the table's sum passes 4 hours, the sum is the ceiling, to 5 hours and no further ((3)(b)). A pause the
author asks for stops the clock ((3)(a)); none stands at this table, and the hours paused are printed 0. No dispatch at this act ((15)): the
cap 0. Writes data/b809_price.txt and data/b809_price.json, each whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b809_price.py dry|write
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
EDITIONS_BY = 1.0
GATE_BY = 3.0
PAUSED = 0.0
ROOT_WAIT_806 = 124   # ### data/b806_closing.txt :9: the root's wait asked 19:20:59.824Z, answered 19:23:03.703Z, 124 s (0.03 h), apart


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


OPEN = rows('b809')[0]
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    rec806=span('b806', 28, 32),     # b806's record close: its close tools committed (50751db3) to its closing page (1894adc3), the root's wait inside, set apart below
    eds806=span('b806', 6, 11),      # b806's last step-zero commit to its three editions, REGISTRY blocks and their banks
    chk806=span('b806', 12, 13),     # b806's re-pin reader mended and run with the builder's check of its (5)
    gates806=span('b806', 14, 18),   # b806's three gate reads, the gate tools committed to the last read banked
    ent806=span('b806', 18, 23),     # b806's entry tool and its three entries without a question
    ledger806=span('b806', 24, 27),  # b806's ledger tools to the capture of the papers' push of its ledger lines and dated lines of ERRATA
)
assert LIKE['rec806']['ca'] == '50751db3' and LIKE['rec806']['cb'] == '1894adc3' and LIKE['rec806']['pb'] == 'closing', LIKE['rec806']
assert LIKE['gates806']['ca'] == '00c3905f' and LIKE['gates806']['cb'] == '3218ddb1', LIKE['gates806']
CLOSE = round(LIKE['rec806']['h'] - ROOT_WAIT_806 / 3600.0, 2)
BEGIN_CLOSE = round(CEIL - CLOSE, 2)
GATE_BEGIN = min(GATE_BY, BEGIN_CLOSE)
PER_GATE = round(LIKE['gates806']['h'] / 3.0, 3)
GATES_EST = round(max(PER_GATE, 0.08) * 3 + 0.20, 2)   # three gates at b806's rate a gate or the seat's floor of 0.08 h, whichever is larger, with the gate tools carried and committed (the seat's 0.20 h)
EDS_EST = 0.60      # the seat's figure for the keys tool with its synthetic rows of the two kinds, the three editions at 118 keys, their REGISTRY rows and the papers' push
REPIN = 0.15        # the seat's figure for the re-pin reader of (4)(d) over the Correspondence of The Control at Discriminant -23 at v0.60
CHECK = 0.15        # the seat's figure for the builder's check of (5) over the three editions
REST_SZ = 0.40      # the seat's figure for the rest of step zero: the axioms file's three lines, the intake, the misses, the read-first and step-zero banks, the list of (3)(d)
QUESTIONS = 0.35    # the seat's figure for the one question of (6)(e) at most, its wait counted inside the ceiling, and the three entries with the maps rebuilt
LEDGER = 0.35       # the seat's figure for [L1] and [L2] and the dated lines of the three editions in ERRATA
DISPATCH_CAP = 0
L = []
L.append('b809 -- STEP ZERO, (R419)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b809_price.py, committed before its run, from b806`s step rows (the record close (3)(b) names, and its editions, check,')
L.append('### gates, entries and ledger lines); its json data/b809_price.json written by the same run. An estimate is the seat`s and printed so.')
L.append('### No figure of the navigator`s workspace enters this table. THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### from it, the root`s wait and the hours paused at the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('rec806', 'b806`s record close: its close tools committed to its closing page, the root`s wait inside it'),
                ('eds806', 'b806`s three editions with their REGISTRY blocks and banks, from its last step-zero commit'),
                ('chk806', 'b806`s re-pin reader mended and run with the builder`s check of its (5)'),
                ('gates806', 'b806`s three gate reads, the gate tools committed to the last read banked'),
                ('ent806', 'b806`s entry tool and its three entries without a question'),
                ('ledger806', 'b806`s ledger tools to the capture of the papers` push of its ledger lines and dated lines of ERRATA')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b))')
L.append('  THE RECORD CLOSE: b806`s %.2f h less its root`s wait of %d s (%.2f h), %.2f h, THE PRICE' % (LIKE['rec806']['h'], ROOT_WAIT_806, ROOT_WAIT_806 / 3600.0, CLOSE))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside %d hours: hour %.2f, %sZ (with no pause and the root`s wait apart; a pause moves it by its own length)' % (
    CEIL, BEGIN_CLOSE, (T0 + DT.timedelta(hours=BEGIN_CLOSE)).isoformat()))
L.append('')
L.append('## THE SHARES OF (3)(c), THE RULING`S')
L.append('  (4)    C1  THE THREE EDITIONS by the keys tool at 118 keys, the synthetic rows of the two kinds run first, each composition against part 2`s digest, '
         'written beside its source with its REGISTRY row, the papers` commit pushed and read back | inside the opening %.1f h, by %sZ | the seat`s %.2f h, beside %s' % (
             EDITIONS_BY, (T0 + DT.timedelta(hours=EDITIONS_BY)).isoformat(), EDS_EST, show(LIKE['eds806'])))
L.append('  (4)(d) C1  THE RE-PIN READER over the Correspondence of The Control at Discriminant -23 at v0.60 | %.2f h, the seat`s figure' % REPIN)
L.append('  (5)    C1  THE BUILDER`S CHECK over the three editions | %.2f h, the seat`s figure, beside %s' % (CHECK, show(LIKE['chk806'])))
L.append('  (6)    C2  THE THREE GATES, in (6)`s order, each read banked and pushed before the next | %.2f h, the seat`s figure: three at %.3f h a gate (b806`s %.3f, %s, '
         'or the seat`s floor 0.080, the larger), with the tools ; THE LAST GATE READ BEGUN BY HOUR %.2f, %sZ' % (
             GATES_EST, max(PER_GATE, 0.08), PER_GATE, show(LIKE['gates806']), GATE_BEGIN, (T0 + DT.timedelta(hours=GATE_BEGIN)).isoformat()))
L.append('  (6)(e) C2  ONE QUESTION AT MOST, its wait, and the three entries with the maps rebuilt | %.2f h, the seat`s figure, beside %s' % (QUESTIONS, show(LIKE['ent806'])))
L.append('  (9)    C3  THE LEDGER LINES [L1] AND [L2] AND THE DATED LINES OF ERRATA | %.2f h, the seat`s figure, beside %s' % (LEDGER, show(LIKE['ledger806'])))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat`s %.2f h in the sum, printed so' % (SPENT, REST_SZ))
L.append('')
SZ = SPENT + REST_SZ
LO = round(SZ + EDS_EST + REPIN + CHECK + GATES_EST + QUESTIONS + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
L.append('## THE CEILING AND THE HOURS ((R419)(3)(a), (b), (c)): 4 hours of the clock from the opening row, the root`s wait apart, the waits for the other answers inside it, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 4 hours end at %sZ with no pause and the root`s wait apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (
    T0.isoformat(), (T0 + DT.timedelta(hours=CEIL)).isoformat(), PAUSED))
L.append('  THE EDITIONS WRITTEN AND PUSHED BY HOUR %.1f, %sZ ; THE LAST GATE READ BEGUN BY HOUR %.2f, %sZ (hour 3 or the close`s hour %.2f, '
         'whichever is sooner); a paper whose read has not begun by then carried by one line of the closing, its edition written and unaltered' % (
             EDITIONS_BY, (T0 + DT.timedelta(hours=EDITIONS_BY)).isoformat(), GATE_BEGIN, (T0 + DT.timedelta(hours=GATE_BEGIN)).isoformat(), BEGIN_CLOSE))
L.append('  THE SUM: step zero %.2f h + the editions %.2f + the re-pin reader %.2f + the builder`s check %.2f + the gates %.2f + the question and the entries %.2f + the ledger lines and dated lines %.2f + the close %.2f '
         '= %.2f h against %d h -> %s' % (SZ, EDS_EST, REPIN, CHECK, GATES_EST, QUESTIONS, LEDGER, CLOSE, LO, CEIL,
                                         'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 5 HOURS ((3)(b)), %.2f h TAKEN' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h' % CEIL_TAKEN)
L.append('')
L.append('## THE DISPATCH CAP ((15)): %d, nothing built and no dispatch sent' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (b806`s, the root`s wait apart), BEGUN BY HOUR %.2f ; THE EDITIONS BY HOUR 1.0 ; THE LAST GATE '
         'BEGUN BY HOUR %.2f ; THE SUM %.2f h AGAINST 4 h ; THE CEILING %.2f h ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (SPENT, CLOSE, BEGIN_CLOSE, GATE_BEGIN, LO, CEIL_TAKEN))
text = NL.join(L) + NL
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         close_record=dict(price=CLOSE, root_wait_s=ROOT_WAIT_806), begin_close_h=BEGIN_CLOSE, editions_by_h=EDITIONS_BY,
         gate_begin_h=GATE_BEGIN, gates_h=GATES_EST, editions_h=EDS_EST, repin_h=REPIN, check_h=CHECK, questions_h=QUESTIONS,
         ledger_h=LEDGER, sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b809_price.txt', text), ('b809_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
elif sys.argv[1:] != ['dry']:
    sys.exit(__doc__)
