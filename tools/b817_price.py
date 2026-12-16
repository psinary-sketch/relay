# -*- coding: utf-8 -*-
"""b817 step zero, (R427)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b816_price.py's form, its rows set to (R427)'s parts, priced as (3)(a) and (b) name: the opening part from b816's step rows (the papers
act of one edition before this one, the like of each part), and the plan tool of (7), which is new at this act, from b810's step rows, the
nearest act that wrote a tool new and ran it (its comparison tool of (R420)(5), written new with its synthetic controls, then run). THE
RECORD CLOSE is priced from b816's own rows and b815's, each with its root's wait apart (each act's closing page); the larger is the price,
the record having shown prices low (data/b810_misses.txt (1)), and the hour the close must begin is printed. The like rows are read from the
acts' step banks by their two rows' times and commits, never typed; each figure the seat sets is printed as the seat's, beside the rows it
rests on. b816 wrote one paper and read one gate; this act writes two papers and reads two gates, so the editions, the gate and the entry
are b816's figure for one paper times the two, printed so. The plan tool's five tables and list of matters have no like row in the record
beyond b810's one tool: its writing and its run are b810's figures for one tool times the five tables, with the seat's figure for the
public reads of tables B and C beside, printed so. The shares of (3)(c) are the ruling's: the two editions written and pushed inside the
half hour that follows step zero, the second gate read begun by hour 1, the plan tool's run begun by hour 2. Where the table's sum passes
4 hours, the sum is the ceiling, to 6 hours and no further, and no miss is entered for the difference ((3)(b)). A pause the author asks
for stops the clock ((3)(a)); none stands at this table, and the hours paused are printed 0. No dispatch at this act ((15)): the cap 0.
Writes data/b817_price.txt and data/b817_price.json, each whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b817_price.py dry|write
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
EDITIONS_AFTER_SZ = 0.5
GATE2_BY = 1.0
PLAN_BY = 2.0
PAUSED = 0.0
NPAPERS = 2
NKEYS = 11
NTABLES = 5
ROOT_WAIT = dict(b816=534,    # ### data/b816_closing.txt :8, THE ROOT`S WAIT: asked 00:36:01.843Z, answered 00:44:55.724Z, 534 s (0.15 h), apart
                 b815=52)     # ### data/b815_closing.txt :8, THE ROOT`S WAIT: asked 22:31:58.972Z, answered 22:32:50.689Z, 52 s (0.01 h), apart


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


OPEN = rows('b817')[0]
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)

LIKE = dict(
    sz816=span('b816', 1, 5),        # b816's step zero, the opening row to its last step-zero commit (the price table, the list of (3)(d), the scans, the intake, the read-first)
    eds816=span('b816', 5, 9),       # b816's keys and registry tools carried, to its edition, its REGISTRY block, its banks and the papers' push read back
    chk816=span('b816', 9, 11),      # b816's re-pin reader and builder carried and run over its edition
    gtools816=span('b816', 11, 12),  # b816's gate and refcompare tools carried and committed
    gate816=span('b816', 12, 13),    # b816's gate of A Place to Stand v7.12 with its refcompare bank and the read by hand
    ent816=span('b816', 13, 16),     # b816's entry tool carried, repaired once, and its entry without a question with the maps rebuilt
    ledger816=span('b816', 17, 20),  # b816's ledger-lines and ERRATA tools carried, to the banks of [L1] and its dated line read back
    rec816=span('b816', 21, 24),     # b816's record close: its close tool and remote-heads reader committed (5d3dd83a) to its closing page (2d1f3d65), the root's wait inside
    rec815=span('b815', 35, 39),     # b815's record close: its close tool and remote-heads reader committed (e6a74f58) to its closing page (51db813d), the root's wait inside
    tool810=span('b810', 18, 19),    # b810's comparison tool of (R420)(5), written new with its synthetic controls and committed before its run
    run810=span('b810', 38, 39),     # b810's comparison tool run, its bank written and committed
)
assert LIKE['sz816']['ca'] == '6bb11524' and LIKE['sz816']['cb'] == 'c4da56a8', LIKE['sz816']
assert LIKE['eds816']['cb'] == 'bd066816' and LIKE['chk816']['cb'] == '30adf75c', (LIKE['eds816'], LIKE['chk816'])
assert LIKE['gtools816']['cb'] == 'f7dd1820' and LIKE['gate816']['cb'] == '8a9c9c79', (LIKE['gtools816'], LIKE['gate816'])
assert LIKE['ent816']['cb'] == '60a2d0f3' and LIKE['ledger816']['ca'] == 'c7782367' and LIKE['ledger816']['cb'] == '96d1c100', (LIKE['ent816'], LIKE['ledger816'])
assert LIKE['rec816']['ca'] == '5d3dd83a' and LIKE['rec816']['cb'] == '2d1f3d65', LIKE['rec816']
assert LIKE['rec815']['ca'] == 'e6a74f58' and LIKE['rec815']['cb'] == '51db813d', LIKE['rec815']
assert LIKE['tool810']['ca'] == 'db585757' and LIKE['tool810']['cb'] == '0808c772', LIKE['tool810']
assert LIKE['run810']['ca'] == '91e216f3' and LIKE['run810']['cb'] == '4ff114b1', LIKE['run810']
CLOSES = dict(
    b816=round(LIKE['rec816']['hx'] - ROOT_WAIT['b816'] / 3600.0, 2),
    b815=round(LIKE['rec815']['hx'] - ROOT_WAIT['b815'] / 3600.0, 2),
)
CLOSE_ACT = max(CLOSES, key=lambda k: CLOSES[k])
CLOSE = CLOSES[CLOSE_ACT]
BEGIN_CLOSE = round(CEIL - CLOSE, 2)
EDS_EST = round(LIKE['eds816']['hx'] * NPAPERS, 2)                                   # b816's one edition times the two
CHECK = round(LIKE['chk816']['hx'] * 1.5, 2)                                         # b816's check over one edition, half again for the second (the reader and the builder run once each over both)
GATES = round(LIKE['gtools816']['hx'] + LIKE['gate816']['hx'] * NPAPERS, 2)          # the gate tools carried once, b816's gate times the two
ENTRIES = round(LIKE['ent816']['hx'] + 0.05, 2)                                      # b816's entry row with the seat's 0.05 h for the second entry in the same commit
QUESTIONS = 0.10      # the seat's figure for one question of (6)(e) where an item stands, its wait counted inside the ceiling; none where no item stands
PLAN_TOOL = round(max(LIKE['tool810']['hx'], 0.05) * NTABLES + 0.25, 2)              # b810's one tool written new times the five tables, with the seat's 0.25 h for the list of matters and the controls' subjects
PLAN_RUN = round(max(LIKE['run810']['hx'], 0.05) * NTABLES + 0.25, 2)                # b810's one run times the five tables, with the seat's 0.25 h for the public reads of tables B and C
LEDGER = round(LIKE['ledger816']['hx'] + 0.05, 2)                                    # b816's [L1] and one dated line, with the seat's 0.05 h for the second dated line and the second registry row
REST_SZ = 0.20        # the seat's figure for the rest of step zero: the list of (3)(d), the ferry scan, the intake, the misses, the read-first and step-zero banks, the events, the push
DISPATCH_CAP = 0
GATE2_BEGIN = min(GATE2_BY, BEGIN_CLOSE)
PLAN_BEGIN = min(PLAN_BY, BEGIN_CLOSE)
L = []
L.append('b817 -- STEP ZERO, (R427)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b817_price.py, committed before its run, from b816`s step rows, b815`s for the second price of the close and b810`s for the')
L.append('### new tool ((3)(a), (b)); its json data/b817_price.json written by the same run. An estimate is the seat`s and printed so. No figure of the')
L.append('### navigator`s workspace enters this table.')
L.append('### THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it, the root`s wait and the hours paused at' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### the author`s word ((3)(a)) printed apart and not counted.')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('sz816', 'b816`s step zero, the opening row to its last step-zero commit'),
                ('eds816', 'b816`s keys and registry tools carried to its one edition by 6 keys, its REGISTRY block, banks and the papers` push read back'),
                ('chk816', 'b816`s re-pin reader and builder carried and run over its edition'),
                ('gtools816', 'b816`s gate and refcompare tools carried and committed'),
                ('gate816', 'b816`s gate of A Place to Stand v7.12, the refcompare bank and the read by hand'),
                ('ent816', 'b816`s entry tool carried, repaired once, and its entry without a question with the maps rebuilt'),
                ('ledger816', 'b816`s ledger-lines and ERRATA tools to the banks of [L1] and one dated line read back'),
                ('rec816', 'b816`s record close, its close tool committed to its closing page, the root`s wait inside it'),
                ('rec815', 'b815`s record close, its close tool committed to its closing page, the root`s wait inside it'),
                ('tool810', 'b810`s comparison tool of (R420)(5), written new with its synthetic controls, committed before its run'),
                ('run810', 'b810`s comparison tool run, its bank written and committed')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): each act`s record close with its root`s wait apart; the larger the price')
L.append('  b816: %.2f h less its root`s wait of %d s = %.2f h' % (LIKE['rec816']['h'], ROOT_WAIT['b816'], CLOSES['b816']))
L.append('  b815: %.2f h less its root`s wait of %d s = %.2f h' % (LIKE['rec815']['h'], ROOT_WAIT['b815'], CLOSES['b815']))
L.append('  THE RECORD CLOSE: %.2f h, %s`s, THE PRICE' % (CLOSE, CLOSE_ACT))
L.append('    THE HOUR THE CLOSE MUST BEGIN for the act to end inside %d hours: hour %.2f, %sZ (with no pause and the root`s wait apart; a pause moves it by its own length)' % (
    CEIL, BEGIN_CLOSE, (T0 + DT.timedelta(hours=BEGIN_CLOSE)).isoformat()))
L.append('')
L.append('## THE PARTS AND THE SHARES OF (3)(c), THE RULING`S')
L.append('  (4)    C1  THE TWO EDITIONS by the keys tool at %d keys in %d papers, the synthetic rows run first, each composition against part 2`s digest, '
         'written beside its source with its REGISTRY block, the papers` commit pushed and read back | inside the %.1f h after step zero`s last commit | %.2f h, b816`s one edition times the two: %s' % (
             NKEYS, NPAPERS, EDITIONS_AFTER_SZ, EDS_EST, show(LIKE['eds816'])))
L.append('  (4)(d), (5) C1  THE RE-PIN READER over the two editions and THE BUILDER`S CHECK | %.2f h, b816`s over one edition and half again: %s' % (CHECK, show(LIKE['chk816'])))
L.append('  (6)    C2  THE TWO GATES in part 2`s order, the criterion paper then Index Arity, each read by hand beside its rows, banked and pushed | %.2f h: '
         'the tools carried once (%.2f h) and b816`s gate (%.2f h) times the two ; THE SECOND GATE READ BEGUN BY HOUR %.2f, %sZ' % (
             GATES, LIKE['gtools816']['h'], LIKE['gate816']['h'], GATE2_BEGIN, (T0 + DT.timedelta(hours=GATE2_BEGIN)).isoformat()))
L.append('  (6)    C2  THE ENTRIES with the maps rebuilt at the last | %.2f h, %s with the seat`s 0.05 h for the second' % (ENTRIES, show(LIKE['ent816'])))
L.append('  (6)(e) C2  THE ONE QUESTION where an item stands, its wait inside the ceiling | %.2f h, the seat`s figure' % QUESTIONS)
L.append('  (7)    C3  THE PLAN TOOL, written new with its controls and committed before its run | %.2f h: b810`s one tool (%.2f h, read at no less than 0.05) times the %d tables, with the seat`s 0.25 h for the list of matters and the controls` subjects' % (
    PLAN_TOOL, LIKE['tool810']['h'], NTABLES))
L.append('  (7)    C3  THE PLAN TOOL`S RUN, its controls first, its tables banked one by one and the list of matters after them | %.2f h: b810`s one run (%.2f h, read at no less than 0.05) times the %d tables, '
         'with the seat`s 0.25 h for the public reads of tables B and C ; THE RUN BEGUN BY HOUR %.2f, %sZ' % (
             PLAN_RUN, LIKE['run810']['h'], NTABLES, PLAN_BEGIN, (T0 + DT.timedelta(hours=PLAN_BEGIN)).isoformat()))
L.append('  (9)    C3  THE LEDGER LINE [L1], THE TWO DATED LINES OF ERRATA (NO ENTRY) AND THE TWO REGISTRY ROWS | %.2f h, %s with the seat`s 0.05 h for the second' % (LEDGER, show(LIKE['ledger816'])))
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO the seat`s %.2f h in the sum, printed so (b816`s whole step zero: %.2f h)' % (SPENT, REST_SZ, LIKE['sz816']['h']))
L.append('')
SZ = SPENT + REST_SZ
LO = round(SZ + EDS_EST + CHECK + GATES + ENTRIES + QUESTIONS + PLAN_TOOL + PLAN_RUN + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
L.append('## THE CEILING AND THE HOURS ((R427)(3)(a), (b), (c)): 4 hours of the clock from the opening row, the root`s wait apart, the waits for the other answers inside it, a pause at the author`s word outside it')
L.append('  the opening row %sZ ; the 4 hours end at %sZ with no pause and the root`s wait apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (
    T0.isoformat(), (T0 + DT.timedelta(hours=CEIL)).isoformat(), PAUSED))
L.append('  THE EDITIONS WRITTEN AND PUSHED INSIDE %.1f h OF STEP ZERO`S LAST COMMIT (by hour %.2f where step zero ends at the seat`s figure) ; THE SECOND GATE READ BEGUN BY HOUR %.2f, %sZ ; '
         'THE PLAN TOOL`S RUN BEGUN BY HOUR %.2f, %sZ (each the ruling`s hour or the close`s hour %.2f, whichever is sooner); a paper whose gate read has not begun by its hour is carried by one line of the closing, '
         'its edition written and unaltered; a table not banked by the close`s hour is printed NOT READ WITH ITS CAUSE' % (
             EDITIONS_AFTER_SZ, SZ + EDITIONS_AFTER_SZ, GATE2_BEGIN, (T0 + DT.timedelta(hours=GATE2_BEGIN)).isoformat(), PLAN_BEGIN,
             (T0 + DT.timedelta(hours=PLAN_BEGIN)).isoformat(), BEGIN_CLOSE))
L.append('  THE SUM: step zero %.2f h + the editions %.2f + the re-pin reader and the builder`s check %.2f + the gates %.2f + the entries %.2f + the question %.2f + the plan tool %.2f + its run %.2f '
         '+ the ledger, ERRATA and registry %.2f + the close %.2f = %.2f h against %d h -> %s' % (
             SZ, EDS_EST, CHECK, GATES, ENTRIES, QUESTIONS, PLAN_TOOL, PLAN_RUN, LEDGER, CLOSE, LO, CEIL,
             'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 6 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h' % CEIL_TAKEN)
L.append('')
L.append('## THE DISPATCH CAP ((15)): %d, nothing built and no dispatch sent' % DISPATCH_CAP)
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE RECORD CLOSE %.2f h (%s`s, the larger of two, the root`s wait apart), BEGUN BY HOUR %.2f ; THE EDITIONS INSIDE 0.5 h OF STEP ZERO ; '
         'THE SECOND GATE BEGUN BY HOUR %.2f ; THE PLAN TOOL`S RUN BEGUN BY HOUR %.2f ; THE SUM %.2f h AGAINST 4 h ; THE CEILING %.2f h ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (
             SPENT, CLOSE, CLOSE_ACT, BEGIN_CLOSE, GATE2_BEGIN, PLAN_BEGIN, LO, CEIL_TAKEN))
text = NL.join(L) + NL
for v in LIKE.values():
    v.pop('hx')
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         closes=CLOSES, close_record=dict(price=CLOSE, act=CLOSE_ACT, root_waits_s=ROOT_WAIT), begin_close_h=BEGIN_CLOSE,
         editions_after_stepzero_h=EDITIONS_AFTER_SZ, gate2_begin_h=GATE2_BEGIN, plan_begin_h=PLAN_BEGIN, gates_h=GATES,
         editions_h=EDS_EST, check_h=CHECK, entries_h=ENTRIES, questions_h=QUESTIONS, plan_tool_h=PLAN_TOOL, plan_run_h=PLAN_RUN,
         ledger_h=LEDGER, sum_h=LO, dispatch_cap=DISPATCH_CAP)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b817_price.txt', text), ('b817_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
elif sys.argv[1:] != ['dry']:
    sys.exit(__doc__)
