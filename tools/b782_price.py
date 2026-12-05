# -*- coding: utf-8 -*-
"""tools/b782_price.py -- b782 step zero, (R392)(3): THE PRICE TABLE from banked rates, before Component 1 (b779's, carried under this
act's name, its like rows read from the step rows of b779, the act of eight gates, and of b781, the act of one edition, one gate and one
annotation's like).

Reads b779's and b781's step rows (data/b779_steps.json, data/b781_steps.json) for each like row's span, prices each item of the ferry's
components in (R392)'s order -- the rest of step zero; b781 at its weight and the corrigendum (bo) to (bq) of (1), the annotation [A1] and
[A2] of (4); the keys tool and the six editions of (5) with their REGISTRY blocks of (5)(f); the reference tool of (7), the builder's check
and the gate's tools, and the six editions to the gate of (6) in its order; the fact items [K1] to [K3] of (8), the record close -- and
schedules them at their lower and upper figures against the ceiling of 9 hours from the opening row, the waits for the author's words
counted inside it, the editions and the annotation written by hour 2 and the last gate begun by hour 7. THE OPENING ROW is the act's first
step row, relay cad2b579 at 2026-12-05T17:22:36Z ((3): "the row that begins the act's step rows"), and every hour of this table is counted
from it. (3)'s default in place of a question: where the lower sum exceeds the ceiling, the gates stand in (6)'s order and each edition
whose gate is not begun by hour 7 at the lower figures is carried to the next act by one line of the closing, written and unaltered; no
other item is dropped. The waits are not priced; each is printed with its times, and each counts inside the 9 hours.

Usage: python -X utf8 -u tools/b782_price.py write   -- writes data/b782_price.txt and data/b782_price.json (LF, no BOM), each once,
                                                        refused where either stands. No other mode; nothing else written."""
import datetime as dt
import io
import json
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OPEN = dt.datetime(2026, 12, 5, 17, 22, 36)
CEIL, BEGIN_BY, GATE_BY = 9.0, 2.0, 7.0
OUT_T, OUT_J = 'data/b782_price.txt', 'data/b782_price.json'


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
    z=('b781`s price tool to its step-zero banks` commit (its ladder tool`s commits between)', span('b781', 4, 8)),
    c=('b781`s step-zero banks to its weight and corrigendum commit', span('b781', 8, 9)),
    a=('b781`s fact items tool to the papers` commit of its fact items and dated FINDINGS line (its ladder banks between)', span('b781', 21, 23)),
    k=('b779`s keys tool under its name, its eight editions` papers commit and the editions banks', span('b779', 11, 13)),
    ln=('b779`s ledgers tool, the papers` commit of eight REGISTRY blocks and the ledgers banks', span('b779', 14, 16)),
    rf=('b779`s reference tool`s wrapper and its bank', span('b779', 21, 22)),
    g=('b781`s builder check, its gate tool, repaired once, and the gate`s banks with the seat`s read', span('b781', 13, 17)),
    gr=('b779`s Instructions put to the gate after the Residue`s entry: its gate, read, question, the author`s word, a needle repaired and the entry', span('b779', 28, 31)),
    o=('b779`s fact items tool, repaired once, the papers` commit of eight OPEN_TRAILS lines and its banks', span('b779', 41, 44)),
    cl=('b781`s record close from its fact items` papers commit to its closing, of which 0.09 h a wait on the author`s answer at the root', span('b781', 23, 29)),
)
assert LIKE['cl'][1]['hours'] == 0.61, LIKE['cl']
assert LIKE['gr'][1]['hours'] == 0.54, LIKE['gr']
rows = []


def add(key, comp, what, lines, lo, hi, like, kind='flat'):
    L_ = LIKE[like][1] if like else NONE_LIKE
    rows.append(dict(key=key, component=comp, what=what, lines=lines, lo_h=lo, hi_h=hi, kind=kind, summed=True, like=L_))


# ### part 2's EACH EDITION (data/b782_keys.txt :6-:11), in its order, with each paper's keys
EDS = [('E1', 'Simplicity of Riemann Zeros, v2_0_0 to v2_0_1', 11), ('E2', 'Balance and Positivity, v1_0_0 to v1_0_1', 14),
       ('E3', 'Index Arity at the Critical Line, v1_1 to v1_2', 11), ('E4', 'The Pair {2, 3} and the Seven Quadratic Fields of Conductor Dividing 24, v1_0 to v1_1', 13),
       ('E5', 'The Level Curves of the Real Part of xi, v1_0_0 to v1_0_1', 6), ('E6', 'Invariance Barriers in Analytic Number Theory, v2_1 to v2_2', 9)]
assert sum(n for _k, _t, n in EDS) == 64
# ### (6)'s order
GATES = [('G1', 'Simplicity of Riemann Zeros (v2.0.1)'), ('G2', 'Balance and Positivity (v1.0.1)'), ('G3', 'Index Arity at the Critical Line (v1.2)'),
         ('G4', 'The Pair {2, 3} and the Seven Quadratic Fields of Conductor Dividing 24 (v1.1)'), ('G5', 'The Level Curves of the Real Part of xi (v1.0.1)'),
         ('G6', 'Invariance Barriers in Analytic Number Theory (v2.2)')]
add('step zero', '0', 'the rest of step zero: the citation sections, the read-first bank and citation check, this table, the intake, the ferry scan, the misses, the step-zero, events and defects banks and the step-zero commit',
    'five banks by hand', 0.25, 0.75, 'z')
add('(1)', '1', 'b781 at its weight from its closing and banks, and the corrigendum (bo) to (bq), one line each in this act`s corrigendum bank, and the corrigenda row for b781',
    '3 lines ; 1 row', 0.10, 0.40, 'c')
add('(4)', '1', 'THE ANNOTATION [A1] at the end of FINDINGS and [A2] at the end of OPEN_TRAILS by a tool committed before its run, each HEAD`s bytes a prefix of the new, the papers` commit, each line read back at the papers` remote',
    '2 ledger lines', 0.20, 0.60, 'a', kind='annotation')
add('keys', '2', 'THE KEYS TOOL tools/b782_keys.py, b779`s under this act`s name, its date 2026-12-05: part 2`s 64 keys in its order, each anchor found once or the key returned, each composition against part 2`s expected size and sha256, each edition written beside its source and read back; committed before its run',
    'a rename and its paths', 0.10, 0.40, 'k')
for key, title, nk in EDS:
    add(key, '2', '%s: the source confirmed by its digest, %d keys, the composition`s digest, the new file written and read back, the papers` commit' % (title, nk),
        'keys %d' % nk, 0.03, 0.15, None, kind='edition')
add('lines', '2', 'THE LEDGERS of (5)(f): one REGISTRY block for each edition written, in the form b781 wrote, by a tool committed before its run; the papers` commit and its banks',
    'six REGISTRY blocks', 0.30, 1.00, 'ln')
add('(7)', '3', 'THE REFERENCE TOOL tools/refcompare.py as b781 kept it, run at each gate over the blocks [MAP] of (R387), (R388) and (R390), written by nothing',
    'a run at each gate', 0.10, 0.40, 'rf')
add('gate tools', '3', 'THE BUILDER`S CHECK MODE over the gated clone with the edition added ((6)(a)), THE GATE of (S)(3) (a) to (e) and THE SWEEP of (S)(5) carried from b781 to six editions and the papers then inside, the headings` and lead-ins` count and the sentences about a source ((6)(c)), the entry tool for a paper not inside ((6)(e)); each committed before its run',
    'carried tools ; six subjects', 0.40, 1.25, 'g')
for key, title in GATES:
    add(key, '3', '%s to the gate: the builder in its check mode first; lines (a) to (e) printed whole with the reference tool`s print beside (c); one question, enter or not, its wait printed; an entry rebuilds the two generated files, committed, pushed by the gated push and read back' % title,
        'one check ; one gate ; one question ; an entry or none', 0.30, 0.90, 'gr', kind='gate')
add('(8)', '4', 'THE FACT ITEMS [K1] to [K3] of part 3`s block [F] as OPEN_TRAILS lines, by a tool committed before its run', '3 ledger lines', 0.15, 0.50, 'o')
add('close', '4', 'THE RECORD CLOSE of (2): each commit read back at its remote; each edition`s digest beside part 2`s and each ledger`s old bytes a prefix of its new; the address, ferry and identifier scans; data/b782_closing.txt with (9)`s count, the hours by step with the waits apart, and the root`s answer',
    'one page ; the scans', 0.75, 2.00, 'cl')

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
eds = [r['key'] for r in rows if r['kind'] == 'edition']
gates = [r['key'] for r in rows if r['kind'] == 'gate']
last, lastg = eds[-1], gates[-1]
late_lo = [k for k in eds + ['(4)'] if s_lo[k] > BEGIN_BY]
late_hi = [k for k in eds + ['(4)'] if s_hi[k] > BEGIN_BY]
lateg_lo = [k for k in gates if s_lo[k] > GATE_BY]
lateg_hi = [k for k in gates if s_hi[k] > GATE_BY]
carried = lateg_lo if lo_sum > CEIL else []   # ### (3)'s default: only where the lower sum exceeds the ceiling


def fmt(h):
    return (OPEN + dt.timedelta(hours=h)).strftime('%Y-%m-%dT%H:%M:%SZ')


J = dict(at=NOW.strftime('%Y-%m-%dT%H:%M:%SZ'), ceiling_h=CEIL, begin_by_h=BEGIN_BY, gate_begin_by_h=GATE_BY, opening_row='2026-12-05T17:22:36Z',
         opening_row_reading='the act`s first step row, relay cad2b579 (the opening row, data/act_current.json committed there)',
         spent_h=spent, lo_sum_h=lo_sum, hi_sum_h=hi_sum, begin_lo=s_lo, begin_hi=s_hi, end_lo_h=end_lo, end_hi_h=end_hi, late_lo=late_lo, late_hi=late_hi,
         late_gates_lo=lateg_lo, late_gates_hi=lateg_hi, carried=carried, waits_inside=True, margin_for_waits_lo_h=round(CEIL - lo_sum, 2), dispatches=[0, 0], rows=rows)
T = ['b782 -- STEP ZERO, (R392)(3): THE PRICE TABLE, FROM BANKED TIMINGS, BEFORE COMPONENT 1 (%s)' % J['at'], '',
     '### written by tools/b782_price.py, committed before its run, from b779`s and b781`s step rows (data/b779_steps.json, data/b781_steps.json)',
     '### its like rows name; its json data/b782_price.json written by the same run. Rows are items: the key | the component | what it is | lines |',
     '### hours, each priced beside what a like row took, its two step rows and commits named. An estimate is the seat`s and printed so; a row`s',
     '### upper figure is the seat`s and no cap. No figure of the navigator`s workspace enters this table. Nothing built and no dispatch sent at',
     '### this act ((14)). THE OPENING ROW is the act`s first step row, relay cad2b579 at 17:22:36Z, data/act_current.json committed there;',
     '### every hour below counted from it.', '',
     '## THE BANKED TIMINGS THE TABLE READS']
for nm, L_ in LIKE.values():
    T.append('  %s: %s, %.2f h (%s to %s)' % (nm, L_['span'], L_['hours'], L_['commits'][0], L_['commits'][1]))
T += ['', '## THE TABLE', '  STEP ZERO, SPENT   %.2f h from the opening row (relay cad2b579 at 17:22:36Z) to this table' % spent]
for r in rows:
    T.append('  %-11s C%-2s %s | %s | %.2f-%.2f h ; like %s, %s h | begins at hour %.2f-%.2f' % (
        r['key'], r['component'], r['what'][:170], r['lines'], r['lo_h'], r['hi_h'], r['like']['span'],
        '-' if r['like'].get('hours') is None else '%.2f' % r['like']['hours'], s_lo[r['key']], s_hi[r['key']]))
T += ['  THE SUM            step zero %.2f + the table %.2f-%.2f = %.2f-%.2f h ; nothing built, no dispatch' % (
    spent, round(lo_sum - spent, 2), round(hi_sum - spent, 2), lo_sum, hi_sum), '',
      '## THE CEILING ((R392)(3)): 9 hours of the clock from the opening row, the waits for the author`s words counted inside it and a stop on a hold of the record tool set apart; the six editions and the annotation of (4) written by hour 2, the last gate begun by hour 7',
      '  the opening row 2026-12-05T17:22:36Z ; THE EDITIONS AND THE ANNOTATION WRITTEN BY %s (hour 2) ; THE LAST GATE BEGUN NO LATER THAN %s (hour 7) ; the 9 hours end at %s' % (
          fmt(BEGIN_BY), fmt(GATE_BY), fmt(CEIL)),
      '  THE LOWER SUM %.2f h against 9 h -> %s ; the upper sum %.2f h beside it, the seat`s, no cap' % (
          lo_sum, ('WITHIN, BY %.2f h, which is all the room the waits have at the lower figures' % (CEIL - lo_sum)) if lo_sum <= CEIL else 'OVER', hi_sum),
      '  AT THE LOWER FIGURES the annotation begins at hour %.2f, the last edition (%s) at hour %.2f and ends by hour %.2f, the last gate (%s) begins at hour %.2f and the close at hour %.2f, ending at hour %.2f ; editions or the annotation begun past hour 2: %s ; gates past hour 7: %s' % (
          s_lo['(4)'], last, s_lo[last], round(s_lo[last] + 0.03, 2), lastg, s_lo[lastg], s_lo['close'], end_lo, ', '.join(late_lo) or 'NONE', ', '.join(lateg_lo) or 'NONE'),
      '  AT THE UPPER FIGURES the annotation begins at hour %.2f, the last edition at hour %.2f, the last gate at hour %.2f, the close at hour %.2f, ending at hour %.2f ; editions or the annotation begun past hour 2: %s ; gates past hour 7: %s' % (
          s_hi['(4)'], s_hi[last], s_hi[lastg], s_hi['close'], end_hi, ', '.join(late_hi) or 'NONE', ', '.join(lateg_hi) or 'NONE'),
      '  (3)`s DEFAULT: %s' % (('the lower sum over the ceiling -- the gates in (6)`s order, and carried to the next act by one line of the closing each, written and unaltered: %s' % (', '.join(carried) or 'NONE, every gate begun by hour 7 at the lower figures'))
                               if lo_sum > CEIL else 'the lower sum within the ceiling, NOTHING CARRIED BY THE DEFAULT; the gates in (6)`s order'), '',
      '## THE WAITS, COUNTED INSIDE THE CEILING AND NOT PRICED',
      '  the author`s word on each of the six editions, enter or not, its gate printed whole ((6)(d)), the seat going on to the next gate while one waits',
      '  where the lower sum allows; the author`s word where the ruling says to wait (PATHS, :9): a part not found or found with another digest (none',
      '  at step zero: the three parts found at their digests); the author`s word at the root where a control of the keys tool is not as wanted',
      '  ((5)(d)); and the root question of (13). Each is printed with its time and counted inside the 9 hours ((3)).', '',
      '### ### **THE PRICE TABLE: STEP ZERO %.2f h ; THE LOWER SUM %.2f h AGAINST THE CEILING 9 h, %s ; THE UPPER SUM %.2f h ; EDITIONS 6 ; GATES 6, %s ; NOTHING BUILT, NO DISPATCH ; THE EDITIONS AND THE ANNOTATION BY %s ; THE LAST GATE BEGUN BY %s ; THE WAITS INSIDE THE CEILING**' % (
          spent, lo_sum, ('WITHIN BY %.2f h' % (CEIL - lo_sum)) if lo_sum <= CEIL else 'OVER', hi_sum,
          ('CARRIED BY THE DEFAULT %s' % ', '.join(carried)) if carried else 'NONE CARRIED', fmt(BEGIN_BY), fmt(GATE_BY)), '']
text = '\n'.join(T)


def main(argv):
    if argv[1:] != ['write']:
        sys.exit('### usage: python -X utf8 -u tools/b782_price.py write')
    for p_ in (OUT_T, OUT_J):
        if os.path.exists(os.path.join(ROOT, p_)):
            sys.exit('### %s STANDS -- NOTHING WRITTEN' % p_)
    jt = json.dumps(J, indent=1, ensure_ascii=False) + '\n'
    json.loads(jt)
    print(text)
    for p_, s_ in ((OUT_J, jt), (OUT_T, text)):
        tmp = os.path.join(ROOT, p_ + '.tmp')
        with open(tmp, 'wb') as fh:
            fh.write(s_.encode('utf-8'))
        os.replace(tmp, os.path.join(ROOT, p_))
        back = open(os.path.join(ROOT, p_), 'rb').read()
        print('WRITTEN %s (%d bytes, read back %s)' % (p_, len(back), 'EQUAL' if back == s_.encode('utf-8') else 'DIFFERS'))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
