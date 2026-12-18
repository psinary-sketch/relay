# -*- coding: utf-8 -*-
"""b831 step zero, (R441)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b830_price.py's form ((R441)(2)(ee): b830's tools are this act's, under this act's name), set here to (R441)'s parts. THE RECORD
CLOSE is priced from b830's step rows ((3)(b): "from b830's step rows"), read by their rows' times and commits, never typed: from the commit
that carried its close tool (f1041526, row 33) to its closing page (7a7d7dde, row 38), its price, root, scans and mend inside, b830's root's
wait read from its closing's line of the hours (data/b830_closing.txt :6, 315 s) and set apart as (3)(a) sets it. THE DELIVERY OF (5) AND
(7) is priced from b830's rows for its like parts, with no run from source and no tag ((5)(iv)), the rows contiguous from its last dispatch's
read to the close tool's commit: the route check's tool and the prints tool committed (rows 27 to 28), the route check, the files differing
and the prints by name (rows 28 to 29), the ledger tool carried (rows 29 to 30), the ledger line written, pushed and read back (rows 30 to
32), and the close and the remote-heads reader carried (rows 32 to 33). THE BUILD: from b830's measured build in this kernel (its step zero's
last commit, 46c6c241, row 10, to its group (d)'s read, 3c6c86c4, row 27; the Lean lines added in its four new files, read by git diff
--numstat dc7a3fed 8ba2ccd0, the print list apart) for the seat's estimate of this act's added lines (NEW_LINES, printed so, from b830's own
price of what remains, data/b830_remaining_price.txt, which (3)(a) names); and the seat's own slower figure for new mathematics written with
no local compile and repaired by dispatch (SEAT_BUILD, printed so). THE LAST GROUP the act takes up is begun by hour 4 ((3)(c)). The ceiling
is 6 hours from the opening row; where the table's sum passes 6, the seat's table governs to 8 hours and no further, with no miss entered for
the difference ((3)(a)). THE HOUR THE CLOSE MUST BEGIN is printed: at it the act stops building where it stands ((3)(c)). The clock stops
while the root's question waits; no pause stands at this table, the hours paused printed 0. THE DISPATCH CAP is the worklist's
MAX_DISPATCHES (8), read here and printed. Writes data/b831_price.txt and data/b831_price.json, each whole, once (mode x); `dry` writes
nothing.

  python -X utf8 -u tools/b831_price.py dry|write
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
import b831_worklist as K  # noqa: E402
CEIL = 6.0
CEIL_MAX = 8.0
LAST_BY = 4.0
PAUSED = 0.0
DISPATCH_CAP = K.MAX_DISPATCHES
REST_SZ = 0.70     # ### the seat's figure for the rest of step zero: the kernel route's control and the route with its version, the dispatch tool carried, the controls, the list of (3)(d), the intake, the ferry scan, the read-first bank, the route read of (3)(f) over the census's rows of the six files, the family's files at v0.62 and the eight on the branch, and the banks (b830's rows 4 to 10 took 0.66 h)
NEW_LINES = 900    # ### the seat's estimate of the Lean lines added by the two required groups: the census's (B) and (C) at EF/FamContour.lean 323 and at EF/FamLines.lean, EF/FamZeroSum.lean and EF/FamFullLine.lean 411, 734 lines, some 900 at b830's ratio 1.22; the two further groups at EF/FamMain.lean, EF/FamStatement.lean and Criterion/Criterion.lean 223, some 270 at that ratio (data/b830_remaining_price.txt :17 to :20); printed so
SEAT_BUILD = 4.00  # ### the seat's own slower figure for the build: new mathematics written with no local compile, the family's rectangle, lines, zero sum and full line read and their like stated again over psiLam, psiFn and psiConfig, the horizontals passing through the Gamma factor (the lead of [T](6)(ii), compiled nowhere), each group a dispatch with the restore on and a repair dispatch where it fails, each dispatch read in about the time of b830's dispatch 1, printed so
GROUPS = (('(a)', 'the rectangle with its horizontals, no term at 0 or at 1: the rectangle integral of Hfn k times the logarithmic derivative of psiLam is the sum over the zeros inside with their orders, the horizontals vanish along the good heights, the good heights serve the rectangle, [T](1), in Schema/Field23/Psi/Rectangle.lean'),
          ('(b)', 'the line of the coefficients, the limit of the sums over the zeros and the full line, no term at 0 or at 1, [T](2), in Schema/Field23/Psi/Lines.lean, ZeroSum.lean and FullLine.lean'),
          ('(c)', 'where the hour of (3)(c) has not come: the explicit formula with no pole term, [T](3), in Schema/Field23/Psi/Formula.lean'),
          ('(d)', 'where it still has not come: the criterion, [T](4), in Schema/Field23/Psi/Criterion.lean'))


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


OPEN = rows('b831')[0]
assert OPEN['commit'].startswith('e03fedc2') and OPEN['at'] == '2026-12-18T04:30:00Z', OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    rec830=span('b830', 33, 38),     # b830's record close: the commit that carried its close tool (f1041526) to its closing page (7a7d7dde), its price, root, scans, mend and its root's wait inside
    rtool830=span('b830', 27, 28),   # b830's route check tool and prints tool committed (3c6c86c4 to bcec3a7d)
    check830=span('b830', 28, 29),   # b830's route check, files differing and prints (bcec3a7d to f007e90e)
    ltool830=span('b830', 29, 30),   # b830's ledger tool carried (f007e90e to 960b3b25)
    ledger830=span('b830', 30, 32),  # b830's ledger line written, pushed and read back (960b3b25 to 8e161e74)
    ctool830=span('b830', 32, 33),   # b830's close and remote-heads reader carried (8e161e74 to f1041526)
    build830=span('b830', 10, 27),   # b830's build: its step zero's last commit (46c6c241) to its group (d)'s read (3c6c86c4)
    disp830=span('b830', 13, 14),    # b830's dispatch 1: its row before (c5560c59) to its read (65a10b51)
)
for k_, a_, b_ in (('rec830', 'f1041526', '7a7d7dde'), ('rtool830', '3c6c86c4', 'bcec3a7d'), ('check830', 'bcec3a7d', 'f007e90e'),
                   ('ltool830', 'f007e90e', '960b3b25'), ('ledger830', '960b3b25', '8e161e74'), ('ctool830', '8e161e74', 'f1041526'),
                   ('build830', '46c6c241', '3c6c86c4'), ('disp830', 'c5560c59', '65a10b51')):
    assert LIKE[k_]['ca'] == a_ and LIKE[k_]['cb'] == b_, (k_, LIKE[k_])
assert LIKE['rec830']['pb'] == 'closing', LIKE['rec830']
CL830 = io.open(os.path.join(D, 'b830_closing.txt'), encoding='utf-8').read().split(NL)
mw = re.search(r"the root`s wait (\d+) s \(([0-9.]+) h\), asked (\S+), answered (\S+), apart", CL830[5])
assert mw, CL830[5][:200]
W830 = (mw.group(3)[11:19], mw.group(4)[11:19], round(int(mw.group(1)) / 3600.0, 3))
_r830 = rows('b830')
assert t(_r830[32]['at']) < t(mw.group(3)) < t(mw.group(4)) < t(_r830[37]['at']), W830   # ### full stamps, b830's form
NS = subprocess.run(['git', '-C', 'D:/SIDE-explicit-formula', 'diff', '--numstat', 'dc7a3fed', '8ba2ccd0'], capture_output=True, text=True, check=True).stdout
B830 = [(int(a), p) for a, _, p in (l.split('\t') for l in NS.split(NL) if l.strip()) if p.endswith('.lean')]
assert len(B830) == 4 and all('/Schema/Field23/Psi/' in p for _, p in B830), B830
B830_LEAN_ADDED, B830_FILES = sum(a for a, _ in B830), len(B830)
CLOSE = round(LIKE['rec830']['h'] - W830[2], 2)
DELIVER = round(LIKE['rtool830']['h'] + LIKE['check830']['h'] + LIKE['ltool830']['h'] + LIKE['ledger830']['h'] + LIKE['ctool830']['h'], 2)
RATE830 = round(B830_LEAN_ADDED / LIKE['build830']['h'])
BUILD_FAST = round(NEW_LINES / RATE830, 2)
BUILD_SLOW = max(SEAT_BUILD, BUILD_FAST)
LO = round(SPENT + REST_SZ + BUILD_SLOW + DELIVER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
CLOSE_T = round(CEIL_TAKEN - CLOSE - DELIVER, 2)
LAST_BEGIN_T = min(LAST_BY, CLOSE_T)


def clock(h):
    return (T0 + DT.timedelta(hours=h)).isoformat()


L = []
L.append("b831 -- STEP ZERO, (R441)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)" % NOW.isoformat())
L.append('')
L.append("### written by tools/b831_price.py, committed before its run, from b830's step rows for the record close and the delivery of (5) and (7) ((3)(b)),")
L.append("### b830's root's wait read from its closing's line of the hours and set apart; b830's rows for the build; no run from source and no tag priced ((5)(iv));")
L.append("### its json data/b831_price.json written by the same run. An estimate is the seat's and printed so. THE OPENING ROW is the act's first step row,")
L.append("### relay %s at %sZ; every hour below counted from it, the root's wait and the hours paused at the author's word printed apart." % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('rec830', "b830's record close: the commit that carried its close tool, to its closing page (its price, root, scans, mend and its root's wait inside)"),
                ('rtool830', "b830's route check tool and prints tool committed before their run"),
                ('check830', "b830's route check, files differing and prints by name"),
                ('ltool830', "b830's ledger tool carried"),
                ('ledger830', "b830's ledger line written, pushed and read back"),
                ('ctool830', "b830's close and remote-heads reader carried"),
                ('build830', "b830's build: its step zero's last commit to its group (d)'s read, %d lines of Lean added in %d new files" % (B830_LEAN_ADDED, B830_FILES)),
                ('disp830', "b830's dispatch 1 with the restore on: its row before to its read (one group's dispatch)")):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append("  the root's wait inside b830's close: asked %sZ, answered %sZ, %.2f h (data/b830_closing.txt :6)" % W830)
L.append('')
L.append("## THE CLOSE, PRICED FIRST ((3)(b)), THE ROOT'S WAIT SET APART ((3)(a))")
L.append("  b830's %.2f h less its root's wait %.2f h = THE PRICE %.2f h" % (LIKE['rec830']['h'], W830[2], CLOSE))
L.append("  THE DELIVERY OF (5) AND (7): the route check's tool %.2f h + the route check, files differing and prints %.2f h + the ledger tool %.2f h + the ledger line %.2f h + the close and remote-heads tools %.2f h = %.2f h ; no run from source and no tag ((5)(iv))" % (
    LIKE['rtool830']['h'], LIKE['check830']['h'], LIKE['ltool830']['h'], LIKE['ledger830']['h'], LIKE['ctool830']['h'], DELIVER))
L.append('')
L.append("## THE BUILD, (4), IN THE RULING'S ORDER, NONE SKIPPED ((3)(c))")
for g, name in GROUPS:
    L.append("  group %s, %s" % (g, name))
L.append("  THE FASTER FIGURE: the seat's %d lines added at b830's measured %d lines an hour, %.2f h" % (NEW_LINES, RATE830, BUILD_FAST))
L.append("  THE SLOWER FIGURE, THE SEAT'S OWN: %.2f h for new mathematics written with no local compile and repaired by dispatch, each dispatch read in about %.2f h (b830's dispatch 1), printed so" % (SEAT_BUILD, LIKE['disp830']['h']))
L.append("  THE DISPATCHES: one a group with the restore on, a repair dispatch where one fails, no run from source; THE CAP %d (the worklist's MAX_DISPATCHES)" % DISPATCH_CAP)
L.append("  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat's %.2f h in the sum, printed so" % (SPENT, REST_SZ))
L.append('')
L.append("## THE CEILING AND THE HOURS ((R441)(3)(a)): 6 hours of the clock from the opening row, the root's wait apart, a pause at the author's word apart; the seat's table governs to 8")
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
L.append("### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (b830's, its root's wait apart) ; THE DELIVERY %.2f h ; THE BUILD %.2f TO %.2f h ; "
         "THE SUM %.2f h AGAINST 6 h ; THE CEILING %.2f h ; THE CLOSE BEGUN BY HOUR %.2f ; THE LAST GROUP BEGUN BY HOUR %.2f ; PAUSED 0.00 h ; THE DISPATCH CAP %d**" % (
             SPENT, CLOSE, DELIVER, BUILD_FAST, BUILD_SLOW, LO, CEIL_TAKEN, CLOSE_T, LAST_BEGIN_T, DISPATCH_CAP))
text = NL.join(L) + NL
assert '`' not in text, 'a backtick in the table'
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         root_waits=dict(b830=W830), close_record=dict(b830=CLOSE, price=CLOSE), deliver_h=DELIVER,
         close_begin_h=CLOSE_T, close_begin_at=clock(CLOSE_T) + 'Z', last_begin_h=LAST_BEGIN_T, last_begin_at=clock(LAST_BEGIN_T) + 'Z',
         new_lines=NEW_LINES, b830_lean_added=B830_LEAN_ADDED, rate830=RATE830, build_fast_h=BUILD_FAST, build_slow_h=BUILD_SLOW,
         rest_step_zero_h=REST_SZ, sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b831_price.txt', text), ('b831_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
elif sys.argv[1:] != ['dry']:
    sys.exit(__doc__)
