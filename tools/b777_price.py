# -*- coding: utf-8 -*-
"""tools/b777_price.py -- b777 step zero, (R387)(3): THE PRICE TABLE from banked rates, before Component 1 (b776's, carried under this
act's name, its like rows read from b776's step rows).

Reads b776's step rows (data/b776_steps.json) for each like row's span, prices each item of the ferry's components in (R387)'s order --
the rest of step zero; the corrigendum, the machine path of (8), the sources of (5); the keys tool and the three editions of (4) with their
ledger lines, the reference tool of (7); the gate's tools and the three papers to the gate of (6); the orders, fact items and REGISTRY line
of (9), the record close -- and schedules them at their lower and upper figures against the ceiling of 12 hours from the opening row (relay
c8c62aad, 2026-12-03T23:23:48Z) and the begin-by of hour 6 for the last of (4)'s editions. (3)'s default in place of a question: where
the lower sum exceeds the ceiling, the tool of (7) is dropped, then the orders of (9), each printed; the editions of (4) and the gate of
(6) are never dropped. The waits for the author's word are printed apart and not priced.

Usage: python -X utf8 -u tools/b777_price.py write   -- writes data/b777_price.txt and data/b777_price.json (LF, no BOM), each once,
                                                        refused where either stands. No other mode; nothing else written."""
import datetime as dt
import io
import json
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OPEN = dt.datetime(2026, 12, 3, 23, 23, 48)
CEIL, BEGIN_BY = 12.0, 6.0
OUT_T, OUT_J = 'data/b777_price.txt', 'data/b777_price.json'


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
    z=('b776`s step-zero banks to its step-zero commit and the worklist after it', span('b776', 6, 8)),
    c=('b776`s corrigendum after its step zero', span('b776', 8, 9)),
    src=('b776`s sources tool`s bank route, its dries and the bank with BIBLIOGRAPHY`s section 8', span('b776', 9, 14)),
    rw=('b776`s check 29 edited with its planted control, committed before its use', span('b776', 21, 22)),
    k=('b776`s keys tool written, corrected twice and its eight compositions', span('b776', 17, 21)),
    ln=('b776`s ledger tool of (4)(e) to (h) and (7), its dry and the ledgers bank', span('b776', 23, 27)),
    g=('b776`s gate tool of (6)(b) and its entry tool before its run', span('b776', 27, 29)),
    gr=('b776`s control paper put to the gate: the gate`s line (c) in two versions and the gate and sweep banks', span('b776', 35, 37)),
    o=('b776`s tool for block O and its banks', span('b776', 14, 17)),
    cl=('b776`s record close from its first Component 4 row to its closing, of which 0.55 h a wait on the author`s answer at the root', span('b776', 47, 57)),
)
assert LIKE['cl'][1]['hours'] == 1.6, LIKE['cl']
rows = []


def add(key, comp, what, lines, lo, hi, like, kind='flat'):
    L_ = LIKE[like][1] if like else NONE_LIKE
    rows.append(dict(key=key, component=comp, what=what, lines=lines, lo_h=lo, hi_h=hi, kind=kind, summed=True, like=L_))


EDS = [('E1', 'Paths to the Critical Line, v1_1 to v1_2', 42, 0.10, 0.40), ('E2', 'The Residue of the Riemann Hypothesis, v2_1 to v2_2', 25, 0.10, 0.30),
       ('E3', 'The Unconditional Surround of xi, v1_1 to v1_2', 17, 0.10, 0.30)]
add('step zero', '0', 'the rest of step zero: this table, the intake, the author`s words of [W] banked, the misses, the step-zero, events and defects banks and the step-zero commit',
    'five banks by hand', 0.25, 0.75, 'z')
add('(1)', '1', 'b776 at its weight and the corrigendum (aa) to (ag), one line each in this act`s corrigendum bank', '7 lines', 0.15, 0.50, 'c')
add('(8)', '1', 'THE MACHINE PATH: tools/act_root.py`s key for the papers` repository by its name, and the carry banks` writer with no host folder, each with a planted line showing the old form refused, committed before its next run, VERSION with the standing edit; data/b776_act_root.json re-written with the name where b776`s root reads 572fbb82 unchanged; the commits and banks holding the two forms listed',
    '2 tool edits ; 2 controls ; 1 json', 0.60, 2.00, 'rw')
add('(5)', '1', 'THE SOURCES: data/b777_sources.txt, 26 rows FOUND, a BIBLIOGRAPHY row for each in b776`s form, SRC-R22, R24, R25 and R26 an appended dated line on their entries; the [SRC-N] files in neither bank',
    '26 rows ; about 22 BIBLIOGRAPHY rows ; 4 dated lines', 0.40, 1.50, 'src')
add('keys', '2', 'THE KEYS TOOL tools/b777_keys.py, b776`s renamed: part 2`s 84 keys in its order, each anchor found once or the key returned, the composition against the expected size and sha256, the edition written beside its source and read back; committed before its run',
    'a rename and its paths', 0.20, 0.75, 'k')
for key, title, nk, lo, hi in EDS:
    add(key, '2', '%s: the source confirmed by its digest, %d keys, the composition`s digest, the new file written and read back, the papers` commit' % (title, nk),
        'keys %d' % nk, lo, hi, None, kind='edition')
add('lines', '2', 'THE LEDGER LINES of (4)(e): each edition`s REGISTRY block in the form b776`s lines tool wrote, its orders at its next edition served or carried with one line, and one ERRATA line saying none of the three has a deposited edition',
    'about 20 ledger lines', 0.50, 1.50, 'ln')
add('(7)', '2', 'THE REFERENCE TOOL tools/b777_refcompare.py: each edition`s References beside part 3`s [MAP] and the two source banks, a row AGREES or DIFFERS, body works with no reference line printed; committed before its run; kept as tools/refcompare.py if it ran clean',
    '150-300 python', 0.50, 1.50, None, kind='tool7')
add('gate tools', '3', 'THE GATE of (S)(3) (a) to (e) and THE SWEEP of (S)(5) carried from b776 for the three papers, W-ORD-STANDING-IN-ONE-PLACE read at each, the entry tool for a clean gate; each committed before its run',
    'carried tools', 0.30, 1.00, 'g')
for key, title in (('G1', 'Paths to the Critical Line'), ('G2', 'The Unconditional Surround of xi'), ('G3', 'The Residue of the Riemann Hypothesis')):
    add(key, '3', '%s to the gate: lines (a) to (e) printed with the reference tool`s print beside (c); a clean gate enters on the author`s word of 16:48, the two generated files rebuilt whole, committed, pushed by the gated push and read back' % title,
        'one gate ; one entry', 0.20, 0.60, 'gr', kind='gate')
add('(9)', '4', 'THE ORDERS of [O], eight read at their places and four carried, the fact items [F1] to [F7] as OPEN_TRAILS lines, the REGISTRY line [G] as a dated note',
    '20 ledger lines', 0.30, 1.00, 'o', kind='orders9')
add('close', '4', 'THE RECORD CLOSE of (2): each commit read back at its remote; each edition`s digest beside part 2`s and each ledger`s old bytes a prefix of its new; the address, ferry and identifier scans; data/b777_closing.txt with (10)`s count, the hours by step with the waits apart, and the root`s answer',
    'one page ; the scans', 1.50, 3.50, 'cl')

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
for kind in ('tool7', 'orders9'):   # ### (3)'s default: the tool of (7), then the orders of (9); the editions and the gate never dropped
    if lo_sum <= CEIL:
        break
    r = next(x for x in rows if x['kind'] == kind)
    r['summed'] = False
    dropped.append(r['key'])
    lo_sum = round(lo_sum - r['lo_h'], 2)
    hi_sum = round(hi_sum - r['hi_h'], 2)
s_lo, end_lo = sched('lo_h')
s_hi, end_hi = sched('hi_h')
kept = [r['key'] for r in rows if r['kind'] == 'edition' and r['summed']]
last = kept[-1]
late_lo = [k for k in kept if s_lo[k] > BEGIN_BY]
late_hi = [k for k in kept if s_hi[k] > BEGIN_BY]


def fmt(h):
    return (OPEN + dt.timedelta(hours=h)).strftime('%Y-%m-%dT%H:%M:%SZ')


J = dict(at=NOW.strftime('%Y-%m-%dT%H:%M:%SZ'), ceiling_h=CEIL, begin_by_h=BEGIN_BY, opening_row='2026-12-03T23:23:48Z', spent_h=spent,
         lo_sum_h=lo_sum, hi_sum_h=hi_sum, begin_lo=s_lo, begin_hi=s_hi, end_lo_h=end_lo, end_hi_h=end_hi, late_lo=late_lo, late_hi=late_hi,
         dropped=dropped, dispatches=[0, 0], rows=rows)
T = ['b777 -- STEP ZERO, (R387)(3): THE PRICE TABLE, FROM BANKED TIMINGS, BEFORE COMPONENT 1 (%s)' % J['at'], '',
     '### written by tools/b777_price.py, committed before its run, from b776`s step rows (data/b776_steps.json) its like rows name; its json',
     '### data/b777_price.json written by the same run. Rows are items: the key | the component | what it is | lines | hours, each priced beside',
     '### what a like row of b776 took, its two step rows and commits named. An estimate is the seat`s and printed so; a row`s upper figure is the',
     '### seat`s and no cap. No figure of the navigator`s workspace enters this table. Nothing built and no dispatch sent at this act ((14)).', '',
     '## THE BANKED TIMINGS THE TABLE READS']
for nm, L_ in LIKE.values():
    T.append('  %s: %s, %.2f h (%s to %s)' % (nm, L_['span'], L_['hours'], L_['commits'][0], L_['commits'][1]))
T += ['', '## THE TABLE', '  STEP ZERO, SPENT   %.2f h from the opening row (relay c8c62aad at 23:23:48Z) to this table' % spent]
for r in rows:
    T.append('  %-11s C%-2s %s | %s | %.2f-%.2f h ; like %s, %s h | %s' % (
        r['key'], r['component'], r['what'][:160], r['lines'], r['lo_h'], r['hi_h'], r['like']['span'],
        '-' if r['like'].get('hours') is None else '%.2f' % r['like']['hours'],
        ('begins at hour %.2f-%.2f' % (s_lo[r['key']], s_hi[r['key']])) if r['summed'] else 'DROPPED by (3)`s default'))
T += ['  THE SUM            step zero %.2f + the table %.2f-%.2f = %.2f-%.2f h ; nothing built, no dispatch' % (
    spent, round(lo_sum - spent, 2), round(hi_sum - spent, 2), lo_sum, hi_sum), '',
      '## THE CEILING ((R387)(3)): 12 hours from the opening row; the last of (4)`s editions begun by hour 6',
      '  the opening row 2026-12-03T23:23:48Z ; THE LAST EDITION BEGUN NO LATER THAN %s (hour 6) ; the 12 hours end at %s' % (fmt(BEGIN_BY), fmt(CEIL)),
      '  THE LOWER SUM %.2f h against 12 h -> %s ; the upper sum %.2f h beside it, the seat`s, no cap' % (
          lo_sum, ('WITHIN, BY %.2f h' % (CEIL - lo_sum)) if lo_sum <= CEIL else 'OVER', hi_sum),
      '  AT THE LOWER FIGURES the last edition (%s) begins at hour %.2f and the close at hour %.2f, ending at hour %.2f ; editions past hour 6: %s' % (
          last, s_lo[last], s_lo['close'], end_lo, ', '.join(late_lo) or 'NONE'),
      '  AT THE UPPER FIGURES the last edition begins at hour %.2f, the close at hour %.2f, ending at hour %.2f ; editions past hour 6: %s' % (
          s_hi[last], s_hi['close'], end_hi, ', '.join(late_hi) or 'NONE'),
      '  (3)`s DEFAULT: %s' % (('the lower sum over the ceiling -- dropped in (3)`s order: %s, each passed to the next act by one line of the closing' % ', '.join(dropped))
                               if dropped else 'the lower sum within the ceiling, NOTHING DROPPED'), '',
      '## THE WAITS, APART FROM THE HOURS',
      '  the author`s word at a paper`s gate where any item other than a clean line is printed ((6)(c)), each printed with its times;',
      '  the author`s word where the ruling says to wait (PATHS, :9): a part or source file not found or found with another digest (none at step zero:',
      '  data/b777_sources_find.txt, 26 of 26 FOUND). None is priced; each is printed with its time.', '',
      '### ### **THE PRICE TABLE: STEP ZERO %.2f h ; THE LOWER SUM %.2f h AGAINST THE CEILING 12 h, %s ; THE UPPER SUM %.2f h ; EDITIONS 3, %s ; NOTHING BUILT, NO DISPATCH ; THE LAST EDITION BEGUN BY %s**' % (
          spent, lo_sum, ('WITHIN BY %.2f h' % (CEIL - lo_sum)) if lo_sum <= CEIL else 'OVER', hi_sum,
          ('DROPPED %s' % ', '.join(dropped)) if dropped else 'NOTHING DROPPED', fmt(BEGIN_BY)), '']
text = '\n'.join(T)


def main(argv):
    if argv[1:] != ['write']:
        sys.exit('### usage: python -X utf8 -u tools/b777_price.py write')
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
