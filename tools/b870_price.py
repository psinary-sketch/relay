# -*- coding: utf-8 -*-
"""b870 step zero, (R480)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

Carried from tools/b869_price.py (data/b870_carry_price.txt) and WRITTEN AGAIN WHOLE for this act by (R480)(2)(ir) ("the price tool is
priced from the step rows of b832 and of b810"): no line of a papers act's table stands in it. Each part is priced from a span of b832's or
b810's step rows (data/b832_steps.json, data/b810_steps.json), each span's commits checked, or by the seat's estimate where neither act had
the part, each estimate named. THE CLOSE IS PRICED FIRST ((3)(b)): the larger of b832's close (its close tool's carry to the step row of
its page) and b810's ledger-and-close spans. THE RUN FROM SOURCE of (5)(b) is priced from b832's run 50266615026 (198.2 minutes of run,
data/b832_closing.txt :13) and from b832's own span from the row before its send to its read; the table prints the hour by which it must
be begun ((3)(c): by hour 3) and the hour by which it must return for (5)(c) to (5)(e) to be made at this act. The ceiling 8 hours from the
opening row; where the sum passes 8 hours, the sum is the ceiling, to 10 hours and no further, with no miss entered ((3)(b)). The root's
wait is set apart; no pause stands at this table. No module is built and no dispatch is sent by this tool. Writes data/b870_price.txt and
data/b870_price.json, each new.

  python -X utf8 -u tools/b870_price.py dry|write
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
SOURCE_BY = 3.0
PAUSED = 0.0
RUN_MIN_832 = 198.2   # ### b832's run from source 50266615026, its run's minutes (data/b832_closing.txt :13; (R480)(3)(a))
EST = dict(
    rest_sz=0.40,     # the saves tool and its bank, the reads of (3)(g), the list after the lock, the events and defects banks, the push of step zero
    trial_src=0.45,   # (4)(e): the trial from source on a small target, its row, send, wait and read (the Mathlib cache and a handful of modules)
    trial_rst=0.25,   # (4)(e): the trial restored, its row, send, wait and read
    saves_again=0.10,  # (6): the list read again and appended
)
CLOSE_810_PRICED = 0.60   # ### b810's close as its price table priced it (data/b810_steps.json row 5: "the close 0.60 h")


def rows(act):
    return json.load(io.open(os.path.join(D, '%s_steps.json' % act), encoding='utf-8'))['rows']


def t(s):
    return DT.datetime.strptime(s[:19], '%Y-%m-%dT%H:%M:%S')


def span(act, a, b, apart=0):
    r = rows(act)
    x, y = r[a - 1], r[b - 1]
    h = ((t(y['at']) - t(x['at'])).total_seconds() - apart) / 3600.0
    return dict(act=act, a=a, b=b, at_a=x['at'][11:19], at_b=y['at'][11:19], ca=x['commit'][:8], cb=y['commit'][:8], h=round(h, 2), hx=h, apart=apart)


def show(s):
    return '%s rows %d to %d, %s to %s, %.2f h (%s to %s)%s' % (s['act'], s['a'], s['b'], s['at_a'], s['at_b'], s['h'], s['ca'], s['cb'],
                                                              (' ; %d s set apart' % s['apart']) if s['apart'] else '')


def at(h):
    return (T0 + DT.timedelta(hours=h)).isoformat() + 'Z'


OPEN = rows('b870')[0]
assert OPEN['commit'].startswith('31e9c3f0'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    edit810=span('b810', 15, 16),      # b810's workflow edited by (4)(c) on its branch, to its row before the dispatch
    move810=span('b810', 39, 41),      # b810's files differing before the merge, the merge of the one file and main read back, no tag
    rst810=span('b810', 36, 38),       # b810's restored control: its row, its send and its read
    cmp810=span('b810', 38, 39),       # b810's comparison of two prints
    src832=span('b832', 7, 19),        # b832's run from source: the row before its send to its read (the other parts run beside it)
    ledger832=span('b832', 22, 23),    # b832's ledger line and its bank
    close832=span('b832', 24, 27),     # b832's close: its close tool's carry to the step row of its page
    ledger810=span('b810', 42, 44),    # b810's ledger lines, their bank and the papers pushed and read back
)
CHK = (('edit810', None, None), ('src832', None, None))
for k, _a, _b in CHK:
    assert LIKE[k]['h'] > 0, (k, LIKE[k])


def h(k):
    return LIKE[k]['hx']


RUN = round(max(RUN_MIN_832 / 60.0, h('src832')), 2)
CLOSE = round(max(h('close832'), CLOSE_810_PRICED), 2)
SZ = round(max(SPENT, 0.0) + EST['rest_sz'], 2)
EDIT = round(h('edit810'), 2)
TRIAL = round(EST['trial_src'] + EST['trial_rst'], 2)
MOVE = round(h('move810'), 2)
CMP = round(h('cmp810'), 2)
RST = round(h('rst810'), 2)
AGAIN = EST['saves_again']
LEDGER = round(max(h('ledger832'), h('ledger810')), 2)
SOURCE_AT = round(SZ + EDIT + TRIAL + MOVE, 2)
RETURN_AT = round(SOURCE_AT + RUN, 2)
LO = round(RETURN_AT + CMP + RST + AGAIN + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
RETURN_BY = round(BEGIN_CLOSE - (CMP + RST + AGAIN + LEDGER), 2)

L = []
L.append('b870 -- STEP ZERO, (R480)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS AND THE SEAT`S ESTIMATES, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b870_price.py, committed before its run, from the step rows of b832 and of b810 ((2)(ir), (3)(a), (b)); the parts neither act had by the')
L.append('### seat`s estimates, each named; its json data/b870_price.json written by the same run. No dispatch is sent and no module built by this tool.')
L.append('')
L.append('## THE SPANS READ')
for k in sorted(LIKE):
    L.append('  %-10s %s' % (k, show(LIKE[k])))
L.append('  the seat`s estimates: %s' % ' ; '.join('%s %.2f h' % kv for kv in sorted(EST.items())))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): the larger of b832`s close and b810`s priced close; the root`s question before the closing page ((14)), its wait apart')
L.append('  b832 banked: %.2f h ; b810 priced: %.2f h ; THE PRICE %.2f h' % (LIKE['close832']['h'], CLOSE_810_PRICED, CLOSE))
L.append('')
L.append('## THE PARTS, IN THE ORDER OF (3)(c)')
L.append('  (3)        SZ  STEP ZERO SPENT %.2f h to this table ; THE REST OF STEP ZERO %.2f h (the seat`s estimate) | %.2f h' % (SPENT, EST['rest_sz'], SZ))
L.append('  (4)(b)-(d) C1  THE EDIT STATED, THE BRANCH, THE ONE COMMIT, THE DIFFERENCE WHOLE | %.2f h (b810 %.2f)' % (EDIT, LIKE['edit810']['h']))
L.append('  (4)(e)     C1  THE TRIAL, FROM SOURCE AND RESTORED, ON A SMALL TARGET | %.2f h (the seat`s estimates %.2f and %.2f)' % (TRIAL, EST['trial_src'], EST['trial_rst']))
L.append('  (4)(g)     C2  THE MOVE OF MAIN BY THE ONE FILE, THE FILES DIFFERING FIRST, NO TAG | %.2f h (b810 %.2f)' % (MOVE, LIKE['move810']['h']))
L.append('  (5)(b)     C2  THE RUN FROM SOURCE AT MAIN THAT SAVES, IN THE BACKGROUND | %.2f h (b832`s run %.1f min ; b832`s span %.2f h ; the larger)' % (RUN, RUN_MIN_832, LIKE['src832']['h']))
L.append('  (5)(c)(d)  C3  ITS READ AND THE COMPARISON OF THE PRINTS | %.2f h (b810 %.2f)' % (CMP, LIKE['cmp810']['h']))
L.append('  (5)(e)     C3  THE RESTORED RUN, ITS ROW, SEND AND READ | %.2f h (b810 %.2f)' % (RST, LIKE['rst810']['h']))
L.append('  (6)        C3  THE LIST OF SAVES READ AGAIN | %.2f h (the seat`s estimate)' % AGAIN)
L.append('  (9)        C4  [L1] TO OPEN_TRAILS, read back at the papers` remote | %.2f h (the larger of b832 %.2f and b810 %.2f)' % (LEDGER, LIKE['ledger832']['h'], LIKE['ledger810']['h']))
L.append('  (10)(14)   C4  THE CLOSE | %.2f h' % CLOSE)
L.append('')
L.append('## THE CEILING AND THE HOURS ((R480)(3)(a), (b), (c)): 8 hours of the clock from the opening row, the root`s wait apart, a pause at the author`s word outside it')
L.append('  the opening row %s at %sZ ; the 8 hours end at %s with no pause and the wait apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (OPEN['commit'][:8], T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: %.2f h, %s' % (LO, 'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 10 HOURS ((3)(b)), NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL)))
L.append('  THE CEILING TAKEN: %.2f h, to %s' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE RUN FROM SOURCE OF (5)(b): priced to begin at hour %.2f, %s ; TO BE BEGUN BY HOUR %.2f, %s ((3)(c)) -- %s' % (
    SOURCE_AT, at(SOURCE_AT), SOURCE_BY, at(SOURCE_BY), 'INSIDE' if SOURCE_AT <= SOURCE_BY else 'PAST IT: THE SEAT SENDS IT AHEAD OF WHAT IT DOES NOT NEED AND SAYS SO'))
L.append('    ITS RETURN: priced at hour %.2f, %s ; THE HOUR BY WHICH IT MUST RETURN for (5)(c) to (5)(e) to be made at this act: hour %.2f, %s' % (
    RETURN_AT, at(RETURN_AT), RETURN_BY, at(RETURN_BY)))
L.append('    THE HOUR THE CLOSE MUST BEGIN: hour %.2f, %s (with no pause and the wait apart; a pause or the wait moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('')
L.append('### ### **THE PRICE: STEP ZERO SPENT %.2f h ; THE CLOSE %.2f h, BEGUN BY HOUR %.2f ; THE RUN FROM SOURCE %.2f h, BEGUN BY HOUR %.2f (PRICED AT %.2f), BACK BY HOUR %.2f ; '
         'THE SUM %.2f h AGAINST 8 h ; THE CEILING %.2f h ; THE ROOT`S WAIT APART ; PAUSED 0.00 h ; THE DISPATCH CAP 6**' % (
             SPENT, CLOSE, BEGIN_CLOSE, RUN, SOURCE_BY, SOURCE_AT, RETURN_BY, LO, CEIL_TAKEN))
L.append('')
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_max_h=CEIL_MAX, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED,
         parts=dict(sz=SZ, edit=EDIT, trial=TRIAL, move=MOVE, run=RUN, cmp=CMP, rst=RST, again=AGAIN, ledger=LEDGER, close=CLOSE),
         sum_h=LO, source_at_h=SOURCE_AT, source_by_h=SOURCE_BY, return_at_h=RETURN_AT, return_by_h=RETURN_BY, begin_close_h=BEGIN_CLOSE,
         begin_close_at=at(BEGIN_CLOSE), source_by_at=at(SOURCE_BY), return_by_at=at(RETURN_BY), spans=LIKE, est=EST, at=NOW.isoformat() + 'Z')
text = NL.join(L)
print(text)
if sys.argv[1:] == ['write']:
    with open(os.path.join(D, 'b870_price.txt'), 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(text)
    with open(os.path.join(D, 'b870_price.json'), 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(json.dumps(J, indent=1, sort_keys=True) + NL)
    print('WRITTEN data/b870_price.txt and data/b870_price.json')
elif sys.argv[1:] != ['dry']:
    sys.exit(__doc__)
