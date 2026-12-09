# -*- coding: utf-8 -*-
"""b791 step zero, (R401)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, BOTH CLOSES PRICED BEFORE THE CEILING IS TAKEN.

tools/b790_price.py's form, its rows set to (R401)'s parts. Each like row is read from a step bank (data/b785_steps.json, the last Lean act,
and data/b790_steps.json, the last record close) by its two rows' times and commits, never typed. The shares of (3)(c) are the ruling's and
are printed as the parts' ceilings. Both closes of (2) are priced: THE LEAN CLOSE (where (4)(c) compiles and (5) cuts the tag) from b785's
rows, its lock-to-closing route plus its prints; THE RECORD CLOSE (where no Lean compiles) from b790's rows. The hour each close must begin
for the act to end inside 8 hours is printed; by (3)(b) that hour is the hour by which the last part (the plan of (4)(d)) is begun, and by
(3)(c) the plan is begun by hour 5 or by that hour where sooner. The dispatch cap of SIDE-explicit-formula is set here before any dispatch.
Writes data/b791_price.txt and data/b791_price.json, each whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b791_price.py dry|write
"""
import datetime as DT
import io
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
NL = '\n'
CEIL = 8.0
PLAN_BY = 5.0


def rows(act):
    return json.load(io.open(os.path.join(D, '%s_steps.json' % act), encoding='utf-8'))['rows']


def t(s):
    return DT.datetime.strptime(s[:19], '%Y-%m-%dT%H:%M:%S')


def span(act, a, b):
    r = rows(act)
    x, y = r[a - 1], r[b - 1]
    h = (t(y['at']) - t(x['at'])).total_seconds() / 3600.0
    return dict(act=act, a=a, b=b, at_a=x['at'][11:19], at_b=y['at'][11:19], ca=x['commit'][:8], cb=y['commit'][:8], h=round(h, 2))


def show(s):
    return '%s rows %d to %d, %s to %s, %.2f h (%s to %s)' % (s['act'], s['a'], s['b'], s['at_a'], s['at_b'], s['h'], s['ca'], s['cb'])


OPEN = rows('b791')[0]
assert OPEN['commit'].startswith('3837a53c'), OPEN['commit']
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0, 2)

LIKE = dict(
    sz785=span('b785', 1, 11),     # b785's step zero, its opening row to its corrigendum (price, kernel route and its control, citation, readfirst, banks)
    sz790=span('b790', 1, 10),     # b790's step zero, its opening row to its step-zero banks
    lean_route=span('b785', 86, 99),   # b785's lock to its closing row: lock, seal, the pushed banks restored, pre-root, root, record, closing
    lean_prints=span('b785', 49, 50),  # b785's prints tool committed and the prints banked at the three tags
    lean_whole=span('b785', 47, 99),   # b785's whole Component 5, its repairs after the gate inside it
    rec790=span('b790', 23, 29),   # b790's record close: close tools, the root question and its wait, the root, the rows after it, the closing page
    ledger790=span('b790', 7, 9),  # b790's source finder, ledger route and the papers' ledger row
    kernel785=span('b785', 20, 27),  # b785's Component 2: the controls tool to the row for dispatches 3 to 5
)
CLOSE_LEAN_LO = round(LIKE['lean_route']['h'] + LIKE['lean_prints']['h'], 2)
CLOSE_LEAN_HI = LIKE['lean_whole']['h']
CLOSE_REC_LO = LIKE['rec790']['h']
CLOSE_REC_HI = 1.00
BEGIN_LEAN = round(CEIL - CLOSE_LEAN_LO, 2)
BEGIN_REC = round(CEIL - CLOSE_REC_LO, 2)
PLAN_BEGIN = min(PLAN_BY, BEGIN_LEAN)
SHARES = [('(4)(a)', 'C1', 'THE CENSUS: a tool committed before its run, its two controls (MultLogDeriv.lean naming no form; EpsteinZQ.lean listing the form`s own declaration) before its rows; the rows of the nineteen modules at v0.49; the seat`s classes by reading statement and proof', 2.0),
          ('(4)(b)', 'C2', 'THE THREE DESIGN POINTS: the declarations using r_Q(1) = 2; the Wide directory`s readers of the strip`s two numbers; the kernel of Mathlib for each tier, searched at the kernel`s pin with its pattern and yield printed', 1.0),
          ('(4)(c)', 'C2', 'THE STATEMENT: one new file, the object as a structure, its numbers, series and gamma base, the four predicates with the form a parameter, one Prop, one theorem at (1, 1, 6); built by dispatch in SIDE-explicit-formula; no sorry, three standard axioms', 2.0),
          ('(4)(d)', 'C3', 'THE PLAN AND ITS PRICE: data/b791_family_plan.txt in the three plans` form, the groups and tiers, lines and dispatches, the cut into acts, both sums, the :17716 figure beside', 1.0)]
DISPATCH_CAP = 8   # the seat's figure: the statement's builds (up to 6) and the prints of (6) (up to 2)
L = []
L.append('b791 -- STEP ZERO, (R401)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, BOTH CLOSES PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b791_price.py, committed before its run, from b785`s step rows (data/b785_steps.json, the last Lean act and its close)')
L.append('### and b790`s (data/b790_steps.json, the last record close); its json data/b791_price.json written by the same run. Rows are items: the')
L.append('### key | the component | what it is | the share or the range | the like row. An estimate is the seat`s and printed so. No figure of the')
L.append('### navigator`s workspace enters this table. THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it.' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('sz785', 'b785`s step zero, its opening row to its corrigendum commit (its price table, kernel route and control, citation sections, read-first bank and step-zero banks inside)'),
                ('sz790', 'b790`s step zero, its opening row to its step-zero banks` commit'),
                ('kernel785', 'b785`s Component 2, its controls tool to its row for dispatches 3 to 5 (Theorem A`s first cut built by dispatch with its repairs)'),
                ('ledger790', 'b790`s source finder and ledger route to the papers` commit of its row'),
                ('lean_prints', 'b785`s prints tool committed and the prints banked at its three tags'),
                ('lean_route', 'b785`s lock to its closing row: the lock, the seal, two pushed banks restored, the pre-root, the root, the record and the closing page'),
                ('lean_whole', 'b785`s whole Component 5, the close steps, its repairs and probes after the gate, the lock, the seal, the root and the closing'),
                ('rec790', 'b790`s record close: its close tools, the root question and the wait on the author`s answer, the root, the rows after it and the closing page')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('')
L.append('## BOTH CLOSES, PRICED FIRST ((3)(b))')
L.append('  THE LEAN CLOSE (where (4)(c) compiles and (5) cuts v0.50): b785`s lock-to-closing route %.2f h + its prints %.2f h = %.2f h, THE LOWER FIGURE ; b785`s whole Component 5 %.2f h beside it as the upper, its repairs after the gate inside it, no cap' % (
    LIKE['lean_route']['h'], LIKE['lean_prints']['h'], CLOSE_LEAN_LO, CLOSE_LEAN_HI))
L.append('    THE HOUR THE LEAN CLOSE MUST BEGIN for the act to end inside %d hours: hour %.2f, %sZ' % (CEIL, BEGIN_LEAN, (T0 + DT.timedelta(hours=BEGIN_LEAN)).isoformat()))
L.append('  THE RECORD CLOSE (where no Lean compiles): b790`s record close %.2f h, THE LOWER FIGURE ; the seat`s upper %.2f h beside it, no cap' % (CLOSE_REC_LO, CLOSE_REC_HI))
L.append('    THE HOUR THE RECORD CLOSE MUST BEGIN: hour %.2f, %sZ' % (BEGIN_REC, (T0 + DT.timedelta(hours=BEGIN_REC)).isoformat()))
L.append('  (at b785`s whole Component 5 the Lean close would not fit the ceiling at all: %.2f h against %d h; printed beside, not governing: the price is the lock-to-closing route the ruling`s close takes)' % (CLOSE_LEAN_HI, CEIL))
L.append('')
L.append('## THE SHARES OF (3)(c), THE RULING`S, EACH A PART`S CEILING; THE DEFAULT IN PLACE OF A QUESTION: A PART AT ITS SHARE IS STOPPED WITH WHAT IT HAS BANKED')
h = SPENT + 0.45
for key, comp, what, share in SHARES:
    L.append('  %-7s %s  %s | share %.1f h | begins at hour %.2f, the seat`s figure (spent + 0.45 h for the rest of step zero), each part before it at its whole share' % (key, comp, what, share, h))
    h += share
L.append('  (7)     C3  THE LEDGER LINES [O] and [C] appended to OPEN_TRAILS and read back at the papers` remote, after (4)(d) | %.2f h like %s ; the seat`s figure 0.10 h in the sum, printed so' % (LIKE['ledger790']['h'], show(LIKE['ledger790'])))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat`s 0.30 h in the sum, printed so, beside %s, and %s' % (SPENT, show(LIKE['sz790']), show(LIKE['sz785'])))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R401)(3)(a), (b), (c)): 8 hours of the clock from the opening row, the waits inside it')
L.append('  the opening row %sZ ; the 8 hours end at %sZ' % (T0.isoformat(), (T0 + DT.timedelta(hours=CEIL)).isoformat()))
L.append('  THE PLAN OF (4)(d) BEGUN BY HOUR %.2f, %sZ: hour 5 or the Lean close`s hour %.2f, whichever is sooner ((3)(b), (c))' % (PLAN_BEGIN, (T0 + DT.timedelta(hours=PLAN_BEGIN)).isoformat(), BEGIN_LEAN))
LO = round(SPENT + 0.30 + sum(s for *_x, s in SHARES) + 0.10 + CLOSE_LEAN_LO, 2)
L.append('  THE SUM AT THE SHARES WITH THE LEAN CLOSE: step zero %.2f + 0.30 + the shares %.1f + the ledger lines 0.10 + the close %.2f = %.2f h against %d h -> %s' % (
    SPENT, sum(s for *_x, s in SHARES), CLOSE_LEAN_LO, LO, CEIL, 'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE ORDER OF (3)(c) GOVERNS, EACH PART STOPPED AT ITS SHARE AND THE PLAN BEGUN BY HOUR %.2f' % (LO - CEIL, PLAN_BEGIN)))
L.append('')
L.append('## THE DISPATCH CAP ((2), (14)): %d in SIDE-explicit-formula and in no other kernel, set here before any dispatch: the seat`s figure, printed so: the statement`s builds up to 6 and the prints of (6) up to 2; a dispatch past it is printed and asks no question' % DISPATCH_CAP)
L.append('')
L.append('## THE WAITS, COUNTED INSIDE THE CEILING AND NOT PRICED APART: the author`s word where the ruling says to wait (PATHS, :9; none at step')
L.append('## zero, both parts found at their digests) and the root question of (13), each printed with its time and counted inside the 8 hours.')
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE LEAN CLOSE %.2f h (b785`s route), BEGUN BY HOUR %.2f ; THE RECORD CLOSE %.2f h (b790`s), BEGUN BY HOUR %.2f ; THE PLAN BEGUN BY HOUR %.2f ; THE SHARES 2, 1, 2 AND 1 h ; THE SUM %.2f h AGAINST 8 h ; THE DISPATCH CAP %d ; THE WAITS INSIDE THE CEILING**' % (
    SPENT, CLOSE_LEAN_LO, BEGIN_LEAN, CLOSE_REC_LO, BEGIN_REC, PLAN_BEGIN, LO, DISPATCH_CAP))
text = NL.join(L) + NL
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, spent_h=SPENT, like=LIKE, close_lean=[CLOSE_LEAN_LO, CLOSE_LEAN_HI],
         close_record=[CLOSE_REC_LO, CLOSE_REC_HI], begin_lean_h=BEGIN_LEAN, begin_record_h=BEGIN_REC, plan_begin_h=PLAN_BEGIN,
         shares=[dict(key=k, comp=c, share=s) for k, c, _w, s in SHARES], sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b791_price.txt', text), ('b791_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
elif sys.argv[1:] != ['dry']:
    sys.exit(__doc__)
