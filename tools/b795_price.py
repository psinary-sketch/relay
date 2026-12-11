# -*- coding: utf-8 -*-
"""b795 step zero, (R405)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b794_price.py's form, its rows set to (R405)'s parts. Each like row is read from data/b794_steps.json (the record close (3)(b) names,
and b794's editions, checks and gates) by its two rows' times and commits, never typed. The shares of (3)(c) are the ruling's: the three
editions written and pushed inside the opening hour, the read of (5)(b) after them, the last gate read begun by hour 2. THE RECORD CLOSE is
priced from b794's rows 46 (its close tools) to 61 (its closing page): the hours run and the stop on the restart flag inside them (rows 53 to
54) printed apart, the gross taken as the price; the hour the close must begin for the act to end inside 4 hours is printed. A pause the
author asks for stops the clock ((3)(a)); none stands at this table, and the hours paused are printed 0. No dispatch at this act ((15)):
the cap 0. Writes data/b795_price.txt and data/b795_price.json, each whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b795_price.py dry|write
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
EDITIONS_BY = 1.0
GATE_BY = 2.0
PAUSED = 0.0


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


OPEN = rows('b795')[0]
assert OPEN['commit'].startswith('cc442107'), OPEN['commit']
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    rec794=span('b794', 46, 61),     # b794's record close: its close tools committed (4dc45388) to its closing page (6a7ff541)
    stop794=span('b794', 53, 54),    # the stop on the restart flag inside it: d4c6fbe1 to the row recorded after the restart, 9d7ff136
    eds794=span('b794', 4, 9),       # b794's last step-zero commit to its twenty editions, REGISTRY blocks and component 1's last row
    chk794=span('b794', 9, 14),      # b794's three checks of its (5), steps 10 to 14
    gates794=span('b794', 16, 37),   # b794's twenty gate reads, the gate tools committed to the last read banked (steps 17 to 37)
    ledger794=span('b794', 43, 45),  # b794's ledger-lines tool to the papers` ledger commit d003355e
)
assert LIKE['rec794']['ca'] == '4dc45388' and LIKE['rec794']['pb'] == 'closing', LIKE['rec794']
assert LIKE['stop794']['ca'] == 'd4c6fbe1' and LIKE['stop794']['cb'] == '9d7ff136', LIKE['stop794']
CLOSE_GROSS = LIKE['rec794']['h']
CLOSE_RUN = round(CLOSE_GROSS - LIKE['stop794']['h'], 2)
CLOSE = max(CLOSE_GROSS, CLOSE_RUN)
BEGIN_CLOSE = round(CEIL - CLOSE, 2)
GATE_BEGIN = min(GATE_BY, BEGIN_CLOSE)
PER_GATE = round(LIKE['gates794']['h'] / 20.0, 3)
GATES_EST = round(max(PER_GATE * 3 + 0.15, 0.30), 2)   # three gates at b794's rate, with the gate tools carried and committed (the seat's 0.15 h)
EDS_EST = 0.40      # the seat's figure for the keys tool, the three editions at 19 keys, their REGISTRY rows and the papers' push
CHECK = 0.15        # the seat's figure for the builder's check of (5)(a) over the three editions
READ5B = 0.40       # the seat's figure for the read of (5)(b): Titchmarsh's treatise at three places, banked and pushed
REST_SZ = 0.30      # the seat's figure for the rest of step zero: the intake, the misses, the read-first and step-zero banks, the list of (3)(d)
QUESTIONS = 0.30    # the seat's figure for the one question of (6)(e) at most, and its wait, counted inside the ceiling
LEDGER = 0.25       # the seat's figure for [L1] to [L3], [SR-36] and [SR-37]
DISPATCH_CAP = 0
L = []
L.append('b795 -- STEP ZERO, (R405)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b795_price.py, committed before its run, from b794`s step rows (the record close (3)(b) names, and its editions, checks')
L.append('### and gates); its json data/b795_price.json written by the same run. An estimate is the seat`s and printed so. No figure of the navigator`s')
L.append('### workspace enters this table. THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it, the hours' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### paused at the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('rec794', 'b794`s record close: its close tools committed to its closing page, the stop inside it'),
                ('stop794', 'the stop on the restart flag inside b794`s close'),
                ('eds794', 'b794`s twenty editions with their REGISTRY blocks, from its last step-zero commit'),
                ('chk794', 'b794`s three checks of its (5)'),
                ('gates794', 'b794`s twenty gate reads, the gate tools committed to the last read banked'),
                ('ledger794', 'b794`s ledger-lines tool to the papers` ledger commit')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b))')
L.append('  THE RECORD CLOSE: b794`s %.2f h gross, of which the stop %.2f h and the hours run %.2f h ; the larger, %.2f h, THE PRICE' % (
    CLOSE_GROSS, LIKE['stop794']['h'], CLOSE_RUN, CLOSE))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside %d hours: hour %.2f, %sZ (with no pause; a pause moves it by its own length)' % (
    CEIL, BEGIN_CLOSE, (T0 + DT.timedelta(hours=BEGIN_CLOSE)).isoformat()))
L.append('')
L.append('## THE SHARES OF (3)(c), THE RULING`S')
L.append('  (4)    C1  THE THREE EDITIONS by the keys tool at 19 keys, each composition against part 2`s digest, written beside its source with its REGISTRY row, '
         'the papers` commit pushed and read back | inside the opening %.1f h, by %sZ | the seat`s %.2f h, beside %s' % (
             EDITIONS_BY, (T0 + DT.timedelta(hours=EDITIONS_BY)).isoformat(), EDS_EST, show(LIKE['eds794'])))
L.append('  (5)(a) C1  THE BUILDER`S CHECK over the three editions | %.2f h, the seat`s figure, beside %s' % (CHECK, show(LIKE['chk794'])))
L.append('  (5)(b) C2  THE READ OF TITCHMARSH`S TREATISE at three places, after the editions | %.2f h, the seat`s figure (no like row: no act read this file)' % READ5B)
L.append('  (6)    C3  THE THREE GATES, in (6)`s order, each read banked and pushed before the next | %.2f h, the seat`s figure: three at b794`s rate of %.3f h a gate (%s) with the tools ; '
         'THE LAST GATE READ BEGUN BY HOUR %.2f, %sZ' % (GATES_EST, PER_GATE, show(LIKE['gates794']), GATE_BEGIN, (T0 + DT.timedelta(hours=GATE_BEGIN)).isoformat()))
L.append('  (6)(e) C3  ONE QUESTION AT MOST and its wait | %.2f h, the seat`s figure' % QUESTIONS)
L.append('  (9)    C4  THE LEDGER LINES [L1] TO [L3] AND THE SOURCE ROWS [SR-36] AND [SR-37] | %.2f h, the seat`s figure, beside %s' % (LEDGER, show(LIKE['ledger794'])))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat`s %.2f h in the sum, printed so' % (SPENT, REST_SZ))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R405)(3)(a), (b), (c)): 4 hours of the clock from the opening row, the waits for answers inside it, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 4 hours end at %sZ with no pause ; THE HOURS PAUSED TO THIS TABLE %.2f' % (
    T0.isoformat(), (T0 + DT.timedelta(hours=CEIL)).isoformat(), PAUSED))
L.append('  THE EDITIONS WRITTEN AND PUSHED BY HOUR %.1f, %sZ ; THE READ OF (5)(b) AFTER THEM ; THE LAST GATE READ BEGUN BY HOUR %.2f, %sZ (hour 2 or the close`s hour %.2f, '
         'whichever is sooner); a paper whose read has not begun by then carried by one line of the closing, its edition written and unaltered' % (
             EDITIONS_BY, (T0 + DT.timedelta(hours=EDITIONS_BY)).isoformat(), GATE_BEGIN, (T0 + DT.timedelta(hours=GATE_BEGIN)).isoformat(), BEGIN_CLOSE))
SZ = SPENT + REST_SZ
LO = round(SZ + EDS_EST + CHECK + READ5B + GATES_EST + QUESTIONS + LEDGER + CLOSE, 2)
L.append('  THE SUM: step zero %.2f h + the editions %.2f + the builder`s check %.2f + the read %.2f + the gates %.2f + the question %.2f + the ledger lines %.2f + the close %.2f '
         '= %.2f h against %d h -> %s' % (SZ, EDS_EST, CHECK, READ5B, GATES_EST, QUESTIONS, LEDGER, CLOSE, LO, CEIL,
                                         'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE ORDER OF (3)(c) GOVERNS' % (LO - CEIL)))
L.append('')
L.append('## THE DISPATCH CAP ((15)): %d, nothing built and no dispatch sent' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (b794`s, the stop inside it), BEGUN BY HOUR %.2f ; THE EDITIONS BY HOUR 1 ; THE LAST GATE '
         'BEGUN BY HOUR %.2f ; THE SUM %.2f h AGAINST 4 h ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (SPENT, CLOSE, BEGIN_CLOSE, GATE_BEGIN, LO))
text = NL.join(L) + NL
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         close_record=dict(gross=CLOSE_GROSS, run=CLOSE_RUN, price=CLOSE), begin_close_h=BEGIN_CLOSE, editions_by_h=EDITIONS_BY,
         gate_begin_h=GATE_BEGIN, gates_h=GATES_EST, editions_h=EDS_EST, check_h=CHECK, read5b_h=READ5B, questions_h=QUESTIONS,
         ledger_h=LEDGER, sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b795_price.txt', text), ('b795_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
elif sys.argv[1:] != ['dry']:
    sys.exit(__doc__)
