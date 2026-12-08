# -*- coding: utf-8 -*-
"""tools/b787_price.py -- b787 step zero, (R397)(3)(a), (b): THE PRICE TABLE from banked rates, the close priced before the ceiling is
taken (b786's, carried under this act's name, its like rows read from b786's step rows, the last record close).

Reads b786's step rows (data/b786_steps.json) for each like row's span, prices each item of the ferry's components in (R397)'s order -- the
rest of step zero, the amendment rows of (2), the list of the files written after the lock of (3)(e), b786 at its weight and the corrigendum
(cl) to (co) of (1), and step zero's two timings ((5): one coefficient of the control at the working precision; (4) PART C: the evaluator in
balls at one point near height 651); the three registrations, each committed alone with both gates run on it ((3)(c)); clause (6) in its
share of half an hour; clause (5) in its share of two hours; clause (4) in its share of seven hours, begun by hour 4; and the record close of
(2) -- and schedules them at their lower and upper figures against the ceiling of 12 hours from the opening row.
THE CLOSE IS PRICED BEFORE THE CEILING IS TAKEN ((3)(b)): its lower figure is b786's own record close, from its served bank (row 51) to its
closing row (row 58), the wait on its root answer inside it; the hour at which the close must begin for the act to end inside 12 hours is
the ceiling less that figure. THE OPENING ROW is the act's first step row, relay 2b72f77a at 2026-12-08T19:25:13Z ((3): "the row that begins
the act's step rows"), every hour counted from it. (3)(d)'s default in place of a question: at the hour the close must begin, the scan of
(4) stops at the segment it is in and its height reached is the H of the score. A clause's share is its ceiling; the scan of (4) is priced
at its whole share, since it runs until H is reached or its share or the close's hour ends it.

Usage: python -X utf8 -u tools/b787_price.py write   -- writes data/b787_price.txt and data/b787_price.json (LF, no BOM), each once,
                                                        refused where either stands. No other mode; nothing else written."""
import datetime as dt
import io
import json
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OPEN = dt.datetime(2026, 12, 8, 19, 25, 13)
CEIL, FOUR_BY = 12.0, 4.0
SHARE = {'(6)': 0.5, '(5)': 2.0, '(4)': 7.0}
OUT_T, OUT_J = 'data/b787_price.txt', 'data/b787_price.json'


def steps(act):
    with io.open(os.path.join(ROOT, 'data', '%s_steps.json' % act), encoding='utf-8') as f:
        return json.load(f)['rows']


def t(s):
    return dt.datetime.strptime(s[:19], '%Y-%m-%dT%H:%M:%S')


def span(act, a, b):
    st = steps(act)
    ra, rb = st[a - 1], st[b - 1]
    return dict(act=act, rows=[a, b], commits=[ra['commit'][:8], rb['commit'][:8]], hours=round((t(rb['at']) - t(ra['at'])).total_seconds() / 3600, 2),
                span='%s rows %d to %d, %s to %s' % (act, a, b, ra['at'][11:19], rb['at'][11:19]))


NONE_LIKE = dict(act='-', rows=[], commits=[], hours=None, span='no banked rate; the seat`s estimate, printed so')
LIKE = dict(
    z=('b786`s step zero from its opening row to its step-zero banks` commit (its price table, amendment rows, list, waiting items and citation sections between)', span('b786', 1, 7)),
    c=('b786`s source rows to its weight and corrigendum commit', span('b786', 16, 17)),
    cl=('b786`s record close, from its served bank to its closing row, its close tools, events, root question, the wait on the author`s answer, its root and its closing page inside it', span('b786', 51, 58)),
)
assert LIKE['cl'][1]['commits'] == ['5986f0da', 'f1a316a5'], LIKE['cl']
assert LIKE['z'][1]['commits'] == ['ab7123b6', 'ec4469eb'], LIKE['z']
CLOSE_LO = LIKE['cl'][1]['hours']
CLOSE_BEGIN_BY = round(CEIL - CLOSE_LO, 2)       # ### (3)(b): the hour the close must begin; (3)(d): the scan of (4) stops there
rows = []


def add(key, comp, what, lines, lo, hi, like, kind='flat'):
    L_ = LIKE[like][1] if like else NONE_LIKE
    rows.append(dict(key=key, component=comp, what=what, lines=lines, lo_h=lo, hi_h=hi, kind=kind, summed=True, like=L_))


add('step zero', '0', 'the rest of step zero: the citation sections, the read-first bank and citation check, this table, the intake, the ferry scan, the misses, the step-zero, events and defects banks and the step-zero commit',
    'five banks by hand', 0.30, 0.75, 'z')
add('(2)', '0', 'THE AMENDMENT ROWS of (2)(a) to (2)(m), each entered as an amendment row of this act`s own where a tool reads it from such a row, and the arms set to the ruling`s words per (2)(c)',
    'amendment rows ; the arms', 0.10, 0.40, None)
add('(3)(e)', '0', 'THE FILES WRITTEN AFTER THE LOCK: data/b787_writes_after_lock.txt, as b786 banked its own',
    'one bank', 0.05, 0.25, None)
add('(1)', '0', 'b786 at its weight from its closing and banks, and the corrigendum (cl) to (co), one line each in this act`s corrigendum bank, and the corrigenda row for b786',
    '4 lines ; 1 row', 0.05, 0.30, 'c')
add('timing', '0', 'STEP ZERO`S TWO TIMINGS by a tool committed before its run: one coefficient of the control at the working precision ((5)), and the record`s evaluator in balls at one point near height 651 ((4) PART C)',
    'a tool ; two figures', 0.15, 0.50, None)
add('regs', '1', 'THE THREE REGISTRATIONS [Z], [M], [T] of part 2, each committed alone (data/b787_registration_right_of_1.txt, data/b787_registration_residue_table.txt with its definitions written out, data/b787_registration_trivium.txt), the ferry scan and the registration gate run on each and their verdicts printed',
    'three commits ; six gate runs', 0.20, 0.60, None)
add('(6)', '2', 'THE TRIVIUM RANKS: tools/b787_trivium_ranks.py committed before its run, [C1] and [C2] first, [P1] to [P4] with their seeds, data/b787_trivium_ranks.txt, the score, the lines of FINDINGS and the fact items, pushed at the component`s end ((2)(l)); the share half an hour',
    'a tool ; one bank ; FINDINGS and fact items', 0.25, SHARE['(6)'], None, kind='share')
add('(5)', '3', 'THE RESIDUE TABLE: tools/b787_residue_table.py committed before its run, (R-K1) and (R-K2) first, the fifteen values at two radii and the column at N = 200 where it fits, data/b787_residue_table.txt, (R1) and (R2) scored, the lines and the item at :20621, pushed at the component`s end; the share two hours',
    'a tool ; one bank ; FINDINGS and fact items', 1.00, SHARE['(5)'], None, kind='share')
add('(4)', '4', 'THE CONTROL`S ZEROS TO THE RIGHT OF 1: tools/b787_right_of_1.py committed before its run, (K1) to (K6), the certificate (K7) near height 651, H fixed and committed, the scan from 5,000 to H by appending segments ((2)(i)), the score (Z1) to (Z3), the lines and the fact item, pushed at the component`s end; the share seven hours, begun by hour 4, the scan priced at its whole share',
    'a tool ; the appending bank ; the zeros` bank ; FINDINGS and a fact item', SHARE['(4)'], SHARE['(4)'], None, kind='share')
add('close', '5', 'THE RECORD CLOSE of (2): each commit read back at its remote; the address, ferry and identifier scans; data/b787_closing.txt with (8)`s count, the hours by step with the waits apart, and the root`s answer',
    'one page ; the scans', CLOSE_LO, 2.00, 'cl')

NOW = dt.datetime.utcnow().replace(microsecond=0)
spent = round((NOW - OPEN).total_seconds() / 3600, 2)


def sched(field):
    h, out = spent, {}
    for r in rows:
        if r['summed']:
            out[r['key']] = round(h, 2)
            h += r[field]
    return out, round(h, 2)


lo_sum = round(spent + sum(r['lo_h'] for r in rows), 2)
hi_sum = round(spent + sum(r['hi_h'] for r in rows), 2)
s_lo, end_lo = sched('lo_h')
s_hi, end_hi = sched('hi_h')
# ### (3)(d): the scan of (4) runs to the hour the close must begin, whatever its start; its span at each figure
scan_lo = round(CLOSE_BEGIN_BY - s_lo['(4)'], 2)
scan_hi = round(CLOSE_BEGIN_BY - s_hi['(4)'], 2)


def fmt(h):
    return (OPEN + dt.timedelta(hours=h)).strftime('%Y-%m-%dT%H:%M:%SZ')


J = dict(at=NOW.strftime('%Y-%m-%dT%H:%M:%SZ'), ceiling_h=CEIL, four_begun_by_h=FOUR_BY, four_begun_by=fmt(FOUR_BY), shares_h=SHARE,
         close_lo_h=CLOSE_LO, close_begin_by_h=CLOSE_BEGIN_BY, close_begin_by=fmt(CLOSE_BEGIN_BY), ceiling_ends=fmt(CEIL), opening_row='2026-12-08T19:25:13Z',
         opening_row_reading='the act`s first step row, relay 2b72f77a (the opening row, data/act_current.json committed there)',
         spent_h=spent, lo_sum_h=lo_sum, hi_sum_h=hi_sum, begin_lo=s_lo, begin_hi=s_hi, end_lo_h=end_lo, end_hi_h=end_hi,
         four_begins_lo_h=s_lo['(4)'], four_begins_hi_h=s_hi['(4)'], four_late_lo=s_lo['(4)'] > FOUR_BY, four_late_hi=s_hi['(4)'] > FOUR_BY,
         scan_to_close_lo_h=scan_lo, scan_to_close_hi_h=scan_hi, waits_inside=True, dispatches=[0, 0], rows=rows)
T = ['b787 -- STEP ZERO, (R397)(3)(a), (b): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%s)' % J['at'], '',
     '### written by tools/b787_price.py, committed before its run, from b786`s step rows (data/b786_steps.json), the last record close; its',
     '### json data/b787_price.json written by the same run. Rows are items: the key | the component | what it is | lines | hours, each priced',
     '### beside what a like row took, its two step rows and commits named. An estimate is the seat`s and printed so; a row`s upper figure is',
     '### the seat`s and no cap, save a clause`s share, which is its ceiling by (3)(b). No figure of the navigator`s workspace enters this table.',
     '### Nothing built and no dispatch sent at this act ((2), (13)). THE OPENING ROW is the act`s first step row, relay 2b72f77a at 19:25:13Z,',
     '### data/act_current.json committed there; every hour below counted from it.', '',
     '## THE BANKED TIMINGS THE TABLE READS']
for nm, L_ in LIKE.values():
    T.append('  %s: %s, %.2f h (%s to %s)' % (nm, L_['span'], L_['hours'], L_['commits'][0], L_['commits'][1]))
T += ['', '## THE CLOSE, PRICED FIRST ((3)(b))',
      '  b786`s record close %.2f h (rows 51 to 58, %s to %s), its close tools, events, root question, the wait on its root answer, its root and its closing page inside it: THE CLOSE`S LOWER FIGURE ; the seat`s upper 2.00 h beside it, no cap' % (
          CLOSE_LO, LIKE['cl'][1]['commits'][0], LIKE['cl'][1]['commits'][1]),
      '  THE HOUR THE CLOSE MUST BEGIN for the act to end inside 12 hours: hour %.2f, %s ; BY (3)(d) THE SCAN OF (4) STOPS THERE at the segment it is in, its height reached the H of the score' % (CLOSE_BEGIN_BY, fmt(CLOSE_BEGIN_BY)),
      '  (at the close`s upper figure the hour would be %.2f, %s, printed beside and not governing: the price is the banked figure)' % (CEIL - 2.0, fmt(CEIL - 2.0)),
      '', '## THE TABLE', '  STEP ZERO, SPENT   %.2f h from the opening row (relay 2b72f77a at 19:25:13Z) to this table' % spent]
for r in rows:
    T.append('  %-9s C%-2s %s | %s | %.2f-%.2f h ; like %s, %s h | begins at hour %.2f-%.2f' % (
        r['key'], r['component'], r['what'][:170], r['lines'], r['lo_h'], r['hi_h'], r['like']['span'],
        '-' if r['like'].get('hours') is None else '%.2f' % r['like']['hours'], s_lo[r['key']], s_hi[r['key']]))
T += ['  THE SUM            step zero %.2f + the table %.2f-%.2f = %.2f-%.2f h ; nothing built, no dispatch' % (
    spent, round(lo_sum - spent, 2), round(hi_sum - spent, 2), lo_sum, hi_sum), '',
      '## THE CEILING AND THE SHARES ((R397)(3)(a), (b)): 12 hours of the clock from the opening row; (6) half an hour, (5) two hours, (4) seven hours begun by hour 4; the close priced from b786`s step rows',
      '  the opening row 2026-12-08T19:25:13Z ; (4) BEGUN BY %s (hour 4) ; THE CLOSE BEGUN NO LATER THAN %s (hour %.2f) ; the 12 hours end at %s' % (
          fmt(FOUR_BY), fmt(CLOSE_BEGIN_BY), CLOSE_BEGIN_BY, fmt(CEIL)),
      '  THE LOWER SUM %.2f h against 12 h -> %s ; the upper sum %.2f h beside it, the seat`s, no cap' % (
          lo_sum, ('WITHIN, BY %.2f h' % (CEIL - lo_sum)) if lo_sum <= CEIL else 'OVER', hi_sum),
      '  AT THE LOWER FIGURES (4) begins at hour %.2f (%s) and the close at hour %.2f ; (4) %s ; the scan of (4) has %.2f h to the close`s hour' % (
          s_lo['(4)'], fmt(s_lo['(4)']), s_lo['close'], 'BEGUN BY HOUR 4' if s_lo['(4)'] <= FOUR_BY else 'BEGUN PAST HOUR 4', scan_lo),
      '  AT THE UPPER FIGURES (4) begins at hour %.2f (%s) and the close at hour %.2f ; (4) %s ; the scan of (4) has %.2f h to the close`s hour' % (
          s_hi['(4)'], fmt(s_hi['(4)']), s_hi['close'], 'BEGUN BY HOUR 4' if s_hi['(4)'] <= FOUR_BY else 'BEGUN PAST HOUR 4: (3)(c) lets (4)`s controls start beside (5) where the machine allows, so (4) is begun by hour 4 at the latest', scan_hi),
      '  (3)(d)`s DEFAULT: at hour %.2f (%s) the scan of (4) stops at the segment it is in; its height reached is the H of the score, read by the ranges of [Z] for the nearest H below it, or under 10,000 by the sentence for a route not run to 10,000' % (
          CLOSE_BEGIN_BY, fmt(CLOSE_BEGIN_BY)), '',
      '## THE WAITS, COUNTED INSIDE THE CEILING AND NOT PRICED',
      '  the author`s word where the ruling says to wait (PATHS, :9): a part not found or found with another digest (none at step zero: the two',
      '  parts found at their digests); no question inside a run ((2)(j)); and the root question of (12). Each is printed with its time and',
      '  counted inside the 12 hours ((3)(a)).', '',
      '### ### **THE PRICE TABLE: STEP ZERO %.2f h ; THE CLOSE %.2f h (b786`s) ; (4) BEGUN BY %s (hour 4) ; THE CLOSE BEGUN BY %s (hour %.2f), THE SCAN STOPPING THERE ; THE LOWER SUM %.2f h AGAINST THE CEILING 12 h, %s ; THE UPPER SUM %.2f h ; SHARES (6) 0.5 h, (5) 2 h, (4) 7 h ; NOTHING BUILT, NO DISPATCH ; THE WAITS INSIDE THE CEILING**' % (
          spent, CLOSE_LO, fmt(FOUR_BY), fmt(CLOSE_BEGIN_BY), CLOSE_BEGIN_BY, lo_sum, ('WITHIN BY %.2f h' % (CEIL - lo_sum)) if lo_sum <= CEIL else 'OVER', hi_sum), '']
text = '\n'.join(T)
if sys.argv[1:] != ['write']:
    sys.exit(__doc__)
for p in (OUT_T, OUT_J):
    if os.path.exists(os.path.join(ROOT, p)):
        sys.exit('### %s STANDS -- NOTHING WRITTEN' % p)
with open(os.path.join(ROOT, OUT_T), 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)
with open(os.path.join(ROOT, OUT_J), 'x', encoding='utf-8', newline='\n') as f:
    f.write(json.dumps(J, indent=1, ensure_ascii=False) + '\n')
print(text)
print('written %s and %s' % (OUT_T, OUT_J))
