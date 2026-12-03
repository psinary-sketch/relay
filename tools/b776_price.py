# -*- coding: utf-8 -*-
"""tools/b776_price.py -- b776 step zero, (R386)(3): THE PRICE TABLE from banked rates, before Component 1.

Reads b775's step rows (data/b775_steps.json) for each like row's span, prices each item of the ferry's components in the order of (4)
-- the corrigendum, the sources, the orders, the frame, the keys tool, the eight editions, the ledger lines, (4)(g), the gate's tools, the
three papers to the gate, the record close -- and schedules them at their lower and upper figures against the ceiling of 14 hours from
the opening row (relay 88e37e90, 2026-12-03T12:40:07Z) and the begin-by of hour 9 for the last edition. (3)'s default in place of a
question: where the lower sum exceeds the ceiling, editions are dropped from the end of (4)'s order until it fits, the papers of (6)
(the first three) never dropped. The waits for the author's word are printed apart and not priced.

Usage: python -X utf8 -u tools/b776_price.py write   -- writes data/b776_price.txt and data/b776_price.json (LF, no BOM), each once,
                                                        refused where either stands. No other mode; nothing else written."""
import datetime as dt
import io
import json
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OPEN = dt.datetime(2026, 12, 3, 12, 40, 7)
CEIL, BEGIN_BY = 14.0, 9.0
OUT_T, OUT_J = 'data/b776_price.txt', 'data/b776_price.json'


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
    z=('b775`s step-zero banks to its step-zero commit', span('b775', 6, 7)),
    c=('b775`s corrigendum after its step zero', span('b775', 8, 9)),
    lit=('b775`s literature bank: its tool, two forms, two dries and the bank', span('b775', 89, 94)),
    o=('b775`s lines tool taking text 18`s three orders by their archive lines', span('b775', 51, 53)),
    k=('b775`s composer written, corrected and its eighteen compositions', span('b775', 12, 15)),
    e=('b775`s seven editions written beside their sources, texts 3 to 9', span('b775', 62, 72)),
    ln=('b775`s lines tool: its forms, controls and dries over the eighteen', span('b775', 47, 55)),
    rw=('b775`s row tool: written, two corrections and its rows read', span('b775', 16, 19)),
    g=('b775`s gate tool of (S)(3) (a) to (c) and its sweep tool of (S)(5), each with its corrections', span('b775', 35, 43)),
    gr=('b775`s gated repository created private, seeded, pushed and read back', span('b775', 60, 61)),
    cl=('b775`s lock to its closing, of which 1.00 h a wait on the author`s answer at the root', span('b775', 167, 175)),
)
assert LIKE['cl'][1]['hours'] == 5.53, LIKE['cl']
rows = []


def add(key, comp, what, lines, lo, hi, like, kind='flat'):
    L_ = LIKE[like][1] if like else NONE_LIKE
    rows.append(dict(key=key, component=comp, what=what, lines=lines, lo_h=lo, hi_h=hi, kind=kind, summed=True, like=L_))


EDS = [('E1', 'A Place to Stand, v6.0 to v6.1', 110, 0.30, 1.00), ('E2', 'Weil Positivity Is Equivalent to the Riemann Hypothesis, v3.0 to v3.1', 7, 0.10, 0.40),
       ('E3', 'The Epstein Control Object at Discriminant -23, v1.0 to v1.1', 24, 0.15, 0.50), ('E4', 'The Residue of the Riemann Hypothesis, v2.0 to v2.1', 4, 0.10, 0.30),
       ('E5', 'Paths to the Critical Line, v1.0 to v1.1', 3, 0.10, 0.30), ('E6', 'The Unconditional Surround of xi, v1.0 to v1.1', 5, 0.10, 0.30),
       ('E7', 'Index Arity at the Critical Line, v1.0 to v1.1', 6, 0.10, 0.30), ('E8', 'Invariance Barriers in Analytic Number Theory, v2.0 to v2.1', 4, 0.10, 0.30)]
add('step zero', '0', 'the rest of step zero: the source files found by tools/b776_sources.py, the misses, the intake, the step-zero, events and defects banks and the step-zero commit',
    'four banks by hand', 0.25, 0.75, 'z')
add('(1)', '1', 'b775 at its weight and the corrigendum (a) to (y), one line each in this act`s corrigendum bank', '25 lines', 0.30, 1.00, 'c')
add('(5)', '1', 'THE SOURCES: the bank data/b776_sources.txt, a BIBLIOGRAPHY row for each row FOUND, Watkins 2004 read at its introduction ((5)(b)), S21`s figure read at data/b755_cand_j.txt :14 ((5)(c)), the rows [B] and [B2] ((5)(d))',
    '50 rows ; about 46 BIBLIOGRAPHY rows', 0.60, 2.00, 'lit')
add('[O]', '1', 'THE THREE ORDERS of part 4`s block [O]: tools/standing/orders.py read for the line it takes a status from, a dry read on the three lines, then the lines', '3 lines', 0.20, 0.60, 'o')
add('(6)(a)', '1', 'THE FRAME banked as data/b776_frame.txt, its five lines byte for byte', '5 lines', 0.05, 0.20, None)
add('keys', '2', 'THE KEYS TOOL tools/b776_keys.py: part 2`s keys applied in its order by its seven kinds, each anchor found once or the key returned, the composition against the expected size and sha256, the edition written beside its source and read back; its controls; committed before its run',
    '200-400 python', 0.50, 1.50, 'k')
for key, title, nk, lo, hi in EDS:
    add(key, '2', '%s: the source confirmed by its digest, %d keys, the composition`s digest, the new file written and read back, the papers` commit' % (title, nk),
        'keys %d' % nk, lo, hi, 'e', kind='edition')
add('lines', '2', 'THE LEDGER LINES: each edition`s REGISTRY block ((4)(e)), its orders and fact items at its next edition served or carried ((4)(f)), the ERRATA entries [E1] and [E2] with their searches ((4)(h)), the items with no key ((7)), each line after its ledger`s last line not blank',
    'about 50 ledger lines', 1.00, 3.00, 'ln')
add('(4)(g)', '2', 'THE CONTROL PAPER`S EDITION IN THE ENTRY: the dated line at FINDINGS`s end and check 29 reading REGISTRY`s row, its planted control committed before the command that uses it',
    '1 line ; 1 check', 0.40, 1.50, 'rw')
add('gate tools', '3', 'THE GATE of (S)(3) (a) to (e) and THE SWEEP of (S)(5) for this act, each with its controls, committed before its run', '200-400 python', 0.50, 1.50, 'g')
for key, title in (('G1', 'Weil Positivity Is Equivalent to the Riemann Hypothesis'), ('G2', 'The Epstein Control Object at Discriminant -23'), ('G3', 'A Place to Stand')):
    add(key, '3', '%s to the gate: lines (a) to (e) printed; on the author`s word the paper enters, the two generated files rebuilt whole, committed, pushed by the gated push and read back' % title,
        'one gate ; one entry', 0.20, 0.60, 'gr', kind='gate')
add('close', '4', 'THE RECORD CLOSE of (2): each commit read back at its remote; each edition`s digest beside part 2`s and each ledger`s old bytes a prefix of its new; the address scan, the ferry scan and the identifier scan; data/b776_closing.txt with (9)`s count, the hours by step with the waits apart, and the root`s answer',
    'one page ; the scans', 2.00, 4.53, 'cl')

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
eds = [r['key'] for r in rows if r['kind'] == 'edition']
while lo_sum > CEIL and len(eds) > 3:
    k = eds.pop()
    r = next(x for x in rows if x['key'] == k)
    r['summed'] = False
    dropped.append(k)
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


J = dict(at=NOW.strftime('%Y-%m-%dT%H:%M:%SZ'), ceiling_h=CEIL, begin_by_h=BEGIN_BY, opening_row='2026-12-03T12:40:07Z', spent_h=spent,
         lo_sum_h=lo_sum, hi_sum_h=hi_sum, begin_lo=s_lo, begin_hi=s_hi, end_lo_h=end_lo, end_hi_h=end_hi, late_lo=late_lo, late_hi=late_hi,
         dropped=dropped, dispatches=[0, 0], rows=rows)
T = ['b776 -- STEP ZERO, (R386)(3): THE PRICE TABLE, FROM BANKED TIMINGS, BEFORE COMPONENT 1 (%s)' % J['at'], '',
     '### written by tools/b776_price.py, committed before its run, from b775`s step rows (data/b775_steps.json) its like rows name; its json',
     '### data/b776_price.json written by the same run. Rows are items: the key | the component | what it is | lines | hours, each priced beside',
     '### what a like row of b775 took, its two step rows and commits named. An estimate is the seat`s and printed so; a row`s upper figure is the',
     '### seat`s and no cap. No figure of the navigator`s workspace enters this table. Nothing built and no dispatch sent at this act ((12)).', '',
     '## THE BANKED TIMINGS THE TABLE READS']
for nm, L_ in LIKE.values():
    T.append('  %s: %s, %.2f h (%s to %s)' % (nm, L_['span'], L_['hours'], L_['commits'][0], L_['commits'][1]))
T += ['', '## THE TABLE', '  STEP ZERO, SPENT   %.2f h from the opening row (relay 88e37e90 at 12:40:07Z) to this table' % spent]
for r in rows:
    T.append('  %-11s C%-2s %s | %s | %.2f-%.2f h ; like %s, %s h | %s' % (
        r['key'], r['component'], r['what'][:160], r['lines'], r['lo_h'], r['hi_h'], r['like']['span'],
        '-' if r['like'].get('hours') is None else '%.2f' % r['like']['hours'],
        ('begins at hour %.2f-%.2f' % (s_lo[r['key']], s_hi[r['key']])) if r['summed'] else 'DROPPED by (3)`s default'))
T += ['  THE SUM            step zero %.2f + the table %.2f-%.2f = %.2f-%.2f h ; nothing built, no dispatch' % (
    spent, round(lo_sum - spent, 2), round(hi_sum - spent, 2), lo_sum, hi_sum), '',
      '## THE CEILING ((R386)(3)): 14 hours from the opening row; the last of (4)`s editions begun by hour 9',
      '  the opening row 2026-12-03T12:40:07Z ; THE LAST EDITION BEGUN NO LATER THAN %s (hour 9) ; the 14 hours end at %s' % (fmt(BEGIN_BY), fmt(CEIL)),
      '  THE LOWER SUM %.2f h against 14 h -> %s ; the upper sum %.2f h beside it, the seat`s, no cap' % (
          lo_sum, ('WITHIN, BY %.2f h' % (CEIL - lo_sum)) if lo_sum <= CEIL else 'OVER', hi_sum),
      '  AT THE LOWER FIGURES the last edition (%s) begins at hour %.2f and the close at hour %.2f, ending at hour %.2f ; editions past hour 9: %s' % (
          last, s_lo[last], s_lo['close'], end_lo, ', '.join(late_lo) or 'NONE'),
      '  AT THE UPPER FIGURES the last edition begins at hour %.2f, the close at hour %.2f, ending at hour %.2f ; editions past hour 9: %s' % (
          s_hi[last], s_hi['close'], end_hi, ', '.join(late_hi) or 'NONE'),
      '  (3)`s DEFAULT: %s' % (('the lower sum over the ceiling -- dropped from the end of (4)`s order: %s, each passed to the next act by one line of the closing' % ', '.join(dropped))
                               if dropped else 'the lower sum within the ceiling, NOTHING DROPPED'), '',
      '## THE WAITS, APART FROM THE HOURS',
      '  the author`s word after each paper`s gate lines (a) to (e) are printed ((6)(c)), three in all, each printed with its times;',
      '  the author`s word where the ruling says to wait (the author`s word of 2026-12-03 :5): a part or source file not found or with another digest,',
      '  a key returned, or the act passing its ceiling. None is priced; each is printed with its time.', '',
      '### ### **THE PRICE TABLE: STEP ZERO %.2f h ; THE LOWER SUM %.2f h AGAINST THE CEILING 14 h, %s ; THE UPPER SUM %.2f h ; EDITIONS 8, %s ; NOTHING BUILT, NO DISPATCH ; THE LAST EDITION BEGUN BY %s**' % (
          spent, lo_sum, ('WITHIN BY %.2f h' % (CEIL - lo_sum)) if lo_sum <= CEIL else 'OVER', hi_sum,
          ('DROPPED %s' % ', '.join(dropped)) if dropped else 'NONE DROPPED', fmt(BEGIN_BY)), '']
text = '\n'.join(T)


def main(argv):
    if argv[1:] != ['write']:
        sys.exit('### usage: python -X utf8 -u tools/b776_price.py write')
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
