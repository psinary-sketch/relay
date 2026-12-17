# -*- coding: utf-8 -*-
"""b825 step zero, (R435)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b813_price.py's form ((R435)(2)(dm): the tools of the last build act, b813, are this act's), set here to (R435)'s parts. THE RECORD
CLOSE and THE DELIVERY IN THE KERNEL are priced from b813's step rows ((3)(b): "the close and the delivery in the kernel from b813's step
rows"), read by their rows' times and commits, never typed: the close from the papers pushed with the ledger line (2c044e70, row 35) to its
closing page (b276cb05, row 38), b813's root's wait read from its closing's line of the hours (data/b813_closing.txt :6, 8053 s) and set apart
as (3)(a) sets it; the delivery from its group (4)(c)'s read (92bad429, row 26) to the ledger line read back (2c044e70, row 35), its run from
source taken out and priced apart. THE RUN FROM SOURCE is priced from the record ((3)(a): "b813's and b810's completed runs, the seat reading
their banked times"): b813's ran 122.0 minutes (data/b813_closing.txt :23) over the 535 modules its table counted (data/b813_price.txt :20),
b810's 149.7 (data/b810_closing.txt :51) over 530 (:53); this act's commit holds three more modules than b813's, each run scaled by the
modules and the larger figure taken, printed so. THE BUILD: from b813's measured build in this kernel (its dispatch tool's commit, b4a26c5f,
row 10, to its group (4)(c)'s read, 92bad429, row 26; 621 lines of Lean added in five new files, git diff v0.60 v0.61) for the seat's
estimate of this act's added lines (NEW_LINES, printed so); and the seat's own slower figure for new mathematics written with no local
compile and repaired by dispatch (SEAT_BUILD, printed so). THE CENSUS of (4)(c) is priced by the seat (CENSUS_H, printed so) and worked
while a dispatch or the run from source is out ((3)(c)); it is begun by hour 3, or by the hour of (3)(b) where that is sooner. THE HOUR THE
RUN FROM SOURCE MUST BE SENT ((3)(b)) is printed. The ceiling is 7 hours from the opening row; where the table's sum passes 7, the seat's
table governs to 9 hours and no further, with no miss entered for the difference ((3)(a)). The clock stops while the root's question waits;
no pause stands at this table, the hours paused printed 0. THE DISPATCH CAP is the worklist's MAX_DISPATCHES (8), read here and printed.
Writes data/b825_price.txt and data/b825_price.json, each whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b825_price.py dry|write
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
import b825_worklist as K  # noqa: E402
CEIL = 7.0
CEIL_MAX = 9.0
LAST_BY = 3.0
PAUSED = 0.0
DISPATCH_CAP = K.MAX_DISPATCHES
REST_SZ = 0.75     # ### the seat's figure for the rest of step zero: the kernel route's control carried and the route with its version (b813's took 0.23 h, rows 6 to 8), the list of (3)(d), the route read of (3)(f) with its Mathlib search already made, the ferry scan, the intake, the read-first and the banks (b813's row 9 took 0.16 h), the dispatch tool and the comparison carried (b813's rows 10 and 11, 0.06 h)
NEW_LINES = 750    # ### the seat's estimate of the Lean lines added: [T](1) the second form's counts at 2, 3, 4, 6 and 8 by the identity 8Q = (4x+y)^2 + 23y^2, psiA's values, lc psiA at 2, 3, 4, 6 and 8 and the statements of (c) and (d) (about 300); [T](2) the duplication of the digamma function from Mathlib's Complex.Gamma_mul_Gamma_add_half by logarithmic derivatives (about 150), the brackets, the two integrals and the two series with field23_rhs_fam and its corollaries (about 300); printed so
SEAT_BUILD = 3.00  # ### the seat's own slower figure for the build: new mathematics written with no local compile, five build dispatches or fewer beside the one run from source (two groups, a repair of each, one more), each read about 0.11 h (b813's dispatch 2, rows 16 to 17), printed so
CENSUS_H = 1.50    # ### the seat's figure for the census of (4)(c): the tool written and committed (about 0.3 h), its control, the rows read and entered by the seat over some 7,200 lines of 34 Fam files and the files of the closure between FamShape and Criterion (about 1.2 h), worked while a dispatch or the run from source is out; printed so, and not added to the sum where it falls inside the run from source
MODULES_B810, MODULES_B813, MODULES_NEW = 530, 535, 3
B813_LEAN_ADDED, B813_FILES = 621, 5
GROUPS = (('(a)', 'the class character`s coefficients: psiA, its values at 1, 2, 3, 4, 6 and 8, lc psiA at 2, 3, 4 and 8, multiplicative at the pair 2 and 3 where the control is not, the one statement beside the field and the control, [T](1), in Schema/Field23/ClassChar.lean'),
          ('(b)', 'the field`s arithmetic side in the family`s form: the duplication of the digamma function (Schema/Field23/Duplication.lean), the brackets, the archimedean and prime terms and field23_rhs_fam with its corollary and the one-sign statement (Schema/Field23/FamSide.lean), [T](2)'),
          ('(c)', 'the census of the chain for the criterion at L(s, psi), a bank and no Lean, [T](3)'))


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


OPEN = rows('b825')[0]
assert OPEN['commit'].startswith('285066e8') and OPEN['at'] == '2026-12-17T03:24:39Z', OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    rec813=span('b813', 35, 38),     # b813's record close: the papers pushed with the ledger line (2c044e70) to its closing page (b276cb05)
    del813=span('b813', 26, 35),     # b813's delivery in the kernel: its group (4)(c)'s read (92bad429) to the ledger line read back (2c044e70)
    build813=span('b813', 10, 26),   # b813's build: its dispatch tool's commit (b4a26c5f) to its group (4)(c)'s read (92bad429)
    disp813=span('b813', 16, 17),    # b813's dispatch 2: its row before (03c4360e) to its read (09514962)
)
assert LIKE['rec813']['ca'] == '2c044e70' and LIKE['rec813']['cb'] == 'b276cb05' and LIKE['rec813']['pb'] == 'closing', LIKE['rec813']
assert LIKE['del813']['ca'] == '92bad429' and LIKE['del813']['cb'] == '2c044e70', LIKE['del813']
assert LIKE['build813']['ca'] == 'b4a26c5f' and LIKE['build813']['cb'] == '92bad429', LIKE['build813']
assert LIKE['disp813']['ca'] == '03c4360e' and LIKE['disp813']['cb'] == '09514962', LIKE['disp813']
CL813 = io.open(os.path.join(D, 'b813_closing.txt'), encoding='utf-8').read().split(NL)
mw = re.search(r"the root`s wait (\d+) s \(([0-9.]+) h\), asked (\S+), answered (\S+), apart", CL813[5])
assert mw, CL813[5][:200]
W813 = (mw.group(3)[11:19], mw.group(4)[11:19], round(int(mw.group(1)) / 3600.0, 3))
assert LIKE['rec813']['at_a'] < W813[0] < W813[1] < LIKE['rec813']['at_b'], W813
ms = re.search(r'dispatch 5, source, at 9644ae03, run (\d+), sent (\S+), the restore off: verdict KERNEL, build exit 0, .*? build ([0-9.]+) min, run ([0-9.]+) min, read (\S+)', CL813[22])
assert ms, CL813[22][:200]
RUN813_ID, RUN813_SENT, BUILD813_MIN, RUN813_MIN, RUN813_READ = ms.group(1), ms.group(2), float(ms.group(3)), float(ms.group(4)), ms.group(5)
assert (BUILD813_MIN, RUN813_MIN) == (118.8, 122.0), (BUILD813_MIN, RUN813_MIN)
SRC813_H = round((t(RUN813_READ) - t(RUN813_SENT)).total_seconds() / 3600.0, 3)
PT813 = io.open(os.path.join(D, 'b813_price.txt'), encoding='utf-8').read().split(NL)
assert 'scaled by 530 modules to 535' in PT813[19], PT813[19][:200]
CL810 = io.open(os.path.join(D, 'b810_closing.txt'), encoding='utf-8').read().split(NL)
m = re.search(r'dispatch 2, source, run (\d+), sent (\S+), the restore off.*?: KERNEL ; build exit 0 ; .*? ; build ([0-9.]+) min, run ([0-9.]+) min ; stops 0, restarts 0', CL810[50])
assert m, CL810[50][:200]
m2 = re.search(r'the closure of the target (\d+) modules', CL810[52])
assert m2 and int(m2.group(1)) == MODULES_B810, CL810[52][:200]
RUN810_ID, RUN810_SENT, BUILD810_MIN, RUN810_MIN = m.group(1), m.group(2), float(m.group(3)), float(m.group(4))
assert (BUILD810_MIN, RUN810_MIN) == (146.1, 149.7), (BUILD810_MIN, RUN810_MIN)
SOURCE813 = round(RUN813_MIN * (MODULES_B813 + MODULES_NEW) / MODULES_B813 / 60.0, 2)
SOURCE810 = round(RUN810_MIN * (MODULES_B813 + MODULES_NEW) / MODULES_B810 / 60.0, 2)
SOURCE = max(SOURCE813, SOURCE810)
CLOSE = round(LIKE['rec813']['h'] - W813[2], 2)
DELIVER_REST = round(LIKE['del813']['h'] - SRC813_H, 2)
DELIVER = round(DELIVER_REST + SOURCE, 2)
RATE813 = round(B813_LEAN_ADDED / LIKE['build813']['h'])
RATE802 = json.load(io.open(os.path.join(D, 'b808_price.json'), encoding='utf-8'))['rate802']
BUILD_FAST = round(NEW_LINES / max(RATE802, RATE813), 2)
BUILD_MID = round(NEW_LINES / min(RATE802, RATE813), 2)
BUILD_SLOW = max(SEAT_BUILD, BUILD_MID, BUILD_FAST)
LO = round(SPENT + REST_SZ + BUILD_SLOW + DELIVER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
SEND_T = round(CEIL_TAKEN - CLOSE - DELIVER, 2)
LAST_BEGIN_T = min(LAST_BY, SEND_T)
CENSUS_INSIDE = CENSUS_H <= SOURCE


def clock(h):
    return (T0 + DT.timedelta(hours=h)).isoformat()


L = []
L.append("b825 -- STEP ZERO, (R435)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)" % NOW.isoformat())
L.append('')
L.append("### written by tools/b825_price.py, committed before its run, from b813's step rows for the record close and the delivery in the kernel ((3)(b)),")
L.append("### b813's root's wait read from its closing's line of the hours and set apart, its run from source taken out of the delivery and priced apart from")
L.append("### b813's and b810's banked times (data/b813_closing.txt :23, data/b810_closing.txt :51 and :53, read by their lines); b813's rows and b802's rate for the build;")
L.append("### its json data/b825_price.json written by the same run. An estimate is the seat's and printed so. THE OPENING ROW is the act's first step row,")
L.append("### relay %s at %sZ; every hour below counted from it, the root's wait and the hours paused at the author's word printed apart." % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('rec813', "b813's record close: the papers pushed with the ledger line read back, to its closing page (its root's wait inside)"),
                ('del813', "b813's delivery in the kernel: its group (4)(c)'s read to the ledger line read back (the differ, the run from source, the prints, the tag, [L1])"),
                ('build813', "b813's build: its dispatch tool's commit to its group (4)(c)'s read, %d lines of Lean added in %d new files" % (B813_LEAN_ADDED, B813_FILES)),
                ('disp813', "b813's dispatch 2 with the restore on: its row before to its read (one group's dispatch)")):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append("  the root's wait inside b813's close: asked %sZ, answered %sZ, %.2f h (data/b813_closing.txt :6)" % W813)
L.append("  b813's run from source: run %s sent %s, read %s, the restore off, KERNEL, build %.1f min, run %.1f min, %.2f h sent to read, over %d modules (data/b813_closing.txt :23 ; data/b813_price.txt :20)" % (
    RUN813_ID, RUN813_SENT, RUN813_READ, BUILD813_MIN, RUN813_MIN, SRC813_H, MODULES_B813))
L.append("  b810's run from source: run %s sent %s, the restore off, KERNEL, build %.1f min, run %.1f min, stops 0, restarts 0, over %d modules (data/b810_closing.txt :51, :53)" % (
    RUN810_ID, RUN810_SENT, BUILD810_MIN, RUN810_MIN, MODULES_B810))
L.append('')
L.append("## THE CLOSE, PRICED FIRST ((3)(b)), THE ROOT'S WAIT SET APART ((3)(a))")
L.append("  b813's %.2f h less its root's wait %.2f h = THE PRICE %.2f h" % (LIKE['rec813']['h'], W813[2], CLOSE))
L.append("  THE RUN FROM SOURCE ((5)(ii)): b813's %.1f min scaled by %d modules to %d = %.2f h ; b810's %.1f min scaled by %d modules to %d = %.2f h ; THE LARGER TAKEN, %.2f h, the restore off, the workflow at main" % (
    RUN813_MIN, MODULES_B813, MODULES_B813 + MODULES_NEW, SOURCE813, RUN810_MIN, MODULES_B810, MODULES_B813 + MODULES_NEW, SOURCE810, SOURCE))
L.append("  THE DELIVERY AROUND IT ((5), (7)): b813's own %.2f h less its run from source %.2f h = %.2f h, the files differing from v0.61 printed, the prints by name read, the reads before the tag, the tag, main brought forward and the ledger line; with the run, %.2f h" % (
    LIKE['del813']['h'], SRC813_H, DELIVER_REST, DELIVER))
L.append("    THE HOUR THE RUN FROM SOURCE MUST BE SENT ((3)(b)), for the tag and the close to stand inside the ceiling taken: hour %.2f, %sZ (with no pause and the root's wait "
         "apart; each moves it by its own length)" % (SEND_T, clock(SEND_T)))
L.append("    AT THAT HOUR the act stops building where it stands; what the last dispatch that returned green holds is what the act sends to the run from source, by (5); a dispatch still out is read when it returns and printed, nothing built or tagged on it; a file not built green stays on the act's branch, named in the closing, merged nowhere; a census not whole at the hour the close must begin is banked as far as it stands, the files not reached named, and carried ((3)(c)).")
L.append('')
L.append("## THE BUILD AND THE CENSUS, (4), IN THE RULING'S ORDER")
for g, name in GROUPS:
    L.append("  group %s, %s" % (g, name.replace('`', "'")))
L.append("  THE FASTER FIGURE: the seat's %d lines added at the faster of b802's measured %d lines an hour and b813's %d, %.2f h" % (NEW_LINES, RATE802, RATE813, BUILD_FAST))
L.append("  THE MIDDLE FIGURE: the same lines at the slower of the two, %.2f h" % BUILD_MID)
L.append("  THE SLOWER FIGURE, THE SEAT'S OWN: %.2f h for new mathematics written with no local compile and repaired by dispatch, each dispatch read in about %.2f h (b813's dispatch 2), printed so" % (SEAT_BUILD, LIKE['disp813']['h']))
L.append("  THE CENSUS ((4)(c)): the seat's %.2f h, worked while a dispatch or the run from source is out ((3)(c)); %s" % (
    CENSUS_H, 'INSIDE THE RUN FROM SOURCE\'S %.2f h, so not added to the sum' % SOURCE if CENSUS_INSIDE else 'LONGER THAN THE RUN FROM SOURCE, the excess added'))
L.append("  THE DISPATCHES: one a group with the restore on, a repair dispatch where one fails, and the one run from source with the restore off, THE CAP %d (the worklist's MAX_DISPATCHES)" % DISPATCH_CAP)
L.append("  THE CENSUS BEGUN BY HOUR %.2f, %sZ: hour 3 or the hour of (b) %.2f, whichever is sooner ((3)(c))" % (LAST_BEGIN_T, clock(LAST_BEGIN_T), SEND_T))
L.append("  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat's %.2f h in the sum, printed so" % (SPENT, REST_SZ))
L.append('')
L.append("## THE CEILING AND THE HOURS ((R435)(3)(a)): 7 hours of the clock from the opening row, the root's wait apart, a pause at the author's word apart; the seat's table governs to 9")
L.append("  the opening row %sZ ; the 7 hours end at %sZ with no pause and no wait ; THE HOURS PAUSED TO THIS TABLE %.2f ; THE ROOT'S WAIT TO THIS TABLE 0.00" % (
    T0.isoformat(), clock(CEIL), PAUSED))
EXTRA = 0.0 if CENSUS_INSIDE else round(CENSUS_H - SOURCE, 2)
LO = round(LO + EXTRA, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
L.append('  THE SUM AT THE SLOWER FIGURE: step zero %.2f + %.2f + the build %.2f + the delivery %.2f + the close %.2f + the census beyond the run %.2f = %.2f h against %d h -> %s' % (
    SPENT, REST_SZ, BUILD_SLOW, DELIVER, CLOSE, EXTRA, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SEAT\'S TABLE GOVERNS TO 9 HOURS ((3)(a)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
SEND_T = round(CEIL_TAKEN - CLOSE - DELIVER, 2)
LAST_BEGIN_T = min(LAST_BY, SEND_T)
L.append('  THE CEILING TAKEN: %.2f h, ending at %sZ with no pause and no wait ; the run from source sent by hour %.2f, %sZ' % (CEIL_TAKEN, clock(CEIL_TAKEN), SEND_T, clock(SEND_T)))
L.append('')
L.append("## THE DISPATCH CAP: %d, set at step zero before any dispatch; in SIDE-explicit-formula alone ((14)); the groups' dispatches with the restore on, the run from source with it off ((5)); a dispatch past it is not sent, and the act goes on by (3)(c)" % DISPATCH_CAP)
L.append('')
L.append("### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (b813's, its root's wait apart) ; THE RUN FROM SOURCE %.2f h (the larger of b813's and b810's, scaled) ; "
         "THE DELIVERY %.2f h WITH IT ; THE RUN SENT BY HOUR %.2f ; THE CENSUS BEGUN BY HOUR %.2f, %.2f h ; THE BUILD %.2f TO %.2f h ; THE SUM %.2f h AGAINST 7 h ; "
         "THE CEILING %.2f h ; PAUSED 0.00 h ; THE DISPATCH CAP %d**" % (SPENT, CLOSE, SOURCE, DELIVER, SEND_T, LAST_BEGIN_T, CENSUS_H, BUILD_FAST, BUILD_SLOW, LO,
                                                                     CEIL_TAKEN, DISPATCH_CAP))
text = NL.join(L) + NL
assert '`' not in text, 'a backtick in the table'
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         root_waits=dict(b813=W813), close_record=dict(b813=CLOSE, price=CLOSE), source_h=SOURCE, source813_h=SOURCE813, source810_h=SOURCE810,
         deliver_rest_h=DELIVER_REST, deliver_h=DELIVER, send_source_h=SEND_T, send_source_at=clock(SEND_T) + 'Z', last_begin_h=LAST_BEGIN_T,
         last_begin_at=clock(LAST_BEGIN_T) + 'Z', new_lines=NEW_LINES, rate813=RATE813, rate802=RATE802, census_h=CENSUS_H,
         build_fast_h=BUILD_FAST, build_mid_h=BUILD_MID, build_slow_h=BUILD_SLOW, rest_step_zero_h=REST_SZ, sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b825_price.txt', text), ('b825_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
elif sys.argv[1:] != ['dry']:
    sys.exit(__doc__)
