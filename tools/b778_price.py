# -*- coding: utf-8 -*-
"""tools/b778_price.py -- b778 step zero, (R388)(3): THE PRICE TABLE from banked rates, before Component 1 (b777's, carried under this
act's name, its like rows read from b777's step rows).

Reads b777's step rows (data/b777_steps.json) for each like row's span, prices each item of the ferry's components in (R388)'s order --
the rest of step zero; the corrigendum of (1), the sources of (5), the two declarations of (4)(e); the keys tool and the three editions of
(4) with their ledger lines of (4)(f), the reference tool of (7); the gate's tools and the three papers to the gate of (6) in its order;
the fact items of (8), the record close -- and schedules them at their lower and upper figures against the ceiling of 8 hours from the
opening row (relay d2178106, 2026-12-04T15:55:18Z), the waits for the author's word counted inside it, and the begin-by of hour 3 for the
last of (4)'s editions. (3)'s default in place of a question: where the lower sum exceeds the ceiling, the fact items [F2] to [F7] of (8)
are dropped, printed; the editions of (4) and the gate of (6) are never dropped. The waits are not priced; each is printed with its times,
and each counts inside the 8 hours.

Usage: python -X utf8 -u tools/b778_price.py write   -- writes data/b778_price.txt and data/b778_price.json (LF, no BOM), each once,
                                                        refused where either stands. No other mode; nothing else written."""
import datetime as dt
import io
import json
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OPEN = dt.datetime(2026, 12, 4, 15, 55, 18)
CEIL, BEGIN_BY = 8.0, 3.0
OUT_T, OUT_J = 'data/b778_price.txt', 'data/b778_price.json'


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
    z=('b777`s step-zero banks to its step-zero commit and the worklist after it', span('b777', 4, 6)),
    c=('b777`s corrigendum and its corrigenda row after its step zero', span('b777', 6, 8)),
    src=('b777`s sources tool`s bank route, its dries and the bank with BIBLIOGRAPHY`s section 9', span('b777', 12, 16)),
    k=('b777`s keys tool renamed and its three compositions with the papers` commit', span('b777', 16, 19)),
    ln=('b777`s ledger tool of (4)(e), corrected twice, and the ledgers bank', span('b777', 19, 24)),
    rf=('b777`s reference tool of (7) written, widened once and kept as tools/refcompare.py', span('b777', 24, 27)),
    g=('b777`s gate tool of (6) before its run', span('b777', 27, 28)),
    gr=('b777`s Paths put to the gate: the gate and sweep banks and the seat`s read', span('b777', 28, 29)),
    o=('b777`s tool for block O, the fact items and the REGISTRY line, and its bank', span('b777', 37, 41)),
    cl=('b777`s record close from its block O bank to its closing, of which 0.14 h a wait on the author`s answer at the root', span('b777', 41, 49)),
)
assert LIKE['cl'][1]['hours'] == 1.25, LIKE['cl']
rows = []


def add(key, comp, what, lines, lo, hi, like, kind='flat'):
    L_ = LIKE[like][1] if like else NONE_LIKE
    rows.append(dict(key=key, component=comp, what=what, lines=lines, lo_h=lo, hi_h=hi, kind=kind, summed=True, like=L_))


EDS = [('E1', 'Paths to the Critical Line, v1_2 to v1_3', 16, 0.05, 0.25), ('E2', 'The Residue of the Riemann Hypothesis, v2_2 to v2_3', 11, 0.05, 0.20),
       ('E3', 'The Unconditional Surround of xi, v1_2 to v1_3', 4, 0.05, 0.15)]
add('step zero', '0', 'the rest of step zero: this table, the intake, the author`s words of [W] banked, the misses, the step-zero, events and defects banks and the step-zero commit',
    'five banks by hand', 0.25, 0.75, 'z')
add('(1)', '1', 'b777 at its weight and the corrigendum (ah) to (am), one line each in this act`s corrigendum bank, and the corrigenda row for b777',
    '6 lines ; 1 row', 0.15, 0.50, 'c')
add('(5)', '1', 'THE SOURCES: data/b778_sources.txt, 3 rows FOUND, a BIBLIOGRAPHY row for T1 and T3 in b777`s form and an appended dated line for T2; the 6 files of [SRC-N] in neither bank',
    '3 rows ; 2 BIBLIOGRAPHY rows ; 1 dated line', 0.30, 1.00, 'src')
add('(4)(e)', '1', 'THE TWO DECLARATIONS READ AT THEIR TAGS: key P13-03`s by the monograph`s row L2b, key P13-04`s against the Residue`s row Z1; each found as its key gives it or the key returned',
    '2 reads', 0.15, 0.50, None)
add('keys', '2', 'THE KEYS TOOL tools/b778_keys.py, b777`s renamed: part 2`s 31 keys in its order, each anchor found once or the key returned, the composition against the expected size and sha256, the edition written beside its source and read back; committed before its run',
    'a rename and its paths', 0.10, 0.40, 'k')
for key, title, nk, lo, hi in EDS:
    add(key, '2', '%s: the source confirmed by its digest, %d keys, the composition`s digest, the new file written and read back, the papers` commit' % (title, nk),
        'keys %d' % nk, lo, hi, None, kind='edition')
add('lines', '2', 'THE LEDGER LINES of (4)(f): each edition`s REGISTRY block in the form b777`s lines tool wrote, the fact items of [O] naming that paper closed in the block`s words, and one ERRATA line saying the paper has no deposited edition',
    'about 20 ledger lines', 0.40, 1.20, 'ln')
add('(7)', '2', 'THE REFERENCE TOOL tools/refcompare.py as b777 kept it, run for each edition, its bank data/b778_refcompare.txt: each row AGREES or DIFFERS, body works with no reference line printed',
    'a run ; a bank', 0.15, 0.60, 'rf')
add('gate tools', '3', 'THE GATE of (S)(3) (a) to (e) and THE SWEEP of (S)(5) carried from b777, W-ORD-STANDING-IN-ONE-PLACE read at each, each heading and bold lead-in read for a bare count ((6)(f)), the entry tool taking the place of the earlier edition with its removal in the same commit; each committed before its run',
    'carried tools ; one entry edit', 0.40, 1.50, 'g')
for key, title in (('G1', 'Paths to the Critical Line'), ('G2', 'The Residue of the Riemann Hypothesis'), ('G3', 'The Unconditional Surround of xi')):
    add(key, '3', '%s to the gate: lines (a) to (e) printed with the reference tool`s print beside (c); a clean gate enters on the author`s word of 16:48 in place of the edition inside, the two generated files rebuilt whole, committed, pushed by the gated push and read back' % title,
        'one gate ; one entry', 0.20, 0.60, 'gr', kind='gate')
add('(8) F1', '4', 'THE FACT ITEM [F1], the line owed to Balance and Positivity, as one line of OPEN_TRAILS', '1 ledger line', 0.05, 0.15, 'o')
add('(8) F2-F7', '4', 'THE FACT ITEMS [F2] to [F7] as OPEN_TRAILS lines at the editions they name', '6 ledger lines', 0.20, 0.60, 'o', kind='f27')
add('close', '4', 'THE RECORD CLOSE of (2): each commit read back at its remote; each edition`s digest beside part 2`s and each ledger`s old bytes a prefix of its new; the address, ferry and identifier scans; data/b778_closing.txt with (9)`s count, the hours by step with the waits apart, and the root`s answer',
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
if lo_sum > CEIL:   # ### (3)'s default: the fact items [F2] to [F7]; the editions and the gate never dropped
    r = next(x for x in rows if x['kind'] == 'f27')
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


J = dict(at=NOW.strftime('%Y-%m-%dT%H:%M:%SZ'), ceiling_h=CEIL, begin_by_h=BEGIN_BY, opening_row='2026-12-04T15:55:18Z', spent_h=spent,
         lo_sum_h=lo_sum, hi_sum_h=hi_sum, begin_lo=s_lo, begin_hi=s_hi, end_lo_h=end_lo, end_hi_h=end_hi, late_lo=late_lo, late_hi=late_hi,
         dropped=dropped, waits_inside=True, margin_for_waits_lo_h=round(CEIL - lo_sum, 2), dispatches=[0, 0], rows=rows)
T = ['b778 -- STEP ZERO, (R388)(3): THE PRICE TABLE, FROM BANKED TIMINGS, BEFORE COMPONENT 1 (%s)' % J['at'], '',
     '### written by tools/b778_price.py, committed before its run, from b777`s step rows (data/b777_steps.json) its like rows name; its json',
     '### data/b778_price.json written by the same run. Rows are items: the key | the component | what it is | lines | hours, each priced beside',
     '### what a like row of b777 took, its two step rows and commits named. An estimate is the seat`s and printed so; a row`s upper figure is the',
     '### seat`s and no cap. No figure of the navigator`s workspace enters this table. Nothing built and no dispatch sent at this act ((13)).', '',
     '## THE BANKED TIMINGS THE TABLE READS']
for nm, L_ in LIKE.values():
    T.append('  %s: %s, %.2f h (%s to %s)' % (nm, L_['span'], L_['hours'], L_['commits'][0], L_['commits'][1]))
T += ['', '## THE TABLE', '  STEP ZERO, SPENT   %.2f h from the opening row (relay d2178106 at 15:55:18Z) to this table' % spent]
for r in rows:
    T.append('  %-11s C%-2s %s | %s | %.2f-%.2f h ; like %s, %s h | %s' % (
        r['key'], r['component'], r['what'][:160], r['lines'], r['lo_h'], r['hi_h'], r['like']['span'],
        '-' if r['like'].get('hours') is None else '%.2f' % r['like']['hours'],
        ('begins at hour %.2f-%.2f' % (s_lo[r['key']], s_hi[r['key']])) if r['summed'] else 'DROPPED by (3)`s default'))
T += ['  THE SUM            step zero %.2f + the table %.2f-%.2f = %.2f-%.2f h ; nothing built, no dispatch' % (
    spent, round(lo_sum - spent, 2), round(hi_sum - spent, 2), lo_sum, hi_sum), '',
      '## THE CEILING ((R388)(3)): 8 hours of the clock from the opening row, the waits for the author`s word counted inside it; the last of (4)`s editions begun by hour 3',
      '  the opening row 2026-12-04T15:55:18Z ; THE LAST EDITION BEGUN NO LATER THAN %s (hour 3) ; the 8 hours end at %s' % (fmt(BEGIN_BY), fmt(CEIL)),
      '  THE LOWER SUM %.2f h against 8 h -> %s ; the upper sum %.2f h beside it, the seat`s, no cap' % (
          lo_sum, ('WITHIN, BY %.2f h, which is all the room the waits have at the lower figures' % (CEIL - lo_sum)) if lo_sum <= CEIL else 'OVER', hi_sum),
      '  AT THE LOWER FIGURES the last edition (%s) begins at hour %.2f and the close at hour %.2f, ending at hour %.2f ; editions past hour 3: %s' % (
          last, s_lo[last], s_lo['close'], end_lo, ', '.join(late_lo) or 'NONE'),
      '  AT THE UPPER FIGURES the last edition begins at hour %.2f, the close at hour %.2f, ending at hour %.2f ; editions past hour 3: %s' % (
          s_hi[last], s_hi['close'], end_hi, ', '.join(late_hi) or 'NONE'),
      '  (3)`s DEFAULT: %s' % (('the lower sum over the ceiling -- dropped: %s, the fact items [F2] to [F7], each passed to the next act by one line of the closing' % ', '.join(dropped))
                               if dropped else 'the lower sum within the ceiling, NOTHING DROPPED'), '',
      '## THE WAITS, COUNTED INSIDE THE CEILING AND NOT PRICED',
      '  the author`s word at a paper`s gate where any item other than a clean line is printed ((6)(c)), each printed with its times;',
      '  the author`s word where the ruling says to wait (PATHS, :9): a part or source file not found or found with another digest (none at step zero:',
      '  data/b778_sources_find.txt, 3 of 3 FOUND). Each is printed with its time and counted inside the 8 hours ((3), corrigendum line (am)).', '',
      '### ### **THE PRICE TABLE: STEP ZERO %.2f h ; THE LOWER SUM %.2f h AGAINST THE CEILING 8 h, %s ; THE UPPER SUM %.2f h ; EDITIONS 3, %s ; NOTHING BUILT, NO DISPATCH ; THE LAST EDITION BEGUN BY %s ; THE WAITS INSIDE THE CEILING**' % (
          spent, lo_sum, ('WITHIN BY %.2f h' % (CEIL - lo_sum)) if lo_sum <= CEIL else 'OVER', hi_sum,
          ('DROPPED %s' % ', '.join(dropped)) if dropped else 'NOTHING DROPPED', fmt(BEGIN_BY)), '']
text = '\n'.join(T)


def main(argv):
    if argv[1:] != ['write']:
        sys.exit('### usage: python -X utf8 -u tools/b778_price.py write')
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
