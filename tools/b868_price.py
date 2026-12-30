# -*- coding: utf-8 -*-
"""b868 step zero, (R478)(3)(a), (b), (c): THE PRICE TABLE, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b866_price.py's frame (the computing act on one registration before this one). The close and the ledger line priced from b866's
banked step rows (its ledger line, rows 13 to 14; its close, rows 14 to 18, with its root's wait of 19625 s apart, data/b866_closing.txt
:7). The computing parts priced from the navigator's runs as (3)(a) gives them -- the 53 fields of part 3 decided in 13 s, n0 and the sums
over subgroups at the 44 fields of T-4 in 5 s, step (A) by both routes in under 2 s a field at n0 above 500,000 -- on a machine that is
not the seat's, taken here at 2 s a field and five times over for the host and the banks; the read of the routine at the half hour (3)
gives it, and the other parts by the seat's own estimates. The record has shown prices low (data/b810_misses.txt (1)): where the sum
passes 3 hours, the sum is the ceiling, to 4 hours and no further, with no miss entered ((3)(b)). The shares ((3)(c)): step zero whole
before component 1; (17)(a) at once after it and pushed before the fields tool computes a datum of the four sets; the control of the
forecast begun by hour 1.5, the four sets by hour 2. The root's wait is set apart; no pause stands at this table. No module is built, no
toolchain is called and no dispatch is priced ((15)). Writes data/b868_price.txt and data/b868_price.json, each new.

  python -X utf8 -u tools/b868_price.py dry|write
"""
import datetime as DT
import io
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
NL = '\n'
CEIL = 3.0
CEIL_MAX = 4.0
CONTROL_BY = 1.5
FIELDS_BY = 2.0
PAUSED = 0.0
ROOT_WAIT_866 = 19625       # ### b866's root's wait (data/b866_closing.txt :7)
FIELD_S = 2.0 * 5           # ### the navigator's 2 s a field at the largest n0, five times over for the host and the banks
N_TEST, N_WHOLE = 142, 53
EST = dict(
    rest_sz=0.25,       # the price, the intake, the ferry scan, the readfirst bank, the list of (3)(d), the step-zero banks, the push
    registration=0.20,  # (17)(a): [P] banked whole with part 3 and the seat's row, the registration gate, committed and pushed, read back
    routine=0.50,       # (17)(b): part 2 read whole and committed unchanged, its digest printed ((3): a half hour to the read of the routine)
    fields_tool=0.45,   # (17)(b): tools/b868_fields.py written, the two searched by their syntax trees, committed and run dry
    controls=0.35,      # (17)(c): K-1 to K-6, the record's routines at the 19 and the five, the plants
    banks=0.08,         # each part's bank committed, the step rows, the relay pushed and read back, per part
    score=0.15,         # (17)(f): the five scored by [P](11)'s sentences, banked and pushed
)


def rows(act):
    return json.load(io.open(os.path.join(D, '%s_steps.json' % act), encoding='utf-8'))['rows']


def t(s):
    return DT.datetime.strptime(s[:19], '%Y-%m-%dT%H:%M:%S')


def span(act, a, b):
    r = rows(act)
    x, y = r[a - 1], r[b - 1]
    h = (t(y['at']) - t(x['at'])).total_seconds() / 3600.0
    return dict(act=act, a=a, b=b, at_a=x['at'][11:19], at_b=y['at'][11:19], ca=x['commit'][:8], cb=y['commit'][:8], h=round(h, 2), hx=h)


def show(s):
    return '%s rows %d to %d, %s to %s, %.2f h (%s to %s)' % (s['act'], s['a'], s['b'], s['at_a'], s['at_b'], s['h'], s['ca'], s['cb'])


def at(h):
    return (T0 + DT.timedelta(hours=h)).isoformat() + 'Z'


OPEN = rows('b868')[0]
assert OPEN['commit'].startswith('e8f9ac4c'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    ledger866=span('b866', 13, 14),   # b866's score pushed to its [L1] entered at the papers
    close866=span('b866', 14, 18),    # b866's close: the root's question and answer, the page, its step rows
)
CHK = (('ledger866', 'f6142b40', 'e5214b62'), ('close866', 'e5214b62', '90e20bfa'))
for k, a_, b_ in CHK:
    assert LIKE[k]['ca'] == a_ and LIKE[k]['cb'] == b_, (k, LIKE[k])


def h(k, w=0):
    return LIKE[k]['hx'] - w / 3600.0


CLOSE = round(h('close866', ROOT_WAIT_866), 2)
LEDGER = round(max(h('ledger866'), 0.10), 2)
FORECAST = round(N_WHOLE * FIELD_S / 3600.0 + EST['banks'], 2)
FOUR = round(N_TEST * FIELD_S / 3600.0 + EST['banks'], 2)
SZ = round(SPENT + EST['rest_sz'], 2)
CONTROL_AT = round(SZ + EST['registration'] + EST['routine'] + EST['fields_tool'] + EST['controls'] + EST['banks'], 2)
FOUR_AT = round(CONTROL_AT + FORECAST, 2)
LO = round(FOUR_AT + FOUR + EST['score'] + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
CONTROL_BEGIN = min(CONTROL_BY, BEGIN_CLOSE)
FOUR_BEGIN = min(FIELDS_BY, BEGIN_CLOSE)

L = []
L.append('b868 -- STEP ZERO, (R478)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE NAVIGATOR`S RUNS AND THE SEAT`S ESTIMATES, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b868_price.py, committed before its run ; the close and the ledger line from the step rows of b866 ; the computing parts from')
L.append('### the navigator`s runs ((3)(a)), taken at %.0f s a field ; the test %d fields, the control of the forecast %d.' % (FIELD_S, N_TEST, N_WHOLE))
L.append('### THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it; the root`s wait printed apart and not counted.' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k in sorted(LIKE):
    L.append('  %-10s %s' % (k, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): b866`s, its root`s wait apart; the root`s question before the closing page ((14))')
L.append('  b866: %.2f h less %d s = %.2f ; THE PRICE %.2f h' % (LIKE['close866']['h'], ROOT_WAIT_866, h('close866', ROOT_WAIT_866), CLOSE))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e): (17)(a) TO (f), THEN (9)`S LEDGER LINE')
L.append('  (3)      SZ  STEP ZERO SPENT %.2f h to this table ; THE REST OF STEP ZERO %.2f h (the seat`s estimate)' % (SPENT, EST['rest_sz']))
L.append('  (17)(a)  C1  THE REGISTRATION, [P] WHOLE WITH PART 3 AND THE SEAT`S ROW, ITS GATE, PUSHED AND READ BACK | %.2f h (the seat`s estimate)' % EST['registration'])
L.append('  (17)(b)  C2  THE ROUTINE READ WHOLE AND COMMITTED UNCHANGED | %.2f h ((3): the half hour)' % EST['routine'])
L.append('  (17)(b)  C2  THE FIELDS TOOL WRITTEN, THE TWO SEARCHED BY THEIR SYNTAX TREES, COMMITTED AND RUN DRY | %.2f h (the seat`s estimate)' % EST['fields_tool'])
L.append('  (17)(c)  C2  THE CONTROLS K-1 TO K-6, the bank %.2f | %.2f h (the seat`s estimate)' % (EST['banks'], EST['controls'] + EST['banks']))
L.append('  (17)(d)  C2  THE CONTROL OF THE FORECAST AT THE %d FIELDS, the bank %.2f | %.2f h ; BEGUN, AS PRICED, AT HOUR %.2f' % (N_WHOLE, EST['banks'], FORECAST, CONTROL_AT))
L.append('  (17)(e)  C3  THE FOUR SETS, %d FIELDS, the bank %.2f | %.2f h ; BEGUN, AS PRICED, AT HOUR %.2f' % (N_TEST, EST['banks'], FOUR, FOUR_AT))
L.append('  (17)(f)  C3  THE SCORE BY [P](11)`S SENTENCES | %.2f h (the seat`s estimate)' % EST['score'])
L.append('  (9)      C4  [L1] TO OPEN_TRAILS, read back at the papers` remote | %.2f h (b866 %.2f, taken at 0.10 at the least)' % (LEDGER, LIKE['ledger866']['h']))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R478)(3)(a), (b), (c)): 3 hours of the clock from the opening row, the root`s wait apart, printed with its length, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 3 hours end at %s with no pause and the wait apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + the registration %.2f + the routine %.2f + the fields tool %.2f + the controls %.2f + the control of the forecast %.2f + the four sets %.2f + the score %.2f + [L1] %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    SZ, EST['registration'], EST['routine'], EST['fields_tool'], EST['controls'] + EST['banks'], FORECAST, FOUR, EST['score'], LEDGER, CLOSE, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 4 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, to %s' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and the wait apart; a pause or a wait moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE SHARES ((3)(c)): STEP ZERO WHOLE BEFORE COMPONENT 1 ; (17)(a) AT ONCE AFTER IT, PUSHED BEFORE A DATUM OF THE FOUR SETS ; THE CONTROL OF THE FORECAST BEGUN BY HOUR %.2f, %s ; THE FOUR SETS BEGUN BY HOUR %.2f, %s '
         '(the ruling`s hours 1.5 and 2 or the close`s hour %.2f, whichever is sooner) ; A RUN NOT ENDED BY THE CLOSE`S HOUR is paused with its unit files banked, the five printed NOT SCORED, THE RUN NOT ENDED ((3)(c))' % (
             CONTROL_BEGIN, at(CONTROL_BEGIN), FOUR_BEGIN, at(FOUR_BEGIN), BEGIN_CLOSE))
L.append('    THE PRICE`S OWN HOUR FOR THE CONTROL OF THE FORECAST: %.2f, %s -- %s' % (CONTROL_AT, at(CONTROL_AT), 'BEFORE THE RULING`S HOUR' if CONTROL_AT <= CONTROL_BEGIN else 'AFTER THE RULING`S HOUR'))
L.append('    THE PRICE`S OWN HOUR FOR THE FOUR SETS: %.2f, %s -- %s' % (FOUR_AT, at(FOUR_AT), 'BEFORE THE RULING`S HOUR' if FOUR_AT <= FOUR_BEGIN else 'AFTER THE RULING`S HOUR'))
L.append('')
L.append('## THE TOOLCHAIN ((15)): no module built, no toolchain called, no Lean file in a commit ; THE DISPATCH CAP 0')
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (b866`s, the wait apart), BEGUN BY HOUR %.2f ; '
         'THE CONTROL OF THE FORECAST BEGUN BY HOUR %.2f (PRICED AT %.2f) ; THE FOUR SETS BEGUN BY HOUR %.2f (PRICED AT %.2f) ; THE SUM %.2f h AGAINST 3 h ; THE CEILING %.2f h ; THE WAIT APART ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (
             SPENT, CLOSE, BEGIN_CLOSE, CONTROL_BEGIN, CONTROL_AT, FOUR_BEGIN, FOUR_AT, LO, CEIL_TAKEN))
TXT = NL.join(L) + NL
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_max_h=CEIL_MAX, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED,
         like={k: dict((a, b) for a, b in v.items() if a != 'hx') for k, v in LIKE.items()},
         close_record=dict(price=CLOSE, root_wait_866_s=ROOT_WAIT_866), begin_close_h=BEGIN_CLOSE,
         control_begin_h=CONTROL_BEGIN, control_priced_h=CONTROL_AT, four_begin_h=FOUR_BEGIN, four_priced_h=FOUR_AT,
         unit=dict(field_s=FIELD_S, test=N_TEST, whole=N_WHOLE), estimates=EST,
         forecast_h=FORECAST, four_h=FOUR, ledger_h=LEDGER, step_zero_whole_h=SZ, waits_apart=['root'], sum_h=LO, dispatch_cap=0)
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
print(TXT)
if sys.argv[1:] == ['write']:
    for name, body in (('b868_price.txt', TXT), ('b868_price.json', json.dumps(J, indent=1, ensure_ascii=False) + NL)):
        p = os.path.join(D, name)
        with io.open(p, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s %d bytes' % (name, len(body.encode('utf-8'))))
elif sys.argv[1:] != ['dry']:
    sys.exit('usage: dry|write')
