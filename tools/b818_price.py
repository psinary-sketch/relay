# -*- coding: utf-8 -*-
"""b818 step zero, (R428)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b817_price.py's form, its rows set to (R428)'s parts, priced as (3)(a) and (b) name, from b793's and b817's step rows: b793, the model
of this act ((R428)'s ferry), for the print tool carried and set, the read of the twelve other kernels, a dispatch at a tag's commit read to
its print (its SIDE-simplicity, rows 33 to 36, data/b793_events.txt (31)), a build at the seat (its SIDE-compression, rows 29 to 32) and a
banked print read and copied (its SIDE-fano-darkness, rows 30 to 31); b817 for a table read from the gated repository's map (its plan,
rows 16 to 19) and for the ledger line (rows 19 to 23). THE RECORD CLOSE is priced from b817's own rows and b793's, each with its root's
wait apart; the larger is the price, the record having shown prices low (data/b810_misses.txt (1)), and the hour the close must begin is
printed. The like rows are read from the acts' step banks by their two rows' times and commits, never typed; each figure the seat sets is
printed as the seat's, beside the rows it rests on. This act sends ten dispatches at most, each read to its print: the dispatches are
b793's one dispatch at a tag's commit times the ten, printed so, though they may stand out together ((2)(cs)). The shares of (3)(c) are
the ruling's: the list of (4) banked inside the half hour that follows step zero, the last kernel of (5) begun by hour 2, the table of (7)
begun by the hour at which the close must begin, less a quarter hour. Where the table's sum passes 4 hours, the sum is the ceiling, to
6 hours and no further, and no miss is entered for the difference ((3)(b)). A pause the author asks for stops the clock ((3)(a)); none
stands at this table, and the hours paused are printed 0. The dispatch cap 10 ((15)). Writes data/b818_price.txt and
data/b818_price.json, each whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b818_price.py dry|write
"""
import datetime as DT
import io
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
NL = '\n'
CEIL = 4.0
CEIL_MAX = 6.0
LIST_AFTER_SZ = 0.5
LAST_KERNEL_BY = 2.0
TABLE_LEAD = 0.25
PAUSED = 0.0
NDISPATCH = 10
ROOT_WAIT = dict(b817=198,    # ### data/b817_put_1.json and data/b817_closing.txt: asked 03:00:22Z, answered 03:03:40Z, 198 s, apart
                 b793=694)    # ### data/b793_author_answers.txt :3 and :7: asked 13:01:10.086Z, answered 13:12:44.539Z, 694 s, apart


def rows(act):
    return json.load(io.open(os.path.join(D, '%s_steps.json' % act), encoding='utf-8'))['rows']


def t(s):
    return DT.datetime.strptime(s[:19], '%Y-%m-%dT%H:%M:%S')


def span(act, a, b):
    r = rows(act)
    x, y = r[a - 1], r[b - 1]
    h = (t(y['at']) - t(x['at'])).total_seconds() / 3600.0
    return dict(act=act, a=a, b=b, at_a=x['at'][11:19], at_b=y['at'][11:19], ca=x['commit'][:8], cb=y['commit'][:8], h=round(h, 2),
                hx=h, pa=x.get('phase'), pb=y.get('phase'))


def show(s):
    return '%s rows %d to %d, %s to %s, %.2f h (%s to %s)' % (s['act'], s['a'], s['b'], s['at_a'], s['at_b'], s['h'], s['ca'], s['cb'])


OPEN = rows('b818')[0]
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    sz817=span('b817', 1, 4),        # b817's step zero, the opening row to its last step-zero commit
    ptool793=span('b793', 14, 16),   # b793's prints tool of its clauses 5 d and 6 carried and committed, with its one mend, before any run
    twelve793=span('b793', 37, 38),  # b793's read of the twelve other kernels by its clause 6 d, 25 cited names, with the tool's mend before it
    disp793=span('b793', 33, 36),    # b793's dispatch at a tag's commit, SIDE-simplicity: the row before the send, the send, the print read and banked
    build793=span('b793', 29, 32),   # b793's build of SIDE-compression at the seat: the build files committed, the print read and banked
    copy793=span('b793', 30, 31),    # b793's SIDE-fano-darkness read by its clause 6 a, the tag at the remote and its five prints copied from the b783 bank
    table817=span('b817', 16, 19),   # b817's plan, a table read from the gated repository's map and the kernels, its tool written new and run
    ledger817=span('b817', 19, 23),  # b817's ERRATA and ledger-line tools to their banks for the papers read back
    rec817=span('b817', 25, 29),     # b817's record close: its close tool committed (303a01c2) to its closing page (176f5fc6), the root's wait inside
    rec793=span('b793', 42, 51),     # b793's record close: its close tool committed (eb74fe16) to its closing page (9d52a44a), the root's wait inside
)
assert LIKE['sz817']['ca'] == '8396ea4c' and LIKE['sz817']['cb'] == '2e2517c6', LIKE['sz817']
assert LIKE['ptool793']['ca'] == '5f02669d' and LIKE['ptool793']['cb'] == '9089dcfd', LIKE['ptool793']
assert LIKE['twelve793']['ca'] == '1fb91dae' and LIKE['twelve793']['cb'] == '8ecbe997', LIKE['twelve793']
assert LIKE['disp793']['ca'] == 'c79dafc2' and LIKE['disp793']['cb'] == '1cd1f6ff', LIKE['disp793']
assert LIKE['build793']['ca'] == '3722e99a' and LIKE['build793']['cb'] == '7742f271', LIKE['build793']
assert LIKE['copy793']['ca'] == 'a0c8b8dd' and LIKE['copy793']['cb'] == '32a1b4ac', LIKE['copy793']
assert LIKE['table817']['ca'] == 'ca6330ce' and LIKE['table817']['cb'] == '66f1efec', LIKE['table817']
assert LIKE['ledger817']['ca'] == '66f1efec' and LIKE['ledger817']['cb'] == '8472770f', LIKE['ledger817']
assert LIKE['rec817']['ca'] == '303a01c2' and LIKE['rec817']['cb'] == '176f5fc6', LIKE['rec817']
assert LIKE['rec793']['ca'] == 'eb74fe16' and LIKE['rec793']['cb'] == '9d52a44a', LIKE['rec793']
CLOSES = dict(
    b817=round(LIKE['rec817']['hx'] - ROOT_WAIT['b817'] / 3600.0, 2),
    b793=round(LIKE['rec793']['hx'] - ROOT_WAIT['b793'] / 3600.0, 2),
)
CLOSE_ACT = max(CLOSES, key=lambda k: CLOSES[k])
CLOSE = CLOSES[CLOSE_ACT]
BEGIN_CLOSE = round(CEIL - CLOSE, 2)
TABLE_BEGIN = round(BEGIN_CLOSE - TABLE_LEAD, 2)
LIST = round(LIKE['ptool793']['hx'] + LIKE['twelve793']['hx'] + 0.15, 2)     # the print tool carried and set, the read of the list, with the seat's 0.15 h for the builder's check mode and the three differences
CONTROLS = 0.10                                                               # the seat's figure for the print tool's three controls of (2)(cr)
DISPATCHES = round(max(LIKE['disp793']['hx'], 0.05) * NDISPATCH, 2)          # b793's one dispatch at a tag's commit, row to print, times the ten
BUILD = round(LIKE['build793']['hx'], 2)                                       # b793's build at the seat, for SIDE-meta's
FROB = round(LIKE['copy793']['hx'] + 0.05, 2)                                  # b793's banked print read and copied, with the seat's 0.05 h for the files between the tag and the branch
READS6 = round(LIKE['copy793']['hx'] * 3 + 0.10, 2)                            # b793's copy times the three kernels of (6)(a), with the seat's 0.10 h for the two rows of (6)(b)
TABLE = round(LIKE['table817']['hx'], 2)                                       # b817's plan read from the map, for the table of (7)
LEDGER = round(LIKE['ledger817']['hx'], 2)                                     # b817's ledger line and ERRATA lines, for the one ledger line of (9)
REST_SZ = 0.20        # the seat's figure for the rest of step zero: the list of (3)(d), the ferry scan, the intake, the misses, the read-first and step-zero banks, the events, the push
DISPATCH_CAP = NDISPATCH
LAST_KERNEL_BEGIN = min(LAST_KERNEL_BY, BEGIN_CLOSE)
L = []
L.append('b818 -- STEP ZERO, (R428)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b818_price.py, committed before its run, from b793`s and b817`s step rows ((3)(a), (b)); its json data/b818_price.json')
L.append('### written by the same run. An estimate is the seat`s and printed so. No figure of the navigator`s workspace enters this table.')
L.append('### THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it, the root`s wait and the hours paused at' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('sz817', 'b817`s step zero, the opening row to its last step-zero commit'),
                ('ptool793', 'b793`s prints tool carried and committed with its one mend, before any run'),
                ('twelve793', 'b793`s read of the twelve other kernels by its clause 6 d, 25 cited names'),
                ('disp793', 'b793`s dispatch at a tag`s commit in SIDE-simplicity, the row before the send to the print banked'),
                ('build793', 'b793`s build of SIDE-compression at the seat, the build files committed to the print banked'),
                ('copy793', 'b793`s SIDE-fano-darkness read at its tag and its banked prints copied'),
                ('table817', 'b817`s plan, a table read from the gated repository`s map and the kernels, its tool written new and run'),
                ('ledger817', 'b817`s ledger-line and ERRATA tools to their banks read back'),
                ('rec817', 'b817`s record close, its close tool committed to its closing page, the root`s wait inside it'),
                ('rec793', 'b793`s record close, its close tool committed to its closing page, the root`s wait inside it')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): each act`s record close with its root`s wait apart; the larger the price')
L.append('  b817: %.2f h less its root`s wait of %d s = %.2f h' % (LIKE['rec817']['h'], ROOT_WAIT['b817'], CLOSES['b817']))
L.append('  b793: %.2f h less its root`s wait of %d s = %.2f h' % (LIKE['rec793']['h'], ROOT_WAIT['b793'], CLOSES['b793']))
L.append('  THE RECORD CLOSE: %.2f h, %s`s, THE PRICE' % (CLOSE, CLOSE_ACT))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside %d hours: hour %.2f, %sZ (with no pause and the root`s wait apart; a pause moves it by its own length)' % (
    CEIL, BEGIN_CLOSE, (T0 + DT.timedelta(hours=BEGIN_CLOSE)).isoformat()))
L.append('')
L.append('## THE PARTS AND THE SHARES OF (3)(c), THE RULING`S')
L.append('  (4)    C1  THE LIST by the builder`s check mode with its three differences, the print tool carried and set | inside the %.1f h after step zero`s last commit | %.2f h: %s, %s, with the seat`s 0.15 h' % (
    LIST_AFTER_SZ, LIST, show(LIKE['ptool793']), show(LIKE['twelve793'])))
L.append('  (2)(cr) C1 THE PRINT TOOL`S THREE CONTROLS | %.2f h, the seat`s figure' % CONTROLS)
L.append('  (5)(a)(b) C2 THE TEN DISPATCHES at the tags` commits, each row committed and pushed before its send, each run read to its print | %.2f h: b793`s one (%.2f h, read at no less than 0.05) times the %d ; '
         'THE LAST KERNEL BEGUN BY HOUR %.2f, %sZ' % (DISPATCHES, LIKE['disp793']['h'], NDISPATCH, LAST_KERNEL_BEGIN, (T0 + DT.timedelta(hours=LAST_KERNEL_BEGIN)).isoformat()))
L.append('  (5)(c) C2  SIDE-meta BUILT AT THE SEAT outside every tracked tree, its one name printed | %.2f h: %s' % (BUILD, show(LIKE['build793'])))
L.append('  (5)(d) C2  SIDE-frobenius`S TAG AND BRANCH READ AND ITS BANKED RUN`S FIVE LINES | %.2f h: %s, with the seat`s 0.05 h' % (FROB, show(LIKE['copy793'])))
L.append('  (6)    C3  THE SEVEN LINES OF (6)(a) READ AT THEIR TAGS AND THE TWO ROWS OF (6)(b) | %.2f h: b793`s copy (%.2f h) times the three, with the seat`s 0.10 h' % (READS6, LIKE['copy793']['h']))
L.append('  (7)    C3  THE TABLE FOR THE LAST EDITIONS | %.2f h: %s ; BEGUN BY HOUR %.2f, %sZ (the close`s hour less a quarter hour)' % (
    TABLE, show(LIKE['table817']), TABLE_BEGIN, (T0 + DT.timedelta(hours=TABLE_BEGIN)).isoformat()))
L.append('  (9)    C3  THE LEDGER LINE [L1], READ BACK | %.2f h: %s, which wrote ERRATA`s two dated lines beside it' % (LEDGER, show(LIKE['ledger817'])))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat`s %.2f h in the sum, printed so (b817`s whole step zero: %.2f h)' % (SPENT, REST_SZ, LIKE['sz817']['h']))
L.append('')
SZ = SPENT + REST_SZ
LO = round(SZ + LIST + CONTROLS + DISPATCHES + BUILD + FROB + READS6 + TABLE + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
L.append('## THE CEILING AND THE HOURS ((R428)(3)(a), (b), (c)): 4 hours of the clock from the opening row, the root`s wait apart, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 4 hours end at %sZ with no pause and the root`s wait apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (
    T0.isoformat(), (T0 + DT.timedelta(hours=CEIL)).isoformat(), PAUSED))
L.append('  THE LIST BANKED INSIDE %.1f h OF STEP ZERO`S LAST COMMIT (by hour %.2f where step zero ends at the seat`s figure) ; THE LAST KERNEL OF (5) BEGUN BY HOUR %.2f, %sZ ; '
         'THE TABLE OF (7) BEGUN BY HOUR %.2f, %sZ ; a kernel not begun by its hour is carried by one line of the closing, its names NOT PRINTED, NOT BEGUN ; '
         'a run not returned when the close must begin is left to finish, its names NOT PRINTED, THE RUN NOT RETURNED with its number' % (
             LIST_AFTER_SZ, SZ + LIST_AFTER_SZ, LAST_KERNEL_BEGIN, (T0 + DT.timedelta(hours=LAST_KERNEL_BEGIN)).isoformat(), TABLE_BEGIN,
             (T0 + DT.timedelta(hours=TABLE_BEGIN)).isoformat()))
L.append('  THE SUM: step zero %.2f h + the list %.2f + the controls %.2f + the ten dispatches %.2f + SIDE-meta %.2f + SIDE-frobenius %.2f + the reads of (6) %.2f + the table %.2f '
         '+ the ledger line %.2f + the close %.2f = %.2f h against %d h -> %s' % (
             SZ, LIST, CONTROLS, DISPATCHES, BUILD, FROB, READS6, TABLE, LEDGER, CLOSE, LO, CEIL,
             'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 6 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h' % CEIL_TAKEN)
L.append('')
L.append('## THE DISPATCH CAP ((15)): %d, one run a kernel at most in the ten kernels of (5)(a) and (5)(b), each at the commit its cited tag names; SIDE-meta built at the seat; nothing else built' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (%s`s, the larger of two, the root`s wait apart), BEGUN BY HOUR %.2f ; THE LIST INSIDE 0.5 h OF STEP ZERO ; '
         'THE LAST KERNEL BEGUN BY HOUR %.2f ; THE TABLE BEGUN BY HOUR %.2f ; THE SUM %.2f h AGAINST 4 h ; THE CEILING %.2f h ; PAUSED 0.00 h ; THE DISPATCH CAP %d**' % (
             SPENT, CLOSE, CLOSE_ACT, BEGIN_CLOSE, LAST_KERNEL_BEGIN, TABLE_BEGIN, LO, CEIL_TAKEN, DISPATCH_CAP))
text = NL.join(L) + NL
for v in LIKE.values():
    v.pop('hx')
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         closes=CLOSES, close_record=dict(price=CLOSE, act=CLOSE_ACT, root_waits_s=ROOT_WAIT), begin_close_h=BEGIN_CLOSE,
         list_after_stepzero_h=LIST_AFTER_SZ, last_kernel_begin_h=LAST_KERNEL_BEGIN, table_begin_h=TABLE_BEGIN, list_h=LIST,
         controls_h=CONTROLS, dispatches_h=DISPATCHES, build_h=BUILD, frobenius_h=FROB, reads6_h=READS6, table_h=TABLE,
         ledger_h=LEDGER, sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b818_price.txt', text), ('b818_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
elif sys.argv[1:] != ['dry']:
    sys.exit(__doc__)
