# -*- coding: utf-8 -*-
"""b818 (R428)(7): THE TABLE FOR THE LAST EDITIONS, banked as data/b818_print_rows.txt after (5) and (6).

One line for each paper's row that cites a name of the list of (4) (data/b818_print_list.json, read from the gated map by the builder's row
reader), by paper, table and label as the map's last column gives the paper and the label (the table's ordinal in the paper read by the
builder's own table reader, build_lean_map.py loaded from its blob at the gated HEAD): the name; the kernel and tag; the print line of this
act's bank (data/b818_axiom_prints.txt) by its line number, or the words NOT PRINTED with the cause; what the row's Status cell says of a
print today; and one disposition:
  TAKES THE PRINT                          the row says nothing of a print, or says there is none, and a print now stands at its tag
  TAKES THE PRINT OVER THE TAG'S SOURCES   SIDE-frobenius's names, banked by (5)(d)
  STANDS                                   the row already says its axioms are in a print, and this act's line agrees with it
  DIFFERS                                  the row names a print or a profile this act's line does not bear out (both printed)
  WAITS                                    not printed
Where one cell speaks of a name other than its row's own, the line says so. The table writes no sentence of a paper. Nothing written but the
bank; nothing fetched.

  python -X utf8 -u tools/b818_rows.py dry | bank
"""
import io
import json
import re
import subprocess
import sys
import types

R = 'D:/relay/'
GD = 'D:/Leveled-Foundations-Safe'
NL = '\n'
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')


def git(repo, *a):
    r = subprocess.run(['git', '-C', repo] + list(a), capture_output=True)
    return r.stdout.decode('utf-8', 'replace') if r.returncode == 0 else None


def main(mode):
    head = git(GD, 'rev-parse', 'HEAD').strip()
    src = git(GD, 'cat-file', '-p', '%s:build_lean_map.py' % head)
    B = types.ModuleType('blm')
    exec(compile(src, 'build_lean_map.py@%s' % head[:8], 'exec'), B.__dict__)
    # ### the table ordinal of each (paper title, label) by the builder's own readers
    where = {}
    for f in sorted(n for n in git(GD, 'ls-tree', '--name-only', head).split(NL) if n.endswith('.md') and n not in B.NOT_PAPERS):
        t = git(GD, 'cat-file', '-p', '%s:%s' % (head, f))
        title = B.title_of(t) or f
        for ti, (_h, trs, _p) in enumerate(B.tables(t), 1):
            for ln, c in trs:
                where.setdefault((title, c[0]), []).append((ti, f, ln))
    J = json.load(io.open(R + 'data/b818_print_list.json', encoding='utf-8'))
    bank = io.open(R + 'data/b818_axiom_prints.txt', encoding='utf-8').read().split(NL)
    line_of = {}
    for i, l in enumerate(bank, 1):
        m = re.match(r'^    (\S+): (.*)$', l)
        if m and m.group(1) not in line_of:
            line_of[m.group(1)] = (i, m.group(2))
    O, rows, disp = [], [], {}
    o = O.append
    o('b818 -- (R428)(7): THE TABLE FOR THE LAST EDITIONS, ONE LINE FOR EACH PAPER`S ROW THAT CITES A NAME OF THE LIST OF (4) (tools/b818_rows.py)')
    o('')
    o('### Each line: the paper | the table (its ordinal in the paper, by the builder`s table reader at the gated HEAD %s) and the label | the name |' % head[:8])
    o('### the kernel and tag | the print line of data/b818_axiom_prints.txt by its line, or NOT PRINTED with the cause | what the row`s Status cell')
    o('### says of a print today | the disposition. The table writes no sentence of a paper: the wording of each Status cell is the navigator`s.')
    o('')
    for n in sorted(J['names'], key=lambda x: (x['kernel'], x['name'])):
        pl = n['places'][0]
        li = line_of.get(n['name'])
        text = li[1] if li else ''
        if not li:
            pr, pv = 'NO LINE IN THE BANK', 'NONE'
        elif text.startswith('NOT PRINTED'):
            pr, pv = 'NOT PRINTED (:%d): %s' % (li[0], text), 'NOT'
        elif 'PRINTED OVER THE TAG`S SOURCES' in text:
            pr, pv = ':%d' % li[0], 'OVER'
        elif text.startswith('axioms '):
            pr, pv = ':%d' % li[0], 'PRINTED'
        else:
            pr, pv = 'UNREAD (:%d)' % li[0], 'NONE'
        for c in n['cites']:
            ws = where.get((c['paper'], c['label']), [])
            tbl = ', '.join('table %d (%s :%d)' % (ti, f, ln) for ti, f, ln in ws) or 'NOT FOUND'
            says, other = c['says'], c['names_other']
            if pv == 'NOT' or pv == 'NONE':
                d = 'WAITS'
            elif pv == 'OVER':
                d = 'TAKES THE PRINT OVER THE TAG`S SOURCES'
            elif says == 'IN THE PRINT' and not other:
                d = 'STANDS'
            elif says == 'IN THE PRINT' and other:
                d = 'DIFFERS'
            else:
                d = 'TAKES THE PRINT'
            note = ' ; THE CELL SPEAKS OF %s, NOT OF ITS ROW`S OWN NAME' % ', '.join(other) if other else ''
            o('  %s | %s, %s | %s | %s %s | %s | THE STATUS SAYS: %s (%s)%s | %s' % (
                c['paper'], tbl, c['label'], n['name'], n['kernel'], pl['tag'], pr, says, c['status'][:160], note, d))
            disp[d] = disp.get(d, 0) + 1
            rows.append(dict(paper=c['paper'], label=c['label'], table=ws, name=n['name'], kernel=n['kernel'], tag=pl['tag'], print=pr, says=says,
                             other=other, disposition=d))
    o('')
    o('## THE ROWS BY DISPOSITION: %s' % ' ; '.join('%s %d' % kv for kv in sorted(disp.items())))
    for d in ('DIFFERS', 'WAITS'):
        for r in rows:
            if r['disposition'] == d:
                o('  %s: %s, %s (%s) -- %s' % (d, r['paper'], r['label'], r['name'], r['print'] if d == 'WAITS' else 'the cell speaks of %s' % ', '.join(r['other'])))
    o('### ### **b818 THE TABLE FOR THE LAST EDITIONS: ROWS %d ; %s.**' % (len(rows), ' ; '.join('%s %d' % kv for kv in sorted(disp.items()))))
    text = NL.join(O) + NL
    print(text)
    if mode == 'bank':
        with io.open(R + 'data/b818_print_rows.txt', 'x', encoding='utf-8', newline='\n') as f:
            f.write(text)
        print('written data/b818_print_rows.txt')
    return 0


if __name__ == '__main__':
    if sys.argv[1:] not in (['dry'], ['bank']):
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
