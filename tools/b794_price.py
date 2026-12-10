# -*- coding: utf-8 -*-
"""b794 step zero, (R404)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b793_price.py's form, its rows set to (R404)'s parts. Each like row is read from a step bank (data/b792_steps.json and
data/b793_steps.json, the two record closes (3)(b) names; data/b790_steps.json, the last act of eleven editions and eleven gates) by its two
rows' times and commits, never typed. The shares of (3)(c) are the ruling's: the twenty editions written and pushed inside the opening 1.5
hours, the last gate read begun by hour 5. THE RECORD CLOSE is priced from b792's and b793's rows, the larger taken as the price; the hour
it must begin for the act to end inside 8 hours is printed; by (3)(c) a paper whose gate read has not begun by hour 5, or by that hour where
it is sooner, is carried. No dispatch at this act ((15)): the cap 0. Writes data/b794_price.txt and data/b794_price.json, each whole, once
(mode x); `dry` writes nothing.

  python -X utf8 -u tools/b794_price.py dry|write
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
EDITIONS_BY = 1.5
GATE_BY = 5.0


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


OPEN = rows('b794')[0]
assert OPEN['commit'].startswith('e1456611'), OPEN['commit']
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0, 2)

LIKE = dict(
    rec792=span('b792', 22, 27),     # b792's record close: the close tool and remote heads, the root question and its wait, the root, the rows after it, the closing page
    rec793=span('b793', 42, 51),     # b793's record close: the close tool and remote heads, the scans, the root question and its wait, the root, the rows after it, the closing page
    sz793=span('b793', 1, 8),        # b793's step zero, its opening row to its last step-zero commit before Component 1
    keys790=span('b790', 11, 15),    # b790's keys tool committed to the eleven editions and their REGISTRY blocks written
    gate790=span('b790', 16, 18),    # b790's gate tools committed to the eleven gates read and banked
    gates790=span('b790', 17, 18),   # b790's gates 2 to 11, ten gates after the first
    served790=span('b790', 19, 21),  # b790's closing lines of the entered papers appended
)
for k in ('rec792', 'rec793'):
    assert LIKE[k]['pb'] in ('record', 'closing', 'component 4', 'root'), (k, LIKE[k])
CLOSE_LO = max(LIKE['rec792']['h'], LIKE['rec793']['h'])
CLOSE_HI = 1.00
BEGIN_CLOSE = round(CEIL - CLOSE_LO, 2)
GATE_BEGIN = min(GATE_BY, BEGIN_CLOSE)
PER_GATE = round(LIKE['gates790']['h'] / 10.0, 3)
GATES_EST = round(LIKE['gate790']['h'] - LIKE['gates790']['h'] + PER_GATE * 19, 2)   # the first gate with its tools at b790's figure, the nineteen others at b790's rate
REST_SZ = 0.60     # the seat's figure for the rest of step zero: the waiting items, the list of (3)(d), the citation sections and check, the intake, the banks' commit
CHECKS = 0.40      # the seat's figure for the three checks of (5): the builder's check mode, the re-pin reader, the print sentences tool with its control
LEDGER = 0.30      # the seat's figure for the ledger lines [L1] to [L3], the registry notes of [E] and the closing lines of (6)(f)
QUESTIONS = 0.50   # the seat's figure for the questions of (6)(d) and their waits, counted inside the ceiling
SHARES = [('(4)', 'C1', 'THE TWENTY EDITIONS by the keys tool at 576 keys, each composition against part 2`s digest, written beside its source with its REGISTRY row (the five of block [E] under their titles` names), the papers` commit pushed and read back', EDITIONS_BY)]
DISPATCH_CAP = 0
L = []
L.append('b794 -- STEP ZERO, (R404)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b794_price.py, committed before its run, from b792`s and b793`s step rows (the two record closes (3)(b) names) and')
L.append('### b790`s (the last act of eleven editions and eleven gates); its json data/b794_price.json written by the same run. Rows are items:')
L.append('### the key | the component | what it is | the share or the range | the like row. An estimate is the seat`s and printed so. No figure of')
L.append('### the navigator`s workspace enters this table. THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it.' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('rec792', 'b792`s record close: the close tool and the remote-heads reader, the root question and its wait, the banks left uncommitted, the root, the rows after it and the closing page'),
                ('rec793', 'b793`s record close: the close tool and the remote-heads reader, the scans, the root question and its wait, the root, the rows after it and the closing page'),
                ('sz793', 'b793`s step zero, its opening row to its last step-zero commit before Component 1'),
                ('keys790', 'b790`s keys tool committed to its eleven editions written and their REGISTRY blocks banked'),
                ('gate790', 'b790`s gate tools committed to its eleven gates read and banked'),
                ('gates790', 'b790`s gates 2 to 11, ten gates after the first'),
                ('served790', 'b790`s served tool to its closing lines appended')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b))')
L.append('  THE RECORD CLOSE: b792`s %.2f h and b793`s %.2f h, the larger %.2f h THE PRICE ; the seat`s upper %.2f h beside it, no cap' % (
    LIKE['rec792']['h'], LIKE['rec793']['h'], CLOSE_LO, CLOSE_HI))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside %d hours: hour %.2f, %sZ' % (CEIL, BEGIN_CLOSE, (T0 + DT.timedelta(hours=BEGIN_CLOSE)).isoformat()))
L.append('')
L.append('## THE SHARES OF (3)(c), THE RULING`S')
for key, comp, what, share in SHARES:
    L.append('  %-4s %s  %s | inside the opening %.1f h, by %sZ | like %s' % (key, comp, what, share, (T0 + DT.timedelta(hours=share)).isoformat(), show(LIKE['keys790'])))
L.append('  (5)  C2  THE THREE CHECKS, each banked | %.2f h, the seat`s figure' % CHECKS)
L.append('  (6)  C3  THE TWENTY GATES, in (6)`s order, each read banked and pushed before the next | %.2f h, the seat`s figure: b790`s first gate with its tools (%.2f h) and nineteen at b790`s rate of %.3f h a gate (%s) ; THE LAST GATE READ BEGUN BY HOUR %.2f, %sZ' % (
    GATES_EST, LIKE['gate790']['h'] - LIKE['gates790']['h'], PER_GATE, show(LIKE['gates790']), GATE_BEGIN, (T0 + DT.timedelta(hours=GATE_BEGIN)).isoformat()))
L.append('  (6)(d) C3  THE QUESTIONS AFTER ALL TWENTY READS ARE BANKED, three at most, their waits | %.2f h, the seat`s figure' % QUESTIONS)
L.append('  (9)  C4  THE LEDGER LINES [L1] TO [L3], the registry notes of [E] and the closing lines of (6)(f) | %.2f h, the seat`s figure, beside %s' % (LEDGER, show(LIKE['served790'])))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat`s %.2f h in the sum, printed so, beside %s' % (SPENT, REST_SZ, show(LIKE['sz793'])))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R404)(3)(a), (b), (c)): 8 hours of the clock from the opening row, the waits inside it')
L.append('  the opening row %sZ ; the 8 hours end at %sZ' % (T0.isoformat(), (T0 + DT.timedelta(hours=CEIL)).isoformat()))
L.append('  THE EDITIONS WRITTEN AND PUSHED BY HOUR %.1f, %sZ ; THE LAST GATE READ BEGUN BY HOUR %.2f, %sZ (hour 5 or the close`s hour %.2f, whichever is sooner); a paper whose read has not begun by then carried by one line of the closing, its edition written and unaltered' % (
    EDITIONS_BY, (T0 + DT.timedelta(hours=EDITIONS_BY)).isoformat(), GATE_BEGIN, (T0 + DT.timedelta(hours=GATE_BEGIN)).isoformat(), BEGIN_CLOSE))
LO = round(max(SPENT + REST_SZ, 0) + max(EDITIONS_BY - SPENT - REST_SZ, 0) + CHECKS + GATES_EST + QUESTIONS + LEDGER + CLOSE_LO, 2)
L.append('  THE SUM: step zero and the editions inside %.2f h + the checks %.2f + the gates %.2f + the questions %.2f + the ledger lines %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    max(SPENT + REST_SZ, EDITIONS_BY), CHECKS, GATES_EST, QUESTIONS, LEDGER, CLOSE_LO, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE ORDER OF (3)(c) GOVERNS' % (LO - CEIL)))
L.append('')
L.append('## THE DISPATCH CAP ((15)): %d, nothing built and no dispatch sent' % DISPATCH_CAP)
L.append('')
L.append('## THE WAITS, COUNTED INSIDE THE CEILING AND NOT PRICED APART: the questions of (6)(d), put after all twenty gate reads are banked, and the root')
L.append('## question of (14), each printed with its time and counted inside the 8 hours.')
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (the larger of b792`s and b793`s), BEGUN BY HOUR %.2f ; THE EDITIONS BY HOUR 1.5 ; THE LAST GATE BEGUN BY HOUR %.2f ; THE SUM %.2f h AGAINST 8 h ; THE DISPATCH CAP 0 ; THE WAITS INSIDE THE CEILING**' % (
    SPENT, CLOSE_LO, BEGIN_CLOSE, GATE_BEGIN, LO))
text = NL.join(L) + NL
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, spent_h=SPENT, like=LIKE, close_record=[CLOSE_LO, CLOSE_HI],
         begin_close_h=BEGIN_CLOSE, editions_by_h=EDITIONS_BY, gate_begin_h=GATE_BEGIN, gates_h=GATES_EST, checks_h=CHECKS, questions_h=QUESTIONS,
         ledger_h=LEDGER, sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b794_price.txt', text), ('b794_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
elif sys.argv[1:] != ['dry']:
    sys.exit(__doc__)
