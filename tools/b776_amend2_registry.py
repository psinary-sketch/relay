# -*- coding: utf-8 -*-
"""tools/b776_amend2_registry.py -- b776, AMENDMENT 2 TO (R386) WITH (4)(e): ONE REGISTRY BLOCK FOR THE BOOK'S v6.1 COMPOSED AGAIN WITH
A2.1 AND A2.2 AND WRITTEN IN ITS PLACE, appended at the file's end in the form of amendment 1's block (REGISTRY.md :1971-:1985 at the papers'
a4c8c772, written by tools/b776_amend1_registry.py); no row above edited, (4)(e)'s block for edition [1] (:1843-:1855), which names the first
composition's digest, standing as written. Written by the Write tool and committed before its run.

  python -X utf8 -u tools/b776_amend2_registry.py dry      the block and the controls printed; nothing written
  python -X utf8 -u tools/b776_amend2_registry.py write    the same; then REGISTRY.md's working file written, read back

Its words: the seat's reading, as for amendment 1 (data/b776_misses.txt (15)), that (4)(e)'s block for the edition holds a digest the edition
no longer has; the amendment names no REGISTRY line (data/b776_misses.txt (21)).
"""
import hashlib
import io
import json
import os
import re
import subprocess
import sys

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
sys.path.insert(0, T)
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b776_worklist as K            # noqa: E402
import b776_control_edition as CE    # noqa: E402

NL = '\n'
REG = 'REGISTRY.md'
ED = 'day1/A_Place_to_Stand_v6_1.md'
AJSON = os.path.join(RELAY, 'data', 'b776_amend2.json')
OLD_MARK = '<!-- b776 (R386)(4)(e) ROW UPDATE, 2026-12-03, EDITION [1] -->'
A1_MARK = '<!-- b776 AMENDMENT 1 TO (R386), ROW UPDATE, 2026-12-03, EDITION [3] COMPOSED AGAIN -->'
MARK = '<!-- b776 AMENDMENT 2 TO (R386), ROW UPDATE, 2026-12-03, EDITION [1] COMPOSED AGAIN -->'
TAIL = '*Appended by b776. No row above is edited. Nothing deposits.*'
ROW_OPEN = '| `REGISTRY.md:83` | d1-1 |'
OLD_KEYS = "**Keys of part 2 applied:** 110 of 110; the edition at part 2's sha256, opening 95784a6aae3ccfd5"
TABLE_HEAD = ('| row | ID | File and Version cells as they stand | the source the edition is written from | the edition: version and file | '
              'the edition\'s title | the edition\'s version line |')
POSSESSIVE = re.compile(r'[A-Za-z0-9]`s\b|[a-z]s` [a-z]')


def sha(b):
    return hashlib.sha256(b).hexdigest()


def git(*a):
    return subprocess.run(['git', '-C', K.PP] + list(a), capture_output=True)


def block(row, am, pk):
    return [MARK, '',
            '## Row update — 2026-12-03 (d1-1; b776, under amendment 2 to the author\'s ruling `(R386)`: the edition composed again and written '
            'in its place; fold into its table at next hand edit)', '',
            'Appended; **no row above is edited**, the block for edition [1] above standing as written. The book\'s v6.1, written under `(R386)`(4) '
            'by part 2, is composed again from its source v6.0 by part 2 and the amendment\'s keys A2.1 and A2.2 and written in its place '
            '(papers `%s`); v6.0 is not edited. Bank: relay `data/b776_amend2.txt` and `.json`.' % pk, '',
            TABLE_HEAD, '|:--|:--|:--|:--|:--|:--|:--|', row, '',
            '**Keys applied:** %d of %d, part 2\'s %d and amendment 2\'s A2.1 and A2.2; the edition\'s sha256 opens %s, equal to the amendment\'s '
            'expected composition (%d bytes), beside the first composition\'s %s, part 2\'s.' % (
                am['part2_keys'] + 2, am['part2_keys'] + 2, am['part2_keys'], am['comp_sha'][:16], am['comp_bytes'], am['previous_sha'][:16]), '',
            MARK, '', TAIL]


def run(mode):
    am = json.load(io.open(AJSON, encoding='utf-8'))
    head = git('rev-parse', 'HEAD').stdout.decode().strip()
    # ### the papers' commit that wrote v6.1 composed again: the last commit touching it, read from the log, never typed
    pk = git('log', '-1', '--format=%h', '--abbrev=8', '--', ED).stdout.decode().strip()
    base_b = git('show', 'HEAD:%s' % REG).stdout
    work_b = open(os.path.join(K.PP, REG), 'rb').read()
    ed_b = git('show', 'HEAD:%s' % ED).stdout
    ed_w = open(os.path.join(K.PP, *ED.split('/')), 'rb').read()
    base = base_b.decode('utf-8')
    BL = base.split(NL)
    rows_all = [l for l in BL if l.startswith(ROW_OPEN)]
    rows = [l for l in rows_all if '`%s`' % ED in l]
    keys_line = [l for l in BL if l.startswith(OLD_KEYS)]
    B = block(rows[0] if rows else '', am, pk)
    new = base + NL + NL.join(B) + NL
    new_b = new.encode('utf-8')
    ctl = [('the amendment`s bank: v6.1 written at its expected composition, %d bytes, %s' % (am.get('comp_bytes', 0), am.get('comp_sha', '')[:16]),
            am.get('written') is True and am.get('equal') is True and am.get('edition') == ED and am.get('part2_keys') == 110),
           ('v6.1 at the papers` HEAD %s and its working file equal, at the amendment`s digest ; its last commit %s' % (head[:8], pk),
            ed_b == ed_w and sha(ed_b) == am.get('comp_sha') and len(ed_b) == am.get('comp_bytes') and bool(pk)),
           ('REGISTRY.md`s working file equal to its blob at HEAD, no CR, its last line the appended blocks` tail', base_b == work_b and b'\r' not in base_b
            and base.rstrip(NL).split(NL)[-1] == TAIL and base.endswith(NL)),
           ('the block for edition [1] standing, its two markers, its keys line naming 95784a6aae3ccfd5 ; amendment 1`s block standing, its two markers',
            base.count(OLD_MARK) == 2 and len(keys_line) == 1 and base.count(A1_MARK) == 2),
           ('the row lines of d1-1`s updates: %d naming v6.1, the block for edition [1]`s' % len(rows), len(rows) == 1),
           ('this block`s marker absent before', MARK not in base),
           ('the new file the old with the block appended, nothing above it changed', new_b.startswith(base_b)),
           ('the block`s lines: backticks paired on each, no backtick possessive', all(l.count('`') % 2 == 0 and not POSSESSIVE.search(l) for l in B)),
           ('check 29`s reader on the new text unchanged: %s' % CE.edition(new), CE.edition(new) == CE.edition(base))]
    ok = all(v for _w, v in ctl)
    print('b776 -- AMENDMENT 2 TO (R386) WITH (4)(e): ONE REGISTRY BLOCK FOR THE BOOK`S v6.1 COMPOSED AGAIN (the papers` HEAD %s)' % head[:8])
    for w, v in ctl:
        print('  %-150s %s' % (w, 'AS WANTED' if v else 'NOT AS WANTED'))
    print('## THE BLOCK, appended after REGISTRY.md :%d' % base.count(NL))
    for l in B:
        print('    ' + l)
    print('### ### **THE REGISTRY BLOCK: %d LINES ; REGISTRY.md %d TO %d LINES ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
        len(B) + 1, base.count(NL), new.count(NL), sum(1 for _w, v in ctl if v), len(ctl),
        ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD, NOTHING WRITTEN'))
    if mode == 'dry' or not ok:
        return 0 if ok else 1
    with open(os.path.join(K.PP, REG), 'wb') as f:
        f.write(new_b)
    back = open(os.path.join(K.PP, REG), 'rb').read()
    print('  written REGISTRY.md: %d bytes, sha256 %s, read back %s' % (len(back), sha(back)[:16], 'EQUAL' if back == new_b else 'DIFFERS'))
    return 0 if back == new_b else 1


if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1] not in ('dry', 'write'):
        sys.exit(__doc__)
    sys.exit(run(sys.argv[1]))
