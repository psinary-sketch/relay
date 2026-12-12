# -*- coding: utf-8 -*-
"""b800 step zero, (R410)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b799_price.py carried by (R410)(2)(ap) (fold.py carry, data/b800_carry_price.txt) and its rows set here to (R410)'s parts, the build's
rows of b799 having nothing to price at a computing act. THE RECORD CLOSE is priced from b799's step rows ((3)(b): "from b799's step rows"),
read by its two rows' times and commits, never typed: its close tool committed with the order's line read back (ab661564, row 29) to its
closing page (10acfc20, row 37), the root's wait read from data/b799_author_answers.json (the call's ts and result_ts) and set apart as
(R410)(3)(a) sets it. THE LINES OF (7) (five entries of FINDINGS, the line [O] of OPEN_TRAILS, each read back) are priced by b799's own rows
from its ledger tool's commit (d1c5b2c1, row 27) to the read-back of its one line (ab661564, row 29), scaled by the seat to six lines and
printed so. THE FIVE RUNS take the shares (3)(c) gives them, in its order: (P-e) 1, (P-b) 2, (P-a) 0.5, (P-d) 1.5, (P-c) 0.5 hours, each set
again after the timing of (5) PART C. THE TOOLS AND CONTROLS of (5) PART A and PART B and the readings of (4) are the seat's estimates,
printed so. THE HOUR AT WHICH THE LINES OF (7) MUST BEGIN ((3)(b)) is printed; the run of (P-c) is begun by hour 6, or by that hour where it
is sooner, or closes NOT RUN ((3)(c)). The ceiling is 8 hours from the opening row; where the table's sum passes 8, the sum is the ceiling to
10 hours and no further ((3)(a)). The clock stops while the root's question waits; no pause stands at this table, the hours paused printed
0. No dispatch is sent at this act ((2), (14)). Writes data/b800_price.txt and data/b800_price.json, each whole, once (mode x); `dry`
writes nothing.

  python -X utf8 -u tools/b800_price.py dry|write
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
PC_BY = 6.0
PAUSED = 0.0
SHARES = (('(P-e)', 'the eighteen fields', 1.0), ('(P-b)', 'the order of births', 2.0), ('(P-a)', 'visibility', 0.5),
          ('(P-d)', 'the room', 1.5), ('(P-c)', 'the onset near a birth, its reach read first', 0.5))
REST_SZ = 0.40     # ### the seat's figure for the rest of step zero: the list of (3)(d), the list of (3)(e), the citation check, the scans and intake, the reads, the banks
READINGS = 0.15    # ### the seat's figure for (4): [P] banked alone and both gates run on it
TOOLS = 1.25       # ### the seat's figure for (5) PART A and PART B: the member, the trace, the births, the line function, and the controls (T-1) to (T-5)
LINES_N = 6        # ### five entries of FINDINGS and the one line [O]


def rows(act):
    return json.load(io.open(os.path.join(D, '%s_steps.json' % act), encoding='utf-8'))['rows']


def t(s):
    return DT.datetime.strptime(s[:19], '%Y-%m-%dT%H:%M:%S')


def span(act, a, b):
    r = rows(act)
    x, y = r[a - 1], r[b - 1]
    h = (t(y['at']) - t(x['at'])).total_seconds() / 3600.0
    return dict(act=act, a=a, b=b, at_a=x['at'][11:19], at_b=y['at'][11:19], ca=x['commit'][:8], cb=y['commit'][:8], h=round(h, 3),
                pa=x.get('phase'), pb=y.get('phase'))


def show(s):
    return '%s rows %d to %d, %s to %s, %.2f h (%s to %s)' % (s['act'], s['a'], s['b'], s['at_a'], s['at_b'], s['h'], s['ca'], s['cb'])


def root_wait(act):
    j = json.load(io.open(os.path.join(D, '%s_author_answers.json' % act), encoding='utf-8'))
    assert len(j['calls']) == 1, (act, len(j['calls']))
    c = j['calls'][0]
    return c['ts'][11:19], c['result_ts'][11:19], round((t(c['result_ts']) - t(c['ts'])).total_seconds() / 3600.0, 3)


OPEN = rows('b800')[0]
assert OPEN['commit'].startswith('36644392') and OPEN['at'] == '2026-12-12T04:07:22Z', OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    rec799=span('b799', 29, 37),     # b799's record close: its close tool committed with the order's line read back (ab661564) to its closing page (10acfc20)
    lines799=span('b799', 27, 29),   # b799's ledger line: its ledger tool's commit (d1c5b2c1) to the read-back of its one line (ab661564)
)
assert LIKE['rec799']['ca'] == 'ab661564' and LIKE['rec799']['cb'] == '10acfc20' and LIKE['rec799']['pb'] == 'closing', LIKE['rec799']
assert LIKE['lines799']['ca'] == 'd1c5b2c1' and LIKE['lines799']['cb'] == 'ab661564', LIKE['lines799']
W799 = root_wait('b799')
assert LIKE['rec799']['at_a'] < W799[0] < W799[1] < LIKE['rec799']['at_b'], W799
CLOSE = round(LIKE['rec799']['h'] - W799[2], 2)
LINES = round(LIKE['lines799']['h'] * LINES_N, 2)
RUNS = round(sum(h for _k, _n, h in SHARES), 2)
BEGIN_LINES = round(CEIL - CLOSE - LINES, 2)
PC_BEGIN = min(PC_BY, BEGIN_LINES)
LO = round(SPENT + REST_SZ + READINGS + TOOLS + RUNS + LINES + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_LINES_T = round(CEIL_TAKEN - CLOSE - LINES, 2)
PC_BEGIN_T = min(PC_BY, BEGIN_LINES_T)

L = []
L.append("b800 -- STEP ZERO, (R410)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)" % NOW.isoformat())
L.append('')
L.append("### written by tools/b800_price.py, committed before its run, from b799's step rows ((3)(b)), its root's wait read from its answers bank and")
L.append("### set apart, b799's rows for its ledger line, the shares (3)(c) gives the runs, and the seat's estimates for the readings and the tools; its json")
L.append("### data/b800_price.json written by the same run. An estimate is the seat's and printed so. THE OPENING ROW is the act's first step row, relay")
L.append("### %s at %sZ; every hour below counted from it, the root's wait and the hours paused at the author's word printed apart." % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('rec799', "b799's record close: its close tool committed with the order's line read back, to its closing page"),
                ('lines799', "b799's ledger line: its ledger tool's commit to the read-back of its one line at the papers' remote")):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append("  the root's wait inside b799's close: asked %sZ, answered %sZ, %.2f h (data/b799_author_answers.json)" % W799)
L.append("  BESIDE, NOT USED: b789, the nearest act of this kind, stood at hour 3.13 of its 7 at its page, its thirteen fields inside one hour at 0.6 s for a "
         "unit of height at the largest field (data/b789_closing.txt :250 ; data/b789_lowest_pair_price.txt), as (R410)(3)(a) reads it")
L.append('')
L.append("## THE CLOSE, PRICED FIRST ((3)(b)), THE ROOT'S WAIT SET APART ((3)(a))")
L.append("  b799's %.2f h less its root's wait %.2f h = THE PRICE %.2f h" % (LIKE['rec799']['h'], W799[2], CLOSE))
L.append("  THE LINES OF (7) BEFORE IT: b799's one line %.2f h, times %d lines (five entries of FINDINGS and [O]) = %.2f h, the seat's scaling" % (
    LIKE['lines799']['h'], LINES_N, LINES))
L.append("    THE HOUR AT WHICH THE LINES OF (7) MUST BEGIN ((3)(b)), for the act to end inside the ceiling taken: hour %.2f, %sZ (with no pause and the "
         "root's wait apart; each moves it by its own length)" % (BEGIN_LINES_T, (T0 + DT.timedelta(hours=BEGIN_LINES_T)).isoformat()))
L.append("    AT THAT HOUR the run in hand stops at the unit it is in and is scored on the units finished where they decide it, or closes NOT RUN by one line ((3)(c)).")
L.append('')
L.append("## THE READINGS AND THE TOOLS, (4) AND (5) PART A AND PART B, THE SEAT'S ESTIMATES")
L.append("  (4) [P] banked alone and both gates run on it: %.2f h ; (5) PART A and PART B, the tools with the controls (T-1) to (T-5): %.2f h" % (READINGS, TOOLS))
L.append('')
L.append("## THE FIVE RUNS, (3)(c), IN ITS ORDER, EACH SHARE SET AGAIN AFTER THE TIMING OF (5) PART C, WHAT A RUN LEAVES PASSING TO THE RUN AFTER IT")
for k, name, h in SHARES:
    L.append('  %s %s: %.2f h' % (k, name, h))
L.append('  THE FIVE: %.2f h' % RUNS)
L.append("  THE RUN OF (P-c) BEGUN BY HOUR %.2f, %sZ: hour 6 or the hour of (3)(b), whichever is sooner; not begun by then, (P-c) closes NOT RUN by one line" % (
    PC_BEGIN_T, (T0 + DT.timedelta(hours=PC_BEGIN_T)).isoformat()))
L.append("  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat's %.2f h in the sum, printed so" % (SPENT, REST_SZ))
L.append('')
L.append("## THE CEILING AND THE HOURS ((R410)(3)(a)): 8 hours of the clock from the opening row, the root's wait apart, a pause at the author's word apart")
L.append("  the opening row %sZ ; the 8 hours end at %sZ with no pause and no wait ; THE HOURS PAUSED TO THIS TABLE %.2f ; THE ROOT'S WAIT TO THIS TABLE 0.00" % (
    T0.isoformat(), (T0 + DT.timedelta(hours=CEIL)).isoformat(), PAUSED))
L.append('  THE SUM: step zero %.2f + %.2f + the readings %.2f + the tools %.2f + the runs %.2f + the lines %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    SPENT, REST_SZ, READINGS, TOOLS, RUNS, LINES, CLOSE, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 10 HOURS ((3)(a)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, ending at %sZ with no pause and no wait' % (CEIL_TAKEN, (T0 + DT.timedelta(hours=CEIL_TAKEN)).isoformat()))
L.append('')
L.append("## NO DISPATCH ((2), (14)): nothing is built and no dispatch is sent at this act")
L.append('')
L.append("### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (b799's, its root's wait apart) ; THE LINES OF (7) %.2f h, "
         "BEGUN BY HOUR %.2f ; THE RUNS %.2f h IN THE SHARES OF (3)(c) ; (P-c) BEGUN BY HOUR %.2f ; THE SUM %.2f h AGAINST 8 h ; THE CEILING %.2f h ; PAUSED 0.00 h**" % (
             SPENT, CLOSE, LINES, BEGIN_LINES_T, RUNS, PC_BEGIN_T, LO, CEIL_TAKEN))
text = NL.join(L) + NL
assert '`' not in text, 'a backtick in the table'
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         root_waits=dict(b799=W799), close_record=dict(b799=CLOSE, price=CLOSE), lines_h=LINES, begin_lines_h=BEGIN_LINES_T,
         pc_begin_h=PC_BEGIN_T, shares=[dict(run=k, name=n, h=h) for k, n, h in SHARES], runs_h=RUNS, readings_h=READINGS, tools_h=TOOLS,
         rest_step_zero_h=REST_SZ, sum_h=LO)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b800_price.txt', text), ('b800_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
elif sys.argv[1:] != ['dry']:
    sys.exit(__doc__)
