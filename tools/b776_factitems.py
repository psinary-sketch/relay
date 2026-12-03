# -*- coding: utf-8 -*-
"""tools/b776_factitems.py -- b776, (R386)(6)(c) AND THE AUTHOR'S WORDS ON QUESTIONS 4 AND 5: THE FIVE FACT ITEMS THE WORDS GIVE FOR A PAPER'S
NEXT EDITION ENTERED AS FACT ITEM LINES OF OPEN_TRAILS, in the form (7)'s fact item lines took at this act (OPEN_TRAILS :20327-:20343 at the
papers' 7b6a38e2, written by tools/b776_ledgers.py), each after a blank line at the file's end; no line above edited. Written by the Write tool
and committed before its run.

  python -X utf8 -u tools/b776_factitems.py dry      the lines and the controls printed; nothing written
  python -X utf8 -u tools/b776_factitems.py write    the same; then OPEN_TRAILS.md's working file written, read back

The words, each quoted from the words bank at its line and found there once: question 4 (data/b776_author_words_preseal.txt :35, :36), two
items for the control paper's next edition; question 5 (:51), three items for A Place to Stand's next edition, its line numbers those of v6.1
as amendment 2 composed it. The seat's reading that the words' fact items are carried as OPEN_TRAILS lines: data/b776_misses.txt (22).
"""
import io
import os
import re
import subprocess
import sys

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b776_worklist as K   # noqa: E402
import b776_gate as GT      # noqa: E402
import orders as O          # noqa: E402

NL = '\n'
OT = 'OPEN_TRAILS.md'
WB = 'data/b776_author_words_preseal.txt'
CTRL = ('phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_v1_1.md', 'The Epstein Control Object at Discriminant −23')
BOOK = ('day1/A_Place_to_Stand_v6_1.md', 'A Place to Stand')
Q4 = ('Misses entry (17) stands. The paper\'s Watkins line lists the parts read at b755; this act read the introduction '
      '(data/b776_watkins_read.txt), where the classification for class number 2 is credited. A fact item for the paper\'s next edition: the '
      'line reads "Read at its abstract, introduction, Table 4 and references."')
Q4B = ('A fact item from the sweep for the paper\'s next edition: its glossary\'s Configuration is set beside the criterion paper\'s, so that the '
       'two read as one definition. It does not hold back entry.')
Q5 = ('the passage on the companions as pairs and on the supplements (:41 to :54) is re-cut after the six companions are read whole',
      ':821 says 165 years where the arithmetic gives 167',
      'the glossary\'s shared terms are set beside the two papers inside')
Q5_HEAD = 'Three fact items for the book\'s next edition: '
# ### (paper, title, question, words-bank line, the words)
ITEMS = [(CTRL, 4, 35, Q4), (CTRL, 4, 36, Q4B)] + [(BOOK, 5, 51, q) for q in Q5]
POSSESSIVE = re.compile(r'[A-Za-z0-9]`s\b|[a-z]s` [a-z]')


def git(*a):
    return subprocess.run(['git', '-C', K.PP] + list(a), capture_output=True)


def line(it):
    (path, title), q, n, words = it
    return ('A FACT ITEM FOR THE NEXT EDITION OF %s, entered at b776 under `(R386)`(6)(c), the author\'s word on question %d as written (relay '
            '`%s` :%d)%s: FACT ITEM, %s: %s' % (path, q, WB, n, ', its line numbers those of that edition as amendment 2 to `(R386)` composed it'
                                                  if path == BOOK[0] else '', title, words))


def ok_line(l):
    return l.count('`') % 2 == 0 and not POSSESSIVE.search(l) and '\r' not in l and NL not in l


def opens(L):
    rs = O.read(L)
    return len(rs), sum(1 for _n, r in rs if r.get('status') == 'OPEN')


def run(mode):
    head = git('rev-parse', 'HEAD').stdout.decode().strip()
    base_b = git('show', 'HEAD:%s' % OT).stdout
    work_b = open(os.path.join(K.PP, OT), 'rb').read()
    base = base_b.decode('utf-8')
    WL = io.open(os.path.join(RELAY, WB), encoding='utf-8').read().split(NL)
    W = NL.join(WL)
    lines = [line(it) for it in ITEMS]
    new = base + ''.join(NL + l + NL for l in lines)
    new_b = new.encode('utf-8')
    eds = [git('cat-file', '-e', 'HEAD:%s' % p).returncode == 0 for p in (CTRL[0], BOOK[0])]
    r0, r1 = opens(base.split(NL)), opens(new.split(NL))
    planted = line((CTRL, 4, 35, 'the paper`s line'))
    ctl = [('OPEN_TRAILS.md`s working file equal to its blob at the papers` HEAD %s, no CR, its last character a line feed' % head[:8],
            base_b == work_b and b'\r' not in base_b and base.endswith(NL)),
           ('each item`s words found once in the words bank, at the line it cites (:35, :36, :51)',
            all(W.count(it[3]) == 1 and it[3] in WL[it[2] - 1] for it in ITEMS) and WL[50].count(Q5_HEAD) == 1),
           ('each item`s edition at the papers` HEAD: %s' % ', '.join(p for p, _t in (CTRL, BOOK)), all(eds)),
           ('the new file the old with %d lines appended, each after a blank line, nothing above changed' % len(lines),
            new_b.startswith(base_b) and new.count(NL) - base.count(NL) == 2 * len(lines)),
           ('each line: backticks paired, no backtick possessive, one line', all(ok_line(l) for l in lines)),
           ('PLANTED: a line with a backtick possessive refused by the line check', not ok_line(planted)),
           ('the roster read by tools/standing/orders.py unchanged: %d orders, %d OPEN, before and after' % r0, r0 == r1),
           ('the identifier scan over the lines added: none', not GT.ids_hit(NL.join(lines)))]
    ok = all(v for _w, v in ctl)
    print('b776 -- THE FIVE FACT ITEMS OF THE AUTHOR`S WORDS ON QUESTIONS 4 AND 5, ENTERED AS OPEN_TRAILS LINES (the papers` HEAD %s)' % head[:8])
    for w, v in ctl:
        print('  %-150s %s' % (w, 'AS WANTED' if v else 'NOT AS WANTED'))
    print('## THE LINES, appended after OPEN_TRAILS.md :%d' % base.count(NL))
    for i, l in enumerate(lines):
        print('    :%d %s' % (base.count(NL) + 2 * (i + 1), l))
    print('### ### **THE FACT ITEMS: %d LINES (THE CONTROL PAPER 2, A PLACE TO STAND 3) ; OPEN_TRAILS.md %d TO %d LINES ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
        len(lines), base.count(NL), new.count(NL), sum(1 for _w, v in ctl if v), len(ctl),
        ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD, NOTHING WRITTEN'))
    if mode == 'dry' or not ok:
        return 0 if ok else 1
    with open(os.path.join(K.PP, OT), 'wb') as f:
        f.write(new_b)
    back = open(os.path.join(K.PP, OT), 'rb').read()
    import hashlib
    print('  written OPEN_TRAILS.md: %d bytes, sha256 %s, read back %s' % (len(back), hashlib.sha256(back).hexdigest()[:16],
                                                                          'EQUAL' if back == new_b else 'DIFFERS'))
    return 0 if back == new_b else 1


if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1] not in ('dry', 'write'):
        sys.exit(__doc__)
    sys.exit(run(sys.argv[1]))
