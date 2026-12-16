# -*- coding: utf-8 -*-
"""b819 (R429)(7): THE ROW OF THE TABLE, banked as data/b819_print_rows.txt after (5). Carried from tools/b818_rows.py by (R429)(2)(cu)
("the table's tool"): the one row b818's table gives as WAITS (data/b818_print_rows.txt :30), set again in b818's form from this act's line
(data/b819_axiom_prints.txt), with its disposition, TAKES THE PRINT, DIFFERS or WAITS, by b818's rule:
  TAKES THE PRINT   the row says nothing of a print, or says there is none, and a print now stands at its tag
  STANDS            the row already says its axioms are in a print, and this act's line agrees with it
  DIFFERS           the row names a print or a profile this act's line does not bear out (both printed)
  WAITS             not printed
and beneath it the foot of the whole table as it now stands: the 37 other rows counted from b818's bank by disposition and not rewritten,
with this row's disposition beside them. The row is read from b818's list of (R428)(4) (data/b818_print_list.json) and its table by the
builder's own table reader (build_lean_map.py loaded from its blob at the gated HEAD), as b818's tool read it. The table writes no sentence of
a paper. Nothing written but the bank; nothing fetched.

  python -X utf8 -u tools/b819_rows.py dry | bank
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
NAME = 'SIDEGRHTransfer.grh_structural_exhaustiveness_proved'   # ### (R429)(4): the one name
B818_ROW = 30                                                   # ### (R429)(7): data/b818_print_rows.txt :30
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')


def git(repo, *a):
    r = subprocess.run(['git', '-C', repo] + list(a), capture_output=True)
    return r.stdout.decode('utf-8', 'replace') if r.returncode == 0 else None


def b818_rows():
    """the rows of b818's table, each (line number, disposition, the line), read from data/b818_print_rows.txt: a row opens two spaces and
    holds the name's field; its disposition is its last field."""
    lines = io.open(R + 'data/b818_print_rows.txt', encoding='utf-8').read().split(NL)
    out = []
    for i, l in enumerate(lines, 1):
        if l.startswith('  ') and not l.startswith('   ') and l.count(' | ') >= 6:
            out.append((i, l.rsplit(' | ', 1)[1].strip(), l))
    return out


def main(mode):
    head = git(GD, 'rev-parse', 'HEAD').strip()
    src = git(GD, 'cat-file', '-p', '%s:build_lean_map.py' % head)
    B = types.ModuleType('blm')
    exec(compile(src, 'build_lean_map.py@%s' % head[:8], 'exec'), B.__dict__)
    where = {}
    for f in sorted(n for n in git(GD, 'ls-tree', '--name-only', head).split(NL) if n.endswith('.md') and n not in B.NOT_PAPERS):
        t = git(GD, 'cat-file', '-p', '%s:%s' % (head, f))
        title = B.title_of(t) or f
        for ti, (_h, trs, _p) in enumerate(B.tables(t), 1):
            for ln, c in trs:
                where.setdefault((title, c[0]), []).append((ti, f, ln))
    J = json.load(io.open(R + 'data/b818_print_list.json', encoding='utf-8'))
    bank = io.open(R + 'data/b819_axiom_prints.txt', encoding='utf-8').read().split(NL)
    li = None
    for i, l in enumerate(bank, 1):
        m = re.match(r'^    (\S+): (.*)$', l)
        if m and m.group(1) == NAME:
            li = (i, m.group(2))
            break
    old = b818_rows()
    o818 = [x for x in old if x[0] == B818_ROW]
    others = [x for x in old if x[0] != B818_ROW]
    O, rows, disp = [], [], {}
    o = O.append
    o('b819 -- (R429)(7): THE ROW OF THE TABLE SET AGAIN, AND THE FOOT OF THE WHOLE TABLE (tools/b819_rows.py)')
    o('')
    o('### The one row b818`s table gives as WAITS (data/b818_print_rows.txt :%d), set again in b818`s form from data/b819_axiom_prints.txt:' % B818_ROW)
    o('### the paper | the table (its ordinal in the paper, by the builder`s table reader at the gated HEAD %s) and the label | the name |' % head[:8])
    o('### the kernel and tag | the print line by its line, or NOT PRINTED with the cause | what the row`s Status cell says of a print today |')
    o('### the disposition. b818`s table stands as pushed and is not rewritten. The table writes no sentence of a paper.')
    o('')
    o('## b818`S ROW, AS BANKED (data/b818_print_rows.txt :%d):' % B818_ROW)
    o(o818[0][2] if o818 else '  NOT FOUND')
    o('')
    o('## THE ROW SET AGAIN:')
    names = [n for n in J['names'] if n['name'] == NAME]
    text = li[1] if li else ''
    if not li:
        pr, pv = 'NO LINE IN THE BANK', 'NONE'
    elif text.startswith('NOT PRINTED'):
        pr, pv = 'NOT PRINTED (data/b819_axiom_prints.txt :%d): %s' % (li[0], text), 'NOT'
    elif text.startswith('axioms '):
        pr, pv = 'data/b819_axiom_prints.txt :%d' % li[0], 'PRINTED'
    else:
        pr, pv = 'UNREAD (:%d)' % li[0], 'NONE'
    for n in names:
        pl = n['places'][0]
        for c in n['cites']:
            ws = where.get((c['paper'], c['label']), [])
            tbl = ', '.join('table %d (%s :%d)' % (ti, f, ln) for ti, f, ln in ws) or 'NOT FOUND'
            says, other = c['says'], c['names_other']
            if pv in ('NOT', 'NONE'):
                d = 'WAITS'
            elif says == 'IN THE PRINT' and not other:
                d = 'STANDS'
            elif says == 'IN THE PRINT' and other:
                d = 'DIFFERS'
            else:
                d = 'TAKES THE PRINT'
            note = ' ; THE CELL SPEAKS OF %s, NOT OF ITS ROW`S OWN NAME' % ', '.join(other) if other else ''
            o('  %s | %s, %s | %s | %s %s | %s | THE STATUS SAYS: %s (%s)%s | %s' % (
                c['paper'], tbl, c['label'], n['name'], n['kernel'], pl['tag'], pr, says, c['status'][:160], note, d))
            rows.append(dict(paper=c['paper'], label=c['label'], disposition=d))
    o('  THE LINE IT TAKES: %s' % ('%s: %s' % (NAME, text) if li else 'NONE'))
    o('')
    for _i, d, _l in others:
        disp[d] = disp.get(d, 0) + 1
    od = dict(disp)
    for r in rows:
        disp[r['disposition']] = disp.get(r['disposition'], 0) + 1
    o('## THE OTHER ROWS OF b818`S TABLE, COUNTED BY DISPOSITION AND NOT REWRITTEN (%d): %s' % (len(others), ' ; '.join('%s %d' % kv for kv in sorted(od.items()))))
    o('## THIS ROW: %s' % ' ; '.join('%s, %s: %s' % (r['paper'][:40], r['label'], r['disposition']) for r in rows))
    o('### ### **b819 THE TABLE AS IT NOW STANDS: ROWS %d ; %s.**' % (len(others) + len(rows), ' ; '.join('%s %d' % kv for kv in sorted(disp.items()))))
    out = NL.join(O) + NL
    print(out)
    ok = len(rows) == 1 and len(others) == 37 and bool(o818)
    print('### THE CHECKS: this row 1 -- %s ; the other rows 37 -- %s (%d) ; b818`s row :%d found -- %s' % (
        len(rows) == 1, len(others) == 37, len(others), B818_ROW, bool(o818)))
    if mode == 'bank':
        if not ok:
            sys.exit('### NOT WRITTEN: a check above reads False')
        with io.open(R + 'data/b819_print_rows.txt', 'x', encoding='utf-8', newline='\n') as f:
            f.write(out)
        print('written data/b819_print_rows.txt')
    return 0


if __name__ == '__main__':
    if sys.argv[1:] not in (['dry'], ['bank']):
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
