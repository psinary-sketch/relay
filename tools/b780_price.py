# -*- coding: utf-8 -*-
"""tools/b780_price.py -- b780 step zero, (R390)(3): THE PRICE TABLE from banked rates, before Component 1 (b779's, carried under this
act's name, its like rows read from b779's step rows).

Reads b779's step rows (data/b779_steps.json) for each like row's span, prices each item of the ferry's components -- the rest of step
zero; the four pins of (4)(e) read at their remotes with REGISTRY.md; the keys tool and the one edition of (4); the gate's tools and the
edition to the gate of (6) with its question; then, while the author's word is awaited, the ledger lines of (4)(f), the corrigendum of (1)
and the sources of (5); the entry of (6)(d) where the word is to enter; the pointer of (9); the fact items [H1] to [H11] of (8); the record
close -- and schedules them at their lower and upper figures against the ceiling of 6 hours from the opening row, the wait for the
author's word counted inside it, the begin-by of hour 2 for the edition of (4) and of hour 4 for the gate of (6). THE OPENING ROW is the
act's first step row, relay 48ce3c6d at 2026-12-05T07:21:19Z (data/act_current.json's commit; (R390) commits no registration). THE STOP ON
THE MEMORY HOLD, from the seat's stop at 07:22:58Z to the author's word at 07:46:35Z (data/b780_author_words_preseal.txt :5), is not
counted against the ceiling by that word: every hour below is the clock's hours from the opening row less that stop, and each clock time
printed adds it back. THE ORDER is the seat's, so that the edition and its gate begin by their hours at the upper figures: the edition
directly after the pins its rows rest on, its gate directly after it, and the ledger lines, the corrigendum and the sources while the
author's word is awaited; none of them is an input of the gate ((5): a row NOT ENTERED is printed at line (c) from the step-zero find).
(3)'s default in place of a question: where the lower sum exceeds the ceiling, the fact items [H1] to [H11] of (8) are dropped, each
printed; the edition of (4) and the gate of (6) are never dropped. The wait is not priced; it is printed with its times and counts inside
the 6 hours.

Usage: python -X utf8 -u tools/b780_price.py write   -- writes data/b780_price.txt and data/b780_price.json (LF, no BOM), each once,
                                                        refused where either stands. No other mode; nothing else written."""
import datetime as dt
import io
import json
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OPEN = dt.datetime(2026, 12, 5, 7, 21, 19)
STOP_A, STOP_B = dt.datetime(2026, 12, 5, 7, 22, 58), dt.datetime(2026, 12, 5, 7, 46, 35)
STOP = (STOP_B - STOP_A).total_seconds() / 3600
CEIL, BEGIN_BY, GATE_BY = 6.0, 2.0, 4.0
OUT_T, OUT_J = 'data/b780_price.txt', 'data/b780_price.json'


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
    z=('b779`s price tool to its step-zero banks` commit and the worklist after it', span('b779', 7, 9)),
    d=('b779`s three declarations read at their tags in the kernel clones', span('b779', 9, 10)),
    k=('b779`s keys tool renamed and its eight compositions with the papers` commit and the editions banks', span('b779', 10, 13)),
    g=('b779`s reference bank and its gate tool committed before any run', span('b779', 22, 23)),
    gr=('b779`s Paths put to the gate: the gate and sweep banks and the seat`s read, its question composed', span('b779', 23, 24)),
    ln=('b779`s ledger tool of (5)(f) and (g), the papers` commit and the ledgers banks', span('b779', 13, 16)),
    c=('b779`s corrigendum (an) to (av) after its ledgers banks', span('b779', 16, 17)),
    src=('b779`s sources tool`s bank route, the papers` commit and the bank', span('b779', 17, 20)),
    e=('b779`s entry tool committed and Paths entered with its push read back (the Residue`s gate inside the same span)', span('b779', 25, 26)),
    o=('b779`s tool for the fact items [G1] to [G8], repaired once, the papers` commit and its banks', span('b779', 41, 44)),
    cl=('b779`s record close from its facts banks to its closing, the wait on the author`s answer at the root inside it', span('b779', 44, 54)),
)
assert LIKE['cl'][1]['hours'] == 1.42, LIKE['cl']
rows = []


def add(key, comp, what, lines, lo, hi, like, kind='flat'):
    L_ = LIKE[like][1] if like else NONE_LIKE
    rows.append(dict(key=key, component=comp, what=what, lines=lines, lo_h=lo, hi_h=hi, kind=kind, summed=True, like=L_))


add('step zero', '0', 'the rest of step zero: the sources found, this table, the intake, the author`s words of [W] banked, the misses, the step-zero, events and defects banks and the step-zero commit',
    'five banks by hand', 0.30, 0.80, 'z')
add('(4)(e)', '1', 'THE FOUR PINS READ AT THEIR REMOTES before the edition is written: SIDE-trivium v0.1.2, SIDE-bijection v0.2.1, SIDE-cosmo v0.3.1 and SIDE-meta v0.3, each tag peeled with the toolchain file and the manifest at that commit, printed beside its row; REGISTRY.md read for each name',
    '4 rows ; 4 names', 0.15, 0.50, 'd')
add('(4)', '2', 'THE KEYS TOOL tools/b780_keys.py, b779`s renamed, committed before its run: part 2`s 270 keys in one paper, each anchor found once or the key returned, the composition against 293,054 bytes, b695347e, the edition written beside v6_1 and read back, the papers` commit',
    'keys 270 ; one edition', 0.15, 0.50, 'k', kind='edition')
add('gate tools', '3', 'THE GATE of (S)(3) (a) to (e) and THE SWEEP of (S)(5) carried from b779 for one paper against the twelve inside, line (b) over every row of the Correspondence with the six new declarations, the hand reads of (c) over [MAP], of (d) over FP-3 and of (e) over [L]; committed before its run',
    'carried tools ; three hand reads', 0.30, 1.25, 'g')
add('(6)', '3', 'A PLACE TO STAND v7.0 TO THE GATE: lines (a) to (e) printed whole with each item, one question put to the author, enter or not, the wait printed with its times',
    'one gate ; one question', 0.75, 2.50, 'gr', kind='gate')
add('(4)(f)', '2', 'THE LEDGER LINES of (4)(f), while the word is awaited: the REGISTRY block naming v7_0 as the copy of record, the six fact items of [O] closed in the block`s words, and one ERRATA line',
    'about 10 ledger lines', 0.30, 1.00, 'ln')
add('(1)', '1', 'b779 at its weight and the corrigendum (aw) to (bh), one line each in this act`s corrigendum bank, and the corrigenda row for b779',
    '12 lines ; 1 row', 0.15, 0.50, 'c')
add('(5)', '1', 'THE SOURCES: data/b780_sources.txt, each row FOUND (data/b780_sources_find.txt) with its size, sha256, places read and date, a BIBLIOGRAPHY row for each work it does not hold and an appended dated line for each it holds; no page carrying an address quoted',
    '10 rows ; up to 10 BIBLIOGRAPHY lines', 0.30, 1.00, 'src')
add('(6)(d)', '3', 'THE ENTRY where the author`s word is to enter: v7_0 in place of v6_1 under (R388)(6)(d), the two generated files rebuilt whole, committed, pushed by the gated push and read back; where the word is not to enter, nothing',
    'one entry or none', 0.20, 0.60, 'e', kind='entry')
add('(9)', '3', 'THE POINTER of (9): Appendix R of v7_0 read for the three readings the Third Identity Element`s :128 names, the item of b779`s closing :532 closed by one line or left standing',
    'one read ; one line', 0.05, 0.15, None)
add('(8)', '4', 'THE FACT ITEMS [H1] to [H11] of part 3`s block [F] as OPEN_TRAILS lines at the editions or acts they name', '11 ledger lines', 0.15, 0.50, 'o', kind='h')
add('close', '4', 'THE RECORD CLOSE of (2): each commit read back at its remote; the edition`s digest beside part 2`s and each ledger`s old bytes a prefix of its new; the address, ferry and identifier scans; data/b780_closing.txt with (10)`s count, the hours by step with the waits apart, and the root`s answer',
    'one page ; the scans', 1.00, 2.50, 'cl')

NOW = dt.datetime.utcnow().replace(microsecond=0)
spent = round((NOW - OPEN).total_seconds() / 3600 - STOP, 2)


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
if lo_sum > CEIL:   # ### (3)'s default: [H1] to [H11]; the edition and the gate never dropped
    r = next(x for x in rows if x['kind'] == 'h')
    r['summed'] = False
    dropped.append(r['key'])
    lo_sum = round(lo_sum - r['lo_h'], 2)
    hi_sum = round(hi_sum - r['hi_h'], 2)
s_lo, end_lo = sched('lo_h')
s_hi, end_hi = sched('hi_h')


def fmt(h):
    return (OPEN + dt.timedelta(hours=h + STOP)).strftime('%Y-%m-%dT%H:%M:%SZ')


late_lo = [k for k, by in (('(4)', BEGIN_BY), ('(6)', GATE_BY)) if s_lo[k] > by]
late_hi = [k for k, by in (('(4)', BEGIN_BY), ('(6)', GATE_BY)) if s_hi[k] > by]
J = dict(at=NOW.strftime('%Y-%m-%dT%H:%M:%SZ'), ceiling_h=CEIL, begin_by_h=BEGIN_BY, gate_begin_by_h=GATE_BY, opening_row='2026-12-05T07:21:19Z',
         opening_row_reading='the act`s first step row, relay 48ce3c6d (data/act_current.json`s commit); (R390) commits no registration',
         stop=dict(from_='2026-12-05T07:22:58Z', to='2026-12-05T07:46:35Z', hours=round(STOP, 4), by='the author`s word on the memory hold, data/b780_author_words_preseal.txt :5'),
         spent_h=spent, lo_sum_h=lo_sum, hi_sum_h=hi_sum, begin_lo=s_lo, begin_hi=s_hi, end_lo_h=end_lo, end_hi_h=end_hi, late_lo=late_lo, late_hi=late_hi,
         dropped=dropped, waits_inside=True, margin_for_waits_lo_h=round(CEIL - lo_sum, 2), dispatches=[0, 0], rows=rows,
         clock=dict(edition_by=fmt(BEGIN_BY), gate_by=fmt(GATE_BY), ceiling_ends=fmt(CEIL)))
T = ['b780 -- STEP ZERO, (R390)(3): THE PRICE TABLE, FROM BANKED TIMINGS, BEFORE COMPONENT 1 (%s)' % J['at'], '',
     '### written by tools/b780_price.py, committed before its run, from b779`s step rows (data/b779_steps.json) its like rows name; its json',
     '### data/b780_price.json written by the same run. Rows are items: the key | the component | what it is | lines | hours, each priced beside',
     '### what a like row of b779 took, its two step rows and commits named. An estimate is the seat`s and printed so; a row`s upper figure is the',
     '### seat`s and no cap. No figure of the navigator`s workspace enters this table. Nothing built and no dispatch sent at this act ((14)).',
     '### THE OPENING ROW the act`s first step row, relay 48ce3c6d at 07:21:19Z. THE STOP ON THE MEMORY HOLD, 07:22:58Z to 07:46:35Z (%.2f h), not' % STOP,
     '### counted by the author`s word: each hour below is the clock`s less that stop, each clock time printed adds it back.', '',
     '## THE BANKED TIMINGS THE TABLE READS']
for nm, L_ in LIKE.values():
    T.append('  %s: %s, %.2f h (%s to %s)' % (nm, L_['span'], L_['hours'], L_['commits'][0], L_['commits'][1]))
T += ['', '## THE TABLE, IN THE SEAT`S ORDER', '  STEP ZERO, SPENT   %.2f h from the opening row (relay 48ce3c6d at 07:21:19Z) to this table, the stop of %.2f h not counted' % (spent, STOP)]
for r in rows:
    T.append('  %-10s C%-2s %s | %s | %.2f-%.2f h ; like %s, %s h | %s' % (
        r['key'], r['component'], r['what'][:170], r['lines'], r['lo_h'], r['hi_h'], r['like']['span'],
        '-' if r['like'].get('hours') is None else '%.2f' % r['like']['hours'],
        ('begins at hour %.2f-%.2f' % (s_lo[r['key']], s_hi[r['key']])) if r['summed'] else 'DROPPED by (3)`s default'))
T += ['  THE SUM           step zero %.2f + the table %.2f-%.2f = %.2f-%.2f h ; nothing built, no dispatch' % (
    spent, round(lo_sum - spent, 2), round(hi_sum - spent, 2), lo_sum, hi_sum), '',
      '## THE CEILING ((R390)(3)): 6 hours of the clock from the opening row, the wait for the author`s word counted inside it and the stop on the hold not; the edition of (4) begun by hour 2, the gate of (6) by hour 4',
      '  the opening row 2026-12-05T07:21:19Z ; THE EDITION BEGUN NO LATER THAN %s (hour 2) ; THE GATE BEGUN NO LATER THAN %s (hour 4) ; the 6 hours end at %s' % (
          fmt(BEGIN_BY), fmt(GATE_BY), fmt(CEIL)),
      '  THE LOWER SUM %.2f h against 6 h -> %s ; the upper sum %.2f h beside it, the seat`s, no cap' % (
          lo_sum, ('WITHIN, BY %.2f h, which is all the room the wait has at the lower figures' % (CEIL - lo_sum)) if lo_sum <= CEIL else 'OVER', hi_sum),
      '  AT THE LOWER FIGURES the edition begins at hour %.2f, the gate at hour %.2f and the close at hour %.2f, ending at hour %.2f ; past its hour: %s' % (
          s_lo['(4)'], s_lo['(6)'], s_lo['close'], end_lo, ', '.join(late_lo) or 'NONE'),
      '  AT THE UPPER FIGURES the edition begins at hour %.2f, the gate at hour %.2f, the close at hour %.2f, ending at hour %.2f ; past its hour: %s' % (
          s_hi['(4)'], s_hi['(6)'], s_hi['close'], end_hi, ', '.join(late_hi) or 'NONE'),
      '  (3)`s DEFAULT: %s' % (('the lower sum over the ceiling -- dropped: [H1] to [H11] of (8), each passed to the next act by one line of the closing')
                               if dropped else 'the lower sum within the ceiling, NOTHING DROPPED'), '',
      '## THE WAIT, COUNTED INSIDE THE CEILING AND NOT PRICED',
      '  the author`s word on the monograph, enter or not, its gate printed whole ((6)(c)), the ledger lines, the corrigendum and the sources made while it',
      '  is awaited; the author`s word where the ruling says to wait (PATHS, :9): a part or source file not found or found with another digest (none of the',
      '  parts at step zero; the sources as data/b780_sources_find.txt prints them); a control of the keys tool not as wanted ((4)(d)), awaited at the root;',
      '  and the root question of (13). Each is printed with its time and counted inside the 6 hours ((3)).', '',
      '### ### **THE PRICE TABLE: STEP ZERO %.2f h ; THE LOWER SUM %.2f h AGAINST THE CEILING 6 h, %s ; THE UPPER SUM %.2f h ; ONE EDITION, %s ; ONE GATE ; NOTHING BUILT, NO DISPATCH ; THE EDITION BEGUN BY %s ; THE GATE BEGUN BY %s ; THE STOP ON THE HOLD %.2f h NOT COUNTED ; THE WAIT INSIDE THE CEILING**' % (
          spent, lo_sum, ('WITHIN BY %.2f h' % (CEIL - lo_sum)) if lo_sum <= CEIL else 'OVER', hi_sum,
          ('DROPPED [H1] TO [H11]') if dropped else 'NOTHING DROPPED', fmt(BEGIN_BY), fmt(GATE_BY), STOP), '']
text = '\n'.join(T)


def main(argv):
    if argv[1:] != ['write']:
        sys.exit('### usage: python -X utf8 -u tools/b780_price.py write')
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
