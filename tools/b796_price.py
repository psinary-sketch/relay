# -*- coding: utf-8 -*-
"""b796 step zero, (R406)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b795_price.py's form, its rows set to (R406)'s parts. Each like row is read from data/b795_steps.json (the record close (3)(b) names,
and b795's editions, check and gates) by its two rows' times and commits, never typed; b794's twenty gate reads beside them for the rate a
gate. The shares of (3)(c) are the ruling's: the seven editions written and pushed inside the opening hour, the last gate read begun by hour
2. THE RECORD CLOSE is priced from b795's rows 25 (its close tools) to 31 (its closing page), which hold no stop; the hour the close must
begin is printed. Where the table's sum passes 4 hours, the sum is the ceiling, to 5 hours and no further ((3)(b)). A pause the author asks
for stops the clock ((3)(a)); none stands at this table, and the hours paused are printed 0. No dispatch at this act ((15)): the cap 0.
Writes data/b796_price.txt and data/b796_price.json, each whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b796_price.py dry|write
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


OPEN = rows('b796')[0]
assert OPEN['commit'].startswith('17e4d606'), OPEN['commit']
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    rec795=span('b795', 25, 31),     # b795's record close: its close tools committed (323d2520) to its closing page (f9597637), no stop inside
    eds795=span('b795', 4, 11),      # b795's last step-zero commit to its three editions, REGISTRY blocks and the papers' push capture
    chk795=span('b795', 11, 12),     # b795's builder's check of its (5)(a)
    gates795=span('b795', 14, 18),   # b795's three gate reads, the gate tools committed to the last read banked
    ent795=span('b795', 18, 20),     # b795's one question with its wait and its three entries
    ledger795=span('b795', 21, 24),  # b795's ledger tools to the papers' ledger commit 8e695148
    gates794=span('b794', 16, 37),   # b794's twenty gate reads, the gate tools committed to the last read banked
)
assert LIKE['rec795']['ca'] == '323d2520' and LIKE['rec795']['cb'] == 'f9597637' and LIKE['rec795']['pb'] == 'closing', LIKE['rec795']
assert LIKE['gates795']['ca'] == '37606e35' and LIKE['gates795']['cb'] == '3f3c4625', LIKE['gates795']
CLOSE = LIKE['rec795']['h']
BEGIN_CLOSE = round(CEIL - CLOSE, 2)
GATE_BEGIN = min(GATE_BY, BEGIN_CLOSE)
RATE795 = round(LIKE['gates795']['h'] / 3.0, 3)
RATE794 = round(LIKE['gates794']['h'] / 20.0, 3)
PER_GATE = max(RATE795, RATE794)
GATES_EST = round(PER_GATE * 7 + 0.15, 2)   # seven gates at the larger of b795's and b794's rates, with the gate tools carried and committed (the seat's 0.15 h)
EDS_EST = 0.50      # the seat's figure for the keys tool, the seven editions at 28 keys, their REGISTRY rows and the papers' push
CHECK = 0.15        # the seat's figure for the builder's check of (5) over the seven editions
REST_SZ = 0.30      # the seat's figure for the rest of step zero: the intake, the misses, the read-first and step-zero banks, the list of (3)(d)
QUESTIONS = 0.45    # the seat's figure for the one question of (6)(e) at most, its wait counted inside the ceiling, and the seven entries
LEDGER = 0.25       # the seat's figure for [L1] to [L3]
DISPATCH_CAP = 0
L = []
L.append('b796 -- STEP ZERO, (R406)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b796_price.py, committed before its run, from b795`s step rows (the record close (3)(b) names, and its editions, check')
L.append('### and gates) and b794`s gate rows for the rate a gate; its json data/b796_price.json written by the same run. An estimate is the seat`s and printed so.')
L.append('### No figure of the navigator`s workspace enters this table. THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### from it, the hours paused at the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('rec795', 'b795`s record close: its close tools committed to its closing page, no stop inside it'),
                ('eds795', 'b795`s three editions with their REGISTRY blocks and the papers` push, from its last step-zero commit'),
                ('chk795', 'b795`s builder`s check of its (5)(a)'),
                ('gates795', 'b795`s three gate reads, the gate tools committed to the last read banked'),
                ('ent795', 'b795`s one question with its wait and its three entries'),
                ('ledger795', 'b795`s ledger tools to the papers` ledger commit'),
                ('gates794', 'b794`s twenty gate reads, the gate tools committed to the last read banked')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b))')
L.append('  THE RECORD CLOSE: b795`s %.2f h, its rows holding no stop, THE PRICE' % CLOSE)
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside %d hours: hour %.2f, %sZ (with no pause; a pause moves it by its own length)' % (
    CEIL, BEGIN_CLOSE, (T0 + DT.timedelta(hours=BEGIN_CLOSE)).isoformat()))
L.append('')
L.append('## THE SHARES OF (3)(c), THE RULING`S')
L.append('  (4)    C1  THE SEVEN EDITIONS by the keys tool at 28 keys, each composition against part 2`s digest, written beside its source with its REGISTRY row, '
         'the papers` commit pushed and read back | inside the opening %.1f h, by %sZ | the seat`s %.2f h, beside %s' % (
             EDITIONS_BY, (T0 + DT.timedelta(hours=EDITIONS_BY)).isoformat(), EDS_EST, show(LIKE['eds795'])))
L.append('  (5)    C1  THE BUILDER`S CHECK over the seven editions | %.2f h, the seat`s figure, beside %s' % (CHECK, show(LIKE['chk795'])))
L.append('  (6)    C2  THE SEVEN GATES, in (6)`s order, each read banked and pushed before the next | %.2f h, the seat`s figure: seven at %.3f h a gate, the larger of b795`s '
         '%.3f (%s) and b794`s %.3f (%s), with the tools ; THE LAST GATE READ BEGUN BY HOUR %.2f, %sZ' % (
             GATES_EST, PER_GATE, RATE795, show(LIKE['gates795']), RATE794, show(LIKE['gates794']), GATE_BEGIN, (T0 + DT.timedelta(hours=GATE_BEGIN)).isoformat()))
L.append('  (6)(e) C2  ONE QUESTION AT MOST, its wait, and the seven entries | %.2f h, the seat`s figure, beside %s' % (QUESTIONS, show(LIKE['ent795'])))
L.append('  (9)    C3  THE LEDGER LINES [L1] TO [L3] | %.2f h, the seat`s figure, beside %s' % (LEDGER, show(LIKE['ledger795'])))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat`s %.2f h in the sum, printed so' % (SPENT, REST_SZ))
L.append('')
SZ = SPENT + REST_SZ
LO = round(SZ + EDS_EST + CHECK + GATES_EST + QUESTIONS + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
L.append('## THE CEILING AND THE HOURS ((R406)(3)(a), (b), (c)): 4 hours of the clock from the opening row, the waits for answers inside it, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 4 hours end at %sZ with no pause ; THE HOURS PAUSED TO THIS TABLE %.2f' % (
    T0.isoformat(), (T0 + DT.timedelta(hours=CEIL)).isoformat(), PAUSED))
L.append('  THE EDITIONS WRITTEN AND PUSHED BY HOUR %.1f, %sZ ; THE LAST GATE READ BEGUN BY HOUR %.2f, %sZ (hour 2 or the close`s hour %.2f, '
         'whichever is sooner); a paper whose read has not begun by then carried by one line of the closing, its edition written and unaltered' % (
             EDITIONS_BY, (T0 + DT.timedelta(hours=EDITIONS_BY)).isoformat(), GATE_BEGIN, (T0 + DT.timedelta(hours=GATE_BEGIN)).isoformat(), BEGIN_CLOSE))
L.append('  THE SUM: step zero %.2f h + the editions %.2f + the builder`s check %.2f + the gates %.2f + the question and the entries %.2f + the ledger lines %.2f + the close %.2f '
         '= %.2f h against %d h -> %s' % (SZ, EDS_EST, CHECK, GATES_EST, QUESTIONS, LEDGER, CLOSE, LO, CEIL,
                                         'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 5 HOURS ((3)(b)), %.2f h TAKEN' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h' % CEIL_TAKEN)
L.append('')
L.append('## THE DISPATCH CAP ((15)): %d, nothing built and no dispatch sent' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (b795`s, no stop), BEGUN BY HOUR %.2f ; THE EDITIONS BY HOUR 1 ; THE LAST GATE '
         'BEGUN BY HOUR %.2f ; THE SUM %.2f h AGAINST 4 h ; THE CEILING %.2f h ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (SPENT, CLOSE, BEGIN_CLOSE, GATE_BEGIN, LO, CEIL_TAKEN))
text = NL.join(L) + NL
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         close_record=dict(price=CLOSE), begin_close_h=BEGIN_CLOSE, editions_by_h=EDITIONS_BY,
         gate_begin_h=GATE_BEGIN, gates_h=GATES_EST, editions_h=EDS_EST, check_h=CHECK, questions_h=QUESTIONS,
         ledger_h=LEDGER, sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b796_price.txt', text), ('b796_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
elif sys.argv[1:] != ['dry']:
    sys.exit(__doc__)
