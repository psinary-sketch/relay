# -*- coding: utf-8 -*-
"""tools/b781_price.py -- b781, (R391)(3): THE PRICE TABLE, from banked rates (b780's step rows) and from this act's own timed units of
tools/b781_ladder.py (its controls C1 to C3, data/b781_ladder_units.jsonl), before any run of (4)(e).

Prices each item left of the ferry's components -- the rest of step zero; the corrigendum of (1); the keys tool and the one edition of (5)
with its REGISTRY block and ERRATA line; the Lean map builder in its check mode of (6)(a); the runs of (4)(e) at N = 240 (the ten count
windows at Q0, zeta_K and zeta, the sign windows at Q0) and at N = 480 (the ten count windows at Q0, zeta_K and zeta); the reading, the
FINDINGS line and the fact items of (4)(f) to (h); the gate of (6) with its one question (the wait not priced); the fact items [J1] to [J3]
of (8); the record close -- and schedules them at their lower and upper figures against the ceiling of 10 hours from the opening row, the
wait for the author's word counted inside it: the tool committed by hour 2, its controls read by hour 3, the edition written by hour 3, the
gate begun by hour 8. THE OPENING ROW is the act's first step row, relay 5923910e at 2026-12-05T14:01:53Z (the registration was committed at
b779 and is not committed again). (3)'s default in place of a question, where the lower sum exceeds the ceiling: dropped, in this order and
each printed, the runs at N = 480; then the windows above 700 of the sign list other than 1024; then the count at the windows 40 and 50.
The controls, the count through 36 at N = 240, the sign windows through 700, the edition and the gate are never dropped.

Usage: python -X utf8 -u tools/b781_price.py write   -- writes data/b781_price.txt and data/b781_price.json (LF, no BOM), each once,
                                                        refused where either stands. No other mode; nothing else written."""
import datetime as dt
import io
import json
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OPEN = dt.datetime(2026, 12, 5, 14, 1, 53)
CEIL, TOOL_BY, CTRL_BY, ED_BY, GATE_BY = 10.0, 2.0, 3.0, 3.0, 8.0
OUT_T, OUT_J = 'data/b781_price.txt', 'data/b781_price.json'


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


def own_units():
    """this act's timed units of tools/b781_ladder.py: (object, lambda^2, N, precision) -> seconds."""
    U = {}
    p = os.path.join(ROOT, 'data', 'b781_ladder_units.jsonl')
    for l in io.open(p, encoding='utf-8'):
        if l.strip():
            u = json.loads(l)
            if u['key'][0] == 'run':
                U[tuple(u['key'][1:])] = u['seconds']
    return U


NONE_LIKE = dict(act='-', rows=[], commits=[], hours=None, span='no banked rate; the seat`s estimate, printed so')
LIKE = dict(
    z=('b780`s step zero from its citation sections to its step-zero banks` commit', span('b780', 2, 5)),
    c=('b780`s halt to its corrigendum commit, the author`s answer awaited inside it', span('b780', 13, 14)),
    k=('b780`s worklist commit to its editions banks: the keys tool, 270 keys, the papers` commit', span('b780', 6, 9)),
    b=('b780`s entry to its halt: the Lean map builder run on the gated clone and its controls', span('b780', 12, 13)),
    ln=('b780`s facts bank to its ledgers bank: the ledgers tool repaired once, the papers` commit', span('b780', 16, 19)),
    g=('b780`s gate tool to its gate and sweep banks with the seat`s read', span('b780', 9, 11)),
    o=('b780`s corrigendum commit to its facts bank of [H1] to [H11]', span('b780', 14, 16)),
    cl=('b780`s close tool to its closing page, the wait on the author`s answer at the root inside it', span('b780', 23, 29)),
)
UN = own_units()
SEC = sorted(UN.items())
rows = []


def add(key, comp, what, lines, lo, hi, like, kind='flat'):
    L_ = LIKE[like][1] if like else NONE_LIKE
    rows.append(dict(key=key, component=comp, what=what, lines=lines, lo_h=lo, hi_h=hi, kind=kind, summed=True, like=L_))


# ### the runs priced from this act's own units: zeta at 5 and 9 (278 and 398 bits), Q0 at 1024 (1628 bits), each both sectors at N = 240
s_lo = min(UN.values())
s_hi = max(UN.values())
n240 = 3 * 10 - sum(1 for k in UN if k[2] == 240 and k[1] in (5, 9, 13, 22, 24, 28, 32, 36, 40, 50))
nsign = 7
add('step zero', '0', 'the rest of step zero: the act module`s citation sections and REQUIRED_BANKS, the readfirst bank, the citation check and the ferry scan, the intake, this table, the misses, events, defects and step-zero banks and their commit',
    'about seven banks', 0.30, 0.80, 'z')
add('(1)', '1', 'b780 at its weight and the corrigendum (bi) to (bn), one line each in the corrigendum bank, and the corrigenda row for b780', '6 lines ; 1 row', 0.10, 0.40, 'c')
add('(5)', '2', 'THE KEYS TOOL tools/b781_keys.py, b779`s under this act`s name, committed before its run: part 2`s 9 keys in one paper, each anchor found once or the key returned, the composition against 293,739 bytes, 57cfe0e0, the edition written beside v7_0 and read back, the papers` commit; one REGISTRY block and one ERRATA line',
    'keys 9 ; one edition ; 2 ledger entries', 0.15, 0.60, 'k', kind='edition')
add('(6)(a)', '2', 'THE LEAN MAP BUILDER in its check mode over the gated clone with v7.1 in v6.1`s place, as the controls of data/b780_halt.txt ran it, before any question; nothing written', 'one check', 0.08, 0.40, 'b')
add('(4)(e) N240', '3', 'THE RUNS AT N = 240, the ten count windows at Q0, zeta_K and zeta (%d units left), both sectors, each unit priced at this act`s own units, %d to %d s' % (n240, s_lo, s_hi),
    '%d units' % n240, round(n240 * s_lo / 3600.0, 2), round(n240 * 2 * s_hi / 3600.0, 2), None, kind='run240')
add('(4)(e) sign', '3', 'THE SIGN WINDOWS AT N = 240 at Q0: 100, 150, 200, 300, 500, 700, 900 (1024 run as C3), both sectors, priced at Q0`s 1024 unit of %d s' % UN.get(('q0', 1024, 240, 1628), s_hi),
    '%d units' % nsign, round(nsign * s_lo / 3600.0, 2), round(nsign * 2 * s_hi / 3600.0, 2), None, kind='sign')
add('(4)(e) N480', '3', 'THE RUNS AT N = 480, the ten count windows at Q0, zeta_K and zeta, both sectors: the LDL^T eight times the work of N = 240 (the size doubled), the build twice; priced at 4 to 16 times this act`s units',
    '30 units', round(30 * 4 * s_lo / 3600.0, 2), round(30 * 16 * s_hi / 3600.0, 2), None, kind='n480')
add('(4)(f)-(h)', '3', 'THE READING by the tool and by the seat`s hand from the bank, the sentence the registration gives for the outcome to FINDINGS as one dated line, the fact items of (4)(g), the three banks of (4)(h)',
    'three banks ; up to 3 ledger lines', 0.30, 0.80, None)
add('(6)', '4', 'A PLACE TO STAND v7.1 TO THE GATE: lines (a) to (e) printed whole with each item against the eleven papers inside other than v6.1, the grade words of ITEM 4`s pairs printed, one question put to the author, enter or not, the wait printed with its times',
    'one gate ; one question', 0.40, 1.50, 'g', kind='gate')
add('(6)(e)', '4', 'THE ENTRY where the author`s word is to enter: v7.1 in place of v6.1, the two generated files rebuilt whole, committed, pushed by the gated push and read back; the fact item at OPEN_TRAILS :20545 read again', 'one entry or none', 0.10, 0.50, None, kind='entry')
add('(8)', '5', 'THE FACT ITEMS [J1] to [J3] of part 3`s block [F] as OPEN_TRAILS lines', '3 ledger lines', 0.10, 0.40, 'o')
add('close', '5', 'THE RECORD CLOSE of (2): each commit read back at its remote; the scans; data/b781_closing.txt with (9)`s count, the controls and the reading printed whole, the hours by step with the waits apart, and the root`s answer',
    'one page ; the scans', 1.00, 2.00, 'cl')

NOW = dt.datetime.utcnow().replace(microsecond=0)
spent = round((NOW - OPEN).total_seconds() / 3600, 2)


def sched(field):
    h, out = spent, {}
    for r in rows:
        if r['summed']:
            out[r['key']] = round(h, 2)
            h += r[field]
    return out, round(h, 2)


def sums():
    return (round(spent + sum(r['lo_h'] for r in rows if r['summed']), 2), round(spent + sum(r['hi_h'] for r in rows if r['summed']), 2))


lo_sum, hi_sum = sums()
dropped = []
for kind in ('n480',):   # ### (3)'s default, in its order; the sign windows above 700 and the counts at 40 and 50 are units of the rows above
    if lo_sum > CEIL:
        r = next(x for x in rows if x['kind'] == kind)
        r['summed'] = False
        dropped.append(r['key'])
        lo_sum, hi_sum = sums()
if lo_sum > CEIL:
    dropped.append('the sign window 900 ; the counts at 40 and 50 (each printed NOT RUN)')
s_lo2, end_lo = sched('lo_h')
s_hi2, end_hi = sched('hi_h')


def clock(h):
    return (OPEN + dt.timedelta(hours=h)).strftime('%Y-%m-%dT%H:%M:%SZ')


late_lo = [k for k, by in (('(5)', ED_BY), ('(6)', GATE_BY)) if s_lo2.get(k, 0) > by]
late_hi = [k for k, by in (('(5)', ED_BY), ('(6)', GATE_BY)) if s_hi2.get(k, 0) > by]
J = dict(at=NOW.strftime('%Y-%m-%dT%H:%M:%SZ'), ceiling_h=CEIL, tool_by_h=TOOL_BY, controls_by_h=CTRL_BY, edition_by_h=ED_BY, gate_begin_by_h=GATE_BY,
         opening_row='2026-12-05T14:01:53Z', opening_row_reading='the act`s first step row, relay 5923910e (data/act_current.json`s commit); the registration committed at b779 and not again',
         tool_committed='relay cd04944d at 2026-12-05T14:30:05Z (step row 2), its print repaired at 4a7da01f 14:32:09Z (step row 3)',
         controls_read='C1 14:31:20Z, C2 14:32:47Z (again after the print repair), C3 14:33:31Z, each AS WANTED (data/b781_ladder_units.jsonl)',
         own_units={'%s %d N %d prec %d' % k: v for k, v in SEC}, spent_h=spent, lo_sum_h=lo_sum, hi_sum_h=hi_sum, begin_lo=s_lo2, begin_hi=s_hi2,
         end_lo_h=end_lo, end_hi_h=end_hi, late_lo=late_lo, late_hi=late_hi, dropped=dropped, waits_inside=True, margin_for_waits_lo_h=round(CEIL - lo_sum, 2),
         dispatches=[0, 0], rows=rows, clock=dict(tool_by=clock(TOOL_BY), controls_by=clock(CTRL_BY), edition_by=clock(ED_BY), gate_by=clock(GATE_BY), ceiling_ends=clock(CEIL)))
T = ['b781 -- (R391)(3): THE PRICE TABLE, FROM BANKED TIMINGS AND THIS ACT`S OWN UNITS, BEFORE ANY RUN OF (4)(e) (%s)' % J['at'], '',
     '### written by tools/b781_price.py, committed before its run, from b780`s step rows (data/b780_steps.json) its like rows name and from the',
     '### timed units of tools/b781_ladder.py`s controls (data/b781_ladder_units.jsonl); its json data/b781_price.json written by the same run.',
     '### Rows are items: the key | the component | what it is | lines | hours, each priced beside what a like row of b780 took or beside this',
     '### act`s own units. An estimate is the seat`s and printed so; a row`s upper figure is the seat`s and no cap. No figure of the navigator`s',
     '### workspace enters this table. Nothing built and no dispatch sent at this act ((14)). THE OPENING ROW the act`s first step row, relay',
     '### 5923910e at 14:01:53Z. This table is made after the tool and its controls of Component 1 (their hour marks of (3) taken first), so',
     '### that the runs are priced at this act`s own units; no run of (4)(e) has begun.', '',
     '## THE BANKED TIMINGS THE TABLE READS']
for nm, L_ in LIKE.values():
    T.append('  %s: %s, %.2f h (%s to %s)' % (nm, L_['span'], L_['hours'], L_['commits'][0], L_['commits'][1]))
T.append('  this act`s own units of tools/b781_ladder.py, both sectors each: %s' % ' ; '.join('%s lambda^2 %d N %d at %d bits %d s' % (k[0], k[1], k[2], k[3], v) for k, v in SEC))
T += ['', '## THE TABLE, IN THE SEAT`S ORDER',
      '  SPENT             %.2f h from the opening row (relay 5923910e at 14:01:53Z) to this table: step zero`s opening row, the tool committed at 14:30:05Z (hour 0.47), C1 to C3 read by 14:33:31Z (hour 0.53)' % spent]
for r in rows:
    T.append('  %-12s C%-2s %s | %s | %.2f-%.2f h ; like %s, %s h | %s' % (
        r['key'], r['component'], r['what'][:200], r['lines'], r['lo_h'], r['hi_h'], r['like']['span'],
        '-' if r['like'].get('hours') is None else '%.2f' % r['like']['hours'],
        ('begins at hour %.2f-%.2f' % (s_lo2[r['key']], s_hi2[r['key']])) if r['summed'] else 'DROPPED by (3)`s default'))
T += ['  THE SUM           spent %.2f + the table %.2f-%.2f = %.2f-%.2f h ; nothing built, no dispatch' % (
    spent, round(lo_sum - spent, 2), round(hi_sum - spent, 2), lo_sum, hi_sum), '',
      '## THE CEILING ((R391)(3)): 10 hours of the clock from the opening row, the wait for the author`s word counted inside it and a stop on a hold of the record tool set apart',
      '  the opening row 2026-12-05T14:01:53Z ; THE TOOL COMMITTED BY %s (hour 2): AT 14:30:05Z ; THE CONTROLS READ BY %s (hour 3): BY 14:33:31Z ; THE EDITION WRITTEN BY %s (hour 3) ; THE GATE BEGUN BY %s (hour 8) ; the 10 hours end at %s' % (
          clock(TOOL_BY), clock(CTRL_BY), clock(ED_BY), clock(GATE_BY), clock(CEIL)),
      '  THE LOWER SUM %.2f h against 10 h -> %s ; the upper sum %.2f h beside it, the seat`s, no cap' % (
          lo_sum, ('WITHIN, BY %.2f h' % (CEIL - lo_sum)) if lo_sum <= CEIL else 'OVER', hi_sum),
      '  AT THE LOWER FIGURES the edition begins at hour %.2f, the gate at hour %.2f and the close at hour %.2f, ending at hour %.2f ; past its hour: %s' % (
          s_lo2['(5)'], s_lo2['(6)'], s_lo2['close'], end_lo, ', '.join(late_lo) or 'NONE'),
      '  AT THE UPPER FIGURES the edition begins at hour %.2f, the gate at hour %.2f, the close at hour %.2f, ending at hour %.2f ; past its hour: %s' % (
          s_hi2['(5)'], s_hi2['(6)'], s_hi2['close'], end_hi, ', '.join(late_hi) or 'NONE'),
      '  THE RUNS GO ON BESIDE COMPONENT 2 WHERE THE MACHINE ALLOWS (the ferry`s Component 2); the table sums them in sequence, the larger figure',
      '  (3)`s DEFAULT: %s' % (('the lower sum over the ceiling -- dropped: %s, each printed NOT RUN in the reading and passed to the next act that computes by one line of the closing' % dropped)
                               if dropped else 'the lower sum within the ceiling, NOTHING DROPPED; a run of (4) outlasting its price twice over drops by the same order at that time'), '',
      '## THE WAIT, COUNTED INSIDE THE CEILING AND NOT PRICED',
      '  the author`s word on the monograph, enter or not, with its gate printed whole ((6)(d)); the author`s word where the ruling says to wait (a key',
      '  returned or the composition at another digest, (5)(d); the builder refusing a row leaves the edition out without a question of entry, (6)(a));',
      '  and the root question of (13). Each is printed with its time and counted inside the 10 hours ((3)).', '',
      '### ### **THE PRICE TABLE: SPENT %.2f h ; THE LOWER SUM %.2f h AGAINST THE CEILING 10 h, %s ; THE UPPER SUM %.2f h ; ONE EDITION ; ONE GATE ; %s ; THE TOOL AT HOUR 0.47 AND THE CONTROLS BY HOUR 0.53 ; THE EDITION BY %s ; THE GATE BEGUN BY %s ; NOTHING BUILT, NO DISPATCH ; THE WAIT INSIDE THE CEILING**' % (
          spent, lo_sum, ('WITHIN BY %.2f h' % (CEIL - lo_sum)) if lo_sum <= CEIL else 'OVER', hi_sum,
          ('DROPPED %s' % dropped) if dropped else 'NOTHING DROPPED', clock(ED_BY), clock(GATE_BY)), '']
text = '\n'.join(T)


def main(argv):
    if argv[1:] != ['write']:
        sys.exit('### usage: python -X utf8 -u tools/b781_price.py write')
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
