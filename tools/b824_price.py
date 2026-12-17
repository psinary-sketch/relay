# -*- coding: utf-8 -*-
"""b824 step zero, (R434)(3)(a), (b), (c), (e): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b823_price.py's form, its rows set to (R434)'s parts, priced as (3)(a) names: A NEW TOOL from b817's step rows (its plan tool written
new for its (7), tables A to E with a control each: the commit before it, ca6330ce row 16, to the tool's mend, 613dfeb7 row 18; and its
plan banked, row 18 to 66f1efec row 19), and THE CLOSE from b823's step rows (its close tool's commit 1172bbb9, row 31, to its closing page
d4b1244a, row 40, the root's question, its answer and the act root within it, less the root's wait: the question put at 23:44:26Z and
answered at 23:50:34Z, data/b823_events.txt (32)). THE LEDGER LINE from b823's rows 25 to 29 (its ERRATA and ledger-lines tools to the
ledger banks of [L1]), not lowered for the one line here. The like rows are read from the step banks by their two rows' times and commits,
never typed. Each table of (4) to (7) is priced by the seat, as a share of b817's plan-banking row and printed as the seat's figure beside
the row it rests on: the eighteen kernels with two archives each from clean clones, the twenty papers, the monograph's block, the
relations and the documentation's three readings, the five checks, the matters. Where the table's sum passes 4 hours, the sum is the
ceiling, to 6 hours and no further, and no miss is entered for the difference ((3)(b)). A pause the author asks for stops the clock
((3)(a)); none stands at this table, and the hours paused are printed 0. The order of the parts is (4), (5), (6), (7), (9) ((3)(e)); the
last table of (4) to (7) begun by hour 3 ((3)(c)). No dispatch at this act ((15)): the cap 0. Writes data/b824_price.txt and
data/b824_price.json, each whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b824_price.py dry|write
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
LAST_TABLE_BY = 3.0
PAUSED = 0.0
ROOT_WAIT = dict(b823=368)   # ### data/b823_events.txt (32): the root's question put as banked at 23:44:26Z, answered at 23:50:34Z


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


def at(h):
    return (T0 + DT.timedelta(hours=h)).isoformat() + 'Z'


OPEN = rows('b824')[0]
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    sz823=span('b823', 1, 5),          # b823's step zero, the opening row to its step-zero commit
    tool817=span('b817', 16, 18),      # b817's plan tool written new with a control each table, committed, and mended before its run
    plan817=span('b817', 18, 19),      # b817's plan banked, tables A to E with the matters printed
    ledger823=span('b823', 25, 29),    # b823's ERRATA and ledger-lines tools to the ledger banks of [L1], read back
    rec823=span('b823', 31, 40),       # b823's record close: its close tool committed (1172bbb9) to its closing page (d4b1244a), the root's question and the act root inside
)
assert LIKE['sz823']['ca'] == '58ec8bde' and LIKE['sz823']['cb'] == '1a957b03', LIKE['sz823']
assert LIKE['tool817']['ca'] == 'ca6330ce' and LIKE['tool817']['cb'] == '613dfeb7', LIKE['tool817']
assert LIKE['plan817']['ca'] == '613dfeb7' and LIKE['plan817']['cb'] == '66f1efec', LIKE['plan817']
assert LIKE['ledger823']['ca'] == 'd7200a8f' and LIKE['ledger823']['cb'] == 'e487c11b', LIKE['ledger823']
assert LIKE['rec823']['ca'] == '1172bbb9' and LIKE['rec823']['cb'] == 'd4b1244a', LIKE['rec823']
CLOSE = round(LIKE['rec823']['hx'] - ROOT_WAIT['b823'] / 3600.0, 2)
CLOSE_ACT = 'b823'
TOOL = round(LIKE['tool817']['hx'] * 2.0 + 0.10, 2)   # the seat's: b817's new tool doubled for a tool with more tables, its controls planted, and 0.10 h for an independent read before its first run
PLAN = LIKE['plan817']['hx']                           # b817's five tables banked in one run
# ### the seat's figures for each table, each printed as the seat's beside b817's plan row (PLAN h for five tables there)
KERNELS = 0.45      # (4)(a): eighteen clean clones at the tags, two archives each compared, eighteen public pages read, the trees scanned
PAPERS = 0.25       # (4)(b): twenty papers by size and digests, their images, ERRATA's dated lines, the summaries by line number, the maps
MONO = 0.15         # (4)(c): the monograph's block, the files list drafted, the newest public version's files read
RELATIONS = 0.25    # (5): the relations from the two maps, the documentation's three readings, the order of opening
CHECKS = 0.35       # (6)(a) to (e): twenty rows beside REGISTRY, table D and the relay paths, the scan with planted controls over every subject, ERRATA's kinds, the relay tree
MATTERS = 0.15      # (7): Q1 to Q7 with the tables' figures and each condition read
LEDGER = round(LIKE['ledger823']['hx'], 2)
REST_SZ = 0.25      # the seat's figure for the rest of step zero: the list of (3)(d), the ferry scan, the intake, the misses, the read-first and step-zero banks, the events, the push
DISPATCH_CAP = 0
SZ = SPENT + REST_SZ
PARTS = [('(4)(a)', 'C1', 'THE EIGHTEEN KERNEL BLOCKS', KERNELS), ('(4)(b)', 'C1', 'THE TWENTY PAPER BLOCKS', PAPERS),
         ('(4)(c)', 'C1', 'THE MONOGRAPH`S NEW VERSION, ITS BLOCK AND ITS FILES LIST', MONO),
         ('(5)', 'C2', 'THE RELATIONS AND THE ORDER OF OPENING', RELATIONS), ('(6)', 'C2', 'THE CHECKS (a) TO (e)', CHECKS),
         ('(7)', 'C2', 'THE MATTERS Q1 TO Q7 AND ANY THE SEAT ADDS', MATTERS)]
LO = round(SZ + TOOL + sum(p[3] for p in PARTS) + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
LAST_TABLE_BEGIN = min(LAST_TABLE_BY, round(BEGIN_CLOSE - LEDGER - MATTERS, 2))
L = []
L.append('b824 -- STEP ZERO, (R434)(3)(a), (b), (c), (e): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b824_price.py, committed before its run, from b817`s step rows for a new tool and b823`s for the close ((3)(a), (b)); its json')
L.append('### data/b824_price.json written by the same run. An estimate is the seat`s and printed so. No figure of the navigator`s workspace enters this table.')
L.append('### THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it, the root`s wait and the hours paused at' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('sz823', 'b823`s step zero, the opening row to its step-zero commit'),
                ('tool817', 'b817`s plan tool written new with a control each table, committed and mended before its run'),
                ('plan817', 'b817`s plan banked, tables A to E with the matters printed'),
                ('ledger823', 'b823`s ERRATA and ledger-lines tools to the ledger banks of [L1], read back'),
                ('rec823', 'b823`s record close, its close tool committed to its closing page, the root`s question and the act root inside it')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): b823`s record close with its root`s wait apart; the root`s question before the closing page at this act ((2)(dl))')
L.append('  b823: %.2f h less its root`s wait of %d s = %.2f h' % (LIKE['rec823']['h'], ROOT_WAIT['b823'], CLOSE))
L.append('  THE RECORD CLOSE: %.2f h, %s`s, THE PRICE' % (CLOSE, CLOSE_ACT))
L.append('')
L.append('## THE NEW TOOL ((2)(dj)): THE RECORDS TOOL, written new, its planted controls, committed before any run | %.2f h: b817`s new tool (%.2f h) doubled for more tables, '
         'with the seat`s 0.10 h for an independent read before its first run' % (TOOL, LIKE['tool817']['h']))
L.append('')
L.append('## THE PARTS IN THE ORDER OF (3)(e), EACH BANKED, COMMITTED, ITS STEP ROW WRITTEN, PUSHED AND READ BACK BEFORE THE NEXT ((2)(dk))')
for clause, comp, what, h in PARTS:
    L.append('  %-7s %s  %s | %.2f h: the seat`s, beside b817`s five tables banked in %.2f h' % (clause, comp, what, h, PLAN))
L.append('  (9)     C3  THE LEDGER LINE [L1], appended to OPEN_TRAILS, read back at the papers` remote | %.2f h: b823`s, not lowered for the one line' % LEDGER)
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat`s %.2f h in the sum, printed so (b823`s whole step zero: %.2f h)' % (SPENT, REST_SZ, LIKE['sz823']['h']))
L.append('')
L.append('## THE CEILING AND THE HOURS ((R434)(3)(a), (b), (c)): 4 hours of the clock from the opening row, the root`s wait apart, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 4 hours end at %s with no pause and the root`s wait apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + the records tool %.2f + %s + the ledger line %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    SZ, TOOL, ' + '.join('%s %.2f' % (p[0], p[3]) for p in PARTS), LEDGER, CLOSE, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 6 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, to %s' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside the ceiling: hour %.2f, %s (with no pause and the root`s wait apart; a pause moves it by its own length)' % (BEGIN_CLOSE, at(BEGIN_CLOSE)))
L.append('  THE SHARES ((3)(c)): STEP ZERO WHOLE BEFORE COMPONENT 1 ; THE LAST TABLE OF (4) TO (7) BEGUN BY HOUR %.2f, %s (the ruling`s hour 3, or the close`s hour less the matters and the ledger line, whichever is sooner) ; '
         'A TABLE NOT BANKED BY THE HOUR THE CLOSE MUST BEGIN is printed NOT READ WITH ITS CAUSE and carried to the navigator, the tables banked standing' % (
             LAST_TABLE_BEGIN, at(LAST_TABLE_BEGIN)))
L.append('')
L.append('## THE DISPATCH CAP ((15)): %d, nothing built and no dispatch sent' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORDS TOOL %.2f h ; THE RECORD CLOSE %.2f h (%s`s, the root`s wait apart), BEGUN BY HOUR %.2f ; '
         'THE LAST TABLE BEGUN BY HOUR %.2f ; THE SUM %.2f h AGAINST 4 h ; THE CEILING %.2f h ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (
             SPENT, TOOL, CLOSE, CLOSE_ACT, BEGIN_CLOSE, LAST_TABLE_BEGIN, LO, CEIL_TAKEN))
text = NL.join(L) + NL
for v in LIKE.values():
    v.pop('hx')
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         close_record=dict(price=CLOSE, act=CLOSE_ACT, root_waits_s=ROOT_WAIT), begin_close_h=BEGIN_CLOSE,
         last_table_begin_h=LAST_TABLE_BEGIN, tool_h=TOOL, parts={p[0]: p[3] for p in PARTS}, ledger_h=LEDGER, sum_h=LO,
         dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b824_price.txt', text), ('b824_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
