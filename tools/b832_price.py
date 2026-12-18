# -*- coding: utf-8 -*-
"""tools/b832_price.py -- (R442)(3)(a), (b): THE PRICE TABLE OF b832, the close priced before the ceiling is taken, from b825's and b831's
step rows (data/b825_steps.json, data/b831_steps.json) and b825's run from source (data/b825_closing.txt :23, build 148.8 min, run 152.2
min); the table prints the hour at which the close must begin and the hour by which the run must have returned for the tag to be cut at
this act. THE CEILING: 5 hours of the clock from the opening row, the root's wait apart; the seat's table governs where it differs, to 7
hours and no further ((3)(a)). Written at b832 (its own: the act's run already sent at hour 0.44, the price set after the send and said so
in the table's foot; scratch none). Each figure read from its bank at the run; nothing typed but the bank names, the row commits and the
two roots' waits as the closing pages give them (b825 :5, hour 9.68 of the clock and 5.67 apart; b831 :5, 4.14 and 3.61).

  python -X utf8 -u tools/b832_price.py dry      prints the table
  python -X utf8 -u tools/b832_price.py write    writes data/b832_price.txt and data/b832_price.json
"""
import datetime as DT
import io
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
NL = '\n'
CEIL = 5.0
CEIL_MAX = 7.0
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')


def rows(act):
    return json.load(io.open(os.path.join(D, '%s_steps.json' % act), encoding='utf-8'))['rows']


def at(act, c):
    k = [r for r in rows(act) if r['commit'].startswith(c)]
    if len(k) != 1:
        sys.exit('### %s row %s found %d times -- NOTHING WRITTEN' % (act, c, len(k)))
    return DT.datetime.strptime(k[0]['at'], '%Y-%m-%dT%H:%M:%SZ')


def h(a, b):
    return round((b - a).total_seconds() / 3600.0, 2)


def page(act):
    L = io.open(os.path.join(D, '%s_closing.txt' % act), encoding='utf-8').read().split(NL)
    m = re.match(r'^### this page at \S+, hour ([\d.]+) of the clock, ([\d.]+) with the root`s wait set apart\.', L[4])
    if not m:
        sys.exit('### %s closing :5 not as read -- NOTHING WRITTEN' % act)
    return float(m.group(1)), float(m.group(2))


try:
    OPEN = at('b832', '18ceb31b')
    SENT = DT.datetime.strptime([r for r in json.load(io.open(os.path.join(D, 'b832_dispatch_rows.json'), encoding='utf-8'))
                                 if r.get('kind') == 'dispatch' and r.get('n') == 1][0]['at'], '%Y-%m-%dT%H:%M:%SZ')
    c825 = io.open(os.path.join(D, 'b825_closing.txt'), encoding='utf-8').read().split(NL)[22]
    m = re.search(r'build ([\d.]+) min, run ([\d.]+) min', c825)
    BUILD825, RUN825 = float(m.group(1)), float(m.group(2))
    W825 = round(page('b825')[0] - page('b825')[1], 2)
    W831 = round(page('b831')[0] - page('b831')[1], 2)
    # ### b825: the run read (db3ba545) to the tag (31df16f8): the prints by name, the comparison, the tag ; the tag to its closing page (8c3b5048), its root's wait apart
    P825 = h(at('b825', 'db3ba545'), at('b825', '31df16f8'))
    C825 = round(h(at('b825', '31df16f8'), at('b825', '8c3b5048')) - W825, 2)
    # ### b831: its last component row (11600fb7) to its closing page (5bc2e5fa), its root's wait apart; the closing page to its act root (b522209b)
    C831 = round(h(at('b831', '11600fb7'), at('b831', '5bc2e5fa')) - W831, 2)
    R831 = h(at('b831', '5bc2e5fa'), at('b831', 'b522209b'))
    CLOSE = max(C825, C831)
    TAIL = R831
    SENT_H = h(OPEN, SENT)
    RUN_H = round(RUN825 / 60.0, 2)
    RUN_HI = round((180.0 + (RUN825 - BUILD825)) / 60.0, 2)   # ### (N4): the build 140 to 180 minutes; the run's overhead b825's
    SUM = round(SENT_H + RUN_H + P825 + CLOSE + TAIL, 2)
    SUM_HI = round(SENT_H + RUN_HI + P825 + CLOSE + TAIL, 2)
    CEIL_TAKEN = CEIL if SUM_HI <= CEIL else min(SUM_HI, CEIL_MAX)
    CLOSE_BEGIN = round(CEIL_TAKEN - CLOSE - TAIL, 2)
    RETURN_BY = round(CLOSE_BEGIN - P825, 2)

    def hour(x):
        return (OPEN + DT.timedelta(hours=x)).strftime('%Y-%m-%dT%H:%M:%SZ')

    L = ['b832 -- (R442)(3)(a), (b): THE PRICE TABLE (tools/b832_price.py, written %s)' % DT.datetime.now(DT.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), '',
         '### The opening row relay 18ceb31b at %s ; the ceiling %.2f h of the clock, the root`s wait apart ; the seat`s table governs to %.2f h.' % (OPEN.strftime('%Y-%m-%dT%H:%M:%SZ'), CEIL, CEIL_MAX), '',
         '## THE ROWS',
         '  the run from source sent (dispatch 1, data/b832_dispatch_rows.json)              %.2f h (hour %.2f, %s)' % (SENT_H, SENT_H, SENT.strftime('%H:%M:%SZ')),
         '  the run, b825`s run from source (data/b825_closing.txt :23, run %.1f min)          %.2f h ; at (N4)`s 180 min of build %.2f h' % (RUN825, RUN_H, RUN_HI),
         '  the prints, the comparison and the tag, b825`s rows db3ba545 to 31df16f8            %.2f h' % P825,
         '  the close, the larger of b825`s 31df16f8 to 8c3b5048 less its root`s wait %.2f (%.2f) and b831`s 11600fb7 to 5bc2e5fa less its wait %.2f (%.2f)   %.2f h' % (W825, C825, W831, C831, CLOSE),
         '  the act root after the page, b831`s rows 5bc2e5fa to b522209b                       %.2f h' % TAIL,
         '  THE SUM %.2f h ; at (N4)`s upper build %.2f h ; THE CEILING TAKEN %.2f h (%s)' % (SUM, SUM_HI, CEIL_TAKEN, 'THE RULING`S' if CEIL_TAKEN == CEIL else 'THE SEAT`S TABLE'), '',
         '## THE HOURS',
         '  the run begun by hour 1, %s ((3)(c)) ; sent at hour %.2f, %s' % (hour(1.0), SENT_H, SENT.strftime('%Y-%m-%dT%H:%M:%SZ')),
         '  the run looked for at hour %.2f, %s ; at (N4)`s upper build at hour %.2f, %s' % (SENT_H + RUN_H, hour(SENT_H + RUN_H), SENT_H + RUN_HI, hour(SENT_H + RUN_HI)),
         '  THE HOUR BY WHICH THE RUN MUST HAVE RETURNED FOR THE TAG AT THIS ACT: hour %.2f, %s' % (RETURN_BY, hour(RETURN_BY)),
         '  THE HOUR AT WHICH THE CLOSE MUST BEGIN: hour %.2f, %s' % (CLOSE_BEGIN, hour(CLOSE_BEGIN)),
         '  the ceiling: hour %.2f, %s, the root`s wait apart' % (CEIL_TAKEN, hour(CEIL_TAKEN)), '',
         '### ### **THE PRICE: SUM %.2f H, %.2f AT THE UPPER BUILD ; CEILING %.2f H ; THE RUN RETURNED BY %s ; THE CLOSE BEGUN BY %s ; THE CAP 1 ; PRICED AFTER THE SEND OF HOUR %.2f, NOT BEFORE IT.**' % (
             SUM, SUM_HI, CEIL_TAKEN, hour(RETURN_BY), hour(CLOSE_BEGIN), SENT_H)]
    t = NL.join(L) + NL
    print(t)
    J = dict(opening=OPEN.strftime('%Y-%m-%dT%H:%M:%SZ'), ceiling_h=CEIL, ceiling_taken_h=CEIL_TAKEN, sent_h=SENT_H, run_h=RUN_H, run_hi_h=RUN_HI,
             prints_h=P825, close_h=CLOSE, tail_h=TAIL, sum_h=SUM, sum_hi_h=SUM_HI, return_by=hour(RETURN_BY), close_begin=hour(CLOSE_BEGIN),
             ceiling_at=hour(CEIL_TAKEN), waits=dict(b825=W825, b831=W831))
    if sys.argv[1:] == ['write']:
        for p, s in (('b832_price.txt', t), ('b832_price.json', json.dumps(J, indent=1) + NL)):
            with io.open(os.path.join(D, p), 'x', encoding='utf-8', newline='\n') as f:
                f.write(s)
        print('WRITTEN data/b832_price.txt and data/b832_price.json')
    elif sys.argv[1:] != ['dry']:
        sys.exit(__doc__)
except SystemExit:
    raise
except Exception as e:
    print('FAILED:', type(e).__name__, str(e)[:200])
