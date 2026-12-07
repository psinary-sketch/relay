# -*- coding: utf-8 -*-
"""b785 -- THE CEILING READ BEFORE THE LOCK, (R395)(3)(b)-(d): 16 hours from the opening row, the waits for the author's words counted
inside it and a stop of the host set apart with its two times; the hour the close must begin (the price table's, 2026-12-08T02:51:23Z), by
which the last part is begun. Reads the price table (data/b785_price.txt and .json), the step rows (data/b785_steps.json), the third cut
(data/b785_third_cut.txt), the worklist's KERNEL_COMMITS, the answers bank, the events bank and the preseal bank; writes
data/b785_ceiling.txt alone, with --bank, its controls first and the bank written whatever it reads. b783's form (tools/b783_ceiling.py),
cut to b785's six parts and one close, written by the Write tool and committed before any run (b785, Component 5, 2026-12-07).

  python -X utf8 -u tools/b785_ceiling.py [--bank]
"""
import calendar
import io
import json
import os
import re
import subprocess
import sys
import time

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path[:0] = [HERE]
import b785_worklist as K   # noqa: E402
from standing import hostmask as HMK   # noqa: E402

ACT = 'b785'
D = os.path.join(ROOT, 'data')
BANK = os.path.join(D, 'b785_ceiling.txt')
NL = '\n'
CEILING_H = 16
PARTS = 'abcdef'
# ### each part of (4) and the kernel commits of the worklist that built it, in the order built; (4)(f)(ii), the converse, begun last
PART_KEYS = dict(a=('theoremA1', 'theoremA2', 'theoremA3', 'theoremA4', 'theoremA5'), b=('barrier',), c=('drops1', 'drops2', 'dropsK4'),
                 d=('fixedpoint',), e=('field23a', 'field23b'), f=('field23b', 'multconv'))
LAST_KEY = 'multconv'
FOOT_HEAD = '### ### **THE CEILING READ BEFORE THE LOCK ((R395)(3), read-only, '


def rd(rel):
    with io.open(os.path.join(ROOT, *rel.split('/')), encoding='utf-8') as fh:
        return fh.read().replace('\r', '')


def epoch(iso):
    return calendar.timegm(time.strptime(iso[:19], '%Y-%m-%dT%H:%M:%S')) if iso else None


def iso(t):
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t))


def hms(t):
    return time.strftime('%H:%M:%SZ', time.gmtime(t))


def cut_lines(text):
    out = {}
    for l in text.split(NL):
        m = re.match(r'^  \(4\)\(([a-h])\) ([^:]+): ([A-Z][^.]*?)\.(?= |$)', l)
        if m:
            out[m.group(1)] = (m.group(2), m.group(3))
    return out


def step_of(rows, sha):
    """the step row (number, time) whose commit begins with the sha, or (None, None)."""
    for i, r in enumerate(rows, 1):
        c = str(r.get('commit') or '')
        if sha and c and (c.startswith(sha) or sha.startswith(c)):
            return i, r.get('at')
    return None, None


def waits(answers):
    """the waits for the author's answers, from the answers bank's CALL and RESULT lines: [(asked, answered, hours)]."""
    out = []
    for b in re.split(r'(?m)^(?=### CALL )', answers):
        a = re.search(r'^### CALL [^\n]*?, (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)', b)
        r = re.search(r'(?m)^RESULT \(transcript line \d+, (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)', b)
        if a and r:
            out.append((a.group(1) + 'Z', r.group(1) + 'Z', round((epoch(r.group(1)) - epoch(a.group(1))) / 3600.0, 2)))
    return out


def flag_stop(ev, pre):
    """the stop at the restart flag: from the commit boundary events (56) names to the bank head of the author's word to go on (the
    preseal bank's third head, at or after the word); (start, end, hours) or None."""
    m = re.search(r'\(56\) THE SEAT\'S \[[^\]]*\]: THE STOP AT THE BOUNDARY\. The relay\'s banks committed at [0-9a-f]{8} \((\d\d:\d\d:\d\d)Z', ev or '')
    heads = re.findall(r'(?m)^## APPENDED BY tools/standing/append\.py AT (\S+) FROM ', pre or '')
    if not m or len(heads) < 3:
        return None
    s = epoch(heads[2][:10] + 'T' + m.group(1))
    e = epoch(heads[2])
    return (s, e, round((e - s) / 3600.0, 2)) if s and e and e > s else None


def read(now=None, steps=None, cut=None, price=None, kc=None):
    """the reading: every figure and the controls' inputs; arguments planted by the controls, the banks read otherwise."""
    steps = steps if steps is not None else (json.loads(rd('data/b785_steps.json')).get('rows') or [])
    cut = cut if cut is not None else cut_lines(rd('data/b785_third_cut.txt'))
    price = price if price is not None else json.loads(rd('data/b785_price.json'))
    kc = kc if kc is not None else dict((k, c) for k, _kn, c, _b in K.KERNEL_COMMITS)
    now = now if now is not None else time.time()
    op = epoch(steps[0]['at']) if steps else None
    bar_iso = '2026-12-08T02:51:23Z'
    pt = rd('data/b785_price.txt')
    fm = re.search(r'THE CLOSE ([\d.]+)-([\d.]+) h, BEGUN BY HOUR ([\d.]+) \((\S+)\)', pt)
    bar = epoch(fm.group(4)) if fm else None
    parts = []
    for p in PARTS:
        disp = (cut.get(p) or ('', 'NOT IN THE BANK'))[1]
        rows = [(key, (kc.get(key) or '')[:8]) + step_of(steps, kc.get(key, '')) for key in PART_KEYS[p]]
        begun = min((epoch(r[3]) for r in rows if r[3]), default=None)
        parts.append((p, disp, rows, begun))
    ls, lat = step_of(steps, kc.get(LAST_KEY, ''))
    c5 = next(((i, r.get('at')) for i, r in enumerate(steps, 1) if r.get('phase') == 'component 5'), (None, None))
    return dict(op=op, now=now, bar=bar, bar_iso=fm.group(4) if fm else None, bar_h=float(fm.group(3)) if fm else None,
                close=(float(fm.group(1)), float(fm.group(2))) if fm else None, parts=parts, last=(ls, lat), c5=c5, steps=len(steps),
                price_bar_ok=bool(fm) and fm.group(4) == bar_iso, ceiling_h=price.get('ceiling_h'))


def verdict(r):
    spent = round((r['now'] - r['op']) / 3600.0, 2)
    done = [p for p, d, _rows, _b in r['parts'] if d.startswith('COMPILED')]
    past = [p for p, _d, _rows, b in r['parts'] if b and r['bar'] and b > r['bar']]
    last_h = round((epoch(r['last'][1]) - r['op']) / 3600.0, 2) if r['last'][1] else None
    lo, hi = round(spent + r['close'][0], 2), round(spent + r['close'][1], 2)
    if hi <= CEILING_H:
        cw = 'WITHIN THE CEILING'
    elif lo >= CEILING_H:
        cw = 'PAST THE %d HOURS BY %s-%s h, PRINTED' % (CEILING_H, round(lo - CEILING_H, 2), round(hi - CEILING_H, 2))
    else:
        cw = 'WITHIN THE CEILING AT ITS LOWER FIGURE BY %s h, PAST THE %d HOURS AT ITS UPPER BY %s h, PRINTED' % (round(CEILING_H - lo, 2), CEILING_H, round(hi - CEILING_H, 2))
    return dict(spent=spent, done=done, past=past, last_h=last_h, lo=lo, hi=hi, cw=cw, left=round(CEILING_H - spent, 2),
                lock_by=bool(r['bar']) and r['now'] <= r['bar'])


def controls():
    """planted cases, each read by the same verdict: (words, as wanted)."""
    base = read()
    out = []
    v = verdict(base)
    out.append(('the opening row the step bank`s first, relay 822c607d at 15:51:59Z', base['op'] == epoch('2026-12-07T15:51:59Z')))
    out.append(('the price table`s hour the close must begin, 10.99 h at 2026-12-08T02:51:23Z', base['price_bar_ok'] and base['bar_h'] == 10.99))
    out.append(('the price json`s ceiling 16 hours, no amended ceiling', base['ceiling_h'] == 16.0))
    out.append(('each part of (4)(a) to (4)(f) a disposition in the third cut', all(d != 'NOT IN THE BANK' for _p, d, _r, _b in base['parts'])))
    out.append(('each part`s kernel commits found among the step rows', all(r[2] for _p, _d, rows, _b in base['parts'] for r in rows)))
    out.append(('the last part begun, (4)(f)(ii) at the converse`s commit, a step row', bool(base['last'][0])))
    out.append(('the close begun at the first Component 5 row', bool(base['c5'][0])))
    late = dict(base, parts=[(p, d, rows, (base['bar'] + 60) if p == 'f' else b) for p, d, rows, b in base['parts']])
    out.append(('PLANTED: (4)(f) begun a minute past the hour read past it', verdict(late)['past'] == ['f']))
    nb = dict(base, parts=[(p, ('NOT BEGUN' if p == 'e' else d), rows, b) for p, d, rows, b in base['parts']])
    out.append(('PLANTED: (4)(e) not begun read not done', 'e' not in verdict(nb)['done']))
    pl = dict(base, now=base['op'] + 15.5 * 3600)
    out.append(('PLANTED: a read at 15.5 hours reads the close past the ceiling at both figures', verdict(pl)['cw'].startswith('PAST THE 16 HOURS')))
    # ### the plant first written as a read at 1 hour with the table's close, which cannot read within at both figures (the upper close,
    # ### 19.55 h, passes 16 alone); set at the first run (22:09:27Z, read-only, nothing banked) to a close of 5.01-9.0 h at 1 hour
    pe = dict(base, now=base['op'] + 1.0 * 3600, close=(5.01, 9.0))
    out.append(('PLANTED: a read at 1 hour with a close of 5.01-9.0 h reads the close within the ceiling at both figures', verdict(pe)['cw'] == 'WITHIN THE CEILING'))
    pm = dict(base, now=base['op'] + 1.0 * 3600)
    out.append(('PLANTED: a read at 1 hour with the table`s close reads within at its lower figure and past at its upper',
                verdict(pm)['cw'].startswith('WITHIN THE CEILING AT ITS LOWER FIGURE BY 9.99 h, PAST THE 16 HOURS AT ITS UPPER BY 4.55 h')))
    out.append(('the reading`s own figures sum: spent plus left the ceiling', round(v['spent'] + v['left'], 2) == CEILING_H))
    return out


def main(argv):
    bank = '--bank' in argv
    r = read()
    v = verdict(r)
    ctl = controls()
    ans = waits(rd('data/b785_author_answers.txt'))
    fs = flag_stop(rd('data/b785_events.txt'), rd('data/b785_author_words_preseal.txt'))
    wsum = round(sum(h for _a, _b, h in ans) + (fs[2] if fs else 0), 2)
    L = ['%s -- THE CEILING READ BEFORE THE LOCK ((R395)(3)(b)-(d)), read-only at %s by tools/b785_ceiling.py; the opening row %s' % (ACT, iso(r['now']), iso(r['op'])),
         '### "THE CEILING: 16 hours from the opening row, the waits for the author`s words counted inside it and a stop of the host or a hold of',
         '### the record tool set apart with its two times" ((R395)(3)(c), data/b785_ferry.txt :15); "that hour, and not the ceiling, is the hour by which',
         '### the last part is begun" ((3)(b)).', '', '## THE CONTROLS']
    L += ['  %-140s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    L += ['', '## THE PARTS, EACH WITH ITS COMMITS AND THEIR STEP ROWS']
    for p, d, rows, b in r['parts']:
        L.append('  (4)(%s) %s ; begun %s ; %s' % (p, d, iso(b) if b else 'NOT READ', ' ; '.join('%s %s step %s %s' % (k, c, s, a) for k, c, s, a in rows)))
    L += ['', '## THE HOURS',
          '  spent %s h from the opening row at this read ; the hour the close must begin %s (%s h) ; the lock %s it' % (
              v['spent'], r['bar_iso'], r['bar_h'], 'before' if v['lock_by'] else 'PAST'),
          '  the last part begun, (4)(f)(ii), at %s, %s h from the opening row (step %s)' % (r['last'][1], v['last_h'], r['last'][0]),
          '  Component 5 begun at %s (step %s) ; the close priced %s-%s h from the lock (b783`s rows, the price table)' % (r['c5'][1], r['c5'][0], r['close'][0], r['close'][1]),
          '  the waits for the author`s answers inside the ceiling: %s' % ('; '.join('%s to %s, %s h' % w for w in ans) or 'none'),
          '  the stop at the restart flag, a wait for the author`s word inside the ceiling: %s' % (
              ('%s to %s (the word`s bank head, at or after the word), %s h' % (hms(fs[0]), hms(fs[1]), fs[2])) if fs else 'not read'),
          '  a stop of the host inside the ceiling: none (the stop of 15:02:24Z to 15:18:56Z fell before the opening row, data/b785_events.txt (2))']
    foot = ('%s%s): SPENT %s h FROM THE OPENING ROW ; THE LAST PART BEGUN, (4)(f)(ii), AT %s, %s h FROM THE OPENING ROW ; PARTS %d OF %d DONE, '
            '(4)(g) FOUND ALREADY BROUGHT, %s ; THE LOCK %s THE HOUR %s ; WAITS %s h INSIDE THE CEILING ; LEFT %s h OF %d ; THE CLOSE AT %s-%s h FROM '
            'THE OPENING ROW, %s ; CONTROLS %d OF %d AS WANTED.**' % (
                FOOT_HEAD, hms(r['now']), v['spent'], hms(epoch(r['last'][1])) if r['last'][1] else 'NOT READ', v['last_h'], len(v['done']), len(PARTS),
                'NONE CARRIED BY THE HOUR' if not v['past'] else 'PAST THE HOUR %s' % ', '.join(v['past']), 'BEFORE' if v['lock_by'] else 'PAST',
                hms(r['bar']) if r['bar'] else 'NOT READ', wsum, v['left'], CEILING_H, v['lo'], v['hi'], v['cw'], sum(1 for _w, o in ctl if o), len(ctl)))
    L += ['', foot]
    out = NL.join(L) + NL
    print(out)
    if HMK.count(out):
        sys.exit('### A HOST FORM IN THE READING -- NOTHING WRITTEN')
    if bank:
        with open(BANK, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(out)
        print('written data/b785_ceiling.txt')
    return 0 if all(o for _w, o in ctl) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
