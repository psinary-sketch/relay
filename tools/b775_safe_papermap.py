# -*- coding: utf-8 -*-
"""build_paper_map.py -- THE MAP BETWEEN PAPERS of the gated repository of keystones, (S)(4)(ii): one row for each pointer from a paper
inside to another paper, with the citing paper and section, the paper pointed to, and the sentence; a pointer to a paper not inside is
printed as outward. Rebuilt whole at each entry; no hand edits the map.

  python -X utf8 -I build_paper_map.py build --papers <folder> [--out <file>]     build, print the counts and the yield, write the map
  python -X utf8 -I build_paper_map.py check --papers <folder> [--list]           the same, writing nothing; --list prints the short forms
  python -X utf8 -I build_paper_map.py controls                                   the planted controls, each naming what it plants

WHAT A POINTER IS. In the body, a title set in italics (*Title*, or ***Title***): an italic span of two words or more whose words of four
letters or more are capitalised, and which is not a run-in head (a span opening its line and ending at a stop or a colon), a line of
its own, or a step's or a statement's name (Step, Theorem, Lemma, ..., End of), unless it names a paper inside. In a section of
references, each entry is one pointer to the one work it names, so that a journal's name in italics is no pointer of its own; a line
wholly in italics there is no entry. A pointer is inward where it names a paper inside: its whole title, the title before its colon or
question mark, or a short form, the opening words of one title and of no other, marked as a short form; case and dashes folded. Any
other pointer is outward, a title no paper inside carries among them; a paper's pointer to itself is not a row. The rows are counted
again by a second method (the spans split at their asterisks, the sections split at their headings) and the two printed; the map is
written only where they agree. Standard library alone; carried into the gated repository byte for byte and committed there before its
run there.
"""
import io
import os
import re
import sys

NL = '\n'
NOT_PAPERS = ('MAP_OF_LEAN.md', 'MAP_BETWEEN_PAPERS.md', 'README.md', 'GATE.md')
OUT = 'MAP_BETWEEN_PAPERS.md'
ITAL_RX = re.compile(r'(?<![*\w])\*(?!\*)([^*\n]+?)\*(?![*\w])')
HEAD_RX = re.compile(r'^#{1,6} ')
REF_RX = re.compile(r'^#{1,6}\s+(?:[0-9IVX]+\.?\s+)?(?:References|Bibliography)\b', re.I)
STEP_RX = re.compile(r'^(?:Step|Theorem|Lemma|Proposition|Corollary|Claim|Case|Definition|Remark|Example|Proof|End of)\b')
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')


def title_of(text):
    for l in text.split(NL):
        if l.startswith('# '):
            return l[2:].strip()
    return None


def fold(s):
    s = s.replace('−', '-').replace('–', '-').replace('—', '-').replace('’', "'").replace('‘', "'")
    return re.sub(r'\s+', ' ', s).strip().rstrip('.,;').strip().lower()


def bare(s):
    return s[4:] if s.startswith('the ') else s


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
    return [(m.group(1), m.start(), m.end()) for m in ITAL_RX.finditer(line)]


def spans_split(line):
    """the second method: the line with its bold marks removed, split at single asterisks, the odd pieces italic, each with the text
    before and after it."""
    s = line.replace('**', '\x00')
    parts = s.split('*')
    if len(parts) % 2 == 0:
        parts = parts[:-1]
    out = []
    for k in range(1, len(parts), 2):
        p = parts[k]
        if p and not p.startswith(' ') and not p.endswith(' '):
            out.append((p.replace('\x00', '**'), '*'.join(parts[:k]).replace('\x00', '**'), '*'.join(parts[k + 1:]).replace('\x00', '**')))
    return out


class Titles(object):
    """the titles of the papers inside and how a span names one."""
    def __init__(self, titles):
        self.titles = list(titles)
        self.forms = []
        for t in self.titles:
            f = fold(t)
            self.forms.append((bare(f), t, 'whole'))
            for sep in (':', '?'):
                if sep in f:
                    head = f.split(sep)[0].strip() + ('?' if sep == '?' else '')
                    if len(head.split()) >= 2:
                        self.forms.append((bare(head), t, 'whole'))

    def name(self, span):
        """(title or None, kind): kind whole, short (a short form), ambiguous (the opening words of several), or none."""
        f = bare(fold(span))
        for head in (f, bare(f.split(':')[0].strip())):
            hit = sorted(set(t for x, t, _k in self.forms if x == head))
            if len(hit) == 1:
                return hit[0], 'whole'
        if len(f.split()) < 2:
            return None, 'none'
        pre = sorted(set(t for t in self.titles if (lambda b: b == f or (b.startswith(f) and b[len(f)] in ' ?:,'))(bare(fold(t)))))
        if len(pre) == 1:
            return pre[0], 'short'
        return (None, 'ambiguous') if pre else (None, 'none')


def is_head(line, start, end, span):
    """a run-in head, a line of its own, or a step's or statement's name."""
    lead = line[:start].strip().lstrip('-*>+ ').strip()
    rest = line[end:]
    whole = not lead and not rest.strip()
    runin = not lead and (span.rstrip()[-1:] in '.:' or rest[:1] in '.:')
    return whole or runin or bool(STEP_RX.match(span))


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


def entry_names(T, entry):
    """the inside titles a reference entry names, whole or before its colon, case and dashes folded."""
    f = ' ' + bare(fold(entry)) + ' '
    fe = ' ' + fold(entry) + ' '
    out = set()
    for x, t, _k in T.forms:
        if len(x.split()) >= 2 and (x in f or x in fe):
            out.add(t)
    return sorted(out)


def is_entry(line):
    s = line.strip()
    if not s or HEAD_RX.match(s):
        return False
    p = prep(s).lstrip('-*+ ').strip() if s.startswith(('- ', '+ ')) else prep(s)
    return not re.match(r'^\*[^*]+\*\.?$', p)


def papers_in(folder):
    out = []
    for f in sorted(os.listdir(folder)):
        if f.endswith('.md') and f not in NOT_PAPERS:
            t = io.open(os.path.join(folder, f), encoding='utf-8').read()
            out.append((f, title_of(t) or f, t))
    return out


def level(h):
    return len(h) - len(h.lstrip('#'))


def second_count(T, papers):
    """the second method: the sections split at their headings; in a section of references (its deeper headings within it) its entries
    counted, each naming an inside title other than its paper's or none; elsewhere the spans split at their asterisks, the same tests."""
    n = 0
    for _f, title, text in papers:
        ref_at = 0
        for sec in re.split(r'(?m)^(?=#{1,6} )', text):
            first = sec.split(NL, 1)[0]
            body = sec.split(NL)[1:] if HEAD_RX.match(first) else sec.split(NL)
            if HEAD_RX.match(first):
                if REF_RX.match(first):
                    ref_at = level(first)
                elif ref_at and level(first) <= ref_at:
                    ref_at = 0
            if ref_at:
                for l in body:
                    if is_entry(l):
                        names = [t for t in entry_names(T, l) if t != title]
                        n += 1 if (names or not entry_names(T, l)) else 0
                continue
            for l in body:
                p = prep(l)
                for s, before, after in spans_split(p):
                    to, kind = T.name(s)
                    if not title_like(s) and kind != 'whole':
                        continue
                    if to is None:
                        lead = before.strip().lstrip('-*>+ ').strip()
                        whole = not lead and not after.strip()
                        runin = not lead and (s.rstrip()[-1:] in '.:' or after[:1] in '.:')
                        if whole or runin or STEP_RX.match(s):
                            continue
                    if to == title:
                        continue
                    n += 1
    return n


def build(papers, second=None):
    """(rows [(citing title, section, pointed title or None, span or None, sentence, kind)], counts)."""
    T = Titles([t for _f, t, _x in papers])
    rows = []
    y = dict(italics=0, title_like=0, whole_other=0, heads=0, entries=0, entries_in=0, entries_out=0, entries_self=0, short=0, ambiguous=0)
    for _f, title, text in papers:
        sec, ref_at = '(the head)', 0
        for l in text.split(NL):
            if HEAD_RX.match(l):
                if REF_RX.match(l):
                    ref_at = level(l)
                elif ref_at and level(l) <= ref_at:
                    ref_at = 0
                if level(l) >= 2:
                    sec = l.lstrip('#').strip()
                continue
            if ref_at:
                if not is_entry(l):
                    continue
                y['entries'] += 1
                allnames = entry_names(T, l)
                names = [t for t in allnames if t != title]
                if allnames and not names:
                    y['entries_self'] += 1
                    continue
                ent = l.strip()[2:].strip() if l.strip().startswith(('- ', '+ ')) else l.strip()
                if names:
                    y['entries_in'] += 1
                    for t in names[:1]:
                        rows.append((title, sec, t, None, ent, 'entry'))
                else:
                    y['entries_out'] += 1
                    rows.append((title, sec, None, None, ent, 'entry'))
                continue
            p = prep(l)
            for s, a, b in spans_regex(p):
                y['italics'] += 1
                to, kind = T.name(s)
                if not title_like(s):
                    if kind != 'whole':
                        continue
                    y['whole_other'] += 1
                else:
                    y['title_like'] += 1
                if to is None and is_head(p, a, b, s):
                    y['heads'] += 1
                    continue
                if to == title:
                    continue
                y['short'] += kind == 'short'
                y['ambiguous'] += kind == 'ambiguous'
                rows.append((title, sec, to, s, sentence_of(l, s), kind))
    c = dict(y, papers=len(papers), rows=len(rows), inward=sum(1 for r in rows if r[2]), outward=sum(1 for r in rows if not r[2]),
             second=(second_count if second is None else second)(T, papers))
    return rows, c


def cell(s, n=400):
    s = s.replace('\\|', '|').replace('|', '\\|')
    return s if len(s) <= n else s[:n - 1] + '…'


def pointed(to, sp, kind):
    if to and kind == 'short':
        return '*%s* (as *%s*)' % (to, sp)
    if to:
        return '*%s*' % to
    if kind == 'entry':
        return 'outward: the work of the entry'
    if kind == 'ambiguous':
        return 'outward: *%s*, the opening words of more than one title inside' % sp
    return 'outward: *%s*' % sp


def render(rows, c):
    L = ['# The Map between Papers', '',
         'Generated whole by `tools/build_paper_map.py` from the papers in this repository; no hand edits this file. One row for each '
         'pointer from a paper inside to another paper: a title set in italics in the body, or an entry of the references; a pointer to a '
         'paper not inside, or to a title no paper inside carries, is marked outward, and a short form of a title inside is given beside it.',
         '', 'Papers %d ; pointers %d, inward %d, outward %d.' % (c['papers'], c['rows'], c['inward'], c['outward']), '',
         '| Citing paper | Section | Paper pointed to | Sentence |', '|---|---|---|---|']
    for t, s, to, sp, sent, kind in rows:
        L.append('| *%s* | %s | %s | %s |' % (t, cell(s, 120), pointed(to, sp, kind), cell(sent)))
    return NL.join(L) + NL


def yield_line(c):
    return ('  the yield: italic spans %d ; title-like %d, and whole titles in another case %d ; heads, lines of their own and steps %d ; '
            'reference entries %d (inward %d, outward %d, to the paper itself %d) ; short forms %d ; ambiguous %d ; rows %d (inward %d, '
            'outward %d) ; by a second method %d'
            % (c['italics'], c['title_like'], c['whole_other'], c['heads'], c['entries'], c['entries_in'], c['entries_out'],
               c['entries_self'], c['short'], c['ambiguous'], c['rows'], c['inward'], c['outward'], c['second']))


def run(folder, out, write, listing=False, second=None):
    rows, c = build(papers_in(folder), second)
    agree = c['rows'] == c['second']
    print(yield_line(c))
    if listing:
        for t, s, to, sp, sent, kind in rows:
            if kind in ('short', 'ambiguous'):
                print('  %s | %s -> %s' % (kind.upper(), sp, to or '(none)'))
    v = '### ### **THE MAP BETWEEN PAPERS: PAPERS %d ; POINTERS %d, INWARD %d, OUTWARD %d ; BY A SECOND METHOD %d, %s ; %s.**' % (
        c['papers'], c['rows'], c['inward'], c['outward'], c['second'], 'EQUAL' if agree else 'DIFFER',
        'WRITTEN' if write and agree else 'NOT WRITTEN')
    if write and agree:
        with io.open(out, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(render(rows, c))
    print(v)
    return 0 if agree else 1


def controls():
    import tempfile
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
         lambda: by[('Paper Alpha: The First', 'A Planted Title Nobody Carries')][2] is None and
         pointed(None, 'A Planted Title Nobody Carries', 'none') == 'outward: *A Planted Title Nobody Carries*')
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
    g = ('# Paper Gamma\n\n- ***Paper Beta of the Line*** compares two things.\n\nnon-negative on every f * g, and (*Paper Beta of the '
         'Line*, §2).\n\nAs *Paper Beta* has it. *End of Part I*\n\n*End of Part II*\n\n*Step 2 (Identity Theorem).* Then.\n\n'
         '*Independence of the Two.* Next.\n\nThe *Paper Delta Short* and *Paper Delta Long* differ; *Paper Delta* is both.\n\n'
         'See *THE PAPER ALPHA: THE FIRST* again, and *paper beta of the line* in its own case, and *paper beta* emphasised.\n\n'
         '## References\n\n- A. Author. Paper Beta of the Line. 2026.\n\n### Older works\n\n'
         '- B. Other. A study of things. *J. Planted Math.* 1 (2000), 1-2.\n- C. Self. Paper Gamma. 2026.\n\n*A closing line in italics.*\n')
    d1 = '# Paper Delta Short\n\nx\n'
    d2 = '# Paper Delta Long\n\ny\n'
    P = [('a.md', title_of(a), a), ('b.md', title_of(b), b), ('c.md', 'Paper Gamma', g), ('d.md', 'Paper Delta Short', d1),
         ('e.md', 'Paper Delta Long', d2)]
    r3, k3 = build(P)
    g3 = [r for r in r3 if r[0] == 'Paper Gamma']
    case('a title in bold italics is a pointer, and a product`s asterisk no mark, by both methods',
         lambda: [r[2] for r in g3 if r[1] == '(the head)'].count('Paper Beta of the Line') >= 2 and k3['rows'] == k3['second'])
    case('a short form of one title inside is inward, marked short',
         lambda: [(r[2], r[5]) for r in g3 if r[3] == 'Paper Beta'] == [('Paper Beta of the Line', 'short')])
    case('a short form of two titles inside is ambiguous and outward',
         lambda: [(r[2], r[5]) for r in g3 if r[3] == 'Paper Delta'] == [(None, 'ambiguous')])
    case('ends of parts, a step`s name and a run-in head are no pointers',
         lambda: not [r for r in g3 if r[3] and (r[3].startswith(('End of', 'Step')) or r[3].startswith('Independence'))])
    case('case folded: a title in capitals is inward, whole',
         lambda: [(r[2], r[5]) for r in g3 if r[3] == 'THE PAPER ALPHA: THE FIRST'] == [('Paper Alpha: The First', 'whole')])
    case('a whole title in lower case is a pointer; a short form in lower case, an emphasised term, is not',
         lambda: [(r[2], r[5]) for r in g3 if r[3] in ('paper beta of the line', 'paper beta')] == [('Paper Beta of the Line', 'whole')]
         and k3['whole_other'] == 1)
    case('a reference entry naming a title inside is one inward row; one naming none is one outward row; the journal no pointer; a '
         'deeper heading within the references keeps them',
         lambda: [(r[2], r[5]) for r in g3 if r[5] == 'entry'] == [('Paper Beta of the Line', 'entry'), (None, 'entry')] and
         not [r for r in g3 if r[3] == 'J. Planted Math.'])
    case('an entry naming its own paper and a line in italics in the references are no rows',
         lambda: k3['entries'] == 3 and k3['entries_self'] == 1 and not [r for r in g3 if 'closing line' in r[4]])
    case('a dash and case folded in the fold', lambda: fold('The Object at Discriminant −23.') == 'the object at discriminant -23')
    case('the count by a second method equals the rows on the larger plant', lambda: k3['rows'] == k3['second'] and k3['rows'] == len(r3))
    dd = tempfile.mkdtemp(prefix='papermap_ctl_')
    try:
        for f_, _t, x in P:
            io.open(os.path.join(dd, f_), 'w', encoding='utf-8', newline='\n').write(x)
        rc = run(dd, os.path.join(dd, OUT), True, second=lambda T, papers: second_count(T, papers) + 1)
        case('a second method planted to count one more: the build reads DIFFER and writes no map',
             lambda: rc == 1 and not os.path.exists(os.path.join(dd, OUT)))
        rc2 = run(dd, os.path.join(dd, OUT), True)
        case('a build whose methods agree writes the map, a short form and an outward row as rendered',
             lambda: rc2 == 0 and '| *Paper Gamma* | (the head) | *Paper Beta of the Line* (as *Paper Beta*) |' in
             io.open(os.path.join(dd, OUT), encoding='utf-8').read() and 'outward: the work of the entry' in
             io.open(os.path.join(dd, OUT), encoding='utf-8').read())
    finally:
        for f_ in os.listdir(dd):
            os.remove(os.path.join(dd, f_))
        os.rmdir(dd)
    ok = 0
    for i, (w, v) in enumerate(cases, 1):
        ok += v
        print('  (%d) %-110s %s' % (i, w, 'AS WANTED' if v else 'NOT AS WANTED'))
    print('### ### **THE PAPER MAP BUILDER`S CONTROLS: %d OF %d AS WANTED.**' % (ok, len(cases)))
    return 0 if ok == len(cases) else 1


def main(argv):
    def opt(n):
        return argv[argv.index(n) + 1] if n in argv and argv.index(n) + 1 < len(argv) else None
    if argv[:1] == ['controls']:
        return controls()
    if argv[:1] in (['build'], ['check']) and opt('--papers'):
        return run(opt('--papers'), opt('--out') or os.path.join(opt('--papers'), OUT), argv[0] == 'build', '--list' in argv)
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
