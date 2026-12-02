# -*- coding: utf-8 -*-
"""standing/v1402.py -- v1.40.2, (R385)(1)(g), b775: THE PLANTED CONTROLS OF THE TWO STANDING READERS (1)(g) NAMES.

(g1) THE PRE-LOCK DRY READS THE RULING'S MOVES (b774 misses (18)): tools/standing/prevdry.py moved_prev and gate (read by
tools/standing/prelock.py). Four cases: a planted data folder whose amendments row moves `prev` for an act that deposits nothing --
CLEAR BY THE MOVE, every part SET ASIDE; a planted folder with no amendments bank -- NOT CLEAR, as before; a planted row that deposits --
NOT CLEAR, as before; b774's own bank (data/b774_amendments.json, its row moving `prev`) -- the move read at its row.

(g2) THE CLOSING'S FIGURE COUNTS A WITHHELD ARM APART (b774 defect (e')): claim_figure cut from tools/standing/fold/closing.tpl as
tools/standing/v1355.py cuts it, HEAD's text and the working text. On b774's combined bank (data/b774_checks.txt): HEAD's figure 107 OF 116
(the withheld arm counted passing, the defect reproduced), the working figure 106 OF 116 with WITHHELD 1 ['G-CORRESPONDENCE-CURRENCY']; on
b756's bank (v1355's case, no row withheld) and on a planted bank with no withheld row the two figures equal but for the field
"WITHHELD 0 []"; on a planted bank whose second row ends at its seconds and whose third is withheld, the third alone counted withheld.

  python -X utf8 -u tools/standing/v1402.py            prints; writes nothing
  python -X utf8 -u tools/standing/v1402.py --bank     writes data/<act>_repair_controls.txt (LF), the act read from data/act_current.json
Written by the Write tool at b775's step zero and committed before its first run ((R385) N2).
"""
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

S = os.path.dirname(os.path.abspath(__file__))
T = os.path.dirname(S)
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
NL = '\n'
if S not in sys.path:
    sys.path.insert(0, S)
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')


def head_text(rel, rev='HEAD'):
    r = subprocess.run(['git', 'show', '%s:%s' % (rev, rel)], cwd=RELAY, capture_output=True)
    return r.stdout.decode('utf-8') if r.returncode == 0 else None


def before_text(rel, needle):
    """the file's text before the repair: at the parent of the oldest commit whose change to `rel` adds `needle` (git log -S), so the control
    reads the same before-text whether it runs before or after the repair's commit (b775 defect: its first run read HEAD, the repaired text,
    as the before-text). (text, rev)."""
    r = subprocess.run(['git', 'log', '--reverse', '--format=%H', '-S', needle, '--', rel], cwd=RELAY, capture_output=True, text=True)
    revs = [x for x in (r.stdout or '').split() if x]
    rev = (revs[0] + '^') if revs else 'HEAD'
    return head_text(rel, rev), rev[:9]


def figure_fn(tpl_text):
    """claim_figure cut from a template's text (ARM_LIVE's line to the function's last line), as tools/standing/v1355.py cuts it."""
    L = (tpl_text or '').split(NL)
    i = next((k for k, l in enumerate(L) if l.startswith('ARM_LIVE = ')), None)
    j = next((k for k, l in enumerate(L) if k > (i or 0) and l.startswith('def claim_figure(')), None)
    if i is None or j is None:
        return None
    k = j + 1
    while k < len(L) and (L[k].startswith(' ') or not L[k].strip()):
        if not L[k].strip() and k + 1 < len(L) and L[k + 1] and not L[k + 1].startswith(' '):
            break
        k += 1
    src = NL.join(L[i:k]).replace('⟪RUL⟫', 'R385')
    p = os.path.join(D, 'arm_tags.json')
    tags = json.load(io.open(p, encoding='utf-8')) if os.path.isfile(p) else {}
    ns = {'re': re, 'jl': lambda n: tags if n == 'arm_tags.json' else {}}
    exec(compile(src, 'claim_figure', 'exec'), ns)   # noqa: S102
    return ns['claim_figure']


def g1():
    import prevdry as PD
    kind = dict(kind='PLANTED', rule='(R385)(1)(g)', why='the control`s planted kind')
    parts = ('standing-a', 'standing-b')
    L, oks = ['## (g1) THE PRE-LOCK DRY READS THE RULING`S MOVES (tools/standing/prevdry.py moved_prev and gate, read by prelock.py)'], []
    tmp = tempfile.mkdtemp(prefix='v1402_')
    try:
        def plant(rows):
            for n in os.listdir(tmp):
                os.remove(os.path.join(tmp, n))
            if rows is not None:
                with io.open(os.path.join(tmp, 'b999_amendments.json'), 'w', encoding='utf-8', newline=NL) as f:
                    f.write(json.dumps(dict(rows=rows), indent=1) + NL)
        cases = (('a row moving prev for an act that deposits nothing', [dict(deposits=False, moves=['prev', 'postpush', 'mirror', 'project_set'],
                                                                                stands_in=dict(postpush='data/b999_remote_heads.txt'))], True),
                 ('no amendments bank', None, False),
                 ('a row moving prev for an act that deposits', [dict(deposits=True, moves=['prev'])], False))
        for what, rows, want in cases:
            plant(rows)
            clear, lines = PD.gate('b999', parts=parts, kind=kind, dd=tmp)
            aside = sum(1 for l in lines if 'SET ASIDE' in l)
            ok = clear == want and (aside == len(parts)) == want
            oks.append(ok)
            L.append('  %-52s gate %s ; parts set aside %d ; the verdict line %r ; %s' % (
                what, 'CLEAR' if clear else 'NOT CLEAR', aside, lines[-1].strip()[:70], 'AS WANTED' if ok else '### NOT AS WANTED'))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    row = PD.moved_prev('b774')
    ok = row is not None
    oks.append(ok)
    L.append('  %-52s moved_prev reads row %s ; %s' % ('b774`s own bank (data/b774_amendments.json)', row, 'AS WANTED' if ok else '### NOT AS WANTED'))
    return all(oks), L


def g2():
    bt, brev = before_text('tools/standing/fold/closing.tpl', 'NL_ = chr(10)')
    L, oks = ['## (g2) THE CLOSING`S FIGURE COUNTS A WITHHELD ARM APART (tools/standing/fold/closing.tpl claim_figure; the before-text at %s, '
              'the parent of the repair`s commit; the after-text the working file)' % brev], []
    old, new = figure_fn(bt), figure_fn(io.open(os.path.join(S, 'fold', 'closing.tpl'), encoding='utf-8').read())
    if old is None or new is None:
        return False, L + ['  ### claim_figure NOT CUT (before %s ; working %s)' % (old is not None, new is not None)]
    rd = lambda n: io.open(os.path.join(D, n), encoding='utf-8').read() if os.path.isfile(os.path.join(D, n)) else ''   # noqa: E731
    b774 = rd('b774_checks.txt')
    o, n = old(b774), new(b774)
    ok = o.startswith('107 OF 116 RUN') and n.startswith('106 OF 116 RUN ; FAILING 9 ') and "WITHHELD 1 ['G-CORRESPONDENCE-CURRENCY']" in n
    oks.append(ok)
    L += ['  b774`s combined bank (data/b774_checks.txt):', '    before  %s' % o[:150], '    working %s' % n[:150],
          '    the withheld arm counted passing before the repair, apart in the working figure: %s' % ('AS WANTED' if ok else '### NOT AS WANTED')]
    planted_b = '\n'.join(['  G-A                PASS  PASS  PASS  0.100', '  G-B                FAIL  FAIL  FAIL  0.200',
                           '  G-C                PASS  PASS  PASS  0.000    WITHHELD, NOT EXERCISABLE', ''])
    planted_c = '\n'.join(['  G-A                PASS  PASS  PASS  0.100', '  G-B                FAIL  FAIL  FAIL  0.200', '  G-C                PASS  VAC  VAC  0.000', ''])
    for what, text in (('b756`s combined bank (v1355`s case)', rd('b756_checks.txt')), ('a planted bank, no row withheld', planted_c)):
        o, n = old(text), new(text)
        ok = bool(text) and 'WITHHELD 0 []' in n and n.replace(' ; WITHHELD 0 []', '') == o
        oks.append(ok)
        L.append('  %-42s equal but for "WITHHELD 0 []": %s ; %s' % (what, ok, n[:90]))
    n = new(planted_b)
    ok = n.startswith("1 OF 3 RUN ; FAILING 1 ['G-B'] ; VACUOUS 0 [] ; WITHHELD 1 ['G-C'] ;")
    oks.append(ok)
    L.append('  %-42s %s ; %s' % ('a planted bank, the third row withheld', n[:90], 'AS WANTED' if ok else '### NOT AS WANTED'))
    return all(oks), L


def main(argv):
    with io.open(os.path.join(D, 'act_current.json'), encoding='utf-8') as f:
        act = json.load(f)['act']
    ver = io.open(os.path.join(S, 'VERSION'), encoding='utf-8').read().strip()
    L = ['%s -- tools/standing/v1402.py, THE PLANTED CONTROLS OF (R385)(1)(g) AT %s (%s)' % (act, ver, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())), '']
    o1, l1 = g1()
    o2, l2 = g2()
    L += l1 + [''] + l2 + ['', '### ### **(R385)(1)(g): THE PRE-LOCK DRY`S MOVES %s ; THE CLOSING`S FIGURE %s ; %s**' % (
        'AS WANTED' if o1 else 'NOT AS WANTED', 'AS WANTED' if o2 else 'NOT AS WANTED', 'BOTH AS WANTED' if o1 and o2 else 'NOT BOTH AS WANTED')]
    text = NL.join(L) + NL
    print(text, end='')
    if '--bank' in argv:
        p = os.path.join(D, '%s_repair_controls.txt' % act)
        with open(p + '.tmp', 'wb') as f:
            f.write(text.encode('utf-8'))
        os.replace(p + '.tmp', p)
        print('  WRITTEN data/%s_repair_controls.txt (%d lines)' % (act, text.count(NL)))
    return 0 if o1 and o2 else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
