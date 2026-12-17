# -*- coding: utf-8 -*-
"""b829 step zero, (R439)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b825_price.py's form ((R439)(2)(dy): the tools of the last build act, b825, are this act's), set here to (R439)'s parts. THE RECORD
CLOSE is priced from b825's step rows ((3)(b): "from b825's step rows"), read by their rows' times and commits, never typed: from the ledger
line read back (a94a892c, row 43) to its closing page (8c3b5048, row 50), b825's root's wait read from its closing's line of the hours
(data/b825_closing.txt :6, 14409 s) and set apart as (3)(a) sets it, with the carry of its close tool and its mend (rows 33 to 35) added.
THE DELIVERY OF (5) AND (7) is priced from b825's rows for its like parts, with no run from source and no tag ((5)(iv)): the files differing
(rows 27 to 28), the prints by name read and compared (rows 36 to 39), the remote-heads reader (rows 31 to 32) and the ledger line written,
pushed and read back (rows 40 to 43); and the seat's figure for the route check's new tool of (5)(i) (ROUTE_CHECK_H, printed so). THE BUILD:
from b825's measured build in this kernel (its dispatch tool's commit, 6a53728b, row 11, to its group (b)'s read, 2b1be103, row 27; 672 lines
of Lean added in three new files, git diff v0.61 v0.62 less the print list) for the seat's estimate of this act's added lines (NEW_LINES,
printed so); and the seat's own slower figure for new mathematics written with no local compile and repaired by dispatch (SEAT_BUILD,
printed so). The census prices the three required groups at some 900 lines at a form ((3)(a)). THE LAST GROUP the act takes up is begun by
hour 4 ((3)(c)). The ceiling is 6 hours from the opening row; where the table's sum passes 6, the seat's table governs to 8 hours and no
further, with no miss entered for the difference ((3)(a)). THE HOUR THE CLOSE MUST BEGIN is printed: at it the act stops building where it
stands ((3)(c)). The clock stops while the root's question waits; no pause stands at this table, the hours paused printed 0. THE DISPATCH
CAP is the worklist's MAX_DISPATCHES (8), read here and printed. Writes data/b829_price.txt and data/b829_price.json, each whole, once
(mode x); `dry` writes nothing.

  python -X utf8 -u tools/b829_price.py dry|write
"""
import datetime as DT
import io
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
NL = '\n'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import b829_worklist as K  # noqa: E402
CEIL = 6.0
CEIL_MAX = 8.0
LAST_BY = 4.0
PAUSED = 0.0
DISPATCH_CAP = K.MAX_DISPATCHES
REST_SZ = 1.35     # ### the seat's figure for the rest of step zero: the price tool and table; the kernel route's control carried and the route with its version (b825's took 0.24 h, rows 7 to 8); the route read of (3)(f) over the census's six rows, ClassChar.lean whole, Chi/'s 23 files at their heads and statements with CountByIntegral.lean and ZeroConfig.lean whole, and tools/b564_generic_gen.py (the seat's 0.75 h, b825's route read 0.20 h over less); the list of (3)(d), the ferry scan, the intake, the read-first and the banks (b825's row 10, 0.12 h); the dispatch tool carried with its control (b825's rows 11 to 12, 0.10 h)
NEW_LINES = 800    # ### the seat's estimate of the Lean lines added: [T](1) psiLam and psiFn over the family's completed functions, entire, the functional equation, the series for Re s > 1, real on reals and the conjugation, with the control (about 250); [T](2) absTail, its convergence, the bound of psiA by the forms' counts, SignedEdge and the edge, the bound on |psiFn s - 1| and the two half-planes, with the control (about 250); [T](3) psiConfig over the zero set with the order of vanishing (about 150); [T](4) where the hours allow (about 150); printed so
SEAT_BUILD = 4.50  # ### the seat's own slower figure for the build: new mathematics written with no local compile, the family's continuation and bound read and their like stated again over a difference of two forms with absolute values, each group a dispatch with the restore on and a repair dispatch where it fails (b825's group (b) took four repairs), each dispatch read in about 0.30 h (b825's dispatch 1, rows 14 to 15), printed so
ROUTE_CHECK_H = 0.35   # ### the seat's figure for the route check's new tool of (5)(i): written, committed before its run, run and banked
B825_LEAN_ADDED, B825_FILES = 672, 3
GROUPS = (('(a)', 'the completed function psiLam and psiFn: entire, the functional equation, the series for Re s > 1, real on reals and the conjugation, with the control [T](5)(i), [T](1), in Schema/Field23/Psi/Completed.lean'),
          ('(b)', 'the edge and the two half-planes: absTail, its convergence, SignedEdge, an edge, the bound on |psiFn s - 1| beyond it and psiLam nonzero for Re s >= E and Re s <= 1 - E, with the control [T](5)(ii), [T](2), in Schema/Field23/Psi/Edge.lean'),
          ('(c)', 'the configuration of the zeros, none excluded: psiConfig E with the carrier the set where psiLam is 0 and the multiplicity the order of vanishing, membership exactly where psiLam s = 0, [T](3), in Schema/Field23/Psi/Config.lean'),
          ('(d)', 'where the hour of (3)(c) has not come: the series of the logarithmic derivative, [T](4), in Schema/Field23/Psi/LogDeriv.lean'))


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


OPEN = rows('b829')[0]
assert OPEN['commit'].startswith('b8a803a4') and OPEN['at'] == '2026-12-17T20:46:47Z', OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    rec825=span('b825', 43, 50),     # b825's record close: the ledger line read back (a94a892c) to its closing page (8c3b5048), its root's wait inside
    tool825=span('b825', 33, 35),    # b825's close tool carried and mended (923e622a to 01c1b3f7)
    diff825=span('b825', 27, 28),    # b825's files differing: its group (b)'s read (2b1be103) to the list banked (28942a98)
    prints825=span('b825', 36, 39),  # b825's prints: dispatch 6 read (db3ba545) to the comparison banked (03ca43cb)
    heads825=span('b825', 31, 32),   # b825's remote-heads reader carried (29df6a9d to f0b0e941)
    ledger825=span('b825', 40, 43),  # b825's ledger line: the tag (31df16f8) to the line read back (a94a892c)
    build825=span('b825', 11, 27),   # b825's build: its dispatch tool's commit (6a53728b) to its group (b)'s read (2b1be103)
    disp825=span('b825', 14, 15),    # b825's dispatch 1: its row before (21551be3) to its read (ba34c5a0)
)
for k_, a_, b_ in (('rec825', 'a94a892c', '8c3b5048'), ('tool825', '923e622a', '01c1b3f7'), ('diff825', '2b1be103', '28942a98'),
                   ('prints825', 'db3ba545', '03ca43cb'), ('heads825', '29df6a9d', 'f0b0e941'), ('ledger825', '31df16f8', 'a94a892c'),
                   ('build825', '6a53728b', '2b1be103'), ('disp825', '21551be3', 'ba34c5a0')):
    assert LIKE[k_]['ca'] == a_ and LIKE[k_]['cb'] == b_, (k_, LIKE[k_])
assert LIKE['rec825']['pb'] == 'closing', LIKE['rec825']
CL825 = io.open(os.path.join(D, 'b825_closing.txt'), encoding='utf-8').read().split(NL)
mw = re.search(r"the root`s wait (\d+) s \(([0-9.]+) h\), asked (\S+), answered (\S+), apart", CL825[5])
assert mw, CL825[5][:200]
W825 = (mw.group(3)[11:19], mw.group(4)[11:19], round(int(mw.group(1)) / 3600.0, 3))
assert LIKE['rec825']['at_a'] < W825[0] < W825[1] < LIKE['rec825']['at_b'], W825
CLOSE = round(LIKE['rec825']['h'] - W825[2] + LIKE['tool825']['h'], 2)
DELIVER = round(LIKE['diff825']['h'] + LIKE['prints825']['h'] + LIKE['heads825']['h'] + LIKE['ledger825']['h'] + ROUTE_CHECK_H, 2)
RATE825 = round(B825_LEAN_ADDED / LIKE['build825']['h'])
BUILD_FAST = round(NEW_LINES / RATE825, 2)
BUILD_SLOW = max(SEAT_BUILD, BUILD_FAST)
LO = round(SPENT + REST_SZ + BUILD_SLOW + DELIVER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
CLOSE_T = round(CEIL_TAKEN - CLOSE - DELIVER, 2)
LAST_BEGIN_T = min(LAST_BY, CLOSE_T)


def clock(h):
    return (T0 + DT.timedelta(hours=h)).isoformat()


L = []
L.append("b829 -- STEP ZERO, (R439)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)" % NOW.isoformat())
L.append('')
L.append("### written by tools/b829_price.py, committed before its run, from b825's step rows for the record close and the delivery of (5) and (7) ((3)(b)),")
L.append("### b825's root's wait read from its closing's line of the hours and set apart; b825's rows for the build; no run from source and no tag priced ((5)(iv));")
L.append("### its json data/b829_price.json written by the same run. An estimate is the seat's and printed so. THE OPENING ROW is the act's first step row,")
L.append("### relay %s at %sZ; every hour below counted from it, the root's wait and the hours paused at the author's word printed apart." % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('rec825', "b825's record close: the ledger line read back, to its closing page (its root's wait inside)"),
                ('tool825', "b825's close tool carried and mended before its run"),
                ('diff825', "b825's files differing from v0.61, after its last group's read"),
                ('prints825', "b825's prints by name read and compared, from its last dispatch's read"),
                ('heads825', "b825's remote-heads reader carried"),
                ('ledger825', "b825's ledger line written, pushed and read back (its tag's row the start)"),
                ('build825', "b825's build: its dispatch tool's commit to its group (b)'s read, %d lines of Lean added in %d new files" % (B825_LEAN_ADDED, B825_FILES)),
                ('disp825', "b825's dispatch 1 with the restore on: its row before to its read (one group's dispatch)")):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append("  the root's wait inside b825's close: asked %sZ, answered %sZ, %.2f h (data/b825_closing.txt :6)" % W825)
L.append('')
L.append("## THE CLOSE, PRICED FIRST ((3)(b)), THE ROOT'S WAIT SET APART ((3)(a))")
L.append("  b825's %.2f h less its root's wait %.2f h, with its close tool's %.2f h = THE PRICE %.2f h" % (LIKE['rec825']['h'], W825[2], LIKE['tool825']['h'], CLOSE))
L.append("  THE DELIVERY OF (5) AND (7): the files differing %.2f h + the prints %.2f h + the remote heads %.2f h + the ledger line %.2f h + the route check's tool, the seat's %.2f h = %.2f h ; no run from source and no tag ((5)(iv))" % (
    LIKE['diff825']['h'], LIKE['prints825']['h'], LIKE['heads825']['h'], LIKE['ledger825']['h'], ROUTE_CHECK_H, DELIVER))
L.append('')
L.append("## THE BUILD, (4), IN THE RULING'S ORDER, NONE SKIPPED ((3)(c))")
for g, name in GROUPS:
    L.append("  group %s, %s" % (g, name.replace('`', "'")))
L.append("  THE FASTER FIGURE: the seat's %d lines added at b825's measured %d lines an hour, %.2f h" % (NEW_LINES, RATE825, BUILD_FAST))
L.append("  THE SLOWER FIGURE, THE SEAT'S OWN: %.2f h for new mathematics written with no local compile and repaired by dispatch, each dispatch read in about %.2f h (b825's dispatch 1), printed so" % (SEAT_BUILD, LIKE['disp825']['h']))
L.append("  THE DISPATCHES: one a group with the restore on, a repair dispatch where one fails, no run from source; THE CAP %d (the worklist's MAX_DISPATCHES)" % DISPATCH_CAP)
L.append("  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat's %.2f h in the sum, printed so" % (SPENT, REST_SZ))
L.append('')
L.append("## THE CEILING AND THE HOURS ((R439)(3)(a)): 6 hours of the clock from the opening row, the root's wait apart, a pause at the author's word apart; the seat's table governs to 8")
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
L.append("## THE DISPATCH CAP: %d, set at step zero before any dispatch; in SIDE-explicit-formula alone ((14)); each group's dispatch with the restore on ((2)(dz)); no run from source ((5)(iv)); a dispatch past it is not sent, and the act goes on by (3)(c)" % DISPATCH_CAP)
L.append('')
L.append("### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (b825's, its root's wait apart) ; THE DELIVERY %.2f h ; THE BUILD %.2f TO %.2f h ; "
         "THE SUM %.2f h AGAINST 6 h ; THE CEILING %.2f h ; THE CLOSE BEGUN BY HOUR %.2f ; THE LAST GROUP BEGUN BY HOUR %.2f ; PAUSED 0.00 h ; THE DISPATCH CAP %d**" % (
             SPENT, CLOSE, DELIVER, BUILD_FAST, BUILD_SLOW, LO, CEIL_TAKEN, CLOSE_T, LAST_BEGIN_T, DISPATCH_CAP))
text = NL.join(L) + NL
assert '`' not in text, 'a backtick in the table'
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         root_waits=dict(b825=W825), close_record=dict(b825=CLOSE, price=CLOSE), deliver_h=DELIVER, route_check_h=ROUTE_CHECK_H,
         close_begin_h=CLOSE_T, close_begin_at=clock(CLOSE_T) + 'Z', last_begin_h=LAST_BEGIN_T, last_begin_at=clock(LAST_BEGIN_T) + 'Z',
         new_lines=NEW_LINES, rate825=RATE825, build_fast_h=BUILD_FAST, build_slow_h=BUILD_SLOW, rest_step_zero_h=REST_SZ, sum_h=LO,
         dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b829_price.txt', text), ('b829_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
elif sys.argv[1:] != ['dry']:
    sys.exit(__doc__)
