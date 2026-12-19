# -*- coding: utf-8 -*-
"""b838 step zero, (R448)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN.

tools/b837_price.py's form, its rows set to (R448)'s parts. THE BUILD is priced module by module over the modules of the closure not yet built
(the driver's own reading of the clone, tools/b838_zeta23_driver.py, read only): each at lake's own time for that module in b475's serial run
at LEAN_NUM_THREADS=1 (data/b475_zeta23_build.log, its "Built <module> (<time>)" lines; that run's clone at fbdc36bb, this act's at 3635e748,
so the figure is the seat's), plus the per-call overhead the seat reads from b837's call lines (data/b837_zeta23_build.txt: each light module's
call less b475's lake time for it, the median); a module with no time at b475 is priced at the median of b837's light calls. The bank's
commits and pushes within the build ((2)(fb): after each ten modules and after each stop) are priced at b837's like rows (its step rows 64 to
65 less the bank's own wait, read as one commit, its step row and the push). THE READ OF THE AXIOMS ((6)) is the seat's figure. THE LEDGER LINE
from b837's rows 58 to 61. THE RECORD CLOSE from b837's rows 61 to 69 less its root's wait (79 s, 22:02:08Z to 22:03:27Z). THE REST OF STEP
ZERO from b837's rows 2 to 5. The waits of (5)(c) for free memory and for the author's answer are counted apart ((3)(a)) and are not in the
sum. Where the sum passes 5 hours, the sum is the ceiling to 7 hours and no further, and no miss is entered for the difference ((3)(b)).
Writes data/b838_price.txt and data/b838_price.json, each whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b838_price.py dry|write
"""
import datetime as DT
import io
import json
import os
import re
import statistics
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
sys.path.insert(0, os.path.join(ROOT, 'tools'))
NL = '\n'
CEIL, CEIL_MAX, AXIOMS_BY = 5.0, 7.0, 4.0
PAUSED = 0.0
ROOT_WAIT_837 = 79
AXIOMS_EST = 0.25    # ### the seat's figure for the read of (6): one print of the main theorem's axioms in the clone and the comparison, banked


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


def secs(s):
    m = re.fullmatch(r'(?:(\d+)m)?(?:(\d+(?:\.\d+)?)s)?|(\d+)ms', s)
    if not m:
        return None
    if m.group(3):
        return int(m.group(3)) / 1000.0
    return 60 * int(m.group(1) or 0) + float(m.group(2) or 0)


OPEN = rows('b838')[0]
assert OPEN['commit'].startswith('f3ad2526'), OPEN
T0 = t(OPEN['at'])
NOW = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
SPENT = round((NOW - T0).total_seconds() / 3600.0 - PAUSED, 2)


def at(h):
    return (T0 + DT.timedelta(hours=h)).isoformat() + 'Z'


LIKE = dict(rest837=span('b837', 2, 5), bank837=span('b837', 64, 65), ledger837=span('b837', 58, 61), rec837=span('b837', 61, 69))
assert LIKE['rest837']['ca'] == '4c4cb5a0' and LIKE['rest837']['cb'] == 'e62c6eee', LIKE['rest837']
assert LIKE['ledger837']['ca'] == '68135f0d' and LIKE['ledger837']['cb'] == 'c013cce2', LIKE['ledger837']
assert LIKE['rec837']['ca'] == 'c013cce2' and LIKE['rec837']['cb'] == '644bc959', LIKE['rec837']
assert LIKE['bank837']['ca'] == 'dd1e6991' and LIKE['bank837']['cb'] == '4046b177', LIKE['bank837']

# ---- b475's lake times, b837's call lines
B475 = {}
for l in io.open(os.path.join(D, 'b475_zeta23_build.log'), encoding='utf-8', errors='replace'):
    m = re.search(r'Built (Zeta23\S*) \(([^)]+)\)', l)
    if m and secs(m.group(2)) is not None:
        B475[m.group(1)] = secs(m.group(2))
CALLS837 = []
for l in io.open(os.path.join(D, 'b837_zeta23_build.txt'), encoding='utf-8'):
    m = re.match(r'CALL \| \S+ \| (\S+) \| attempt \d+ \| (\d+) s \| exit 0 \| .* \| BUILT$', l.strip())
    if m:
        CALLS837.append((m.group(1), int(m.group(2))))
LIGHT = [(m, s) for m, s in CALLS837 if s < 120]
OVER = [s - B475.get(m, 0) for m, s in LIGHT]
OVERHEAD = statistics.median(OVER)
FALLBACK = statistics.median([s for m, s in LIGHT])

import b838_zeta23_driver as ZD  # noqa: E402
DRV = ZD.Driver()
ORDER, IMP = DRV.graph()
TODO = [m for m in ORDER if not DRV.olean(m)]
PRICED = []
for m in TODO:
    if m in B475:
        PRICED.append((m, B475[m] + OVERHEAD, 'b475 %.0f s + %.0f s' % (B475[m], OVERHEAD)))
    else:
        PRICED.append((m, FALLBACK, 'no time at b475: b837`s median %.0f s' % FALLBACK))
BUILD_S = sum(p[1] for p in PRICED)
NBANKS = len(TODO) // 10 + 2
BANK_H = round(NBANKS * LIKE['bank837']['hx'], 2)
BUILD = round(BUILD_S / 3600.0 + BANK_H, 2)
CLOSE = round(LIKE['rec837']['hx'] - ROOT_WAIT_837 / 3600.0, 2)
REST_SZ = round(LIKE['rest837']['hx'], 2)
LEDGER = round(LIKE['ledger837']['hx'], 2)
SZ = round(SPENT + REST_SZ, 2)
LO = round(SZ + BUILD + AXIOMS_EST + LEDGER + CLOSE, 2)
CEIL_TAKEN = CEIL if LO <= CEIL else min(LO, CEIL_MAX)
BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE - LEDGER, 2)
AXIOMS_BEGIN = min(AXIOMS_BY, round(BEGIN_CLOSE - AXIOMS_EST, 2))
heavy = sorted(PRICED, key=lambda p: -p[1])[:8]

L = []
L.append('b838 -- STEP ZERO, (R448)(3)(a), (b), (c): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%sZ)' % NOW.isoformat())
L.append('')
L.append('### written by tools/b838_price.py, committed before its run, from the step rows of b837, b837`s call lines and b475`s serial log ((3)(a), (b));')
L.append('### its json data/b838_price.json written by the same run. An estimate is the seat`s and printed so. No figure of the navigator`s workspace enters it.')
L.append('### THE OPENING ROW is the act`s first step row, relay %s at %sZ; every hour below counted from it, the root`s wait, the waits of (5)(c) and' % (OPEN['commit'][:8], OPEN['at'][11:19]))
L.append('### the hours paused at the author`s word printed apart and not counted ((3)(a)).')
L.append('')
L.append('## THE BANKED TIMINGS THE TABLE READS')
for k, what in (('rest837', 'b837`s step zero from its amendment row to its last step-zero commit'),
                ('bank837', 'b837`s one build-bank commit with its step row and push (the close`s build foot)'),
                ('ledger837', 'b837`s ERRATA and ledger-lines tools, [L1] and [L2], pushed and read back'),
                ('rec837', 'b837`s record close from its last component-3 row to its act root, the root`s question inside')):
    L.append('  %s: %s' % (what, show(LIKE[k])))
L.append('  b475`s serial run at LEAN_NUM_THREADS=1 (data/b475_zeta23_build.log, its clone at fbdc36bb): lake`s own time for %d modules' % len(B475))
L.append('  b837`s call lines (data/b837_zeta23_build.txt): %d built calls, %d of them under 120 s; the overhead of a call over b475`s lake time, their median: %.0f s ; their median call %.0f s' % (
    len(CALLS837), len(LIGHT), OVERHEAD, FALLBACK))
L.append('')
L.append('## THE CLOSE, PRICED FIRST ((3)(b)): b837`s record close less its root`s wait')
L.append('  b837: %.2f h less its root`s wait of %d s = THE RECORD CLOSE %.2f h, THE PRICE ; with it the ledger line of (9), %.2f h, b837`s' % (LIKE['rec837']['h'], ROOT_WAIT_837, CLOSE, LEDGER))
L.append('')
L.append('## THE PARTS')
L.append('  STEP ZERO, SPENT %.2f h to this table ; THE REST OF STEP ZERO %.2f h, b837`s own span from its amendment row to its last step-zero commit' % (SPENT, REST_SZ))
L.append('  (4), (5) C1  THE BUILD: %d modules of %d to build, one a call at LEAN_NUM_THREADS=1 ([W18]) | %.2f h of calls (%d priced from b475, %d at the fallback) + %d bank commits and pushes at b837`s %.2f h each = %.2f h' % (
    len(TODO), len(ORDER), BUILD_S / 3600.0, sum(1 for m in TODO if m in B475), sum(1 for m in TODO if m not in B475), NBANKS, LIKE['bank837']['h'], BUILD))
L.append('             the heaviest by this price: ' + ' ; '.join('%s %.0f s (%s)' % p for p in heavy))
L.append('             the waits of (5)(c) for 5,000 MB free and for an answer: counted apart, not in the sum')
L.append('  (6)    C2  THE READ OF THE AXIOMS where the closure is built | %.2f h, the seat`s figure ; BEGUN BY HOUR %.2f, %s (the ruling`s hour 4 or the hour the close`s parts leave, whichever is sooner)' % (
    AXIOMS_EST, AXIOMS_BEGIN, at(AXIOMS_BEGIN)))
L.append('  (9)    C2  THE LEDGER LINE [L1] | %.2f h, b837`s' % LEDGER)
L.append('  (2)    C2  THE RECORD CLOSE | %.2f h, b837`s less its root`s wait' % CLOSE)
L.append('')
L.append('## THE CEILING AND THE HOURS ((R448)(3)(a), (b), (c)): 5 hours of the clock from the opening row, the root`s wait and the waits of (5)(c) apart')
L.append('  the opening row %sZ ; the 5 hours end at %s with no pause and the waits apart ; THE HOURS PAUSED TO THIS TABLE %.2f' % (T0.isoformat(), at(CEIL), PAUSED))
L.append('  THE SUM: step zero %.2f h + the build %.2f + the axioms %.2f + the ledger line %.2f + the close %.2f = %.2f h against %d h -> %s' % (
    SZ, BUILD, AXIOMS_EST, LEDGER, CLOSE, LO, CEIL,
    'WITHIN' if LO <= CEIL else 'OVER, BY %.2f h: THE SUM IS THE CEILING TO 7 HOURS ((3)(b)), %.2f h TAKEN, NO MISS ENTERED FOR THE DIFFERENCE' % (LO - CEIL, CEIL_TAKEN)))
L.append('  THE CEILING TAKEN: %.2f h, to %s (a wait of (5)(c) moves it by its own length)' % (CEIL_TAKEN, at(CEIL_TAKEN)))
L.append('    THE HOUR THE CLOSE MUST BEGIN, the ledger line with it: hour %.2f, %s; where the closure is not built by hour %.2f the build goes on to this hour and is then stopped at the end of the call in hand, NOT BUILT BY THE CLOSE ((3)(c))' % (
    BEGIN_CLOSE, at(BEGIN_CLOSE), AXIOMS_BEGIN))
L.append('  THE SHARES ((3)(c)): STEP ZERO WHOLE BEFORE THE BUILD`S OPENING CALL ; THE READ OF THE AXIOMS BEGUN BY HOUR %.2f' % AXIOMS_BEGIN)
L.append('')
L.append('## THE DISPATCH CAP ((15)): 0, no kernel built and no dispatch sent; the one build that of (4) and (5), outside every repository')
L.append('')
L.append('### ### **THE PRICE TABLE: STEP ZERO %.2f h SPENT ; THE BUILD %.2f h FOR %d MODULES ; THE RECORD CLOSE %.2f h WITH THE LEDGER LINE %.2f h, BEGUN BY HOUR %.2f ; '
         'THE AXIOMS BEGUN BY HOUR %.2f ; THE SUM %.2f h AGAINST 5 h ; THE CEILING %.2f h ; PAUSED 0.00 h ; THE DISPATCH CAP 0**' % (
             SPENT, BUILD, len(TODO), CLOSE, LEDGER, BEGIN_CLOSE, AXIOMS_BEGIN, LO, CEIL_TAKEN))
text = NL.join(L) + NL
for v in LIKE.values():
    v.pop('hx')
J = dict(opening=OPEN['commit'], opening_at=OPEN['at'], ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, spent_h=SPENT, paused_h=PAUSED, like=LIKE,
         close_h=CLOSE, ledger_h=LEDGER, begin_close_h=BEGIN_CLOSE, axioms_h=AXIOMS_EST, axioms_begin_h=AXIOMS_BEGIN, build_h=BUILD,
         build_calls_s=round(BUILD_S), overhead_s=OVERHEAD, fallback_s=FALLBACK, banks=NBANKS, todo=len(TODO), closure=len(ORDER),
         priced=[dict(module=m, s=round(s), how=h) for m, s, h in PRICED], rest_sz_h=REST_SZ, sum_h=LO, dispatch_cap=0)
print(text)
if sys.argv[1:] == ['write']:
    for name, body in (('b838_price.txt', text), ('b838_price.json', json.dumps(J, indent=1) + NL)):
        with io.open(os.path.join(D, name), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(body)
        print('written data/%s' % name)
