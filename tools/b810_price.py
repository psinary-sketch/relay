# -*- coding: utf-8 -*-
"""b810 step zero, (R420)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b808_price.py's form ((R420)(2)(bt): b808's tools are this act's, the price tool among them), set here to (R420)'s parts. THE CLOSE
is priced from b808's step rows ((3)(b): "THE CLOSE IS PRICED BEFORE THE CEILING IS TAKEN, from b808's step rows"), read by their rows' times
and commits, never typed: the record close from its remote-heads tool committed (35b875d1, row 37) to its closing page (56267ab3, row 43),
the root's wait read from data/b808_author_answers.json (the call's ts and result_ts) and set apart as (3)(a) sets it; the ledger lines
from its ledger tool committed (e7a2d40b, row 32) to its order's line read back at the papers' remote (bc70a90e, row 36), since this act
writes two ledger lines ((7)) where b808 wrote one. THE RUN FROM SOURCE: b807's one run from source, its row before the send (c4dd503a,
row 23) to its read (302f7832, row 24), stopped under the hold at job 8931 of 9219, is the banked FLOOR of a run from source; a run that
completes by [T](1), with its stops and restarts, is the seat's estimate RUN_SRC, printed so (the navigator's "under an hour of the runner,
most of it a wait", (3)(a)). THE CONTROL WITH THE RESTORE ON: b808's prints dispatch, its row before the send (d9bc7a25, row 29) to its read
(9248c601, row 31). THE COMPARISON AND THE MERGE ((5), (4)(f)) and THE ROUTE'S STATEMENT AND THE EDIT ((4)(b), (c)) are the seat's
estimates, printed so. THE HOUR OF (3)(b), the hour the close must begin, is printed, and with it the last hour a run from source may be
sent so that its read, the control, the comparison and the merge end before it; the trial is begun by hour 2, or by the hour of (b) where
that is sooner ((3)(c)). The ceiling is 5 hours from the opening row; the seat's table governs where it differs, to 6 hours and no further
((3)(a)). The clock stops while the root's question waits; no pause stands at this table, the hours paused printed 0. THE DISPATCH CAP is set
here before any dispatch: 5, (4)(e)'s "at most five", four of them at most from source. Writes data/b810_price.txt and data/b810_price.json,
each whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b810_price.py dry|write
"""
import datetime as DT
import io
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
NL = '\n'
CEIL = 5.0
CEIL_MAX = 6.0
TRIAL_BY = 2.0
PAUSED = 0.0
DISPATCH_CAP = 5
SOURCE_CAP = 4
REST_SZ = 0.80     # ### the seat's figure for the rest of step zero: the read of the stopped run by b767's reader carried and mended ((3)(e)), the kernel route and its control set to the one file (b808's took 0.20 h, rows 6 to 8), the list of (3)(d), the intake, the read-first and the banks
EDIT_H = 0.40      # ### the seat's figure for the route stated ((4)(b)) and the workflow's edit on the act's branch ((4)(c)): the restart in the part's loop, the word of its own for a stop that is restarted, the cap of 6, each attempt's log under its own name, the test after the edit printed
RUN_SRC = 0.70     # ### the seat's figure for one run from source that completes by [T](1), its stops and restarts inside it, from its row before the send to its read banked; above b807's stopped run (the FLOOR) by the jobs it did not reach and the restarts
CMP_MERGE = 0.35   # ### the seat's figure for the comparison of (5) (its tool and its synthetic controls committed before its run, the bank) and the merge of (4)(f) (the list of files differing printed before the push, main read back)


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


OPEN = rows('b810')[0]
assert OPEN['commit'].startswith('e0299ffa') and OPEN['at'] == '2026-12-14T06:26:22Z', OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    rec808=span('b808', 37, 43),     # b808's record close: its remote-heads tool committed (35b875d1) to its closing page (56267ab3)
    led808=span('b808', 32, 36),     # b808's ledger line: its ledger tool committed (e7a2d40b) to the order's line read back (bc70a90e)
    src807=span('b807', 23, 24),     # b807's run from source, the restore off: its row before the send (c4dd503a) to its read (302f7832), STOPPED: the FLOOR
    ctl808=span('b808', 29, 31),     # b808's prints dispatch with the restore on: its row (d9bc7a25) to its read (9248c601)
    route808=span('b808', 6, 8),     # b808's kernel route and its control: carried (67af326d) to banked AS WANTED (22f08729)
)
assert LIKE['rec808']['ca'] == '35b875d1' and LIKE['rec808']['cb'] == '56267ab3' and LIKE['rec808']['pb'] == 'record', LIKE['rec808']
assert LIKE['led808']['ca'] == 'e7a2d40b' and LIKE['led808']['cb'] == 'bc70a90e', LIKE['led808']
assert LIKE['src807']['ca'] == 'c4dd503a' and LIKE['src807']['cb'] == '302f7832', LIKE['src807']
assert LIKE['ctl808']['ca'] == 'd9bc7a25' and LIKE['ctl808']['cb'] == '9248c601', LIKE['ctl808']
assert LIKE['route808']['ca'] == '67af326d' and LIKE['route808']['cb'] == '22f08729', LIKE['route808']
W808 = root_wait('b808')
assert LIKE['rec808']['at_a'] < W808[0] < W808[1] < LIKE['rec808']['at_b'], W808
CLOSE_REC = round(LIKE['rec808']['h'] - W808[2], 2)
LEDGERS = round(LIKE['led808']['h'], 2)
CLOSE = round(CLOSE_REC + LEDGERS, 2)
CONTROL = round(LIKE['ctl808']['h'], 2)
FLOOR = round(LIKE['src807']['h'], 2)
assert RUN_SRC > FLOOR, (RUN_SRC, FLOOR)
LO = round(SPENT + REST_SZ + EDIT_H + RUN_SRC + CONTROL + CMP_MERGE + CLOSE, 2)
HI = round(SPENT + REST_SZ + EDIT_H + SOURCE_CAP * RUN_SRC + CONTROL + CMP_MERGE + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE_T = round(CEIL_TAKEN - CLOSE, 2)
LAST_SEND_T = round(BEGIN_CLOSE_T - RUN_SRC - CONTROL - CMP_MERGE, 2)
TRIAL_T = min(TRIAL_BY, BEGIN_CLOSE_T)
RUNS_FIT = int(max(0.0, (LAST_SEND_T - (SPENT + REST_SZ + EDIT_H))) // RUN_SRC) + 1 if LAST_SEND_T >= SPENT + REST_SZ + EDIT_H else 0


def clock(h):
    return (T0 + DT.timedelta(hours=h)).isoformat()


L = []
L.append("b810 -- STEP ZERO, (R420)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)" % NOW.isoformat())
L.append('')
L.append("### written by tools/b810_price.py, committed before its run, from b808's step rows for the record close and the ledger lines ((3)(b)),")
L.append("### its root's wait read from its answers bank and set apart; b807's stopped run from source as the floor of a run from source; b808's")
L.append("### prints dispatch for the control with the restore on; its json data/b810_price.json written by the same run.")
L.append("### An estimate is the seat's and printed so. THE OPENING ROW is the act's first step row, relay %s at %sZ; every hour below counted from it," % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append("### the root's wait and the hours paused at the author's word printed apart.")
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('rec808', "b808's record close: its remote-heads tool committed, to its closing page"),
                ('led808', "b808's ledger line: its ledger tool committed, to the order's line read back at the papers' remote"),
                ('src807', "b807's run from source, the restore off: its row before the send to its read, STOPPED under the hold at job 8931 of 9219 (THE FLOOR)"),
                ('ctl808', "b808's prints dispatch with the restore on: its row before the send to its read (THE CONTROL'S PRICE)"),
                ('route808', "b808's kernel route and its control: carried, to banked AS WANTED")):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append("  the root's wait inside b808's close: asked %sZ, answered %sZ, %.2f h (data/b808_author_answers.json)" % W808)
L.append('')
L.append("## THE CLOSE, PRICED FIRST ((3)(b)), THE ROOT'S WAIT SET APART ((3)(a))")
L.append("  the record close: b808's %.2f h less its root's wait %.2f h = %.2f h" % (LIKE['rec808']['h'], W808[2], CLOSE_REC))
L.append("  the ledger lines [O1] and [O2] ((7), (8)): b808's one line %.2f h, taken whole for two" % LEDGERS)
L.append("  THE PRICE OF THE CLOSE: %.2f h" % CLOSE)
L.append("    THE HOUR OF (3)(b), THE HOUR THE CLOSE MUST BEGIN, for the act to end inside the ceiling taken: hour %.2f, %sZ (with no pause and the root's wait "
         "apart; each moves it by its own length)" % (BEGIN_CLOSE_T, clock(BEGIN_CLOSE_T)))
L.append("    AT THAT HOUR no further run is sent; a dispatch still out is read when it returns and printed, with nothing merged on it; the kernel's main stays at b969d759 unless (4)(f) has been met; the branch stays as it stands, named in the closing with its commit ((3)(c)).")
L.append('')
L.append("## THE TRIAL, (4), IN THE RULING'S ORDER")
L.append("  THE ROUTE STATED AND THE EDIT ((4)(b), (c)): the seat's %.2f h, printed so" % EDIT_H)
L.append("  A RUN FROM SOURCE ((4)(e)): the seat's %.2f h from its row before the send to its read banked, a run that completes with its stops and restarts; THE FLOOR %.2f h, b807's run that stopped" % (RUN_SRC, FLOOR))
L.append("  THE CONTROL WITH THE RESTORE ON ((4)(e)): b808's prints dispatch, %.2f h" % CONTROL)
L.append("  THE COMPARISON AND THE MERGE ((5), (4)(f)): the seat's %.2f h, printed so" % CMP_MERGE)
L.append("  THE TRIAL BEGUN BY HOUR %.2f, %sZ: hour 2 or the hour of (3)(b) %.2f, whichever is sooner ((3)(c))" % (TRIAL_T, clock(TRIAL_T), BEGIN_CLOSE_T))
L.append("  THE LAST HOUR A RUN FROM SOURCE IS SENT, so that its read, the control, the comparison and the merge end by the hour of (3)(b): hour %.2f, %sZ (the seat's, printed so; (3)(c)'s own rule is the hour of (3)(b))" % (LAST_SEND_T, clock(LAST_SEND_T)))
L.append("  RUNS FROM SOURCE THAT FIT BEFORE THAT HOUR at the seat's figure, sent one after another from the end of the edit: %d of the cap's %d" % (min(RUNS_FIT, SOURCE_CAP), SOURCE_CAP))
L.append("  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat's %.2f h in the sum, printed so" % (SPENT, REST_SZ))
L.append('')
L.append("## THE CEILING AND THE HOURS ((R420)(3)(a)): 5 hours of the clock from the opening row, the root's wait apart, a pause at the author's word apart")
L.append("  the opening row %sZ ; the 5 hours end at %sZ with no pause and no wait ; THE HOURS PAUSED TO THIS TABLE %.2f ; THE ROOT'S WAIT TO THIS TABLE 0.00" % (
    T0.isoformat(), clock(CEIL), PAUSED))
L.append('  THE SUM WITH ONE RUN FROM SOURCE: step zero %.2f + %.2f + the edit %.2f + the run %.2f + the control %.2f + the comparison and the merge %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    SPENT, REST_SZ, EDIT_H, RUN_SRC, CONTROL, CMP_MERGE, CLOSE, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SEAT`S TABLE GOVERNS TO 6 HOURS ((3)(a)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE SUM WITH THE FOUR RUNS FROM SOURCE OF THE CAP: %.2f h -> %s' % (HI, 'WITHIN 5' if HI <= CEIL else 'OVER 5: THE RUNS PAST THE LAST HOUR OF SENDING ARE NOT SENT ((3)(c)); THE CEILING IS NOT RAISED FOR THEM'))
L.append('  THE CEILING TAKEN: %.2f h, ending at %sZ with no pause and no wait' % (CEIL_TAKEN, clock(CEIL_TAKEN)))
L.append('')
L.append("## THE DISPATCH CAP ((4)(e)): %d, set here before any dispatch, %d of them at most from source and one with the restore on; in SIDE-explicit-formula alone ((15)); each read before the next is sent" % (DISPATCH_CAP, SOURCE_CAP))
L.append('')
L.append("### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE CLOSE %.2f h (b808's record close %.2f, its root's wait apart, and its ledger line %.2f), BEGUN BY HOUR %.2f ; "
         "THE TRIAL BEGUN BY HOUR %.2f ; A RUN FROM SOURCE %.2f h (THE FLOOR %.2f) ; THE LAST SEND BY HOUR %.2f ; THE CONTROL %.2f h ; THE SUM %.2f h WITH ONE RUN, %.2f WITH FOUR, AGAINST 5 h ; "
         "THE CEILING %.2f h ; PAUSED 0.00 h ; THE DISPATCH CAP %d**" % (SPENT, CLOSE, CLOSE_REC, LEDGERS, BEGIN_CLOSE_T, TRIAL_T, RUN_SRC, FLOOR, LAST_SEND_T,
                                                                     CONTROL, LO, HI, CEIL_TAKEN, DISPATCH_CAP))
text = NL.join(L) + NL
assert '`' not in text, 'a backtick in the table'
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         root_waits=dict(b808=W808), close_record_h=CLOSE_REC, ledgers_h=LEDGERS, close_h=CLOSE,
         begin_close_h=BEGIN_CLOSE_T, begin_close_at=clock(BEGIN_CLOSE_T) + 'Z', trial_by_h=TRIAL_T, trial_by_at=clock(TRIAL_T) + 'Z',
         last_send_h=LAST_SEND_T, last_send_at=clock(LAST_SEND_T) + 'Z', run_src_h=RUN_SRC, run_src_floor_h=FLOOR, control_h=CONTROL,
         cmp_merge_h=CMP_MERGE, edit_h=EDIT_H, rest_step_zero_h=REST_SZ, sum_one_run_h=LO, sum_four_runs_h=HI, dispatch_cap=DISPATCH_CAP,
         source_cap=SOURCE_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b810_price.txt', text), ('b810_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
elif sys.argv[1:] != ['dry']:
    sys.exit(__doc__)
