# -*- coding: utf-8 -*-
"""b783 -- THE CEILING READ BEFORE THE LOCK, (R393)(3): 14 hours from the opening row, the last part of (4) begun by hour 9. Reads the
price table (data/b783_price.txt), the step rows (data/b783_steps.json), the ruling's clause (data/b783_ferry.txt :15), the second cut
(data/b783_second_cut.txt), the worklist's KERNEL_COMMITS, the preseal and answers banks, and git for the commit that added each bank a
row of the table names; writes data/b783_ceiling.txt alone, with --bank, its controls first and the bank written whatever it reads.
b775's form (data/b775_ceiling.txt, scratch ceil775.py), here a tool committed before its run (b783, Component 5, 2026-12-06).
### b783, Component 5 (the Edit tool, 2026-12-06, after the touch read, committed before its run): --append, the read again before the
### lock with the hours the act stood still printed beside the ceiling, as the author's word of 2026-12-06 orders ("count the hours the act
### stood still as idle beside the ceiling", data/b783_events.txt (115)). The first reading is pushed (relay 03c0983a, the worklist's
### C1_CEILING), so the second is appended beneath it and the first kept byte for byte, the write refused where the bank differs from its
### blob there; the idle read from the events bank's (116), its two times checked against (113) and (115) and its hours against them; the
### foot gains "IDLE <h> h, ... ;" after LEFT, the field tools/acts/b783.py section 34 allows; the close counted at this read from the first
### Component 5 row at the table's close row with the idle that fell within it, the first reading's count (the close row added to the
### hours spent) printed beside it, the close having begun 3.94 h from the opening row and run since.

  python -X utf8 -u tools/b783_ceiling.py [--bank] [--append]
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
import b783_worklist as K   # noqa: E402
from standing import hostmask as HMK   # noqa: E402

ACT = 'b783'
D = os.path.join(ROOT, 'data')
BANK = os.path.join(D, 'b783_ceiling.txt')
NL = '\n'
PARTS = 'abcdefijkgh'
# ### each part of (4) and the kernel commits of the worklist that built it ((4)(k) built at the seat and taking none: its bank's commit)
PART_KEYS = dict(a=('row12',), b=('row13',), c=('row8',), d=('row14',), e=('row14',), f=('row14',), i=('docsk',), j=('docsk', 'docef'),
                 h=('barrier',), k=(), g=())
# ### each row of the table that is not a part of (4) and the bank (or banks) that carry it, the commit read from git as the one adding it
ROW_BANKS = {'step zero': ('data/b783_stepzero.txt',), '(2) route': ('data/b783_repair_controls.txt',), 'tool': ('data/b783_controls_control.txt',),
             '(1)': ('data/b783_corrigendum.txt',), '(4)(k)': ('data/b783_fano_prints.txt',), '(9)': ('data/b783_pole_values.txt',),
             '(10)': ('data/b783_sources.txt', 'data/b783_ledgers.txt'), '(5) (6)': ('data/b783_axiom_prints.txt',),
             '(7) (8a)': ('data/b783_cells.txt',)}
# ### --append: the idle as the events bank states it ((116)), and the two times it names as (113) and (115) give them
IDLE_RE = re.compile(r"THE IDLE: the act stood still from the login stop \((\d\d:\d\d:\d\d(?:\.\d+)?)Z\) to the author's word "
                     r"\((\d\d:\d\d:\d\d(?:\.\d+)?)Z\), ([\d.]+) h")
STOP_RE = re.compile(r"\(113\) THE HARNESS'S \[[^\]]*\]: THE LOGIN STOP\. [^\n]*? and at (\d\d:\d\d:\d\d\.\d)Z \(:\d+\) printed \"Login reached its time limit")
WORD_RE = re.compile(r"\(115\) THE AUTHOR'S \[[^\]]*\]: THE WORD TO RESUME, at :\d+ \((\d\d:\d\d:\d\d)Z\)")
FOOT_HEAD = '### ### **THE CEILING READ BEFORE THE LOCK ((R393)(3), read-only, '


def rd(rel):
    with io.open(os.path.join(ROOT, *rel.split('/')), encoding='utf-8') as fh:
        return fh.read().replace('\r', '')


def git(*a):
    return subprocess.run(['git', '-C', ROOT] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace').stdout


def epoch(iso):
    return calendar.timegm(time.strptime(iso[:19], '%Y-%m-%dT%H:%M:%S')) if iso else None


def iso(t):
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t))


def table_rows(text):
    """the price table's rows ((key, component, what, lines, d_lo, d_hi, lo, hi)) between its head and THE SUM line."""
    sec = text.split('## THE TABLE', 1)[1].split('  THE SUM', 1)[0] if '## THE TABLE' in text else ''
    out = []
    for l in sec.split(NL):
        m = re.match(r'^  (.{10})C(\d) (.*?) \| (.*?) \| dispatches (\d+)-(\d+) \| ([\d.]+)-([\d.]+) h ;', l)
        if m:
            out.append((m.group(1).strip(), int(m.group(2)), m.group(3), m.group(4), int(m.group(5)), int(m.group(6)), float(m.group(7)), float(m.group(8))))
    return out


def sum_line(text):
    m = re.search(r'(?m)^  THE SUM\s+step zero spent ([\d.]+) \+ the table ([\d.]+)-([\d.]+) = ([\d.]+)-([\d.]+) h ;', text)
    return tuple(float(x) for x in m.groups()) if m else None


def lower_sum(rows, spent0):
    """step zero's spent hours and every row's lower figure but the part the table carries and does not sum, (4)(g)."""
    return round(spent0 + sum(lo for k, _c, _w, _l, _a, _b, lo, _h in rows if k != '(4)(g)'), 2)


def cut_lines(text):
    out = {}
    for l in text.split(NL):
        m = re.match(r'^  \(4\)\(([a-k])\) ([^:]+): ([A-Z][A-Z0-9 ,=]*?)\.(?= |$)', l)
        if m:
            out[m.group(1)] = (m.group(2), m.group(3), l)
    return out


def added_commit(rel):
    """(the short commit, its committer time) of the commit that added a bank, read from git."""
    l = (git('log', '--diff-filter=A', '--format=%h %cI', '--', rel).strip().split(NL) or [''])[-1].split()
    return (l[0], l[1]) if len(l) == 2 else (None, None)


def step_of(rows, sha):
    """the step row (number, time) whose commit begins with the sha, or (None, None)."""
    for i, r in enumerate(rows, 1):
        c = str(r.get('commit') or '')
        if sha and c and (c.startswith(sha) or sha.startswith(c)):
            return i, r.get('at')
    return None, None


def done_parts(cut, steps, bar):
    """each part of (4): (letter, disposition, [(key, commit8, step, at)], past the bar)."""
    kc = dict((k, c) for k, _kn, c, _b in K.KERNEL_COMMITS)
    out = []
    for p in PARTS:
        disp = (cut.get(p) or ('', 'NOT IN THE BANK', ''))[1]
        rows = []
        if p == 'k':
            c, _t = added_commit(ROW_BANKS['(4)(k)'][0])
            s, at = step_of(steps, c)
            rows.append(('the fano bank', c, s, at))
        for key in PART_KEYS[p]:
            s, at = step_of(steps, kc.get(key, ''))
            rows.append((key, (kc.get(key) or '')[:8], s, at))
        past = [r for r in rows if r[3] and epoch(r[3]) > bar]
        out.append((p, disp, rows, past))
    return out


def waits(answers):
    """the waits for the author's answers, from the answers bank's CALL and RESULT lines: [(asked, answered, hours)]."""
    out = []
    for b in re.split(r'(?m)^(?=### CALL )', answers):
        a = re.search(r'^### CALL [^\n]*?, (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)', b)
        r = re.search(r'(?m)^RESULT \(transcript line \d+, (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)', b)
        if a and r:
            out.append((a.group(1) + 'Z', r.group(1) + 'Z', round((epoch(r.group(1)) - epoch(a.group(1))) / 3600.0, 2)))
    return out


def at_after(op, hms):
    """the first instant after the opening row whose time of day is hms (HH:MM:SS[.f]), the events bank giving times without the date."""
    whole, frac = hms[:8], (float('0' + hms[8:]) if len(hms) > 8 else 0.0)
    for d in (0, 1, 2):
        day = time.strftime('%Y-%m-%d', time.gmtime(op + d * 86400))
        t = calendar.timegm(time.strptime(day + 'T' + whole, '%Y-%m-%dT%H:%M:%S')) + frac
        if t > op:
            return t
    return None


def idle_read(ev, op):
    """the hours the act stood still, from the events bank's (116): the two times, the stated hours, the hours from the two times, and
    whether (113) gives the login stop's time and (115) the word's; None where (116)'s sentence is not read."""
    m = IDLE_RE.search(ev or '')
    if not m or not op:
        return None
    t1, t2 = at_after(op, m.group(1)), at_after(op, m.group(2))
    sm, wm = STOP_RE.search(ev), WORD_RE.search(ev)
    return dict(t1s=m.group(1), t2s=m.group(2), t1=t1, t2=t2, stated=float(m.group(3)),
                exact=round((t2 - t1) / 3600.0, 4) if t1 and t2 else None,
                stop=sm.group(1) if sm else None, word=wm.group(1) if wm else None)


def first_reading():
    """(the bank's bytes as text, its blob at the worklist's C1_CEILING), the first reading as banked and as pushed."""
    if not os.path.exists(BANK):
        return '', ''
    with open(BANK, 'rb') as fh:
        raw = fh.read().decode('utf-8')
    return raw, (git('show', '%s:data/b783_ceiling.txt' % K.C1_CEILING) if K.C1_CEILING else '')


def first_ok(raw, blob):
    ls = [l for l in raw.split(NL) if l.strip()]
    return bool(K.C1_CEILING) and bool(raw) and raw == blob and '\r' not in raw and raw.endswith(NL) and bool(ls) and ls[-1].startswith(FOOT_HEAD)


def main(bank, append=False):
    now = int(time.time())
    price = rd('data/b783_price.txt')
    ferry = rd('data/b783_ferry.txt').split(NL)
    steps = json.loads(rd('data/b783_steps.json')).get('rows') or []
    cut = cut_lines(rd('data/b783_second_cut.txt'))
    pre = rd('data/b783_author_words_preseal.txt')
    ans = rd('data/b783_author_answers.txt')
    rows = table_rows(price)
    sl = sum_line(price)
    sp0 = re.search(r'STEP ZERO, SPENT\s+([\d.]+) h from the opening row \(relay ([0-9a-f]{8}) at (\d\d:\d\d:\d\d)Z\)', price)
    op_at = steps[0].get('at') if steps else None
    op = epoch(op_at)
    cm = re.search(r'THE CEILING: (\d+) hours from the opening row; the last part of \(4\) is begun by hour (\d+)\.', (ferry + [''] * 15)[14])
    ceil_h, bar_h = (int(cm.group(1)), int(cm.group(2))) if cm else (None, None)
    bar, end = (op + bar_h * 3600, op + ceil_h * 3600) if cm and op else (None, None)
    foot_bar = re.search(r'THE LAST PART BEGUN BY (\S+) ;', price)
    foot_end = re.search(r'the 14 hours end at (\S+)\s*$', price, re.M)
    close = next(((lo, hi) for k, _c, _w, _l, _a, _b, lo, hi in rows if k == 'close'), None)
    g_row = next(((lo, hi) for k, _c, _w, _l, _a, _b, lo, hi in rows if k == '(4)(g)'), None)
    words_after = [t for t in re.findall(r'(?m)^## APPENDED BY tools/standing/append\.py AT (\S+) ', pre) if op and epoch(t) > op]
    wt = waits(ans)
    parts = done_parts(cut, steps, bar or 0)
    done = [p for p in parts if p[1] not in ('NOT BEGUN, CARRIED BY NAME WITH ITS PRICE', 'NOT IN THE BANK')]
    absent = ['(4)(%s) %s' % (p[0], r[0]) for p in done for r in p[2] if not r[2]]
    begun_h = re.search(r'Begun at (\d\d:\d\d:\d\d)Z, read at (\d\d:\d\d:\d\d)Z', (cut.get('h') or ('', '', ''))[2])
    h_begun = epoch(op_at[:11] + begun_h.group(1)) if begun_h and op_at else None
    if h_begun and op and h_begun < op:
        h_begun += 86400
    spent = round((now - op) / 3600.0, 2) if op else None
    others = []
    for key, banks in sorted(ROW_BANKS.items()):
        cs = [added_commit(b) for b in banks]
        others.append((key, [(b, c, step_of(steps, c)[0]) for b, (c, _t) in zip(banks, cs)]))
    o_absent = ['%s %s' % (k, b) for k, lst in others for b, c, s in lst if not s]
    c5 = next(((i, r.get('at')) for i, r in enumerate(steps, 1) if 'component 5' in str(r.get('subject'))), (None, None))
    c5h = round((epoch(c5[1]) - op) / 3600.0, 2) if c5[1] and op else None
    idle = idle_read(rd('data/b783_events.txt'), op) if append else None
    idle_h = round(idle['exact'], 2) if idle and idle['exact'] is not None else None
    raw1, blob1 = first_reading() if append else ('', '')
    # ### the controls, first
    ctl = []
    ls = lower_sum(rows, float(sp0.group(1)) if sp0 else 0.0)
    ctl.append(('the table read whole by its own sum (data/b783_price.txt THE SUM): step zero %s h plus its %d rows at their lower figures, (4)(g) carried and not summed, against its lower sum %s: %s' % (
        sp0.group(1) if sp0 else '-', len(rows) - 1, sl[3] if sl else '-', ls), bool(sl) and len(rows) == 20 and abs(ls - sl[3]) < 0.015))
    ctl.append(('the opening row read from the step rows (step 1, relay %s, %s) against the table`s (relay %s at %sZ)' % (
        str(steps[0].get('commit'))[:8] if steps else '-', op_at, sp0.group(2) if sp0 else '-', sp0.group(3) if sp0 else '-'),
        bool(sp0) and bool(steps) and str(steps[0].get('commit')).startswith(sp0.group(2)) and op_at[11:19] == sp0.group(3)))
    ctl.append(('(3)`s ceiling and its hour read from the ruling (data/b783_ferry.txt :15): %s hours from the opening row, the last part of (4) begun by hour %s; the bar %s and the end %s against the table`s %s and %s' % (
        ceil_h, bar_h, iso(bar) if bar else '-', iso(end) if end else '-', foot_bar.group(1) if foot_bar else '-', foot_end.group(1) if foot_end else '-'),
        bool(cm) and ceil_h == 14 and bar_h == 9 and bool(foot_bar) and bool(foot_end) and iso(bar) == foot_bar.group(1) and iso(end) == foot_end.group(1)))
    ctl.append(('the author`s words read from the preseal bank: %d appended, %d after the opening row; the answers bank`s questions %d, each with its wait' % (
        len(re.findall(r'(?m)^## APPENDED BY ', pre)), len(words_after), len(wt)), len(re.findall(r'(?m)^## APPENDED BY ', pre)) == 2 and not words_after and len(wt) == 1))
    ctl.append(('each part named done is a part of (4) with its commits on the step rows, read from the second cut and the worklist`s KERNEL_COMMITS: done %d, absent %d %s, past the bar %d; (4)(g) %s' % (
        len(done), len(absent), absent or '', sum(1 for p in done if p[3]), next((p[1] for p in parts if p[0] == 'g'), '-')),
        len(done) == 10 and not absent and not any(p[3] for p in done) and next((p[1] for p in parts if p[0] == 'g'), '') == 'NOT BEGUN, CARRIED BY NAME WITH ITS PRICE'))
    ctl.append(('each other row of the table done, its bank`s commit read from git on the step rows: rows %d, absent %d %s' % (len(others), len(o_absent), o_absent or ''),
                len(others) == len(ROW_BANKS) and not o_absent))
    ctl.append(('the close row and (4)(g)`s at the table`s figures: close %s, (4)(g) %s' % (close, g_row), close == (12.73, 15.61) and bool(g_row) and g_row[0] == 4.66))
    # ### planted
    sp6 = round((now + 6 * 3600 - op) / 3600.0, 2) if op else 0
    ctl.append(('PLANTED: a read 6.00 h later moves the spent hours and %s by 6.00 h each (%s -> %s ; %s -> %s)' % (
        'the first reading`s count of the close (the close row added to them)' if append else 'the close',
        spent, sp6, round((spent or 0) + close[0], 2) if close else '-', round(sp6 + close[0], 2) if close else '-'), bool(close) and abs(sp6 - (spent or 0) - 6.0) < 0.011))
    late = [('a planted part', 'x', 1, iso(bar + 57))] if bar else []
    ctl.append(('PLANTED: a part`s commit 57 s past the bar read as past it', bool(bar) and bool([r for r in late if epoch(r[3]) > bar])))
    ctl.append(('PLANTED: the table with its row (4)(h) removed does not sum to its lower sum', bool(sl) and abs(lower_sum([r for r in rows if r[0] != '(4)(h)'], float(sp0.group(1)) if sp0 else 0) - sl[3]) > 0.015))
    cut_x = dict(cut, a=(cut.get('a') or ('', '', ''))[0:1] + ('NOT BEGUN, CARRIED BY NAME WITH ITS PRICE', ''))
    done_x = [p for p in done_parts(cut_x, steps, bar or 0) if p[1] not in ('NOT BEGUN, CARRIED BY NAME WITH ITS PRICE', 'NOT IN THE BANK')]
    ctl.append(('PLANTED: (4)(a)`s disposition read as NOT BEGUN counts one part fewer done (%d -> %d)' % (len(done), len(done_x)), len(done_x) == len(done) - 1))
    f_ok = first_ok(raw1, blob1) if append else True
    if append:
        i_ok = bool(idle) and bool(idle['t1']) and bool(idle['t2']) and op < idle['t1'] < idle['t2'] < now and idle['t2'] - idle['t1'] < 86400 \
            and abs(idle['exact'] - idle['stated']) < 0.005 and idle['stop'] == idle['t1s'] and idle['word'] == idle['t2s'][:8]
        ctl.append(('the hours the act stood still read from the events bank`s (116): from the login stop at %sZ to the author`s word at %sZ, stated %s h, from the two times %s h; the login stop`s time at (113) %s, the word`s at (115) %s; both after the opening row, the word before this read' % (
            idle['t1s'] if idle else '-', idle['t2s'] if idle else '-', idle['stated'] if idle else '-', idle['exact'] if idle else '-',
            idle['stop'] if idle else '-', idle['word'] if idle else '-'), i_ok))
        ctl.append(('the first reading kept: data/b783_ceiling.txt as banked equal to its blob at the worklist`s C1_CEILING (relay %s, pushed), %d lines, no CR, its foot its last line; this reading written beneath it, the first a prefix of the text written' % (
            (K.C1_CEILING or '-')[:8], len(raw1.split(NL)) - 1 if raw1 else 0), f_ok))
        ctl.append(('PLANTED: an idle stated 0.10 h above its two times read as not agreeing with them', bool(idle) and idle['exact'] is not None and abs(idle['exact'] - (idle['stated'] + 0.10)) >= 0.005))
        ctl.append(('PLANTED: the first reading with one character changed read as not kept', bool(raw1) and not first_ok(raw1.replace('SPENT', 'SPENd', 1), blob1)))
    ok_n = sum(1 for _w, o in ctl if o)
    if append:
        W = ['b783 -- THE CEILING READ AGAIN BEFORE THE LOCK, (R393)(3), WITH THE HOURS THE ACT STOOD STILL PRINTED BESIDE IT AS THE AUTHOR`S WORD OF 2026-12-06 ORDERS (data/b783_events.txt (115)), APPENDED BENEATH THE FIRST READING, READ-ONLY BUT FOR THIS BANK, by tools/b783_ceiling.py --append (%s)' % iso(now),
             '', '## THE CONTROLS']
    else:
        W = ['b783 -- THE CEILING READ BEFORE THE LOCK, (R393)(3): %s HOURS FROM THE OPENING ROW, THE LAST PART OF (4) BEGUN BY HOUR %s, READ-ONLY BUT FOR THIS BANK, by tools/b783_ceiling.py (%s)' % (
            ceil_h, bar_h, iso(now)), '', '## THE CONTROLS']
    W += ['  (%d) %s -> %s' % (i, w, 'AS WANTED' if o else 'NOT AS WANTED') for i, (w, o) in enumerate(ctl, 1)]
    W += ['', '## THE ROWS DONE, BY NAME (each row of the table but the close ended; the hours they took stand in the spent hours)']
    for p, disp, prow, past in parts:
        if p == 'g':
            continue
        W.append('  (4)(%s)       %s: %s' % (p, disp, '; '.join('%s %s at step %s (%s)' % (k, c, s, at) for k, c, s, at in prow)))
    for key, lst in others:
        if key == '(4)(k)':
            continue
        W.append('  %-12s %s' % (key, '; '.join('%s added at relay %s, step %s' % (b, c, s) for b, c, s in lst)))
    W += ['', '## THE ROWS LEFT, AT THE TABLE`S FIGURES (data/b783_price.json)',
          '  close        %s-%s h (no dispatch)' % close if close else '  close        not read',
          '  (4)(g)       %s-%s h, carried by its share at step zero and not begun, not summed ((3); data/b783_second_cut.txt (4)(g))' % g_row if g_row else '  (4)(g)       not read',
          '', '## THE WAITS, APART FROM THE HOURS: THE AUTHOR`S ANSWERS (data/b783_author_answers.txt)']
    W += ['  asked at %s, answered at %s: %s h' % w for w in wt] + ['  the waits in all: %.2f h over %d question%s' % (sum(w[2] for w in wt), len(wt), '' if len(wt) == 1 else 's')]
    cl_lo, cl_hi = (round(spent + close[0], 2), round(spent + close[1], 2)) if close and spent is not None else (None, None)
    if append:
        # ### the close counted from the first Component 5 row at the table's close row, the idle within it added (the login stop after that row)
        f_lo, f_hi = cl_lo, cl_hi
        in_close = bool(idle) and bool(c5[1]) and bool(idle['t1']) and idle['t1'] > epoch(c5[1])
        cl_lo, cl_hi = ((round(c5h + close[0] + (idle_h if in_close else 0), 2), round(c5h + close[1] + (idle_h if in_close else 0), 2))
                        if close and c5h is not None and idle_h is not None else (None, None))
        W += ['', '## THE READING',
              '  spent from the opening row (%s, step 1) to %s: %s h; of them idle %s h, from the login stop at %sZ to the author`s word at %sZ (data/b783_events.txt (113), (115), (116)), and not idle %s h' % (
                  op_at, iso(now), spent, idle_h, idle['t1s'] if idle else '-', idle['t2s'] if idle else '-',
                  round(spent - idle_h, 2) if spent is not None and idle_h is not None else '-'),
              '  the last part begun: (4)(h), begun at %s, %s h from the opening row, before the bar of (3) at %s (hour %s); parts done %d of 11, (4)(g) carried by its share at step zero, none carried by the hour' % (
                  iso(h_begun) if h_begun else '-', round((h_begun - op) / 3600.0, 2) if h_begun and op else '-', iso(bar) if bar else '-', bar_h, len(done)),
              '  the ceiling: %s h from the opening row, to %s, ended %s h before this read ((3); amendment row 1 moves no hour); the hours the act stood still printed beside it and not taken from it, as the author`s word of 2026-12-06 orders' % (
                  ceil_h, iso(end) if end else '-', round((now - end) / 3600.0, 2) if end else '-'),
              '  left: %s h of %s h' % (round(ceil_h - spent, 2) if spent is not None and ceil_h else '-', ceil_h),
              '  the close counted from the first Component 5 row (step %s, %s, %s h from the opening row) at the table`s close row (b774`s 12.73 h to b775`s 15.61 h), the idle %s h %s: the close at %s-%s h from the opening row, past the %s hours by %s-%s h, printed in the closing and carried by no clause (data/b783_misses.txt (1)); beside it, the first reading`s count from this read (the close row added to the hours spent, which hold %s h of the close already): %s-%s h' % (
                  c5[0], c5[1], c5h, idle_h, 'within it and added' if in_close else 'not within it and not added', cl_lo, cl_hi, ceil_h,
                  round(cl_lo - ceil_h, 2) if cl_lo is not None else '-', round(cl_hi - ceil_h, 2) if cl_hi is not None else '-',
                  round(spent - c5h, 2) if spent is not None and c5h is not None else '-', f_lo, f_hi),
              '', '### ### **THE CEILING READ BEFORE THE LOCK ((R393)(3), read-only, %s): SPENT %s h FROM THE OPENING ROW ; THE LAST PART BEGUN, (4)(h), AT %s, %s h FROM THE OPENING ROW ; PARTS %d OF 11 DONE, (4)(g) CARRIED BY ITS SHARE AT STEP ZERO, NONE CARRIED BY THE HOUR ; LEFT %s h OF %s ; IDLE %s h, FROM THE LOGIN STOP AT %sZ TO THE AUTHOR`S WORD AT %sZ, BESIDE THE CEILING AND NOT TAKEN FROM IT ; THE CLOSE AT %s-%s h FROM THE OPENING ROW, PAST THE %s HOURS BY %s-%s h, PRINTED ; CONTROLS %d OF %d AS WANTED.**' % (
                  iso(now)[11:], spent, iso(h_begun)[11:] if h_begun else '-', round((h_begun - op) / 3600.0, 2) if h_begun and op else '-', len(done),
                  round(ceil_h - spent, 2) if spent is not None and ceil_h else '-', ceil_h, idle_h, (idle['t1s'] if idle else '-')[:8], (idle['t2s'] if idle else '-')[:8],
                  cl_lo, cl_hi, ceil_h, round(cl_lo - ceil_h, 2) if cl_lo is not None else '-', round(cl_hi - ceil_h, 2) if cl_hi is not None else '-', ok_n, len(ctl)), '']
        new = NL.join(W)
        text = raw1 + NL + new
        print(HMK.mask(new))
        if not f_ok or not HMK.mask(text).startswith(raw1):
            print('### REFUSED: the first reading not kept as pushed (relay %s) -- NOTHING WRITTEN' % (K.C1_CEILING or '-')[:8])
            return 3
        if bank:
            HMK.write_text(BANK, text)
            with open(BANK, 'rb') as fh:
                back = fh.read().decode('utf-8')
            print('### APPENDED: data/b783_ceiling.txt, %d lines beneath the first reading`s %d, the first a prefix of the bank read back: %s' % (
                len(W), len(raw1.split(NL)) - 1, back.startswith(raw1)))
        else:
            print('### NOTHING WRITTEN (no --bank)')
        return 0 if ok_n == len(ctl) else 3
    W += ['', '## THE READING',
          '  spent from the opening row (%s, step 1) to %s: %s h' % (op_at, iso(now), spent),
          '  the last part begun: (4)(h), begun at %s, %s h from the opening row, before the bar of (3) at %s (hour %s); parts done %d of 11, (4)(g) carried by its share at step zero, none carried by the hour' % (
              iso(h_begun) if h_begun else '-', round((h_begun - op) / 3600.0, 2) if h_begun and op else '-', iso(bar) if bar else '-', bar_h, len(done)),
          '  the ceiling: %s h from the opening row, to %s ((3); amendment row 1 moves no hour)' % (ceil_h, iso(end) if end else '-'),
          '  left: %s h of %s h' % (round(ceil_h - spent, 2) if spent is not None and ceil_h else '-', ceil_h),
          '  the close at the table`s close row from this read (b774`s 12.73 h to b775`s 15.61 h): the close at %s-%s h from the opening row, past the %s hours by %s-%s h, printed in the closing and carried by no clause (data/b783_misses.txt (1)); beside it, the close counted from the first Component 5 row (step %s, %s, %s h from the opening row): %s-%s h' % (
              cl_lo, cl_hi, ceil_h, round(cl_lo - ceil_h, 2) if cl_lo is not None else '-', round(cl_hi - ceil_h, 2) if cl_hi is not None else '-', c5[0], c5[1], c5h,
              round(c5h + close[0], 2) if c5h is not None and close else '-', round(c5h + close[1], 2) if c5h is not None and close else '-'),
          '', '### ### **THE CEILING READ BEFORE THE LOCK ((R393)(3), read-only, %s): SPENT %s h FROM THE OPENING ROW ; THE LAST PART BEGUN, (4)(h), AT %s, %s h FROM THE OPENING ROW ; PARTS %d OF 11 DONE, (4)(g) CARRIED BY ITS SHARE AT STEP ZERO, NONE CARRIED BY THE HOUR ; LEFT %s h OF %s ; THE CLOSE AT %s-%s h FROM THE OPENING ROW, PAST THE %s HOURS BY %s-%s h, PRINTED ; CONTROLS %d OF %d AS WANTED.**' % (
              iso(now)[11:], spent, iso(h_begun)[11:] if h_begun else '-', round((h_begun - op) / 3600.0, 2) if h_begun and op else '-', len(done),
              round(ceil_h - spent, 2) if spent is not None and ceil_h else '-', ceil_h, cl_lo, cl_hi, ceil_h, round(cl_lo - ceil_h, 2) if cl_lo is not None else '-',
              round(cl_hi - ceil_h, 2) if cl_hi is not None else '-', ok_n, len(ctl)), '']
    text = NL.join(W)
    print(HMK.mask(text))
    if bank:
        HMK.write_text(BANK, text)
        print('### WRITTEN: data/b783_ceiling.txt, %d lines' % len(W))
    else:
        print('### NOTHING WRITTEN (no --bank)')
    return 0 if ok_n == len(ctl) else 3


if __name__ == '__main__':
    sys.exit(main('--bank' in sys.argv[1:], '--append' in sys.argv[1:]))
