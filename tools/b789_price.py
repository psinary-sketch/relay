# -*- coding: utf-8 -*-
"""tools/b789_price.py -- b789 step zero, (R399)(3)(a), (b): THE PRICE TABLE from banked rates, the close priced before the ceiling is
taken (b788's, carried under this act's name, its like rows read from b788's and b787's step rows, as (3)(b) names them; b787 the last act
that computed).

Reads b788's and b787's step rows (data/b788_steps.json, data/b787_steps.json) for each like row's span, prices each item of the ferry's
components in (R399)'s order -- the rest of step zero with b788 at its weight and the corrigendum (cs) to (cv) of (1), the list of the files
written after the lock of (3)(e) and the author's words of (7); the two registrations of (3)(c); the certificate of (5); the lowest pair of
(4); the order on the standing of (6); and the record close of (2) -- and schedules them at their lower and upper figures against the
ceiling of 7 hours from the opening row.
THE CLOSE IS PRICED BEFORE THE CEILING IS TAKEN ((3)(b)): from b788's record close (its served bank, row 43, to its closing row, row 51)
and b787's (its last ledger bank, row 53, to its closing row, row 60), each with the wait on its root answer inside it; the close's figure
is the larger of the two, so that the close begins in time at either, the other printed beside; the hour at which the close must begin for
the act to end inside 7 hours is the ceiling less that figure. THE OPENING ROW is the act's first step row, relay 4ef3a6f9 at
2026-12-09T07:14:11Z ((3): "the row that begins the act's step rows"), every hour counted from it. THE SHARES ((3)(b)): (5) half an hour;
(4) four hours of the clock, its controls inside them, begun by hour 2; (6) a quarter of an hour. (3)(d), THE DEFAULT IN PLACE OF A
QUESTION: at the end of (4)'s share, or at the hour the close must begin, the run of (4) stops at the field it is in. (4)'s figure is
priced at its share; the band at -907 is timed at (4) PART C before the share is set against the thirteen fields, and that timing, not
this table, prices the fields.

Usage: python -X utf8 -u tools/b789_price.py write   -- writes data/b789_price.txt and data/b789_price.json (LF, no BOM), each once,
                                                        refused where either stands. No other mode; nothing else written."""
import datetime as dt
import io
import json
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OPEN = dt.datetime(2026, 12, 9, 7, 14, 11)
CEIL, CERT_SHARE, PAIR_SHARE, PAIR_BEGUN_BY, ORDER_SHARE = 7.0, 0.5, 4.0, 2.0, 0.25
OUT_T, OUT_J = 'data/b789_price.txt', 'data/b789_price.json'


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
    z=('b787`s step zero from its opening row to its step-zero banks` commit (its price table, amendment row and timing between)', span('b787', 1, 6)),
    r=('b787`s three registrations, each committed alone, from its worklist`s step-zero row to its last registration', span('b787', 7, 10)),
    k=('b787`s tool of (4) PART A with its controls K1 to K6 by the record`s evaluator in balls and PART C`s timing', span('b787', 24, 26)),
    h=('b787`s nineteen scan segments of PART E with the score of PART F, its registered computation`s run', span('b787', 26, 47)),
    o=('b788`s served tool and the closing lines of OPEN_TRAILS under (R398)(3)(d) and (6)(d)', span('b788', 40, 43)),
    cl8=('b788`s record close, from its served bank to its closing row, its close tools, events, root question, the wait on the author`s answer, its root and its closing page inside it', span('b788', 43, 51)),
    cl7=('b787`s record close, from its last ledger bank to its closing row, its close tools, events, root question, the wait on the author`s answer, its root and its closing page inside it', span('b787', 53, 60)),
)
assert LIKE['cl8'][1]['commits'] == ['8dc1a461', '69a014bb'], LIKE['cl8']
assert LIKE['cl7'][1]['commits'] == ['f6e43b7e', '04ba9fa7'], LIKE['cl7']
assert LIKE['z'][1]['commits'] == ['2b72f77a', 'd5f9e1b9'], LIKE['z']
assert LIKE['r'][1]['commits'] == ['86d7d78d', '70fcf1ee'], LIKE['r']
assert LIKE['k'][1]['commits'] == ['8e3f2988', '33c0521c'], LIKE['k']
assert LIKE['h'][1]['commits'] == ['33c0521c', 'aadfc217'], LIKE['h']
CL = 'cl8' if LIKE['cl8'][1]['hours'] >= LIKE['cl7'][1]['hours'] else 'cl7'
CL_OTHER = 'cl7' if CL == 'cl8' else 'cl8'
CLOSE_LO = LIKE[CL][1]['hours']
CLOSE_BEGIN_BY = round(CEIL - CLOSE_LO, 2)       # ### (3)(b): the hour the close must begin
rows = []


def add(key, comp, what, lines, lo, hi, like):
    L_ = LIKE[like][1] if like else NONE_LIKE
    rows.append(dict(key=key, component=comp, what=what, lines=lines, lo_h=lo, hi_h=hi, like=L_))


add('step zero', '0', 'the rest of step zero: this table, the list of the files written after the lock ((3)(e)), b788 at its weight and the corrigendum (cs) to (cv) with the corrigenda row ((1)), the citation sections, the read-first bank and citation check, the intake, the ferry scan, the misses, the step-zero, events and defects banks and the step-zero commit; tools/b755_list.py read',
    'six banks by hand', 0.30, 0.75, 'z')
add('(3)(c)', '1', 'THE TWO REGISTRATIONS: [H] as data/b789_registration_lowest_pair_c3.txt and [K] as data/b789_registration_certificate_651.txt, each byte for byte from part 2, each committed alone before any run, both gates run on each and their verdicts printed',
    'two banks ; four gate runs', LIKE['r'][1]['hours'], 0.30, 'r')
add('(5)', '2', 'THE CERTIFICATE NEAR HEIGHT 651: tools/b789_certificate.py importing the record`s evaluator unedited, committed before its run; the bound of [K](1) with its proof in data/b789_certificate.txt before use; the controls (K-a) to (K-c); the radius and step committed; the certifying evaluation; one point timed at the first of the eleven roots above 5,000; THE SHARE HALF AN HOUR',
    'a tool ; the bound ; three controls ; one verdict', LIKE['k'][1]['hours'], CERT_SHARE, 'k')
add('(4)', '3', 'THE OFF-LINE PAIR OF [H] AT THIRTEEN FIELDS OF CLASS NUMBER 3: tools/b789_lowest_pair.py committed before its run (tools/b755_list.py read, unedited); the controls (C-1) to (C-5); one band at -907 timed and committed with [H]`s file name before a test field; the fields in rising |D|, the bank appended and committed at each; the scores (i), (iii) and the check (ii); THE SHARE FOUR HOURS, BEGUN BY HOUR 2, priced here at its share, its lower figure b787`s scan',
    'a tool ; five controls ; up to 13 fields', LIKE['h'][1]['hours'], PAIR_SHARE, 'h')
add('(6)', '4', 'THE ORDER ON THE STANDING AT THREE EDITIONS: block [O] banked as data/b789_order_O.txt; RES v2.7, PATHS v1.7 and APTS v7.3 each read by line number against b788`s lists, MET (a closing line in OPEN_TRAILS) or CARRIED (one line, the difference printed); THE SHARE A QUARTER OF AN HOUR',
    'one bank ; up to three lines', LIKE['o'][1]['hours'], ORDER_SHARE, 'o')
add('close', '5', 'THE RECORD CLOSE of (2): each commit read back at its remote; the remote heads in the post-push suite`s place; the address, ferry and identifier scans; data/b789_closing.txt with (8)`s count, the hours by step with the waits apart, and the root`s answer',
    'one page ; the scans', CLOSE_LO, 2.00, CL)

NOW = dt.datetime.utcnow().replace(microsecond=0)
spent = round((NOW - OPEN).total_seconds() / 3600, 2)


def sched(field):
    h, out = spent, {}
    for r in rows:
        out[r['key']] = round(h, 2)
        h += r[field]
    return out, round(h, 2)


lo_sum = round(spent + sum(r['lo_h'] for r in rows), 2)
hi_sum = round(spent + sum(r['hi_h'] for r in rows), 2)
s_lo, end_lo = sched('lo_h')
s_hi, end_hi = sched('hi_h')
assert rows[3]['key'] == '(4)'
pb_lo, pb_hi = s_lo['(4)'], s_hi['(4)']
# ### (3)(d): (4) stops at the end of its share or at the hour the close must begin, whichever comes first
stop_lo = round(min(pb_lo + PAIR_SHARE, CLOSE_BEGIN_BY - ORDER_SHARE), 2)
stop_hi = round(min(pb_hi + PAIR_SHARE, CLOSE_BEGIN_BY - ORDER_SHARE), 2)


def fmt(h):
    return (OPEN + dt.timedelta(hours=h)).strftime('%Y-%m-%dT%H:%M:%SZ')


J = dict(at=NOW.strftime('%Y-%m-%dT%H:%M:%SZ'), ceiling_h=CEIL, ceiling_ends=fmt(CEIL), cert_share_h=CERT_SHARE, pair_share_h=PAIR_SHARE,
         pair_begun_by_h=PAIR_BEGUN_BY, pair_begun_by=fmt(PAIR_BEGUN_BY), order_share_h=ORDER_SHARE,
         close_lo_h=CLOSE_LO, close_like=LIKE[CL][1]['span'], close_other_h=LIKE[CL_OTHER][1]['hours'], close_other_like=LIKE[CL_OTHER][1]['span'],
         close_begin_by_h=CLOSE_BEGIN_BY, close_begin_by=fmt(CLOSE_BEGIN_BY),
         opening_row='2026-12-09T07:14:11Z', opening_row_reading='the act`s first step row, relay 4ef3a6f9 (the opening row, data/act_current.json committed there)',
         spent_h=spent, lo_sum_h=lo_sum, hi_sum_h=hi_sum, begin_lo=s_lo, begin_hi=s_hi, end_lo_h=end_lo, end_hi_h=end_hi,
         pair_begins_lo_h=pb_lo, pair_begins_hi_h=pb_hi, pair_stops_by_lo_h=stop_lo, pair_stops_by_hi_h=stop_hi,
         waits_inside=True, dispatches=[0, 0], rows=rows)
T = ['b789 -- STEP ZERO, (R399)(3)(a), (b): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%s)' % J['at'], '',
     '### written by tools/b789_price.py, committed before its run, from b788`s and b787`s step rows (data/b788_steps.json, data/b787_steps.json),',
     '### the last two acts, b787 the last that computed; its json data/b789_price.json written by the same run. Rows are items: the key | the',
     '### component | what it is | lines | hours, each priced beside what a like row took, its two step rows and commits named. An estimate is',
     '### the seat`s and printed so; a row`s upper figure is the seat`s or the share (3)(b) gives, and no cap beyond the share. No figure of the',
     '### navigator`s workspace enters this table. Nothing built and no dispatch sent at this act ((2), (13)). THE OPENING ROW is the act`s',
     '### first step row, relay 4ef3a6f9 at 07:14:11Z, data/act_current.json committed there; every hour below counted from it.', '',
     '## THE BANKED TIMINGS THE TABLE READS']
for nm, L_ in LIKE.values():
    T.append('  %s: %s, %.2f h (%s to %s)' % (nm, L_['span'], L_['hours'], L_['commits'][0], L_['commits'][1]))
T += ['', '## THE CLOSE, PRICED FIRST ((3)(b))',
      '  b788`s record close %.2f h (%s) and b787`s %.2f h (%s), each with its close tools, events, root question, the wait on its root answer, its root and its closing page inside it' % (
          LIKE['cl8'][1]['hours'], LIKE['cl8'][1]['span'], LIKE['cl7'][1]['hours'], LIKE['cl7'][1]['span']),
      '  THE CLOSE`S FIGURE: the larger, %.2f h (%s), so that the close begins in time at either ; the seat`s upper 2.00 h beside it, no cap' % (CLOSE_LO, LIKE[CL][1]['span']),
      '  THE HOUR THE CLOSE MUST BEGIN for the act to end inside 7 hours: hour %.2f, %s' % (CLOSE_BEGIN_BY, fmt(CLOSE_BEGIN_BY)),
      '  (at the close`s upper figure the hour would be %.2f, %s, printed beside and not governing: the price is the banked figure)' % (CEIL - 2.0, fmt(CEIL - 2.0)),
      '', '## THE TABLE', '  STEP ZERO, SPENT   %.2f h from the opening row (relay 4ef3a6f9 at 07:14:11Z) to this table' % spent]
for r in rows:
    T.append('  %-9s C%-2s %s | %s | %.2f-%.2f h ; like %s, %s h | begins at hour %.2f-%.2f' % (
        r['key'], r['component'], r['what'][:170], r['lines'], r['lo_h'], r['hi_h'], r['like']['span'],
        '-' if r['like'].get('hours') is None else '%.2f' % r['like']['hours'], s_lo[r['key']], s_hi[r['key']]))
T += ['  THE SUM            step zero %.2f + the table %.2f-%.2f = %.2f-%.2f h ; nothing built, no dispatch' % (
    spent, round(lo_sum - spent, 2), round(hi_sum - spent, 2), lo_sum, hi_sum), '',
      '## THE CEILING, THE SHARES AND THE HOURS ((R399)(3)(a), (b), (d)): 7 hours of the clock from the opening row; (5) half an hour; (4) four hours begun by hour 2; (6) a quarter of an hour; the close priced from b788`s and b787`s step rows',
      '  the opening row 2026-12-09T07:14:11Z ; (4) BEGUN BY %s (hour 2) ; THE CLOSE BEGUN NO LATER THAN %s (hour %.2f) ; the 7 hours end at %s' % (
          fmt(PAIR_BEGUN_BY), fmt(CLOSE_BEGIN_BY), CLOSE_BEGIN_BY, fmt(CEIL)),
      '  THE LOWER SUM %.2f h against 7 h -> %s ; the upper sum %.2f h beside it -> %s' % (
          lo_sum, ('WITHIN, BY %.2f h' % (CEIL - lo_sum)) if lo_sum <= CEIL else 'OVER', hi_sum,
          ('WITHIN, BY %.2f h' % (CEIL - hi_sum)) if hi_sum <= CEIL else 'OVER: (3)(d)`s DEFAULT GOVERNS (4)`s run'),
      '  AT THE LOWER FIGURES (4) begins at hour %.2f (%s) and stops by hour %.2f (%s) ; the close at hour %.2f' % (
          pb_lo, 'BY HOUR 2' if pb_lo <= PAIR_BEGUN_BY else 'PAST HOUR 2', stop_lo, fmt(stop_lo), s_lo['close']),
      '  AT THE UPPER FIGURES (4) begins at hour %.2f (%s) and stops by hour %.2f (%s) ; the close at hour %.2f' % (
          pb_hi, 'BY HOUR 2' if pb_hi <= PAIR_BEGUN_BY else 'PAST HOUR 2', stop_hi, fmt(stop_hi), s_hi['close']),
      '  (3)(d)`s DEFAULT: at the end of (4)`s share, or at the hour the close must begin (%s) less (6)`s quarter, the run of (4) stops at the field it is in; the fields scored are those finished, in rising |D|, and the outcome sentences read as [H] gives them for fields not reached' % fmt(CLOSE_BEGIN_BY), '',
      '## THE WAITS, COUNTED INSIDE THE CEILING AND NOT PRICED APART',
      '  the author`s word where the ruling says to wait (PATHS, :9): a part not found or found with another digest (none at step zero: the',
      '  two parts found at their digests); a restart flag that stays set ((2)(p)), put once with [W5] beside it; and the root question of',
      '  (12). Each is printed with its time and counted inside the 7 hours ((3)(a)).', '',
      '### ### **THE PRICE TABLE: STEP ZERO %.2f h ; THE CLOSE %.2f h (the larger of b788`s and b787`s) ; (5) 0.50 h ; (4) 4.00 h BEGUN BY %s (hour 2) ; (6) 0.25 h ; THE CLOSE BEGUN BY %s (hour %.2f) ; THE LOWER SUM %.2f h AGAINST THE CEILING 7 h, %s ; THE UPPER SUM %.2f h ; NOTHING BUILT, NO DISPATCH ; THE WAITS INSIDE THE CEILING**' % (
          spent, CLOSE_LO, fmt(PAIR_BEGUN_BY), fmt(CLOSE_BEGIN_BY), CLOSE_BEGIN_BY, lo_sum, ('WITHIN BY %.2f h' % (CEIL - lo_sum)) if lo_sum <= CEIL else 'OVER', hi_sum), '']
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
