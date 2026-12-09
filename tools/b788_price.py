# -*- coding: utf-8 -*-
"""tools/b788_price.py -- b788 step zero, (R398)(3)(a), (b): THE PRICE TABLE from banked rates, the close priced before the ceiling is
taken (b787's, carried under this act's name, its like rows read from b786's step rows, the last papers act and the last record close of
a papers act, as (3)(b) names them).

Reads b786's step rows (data/b786_steps.json) for each like row's span, prices each item of the ferry's components in (R398)'s order -- the
rest of step zero, the amendment rows of (2), the list of the files written after the lock of (3)(c), the waiting items by paper of (3)(d);
b787 at its weight and the corrigendum (cp) to (cr) of (1) with the source rows of (4); the seven compositions and editions of (5); the seven
gates of (6); and the record close of (2) -- and schedules them at their lower and upper figures against the ceiling of 6 hours from the
opening row.
THE CLOSE IS PRICED BEFORE THE CEILING IS TAKEN ((3)(b)): its lower figure is b786's own record close, from its served bank (row 51) to its
closing row (row 58), the wait on its root answer inside it; the hour at which the close must begin for the act to end inside 6 hours is the
ceiling less that figure. THE OPENING ROW is the act's first step row, relay 848418ea at 2026-12-09T01:33:14Z ((3): "the row that begins
the act's step rows"), every hour counted from it. (3)(b): the seven editions are written by the end of the second hour and the last gate is
begun by hour 4; its default in place of a question, where the lower sum exceeds the ceiling or the hour comes: the gates taken in the order
of (6), the editions whose gate has not started by that hour carried by one line of the closing each, written and unaltered. The gates are
priced from b786's thirteen (rows 17 to 45, its waits inside) at seven thirteenths, the seat's proportion, printed so.

Usage: python -X utf8 -u tools/b788_price.py write   -- writes data/b788_price.txt and data/b788_price.json (LF, no BOM), each once,
                                                        refused where either stands. No other mode; nothing else written."""
import datetime as dt
import io
import json
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OPEN = dt.datetime(2026, 12, 9, 1, 33, 14)
CEIL, EDITIONS_BY, LAST_GATE_BY = 6.0, 2.0, 4.0
OUT_T, OUT_J = 'data/b788_price.txt', 'data/b788_price.json'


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
    e=('b786`s thirteen compositions and editions with their REGISTRY blocks, from its step-zero banks to its last editions` commit', span('b786', 7, 12)),
    c=('b786`s weight, corrigendum and source rows, from its last editions` commit to its corrigendum commit', span('b786', 12, 17)),
    g=('b786`s thirteen gates, from its corrigendum commit to its last gate`s row, its waits on the author inside', span('b786', 17, 45)),
    cl=('b786`s record close, from its served bank to its closing row, its close tools, events, root question, the wait on the author`s answer, its root and its closing page inside it', span('b786', 51, 58)),
)
assert LIKE['cl'][1]['commits'] == ['5986f0da', 'f1a316a5'], LIKE['cl']
assert LIKE['z'][1]['commits'] == ['ab7123b6', 'ec4469eb'], LIKE['z']
assert LIKE['g'][1]['commits'] == ['f72bf18a', '94b46560'], LIKE['g']
CLOSE_LO = LIKE['cl'][1]['hours']
CLOSE_BEGIN_BY = round(CEIL - CLOSE_LO, 2)       # ### (3)(b): the hour the close must begin
GATES_LO = round(LIKE['g'][1]['hours'] * 7 / 13, 2)
rows = []


def add(key, comp, what, lines, lo, hi, like):
    L_ = LIKE[like][1] if like else NONE_LIKE
    rows.append(dict(key=key, component=comp, what=what, lines=lines, lo_h=lo, hi_h=hi, like=L_))


add('step zero', '0', 'the rest of step zero: the citation sections, the read-first bank and citation check, this table, the intake, the ferry scan, the misses, the step-zero, events and defects banks and the step-zero commit',
    'five banks by hand', 0.30, 0.75, 'z')
add('(2)', '0', 'THE AMENDMENT ROWS of (R396)(2)(a) to (h), (R397)(2)(l), (m) and (R398)(2)(n), (o), each entered as an amendment row of this act`s own where a tool reads it from such a row, the delete arms set to (n)`s words',
    'amendment rows ; the arms', 0.10, 0.40, None)
add('(3)(c)', '0', 'THE FILES WRITTEN AFTER THE LOCK: data/b788_writes_after_lock.txt, as b786 banked its own',
    'one bank', 0.05, 0.25, None)
add('(3)(d)', '0', 'THE WAITING ITEMS BY PAPER: b786`s tool under this act`s name, committed before its run, for the seven papers, each line with its key, [D]`s word, (R396)[D]`s word or CARRIED',
    'a tool ; one bank', 0.15, 0.40, None)
add('(1)(4)', '1', 'b787 at its weight and the corrigendum (cp) to (cr), the corrigenda row for b787; the finder of (4) once over the five files, each row found entered in BIBLIOGRAPHY`s section 14 with its gate item`s closing line, each not found carried by one line; b787`s two fact items for The Residue',
    '3 lines ; 1 row ; up to 5 rows', LIKE['c'][1]['hours'], 0.75, 'c')
add('(5)', '2', 'THE SEVEN COMPOSITIONS AND EDITIONS: tools/b788_keys.py committed before its run (date 2026-12-09, 7 papers, 106 keys), each composition against part 2`s size and sha256, each edition a new file with its REGISTRY block, the two titles` rows, the served items` closing lines; the papers` commits pushed and read back; WRITTEN BY HOUR 2',
    'a tool ; seven editions ; seven blocks', max(LIKE['e'][1]['hours'], 0.20), 0.60, 'e')
add('(6)', '3', 'THE SEVEN GATES in the order of (6): the builder in check mode, the gate`s lines whole, the order on the standing at four gates beside [O], the questions of (6)(c) and the waits apart, each entry in its predecessor`s place on the author`s word; priced at seven thirteenths of b786`s thirteen, its waits inside; THE LAST GATE BEGUN BY HOUR 4',
    'seven gates ; the questions', GATES_LO, 2.50, 'g')
add('close', '4', 'THE RECORD CLOSE of (2): each commit read back at its remote; the address, ferry and identifier scans; data/b788_closing.txt with (8)`s count, the hours by step with the waits apart, and the root`s answer',
    'one page ; the scans', CLOSE_LO, 2.00, 'cl')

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
ed_lo = round(s_lo['(5)'] + rows[5]['lo_h'], 2)
ed_hi = round(s_hi['(5)'] + rows[5]['hi_h'], 2)
# ### the last gate begins one seventh of the gates' figure before their end
lg_lo = round(s_lo['(6)'] + rows[6]['lo_h'] * 6 / 7, 2)
lg_hi = round(s_hi['(6)'] + rows[6]['hi_h'] * 6 / 7, 2)
assert rows[5]['key'] == '(5)' and rows[6]['key'] == '(6)'


def fmt(h):
    return (OPEN + dt.timedelta(hours=h)).strftime('%Y-%m-%dT%H:%M:%SZ')


J = dict(at=NOW.strftime('%Y-%m-%dT%H:%M:%SZ'), ceiling_h=CEIL, editions_by_h=EDITIONS_BY, editions_by=fmt(EDITIONS_BY), last_gate_by_h=LAST_GATE_BY,
         last_gate_by=fmt(LAST_GATE_BY), close_lo_h=CLOSE_LO, close_begin_by_h=CLOSE_BEGIN_BY, close_begin_by=fmt(CLOSE_BEGIN_BY), ceiling_ends=fmt(CEIL),
         opening_row='2026-12-09T01:33:14Z', opening_row_reading='the act`s first step row, relay 848418ea (the opening row, data/act_current.json committed there)',
         spent_h=spent, lo_sum_h=lo_sum, hi_sum_h=hi_sum, begin_lo=s_lo, begin_hi=s_hi, end_lo_h=end_lo, end_hi_h=end_hi,
         editions_done_lo_h=ed_lo, editions_done_hi_h=ed_hi, last_gate_begins_lo_h=lg_lo, last_gate_begins_hi_h=lg_hi,
         gates_lo_reading='seven thirteenths of b786`s thirteen gates (%.2f h), the seat`s proportion' % LIKE['g'][1]['hours'],
         waits_inside=True, dispatches=[0, 0], rows=rows)
T = ['b788 -- STEP ZERO, (R398)(3)(a), (b): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%s)' % J['at'], '',
     '### written by tools/b788_price.py, committed before its run, from b786`s step rows (data/b786_steps.json), the last papers act and its',
     '### record close; its json data/b788_price.json written by the same run. Rows are items: the key | the component | what it is | lines |',
     '### hours, each priced beside what a like row took, its two step rows and commits named. An estimate is the seat`s and printed so; a row`s',
     '### upper figure is the seat`s and no cap. No figure of the navigator`s workspace enters this table. Nothing built and no dispatch sent',
     '### at this act ((2), (13)). THE OPENING ROW is the act`s first step row, relay 848418ea at 01:33:14Z, data/act_current.json committed',
     '### there; every hour below counted from it.', '',
     '## THE BANKED TIMINGS THE TABLE READS']
for nm, L_ in LIKE.values():
    T.append('  %s: %s, %.2f h (%s to %s)' % (nm, L_['span'], L_['hours'], L_['commits'][0], L_['commits'][1]))
T += ['', '## THE CLOSE, PRICED FIRST ((3)(b))',
      '  b786`s record close %.2f h (rows 51 to 58, %s to %s), its close tools, events, root question, the wait on its root answer, its root and its closing page inside it: THE CLOSE`S LOWER FIGURE ; the seat`s upper 2.00 h beside it, no cap' % (
          CLOSE_LO, LIKE['cl'][1]['commits'][0], LIKE['cl'][1]['commits'][1]),
      '  THE HOUR THE CLOSE MUST BEGIN for the act to end inside 6 hours: hour %.2f, %s' % (CLOSE_BEGIN_BY, fmt(CLOSE_BEGIN_BY)),
      '  (at the close`s upper figure the hour would be %.2f, %s, printed beside and not governing: the price is the banked figure)' % (CEIL - 2.0, fmt(CEIL - 2.0)),
      '', '## THE TABLE', '  STEP ZERO, SPENT   %.2f h from the opening row (relay 848418ea at 01:33:14Z) to this table' % spent]
for r in rows:
    T.append('  %-9s C%-2s %s | %s | %.2f-%.2f h ; like %s, %s h | begins at hour %.2f-%.2f' % (
        r['key'], r['component'], r['what'][:170], r['lines'], r['lo_h'], r['hi_h'], r['like']['span'],
        '-' if r['like'].get('hours') is None else '%.2f' % r['like']['hours'], s_lo[r['key']], s_hi[r['key']]))
T += ['  THE SUM            step zero %.2f + the table %.2f-%.2f = %.2f-%.2f h ; nothing built, no dispatch' % (
    spent, round(lo_sum - spent, 2), round(hi_sum - spent, 2), lo_sum, hi_sum), '',
      '## THE CEILING AND THE HOURS ((R398)(3)(a), (b)): 6 hours of the clock from the opening row; the seven editions by hour 2; the last gate begun by hour 4; the close priced from b786`s step rows',
      '  the opening row 2026-12-09T01:33:14Z ; THE EDITIONS BY %s (hour 2) ; THE LAST GATE BEGUN BY %s (hour 4) ; THE CLOSE BEGUN NO LATER THAN %s (hour %.2f) ; the 6 hours end at %s' % (
          fmt(EDITIONS_BY), fmt(LAST_GATE_BY), fmt(CLOSE_BEGIN_BY), CLOSE_BEGIN_BY, fmt(CEIL)),
      '  THE LOWER SUM %.2f h against 6 h -> %s ; the upper sum %.2f h beside it, the seat`s, no cap%s' % (
          lo_sum, ('WITHIN, BY %.2f h' % (CEIL - lo_sum)) if lo_sum <= CEIL else 'OVER', hi_sum,
          '' if lo_sum <= CEIL else ' ; (3)(b)`s DEFAULT GOVERNS: the gates in the order of (6), the editions whose gate has not started by hour 4 carried'),
      '  AT THE LOWER FIGURES the editions are written by hour %.2f (%s) ; the last gate begins at hour %.2f (%s) ; the close at hour %.2f' % (
          ed_lo, 'BY HOUR 2' if ed_lo <= EDITIONS_BY else 'PAST HOUR 2', lg_lo, 'BY HOUR 4' if lg_lo <= LAST_GATE_BY else 'PAST HOUR 4', s_lo['close']),
      '  AT THE UPPER FIGURES the editions are written by hour %.2f (%s) ; the last gate begins at hour %.2f (%s) ; the close at hour %.2f' % (
          ed_hi, 'BY HOUR 2' if ed_hi <= EDITIONS_BY else 'PAST HOUR 2', lg_hi, 'BY HOUR 4' if lg_hi <= LAST_GATE_BY else 'PAST HOUR 4', s_hi['close']),
      '  (3)(b)`s DEFAULT: at hour 4 (%s) the gates not begun are not begun; each such edition, written and unaltered, is carried to the next act by one line of the closing' % fmt(LAST_GATE_BY), '',
      '## THE WAITS, COUNTED INSIDE THE CEILING AND NOT PRICED APART',
      '  the author`s word where the ruling says to wait (PATHS, :9): a part not found or found with another digest (none at step zero: the',
      '  three parts found at their digests); the questions of (6)(c), one for each gate that prints an item and one for the rest together; a',
      '  title a tool refuses ((5)(i)); and the root question of (12). Each is printed with its time and counted inside the 6 hours ((3)(a)).', '',
      '### ### **THE PRICE TABLE: STEP ZERO %.2f h ; THE CLOSE %.2f h (b786`s) ; THE EDITIONS BY %s (hour 2) ; THE LAST GATE BEGUN BY %s (hour 4) ; THE CLOSE BEGUN BY %s (hour %.2f) ; THE LOWER SUM %.2f h AGAINST THE CEILING 6 h, %s ; THE UPPER SUM %.2f h ; NOTHING BUILT, NO DISPATCH ; THE WAITS INSIDE THE CEILING**' % (
          spent, CLOSE_LO, fmt(EDITIONS_BY), fmt(LAST_GATE_BY), fmt(CLOSE_BEGIN_BY), CLOSE_BEGIN_BY, lo_sum, ('WITHIN BY %.2f h' % (CEIL - lo_sum)) if lo_sum <= CEIL else 'OVER', hi_sum), '']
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
