# -*- coding: utf-8 -*-
"""b791 -- THE CEILING READ BEFORE THE LOCK, (R401)(3)(a)-(c): 8 hours of the clock from the opening row, the waits for the author's words
counted inside it; the hour the Lean close must begin (the price table's, 2026-12-09T22:53:06Z). Reads the price table (data/b791_price.txt
and .json), the step rows (data/b791_steps.json) and the answers bank where it stands; writes data/b791_ceiling.txt alone, with --bank,
its controls first and the bank written whatever it reads. b785's form (tools/b785_ceiling.py), cut to b791's four parts of (4) and the
ledger line of (7), written by the Write tool and committed before any run (b791, Component 4, 2026-12-09).

  python -X utf8 -u tools/b791_ceiling.py [--bank]
"""
import calendar
import io
import json
import os
import re
import sys
import time

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

ACT = 'b791'
D = os.path.join(ROOT, 'data')
BANK = os.path.join(D, 'b791_ceiling.txt')
NL = '\n'
CEILING_H = 8
BAR_ISO = '2026-12-09T22:53:06Z'
# ### each part: its words, the first commit of its tool (begun) and its bank's or kernel's commit (done), as the step rows hold them
PARTS = (('(4)(a)', 'THE CENSUS', '748ed67b', '40e9e802'),
         ('(4)(b)', 'THE THREE DESIGN POINTS', '28a3bd06', '2b31f642'),
         ('(4)(c)', 'THE STATEMENT', '5dffdb73', 'a0202fa4'),
         ('(4)(d)', 'THE PLAN AND ITS PRICE', 'f2278597', '8c3c8a16'),
         ('(7)', 'THE LEDGER LINE [O]', '20e4284e', '6d765113'))
FOOT_HEAD = '### ### **THE CEILING READ BEFORE THE LOCK ((R401)(3), read-only, '


def rd(rel):
    p = os.path.join(ROOT, *rel.split('/'))
    if not os.path.exists(p):
        return ''
    with io.open(p, encoding='utf-8') as fh:
        return fh.read().replace('\r', '')


def epoch(s):
    return calendar.timegm(time.strptime(s[:19], '%Y-%m-%dT%H:%M:%S')) if s else None


def iso(t):
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t))


def hms(t):
    return time.strftime('%H:%M:%SZ', time.gmtime(t))


def step_of(rows, sha):
    for i, r in enumerate(rows, 1):
        c = str(r.get('commit') or '')
        if sha and c and c.startswith(sha):
            return i, r.get('at')
    return None, None


def waits(answers):
    out = []
    for b in re.split(r'(?m)^(?=### CALL )', answers):
        a = re.search(r'^### CALL [^\n]*?, (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)', b)
        r = re.search(r'(?m)^RESULT \(transcript line \d+, (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)', b)
        if a and r:
            out.append((a.group(1) + 'Z', r.group(1) + 'Z', round((epoch(r.group(1)) - epoch(a.group(1))) / 3600.0, 2)))
    return out


def read(now=None, steps=None, price=None):
    steps = steps if steps is not None else (json.loads(rd('data/b791_steps.json')).get('rows') or [])
    price = price if price is not None else json.loads(rd('data/b791_price.json'))
    now = now if now is not None else time.time()
    op = epoch(steps[0]['at']) if steps else None
    pt = rd('data/b791_price.txt')
    fm = re.search(r'THE HOUR THE LEAN CLOSE MUST BEGIN for the act to end inside 8 hours: hour ([\d.]+), (\S+)', pt)
    parts = []
    for key, words, first, done in PARTS:
        bs, ba = step_of(steps, first)
        ds, da = step_of(steps, done)
        parts.append((key, words, first, bs, ba, done, ds, da))
    cl = price.get('close_lean') or []
    return dict(op=op, now=now, bar=epoch(fm.group(2)) if fm else None, bar_iso=fm.group(2) if fm else None,
                bar_h=float(fm.group(1)) if fm else None, close=(float(cl[0]), float(cl[1])) if len(cl) > 1 else None,
                parts=parts, steps=len(steps), price_bar_ok=bool(fm) and fm.group(2) == BAR_ISO, ceiling_h=price.get('ceiling_h'),
                opening=price.get('opening_at'))


def verdict(r):
    spent = round((r['now'] - r['op']) / 3600.0, 2)
    done = [p[0] for p in r['parts'] if p[6]]
    past = [p[0] for p in r['parts'] if p[4] and r['bar'] and epoch(p[4]) > r['bar']]
    lo, hi = round(spent + r['close'][0], 2), round(spent + r['close'][1], 2)
    if hi <= CEILING_H:
        cw = 'WITHIN THE CEILING'
    elif lo >= CEILING_H:
        cw = 'PAST THE %d HOURS BY %s-%s h, PRINTED' % (CEILING_H, round(lo - CEILING_H, 2), round(hi - CEILING_H, 2))
    else:
        cw = 'WITHIN THE CEILING AT ITS LOWER FIGURE BY %s h, PAST THE %d HOURS AT ITS UPPER BY %s h, PRINTED' % (
            round(CEILING_H - lo, 2), CEILING_H, round(hi - CEILING_H, 2))
    return dict(spent=spent, done=done, past=past, lo=lo, hi=hi, cw=cw, left=round(CEILING_H - spent, 2),
                lock_by=bool(r['bar']) and r['now'] <= r['bar'])


def controls():
    base = read()
    v = verdict(base)
    out = [('the opening row the step bank`s first, relay 3837a53c at 18:22:30Z, the price json`s own', base['op'] == epoch('2026-12-09T18:22:30Z') and base['opening'] == '2026-12-09T18:22:30Z'),
           ('the price table`s hour the Lean close must begin, 4.51 h at 2026-12-09T22:53:06Z', base['price_bar_ok'] and base['bar_h'] == 4.51),
           ('the price json`s ceiling 8 hours and the Lean close 3.49 h at its lower figure', base['ceiling_h'] == 8.0 and bool(base['close']) and base['close'][0] == 3.49),
           ('each part`s first tool commit and its done commit found among the step rows', all(p[3] and p[6] for p in base['parts']))]
    late = dict(base, parts=[(p[:4] + (iso(base['bar'] + 60),) + p[5:]) if p[0] == '(4)(d)' else p for p in base['parts']])
    out.append(('PLANTED: (4)(d) begun a minute past the hour read past it', verdict(late)['past'] == ['(4)(d)']))
    nd = dict(base, parts=[(p[:6] + (None, None)) if p[0] == '(4)(c)' else p for p in base['parts']])
    out.append(('PLANTED: (4)(c) with no done commit read not done', '(4)(c)' not in verdict(nd)['done']))
    pl = dict(base, now=base['op'] + 7.5 * 3600)
    out.append(('PLANTED: a read at 7.5 hours reads the close past the ceiling at both figures', verdict(pl)['cw'].startswith('PAST THE 8 HOURS')))
    pe = dict(base, now=base['op'] + 1.0 * 3600, close=(1.0, 2.0))
    out.append(('PLANTED: a read at 1 hour with a close of 1.0-2.0 h reads within the ceiling at both figures', verdict(pe)['cw'] == 'WITHIN THE CEILING'))
    pb = dict(base, now=base['bar'] + 1)
    out.append(('PLANTED: a read a second past the hour reads the lock PAST it', not verdict(pb)['lock_by']))
    out.append(('the reading`s own figures sum: spent plus left the ceiling', round(v['spent'] + v['left'], 2) == CEILING_H))
    return out


def main(argv):
    bank = '--bank' in argv
    r = read()
    v = verdict(r)
    ctl = controls()
    ans = waits(rd('data/b791_author_answers.txt'))
    wsum = round(sum(h for _a, _b, h in ans), 2)
    L = ['%s -- THE CEILING READ BEFORE THE LOCK ((R401)(3)(a)-(c)), read-only at %s by tools/b791_ceiling.py; the opening row %s' % (ACT, iso(r['now']), iso(r['op'])),
         '### the ceiling: 8 hours of the clock from the opening row, the waits for the author`s words counted inside it ((R401)(3)(a));',
         '### the hour the Lean close must begin, the price table`s (data/b791_price.txt :20).', '', '## THE CONTROLS']
    L += ['  %-120s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    L += ['', '## THE PARTS, EACH WITH ITS FIRST COMMIT AND ITS DONE COMMIT BY THEIR STEP ROWS']
    for key, words, first, bs, ba, done, ds, da in r['parts']:
        L.append('  %s %s ; begun %s (step %s, %s) ; done %s (step %s, %s)' % (key, words, first, bs, ba, done, ds, da))
    L += ['', '## THE HOURS',
          '  spent %s h from the opening row at this read ; the hour the Lean close must begin %s (%s h) ; the lock %s it' % (
              v['spent'], r['bar_iso'], r['bar_h'], 'before' if v['lock_by'] else 'PAST'),
          '  the Lean close priced %s-%s h from the lock (b785`s lock-to-closing route and its whole Component 5, the price table :19)' % r['close'],
          '  the waits for the author`s answers inside the ceiling: %s' % ('; '.join('%s to %s, %s h' % w for w in ans) or 'none yet'),
          '  a stop of the host inside the ceiling: none read']
    foot = ('%s%s): SPENT %s h FROM THE OPENING ROW ; PARTS %d OF %d DONE, %s ; THE LOCK %s THE HOUR %s ; WAITS %s h INSIDE THE CEILING ; '
            'LEFT %s h OF %d ; THE CLOSE AT %s-%s h FROM THE OPENING ROW, %s ; CONTROLS %d OF %d AS WANTED.**' % (
                FOOT_HEAD, hms(r['now']), v['spent'], len(v['done']), len(PARTS),
                'NONE BEGUN PAST THE HOUR' if not v['past'] else 'BEGUN PAST THE HOUR %s' % ', '.join(v['past']), 'BEFORE' if v['lock_by'] else 'PAST',
                hms(r['bar']) if r['bar'] else 'NOT READ', wsum, v['left'], CEILING_H, v['lo'], v['hi'], v['cw'], sum(1 for _w, o in ctl if o), len(ctl)))
    L += ['', foot]
    text = NL.join(L) + NL
    print(text)
    if bank:
        with io.open(BANK + '.part', 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(text)
        os.replace(BANK + '.part', BANK)
        print('written: data/b791_ceiling.txt')
    return 0 if all(o for _w, o in ctl) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
