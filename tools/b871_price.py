# -*- coding: utf-8 -*-
"""b871 step zero, (R481)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

Carried from tools/b870_price.py (data/b871_carry_price.txt) and WRITTEN AGAIN WHOLE for this act by (R481)(2)(iu) ("the price tool is
priced from the step rows of b831, of b832 and of b870"): no span of b810's stands in it. Each part is priced from a span of the step rows
of b831 (a build in groups, each group its kernel commit, its row, its dispatch and its read), of b832 (a run from source, its read and the
tag cut on it) or of b870 (a run from source at the act's own runner and its close), each span's commits printed, or by the seat's estimate
where none of the three had the part, each estimate named. THE CLOSE IS PRICED FIRST ((3)(b)): the larger of b832's close and b870's.
THE RUN OF (5)(c) is priced from b870's run from source, its row before the send to its read, and from b832's; the larger governs. The
ceiling 9 hours from the opening row; where the sum passes 9 hours, the sum is the ceiling, to 11 hours and no further, with no miss entered
((3)(b)). The run of (5)(c) is begun by hour 4 or by the table's hour where that is sooner ((3)(c)). The root's wait is set apart. No
module is built and no dispatch is sent by this tool. Writes data/b871_price.txt and data/b871_price.json, each new.

  python -X utf8 -u tools/b871_price.py dry|write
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
EST = dict(
    rest_sz=0.35,      # the rest of step zero: the statements, route check, close, ledger and table tools set and run dry, the list after the lock, the scans, the push
    route_mend=0.35,   # (5)(a), (4)(h), (5)(b): the route check banked, the five lines read and mended with their control, the files differing
    groups_cde=1.20,   # (4)(c) to (4)(e), while the hour allows; not in the sum where the hour has come
    saves_again=0.10,  # (6)(b): the list read again and appended
    table=0.20,        # (17): the table drawn again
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


OPEN = rows('b871')[0]
assert OPEN['commit'].startswith('393f1037'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    grp831a=span('b831', 10, 12),     # b831's group (a): its kernel commit to its dispatch read green, no mend
    grp831b=span('b831', 13, 20),     # b831's group (b): its kernel commit, a dispatch that broke, the mend and the dispatch read green
    route831=span('b831', 34, 34),    # b831's route check (one row; its time is in the seat's estimate route_mend)
    src870=span('b870', 21, 25),      # b870's run from source: dispatch 3 sent to its read
    src832=span('b832', 7, 19),       # b832's run from source: the row before its send to its read
    tag832=span('b832', 19, 21),      # b832's run read, the tag cut with main forward, the bank of statements with the tag
    ledger832=span('b832', 22, 23),   # b832's ledger line and its bank
    ledger870=span('b870', 29, 30),   # b870's ledger line and its banks
    close832=span('b832', 24, 27),    # b832's close: its close tool's carry to the step row of its page
    close870a=span('b870', 31, 32),   # b870's close scans to the defects bank, before its root
    close870b=span('b870', 33, 35),   # b870's root row (its wait apart) to the closing page
)
for k in ('grp831a', 'grp831b', 'src870', 'src832', 'close832'):
    assert LIKE[k]['h'] > 0, (k, LIKE[k])


def h(k):
    return LIKE[k]['hx']


GRP_A = round(h('grp831a'), 2)
GRP_B = round(h('grp831b'), 2)
RUN = round(max(h('src870'), h('src832')), 2)
CLOSE = round(max(h('close832'), h('close870a') + h('close870b')), 2)
SZ = round(max(SPENT, 0.0) + EST['rest_sz'], 2)
ROUTE = EST['route_mend']
TAG = round(h('tag832'), 2)
AGAIN = EST['saves_again']
TABLE = EST['table']
LEDGER = round(max(h('ledger832'), h('ledger870')), 2)
SOURCE_AT = round(SZ + GRP_A + GRP_B + ROUTE, 2)
RETURN_AT = round(SOURCE_AT + RUN, 2)
LO = round(RETURN_AT + TAG + AGAIN + TABLE + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
RETURN_BY = round(BEGIN_CLOSE - (TAG + AGAIN + TABLE + LEDGER), 2)
SEND_BY = round(min(SOURCE_BY, RETURN_BY - RUN), 2)
CDE_ROOM = round(max(0.0, SEND_BY - SOURCE_AT), 2)

L = []
L.append('b871 -- STEP ZERO, (R481)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS AND THE SEAT`S ESTIMATES, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b871_price.py, committed before its run, from the step rows of b831, b832 and b870 ((2)(iu), (3)(a), (b)); the parts none of them had by the')
L.append('### seat`s estimates, each named; its json data/b871_price.json written by the same run. No dispatch is sent and no module built by this tool.')
L.append('')
L.append('## THE SPANS READ')
for k in sorted(LIKE):
    L.append('  %-10s %s' % (k, show(LIKE[k])))
L.append('  the seat`s estimates: %s' % ' ; '.join('%s %.2f h' % kv for kv in sorted(EST.items())))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): the larger of b832`s close and b870`s (its scans and its page, its root`s wait apart); the root`s question before the closing page ((14))')
L.append('  b832: %.2f h ; b870: %.2f h + %.2f h ; THE PRICE %.2f h' % (LIKE['close832']['h'], LIKE['close870a']['h'], LIKE['close870b']['h'], CLOSE))
L.append('')
L.append('## THE PARTS, IN THE ORDER OF (3)(c) AND (5)')
L.append('  (3)        STEP ZERO SPENT %.2f h to this table ; THE REST OF STEP ZERO %.2f h (the seat`s estimate) | %.2f h' % (SPENT, EST['rest_sz'], SZ))
L.append('  (4)(a)     GROUP (a): ITS COMMIT, ROW, RESTORED DISPATCH AND READ | %.2f h (b831`s group (a))' % GRP_A)
L.append('  (4)(b)     GROUP (b): THE SAME, WITH ONE MEND | %.2f h (b831`s group (b), one dispatch broken and mended)' % GRP_B)
L.append('  (5)(a)(b)  THE ROUTE CHECK, THE COMMENT MEND OF (4)(h) WITH ITS CONTROL, THE FILES DIFFERING | %.2f h (the seat`s estimate)' % ROUTE)
L.append('  (5)(c)(d)  THE RUN FROM SOURCE, ITS ROW, SEND, WAIT AND READ | %.2f h (b870 %.2f ; b832 %.2f ; the larger)' % (RUN, LIKE['src870']['h'], LIKE['src832']['h']))
L.append('  (5)(e)(f)  THE PRINTS, THE COMPARISON, THE TAG AND MAIN FORWARD | %.2f h (b832`s read to its bank with the tag)' % TAG)
L.append('  (6)(b)     THE LIST OF SAVES READ AGAIN | %.2f h (the seat`s estimate)' % AGAIN)
L.append('  (17)       THE TABLE | %.2f h (the seat`s estimate)' % TABLE)
L.append('  (9)        [L1] TO OPEN_TRAILS, read back at the papers` remote | %.2f h (the larger of b832 %.2f and b870 %.2f)' % (LEDGER, LIKE['ledger832']['h'], LIKE['ledger870']['h']))
L.append('  (14)(2)    THE CLOSE | %.2f h' % CLOSE)
L.append('  (4)(c)-(e) THE GROUPS THAT RIDE, while the hour allows, NOT IN THE SUM: %.2f h (the seat`s estimate) ; THE ROOM FOR THEM BEFORE THE RUN`S SEND %.2f h' % (EST['groups_cde'], CDE_ROOM))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R481)(3)(a), (b), (c)): 9 hours of the clock from the opening row, the root`s wait apart, a pause at the author`s word outside it')
L.append('  the opening row %s at %sZ ; the 9 hours end at %s with no pause and the wait apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (OPEN['commit'][:8], T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: %.2f h, %s' % (LO, 'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 11 HOURS ((3)(b)), NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL)))
L.append('  THE CEILING TAKEN: %.2f h, to %s' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE RUN OF (5)(c): priced to be sent at hour %.2f, %s ; TO BE SENT BY HOUR %.2f, %s (hour 4, or the table`s hour where sooner, (3)(c)) -- %s' % (
    SOURCE_AT, at(SOURCE_AT), SEND_BY, at(SEND_BY), 'INSIDE' if SOURCE_AT <= SEND_BY else 'PAST IT: THE TARGET ALONE GOES ON, AND THE SEAT SAYS SO'))
L.append('    ITS RETURN: priced at hour %.2f, %s ; THE HOUR BY WHICH IT MUST RETURN for (5)(e) to (17) to be made at this act: hour %.2f, %s' % (
    RETURN_AT, at(RETURN_AT), RETURN_BY, at(RETURN_BY)))
L.append('    THE HOUR THE CLOSE MUST BEGIN: hour %.2f, %s (with no pause and the wait apart; a pause or the wait moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('')
L.append('### ### **THE PRICE: STEP ZERO SPENT %.2f h ; THE CLOSE %.2f h, BEGUN BY HOUR %.2f ; THE RUN %.2f h, SENT BY HOUR %.2f (PRICED AT %.2f), BACK BY HOUR %.2f ; '
         'THE SUM %.2f h AGAINST 9 h ; THE CEILING %.2f h ; THE ROOT`S WAIT APART ; PAUSED 0.00 h ; THE DISPATCH CAP 14, GROUPS 12**' % (
             SPENT, CLOSE, BEGIN_CLOSE, RUN, SEND_BY, SOURCE_AT, RETURN_BY, LO, CEIL_TAKEN))
L.append('')
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_max_h=CEIL_MAX, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED,
         parts=dict(sz=SZ, grp_a=GRP_A, grp_b=GRP_B, route=ROUTE, run=RUN, tag=TAG, again=AGAIN, table=TABLE, ledger=LEDGER, close=CLOSE),
         sum_h=LO, source_at_h=SOURCE_AT, send_by_h=SEND_BY, return_at_h=RETURN_AT, return_by_h=RETURN_BY, begin_close_h=BEGIN_CLOSE,
         begin_close_at=at(BEGIN_CLOSE), send_by_at=at(SEND_BY), return_by_at=at(RETURN_BY), cde_room_h=CDE_ROOM, spans=LIKE, est=EST, at=NOW.isoformat() + 'Z')
text = NL.join(L)
print(text)
if sys.argv[1:] == ['write']:
    with open(os.path.join(D, 'b871_price.txt'), 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(text)
    with open(os.path.join(D, 'b871_price.json'), 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(json.dumps(J, indent=1, sort_keys=True) + NL)
    print('WRITTEN data/b871_price.txt and data/b871_price.json')
elif sys.argv[1:] != ['dry']:
    sys.exit(__doc__)
