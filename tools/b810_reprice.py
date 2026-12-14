# -*- coding: utf-8 -*-
"""tools/b810_reprice.py -- b810, (R420)(3)(a), (c): THE PRICE TABLE SET AGAIN ON THE TRIAL'S READ, APPENDED TO THE TABLE AS PUSHED.

(3)(a): "The seat's table governs where it differs, to 6 hours and no further, and no miss is entered for the difference." The step-zero
table (data/b810_price.txt, tools/b810_price.py, its json data/b810_price.json) priced a run from source that completes at the seat's
0.70 h and said it would be set again on the trial's read (data/b810_stepzero.txt; misses (1)). This tool reads that json, the first
trial's read (its build's times, data/b810_source_build.txt as pushed) and the second dispatch's row (data/b810_dispatch_rows.json), and
appends one section to the table: a run from source of the second route priced from the record's completed builds from source (b767's
113.1 and 116.8 min, b768's 125.4 min of build, read at step zero, misses (1)) with the seat's price of its 133 invocations of lake
beside them, printed so; the ceiling taken; the hour the close must begin; the hour by which the control is begun; the runs that fit.
Nothing in the table above is rewritten: the working table must equal its pushed form, and the section is written once. Writes
data/b810_reprice.json whole, once (mode x); `dry` writes nothing.

  python -X utf8 -u tools/b810_reprice.py dry|write
"""
import datetime as DT
import io
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
NL = '\n'
TABLE = 'data/b810_price.txt'
CEIL_MAX = 6.0
BUILD_MIN = (113.1, 116.8, 125.4)   # ### the record's completed builds from source, minutes of build (misses (1), read at step zero)
SETUP_H = 0.20     # ### the seat's figure for a run's steps outside the build (checkout, toolchain, Mathlib's cache, the prints after), printed so
LAKE_STARTS = 133  # ### the second route's chunks (data/b810_source_build.txt, its route), each an invocation of lake
LAKE_START_S = 12  # ### the seat's figure for one invocation's own start over a built workspace, printed so
GROWTH = 1.10      # ### the seat's factor for a kernel of 542 modules against 442 at 89fd5b54, on the slowest build of the three, printed so
READ_H = 0.10      # ### the seat's figure for a run's download and read, from its return to its read row committed
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')


def t(s):
    return DT.datetime.strptime(s[:19], '%Y-%m-%dT%H:%M:%S')


def main():
    a = sys.argv[1:]
    if a not in (['dry'], ['write']):
        sys.exit(__doc__)
    P = json.load(io.open(os.path.join(D, 'b810_price.json'), encoding='utf-8'))
    rows = json.load(io.open(os.path.join(D, 'b810_dispatch_rows.json'), encoding='utf-8'))
    rows = rows['rows'] if isinstance(rows, dict) else rows
    d2 = [r for r in rows if r.get('kind') == 'dispatch' and r.get('n') == 2]
    assert len(d2) == 1 and d2[0]['item'] == 'source' and d2[0]['restore'] == 'off', d2
    r1 = [r for r in rows if r.get('kind') == 'read' and r.get('n') == 1]
    assert len(r1) == 1, r1
    T0 = t(P['opening_at'])
    sent2 = t(d2[0]['at'])
    now = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None)
    h = lambda x: round((x - T0).total_seconds() / 3600.0, 2)
    clock = lambda hh: (T0 + DT.timedelta(hours=hh)).isoformat() + 'Z'
    build_h = round(max(BUILD_MIN) * GROWTH / 60.0, 2)
    starts_h = round(LAKE_STARTS * LAKE_START_S / 3600.0, 2)
    RUN2 = round(SETUP_H + build_h + starts_h, 2)
    ret2 = round(h(sent2) + RUN2, 2)
    read2 = round(ret2 + READ_H, 2)
    CONTROL, CMP, CLOSE = P['control_h'], P['cmp_merge_h'], P['close_h']
    end = round(read2 + CONTROL + READ_H + CMP + CLOSE, 2)
    CEIL_TAKEN = P['ceiling_h'] if end <= P['ceiling_h'] else min(max(end, P['ceiling_h']), CEIL_MAX)
    BEGIN_CLOSE = round(CEIL_TAKEN - CLOSE, 2)
    third_read = round(read2 + RUN2 + READ_H, 2)
    L = ['', '## SET AGAIN ON THE TRIAL`S READ ((R420)(3)(a): THE SEAT`S TABLE GOVERNS TO 6 HOURS), APPENDED (%sZ) by tools/b810_reprice.py;' % now.isoformat(),
         '## the table above stands as pushed; its json data/b810_price.json stands, this section`s data/b810_reprice.json beside it.',
         '  THE FIRST TRIAL: dispatch 1, run %s, read STOPPED UNDER THE HOLD at the cap (relay data/b810_source_build.txt, its second section).' % r1[0].get('run'),
         '  A RUN FROM SOURCE BY THE SECOND ROUTE, from its send to its return: the steps outside the build %.2f h (the seat`s) + the build %.2f h'
         % (SETUP_H, build_h),
         '    (the slowest completed build of the record, %.1f min, by the seat`s %.2f for the kernel`s growth) + %d invocations of lake at the'
         % (max(BUILD_MIN), GROWTH, LAKE_STARTS),
         '    seat`s %d s each, %.2f h = %.2f h, printed so; the record`s completed builds %s min; the step-zero figure 0.70 h set aside.'
         % (LAKE_START_S, starts_h, RUN2, ', '.join('%.1f' % x for x in BUILD_MIN)),
         '  DISPATCH 2 sent at %sZ (hour %.2f): its return by the seat`s figure at hour %.2f, %s; its read at hour %.2f, %s.'
         % (d2[0]['at'][11:19], h(sent2), ret2, clock(ret2), read2, clock(read2)),
         '  THEN THE CONTROL %.2f h with its read %.2f h, THE COMPARISON AND THE MERGE %.2f h, THE CLOSE %.2f h (the table above): the act ends at hour %.2f'
         % (CONTROL, READ_H, CMP, CLOSE, end),
         '    against 5 h -> %s.' % ('WITHIN' if end <= P['ceiling_h'] else 'OVER BY %.2f h: THE SEAT`S TABLE GOVERNS TO 6 HOURS ((3)(a)), NO MISS ENTERED FOR THE DIFFERENCE' % (end - P['ceiling_h'])),
         '  THE CEILING TAKEN: %.2f h, ending at %s with no pause and no wait.' % (CEIL_TAKEN, clock(CEIL_TAKEN)),
         '  THE HOUR OF (3)(b), THE HOUR THE CLOSE MUST BEGIN: hour %.2f, %s. AT THAT HOUR no further run is sent ((3)(c)); THE CONTROL WITH THE'
         % (BEGIN_CLOSE, clock(BEGIN_CLOSE)),
         '    RESTORE ON IS BEGUN BY IT (tools/b810_controls.py reads this hour from data/b810_reprice.json).',
         '  A THIRD RUN FROM SOURCE, sent after dispatch 2`s read, would return at hour %.2f by the same figure: %s.'
         % (third_read, 'NOT INSIDE THE CEILING TAKEN; sent only where (3)(c) allows it and read when it returns, with nothing merged on it past the close`s hour'
            if third_read > BEGIN_CLOSE else 'inside the ceiling taken'),
         '', '### ### **THE TABLE SET AGAIN: A RUN FROM SOURCE %.2f h ; DISPATCH 2 READ BY HOUR %.2f ; THE CEILING %.2f h (%s) ; THE CLOSE BEGUN BY HOUR %.2f, %s ; THE CONTROL BEGUN BY THE SAME HOUR**'
         % (RUN2, read2, CEIL_TAKEN, clock(CEIL_TAKEN)[11:19], BEGIN_CLOSE, clock(BEGIN_CLOSE)[11:19])]
    J = dict(at=now.isoformat() + 'Z', run_src2_h=RUN2, setup_h=SETUP_H, build_h=build_h, lake_starts=LAKE_STARTS, lake_start_s=LAKE_START_S,
             growth=GROWTH, read_h=READ_H, dispatch2_at=d2[0]['at'], dispatch2_return_h=ret2, dispatch2_read_h=read2, end_h=end,
             ceiling_taken_h=CEIL_TAKEN, ceiling_end_at=clock(CEIL_TAKEN), begin_close_h=BEGIN_CLOSE, begin_close_at=clock(BEGIN_CLOSE),
             control_by_at=clock(BEGIN_CLOSE), third_read_h=third_read)
    p = os.path.join(ROOT, *TABLE.split('/'))
    old = io.open(p, encoding='utf-8').read().replace('\r', '')
    pushed = subprocess.run(['git', '-C', ROOT, 'show', 'origin/main:' + TABLE], capture_output=True).stdout.decode('utf-8').replace('\r', '')
    if old != pushed:
        sys.exit('### THE WORKING TABLE IS NOT ITS PUSHED FORM -- NOTHING WRITTEN')
    if 'SET AGAIN ON THE TRIAL' in old:
        sys.exit('### THE TABLE IS SET AGAIN ALREADY -- NOTHING WRITTEN')
    body = NL.join(L)
    assert '\r' not in body
    print(body)
    if a == ['write']:
        with io.open(os.path.join(D, 'b810_reprice.json'), 'x', encoding='utf-8', newline='\n') as f:
            f.write(json.dumps(J, indent=1) + NL)
        with io.open(p + '.part', 'w', encoding='utf-8', newline='') as f:
            f.write(old.rstrip(NL) + NL + body + NL)
        os.replace(p + '.part', p)
        print('WROTE', TABLE, 'appended, and data/b810_reprice.json')
    else:
        print('DRY, NOTHING WRITTEN')


if __name__ == '__main__':
    main()
