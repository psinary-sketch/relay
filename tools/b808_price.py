# -*- coding: utf-8 -*-
"""b808 step zero, (R418)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b807_price.py's form ((R418)(2)(bn): b807's tools are this act's), set here to (R418)'s parts. THE RECORD CLOSE and THE DELIVERY IN
THE KERNEL are priced from b807's step rows ((3)(b): "the close and the delivery in the kernel from b807's step rows"), read by their rows'
times and commits, never typed: the close from its close tool committed (0c62668a, row 33) to its closing page (e42af024, row 38), the root's
wait read from data/b807_author_answers.json (the call's ts and result_ts) and set apart as (3)(a) sets it; the delivery from its groups'
read (d62a5089, row 20) to its order's line read back at the papers' remote (51bdc4a6, row 32): the prints reader, the prints by name with
the restore on, the tag and [O]. THE RUN FROM SOURCE is NOT in this act ((5): every dispatch has the restore on and no run from source is
sent), so its span inside b807's delivery (its row before the send, c4dd503a, row 23, to its read, 302f7832, row 24) is TAKEN OUT of it, and
the price's delivery is the rest. THE BUILD: from b804's measured restatement in the same files (its dispatch tool's commit, c2341465, row
13, to its dispatch 3's read with the chain built whole, 5c5b2247, row 25; 884 lines added and 769 removed in 21 files, as (3)(a) gives it)
as the faster figure, and from b802's measured build of new mathematics in this kernel (ee51a33b, row 12, to b024d6c1, row 30; 1125 lines
by six dispatches) at its rate for the seat's estimate of this act's added lines (NEW_LINES, printed so) as the slower figure. THE HOUR THE
DELIVERY MUST BEGIN ((3)(b)) is printed; group (4)(d) is begun by hour 5, or by that hour where it is sooner, or carried to the next act of
the build by one line ((3)(c)). The ceiling is 8 hours from the opening row; where the table's sum passes 8, the sum is the ceiling to 10
hours and no further ((3)(a)). The clock stops while the root's question waits; no pause stands at this table, the hours paused printed 0.
THE DISPATCH CAP is set here before any dispatch: 8, (N4)'s "eight or fewer". Writes data/b808_price.txt and data/b808_price.json, each
whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b808_price.py dry|write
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
LAST_BY = 5.0
PAUSED = 0.0
DISPATCH_CAP = 8
REST_SZ = 0.75     # ### the seat's figure for the rest of step zero: the kernel route and its control (b807's took 0.31 h, rows 6 to 8), the census tool and its bank (b804's took 0.06 h, rows 9 to 11), the read of the chain for the design of [T](3), the list of (3)(d), the intake, the read-first and the banks
NEW_LINES = 900    # ### the seat's estimate of the lines added: the leading value and its file, the edge and the half-plane restated at famLead Q in the bound, the growth, the log-derivative and the real axis, the hypothesis handed down through the chain, the target and the controls; inside (N4)'s 300 to 1500; printed so
B804_ADDED, B804_REMOVED, B804_FILES = 884, 769, 21
B802_LINES = 1125
GROUPS = (('(a)', 'the leading value, the bundle, the real axis and the edge, [T](1) to [T](3)'),
          ('(b)', 'FamFEPair, FamCont, FamGrowth, FamZeros and FamCount at every form, the ninth field out of their hypotheses'),
          ('(c)', 'FamLogDeriv and Schema/ZQ/EF, the hypothesis r(1) /= 0 handed to them'),
          ('(d)', 'the target FamilyStatement as familyStatement_holds, the controls at (2, 1, 3) and (1, 1, 6), the six statements and the names'))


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


OPEN = rows('b808')[0]
assert OPEN['commit'].startswith('7b63f970') and OPEN['at'] == '2026-12-13T22:36:38Z', OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    rec807=span('b807', 33, 38),     # b807's record close: its close tool committed (0c62668a) to its closing page (e42af024)
    del807=span('b807', 20, 32),     # b807's delivery in the kernel: its groups' read (d62a5089) to its order's line read back (51bdc4a6)
    src807=span('b807', 23, 24),     # b807's run from source inside it, the restore off: its row before the send (c4dd503a) to its read (302f7832), TAKEN OUT
    prints807=span('b807', 25, 26),  # b807's prints dispatch with the restore on: its row (dfe9b544) to its read (9c179d25), kept in the delivery
    build804=span('b804', 13, 25),   # b804's restatement: its dispatch tool's commit (c2341465) to its dispatch 3's read, the chain built whole (5c5b2247)
    build802=span('b802', 12, 30),   # b802's build: its dispatch tool's commit (ee51a33b) to its group (4)(d)'s read (b024d6c1)
)
assert LIKE['rec807']['ca'] == '0c62668a' and LIKE['rec807']['cb'] == 'e42af024' and LIKE['rec807']['pb'] == 'record', LIKE['rec807']
assert LIKE['del807']['ca'] == 'd62a5089' and LIKE['del807']['cb'] == '51bdc4a6', LIKE['del807']
assert LIKE['src807']['ca'] == 'c4dd503a' and LIKE['src807']['cb'] == '302f7832', LIKE['src807']
assert LIKE['prints807']['ca'] == 'dfe9b544' and LIKE['prints807']['cb'] == '9c179d25', LIKE['prints807']
assert LIKE['build804']['ca'] == 'c2341465' and LIKE['build804']['cb'] == '5c5b2247', LIKE['build804']
assert LIKE['build802']['ca'] == 'ee51a33b' and LIKE['build802']['cb'] == 'b024d6c1', LIKE['build802']
W807 = root_wait('b807')
assert LIKE['rec807']['at_a'] < W807[0] < W807[1] < LIKE['rec807']['at_b'], W807
CLOSE = round(LIKE['rec807']['h'] - W807[2], 2)
DELIVER = round(LIKE['del807']['h'] - LIKE['src807']['h'], 2)
RATE804 = round((B804_ADDED + B804_REMOVED) / LIKE['build804']['h'])
RATE802 = round(B802_LINES / LIKE['build802']['h'])
BUILD_FAST = round(LIKE['build804']['h'], 2)
BUILD_SLOW = round(NEW_LINES / RATE802, 2)
LO = round(SPENT + REST_SZ + max(BUILD_SLOW, BUILD_FAST) + DELIVER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_DELIVER_T = round(CEIL_TAKEN - CLOSE - DELIVER, 2)
LAST_BEGIN_T = min(LAST_BY, BEGIN_DELIVER_T)


def clock(h):
    return (T0 + DT.timedelta(hours=h)).isoformat()


L = []
L.append("b808 -- STEP ZERO, (R418)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)" % NOW.isoformat())
L.append('')
L.append("### written by tools/b808_price.py, committed before its run, from b807's step rows for the record close and the delivery in the kernel ((3)(b)),")
L.append("### its root's wait read from its answers bank and set apart, its run from source taken out (no run from source at this act, (5));")
L.append("### b804's and b802's rows for the build; its json data/b808_price.json written by the same run.")
L.append("### An estimate is the seat's and printed so. THE OPENING ROW is the act's first step row, relay %s at %sZ; every hour below counted from it," % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append("### the root's wait and the hours paused at the author's word printed apart.")
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('rec807', "b807's record close: its close tool committed, to its closing page"),
                ('del807', "b807's delivery in the kernel: its groups' read to its order's line read back (the prints reader, the run from source, the prints, the tag, [O])"),
                ('src807', "b807's run from source inside it, the restore off: its row before the send to its read (TAKEN OUT)"),
                ('prints807', "b807's prints dispatch inside it, the restore on: its row to its read (KEPT)"),
                ('build804', "b804's restatement: its dispatch tool's commit to its dispatch 3's read, the chain built whole, %d lines added and %d removed in %d files" % (B804_ADDED, B804_REMOVED, B804_FILES)),
                ('build802', "b802's build: its dispatch tool's commit to its group (4)(d)'s read, four groups by six dispatches, %d lines in five new files" % B802_LINES)):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append("  the root's wait inside b807's close: asked %sZ, answered %sZ, %.2f h (data/b807_author_answers.json)" % W807)
L.append('')
L.append("## THE CLOSE, PRICED FIRST ((3)(b)), THE ROOT'S WAIT SET APART ((3)(a))")
L.append("  b807's %.2f h less its root's wait %.2f h = THE PRICE %.2f h" % (LIKE['rec807']['h'], W807[2], CLOSE))
L.append("  THE DELIVERY BEFORE IT ((5), (7)): b807's own %.2f h less its run from source %.2f h = %.2f h, the prints by name with the restore on (b807's %.2f h kept), the reads before the tag, the merge, the tag and the order's line in the same kernel" % (
    LIKE['del807']['h'], LIKE['src807']['h'], DELIVER, LIKE['prints807']['h']))
L.append("    THE HOUR THE DELIVERY MUST BEGIN ((3)(b)), for the act to end inside the ceiling taken: hour %.2f, %sZ (with no pause and the root's wait "
         "apart; each moves it by its own length)" % (BEGIN_DELIVER_T, clock(BEGIN_DELIVER_T)))
L.append("    AT THAT HOUR the act stops building where it stands; the kernel's main stays at v0.59 unless the whole chain has built green on the act's branch; a dispatch still out is read when it returns and printed, nothing merged or tagged on it ((3)(c)).")
L.append('')
L.append("## THE BUILD, (4), IN THE RULING'S ORDER")
for g, name in GROUPS:
    L.append("  group %s, %s" % (g, name))
L.append("  THE FASTER FIGURE: b804's measured restatement in the same files, %.2f h at %d lines changed an hour (the hypothesis handed on, as most of this act's edits are)" % (BUILD_FAST, RATE804))
L.append("  THE SLOWER FIGURE: the seat's %d lines added at b802's measured %d lines an hour for new mathematics in this kernel, %.2f h (the leading value changing the mathematics in four files, (3)(a))" % (NEW_LINES, RATE802, BUILD_SLOW))
L.append("  THE DISPATCHES: one a group or fewer, and the prints at the commit to be tagged, every one with the restore on, THE CAP %d ((N4): eight or fewer)" % DISPATCH_CAP)
L.append("  GROUP (4)(d) BEGUN BY HOUR %.2f, %sZ: hour 5 or the delivery's hour %.2f, whichever is sooner ((3)(c)); not begun by then, "
         "carried to the next act of the build by one line" % (LAST_BEGIN_T, clock(LAST_BEGIN_T), BEGIN_DELIVER_T))
L.append("  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat's %.2f h in the sum, printed so" % (SPENT, REST_SZ))
L.append('')
L.append("## THE CEILING AND THE HOURS ((R418)(3)(a)): 8 hours of the clock from the opening row, the root's wait apart, a pause at the author's word apart")
L.append("  the opening row %sZ ; the 8 hours end at %sZ with no pause and no wait ; THE HOURS PAUSED TO THIS TABLE %.2f ; THE ROOT'S WAIT TO THIS TABLE 0.00" % (
    T0.isoformat(), clock(CEIL), PAUSED))
L.append('  THE SUM AT THE SLOWER FIGURE: step zero %.2f + %.2f + the build %.2f + the delivery %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    SPENT, REST_SZ, max(BUILD_SLOW, BUILD_FAST), DELIVER, CLOSE, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 10 HOURS ((3)(a)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, ending at %sZ with no pause and no wait' % (CEIL_TAKEN, clock(CEIL_TAKEN)))
L.append('')
L.append("## THE DISPATCH CAP ((N4)): %d, set here before any dispatch; in SIDE-explicit-formula alone ((14)); every one with the restore on ((5)); a dispatch past it is printed and asks no question" % DISPATCH_CAP)
L.append('')
L.append("### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (b807's, its root's wait apart) ; THE DELIVERY %.2f h (b807's less its run "
         "from source %.2f h), BEGUN BY HOUR %.2f ; GROUP (4)(d) BEGUN BY HOUR %.2f ; THE BUILD %.2f TO %.2f h ; THE SUM %.2f h AGAINST 8 h ; THE CEILING %.2f h ; "
         "PAUSED 0.00 h ; THE DISPATCH CAP %d**" % (SPENT, CLOSE, DELIVER, LIKE['src807']['h'], BEGIN_DELIVER_T, LAST_BEGIN_T, min(BUILD_FAST, BUILD_SLOW),
                                                  max(BUILD_FAST, BUILD_SLOW), LO, CEIL_TAKEN, DISPATCH_CAP))
text = NL.join(L) + NL
assert '`' not in text, 'a backtick in the table'
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         root_waits=dict(b807=W807), close_record=dict(b807=CLOSE, price=CLOSE), deliver_h=DELIVER,
         begin_deliver_h=BEGIN_DELIVER_T, begin_deliver_at=clock(BEGIN_DELIVER_T) + 'Z', last_begin_h=LAST_BEGIN_T,
         last_begin_at=clock(LAST_BEGIN_T) + 'Z', new_lines=NEW_LINES, rate804=RATE804, rate802=RATE802,
         build_slow_h=BUILD_SLOW, build_fast_h=BUILD_FAST, rest_step_zero_h=REST_SZ, sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b808_price.txt', text), ('b808_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
elif sys.argv[1:] != ['dry']:
    sys.exit(__doc__)
