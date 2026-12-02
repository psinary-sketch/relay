# -*- coding: utf-8 -*-
"""build_paper_map.py -- THE MAP BETWEEN PAPERS of the gated repository of keystones, (S)(4)(ii): one row for each pointer from a paper
inside to another paper, with the citing paper and section, the paper pointed to, and the sentence; a pointer to a paper not inside is
printed as outward. Rebuilt whole at each entry; no hand edits the map.

  python -X utf8 -I build_paper_map.py build --papers <folder> [--out <file>]     build, print the counts and the yield, write the map
  python -X utf8 -I build_paper_map.py check --papers <folder>                    the same, writing nothing
  python -X utf8 -I build_paper_map.py controls                                   the planted controls, each naming what it plants

A pointer is a title set in italics (*Title*): an italic span of two words or more whose words of four letters or more are capitalised.
It points inward where it is a title of a paper inside, whole or before its colon, and outward otherwise; a paper's pointer to itself is
not a row. The count of rows is read again by a second method (the lines split at their asterisks) and the two printed. Standard library
alone; carried into the gated repository byte for byte and committed there before its run there.
"""
import io
import os
import re
import sys

NL = '\n'
NOT_PAPERS = ('MAP_OF_LEAN.md', 'MAP_BETWEEN_PAPERS.md', 'README.md', 'GATE.md')
OUT = 'MAP_BETWEEN_PAPERS.md'
ITAL_RX = re.compile(r'(?<![*\w])\*(?!\*)([^*\n]+?)\*(?![*\w])')
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')


def title_of(text):
    for l in text.split(NL):
        if l.startswith('# '):
            return l[2:].strip()
    return None


def norm(s):
    return re.sub(r'\s+', ' ', s.replace('’', "'")).strip().rstrip('.,;:').lower()


def title_like(span):
    """two words or more, the first capitalised, and every word of four letters or more capitalised (or not a letter)."""
    w = re.findall(r"[^\s]+", span.strip())
    if len(w) < 2 or not w[0][:1].isupper():
        return False
    return all(x[:1].isupper() or not x[:1].isalpha() or len(re.sub(r'\W', '', x)) < 4 for x in w)


def prep(line):
    """the line as both methods read it: a title in bold italics (***X***) read as italics, and an asterisk standing alone between
    spaces (a product, f * g) read as no mark."""
    return re.sub(r'\*\*\*([^*\n]+?)\*\*\*', r'*\1*', line).replace(' * ', ' ∗ ')


def spans_regex(line):
    return [m.group(1) for m in ITAL_RX.finditer(line)]


def spans_split(line):
    """the second method: the line with its bold marks removed, split at single asterisks, the odd pieces italic."""
    s = line.replace('**', '\x00')
    parts = s.split('*')
    if len(parts) % 2 == 0:
        parts = parts[:-1]
    return [p.replace('\x00', '**') for p in parts[1::2] if p and not p.startswith(' ') and not p.endswith(' ')]


def sentence_of(line, span):
    """the table cell holding the span where the line is a table row, else the sentence of the line holding it."""
    if line.lstrip().startswith('|'):
        for c in re.split(r'(?<!\\)\|', line):
            if '*' + span + '*' in c:
                return c.strip()
    i = line.find('*' + span + '*')
    a = max(line.rfind('. ', 0, i), line.rfind('? ', 0, i), line.rfind('! ', 0, i))
    a = 0 if a < 0 else a + 2
    ends = [x for x in (line.find('. ', i + len(span) + 2), line.find('? ', i + len(span) + 2)) if x >= 0]
    z = min(ends) + 1 if ends else len(line)
    return line[a:z].strip()


def papers_in(folder):
    out = []
    for f in sorted(os.listdir(folder)):
        if f.endswith('.md') and f not in NOT_PAPERS:
            t = io.open(os.path.join(folder, f), encoding='utf-8').read()
            out.append((f, title_of(t) or f, t))
    return out


def build(papers):
    """(rows [(citing title, section, pointed title or None, span, sentence)], counts)."""
    keys = {}
    for _f, t, _x in papers:
        keys[norm(t)] = t
        if ':' in t:
            keys[norm(t.split(':')[0])] = t
    rows = []
    n_ital = n_like = second = 0
    for _f, title, text in papers:
        sec = '(the head)'
        for l in text.split(NL):
            if re.match(r'^#{1,6} ', l):
                sec = l.lstrip('#').strip()
                continue
            p = prep(l)
            sp = spans_regex(p)
            n_ital += len(sp)
            for s in sp:
                if not title_like(s):
                    continue
                n_like += 1
                to = keys.get(norm(s))
                if to == title:
                    continue
                rows.append((title, sec, to, s, sentence_of(l, s)))
            second += sum(1 for s in spans_split(p) if title_like(s) and keys.get(norm(s)) != title)
    counts = dict(papers=len(papers), italics=n_ital, title_like=n_like, rows=len(rows), inward=sum(1 for r in rows if r[2]),
                  outward=sum(1 for r in rows if not r[2]), second=second)
    return rows, counts


def cell(s, n=400):
    s = s.replace('\\|', '|').replace('|', '\\|')
    return s if len(s) <= n else s[:n - 1] + '…'


def render(rows, counts):
    L = ['# The Map between Papers', '',
         'Generated whole by `tools/build_paper_map.py` from the papers in this repository; no hand edits this file. One row for each '
         'pointer from a paper inside to another paper, a title set in italics; a pointer to a paper not inside is marked outward.', '',
         'Papers %d ; pointers %d, inward %d, outward %d.' % (counts['papers'], counts['rows'], counts['inward'], counts['outward']), '',
         '| Citing paper | Section | Paper pointed to | Sentence |', '|---|---|---|---|']
    for t, s, to, sp, sent in sorted(rows, key=lambda r: (r[0], r[1], r[2] or '~', r[4])):
        L.append('| *%s* | %s | %s | %s |' % (t, cell(s, 120), '*%s*' % to if to else 'outward: *%s*' % sp, cell(sent)))
    return NL.join(L) + NL


def run(folder, out, write):
    rows, c = build(papers_in(folder))
    agree = c['rows'] == c['second']
    print('  the yield: italic spans %d ; title-like %d ; rows %d (inward %d, outward %d) ; by a second method %d' % (
        c['italics'], c['title_like'], c['rows'], c['inward'], c['outward'], c['second']))
    v = '### ### **THE MAP BETWEEN PAPERS: PAPERS %d ; POINTERS %d, INWARD %d, OUTWARD %d ; BY A SECOND METHOD %d, %s ; %s.**' % (
        c['papers'], c['rows'], c['inward'], c['outward'], c['second'], 'EQUAL' if agree else 'DIFFER',
        'WRITTEN' if write and agree else 'NOT WRITTEN')
    if write and agree:
        with io.open(out, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(render(rows, c))
    print(v)
    return 0 if agree else 1


def controls():
    cases = []

    def case(w, f):
        try:
            v = bool(f())
        except Exception as e:      # noqa: BLE001 -- a control that raises reads NOT AS WANTED with its reason
            v, w = False, w + ' [raised %s]' % type(e).__name__
        cases.append((w, v))
    a = ('# Paper Alpha: The First\n\n## 1. The Result\n\nAs *Paper Beta of the Line* shows, it holds. The case of *Paper Alpha* is '
         'its own. See *A Planted Title Nobody Carries* too. This is *not* a title.\n\n| X | in *Paper Beta of the Line*, §2 |\n')
    b = '# Paper Beta of the Line\n\n## 2. A Section\n\nThe text cites *Paper Alpha: The First* here.\n'
    rows, c = build([('a.md', title_of(a), a), ('b.md', title_of(b), b)])
    by = dict(((r[0], r[3]), r) for r in rows)
    case('a pointer to a title inside is inward, with its section',
         lambda: by[('Paper Alpha: The First', 'Paper Beta of the Line')][1:3] == ('1. The Result', 'Paper Beta of the Line'))
    case('a planted pointer to a title no paper inside carries is printed as outward',
         lambda: by[('Paper Alpha: The First', 'A Planted Title Nobody Carries')][2] is None)
    case('a pointer by the title before its colon is inward', lambda: by[('Paper Beta of the Line', 'Paper Alpha: The First')][2] ==
         'Paper Alpha: The First' and ('Paper Alpha: The First', 'Paper Alpha') not in by)
    case('a paper`s pointer to itself is not a row, and emphasis is not a pointer',
         lambda: all(r[3] not in ('Paper Alpha', 'not') for r in rows))
    case('a pointer in a table row gives its cell as the sentence',
         lambda: [r[4] for r in rows if r[4].startswith('in *Paper Beta')] == ['in *Paper Beta of the Line*, §2'])
    case('the sentence of a pointer in prose is its own sentence',
         lambda: by[('Paper Alpha: The First', 'A Planted Title Nobody Carries')][4] == 'See *A Planted Title Nobody Carries* too.')
    case('the count by a second method equals the rows', lambda: c['rows'] == c['second'] == 4)
    case('bold text is not read as italics by either method',
         lambda: spans_regex('a **Bold Title Here** b') == [] and spans_split('a **Bold Title Here** b') == [])
    case('a cell`s pipe escaped in the rendered row', lambda: cell('a | b') == 'a \\| b' and cell('a \\| b') == 'a \\| b')
    c3 = '# Paper Gamma\n\n- ***Paper Beta of the Line*** compares two things.\n\nnon-negative on every f * g, and (*Paper Beta of the Line*, §2).\n'
    r3, k3 = build([('a.md', title_of(a), a), ('b.md', title_of(b), b), ('c.md', 'Paper Gamma', c3)])
    g3 = [r for r in r3 if r[0] == 'Paper Gamma']
    case('a title in bold italics is a pointer, read by both methods',
         lambda: [r[2] for r in g3].count('Paper Beta of the Line') == 2 and k3['rows'] == k3['second'])
    case('a product`s asterisk between spaces is no mark for either method',
         lambda: spans_split(prep('every f * g, and (*Paper Beta of the Line*, §2).')) == ['Paper Beta of the Line'] and
         spans_regex(prep('every f * g, and (*Paper Beta of the Line*, §2).')) == ['Paper Beta of the Line'])
    ok = 0
    for i, (w, v) in enumerate(cases, 1):
        ok += v
        print('  (%d) %-100s %s' % (i, w, 'AS WANTED' if v else 'NOT AS WANTED'))
    print('### ### **THE PAPER MAP BUILDER`S CONTROLS: %d OF %d AS WANTED.**' % (ok, len(cases)))
    return 0 if ok == len(cases) else 1


def main(argv):
    def opt(n):
        return argv[argv.index(n) + 1] if n in argv and argv.index(n) + 1 < len(argv) else None
    if argv[:1] == ['controls']:
        return controls()
    if argv[:1] in (['build'], ['check']) and opt('--papers'):
        return run(opt('--papers'), opt('--out') or os.path.join(opt('--papers'), OUT), argv[0] == 'build')
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
