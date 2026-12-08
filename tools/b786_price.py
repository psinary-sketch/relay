# -*- coding: utf-8 -*-
"""tools/b786_price.py -- b786 step zero, (R396)(3)(a), (b): THE PRICE TABLE from banked rates, the close priced before the ceiling is
taken (b784's, carried under this act's name, its like rows read from the step rows of b784, the last record close and the last act of
editions put to the gate).

Reads b784's step rows (data/b784_steps.json) for each like row's span, prices each item of the ferry's components in (R396)'s order -- the
rest of step zero, the amendment rows of (2) and the arms set per (2)(c), the list of the files written after the lock of (3)(c) and the
waiting-items tool of (3)(d); b785 at its weight and the corrigendum (cg) to (ck) of (1), the source rows of (4); the keys tool of (5)(a),
the thirteen editions written and their REGISTRY blocks of (5)(f); the builder's check and the gate's tools, and the thirteen editions to
the gate of (6) in its order; and the record close of (2) -- and schedules them at their lower and upper figures against the ceiling of 10
hours from the opening row, the waits for the author's words counted inside it, the thirteen editions written by hour 3.
THE CLOSE IS PRICED BEFORE THE CEILING IS TAKEN ((3)(b)): its lower figure is b784's own record close, from its last gate's entry (row 37)
to its closing row (row 51), the wait on its root answer inside it; the hour at which the close must begin for the act to end inside 10
hours is the ceiling less that figure, and that hour, not the ceiling, is the hour by which the last gate is begun. THE OPENING ROW is the
act's first step row, relay ab7123b6 at 2026-12-08T12:59:24Z ((3): "the row that begins the act's step rows"), every hour counted from it.
(3)(b)'s default in place of a question: where the lower sum exceeds the ceiling or the hour comes, the gates stand in (6)'s order and each
edition whose gate is not begun by that hour is carried to the next act by one line of the closing, written and unaltered; no other item
is dropped. The waits are not priced; each is printed with its times, and each counts inside the 10 hours.

Usage: python -X utf8 -u tools/b786_price.py write   -- writes data/b786_price.txt and data/b786_price.json (LF, no BOM), each once,
                                                        refused where either stands. No other mode; nothing else written."""
import datetime as dt
import io
import json
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OPEN = dt.datetime(2026, 12, 8, 12, 59, 24)
CEIL, EDS_BY = 10.0, 3.0
OUT_T, OUT_J = 'data/b786_price.txt', 'data/b786_price.json'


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
    z=('b784`s price tool to its step-zero banks` commit (its waiting-items tool and citation sections between)', span('b784', 2, 4)),
    c=('b784`s step-zero banks to its weight and corrigendum commit', span('b784', 4, 5)),
    a=('b784`s ledgers tool mended once to its ledger banks (the papers` lines written, pushed and read back)', span('b784', 5, 8)),
    k=('b784`s keys tool under its name, its Status tool and its nine editions` papers commit', span('b784', 9, 11)),
    ln=('b784`s REGISTRY tool mended once, the papers` commit of nine REGISTRY blocks and the REGISTRY banks', span('b784', 12, 15)),
    g=('b784`s gate and reference tools, the reference tool mended once', span('b784', 16, 17)),
    gr=('b784`s nine gates from its gate tools to its last entry, each with its builder check, its gate, its question, the author`s word and an entry, the waits inside', span('b784', 16, 37)),
    cl=('b784`s record close, from its last gate`s entry to its closing row, its README, residue read and the wait on the author`s answer at its root inside it', span('b784', 37, 51)),
)
assert LIKE['cl'][1]['commits'] == ['40084466', 'a32c452f'], LIKE['cl']
assert LIKE['gr'][1]['commits'] == ['39a1e08a', '40084466'], LIKE['gr']
CLOSE_LO = LIKE['cl'][1]['hours']
CLOSE_BEGIN_BY = round(CEIL - CLOSE_LO, 2)       # ### (3)(b): the hour the close must begin, and the hour by which the last gate is begun
GATE_EACH = round(LIKE['gr'][1]['hours'] / 9, 2)
rows = []


def add(key, comp, what, lines, lo, hi, like, kind='flat'):
    L_ = LIKE[like][1] if like else NONE_LIKE
    rows.append(dict(key=key, component=comp, what=what, lines=lines, lo_h=lo, hi_h=hi, kind=kind, summed=True, like=L_))


# ### part 2's EACH EDITION (data/b786_keys.txt :8-:20), in its order, with each paper's keys
EDS = [('E1', 'Weil Positivity Is Equivalent to the Riemann Hypothesis, v3_2 to v3_3', 3), ('E2', 'The Epstein Control Object at Discriminant -23, v1_2 to v1_3', 8),
       ('E3', 'Invariance Barriers in Analytic Number Theory, v2_3 to v2_4', 16), ('E4', 'Balance and Positivity, v1_0_2 to v1_0_3', 7),
       ('E5', 'Which Structure Confines the Zeros?, v3_1_1 to v3_1_2', 10), ('E6', 'Simplicity of Riemann Zeros, v2_0_2 to v2_0_3', 4),
       ('E7', 'The Residue of the Riemann Hypothesis, v2_5 to v2_6', 11), ('E8', 'The Third Identity Element of Arithmetic, v4_1 to v4_2', 6),
       ('E9', 'Paths to the Critical Line, v1_5 to v1_6', 17), ('E10', 'The Instructions in the Specification of xi(s), Stage by Stage, v5_0 to v5_1', 26),
       ('E11', 'Exhaustive Enumeration, v3_1 to v3_2', 4), ('E12', 'The Unconditional Surround, v1_3 to v1_4', 4), ('E13', 'A Place to Stand, v7_1 to v7_2', 37)]
assert sum(n for _k, _t, n in EDS) == 153 and len(EDS) == 13
# ### (6)'s order
GATES = [('G1', 'the criterion paper (v3.3)'), ('G2', 'The Epstein Control Object at Discriminant -23 (v1.3)'), ('G3', 'Invariance Barriers in Analytic Number Theory (v2.4)'),
         ('G4', 'Balance and Positivity (v1.0.3)'), ('G5', 'Which Structure Confines the Zeros? (v3.1.2)'), ('G6', 'Simplicity of Riemann Zeros (v2.0.3)'),
         ('G7', 'The Residue of the Riemann Hypothesis (v2.6)'), ('G8', 'The Third Identity Element of Arithmetic (v4.2)'), ('G9', 'Paths to the Critical Line (v1.6)'),
         ('G10', 'The Instructions in the Specification of xi(s), Stage by Stage (v5.1)'), ('G11', 'Exhaustive Enumeration (v3.2)'),
         ('G12', 'The Unconditional Surround (v1.4)'), ('G13', 'A Place to Stand (v7.2)')]
add('step zero', '0', 'the rest of step zero: the citation sections, the read-first bank and citation check, this table, the intake, the ferry scan, the misses, the step-zero, events and defects banks and the step-zero commit',
    'five banks by hand', 0.30, 0.75, 'z')
add('(2)', '0', 'THE AMENDMENT ROWS of (2)(a) to (2)(h), each entered as an amendment row of this act`s own where a tool reads it from such a row, and the arms set to the ruling`s words per (2)(c)',
    'amendment rows ; the arms', 0.10, 0.50, None)
add('(3)(c)', '0', 'THE FILES WRITTEN AFTER THE LOCK: data/b786_writes_after_lock.txt, as b784 banked its own',
    'one bank', 0.10, 0.35, None)
add('(3)(d)', '0', 'THE WAITING ITEMS: b784`s tool under this act`s name, committed before its run, listing for each of the thirteen papers every OPEN_TRAILS and ERRATA line naming it at its next edition with no closing word, each with the key that serves it, [D]`s word or CARRIED',
    'a tool ; its control ; one bank', 0.20, 0.70, None)
add('(1)', '1', 'b785 at its weight from its closing and banks, and the corrigendum (cg) to (ck), one line each in this act`s corrigendum bank, and the corrigenda row for b785',
    '5 lines ; 1 row', 0.10, 0.40, 'c')
add('(4)', '1', 'THE SOURCE ROWS [SR-2] and [SR-4]: b785`s finder once for each file by its size and digest; a row found entered in BIBLIOGRAPHY.md`s section 14 with the seat`s read, the gate item it closes taking its closing line; a row not found carried by one line',
    'two rows or two carry lines', 0.20, 0.80, 'a', kind='ledger')
add('keys', '2', 'THE KEYS TOOL tools/b786_keys.py, b779`s under this act`s name, its date that of part 2`s version lines and its counts 13 papers and 153 keys: each anchor found once or the key returned, each composition against part 2`s expected size and sha256; committed before its run',
    'a rename and its paths', 0.10, 0.40, 'k')
for key, title, nk in EDS:
    add(key, '2', '%s: the source confirmed by its digest, %d keys, the composition`s digest, the new file written and read back, the papers` commit' % (title, nk),
        'keys %d' % nk, 0.02, 0.10, None, kind='edition')
add('lines', '2', 'THE REGISTRY BLOCKS of (5)(f): one block for each edition written, in the form b784 wrote, by a tool committed before its run; the papers` commit and its banks',
    'thirteen REGISTRY blocks', 0.15, 0.60, 'ln')
add('gate tools', '3', 'THE REFERENCE TOOL as b784`s (7) ran it, THE BUILDER`S CHECK MODE over the gated clone with the edition added ((6)(a)), THE GATE of (S)(3) carried from b784 to thirteen editions and the papers then inside, and the entry tool; each committed before its run',
    'carried tools ; thirteen subjects', 0.30, 1.00, 'g')
for key, title in GATES:
    add(key, '3', '%s to the gate: the builder in its check mode first; the gate`s lines printed whole with the reference tool`s print; a question of its own where the gate prints an item, or a place in the one question after the last gate; an entry rebuilds the generated files, committed, pushed by the gated push and read back' % title,
        'one check ; one gate ; a question or a place in one ; an entry or none', 0.25, 0.70, 'gr', kind='gate')
add('close', '4', 'THE RECORD CLOSE of (2): each commit read back at its remote; each edition`s digest beside part 2`s and each ledger`s old bytes a prefix of its new; the address, ferry and identifier scans; data/b786_closing.txt with (8)`s count, the hours by step with the waits apart, and the root`s answer',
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
eds = [r['key'] for r in rows if r['kind'] == 'edition']
gates = [r['key'] for r in rows if r['kind'] == 'gate']
last, lastg = eds[-1], gates[-1]
ed_end_lo = round(s_lo[last] + 0.02, 2)
ed_end_hi = round(s_hi[last] + 0.10, 2)
late_ed_lo = [k for k in eds if round(s_lo[k] + 0.02, 2) > EDS_BY]
late_ed_hi = [k for k in eds if round(s_hi[k] + 0.10, 2) > EDS_BY]
lateg_lo = [k for k in gates if s_lo[k] > CLOSE_BEGIN_BY]
lateg_hi = [k for k in gates if s_hi[k] > CLOSE_BEGIN_BY]
carried = lateg_lo if lo_sum > CEIL else []   # ### (3)(b)'s default at the table: only where the lower sum exceeds the ceiling


def fmt(h):
    return (OPEN + dt.timedelta(hours=h)).strftime('%Y-%m-%dT%H:%M:%SZ')


J = dict(at=NOW.strftime('%Y-%m-%dT%H:%M:%SZ'), ceiling_h=CEIL, editions_by_h=EDS_BY, close_lo_h=CLOSE_LO, close_begin_by_h=CLOSE_BEGIN_BY,
         close_begin_by=fmt(CLOSE_BEGIN_BY), editions_by=fmt(EDS_BY), ceiling_ends=fmt(CEIL), opening_row='2026-12-08T12:59:24Z',
         opening_row_reading='the act`s first step row, relay ab7123b6 (the opening row, data/act_current.json committed there)',
         gate_each_banked_h=GATE_EACH, spent_h=spent, lo_sum_h=lo_sum, hi_sum_h=hi_sum, begin_lo=s_lo, begin_hi=s_hi, end_lo_h=end_lo, end_hi_h=end_hi,
         editions_end_lo_h=ed_end_lo, editions_end_hi_h=ed_end_hi, late_editions_lo=late_ed_lo, late_editions_hi=late_ed_hi,
         late_gates_lo=lateg_lo, late_gates_hi=lateg_hi, carried=carried, waits_inside=True, margin_for_waits_lo_h=round(CEIL - lo_sum, 2), dispatches=[0, 0], rows=rows)
T = ['b786 -- STEP ZERO, (R396)(3)(a), (b): THE PRICE TABLE, FROM BANKED TIMINGS, THE CLOSE PRICED BEFORE THE CEILING IS TAKEN (%s)' % J['at'], '',
     '### written by tools/b786_price.py, committed before its run, from b784`s step rows (data/b784_steps.json), the last record close and the',
     '### last act of editions put to the gate; its json data/b786_price.json written by the same run. Rows are items: the key | the component |',
     '### what it is | lines | hours, each priced beside what a like row took, its two step rows and commits named. An estimate is the seat`s and',
     '### printed so; a row`s upper figure is the seat`s and no cap. No figure of the navigator`s workspace enters this table. Nothing built and',
     '### no dispatch sent at this act ((2), (13)). THE OPENING ROW is the act`s first step row, relay ab7123b6 at 12:59:24Z, data/act_current.json',
     '### committed there; every hour below counted from it.', '',
     '## THE BANKED TIMINGS THE TABLE READS']
for nm, L_ in LIKE.values():
    T.append('  %s: %s, %.2f h (%s to %s)' % (nm, L_['span'], L_['hours'], L_['commits'][0], L_['commits'][1]))
T += ['  b784`s nine gates at %.2f h each on the mean of their span, the waits inside; each gate below priced at 0.25-0.70 h beside it' % GATE_EACH,
      '', '## THE CLOSE, PRICED FIRST ((3)(b))',
      '  b784`s record close %.2f h (rows 37 to 51, %s to %s), its README, its residue read and the wait on its root answer inside it: THE CLOSE`S LOWER FIGURE ; the seat`s upper 2.00 h beside it, no cap' % (
          CLOSE_LO, LIKE['cl'][1]['commits'][0], LIKE['cl'][1]['commits'][1]),
      '  THE HOUR THE CLOSE MUST BEGIN for the act to end inside 10 hours: hour %.2f, %s ; THE LAST GATE BEGUN BY THAT HOUR, not by the ceiling' % (CLOSE_BEGIN_BY, fmt(CLOSE_BEGIN_BY)),
      '  (at the close`s upper figure the hour would be %.2f, %s, printed beside and not governing: the price is the banked figure)' % (CEIL - 2.0, fmt(CEIL - 2.0)),
      '', '## THE TABLE', '  STEP ZERO, SPENT   %.2f h from the opening row (relay ab7123b6 at 12:59:24Z) to this table' % spent]
for r in rows:
    T.append('  %-11s C%-2s %s | %s | %.2f-%.2f h ; like %s, %s h | begins at hour %.2f-%.2f' % (
        r['key'], r['component'], r['what'][:170], r['lines'], r['lo_h'], r['hi_h'], r['like']['span'],
        '-' if r['like'].get('hours') is None else '%.2f' % r['like']['hours'], s_lo[r['key']], s_hi[r['key']]))
T += ['  THE SUM            step zero %.2f + the table %.2f-%.2f = %.2f-%.2f h ; nothing built, no dispatch' % (
    spent, round(lo_sum - spent, 2), round(hi_sum - spent, 2), lo_sum, hi_sum), '',
      '## THE CEILING ((R396)(3)(a), (b)): 10 hours of the clock from the opening row, the waits for the author`s words counted inside it; the thirteen editions written by hour 3; the last gate begun by the hour the close must begin',
      '  the opening row 2026-12-08T12:59:24Z ; THE THIRTEEN EDITIONS WRITTEN BY %s (hour 3) ; THE CLOSE BEGUN, AND THE LAST GATE BEGUN, NO LATER THAN %s (hour %.2f) ; the 10 hours end at %s' % (
          fmt(EDS_BY), fmt(CLOSE_BEGIN_BY), CLOSE_BEGIN_BY, fmt(CEIL)),
      '  THE LOWER SUM %.2f h against 10 h -> %s ; the upper sum %.2f h beside it, the seat`s, no cap' % (
          lo_sum, ('WITHIN, BY %.2f h, which is all the room the waits have at the lower figures' % (CEIL - lo_sum)) if lo_sum <= CEIL else 'OVER', hi_sum),
      '  AT THE LOWER FIGURES the last edition (%s) ends by hour %.2f, the last gate (%s) begins at hour %.2f and the close at hour %.2f, ending at hour %.2f ; editions ending past hour 3: %s ; gates begun past hour %.2f: %s' % (
          last, ed_end_lo, lastg, s_lo[lastg], s_lo['close'], end_lo, ', '.join(late_ed_lo) or 'NONE', CLOSE_BEGIN_BY, ', '.join(lateg_lo) or 'NONE'),
      '  AT THE UPPER FIGURES the last edition ends by hour %.2f, the last gate begins at hour %.2f, the close at hour %.2f, ending at hour %.2f ; editions ending past hour 3: %s ; gates begun past hour %.2f: %s' % (
          ed_end_hi, s_hi[lastg], s_hi['close'], end_hi, ', '.join(late_ed_hi) or 'NONE', CLOSE_BEGIN_BY, ', '.join(lateg_hi) or 'NONE'),
      '  (3)(b)`s DEFAULT: %s' % (('the lower sum over the ceiling -- the gates in (6)`s order, and carried to the next act by one line of the closing each, written and unaltered: %s' % (', '.join(carried) or 'NONE, every gate begun by the close`s hour at the lower figures'))
                                  if lo_sum > CEIL else 'the lower sum within the ceiling, NOTHING CARRIED BY THE DEFAULT AT THE TABLE; the gates in (6)`s order, each begun by the close`s hour or carried by one line as (3)(b) says'), '',
      '## THE WAITS, COUNTED INSIDE THE CEILING AND NOT PRICED',
      '  the author`s word on each edition whose gate prints an item (one question each, (6)(c)), and on the editions whose gates print none (one',
      '  question after the last gate); the author`s word where the ruling says to wait (PATHS, :9): a part not found or found with another',
      '  digest (none at step zero: the three parts found at their digests); and the root question of (12). Each is printed with its time and',
      '  counted inside the 10 hours ((3)(a)).', '',
      '### ### **THE PRICE TABLE: STEP ZERO %.2f h ; THE CLOSE %.2f h (b784`s) ; THE CLOSE AND THE LAST GATE BEGUN BY %s (hour %.2f) ; THE LOWER SUM %.2f h AGAINST THE CEILING 10 h, %s ; THE UPPER SUM %.2f h ; EDITIONS 13, WRITTEN BY %s ; GATES 13, %s ; NOTHING BUILT, NO DISPATCH ; THE WAITS INSIDE THE CEILING**' % (
          spent, CLOSE_LO, fmt(CLOSE_BEGIN_BY), CLOSE_BEGIN_BY, lo_sum, ('WITHIN BY %.2f h' % (CEIL - lo_sum)) if lo_sum <= CEIL else 'OVER', hi_sum,
          fmt(EDS_BY), ('CARRIED BY THE DEFAULT %s' % ', '.join(carried)) if carried else 'NONE CARRIED'), '']
text = '\n'.join(T)


def main(argv):
    if argv[1:] != ['write']:
        sys.exit('### usage: python -X utf8 -u tools/b786_price.py write')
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
