# -*- coding: utf-8 -*-
"""b841 step zero, (R451)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b840_price.py's frame, its rows set to (R451)'s parts. THE CLOSE is priced first, from the step rows of the last Lean act at this
kernel ((3)(b)): b793, which dispatched SIDE-lv-conservation and cut its tag v0.18.0, its rows 42 to 51 (its close tool carried and set to
its closing page) less its root's wait (rows 46 to 47, the question banked and the answer banked). THE BUILD is priced from b829's rows, the
form (2) names for a build on a branch with a route check: the rest of step zero from its price table to its read-first and route-read
banks (rows 5 to 9: the kernel route, the dispatch tool, the controls, the route read), each group from its commit to its dispatch read
green (rows 9 to 12, 12 to 15, 15 to 18), the route check, the files differing, the prints and the ledger line (rows 27 to 31). Each group
of this act is scaled by the seat's figure, printed: the groups of b829 were statements of a compiled series whose proofs the act wrote in
one pass; this act's (4)(a) and (4)(b) are a proof the navigator has not compiled, 300 to 700 lines by the navigator's guess (N4), the
seat's scale 3 for each and 1.5 for the controls of (4)(c). Each dispatch of this kernel returned inside seven minutes at b793 (its
closing :110). THE RUN FROM SOURCE of (6) with the restore off is printed from b832's (rows 8 to 19, a run of SIDE-explicit-formula sent and
read KERNEL), apart: it is sent as soon as its readings stand and is not waited on ((6)); where it is out at the hour the close must begin,
the act closes with it named as out. The like rows are read from the step banks by their two rows' times and commits, never typed. Where the
sum passes 5 hours, the sum is the ceiling, to 6 hours and no further, and no miss is entered for the difference ((3)(a)). The root's wait
is set apart; a pause the author asks for stops the clock; none stands at this table, the hours paused printed 0. The dispatch cap is the
worklist's, printed with its parts. Writes data/b841_price.txt and data/b841_price.json, each whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b841_price.py dry|write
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
LAST_GROUP_BY = 3.0
PAUSED = 0.0
SCALE_A = 3.0      # ### the seat's figure: [T](1) and [T](3), Steps 1 to 3 of the page proof, against a group of b829's written in one pass
SCALE_B = 3.0      # ### the seat's figure: [T](2), Steps 4 and 5, the Mellin step the navigator is least sure of (N2)
SCALE_C = 1.5      # ### the seat's figure: the two controls of [T](4)
DISPATCH_CAP = 10  # ### tools/b841_worklist.py MAX_DISPATCHES: (4)(a) 3, (4)(b) 3, (4)(c) 2, the run from source 1, one repeat of it 1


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


OPEN = rows('b841')[0]
assert OPEN['commit'].startswith('d5345d6c'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    rest829=span('b829', 5, 9),       # b829's step zero from its price table to its read-first and route-read banks
    grpa829=span('b829', 9, 12),      # b829's group a: written, the row before its dispatch, read green
    grpb829=span('b829', 12, 15),     # b829's group b
    grpc829=span('b829', 15, 18),     # b829's group c
    chk829=span('b829', 27, 31),      # b829's route check, files differing, prints by name and ledger line, its step rows
    rec793=span('b793', 42, 51),      # b793's close tool carried and set, to its closing page, the root's wait inside
    wait793=span('b793', 46, 47),     # b793's root question banked to its answer banked
    run832=span('b832', 8, 19),       # b832's run from source with the restore off, sent to read KERNEL
)
CHK = (('rest829', '09589171', '85bae407'), ('grpa829', '85bae407', '43d03ad9'), ('grpb829', '43d03ad9', 'f9c4441a'),
       ('grpc829', 'f9c4441a', '2377082d'), ('chk829', '1e0cc33e', 'eaf6ca7c'), ('rec793', 'eb74fe16', '9d52a44a'),
       ('wait793', 'eac36d76', 'b1253a2c'), ('run832', '1a7773d7', '5317194a'))
for k, a_, b_ in CHK:
    assert LIKE[k]['ca'] == a_ and LIKE[k]['cb'] == b_, (k, LIKE[k])
CLOSE = round(LIKE['rec793']['hx'] - LIKE['wait793']['hx'], 2)
REST_SZ = round(LIKE['rest829']['hx'], 2)
GA = round(SCALE_A * LIKE['grpa829']['hx'], 2)
GB = round(SCALE_B * LIKE['grpb829']['hx'], 2)
GC = round(SCALE_C * LIKE['grpc829']['hx'], 2)
CHECK = round(LIKE['chk829']['hx'], 2)
RUN = round(LIKE['run832']['hx'], 2)
SZ = round(SPENT + REST_SZ, 2)
GC_BEGIN = round(SZ + GA + GB, 2)
LO = round(SZ + GA + GB + GC + CHECK + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
LAST_BEGIN = min(LAST_GROUP_BY, BEGIN_CLOSE)
RUN_SENT = round(SZ + GA + GB + CHECK, 2)
RUN_BACK = round(RUN_SENT + RUN, 2)
L = []
L.append('b841 -- STEP ZERO, (R451)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b841_price.py, committed before its run, from the step rows of b793 (the close, (3)(b)), b829 (the build on a branch with a route check)')
L.append('### and b832 (a run from source with the restore off); its json data/b841_price.json written by the same run. An estimate is the seat`s and printed so.')
L.append('### THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it, the root`s wait and the hours paused at the author`s word' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('rest829', 'b829`s step zero from its price table to its read-first and route-read banks'),
                ('grpa829', 'b829`s group a, written, its dispatch row and its dispatch read green'),
                ('grpb829', 'b829`s group b, likewise'),
                ('grpc829', 'b829`s group c, likewise'),
                ('chk829', 'b829`s route check, files differing, prints by name and ledger line'),
                ('rec793', 'b793`s close tool carried and set, to its closing page, the root`s wait inside'),
                ('wait793', 'b793`s root question banked to its answer banked'),
                ('run832', 'b832`s run from source with the restore off, sent to read KERNEL (SIDE-explicit-formula)')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): b793`s, the last Lean act at this kernel, its root`s wait apart; the root`s question before the closing page ((14))')
L.append('  b793: %.2f h less its root`s wait of %.2f h = %.2f h, THE PRICE (its close tool`s setting inside, set at this act at step zero)' % (LIKE['rec793']['h'], LIKE['wait793']['h'], CLOSE))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(c): STEP ZERO, (4)(a), (4)(b), (4)(c), (5), (6), (9), THE CLOSE')
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST %.2f h, b829`s (the kernel route and its control, the tools of (2)(fi) carried and run dry, the route read of (3)(f), the read-first bank)' % (SPENT, REST_SZ))
L.append('  (4)(a) C1  THE PREMISE AND THE BOUND, [T](1) and [T](3), one commit and one dispatch with the restore on, read | %.2f h: b829`s group a (%.2f h) by the seat`s %.1f' % (GA, LIKE['grpa829']['h'], SCALE_A))
L.append('  (4)(b) C2  THE DETERMINATION, [T](2) | %.2f h: b829`s group b (%.2f h) by the seat`s %.1f' % (GB, LIKE['grpb829']['h'], SCALE_B))
L.append('  (4)(c) C2  THE TWO CONTROLS, [T](4), begun where the hour of (3)(c) has not come | %.2f h: b829`s group c (%.2f h) by the seat`s %.1f ; BEGUN, AS PRICED, AT HOUR %.2f ; THE RULING`S HOUR %.2f, %s' % (
    GC, LIKE['grpc829']['h'], SCALE_C, GC_BEGIN, LAST_BEGIN, at(LAST_BEGIN)))
L.append('  (5), (9) C3  THE ROUTE CHECK, THE FILES DIFFERING, THE PRINTS BY NAME, THE LEDGER LINE | %.2f h: b829`s' % CHECK)
L.append('  (6)    C3  THE RUN FROM SOURCE WITH THE RESTORE OFF, sent when the readings of (6) stand (as priced, hour %.2f), NOT WAITED ON: b832`s took %.2f h, so it returns, as priced, at hour %.2f -- %s' % (
    RUN_SENT, LIKE['run832']['h'], RUN_BACK, 'INSIDE THE CLOSE`S HOUR' if RUN_BACK <= BEGIN_CLOSE else 'AFTER THE HOUR THE CLOSE MUST BEGIN: AS PRICED, THE RUN IS NAMED AS OUT AND THE PAPERS ACT CUTS THE TAG BY (6)'))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R451)(3)(a), (b), (c)): 5 hours of the clock from the opening row, the root`s wait apart, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 5 hours end at %s with no pause and the root`s wait apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + (4)(a) %.2f + (4)(b) %.2f + (4)(c) %.2f + (5) and (9) %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    SZ, GA, GB, GC, CHECK, CLOSE, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 6 HOURS ((3)(a)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, to %s' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and the root`s wait apart; a pause or a wait moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE SHARES ((3)(c)): STEP ZERO WHOLE BEFORE COMPONENT 1 ; THE GROUPS IN THE ORDER OF (4) ; THE LAST GROUP THE ACT TAKES UP BEGUN BY HOUR %.2f, %s (the ruling`s hour 3 or the close`s hour %.2f, whichever is sooner); '
         'at the hour the close must begin the act stops building where it stands, the last green dispatch`s holding standing on the branch' % (LAST_BEGIN, at(LAST_BEGIN), BEGIN_CLOSE))
L.append('')
L.append('## THE DISPATCH CAP ((4), (6)): %d, the worklist`s: (4)(a) 3, (4)(b) 3, (4)(c) 2, each with the restore on ; the run from source of (6) with the restore off 1 and one repeat of it 1' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (b793`s, the root`s wait apart), BEGUN BY HOUR %.2f ; '
         'THE LAST GROUP BEGUN BY HOUR %.2f (PRICED AT %.2f) ; THE SUM %.2f h AGAINST 5 h ; THE CEILING %.2f h ; THE RUN FROM SOURCE AS PRICED BACK AT HOUR %.2f ; THE ROOT`S WAIT APART ; PAUSED 0.00 h ; THE DISPATCH CAP %d**' % (
             SPENT, CLOSE, BEGIN_CLOSE, LAST_BEGIN, GC_BEGIN, LO, CEIL_TAKEN, RUN_BACK, DISPATCH_CAP))
text = NL.join(L) + NL
for v in LIKE.values():
    v.pop('hx')
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         close_record=dict(price=CLOSE, act='b793'), begin_close_h=BEGIN_CLOSE, last_group_begin_h=LAST_BEGIN, last_group_priced_h=GC_BEGIN,
         groups_h=dict(a=GA, b=GB, c=GC), check_h=CHECK, run_from_source=dict(sent_h=RUN_SENT, back_h=RUN_BACK, like_h=RUN),
         rest_sz_h=REST_SZ, scales=dict(a=SCALE_A, b=SCALE_B, c=SCALE_C), waits_apart=['root'], sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b841_price.txt', text), ('b841_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
