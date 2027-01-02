# -*- coding: utf-8 -*-
"""b874 step zero, (R484)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

Carried from tools/b873_price.py (data/b874_carry_price.txt) and WRITTEN AGAIN WHOLE for this act by (R484)(2)(jd) ("the price tool is
priced from the step rows of b873 and, for the run from source, of b871 and b873"): the carried table's spans named b872's rows under
b873's names, and none of them stands here. Each part is priced from a span of b873's step rows (a group with its kernel commit, its row,
its restored dispatch and its read; the route check and the files differing; the prints, the tag and the saves read again; the ledger line;
the close), the third group of the target from b871's group (c), which read red once and was mended, the run of (5)(c) from b873's and
b871's runs from source, the larger governing; each span's commits printed; the parts the rows hold not by the seat's estimates, each
named. THE CLOSE IS PRICED FIRST ((3)(b)). NO OPENING RUN IS SENT AT THIS ACT (data/b874_saves.txt: the save under main at 48e0b264
FOUND), so no wait on it is set apart; the root's wait alone is set apart. The ceiling 10 hours from the opening row; where the sum passes
10 hours, the sum is the ceiling, to 12 hours and no further, with no miss entered ((3)(b)). The run of (5)(c) is begun by hour 5 or by the
table's hour where that is sooner ((3)(c)). No module is built and no dispatch is sent by this tool. Writes data/b874_price.txt and
data/b874_price.json, each new.

  python -X utf8 -u tools/b874_price.py dry|write
"""
import datetime as DT
import io
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
NL = '\n'
CEIL = 10.0
CEIL_MAX = 12.0
SOURCE_BY = 5.0
PAUSED = 0.0
EST = dict(
    rest_sz=1.50,      # the rest of step zero: the route read, the list of new files, the kernel route's commit, the branch cut and the Lean of groups (a) to (c) written on it
    groups_def=2.50,   # (4)(d), (4)(e) and (4)(f), while the hour allows; not in the sum
    root_put=0.15,     # the pre-root banks, the root's question composed and put, its wait apart
)


def rows(act):
    return json.load(io.open(os.path.join(D, '%s_steps.json' % act), encoding='utf-8'))['rows']


def t(s):
    return DT.datetime.strptime(s[:19], '%Y-%m-%dT%H:%M:%S')


def span(act, a, b, first, last):
    r = rows(act)
    x, y = r[a - 1], r[b - 1]
    assert x['commit'].startswith(first) and y['commit'].startswith(last), (act, a, b, x['commit'][:8], y['commit'][:8])
    h = (t(y['at']) - t(x['at'])).total_seconds() / 3600.0
    return dict(act=act, a=a, b=b, at_a=x['at'][11:19], at_b=y['at'][11:19], ca=x['commit'][:8], cb=y['commit'][:8], h=round(h, 2), hx=h)


def show(s):
    return '%s rows %d to %d, %s to %s, %.2f h (%s to %s)' % (s['act'], s['a'], s['b'], s['at_a'], s['at_b'], s['h'], s['ca'], s['cb'])


def at(h):
    return (T0 + DT.timedelta(hours=h)).isoformat() + 'Z'


OPEN = rows('b874')[0]
assert OPEN['commit'].startswith('1327b1a1'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    grp_a=span('b873', 10, 14, '43ed107b', '2b0b7973'),     # b873's group (a): from step zero whole to its kernel commit, its row, its restored dispatch, its read green and its push
    grp_b=span('b873', 14, 17, '2b0b7973', 'f3c1bcd3'),     # b873's group (b): its kernel commit, its row, its restored dispatch and its read green
    grp_c=span('b871', 17, 23, 'd502898e', '61a58b8f'),     # b871's group (c): its commit, its row, its dispatch read red, the mend, the dispatch again and its read green
    route=span('b873', 17, 18, 'f3c1bcd3', 'b85917a3'),     # b873's route check and files differing with the row before the run from source
    src873=span('b873', 18, 27, 'b85917a3', 'c9370dd1'),    # b873's run from source: the row before its send to its read with the prints compared
    src871=span('b871', 25, 35, 'a024f733', '554e3cdc'),    # b871's run from source: the list of files differing before its send to its read
    tag=span('b873', 27, 28, 'c9370dd1', '8101cc7f'),       # b873's tag cut with main forward, the saves read again and the table drawn
    ledger=span('b873', 28, 30, '8101cc7f', '28eaf6a5'),    # b873's ledger lines, their banks, the papers pushed and the close scans
    close=span('b873', 31, 32, 'b2266de2', '68a5c4b9'),     # b873's root row to its closing page (the root's wait before its root row apart)
)
for k in LIKE:
    assert LIKE[k]['h'] > 0, (k, LIKE[k])


def h(k):
    return LIKE[k]['hx']


GRP_A = round(h('grp_a'), 2)
GRP_B = round(h('grp_b'), 2)
GRP_C = round(h('grp_c'), 2)
RUN = round(max(h('src873'), h('src871')), 2)
CLOSE = round(h('close') + EST['root_put'], 2)
SZ = round(max(SPENT, 0.0) + EST['rest_sz'], 2)
ROUTE = round(h('route'), 2)
TAG = round(h('tag'), 2)
LEDGER = round(h('ledger'), 2)
SOURCE_AT = round(SZ + GRP_A + GRP_B + GRP_C + ROUTE, 2)
RETURN_AT = round(SOURCE_AT + RUN, 2)
LO = round(RETURN_AT + TAG + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
RETURN_BY = round(BEGIN_CLOSE - (TAG + LEDGER), 2)
SEND_BY = round(min(SOURCE_BY, RETURN_BY - RUN), 2)
DEF_ROOM = round(max(0.0, SEND_BY - SOURCE_AT), 2)

L = []
L.append('b874 -- STEP ZERO, (R484)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS AND THE SEAT`S ESTIMATES, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b874_price.py, committed before its run, from the step rows of b873 and, for the run from source, of b871 and b873 ((2)(jd), (3)(a),')
L.append('### (b)); the parts the rows hold not by the seat`s estimates, each named; its json data/b874_price.json written by the same run. No dispatch is sent and no module built.')
L.append('### THE CLOCK: every hour below is of the clock of the ceiling from the opening row, the root`s wait set apart ((3)(a)); no opening run is sent (data/b874_saves.txt),')
L.append('### so no wait on it is set apart, and the clock of the ceiling is the wall`s.')
L.append('')
L.append('## THE SPANS READ')
for k in sorted(LIKE):
    L.append('  %-8s %s' % (k, show(LIKE[k])))
L.append('  the seat`s estimates: %s' % ' ; '.join('%s %.2f h' % kv for kv in sorted(EST.items())))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): b873`s root row to its page, and the pre-root banks with the root`s question composed and put, its wait apart ((14))')
L.append('  b873: %.2f h + the seat`s estimate %.2f h ; THE PRICE %.2f h' % (LIKE['close']['h'], EST['root_put'], CLOSE))
L.append('')
L.append('## THE PARTS, IN THE ORDER OF (3)(c) AND (5)')
L.append('  (3)        STEP ZERO SPENT %.2f h to this table ; THE REST OF STEP ZERO %.2f h (the seat`s estimate, the Lean of three groups written among it) | %.2f h' % (SPENT, EST['rest_sz'], SZ))
L.append('  (4)(a)     GROUP (a): ITS COMMIT, ROW, RESTORED DISPATCH AND READ | %.2f h (b873`s group (a))' % GRP_A)
L.append('  (4)(b)     GROUP (b): THE SAME | %.2f h (b873`s group (b))' % GRP_B)
L.append('  (4)(c)     GROUP (c): THE SAME, WITH ONE MEND | %.2f h (b871`s group (c), red once and mended)' % GRP_C)
L.append('  (5)(a)(b)  THE ROUTE CHECK AND THE FILES DIFFERING | %.2f h (b873`s)' % ROUTE)
L.append('  (5)(c)(d)  THE RUN FROM SOURCE, ITS ROW, SEND, WAIT AND READ | %.2f h (b873 %.2f ; b871 %.2f ; the larger)' % (RUN, LIKE['src873']['h'], LIKE['src871']['h']))
L.append('  (5)(e)(f)(6)(b)(17) THE PRINTS, THE TAG AND MAIN FORWARD, THE SAVES READ AGAIN AND THE TABLE | %.2f h (b873`s)' % TAG)
L.append('  (9)        [L1], read back at the papers` remote, with the close scans | %.2f h (b873`s, which wrote [L2] beside it)' % LEDGER)
L.append('  (14)(2)    THE CLOSE | %.2f h' % CLOSE)
L.append('  (4)(d)(e)(f) THE GROUPS THAT RIDE, while the hour allows, NOT IN THE SUM: %.2f h (the seat`s estimate) ; THE ROOM FOR THEM BEFORE THE RUN`S SEND %.2f h' % (
    EST['groups_def'], DEF_ROOM))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R484)(3)(a), (b), (c)): 10 hours of the clock from the opening row, the root`s wait apart, a pause at the author`s word outside it')
L.append('  the opening row %s at %sZ ; the 10 hours end at %s with no pause and the root`s wait apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (
    OPEN['commit'][:8], T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: %.2f h, %s' % (LO, 'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 12 HOURS ((3)(b)), NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL)))
L.append('  THE CEILING TAKEN: %.2f h, to %s' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE RUN OF (5)(c): priced to be sent at hour %.2f ; TO BE SENT BY HOUR %.2f (hour 5, or the table`s hour where sooner, (3)(c)), %s -- %s' % (
    SOURCE_AT, SEND_BY, at(SEND_BY), 'INSIDE' if SOURCE_AT <= SEND_BY else 'PAST IT: THE TARGET ALONE GOES ON, AND THE SEAT SAYS SO'))
L.append('    ITS RETURN: priced at hour %.2f ; THE HOUR BY WHICH IT MUST RETURN for (5)(e) to (17) to be made at this act: hour %.2f, %s' % (
    RETURN_AT, RETURN_BY, at(RETURN_BY)))
L.append('    THE HOUR THE CLOSE MUST BEGIN: hour %.2f, %s (a pause or the root`s wait moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('')
L.append('### ### **THE PRICE: STEP ZERO SPENT %.2f h ; NO OPENING RUN, NO WAIT APART BUT THE ROOT`S ; THE CLOSE %.2f h, BEGUN BY HOUR %.2f ; THE RUN %.2f h, SENT BY HOUR %.2f '
         '(PRICED AT %.2f), BACK BY HOUR %.2f ; THE SUM %.2f h AGAINST 10 h ; THE CEILING %.2f h ; PAUSED 0.00 h ; THE DISPATCH CAP 18, GROUPS 16**' % (
             SPENT, CLOSE, BEGIN_CLOSE, RUN, SEND_BY, SOURCE_AT, RETURN_BY, LO, CEIL_TAKEN))
L.append('')
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_max_h=CEIL_MAX, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED,
         parts=dict(sz=SZ, grp_a=GRP_A, grp_b=GRP_B, grp_c=GRP_C, route=ROUTE, run=RUN, tag=TAG, ledger=LEDGER, close=CLOSE),
         open_return_h=None, wait_priced_h=0.0,
         sum_h=LO, source_at_h=SOURCE_AT, send_by_h=SEND_BY, return_at_h=RETURN_AT, return_by_h=RETURN_BY, begin_close_h=BEGIN_CLOSE,
         begin_close_at_clock=at(BEGIN_CLOSE), send_by_at_clock=at(SEND_BY), return_by_at_clock=at(RETURN_BY), def_room_h=DEF_ROOM, spans=LIKE, est=EST,
         at=NOW.isoformat() + 'Z')
text = NL.join(L)
print(text)
if sys.argv[1:] == ['write']:
    with open(os.path.join(D, 'b874_price.txt'), 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(text)
    with open(os.path.join(D, 'b874_price.json'), 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(json.dumps(J, indent=1, sort_keys=True) + NL)
    print('WRITTEN data/b874_price.txt and data/b874_price.json')
elif sys.argv[1:] != ['dry']:
    sys.exit(__doc__)
