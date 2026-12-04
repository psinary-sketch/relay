# -*- coding: utf-8 -*-
"""tools/b779_price.py -- b779 step zero, (R389)(3): THE PRICE TABLE from banked rates, before Component 1 (b778's, carried under this
act's name, its like rows read from b778's step rows).

Reads b778's step rows (data/b778_steps.json) for each like row's span, prices each item of the ferry's components in (R389)'s order --
the rest of step zero; the corrigendum of (1), the sources of (6), the three declarations of (5)(e); the keys tool and the eight editions
of (5) with their ledger lines of (5)(f), the reference tool of (8); the gate's tools and the eight editions to the gate of (7) in its
order; the two reads of (9), the fact items [G1] to [G8] of (10), the record close -- and schedules them at their lower and upper figures
against the ceiling of 12 hours from the opening row, the waits for the author's word counted inside it, the begin-by of hour 4 for the
last of (5)'s editions and of hour 9 for the last of (7)'s gates. THE OPENING ROW is read as the act's first step row, relay e5295927 at
2026-12-04T22:20:00Z (the registration's commit, (4)), ten minutes and 45 seconds before data/act_current.json's commit b94bfc4d at
22:30:45Z: the earlier reading is the stricter, and every hour of this table is counted from it. (3)'s default in place of a question:
where the lower sum exceeds the ceiling, the fact items [G1] to [G8] of (10) are dropped, then the reads of (9), each printed; the
registration of (4), the editions of (5) and the gates of (7) are never dropped. The waits are not priced; each is printed with its times,
and each counts inside the 12 hours.

Usage: python -X utf8 -u tools/b779_price.py write   -- writes data/b779_price.txt and data/b779_price.json (LF, no BOM), each once,
                                                        refused where either stands. No other mode; nothing else written."""
import datetime as dt
import io
import json
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OPEN = dt.datetime(2026, 12, 4, 22, 20, 0)
CEIL, BEGIN_BY, GATE_BY = 12.0, 4.0, 9.0
OUT_T, OUT_J = 'data/b779_price.txt', 'data/b779_price.json'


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
    z=('b778`s price tool to its step-zero banks` commit and the worklist after it', span('b778', 4, 6)),
    c=('b778`s corrigendum and its corrigenda row after its step zero', span('b778', 6, 8)),
    d=('b778`s two declarations read at their tags', span('b778', 8, 9)),
    src=('b778`s sources tool`s bank route, the papers` commit and the bank', span('b778', 9, 12)),
    k=('b778`s keys tool renamed and its three compositions with the papers` commit and the editions banks', span('b778', 12, 15)),
    ln=('b778`s ledger tool of (4)(f), repaired once, the papers` commit and the ledgers banks', span('b778', 15, 19)),
    rf=('b778`s reference tool of (7) run and its bank', span('b778', 19, 20)),
    g=('b778`s gate tool of (6) before its run', span('b778', 20, 21)),
    gr=('b778`s Paths put to the gate: the gate and sweep banks and the seat`s read, its question composed', span('b778', 21, 22)),
    o=('b778`s tool for the fact items [F1] to [F7], repaired once, the papers` commit and its banks', span('b778', 30, 34)),
    cl=('b778`s record close from its facts banks to its closing, of which 0.08 h a wait on the author`s answer at the root', span('b778', 34, 40)),
)
assert LIKE['cl'][1]['hours'] == 0.86, LIKE['cl']
rows = []


def add(key, comp, what, lines, lo, hi, like, kind='flat'):
    L_ = LIKE[like][1] if like else NONE_LIKE
    rows.append(dict(key=key, component=comp, what=what, lines=lines, lo_h=lo, hi_h=hi, kind=kind, summed=True, like=L_))


# ### part 2's EACH EDITION (data/b779_keys.txt :6-:13), in its order, with each paper's keys
EDS = [('E1', 'Paths to the Critical Line, v1_3 to v1_4', 13), ('E2', 'The Residue of the Riemann Hypothesis, v2_3 to v2_4', 5),
       ('E3', 'The Third Identity Element of Arithmetic, v3_0 to v4_0', 29), ('E4', 'The Instructions in the Specification of xi(s), Stage by Stage, v4_0 to v5_0', 27),
       ('E5', 'Spectral Inertness of the Product Formula, v3_0 to v3_1', 16), ('E6', 'Which Structure Confines the Zeros?, v3_0_0 to v3_1_0', 20),
       ('E7', 'Exhaustive Enumeration as a Mathematical Method, v3_0 to v3_1', 20), ('E8', 'The Silence of Foundations, v3_0 to v3_1', 31)]
assert sum(n for _k, _t, n in EDS) == 161
# ### (7)'s order
GATES = [('Q1', 'Paths to the Critical Line', 'inside; the clean gate`s word of 3 December 16:48 or a question'),
         ('Q2', 'The Residue of the Riemann Hypothesis', 'inside; the clean gate`s word of 3 December 16:48 or a question'),
         ('Q3', 'The Instructions in the Specification of xi(s), Stage by Stage', 'a companion; one question, enter or not'),
         ('Q4', 'Spectral Inertness of the Product Formula', 'a companion; one question, enter or not'),
         ('Q5', 'Which Structure Confines the Zeros?', 'a companion; one question, enter or not'),
         ('Q6', 'Exhaustive Enumeration as a Mathematical Method', 'a companion; one question, enter or not'),
         ('Q7', 'The Silence of Foundations', 'a companion; one question, enter or not'),
         ('Q8', 'The Third Identity Element of Arithmetic', 'a companion; one question, enter or not')]
add('step zero', '0', 'the rest of step zero: this table, the intake, the author`s words of [W] banked, the misses, the step-zero, events and defects banks and the step-zero commit',
    'five banks by hand', 0.25, 0.75, 'z')
add('(1)', '1', 'b778 at its weight and the corrigendum (an) to (av), one line each in this act`s corrigendum bank, and the corrigenda row for b778',
    '9 lines ; 1 row', 0.15, 0.50, 'c')
add('(6)', '1', 'THE SOURCES: data/b779_sources.txt, 18 rows FOUND (data/b779_sources_find.txt), a BIBLIOGRAPHY row for each work it does not hold and an appended dated line for each it holds; the files of [SRC-N] in neither bank; no page carrying an address quoted',
    '18 rows ; up to 18 BIBLIOGRAPHY lines', 0.40, 1.20, 'src')
add('(5)(e)', '1', 'THE THREE DECLARATIONS READ AT THEIR TAGS: key T40-18`s riemannXi_deriv_re_eq_zero at its tag; keys P14-03 and R24-04 against residue_irreducible at SIDE-lv-conservation v0.15.0; each found as its key gives it or the key returned',
    '2 declarations ; 3 keys', 0.15, 0.50, 'd')
add('keys', '2', 'THE KEYS TOOL tools/b779_keys.py, b777`s renamed: part 2`s 161 keys in its order, each anchor found once or the key returned, the composition against the expected size and sha256, the edition written beside its source and read back; committed before its run',
    'a rename and its paths', 0.10, 0.40, 'k')
for key, title, nk in EDS:
    add(key, '2', '%s: the source confirmed by its digest, %d keys, the composition`s digest, the new file written and read back, the papers` commit' % (title, nk),
        'keys %d' % nk, 0.03, 0.15, None, kind='edition')
add('lines', '2', 'THE LEDGER LINES of (5)(f): each edition`s REGISTRY block in the form b778`s lines tool wrote (the retitled paper giving both titles, (5)(g)), the fact items of [O] naming that paper closed in the block`s words, and one ERRATA line',
    'about 40 ledger lines', 0.50, 1.50, 'ln')
add('(8)', '2', 'THE REFERENCE TOOL tools/refcompare.py as b778 kept it, run for each edition over [MAP], its bank data/b779_refcompare.txt: each row AGREES or DIFFERS, body works with no reference line printed',
    'a run ; a bank', 0.15, 0.60, 'rf')
add('gate tools', '3', 'THE GATE of (S)(3) (a) to (e) and THE SWEEP of (S)(5) carried from b778, the six frame paragraphs of [FP], W-ORD-STANDING-IN-ONE-PLACE at each, the headings and bold lead-ins ((7)(f)), the sentences about a source ((7)(g)), the entry tool adding a companion under (S)(4); each committed before its run',
    'carried tools ; two new arms ; one entry edit', 0.50, 1.75, 'g')
for key, title, how in GATES:
    add(key, '3', '%s to the gate (%s): lines (a) to (e) printed whole with the reference tool`s print beside (c); an entry rebuilds the two generated files, committed, pushed by the gated push and read back' % (title, how),
        'one gate ; one question or entry', 0.20, 0.60, 'gr', kind='gate')
add('(9)', '4', 'THE TWO READS FOR THE AUTHOR`S QUESTION ON MATHLIB: the four pull requests REGISTRY :108 names, read with the seat`s own access, banked with no person`s name; each declaration of a merged request searched in each kernel at its newest tag',
    '4 requests ; the kernels` uses', 0.20, 0.60, None, kind='m9')
add('(10)', '4', 'THE FACT ITEMS [G1] to [G8] of part 3`s block [F] as OPEN_TRAILS lines at the editions they name', '8 ledger lines', 0.20, 0.60, 'o', kind='g18')
add('close', '4', 'THE RECORD CLOSE of (2): each commit read back at its remote; each edition`s digest beside part 2`s and each ledger`s old bytes a prefix of its new; the address, ferry and identifier scans; data/b779_closing.txt with (11)`s count, the hours by step with the waits apart, and the root`s answer',
    'one page ; the scans', 1.00, 2.50, 'cl')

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
dropped = []
for kind_ in ('g18', 'm9'):   # ### (3)'s default, in its order: [G1] to [G8], then (9); the registration, editions and gates never dropped
    if lo_sum <= CEIL:
        break
    r = next(x for x in rows if x['kind'] == kind_)
    r['summed'] = False
    dropped.append(r['key'])
    lo_sum = round(lo_sum - r['lo_h'], 2)
    hi_sum = round(hi_sum - r['hi_h'], 2)
s_lo, end_lo = sched('lo_h')
s_hi, end_hi = sched('hi_h')
kept = [r['key'] for r in rows if r['kind'] == 'edition' and r['summed']]
gates = [r['key'] for r in rows if r['kind'] == 'gate' and r['summed']]
last, lastg = kept[-1], gates[-1]
late_lo = [k for k in kept if s_lo[k] > BEGIN_BY]
late_hi = [k for k in kept if s_hi[k] > BEGIN_BY]
lateg_lo = [k for k in gates if s_lo[k] > GATE_BY]
lateg_hi = [k for k in gates if s_hi[k] > GATE_BY]


def fmt(h):
    return (OPEN + dt.timedelta(hours=h)).strftime('%Y-%m-%dT%H:%M:%SZ')


J = dict(at=NOW.strftime('%Y-%m-%dT%H:%M:%SZ'), ceiling_h=CEIL, begin_by_h=BEGIN_BY, gate_begin_by_h=GATE_BY, opening_row='2026-12-04T22:20:00Z',
         opening_row_reading='the act`s first step row, relay e5295927 (the registration`s commit); data/act_current.json at b94bfc4d, 22:30:45Z',
         spent_h=spent, lo_sum_h=lo_sum, hi_sum_h=hi_sum, begin_lo=s_lo, begin_hi=s_hi, end_lo_h=end_lo, end_hi_h=end_hi, late_lo=late_lo, late_hi=late_hi,
         late_gates_lo=lateg_lo, late_gates_hi=lateg_hi, dropped=dropped, waits_inside=True, margin_for_waits_lo_h=round(CEIL - lo_sum, 2), dispatches=[0, 0], rows=rows)
T = ['b779 -- STEP ZERO, (R389)(3): THE PRICE TABLE, FROM BANKED TIMINGS, BEFORE COMPONENT 1 (%s)' % J['at'], '',
     '### written by tools/b779_price.py, committed before its run, from b778`s step rows (data/b778_steps.json) its like rows name; its json',
     '### data/b779_price.json written by the same run. Rows are items: the key | the component | what it is | lines | hours, each priced beside',
     '### what a like row of b778 took, its two step rows and commits named. An estimate is the seat`s and printed so; a row`s upper figure is the',
     '### seat`s and no cap. No figure of the navigator`s workspace enters this table. Nothing built and no dispatch sent at this act ((15)).',
     '### THE OPENING ROW read as the act`s first step row, relay e5295927 at 22:20:00Z, the registration`s commit; data/act_current.json was committed',
     '### at b94bfc4d at 22:30:45Z; the earlier reading the stricter, every hour below counted from it.', '',
     '## THE BANKED TIMINGS THE TABLE READS']
for nm, L_ in LIKE.values():
    T.append('  %s: %s, %.2f h (%s to %s)' % (nm, L_['span'], L_['hours'], L_['commits'][0], L_['commits'][1]))
T += ['', '## THE TABLE', '  STEP ZERO, SPENT   %.2f h from the opening row (relay e5295927 at 22:20:00Z) to this table' % spent]
for r in rows:
    T.append('  %-11s C%-2s %s | %s | %.2f-%.2f h ; like %s, %s h | %s' % (
        r['key'], r['component'], r['what'][:170], r['lines'], r['lo_h'], r['hi_h'], r['like']['span'],
        '-' if r['like'].get('hours') is None else '%.2f' % r['like']['hours'],
        ('begins at hour %.2f-%.2f' % (s_lo[r['key']], s_hi[r['key']])) if r['summed'] else 'DROPPED by (3)`s default'))
T += ['  THE SUM            step zero %.2f + the table %.2f-%.2f = %.2f-%.2f h ; nothing built, no dispatch' % (
    spent, round(lo_sum - spent, 2), round(hi_sum - spent, 2), lo_sum, hi_sum), '',
      '## THE CEILING ((R389)(3)): 12 hours of the clock from the opening row, the waits for the author`s word counted inside it; the last of (5)`s editions begun by hour 4, the last of (7)`s gates by hour 9',
      '  the opening row 2026-12-04T22:20:00Z ; THE LAST EDITION BEGUN NO LATER THAN %s (hour 4) ; THE LAST GATE BEGUN NO LATER THAN %s (hour 9) ; the 12 hours end at %s' % (
          fmt(BEGIN_BY), fmt(GATE_BY), fmt(CEIL)),
      '  THE LOWER SUM %.2f h against 12 h -> %s ; the upper sum %.2f h beside it, the seat`s, no cap' % (
          lo_sum, ('WITHIN, BY %.2f h, which is all the room the waits have at the lower figures' % (CEIL - lo_sum)) if lo_sum <= CEIL else 'OVER', hi_sum),
      '  AT THE LOWER FIGURES the last edition (%s) begins at hour %.2f, the last gate (%s) at hour %.2f and the close at hour %.2f, ending at hour %.2f ; editions past hour 4: %s ; gates past hour 9: %s' % (
          last, s_lo[last], lastg, s_lo[lastg], s_lo['close'], end_lo, ', '.join(late_lo) or 'NONE', ', '.join(lateg_lo) or 'NONE'),
      '  AT THE UPPER FIGURES the last edition begins at hour %.2f, the last gate at hour %.2f, the close at hour %.2f, ending at hour %.2f ; editions past hour 4: %s ; gates past hour 9: %s' % (
          s_hi[last], s_hi[lastg], s_hi['close'], end_hi, ', '.join(late_hi) or 'NONE', ', '.join(lateg_hi) or 'NONE'),
      '  (3)`s DEFAULT: %s' % (('the lower sum over the ceiling -- dropped, in (3)`s order: %s, each passed to the next act by one line of the closing' % ', '.join(dropped))
                               if dropped else 'the lower sum within the ceiling, NOTHING DROPPED'), '',
      '## THE WAITS, COUNTED INSIDE THE CEILING AND NOT PRICED',
      '  the author`s word on each of the six companions, enter or not, its gate printed whole ((7)(c)), the seat going on to the next gate while one waits;',
      '  the author`s word at the gate of Paths or the Residue where an item other than a line of the kind (7)(a) names is printed ((7)(b));',
      '  the author`s word where the ruling says to wait (PATHS, :9): a part or source file not found or found with another digest (none at step zero:',
      '  data/b779_sources_find.txt, 18 of 18 FOUND); and the root question of (14). Each is printed with its time and counted inside the 12 hours ((3)).', '',
      '### ### **THE PRICE TABLE: STEP ZERO %.2f h ; THE LOWER SUM %.2f h AGAINST THE CEILING 12 h, %s ; THE UPPER SUM %.2f h ; EDITIONS 8, %s ; GATES 8 ; NOTHING BUILT, NO DISPATCH ; THE LAST EDITION BEGUN BY %s ; THE LAST GATE BEGUN BY %s ; THE WAITS INSIDE THE CEILING**' % (
          spent, lo_sum, ('WITHIN BY %.2f h' % (CEIL - lo_sum)) if lo_sum <= CEIL else 'OVER', hi_sum,
          ('DROPPED %s' % ', '.join(dropped)) if dropped else 'NOTHING DROPPED', fmt(BEGIN_BY), fmt(GATE_BY)), '']
text = '\n'.join(T)


def main(argv):
    if argv[1:] != ['write']:
        sys.exit('### usage: python -X utf8 -u tools/b779_price.py write')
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
