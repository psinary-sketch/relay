# -*- coding: utf-8 -*-
"""b830 step zero, (R440)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b829_price.py's form ((R440)(2)(eb): b829's tools are this act's, under this act's name), set here to (R440)'s parts. THE RECORD
CLOSE is priced from b829's step rows ((3)(b): "from b829's step rows"), read by their rows' times and commits, never typed: from the step
rows after the ledger line (eaf6ca7c, row 31) to its closing page (c3d0bd69, row 38), its close tool carried and mended inside, b829's root's
wait read from its closing's line of the hours (data/b829_closing.txt :6, 104 s) and set apart as (3)(a) sets it. THE DELIVERY OF (5) AND
(7) is priced from b829's rows for its like parts, with no run from source and no tag ((5)(iv)): the route check's tool written and committed
(rows 21 to 22), the prints tool, the ledger tool and the remote-heads reader carried (rows 25 to 26), the route check, the files differing
and the prints by name (rows 27 to 28), and the ledger line written, pushed and read back (rows 28 to 31). THE BUILD: from b829's measured
build in this kernel (its step-zero banks, 85bae407, row 9, to its group (d)'s read, 1e0cc33e, row 27; the Lean lines added in its four new
files, read by git diff --numstat ec8ac850 dc7a3fed, the print list apart) for the seat's estimate of this act's added lines (NEW_LINES,
printed so, from b829's own price of what remains, data/b829_remaining_price.txt, which (3)(a) names); and the seat's own slower figure for
new mathematics written with no local compile and repaired by dispatch (SEAT_BUILD, printed so). THE LAST GROUP the act takes up is begun
by hour 4 ((3)(c)). The ceiling is 6 hours from the opening row; where the table's sum passes 6, the seat's table governs to 8 hours and no
further, with no miss entered for the difference ((3)(a)). THE HOUR THE CLOSE MUST BEGIN is printed: at it the act stops building where it
stands ((3)(c)). The clock stops while the root's question waits; no pause stands at this table, the hours paused printed 0. THE DISPATCH
CAP is the worklist's MAX_DISPATCHES (8), read here and printed. Writes data/b830_price.txt and data/b830_price.json, each whole, once
(mode x); `dry` writes nothing.

  python -X utf8 -u tools/b830_price.py dry|write
"""
import datetime as DT
import io
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
NL = '\n'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import b830_worklist as K  # noqa: E402
CEIL = 6.0
CEIL_MAX = 8.0
LAST_BY = 4.0
PAUSED = 0.0
DISPATCH_CAP = K.MAX_DISPATCHES
REST_SZ = 0.70     # ### the seat's figure for the rest of step zero: the kernel route's control and the route with its version, the dispatch tool carried, the controls, the list of (3)(d), the intake, the ferry scan, the read-first bank, the route read of (3)(f) over the census's four rows, the four files at v0.62 and b829's four on the branch, and the banks (b829's rows 5 to 9 took 0.66 h)
NEW_LINES = 780    # ### the seat's estimate of the Lean lines added: the census's (B) and (C) at FamGrowth.lean 334 and FamCount.lean 284, 618 for the two required groups, some 480 at b829's ratio 0.78; at EF/FamLandau.lean and EF/FamHeights.lean 382, some 300 at that ratio (data/b829_remaining_price.txt); printed so
SEAT_BUILD = 3.50  # ### the seat's own slower figure for the build: new mathematics written with no local compile, the family's growth and count read and their like stated again over psiFn and psiLam, each group a dispatch with the restore on and a repair dispatch where it fails (b829's group (d) took one), each dispatch read in about the time of b829's dispatch 1, printed so
GROUPS = (('(a)', 'the growth in vertical strips: |psiFn s| <= M |s + famShift n|^N on Re s >= -1/2 - n, at SignedEdge psiA (3/2 + n), with its control, [T](1), in Schema/Field23/Psi/Growth.lean'),
          ('(b)', 'the count in a window of unit height: famHCount (psiConfig hE) A0, with the statement of the orders beside it, with its control, [T](2), in Schema/Field23/Psi/Count.lean'),
          ('(c)', 'where the hour of (3)(c) has not come: the partial fraction of the logarithmic derivative, [T](3), in Schema/Field23/Psi/Landau.lean'),
          ('(d)', 'where it still has not come: the good heights, [T](4), in Schema/Field23/Psi/Heights.lean'))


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


OPEN = rows('b830')[0]
assert OPEN['commit'].startswith('e28ee1b2') and OPEN['at'] == '2026-12-18T00:36:15Z', OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    rec829=span('b829', 31, 38),     # b829's record close: the step rows after the ledger line (eaf6ca7c) to its closing page (c3d0bd69), its close tool, its mend and its root's wait inside
    rtool829=span('b829', 21, 22),   # b829's route check tool written and committed (17320add to 2c4dfe8c)
    tools829=span('b829', 25, 26),   # b829's prints, ledger and remote-heads tools carried (7d2e51ee to c536e917)
    check829=span('b829', 27, 28),   # b829's route check, files differing and prints (1e0cc33e to c0ac3435)
    ledger829=span('b829', 28, 31),  # b829's ledger line written, pushed and read back (c0ac3435 to eaf6ca7c)
    build829=span('b829', 9, 27),    # b829's build: its step-zero banks (85bae407) to its group (d)'s read (1e0cc33e)
    disp829=span('b829', 11, 12),    # b829's dispatch 1: its row before (8f79abaa) to its read (43d03ad9)
)
for k_, a_, b_ in (('rec829', 'eaf6ca7c', 'c3d0bd69'), ('rtool829', '17320add', '2c4dfe8c'), ('tools829', '7d2e51ee', 'c536e917'),
                   ('check829', '1e0cc33e', 'c0ac3435'), ('ledger829', 'c0ac3435', 'eaf6ca7c'), ('build829', '85bae407', '1e0cc33e'),
                   ('disp829', '8f79abaa', '43d03ad9')):
    assert LIKE[k_]['ca'] == a_ and LIKE[k_]['cb'] == b_, (k_, LIKE[k_])
assert LIKE['rec829']['pb'] == 'closing', LIKE['rec829']
CL829 = io.open(os.path.join(D, 'b829_closing.txt'), encoding='utf-8').read().split(NL)
mw = re.search(r"the root`s wait (\d+) s \(([0-9.]+) h\), asked (\S+), answered (\S+), apart", CL829[5])
assert mw, CL829[5][:200]
W829 = (mw.group(3)[11:19], mw.group(4)[11:19], round(int(mw.group(1)) / 3600.0, 3))
_r829 = rows('b829')
assert t(_r829[30]['at']) < t(mw.group(3)) < t(mw.group(4)) < t(_r829[37]['at']), W829   # ### full stamps: b829's close runs past midnight (mended b830 step zero)
NS = subprocess.run(['git', '-C', 'D:/SIDE-explicit-formula', 'diff', '--numstat', 'ec8ac850', 'dc7a3fed'], capture_output=True, text=True, check=True).stdout
B829 = [(int(a), p) for a, _, p in (l.split('\t') for l in NS.split(NL) if l.strip()) if p.endswith('.lean')]
assert len(B829) == 4 and all('/Schema/Field23/Psi/' in p for _, p in B829), B829
B829_LEAN_ADDED, B829_FILES = sum(a for a, _ in B829), len(B829)
CLOSE = round(LIKE['rec829']['h'] - W829[2], 2)
DELIVER = round(LIKE['rtool829']['h'] + LIKE['tools829']['h'] + LIKE['check829']['h'] + LIKE['ledger829']['h'], 2)
RATE829 = round(B829_LEAN_ADDED / LIKE['build829']['h'])
BUILD_FAST = round(NEW_LINES / RATE829, 2)
BUILD_SLOW = max(SEAT_BUILD, BUILD_FAST)
LO = round(SPENT + REST_SZ + BUILD_SLOW + DELIVER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
CLOSE_T = round(CEIL_TAKEN - CLOSE - DELIVER, 2)
LAST_BEGIN_T = min(LAST_BY, CLOSE_T)


def clock(h):
    return (T0 + DT.timedelta(hours=h)).isoformat()


L = []
L.append("b830 -- STEP ZERO, (R440)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)" % NOW.isoformat())
L.append('')
L.append("### written by tools/b830_price.py, committed before its run, from b829's step rows for the record close and the delivery of (5) and (7) ((3)(b)),")
L.append("### b829's root's wait read from its closing's line of the hours and set apart; b829's rows for the build; no run from source and no tag priced ((5)(iv));")
L.append("### its json data/b830_price.json written by the same run. An estimate is the seat's and printed so. THE OPENING ROW is the act's first step row,")
L.append("### relay %s at %sZ; every hour below counted from it, the root's wait and the hours paused at the author's word printed apart." % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('rec829', "b829's record close: the step rows after the ledger line, to its closing page (its close tool, its mend and its root's wait inside)"),
                ('rtool829', "b829's route check tool written and committed before its run"),
                ('tools829', "b829's prints tool, ledger tool and remote-heads reader carried"),
                ('check829', "b829's route check, files differing and prints by name, from its last dispatch's read"),
                ('ledger829', "b829's ledger line written, pushed and read back"),
                ('build829', "b829's build: its step-zero banks to its group (d)'s read, %d lines of Lean added in %d new files" % (B829_LEAN_ADDED, B829_FILES)),
                ('disp829', "b829's dispatch 1 with the restore on: its row before to its read (one group's dispatch)")):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append("  the root's wait inside b829's close: asked %sZ, answered %sZ, %.2f h (data/b829_closing.txt :6)" % W829)
L.append('')
L.append("## THE CLOSE, PRICED FIRST ((3)(b)), THE ROOT'S WAIT SET APART ((3)(a))")
L.append("  b829's %.2f h less its root's wait %.2f h = THE PRICE %.2f h" % (LIKE['rec829']['h'], W829[2], CLOSE))
L.append("  THE DELIVERY OF (5) AND (7): the route check's tool %.2f h + the tools carried %.2f h + the route check, files differing and prints %.2f h + the ledger line %.2f h = %.2f h ; no run from source and no tag ((5)(iv))" % (
    LIKE['rtool829']['h'], LIKE['tools829']['h'], LIKE['check829']['h'], LIKE['ledger829']['h'], DELIVER))
L.append('')
L.append("## THE BUILD, (4), IN THE RULING'S ORDER, NONE SKIPPED ((3)(c))")
for g, name in GROUPS:
    L.append("  group %s, %s" % (g, name))
L.append("  THE FASTER FIGURE: the seat's %d lines added at b829's measured %d lines an hour, %.2f h" % (NEW_LINES, RATE829, BUILD_FAST))
L.append("  THE SLOWER FIGURE, THE SEAT'S OWN: %.2f h for new mathematics written with no local compile and repaired by dispatch, each dispatch read in about %.2f h (b829's dispatch 1), printed so" % (SEAT_BUILD, LIKE['disp829']['h']))
L.append("  THE DISPATCHES: one a group with the restore on, a repair dispatch where one fails, no run from source; THE CAP %d (the worklist's MAX_DISPATCHES)" % DISPATCH_CAP)
L.append("  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat's %.2f h in the sum, printed so" % (SPENT, REST_SZ))
L.append('')
L.append("## THE CEILING AND THE HOURS ((R440)(3)(a)): 6 hours of the clock from the opening row, the root's wait apart, a pause at the author's word apart; the seat's table governs to 8")
L.append("  the opening row %sZ ; the 6 hours end at %sZ with no pause and no wait ; THE HOURS PAUSED TO THIS TABLE %.2f ; THE ROOT'S WAIT TO THIS TABLE 0.00" % (
    T0.isoformat(), clock(CEIL), PAUSED))
L.append('  THE SUM AT THE SLOWER FIGURE: step zero %.2f + %.2f + the build %.2f + the delivery %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    SPENT, REST_SZ, BUILD_SLOW, DELIVER, CLOSE, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SEAT\'S TABLE GOVERNS TO 8 HOURS ((3)(a)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, ending at %sZ with no pause and no wait' % (CEIL_TAKEN, clock(CEIL_TAKEN)))
L.append("  THE HOUR THE CLOSE MUST BEGIN ((3)(b)): hour %.2f, %sZ (the ceiling taken less the delivery and the close; with no pause and the root's wait apart, each moving it by its own length)" % (CLOSE_T, clock(CLOSE_T)))
L.append("    AT THAT HOUR the act stops building where it stands ((3)(c)); what the last dispatch that returned green holds is what stands on the branch of the build; a dispatch still out is read when it returns and printed; a file that has not built green stays beside the branch as it stands, named in the closing, no part of what the next act continues.")
L.append("  THE LAST GROUP THE ACT TAKES UP BEGUN BY HOUR %.2f, %sZ: hour 4 or the hour the close must begin, whichever is sooner ((3)(c))" % (LAST_BEGIN_T, clock(LAST_BEGIN_T)))
L.append('')
L.append("## THE DISPATCH CAP: %d, set at step zero before any dispatch; in SIDE-explicit-formula alone ((14)); each group's dispatch with the restore on ((4)); no run from source ((5)(iv)); a dispatch past it is not sent, and the act goes on by (3)(c)" % DISPATCH_CAP)
L.append('')
L.append("### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (b829's, its root's wait apart) ; THE DELIVERY %.2f h ; THE BUILD %.2f TO %.2f h ; "
         "THE SUM %.2f h AGAINST 6 h ; THE CEILING %.2f h ; THE CLOSE BEGUN BY HOUR %.2f ; THE LAST GROUP BEGUN BY HOUR %.2f ; PAUSED 0.00 h ; THE DISPATCH CAP %d**" % (
             SPENT, CLOSE, DELIVER, BUILD_FAST, BUILD_SLOW, LO, CEIL_TAKEN, CLOSE_T, LAST_BEGIN_T, DISPATCH_CAP))
text = NL.join(L) + NL
assert '`' not in text, 'a backtick in the table'
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         root_waits=dict(b829=W829), close_record=dict(b829=CLOSE, price=CLOSE), deliver_h=DELIVER,
         close_begin_h=CLOSE_T, close_begin_at=clock(CLOSE_T) + 'Z', last_begin_h=LAST_BEGIN_T, last_begin_at=clock(LAST_BEGIN_T) + 'Z',
         new_lines=NEW_LINES, b829_lean_added=B829_LEAN_ADDED, rate829=RATE829, build_fast_h=BUILD_FAST, build_slow_h=BUILD_SLOW,
         rest_step_zero_h=REST_SZ, sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b830_price.txt', text), ('b830_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
elif sys.argv[1:] != ['dry']:
    sys.exit(__doc__)
