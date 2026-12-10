# -*- coding: utf-8 -*-
"""tools/b792_price.py -- b792 step zero, (R402)(3)(a), (b): THE PRICE TABLE from banked rates, the close priced before the ceiling is
taken (b790's, carried under this act's name by (2)(u), its like rows read from b790's step rows, the last papers act and the last record
close of a papers act, as (3)(b) names them: "the price table prices the close from b790's step rows").

Reads b790's step rows (data/b790_steps.json) for each like row's span, prices each item of the ferry's components in (R402)'s order -- the
rest of step zero, the amendment rows of (2) (made at relay 09ebf3c3 before this table), the list of the files written after the lock of
(3)(c), the waiting items by paper of (3)(d), the question of (3)(e) (put and answered before this table); b791 at its weight and the
corrigendum (de) to (dj) of (1) with the nineteen source rows of (4); the two compositions and editions of (5); the two papers and two
figures entered as files of (6); the four gates of (8); the thirteen ledger lines of (9); and the record close of (2) -- and schedules them
at their lower and upper figures against the ceiling of 6 hours from the opening row.
THE CLOSE IS PRICED BEFORE THE CEILING IS TAKEN ((3)(b)): its lower figure is b790's own record close, from its close tools' commit (row 23)
to its closing row (row 29), the wait on its root answer inside it; the hour at which the close must begin for the act to end inside 6
hours is the ceiling less that figure. THE OPENING ROW is the act's first step row, relay 0b25e424 at 2026-12-10T04:57:25Z ((3): "the row
that begins the act's step rows"), every hour counted from it. (3)(b): the two editions by keys and the two files are written by the end of
the first hour and the last gate is begun by hour 4; its default in place of a question, where the lower sum exceeds the ceiling or the hour
comes: the gates taken in the order of (8), the papers whose gate has not started by hour 4 carried by one line of the closing each,
written and unaltered. The gates are priced from b790's eleven (rows 16 to 18, its waits inside) at four elevenths, the seat's proportion,
printed so.

Usage: python -X utf8 -u tools/b792_price.py write   -- writes data/b792_price.txt and data/b792_price.json (LF, no BOM), each once,
                                                        refused where either stands. No other mode; nothing else written."""
import datetime as dt
import io
import json
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OPEN = dt.datetime(2026, 12, 10, 4, 57, 25)
CEIL, EDITIONS_BY, LAST_GATE_BY = 6.0, 1.0, 4.0
N_GATES = 4
OUT_T, OUT_J = 'data/b792_price.txt', 'data/b792_price.json'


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
    z=('b790`s step zero from its opening row to its step-zero banks` commit (its price table, waiting items, read-first bank, finder and ledger route between)', span('b790', 1, 10)),
    e=('b790`s eleven compositions and editions with their REGISTRY blocks, from its keys tool`s commit to its registry bank`s commit', span('b790', 11, 15)),
    c=('b790`s source row and its ledger route, from its finder`s commit to its papers commit of the row', span('b790', 7, 9)),
    g=('b790`s eleven gates, from its gate reads` commit to its gates` commit, its waits on the author inside', span('b790', 16, 18)),
    cl=('b790`s record close, from its close tools` commit to its closing row, its events, root question, the wait on the author`s answer, its root and its closing page inside it', span('b790', 23, 29)),
)
assert LIKE['cl'][1]['commits'] == ['f5cb2aeb', '14218a99'], LIKE['cl']
assert LIKE['z'][1]['commits'] == ['0f442b2f', '06ef4e79'], LIKE['z']
assert LIKE['g'][1]['commits'] == ['1d81ba3b', '4bf5f352'], LIKE['g']
assert LIKE['e'][1]['commits'] == ['2718be74', '22c90584'], LIKE['e']
assert LIKE['c'][1]['commits'] == ['7e67a75b', '0528671c'], LIKE['c']
CLOSE_LO = LIKE['cl'][1]['hours']
CLOSE_BEGIN_BY = round(CEIL - CLOSE_LO, 2)       # ### (3)(b): the hour the close must begin
GATES_LO = round(LIKE['g'][1]['hours'] * N_GATES / 11, 2)
rows = []


def add(key, comp, what, lines, lo, hi, like):
    L_ = LIKE[like][1] if like else NONE_LIKE
    rows.append(dict(key=key, component=comp, what=what, lines=lines, lo_h=lo, hi_h=hi, like=L_))


add('step zero', '0', 'the rest of step zero: the citation sections, the read-first bank and citation check, this table, the intake, the ferry scan, the misses, the step-zero, events and defects banks and the step-zero commit',
    'five banks by hand', 0.30, 0.75, 'z')
add('(2)', '0', 'THE AMENDMENT ROWS of (R396)(2)(a) to (h), (R397)(2)(l), (m), (R399)(2)(p), (r), (s), (R400)(2)(v) and (R401)(2)(w) to (aa): row 1, (R396)(2)(a), entered straight after the opening row at relay 09ebf3c3, before this table; no other clause read by a tool from such a row',
    'one amendment row, made', 0.00, 0.05, None)
add('(3)(e)', '0', 'THE QUESTION OF (3)(e), put through the composer (data/b792_put_1.json) and answered before this table: The Exclusion Argument enters as the file of the delivery',
    'one question, answered', 0.00, 0.05, None)
add('(3)(c)', '0', 'THE FILES WRITTEN AFTER THE LOCK: data/b792_writes_after_lock.txt, as b790 banked its own',
    'one bank', 0.05, 0.20, None)
add('(3)(d)', '0', 'THE WAITING ITEMS BY PAPER: b790`s tool under this act`s name, committed before its run, for the four papers, each OPEN_TRAILS and ERRATA line naming the paper at its next edition with no closing word, each with its key or CARRIED',
    'a tool ; one bank', 0.15, 0.40, None)
add('(1)(4)', '1', 'b791 at its weight and the corrigendum (de) to (dj), the corrigenda row for b791; the finder of (4) once for the nineteen source rows [SR-10] to [SR-16] and [SR-25] to [SR-35], each found entered in BIBLIOGRAPHY in the form of its rows, [SR-32] and [SR-35] as rows with no file, each not found carried by one line',
    '6 lines ; 1 row ; up to 19 rows', LIKE['c'][1]['hours'], 1.00, 'c')
add('(5)', '2', 'THE TWO COMPOSITIONS AND EDITIONS: tools/b792_keys.py committed before its run (date 2026-12-10, 2 papers, 17 keys), each composition against part 2`s size and sha256, each edition a new file with its REGISTRY block; the papers` commits pushed and read back; WRITTEN BY HOUR 1',
    'a tool ; two editions ; two blocks', max(round(LIKE['e'][1]['hours'] * 2 / 11, 2), 0.15), 0.60, 'e')
add('(6)', '2', 'THE TWO PAPERS AND TWO FIGURES AS FILES: The Exclusion Argument v1.0 (the word of (3)(e) given) and the Alpoge keystone v1.0 with its two figures, byte for byte under block [E]`s names, the row update of 1.5a-9 with the dated notes at 1.5a-1, 1.5a-2 and the Four Presentations` earlier row, the new row after 1.5a-11; the edition finder read first; WRITTEN BY HOUR 1',
    'four files ; two rows ; three notes', 0.15, 0.50, None)
add('(8)', '3', 'THE FOUR GATES in the order of (8): the builder in check mode, the gate`s lines whole, the questions of (8)(c) (one each for the two new papers whatever the gate prints) and the waits apart, each paper entered on the author`s word; priced at four elevenths of b790`s eleven, its waits inside; THE LAST GATE BEGUN BY HOUR 4',
    'four gates ; the questions', GATES_LO, 2.00, 'g')
add('(9)', '3', 'THE LEDGER LINES [L1] TO [L13] AND THE REGISTRY ROWS AND NOTES, appended, each read back at the papers` remote; the corrigendum lines (de) to (dj)',
    'thirteen lines ; six lines', 0.15, 0.50, None)
add('close', '4', 'THE RECORD CLOSE of (2): each commit read back at its remote; the address, ferry and identifier scans; data/b792_closing.txt with (11)`s count, the hours by step with the waits apart, and the root`s answer',
    'one page ; the scans', CLOSE_LO, 1.50, 'cl')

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
assert rows[6]['key'] == '(5)' and rows[7]['key'] == '(6)' and rows[8]['key'] == '(8)'
ed_lo = round(s_lo['(6)'] + rows[7]['lo_h'], 2)
ed_hi = round(s_hi['(6)'] + rows[7]['hi_h'], 2)
# ### the last gate begins one quarter of the gates' figure before their end
lg_lo = round(s_lo['(8)'] + rows[8]['lo_h'] * (N_GATES - 1) / N_GATES, 2)
lg_hi = round(s_hi['(8)'] + rows[8]['hi_h'] * (N_GATES - 1) / N_GATES, 2)


def fmt(h):
    return (OPEN + dt.timedelta(hours=h)).strftime('%Y-%m-%dT%H:%M:%SZ')


J = dict(at=NOW.strftime('%Y-%m-%dT%H:%M:%SZ'), ceiling_h=CEIL, editions_by_h=EDITIONS_BY, editions_by=fmt(EDITIONS_BY), last_gate_by_h=LAST_GATE_BY,
         last_gate_by=fmt(LAST_GATE_BY), close_lo_h=CLOSE_LO, close_begin_by_h=CLOSE_BEGIN_BY, close_begin_by=fmt(CLOSE_BEGIN_BY), ceiling_ends=fmt(CEIL),
         opening_row='2026-12-10T04:57:25Z', opening_row_reading='the act`s first step row, relay 0b25e424 (the opening row, data/act_current.json committed there)',
         spent_h=spent, lo_sum_h=lo_sum, hi_sum_h=hi_sum, begin_lo=s_lo, begin_hi=s_hi, end_lo_h=end_lo, end_hi_h=end_hi,
         editions_done_lo_h=ed_lo, editions_done_hi_h=ed_hi, last_gate_begins_lo_h=lg_lo, last_gate_begins_hi_h=lg_hi,
         gates_lo_reading='four elevenths of b790`s eleven gates (%.2f h), the seat`s proportion' % LIKE['g'][1]['hours'],
         waits_inside=True, dispatches=[0, 0], rows=rows)
T = ['b792 -- STEP ZERO, (R402)(3)(a), (b): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%s)' % J['at'], '',
     '### written by tools/b792_price.py, committed before its run, from b790`s step rows (data/b790_steps.json), the last papers act and its',
     '### record close; its json data/b792_price.json written by the same run. Rows are items: the key | the component | what it is | lines |',
     '### hours, each priced beside what a like row took, its two step rows and commits named. An estimate is the seat`s and printed so; a row`s',
     '### upper figure is the seat`s and no cap. No figure of the navigator`s workspace enters this table. Nothing built and no dispatch sent',
     '### at this act ((2), (15)). THE OPENING ROW is the act`s first step row, relay 0b25e424 at 04:57:25Z, data/act_current.json committed',
     '### there; every hour below counted from it.', '',
     '## THE BANKED TIMINGS THE TABLE READS']
for nm, L_ in LIKE.values():
    T.append('  %s: %s, %.2f h (%s to %s)' % (nm, L_['span'], L_['hours'], L_['commits'][0], L_['commits'][1]))
T += ['', '## THE CLOSE, PRICED FIRST ((3)(b))',
      '  b790`s record close %.2f h (rows 23 to 29, %s to %s), its close tools, events, root question, the wait on its root answer, its root and its closing page inside it: THE CLOSE`S LOWER FIGURE ; the seat`s upper 1.50 h beside it, no cap' % (
          CLOSE_LO, LIKE['cl'][1]['commits'][0], LIKE['cl'][1]['commits'][1]),
      '  THE HOUR THE CLOSE MUST BEGIN for the act to end inside 6 hours: hour %.2f, %s' % (CLOSE_BEGIN_BY, fmt(CLOSE_BEGIN_BY)),
      '  (at the close`s upper figure the hour would be %.2f, %s, printed beside and not governing: the price is the banked figure)' % (CEIL - 1.5, fmt(CEIL - 1.5)),
      '', '## THE TABLE', '  STEP ZERO, SPENT   %.2f h from the opening row (relay 0b25e424 at 04:57:25Z) to this table' % spent]
for r in rows:
    T.append('  %-9s C%-2s %s | %s | %.2f-%.2f h ; like %s, %s h | begins at hour %.2f-%.2f' % (
        r['key'], r['component'], r['what'][:170], r['lines'], r['lo_h'], r['hi_h'], r['like']['span'],
        '-' if r['like'].get('hours') is None else '%.2f' % r['like']['hours'], s_lo[r['key']], s_hi[r['key']]))
T += ['  THE SUM            step zero %.2f + the table %.2f-%.2f = %.2f-%.2f h ; nothing built, no dispatch' % (
    spent, round(lo_sum - spent, 2), round(hi_sum - spent, 2), lo_sum, hi_sum), '',
      '## THE CEILING AND THE HOURS ((R402)(3)(a), (b)): 6 hours of the clock from the opening row; the two editions and the two files by hour 1; the last gate begun by hour 4; the close priced from b790`s step rows',
      '  the opening row 2026-12-10T04:57:25Z ; THE EDITIONS AND FILES BY %s (hour 1) ; THE LAST GATE BEGUN BY %s (hour 4) ; THE CLOSE BEGUN NO LATER THAN %s (hour %.2f) ; the 6 hours end at %s' % (
          fmt(EDITIONS_BY), fmt(LAST_GATE_BY), fmt(CLOSE_BEGIN_BY), CLOSE_BEGIN_BY, fmt(CEIL)),
      '  THE LOWER SUM %.2f h against 6 h -> %s ; the upper sum %.2f h beside it, the seat`s, no cap%s' % (
          lo_sum, ('WITHIN, BY %.2f h' % (CEIL - lo_sum)) if lo_sum <= CEIL else 'OVER', hi_sum,
          '' if lo_sum <= CEIL else ' ; (3)(b)`s DEFAULT GOVERNS: the gates in the order of (8), the papers whose gate has not started by hour 4 carried'),
      '  AT THE LOWER FIGURES the editions and files are written by hour %.2f (%s) ; the last gate begins at hour %.2f (%s) ; the close at hour %.2f' % (
          ed_lo, 'BY HOUR 1' if ed_lo <= EDITIONS_BY else 'PAST HOUR 1', lg_lo, 'BY HOUR 4' if lg_lo <= LAST_GATE_BY else 'PAST HOUR 4', s_lo['close']),
      '  AT THE UPPER FIGURES the editions and files are written by hour %.2f (%s) ; the last gate begins at hour %.2f (%s) ; the close at hour %.2f' % (
          ed_hi, 'BY HOUR 1' if ed_hi <= EDITIONS_BY else 'PAST HOUR 1', lg_hi, 'BY HOUR 4' if lg_hi <= LAST_GATE_BY else 'PAST HOUR 4', s_hi['close']),
      '  (3)(b)`s DEFAULT: at hour 4 (%s) the gates not begun are not begun; each such paper, written and unaltered, is carried to the next act by one line of the closing' % fmt(LAST_GATE_BY), '',
      '## THE WAITS, COUNTED INSIDE THE CEILING AND NOT PRICED APART',
      '  the author`s word where the ruling says to wait (PATHS, :9): a file not found or found with another digest (none at step zero: the',
      '  seven files found at their digests); the act`s date by the keys tool another day ((5)(c)); the question of (3)(e), put and answered',
      '  before this table; the questions of (8)(c), one for each new paper and one for each edition whose gate prints an item; and the root',
      '  question of (14). Each is printed with its time and counted inside the 6 hours ((3)(a)).', '',
      '### ### **THE PRICE TABLE: STEP ZERO %.2f h ; THE CLOSE %.2f h (b790`s) ; THE EDITIONS AND FILES BY %s (hour 1) ; THE LAST GATE BEGUN BY %s (hour 4) ; THE CLOSE BEGUN BY %s (hour %.2f) ; THE LOWER SUM %.2f h AGAINST THE CEILING 6 h, %s ; THE UPPER SUM %.2f h ; NOTHING BUILT, NO DISPATCH ; THE WAITS INSIDE THE CEILING**' % (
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
