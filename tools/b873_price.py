# -*- coding: utf-8 -*-
"""b873 step zero, (R483)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

Carried from tools/b872_price.py (data/b873_carry_price.txt) and WRITTEN AGAIN WHOLE for this act by (R483)(2)(ix) ("the price tool is
priced from the step rows of b872 and, for the run from source, of b870 and b872"): no span of b831's or b832's stands in it. Each part is
priced from a span of b872's step rows (a build in groups, each its kernel commit, its row, its restored dispatch and its read; the route
check and the files differing; the run from source, its prints, its tag, the saves read again and the table; the ledger line; the close),
the run of (5)(c) from b872's and b870's runs from source, the larger governing, each span's commits printed, or by the seat's estimate
where b872 had no such part, each estimate named. THE CLOSE IS PRICED FIRST ((3)(b)). THE WAIT ON THE OPENING RUN FROM SOURCE is SET APART
from the ceiling ((3)(a)): counted from the moment step zero is otherwise whole and the Lean of the four groups stands written on the act's
branch to the moment that run is read; this table prices that run's return from b870's run at main that saved (the row before its send to
its read), prints the wait that return gives, and reads every hour of the act on the clock of the ceiling, the wait apart, so that each hour
of the clock of the wall moves by the wait's own length. The ceiling 9 hours from the opening row; where the sum passes 9 hours, the sum is
the ceiling, to 11 hours and no further, with no miss entered ((3)(b)). The run of (5)(c) is begun by hour 4 or by the table's hour where
that is sooner ((3)(c)). The root's wait is set apart. No module is built and no dispatch is sent by this tool. Writes data/b873_price.txt
and data/b873_price.json, each new.

  python -X utf8 -u tools/b873_price.py dry|write
"""
import datetime as DT
import io
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
NL = '\n'
CEIL = 9.0
CEIL_MAX = 11.0
SOURCE_BY = 4.0
PAUSED = 0.0
OPEN_RUN_SENT = '2027-01-01T00:01:03'   # ### run 53059089822, the opening run from source at main (data/b873_dispatch_rows.json), created at the platform
EST = dict(
    rest_sz=0.60,      # the rest of step zero: the tools set and committed, the route read, the branch cut and the Lean of the four groups written on it
    groups_cd=0.80,    # (4)(c) and (4)(d), while the hour allows; not in the sum where the hour has come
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


OPEN = rows('b873')[0]
assert OPEN['commit'].startswith('8f7805f9'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    grp_a=span('b872', 11, 13),       # b872's group (a): its kernel commit to its dispatch read green, no mend
    grp_b=span('b872', 14, 17),       # b872's group (b): its kernel commit to its dispatch read green, the route check written beside it
    grp_c=span('b872', 18, 23),       # b872's group (c): its kernel commit, a dispatch that broke, the mend and the dispatch read green
    route=span('b872', 23, 25),       # b872's files differing (with its comment mend) to the list banked before the run
    src871=span('b872', 25, 35),      # b872's run from source: the list before its send to its read
    src870=span('b870', 20, 25),      # b870's run from source at main that saved: the list before its send to its read
    tag=span('b872', 35, 37),         # b872's run read, the prints compared, the tag cut with main forward
    again=span('b872', 37, 38),       # b872's list of saves read again and the table drawn
    ledger=span('b872', 38, 40),      # b872's ledger line and its bank
    close_a=span('b872', 40, 41),     # b872's close scans, before its root
    close_b=span('b872', 42, 44),     # b872's root row (its wait apart) to the closing page
)
for k in LIKE:
    assert LIKE[k]['h'] > 0, (k, LIKE[k])


def h(k):
    return LIKE[k]['hx']


GRP_A = round(h('grp_a'), 2)
GRP_B = round(h('grp_b'), 2)
RUN = round(max(h('src871'), h('src870')), 2)
CLOSE = round(h('close_a') + h('close_b'), 2)
SZ = round(max(SPENT, 0.0) + EST['rest_sz'], 2)
ROUTE = round(h('route'), 2)
TAG = round(h('tag'), 2)
AGAIN = round(h('again'), 2)
LEDGER = round(h('ledger'), 2)
OPEN_RETURN = round((t(OPEN_RUN_SENT) - T0).total_seconds() / 3600.0 + h('src870'), 2)   # the wall's hour of the opening run's read, priced
WAIT = round(max(0.0, OPEN_RETURN - SZ), 2)                                             # the wait set apart, priced
SOURCE_AT = round(SZ + GRP_A + GRP_B + ROUTE, 2)
RETURN_AT = round(SOURCE_AT + RUN, 2)
LO = round(RETURN_AT + TAG + AGAIN + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
RETURN_BY = round(BEGIN_CLOSE - (TAG + AGAIN + LEDGER), 2)
SEND_BY = round(min(SOURCE_BY, RETURN_BY - RUN), 2)
CD_ROOM = round(max(0.0, SEND_BY - SOURCE_AT), 2)


def wall(hh):
    return at(hh + WAIT)


L = []
L.append('b873 -- STEP ZERO, (R483)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS AND THE SEAT`S ESTIMATES, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b873_price.py, committed before its run, from the step rows of b872 and, for the run from source, of b870 and b872 ((2)(ix), (3)(a),')
L.append('### (b)); the parts b872 had not by the seat`s estimates, each named; its json data/b873_price.json written by the same run. No dispatch is sent and no module built.')
L.append('### THE CLOCK: every hour below is of the clock of the ceiling, from the opening row, the wait on the opening run and the root`s wait each set apart ((3)(a));')
L.append('### the hour of the wall beside it adds the priced wait, and moves by the wait`s own length when that run is read.')
L.append('')
L.append('## THE SPANS READ')
for k in sorted(LIKE):
    L.append('  %-8s %s' % (k, show(LIKE[k])))
L.append('  the seat`s estimates: %s' % ' ; '.join('%s %.2f h' % kv for kv in sorted(EST.items())))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): b872`s close scans and its root row to its page, the root`s wait apart; the root`s question before the closing page ((14))')
L.append('  b872: %.2f h + %.2f h ; THE PRICE %.2f h' % (LIKE['close_a']['h'], LIKE['close_b']['h'], CLOSE))
L.append('')
L.append('## THE WAIT ON THE OPENING RUN, SET APART ((3)(a)): run 53059089822, created %sZ ; priced to be read at the wall`s hour %.2f, %s (b870`s run at main that saved, %.2f h)' % (
    OPEN_RUN_SENT, OPEN_RETURN, at(OPEN_RETURN), LIKE['src870']['h']))
L.append('  step zero otherwise whole with the Lean written on the branch, priced at hour %.2f, %s ; THE WAIT PRICED %.2f h (its length read when the run is read)' % (SZ, at(SZ), WAIT))
L.append('')
L.append('## THE PARTS, IN THE ORDER OF (3)(c) AND (5)')
L.append('  (3)        STEP ZERO SPENT %.2f h to this table ; THE REST OF STEP ZERO %.2f h (the seat`s estimate) | %.2f h' % (SPENT, EST['rest_sz'], SZ))
L.append('  (4)(a)     GROUP (a): ITS COMMIT, ROW, RESTORED DISPATCH AND READ | %.2f h (b872`s group (a))' % GRP_A)
L.append('  (4)(b)     GROUP (b): THE SAME | %.2f h (b872`s group (b))' % GRP_B)
L.append('  (5)(a)(b)  THE ROUTE CHECK AND THE FILES DIFFERING | %.2f h (b872`s)' % ROUTE)
L.append('  (5)(c)(d)  THE RUN FROM SOURCE, ITS ROW, SEND, WAIT AND READ | %.2f h (b872 %.2f ; b870 %.2f ; the larger)' % (RUN, LIKE['src871']['h'], LIKE['src870']['h']))
L.append('  (5)(e)(f)  THE PRINTS, THE COMPARISON, THE TAG AND MAIN FORWARD | %.2f h (b872`s)' % TAG)
L.append('  (6)(b)(17) THE LIST OF SAVES READ AGAIN AND THE TABLE | %.2f h (b872`s)' % AGAIN)
L.append('  (9)        [L1] TO OPEN_TRAILS, read back at the papers` remote | %.2f h (b872`s)' % LEDGER)
L.append('  (14)(2)    THE CLOSE | %.2f h' % CLOSE)
L.append('  (4)(c)(d)  THE GROUPS THAT RIDE, while the hour allows, NOT IN THE SUM: %.2f h (the seat`s estimate; b872`s group (c) with its mend took %.2f h) ; THE ROOM FOR THEM BEFORE THE RUN`S SEND %.2f h' % (
    EST['groups_cd'], LIKE['grp_c']['h'], CD_ROOM))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R483)(3)(a), (b), (c)): 9 hours of the clock from the opening row, the two waits apart, a pause at the author`s word outside it')
L.append('  the opening row %s at %sZ ; the 9 hours end at %s with no pause and both waits apart (the wall`s hour with the priced wait: %s) ; THE HOURS PAUSED TO THIS TABLE %.2f' % (
    OPEN['commit'][:8], T0.isoformat(), at(CEIL), wall(CEIL), PAUSED))
L.append('  THE SUM: %.2f h, %s' % (LO, 'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 11 HOURS ((3)(b)), NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL)))
L.append('  THE CEILING TAKEN: %.2f h, to %s of the clock, %s of the wall with the priced wait' % (CEIL_TAKEN, at(CEIL_TAKEN), wall(CEIL_TAKEN)))
L.append('    THE RUN OF (5)(c): priced to be sent at hour %.2f ; TO BE SENT BY HOUR %.2f (hour 4, or the table`s hour where sooner, (3)(c)), the wall`s %s with the priced wait -- %s' % (
    SOURCE_AT, SEND_BY, wall(SEND_BY), 'INSIDE' if SOURCE_AT <= SEND_BY else 'PAST IT: THE TARGET ALONE GOES ON, AND THE SEAT SAYS SO'))
L.append('    ITS RETURN: priced at hour %.2f ; THE HOUR BY WHICH IT MUST RETURN for (5)(e) to (17) to be made at this act: hour %.2f, the wall`s %s' % (
    RETURN_AT, RETURN_BY, wall(RETURN_BY)))
L.append('    THE HOUR THE CLOSE MUST BEGIN: hour %.2f, the wall`s %s (a pause or a wait moves it by its own length)' % (BEGIN_CLOSE, wall(BEGIN_CLOSE)))
L.append('')
L.append('### ### **THE PRICE: STEP ZERO SPENT %.2f h ; THE OPENING RUN`S WAIT PRICED %.2f h, APART ; THE CLOSE %.2f h, BEGUN BY HOUR %.2f ; THE RUN %.2f h, SENT BY HOUR %.2f '
         '(PRICED AT %.2f), BACK BY HOUR %.2f ; THE SUM %.2f h AGAINST 9 h ; THE CEILING %.2f h ; THE ROOT`S WAIT APART ; PAUSED 0.00 h ; THE DISPATCH CAP 14, GROUPS 12**' % (
             SPENT, WAIT, CLOSE, BEGIN_CLOSE, RUN, SEND_BY, SOURCE_AT, RETURN_BY, LO, CEIL_TAKEN))
L.append('')
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_max_h=CEIL_MAX, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED,
         parts=dict(sz=SZ, grp_a=GRP_A, grp_b=GRP_B, route=ROUTE, run=RUN, tag=TAG, again=AGAIN, ledger=LEDGER, close=CLOSE),
         open_return_h=OPEN_RETURN, wait_priced_h=WAIT,
         sum_h=LO, source_at_h=SOURCE_AT, send_by_h=SEND_BY, return_at_h=RETURN_AT, return_by_h=RETURN_BY, begin_close_h=BEGIN_CLOSE,
         begin_close_at_clock=at(BEGIN_CLOSE), send_by_at_clock=at(SEND_BY), return_by_at_clock=at(RETURN_BY), cd_room_h=CD_ROOM, spans=LIKE, est=EST,
         at=NOW.isoformat() + 'Z')
text = NL.join(L)
print(text)
if sys.argv[1:] == ['write']:
    with open(os.path.join(D, 'b873_price.txt'), 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(text)
    with open(os.path.join(D, 'b873_price.json'), 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(json.dumps(J, indent=1, sort_keys=True) + NL)
    print('WRITTEN data/b873_price.txt and data/b873_price.json')
elif sys.argv[1:] != ['dry']:
    sys.exit(__doc__)
