# -*- coding: utf-8 -*-
"""build_lean_map.py -- THE MAP OF LEAN of the gated repository of keystones, (S)(4)(i): one row for each declaration cited by a paper
inside, with its namespaces, the kernel, the tag with its peeled commit, the file and lines, the grade, the status, and each paper and
label that cites it; built from the papers' Correspondence tables and read against the kernels at their tags. Rebuilt whole at each
entry; no hand edits the map. A row whose declaration is absent at its tag is refused, and the map is then not written ((S)(3)(b)).

  python -X utf8 -I build_lean_map.py build --papers <folder> --kernels <folder> [--out <file>]   build, print the counts, write the map
  python -X utf8 -I build_lean_map.py check --papers <folder> --kernels <folder>                  the same, writing nothing
  python -X utf8 -I build_lean_map.py controls --kernels <folder>                                the planted controls, each naming what it plants

The papers are the .md files of <folder> other than the generated files and the gate's page. The kernels are clones under <folder>, one
per kernel by its name, read by git at each row's tag or commit; nothing is fetched and nothing is written to them. No folder is printed.
Standard library alone; carried into the gated repository byte for byte and committed there before its run there.
"""
import io
import os
import re
import subprocess
import sys

NL = '\n'
HEADER = ['Label', 'Claim', 'Declaration', 'Kernel and tag', 'File and line', 'Grade', 'Status']
NOT_PAPERS = ('MAP_OF_LEAN.md', 'MAP_BETWEEN_PAPERS.md', 'README.md', 'GATE.md')
OUT = 'MAP_OF_LEAN.md'
KREF_RX = re.compile(r'(SIDE-[A-Za-z0-9-]+)\s+`?([0-9a-f]{7,40}|v[0-9](?:[0-9A-Za-z.\-]*[0-9A-Za-z])?)`?')
FTOK_RX = re.compile(r'([A-Za-z0-9_./\-]+\.lean)|:(\d+)(?:\s*[–\-]\s*:?(\d+))?')
PREFIX_RX = re.compile(r'Paths are under `([^`\s]+/)`')
KW = r'(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|opaque|axiom)'
MOD = r'(?:(?:private|protected|noncomputable|unsafe|partial|nonrec)\s+)*'
DECL_RX = re.compile(r'\b' + KW + r'\s+([^\s:({\[]+)')
NS_RX = re.compile(r'^\s*namespace\s+([^\s]+)')
SEC_RX = re.compile(r'^\s*(?:noncomputable\s+)?section\b')
MUT_RX = re.compile(r'^\s*mutual\b')
END_RX = re.compile(r'^\s*end\b')
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')


# ================================================================================ THE PAPERS AND THEIR TABLES
def title_of(text):
    for l in text.split(NL):
        if l.startswith('# '):
            return l[2:].strip()
    return None


def cells(l):
    s = l.strip()
    s = s[1:] if s.startswith('|') else s
    s = s[:-1] if s.endswith('|') else s
    return [c.strip() for c in re.split(r'(?<!\\)\|', s)]


def tables(text):
    """[(line of the header, [(line, cells)], prefix)] for each table whose header is HEADER; the prefix the one the lines above it (back
    to the nearest heading) state by 'Paths are under `X/`', else None."""
    L = text.split(NL)
    out, i = [], 0
    while i < len(L):
        if L[i].lstrip().startswith('|') and cells(L[i]) == HEADER:
            j, rows = i + 2, []
            while j < len(L) and L[j].lstrip().startswith('|'):
                rows.append((j + 1, cells(L[j])))
                j += 1
            above, x = [], i - 1
            while x >= 0 and not L[x].startswith('#'):
                above.append(L[x])
                x -= 1
            m = PREFIX_RX.findall(NL.join(above))
            out.append((i + 1, rows, m[0] if len(set(m)) == 1 else None))
            i = j
        else:
            i += 1
    return out


def path_lines(cell):
    files, cur, before = [], None, []
    for m in FTOK_RX.finditer(cell):
        if m.group(1):
            cur = (m.group(1), [])
            files.append(cur)
        else:
            a = int(m.group(2))
            if cur is not None:
                cur[1].append((a, int(m.group(3)) if m.group(3) else a))
            else:
                before.append(a)
    return files, before


def is_name(nm):
    return bool(nm) and not re.search(r'\s', nm) and not nm.endswith('.lean') and bool(re.search(r'[A-Za-z]', nm))


def parse_row(c):
    """(kernels [(kernel, ref)], files, principal names, secondary names (in parentheses), lines of the Declaration cell before any
    path, paths of the Declaration cell) or None for a row not of seven cells."""
    if len(c) != 7:
        return None
    kr = [(m.group(1), m.group(2)) for m in (KREF_RX.search(p) for p in c[3].split(';')) if m]
    files, _b = path_lines(c[4])
    dfiles, dl = path_lines(c[2])
    depth, prin, sec, k, s = 0, [], [], 0, c[2]
    while k < len(s):
        ch = s[k]
        if ch == '(':
            depth += 1
        elif ch == ')':
            depth = max(0, depth - 1)
        elif ch == '`':
            e = s.find('`', k + 1)
            if e < 0:
                break
            nm = s[k + 1:e]
            if is_name(nm):
                (sec if depth else prin).append(nm)
            k = e
        k += 1
    return kr, files, prin, sec, dl, dfiles


def names_second_method(line):
    """the second method of the count: every backticked name in the third cell of a raw table line, split on unescaped pipes."""
    parts = re.split(r'(?<!\\)\|', line.strip())
    if len(parts) < 4:
        return []
    return [t for t in re.findall(r'`([^`]*)`', parts[3]) if is_name(t)]


# ================================================================================ THE KERNELS
class Kernels(object):
    def __init__(self, root):
        self.root, self.c, self.trees, self.files = root, {}, {}, {}

    def _git(self, k, *a):
        p = os.path.join(self.root, k)
        if not os.path.isdir(p):
            return None
        r = subprocess.run(['git', '-C', p] + list(a), capture_output=True)
        return r.stdout if r.returncode == 0 else None

    def commit(self, k, ref):
        if (k, ref) not in self.c:
            o = self._git(k, 'rev-parse', '--verify', '-q', ref + '^{commit}')
            self.c[(k, ref)] = o.decode().strip() if o else None
        return self.c[(k, ref)]

    def tree(self, k, ref):
        c = self.commit(k, ref)
        if c is None:
            return None
        if c not in self.trees:
            o = self._git(k, 'ls-tree', '-r', '--name-only', c)
            self.trees[c] = set(o.decode('utf-8').split(NL)) - {''} if o is not None else None
        return self.trees[c]

    def lines(self, k, ref, path):
        c = self.commit(k, ref)
        if c is None:
            return None
        if (c, path) not in self.files:
            o = self._git(k, 'show', '%s:%s' % (c, path))
            self.files[(c, path)] = o.decode('utf-8', 'replace').replace('\r', '').split(NL) if o is not None else None
        return self.files[(c, path)]


def decl_rx(name):
    short = name.split('.')[-1]
    return re.compile(r"^\s*(?:@\[[^\]]*\]\s*)*(?:/--.*?-/\s*)?" + MOD + KW + r"\s+(?:[^\s(:{\[]*\.)?" + re.escape(short) +
                      r"(?![\w'.!?₀-₉])")


def ns_at(lines, upto):
    st = []
    for l in lines[:max(upto - 1, 0)]:
        m = NS_RX.match(l)
        if m:
            st.append(m.group(1).split('.'))
        elif SEC_RX.match(l) or MUT_RX.match(l):
            st.append([])
        elif END_RX.match(l) and st:
            st.pop()
    return [p for fr in st for p in fr]


def full_name(lines, line):
    m = DECL_RX.search(lines[line - 1]) if lines and 1 <= line <= len(lines) else None
    if not m:
        return None
    tok = m.group(1)
    return tok[len('_root_.'):] if tok.startswith('_root_.') else '.'.join(ns_at(lines, line) + [tok])


def statement(lines, line, cap=40):
    """the declaration's statement from its line to its ':=' or a closing 'where', whole; at most `cap` lines."""
    out = []
    for l in lines[line - 1:line - 1 + cap]:
        if ':=' in l:
            out.append(l[:l.index(':=') + 2])
            return out
        out.append(l)
        if re.search(r'\bwhere\s*$', l) or (not l.strip() and len(out) > 1):
            return out
    return out


def resolve(K, kr, path, prefix=None):
    out = []
    for k, ref in kr:
        t = K.tree(k, ref)
        if t is None:
            continue
        if prefix and prefix + path in t:
            out.append((k, ref, prefix + path))
        elif path in t:
            out.append((k, ref, path))
        else:
            ends = [p for p in t if p.endswith('/' + path)]
            if len(ends) == 1:
                out.append((k, ref, ends[0]))
    return out


def read_row(K, c, prefix=None):
    """(placed [dict(name, role, kernel, ref, commit, path, line, full)], why [the reasons the row is refused], notes)."""
    p = parse_row(c)
    if p is None:
        return [], ['a row of %d cells' % len(c)], []
    kr, files, prin, sec, dl, dfiles = p
    why, notes, places = [], [], []
    if not kr:
        why.append('no kernel read in the Kernel and tag cell')
    if not prin:
        why.append('no name read in the Declaration cell')
    for k, r in kr:
        if K.commit(k, r) is None:
            why.append('%s %s: no such tag or commit in the clone' % (k, r))
    for cell, fl in (('file', files), ('declaration', dfiles)):
        for path, lines in fl:
            rs = resolve(K, kr, path, prefix)
            if not rs:
                why.append('%s: in no kernel of the row at its tag' % path)
                continue
            places.append(rs[0] + (lines, cell))
    stated = ([(k, r, full, a, b) for k, r, full, lines, _c in places for a, b in lines] +
              [(k, r, full, n, n) for k, r, full, _l, cell in places if cell == 'file' for n in dl])
    n_lines = sum(len(lines) for _k, _r, _f, lines, cell in places if cell == 'file') + len(dl)
    placed = []
    for nm in prin + sec:
        rx = decl_rx(nm)
        hits = []
        for k, r, full, _l, _c in places:
            L = K.lines(k, r, full) or []
            hits += [(k, r, full, i) for i, l in enumerate(L, 1) if rx.match(l)]
        hits = sorted(set(hits))
        at = [h for h in hits if any(h[0] == sk and h[2] == sf and a <= h[3] <= b for sk, _sr, sf, a, b in stated)]
        role = 'principal' if nm in prin else 'secondary'
        if not at and hits and (role == 'secondary' or len(prin) > n_lines):
            at = hits[:1]
            notes.append('%s declared at %s :%d, a line the row does not state' % (nm, hits[0][2], hits[0][3]))
        if not at:
            why.append('%s: %s' % (nm, 'declared at %s :%d, at no line the row states' % (hits[0][2], hits[0][3]) if hits
                                   else 'absent at the tag'))
            continue
        k, r, full, i = at[0]
        placed.append(dict(name=nm, role=role, kernel=k, ref=r, commit=K.commit(k, r), path=full, line=i,
                           full=full_name(K.lines(k, r, full), i) or nm))
    return placed, why, notes


# ================================================================================ THE MAP
def papers_in(folder):
    out = []
    for f in sorted(os.listdir(folder)):
        if f.endswith('.md') and f not in NOT_PAPERS:
            t = io.open(os.path.join(folder, f), encoding='utf-8').read()
            out.append((f, title_of(t) or f, t))
    return out


def build(papers, K):
    """(map rows, refused [(paper, line, label, why)], notes, counts)."""
    rows, refused, notes = {}, [], []
    n_tables = n_rows = cites = second = 0
    for f, title, text in papers:
        raw = text.split(NL)
        for _h, trs, prefix in tables(text):
            n_tables += 1
            for ln, c in trs:
                n_rows += 1
                second += len(names_second_method(raw[ln - 1]))
                placed, why, nt = read_row(K, c, prefix)
                notes += ['%s :%d %s: %s' % (f, ln, c[0], n) for n in nt]
                if why:
                    refused.append((f, ln, c[0], why))
                    continue
                for p in placed:
                    key = (p['kernel'], p['full'])
                    m = rows.setdefault(key, dict(full=p['full'], kernel=p['kernel'], places=set(), cites=[]))
                    m['places'].add((p['ref'], (p['commit'] or '')[:8], p['path'], p['line']))
                    m['cites'].append((title, c[0], c[5], c[6], p['role']))
                    cites += 1
    counts = dict(papers=len(papers), tables=n_tables, rows=n_rows, declarations=len(rows), citations=cites, second=second,
                  refused=len(refused))
    return rows, refused, notes, counts


def render(rows, counts):
    L = ['# The Map of Lean', '',
         'Generated whole by `tools/build_lean_map.py` from the Correspondence tables of the papers in this repository, each row read '
         'against its kernel at its tag; no hand edits this file. One row for each declaration cited; the papers and labels that cite it '
         'in the last column, a grade or status that differs between them given with each.', '',
         'Papers %d ; tables %d ; rows %d ; declarations %d ; citations %d.' % (
             counts['papers'], counts['tables'], counts['rows'], counts['declarations'], counts['citations']), '',
         '| Declaration | Kernel | Tag and commit | File and line | Grade | Status | Cited by |', '|---|---|---|---|---|---|---|']
    for (k, full), m in sorted(rows.items()):
        pl = sorted(m['places'])
        tag = '; '.join(sorted(set('%s, `%s`' % (r, c) if not re.match(r'^[0-9a-f]{7,40}$', r) else 'commit `%s`, no tag' % c
                                    for r, c, _p, _i in pl)))
        fl = '; '.join('`%s` :%d' % (p, i) for _r, _c, p, i in pl)
        grades = sorted(set(g for _t, _l, g, _s, _r in m['cites']))
        stats = sorted(set(s for _t, _l, _g, s, _r in m['cites']))
        g = grades[0] if len(grades) == 1 else '; '.join('%s (%s, %s)' % (gg, t, l) for t, l, gg, _s, _r in m['cites'])
        s = stats[0] if len(stats) == 1 else '; '.join('%s (%s, %s)' % (ss, t, l) for t, l, _g, ss, _r in m['cites'])
        by = '; '.join('*%s*, %s%s' % (t, l, '' if r == 'principal' else ' (named premise)') for t, l, _g, _s, r in m['cites'])
        L.append('| `%s` | %s | %s | %s | %s | %s | %s |' % (full, k, tag, fl, g, s, by))
    return NL.join(L) + NL


def run(papers_dir, kernels, out, write):
    K = Kernels(kernels)
    rows, refused, notes, counts = build(papers_in(papers_dir), K)
    for f, ln, lab, why in refused:
        print('  REFUSED %s :%d %s: %s' % (f, ln, lab, ' ; '.join(why)))
    for n in notes:
        print('  NOTE %s' % n)
    agree = counts['citations'] == counts['second'] if not refused else None
    v = ('### ### **THE MAP OF LEAN: PAPERS %d ; TABLES %d ; ROWS %d ; DECLARATIONS %d ; CITATIONS %d, BY A SECOND METHOD %d, %s ; '
         'REFUSED %d ; %s.**' % (counts['papers'], counts['tables'], counts['rows'], counts['declarations'], counts['citations'],
                                 counts['second'], 'EQUAL' if agree else ('NOT READ, ROWS REFUSED' if agree is None else 'DIFFER'),
                                 counts['refused'], 'WRITTEN' if write and not refused and agree else 'NOT WRITTEN'))
    if write and not refused and agree:
        with io.open(out, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(render(rows, counts))
    print(v)
    return 0 if not refused and agree else 1


# ================================================================================ THE PLANTED CONTROLS
def controls(kernels):
    import tempfile
    K = Kernels(kernels)
    cases = []

    def case(w, f):
        try:
            v = bool(f())
        except Exception as e:      # noqa: BLE001 -- a control that raises reads NOT AS WANTED with its reason
            v, w = False, w + ' [raised %s]' % type(e).__name__
        cases.append((w, v))
    head = '| Label | Claim | Declaration | Kernel and tag | File and line | Grade | Status |\n|---|---|---|---|---|---|---|\n'
    good = '| C1 | the class | `B321.classK` | SIDE-explicit-formula v0.47 | `SIDEExplicitFormula/H2Sign.lean` :24 | definition | definition |'
    absent = '| C9 | planted | `B321.noSuchDeclarationPlanted` | SIDE-explicit-formula v0.47 | `SIDEExplicitFormula/H2Sign.lean` :24 | DERIVES | derived |'
    nofile = '| C8 | planted | `B321.classK` | SIDE-explicit-formula v0.47 | `SIDEExplicitFormula/NoSuchFilePlanted.lean` :24 | definition | definition |'
    noref = '| C7 | planted | `B321.classK` | SIDE-explicit-formula v9.99.99 | `SIDEExplicitFormula/H2Sign.lean` :24 | definition | definition |'
    pref = ('Paths are under `SIDEExplicitFormula/`.\n\n' + head + '| C1 | the class | `B321.classK` | SIDE-explicit-formula v0.47 | '
            '`H2Sign.lean` :24 | definition | definition |\n')

    def one(text, name='a.md'):
        return build([(name, 'Paper A', text)], K)
    r_good = one('# Paper A\n\n' + head + good + '\n')
    case('a true row read at its tag: one declaration, its full name with its namespaces',
         lambda: r_good[3]['refused'] == 0 and list(r_good[0]) == [('SIDE-explicit-formula', 'SIDEExplicitFormula.B321.classK')])
    case('a planted row naming an absent declaration is refused', lambda: one(head + absent + '\n')[3]['refused'] == 1 and
         'absent at the tag' in ' '.join(one(head + absent + '\n')[1][0][3]))
    case('a planted row naming a file absent at the tag is refused', lambda: one(head + nofile + '\n')[3]['refused'] == 1)
    case('a planted row naming a tag absent from the clone is refused', lambda: one(head + noref + '\n')[3]['refused'] == 1)
    case('a table`s stated prefix honoured', lambda: one(pref)[3]['refused'] == 0 and one(pref)[3]['declarations'] == 1)
    two = build([('a.md', 'Paper A', head + good + '\n'), ('b.md', 'Paper B', head + good.replace('C1', 'K2') + '\n')], K)
    case('two papers citing one declaration: one row, two citations',
         lambda: two[3]['declarations'] == 1 and [x[:2] for x in list(two[0].values())[0]['cites']] == [('Paper A', 'C1'), ('Paper B', 'K2')])
    case('the count by a second method equals the citations', lambda: two[3]['citations'] == two[3]['second'] == 2)
    d0 = tempfile.mkdtemp(prefix='leanmap_ctl_')
    g = globals()
    keep = g['names_second_method']
    try:
        io.open(os.path.join(d0, 'a.md'), 'w', encoding='utf-8', newline='\n').write('# Paper A\n\n' + head + good + '\n')
        g['names_second_method'] = lambda line: keep(line) + ['Planted.extraName']
        rc0 = run(d0, kernels, os.path.join(d0, OUT), True)
    finally:
        g['names_second_method'] = keep
    case('a second method planted to count one more: the build reads DIFFER and writes no map',
         lambda: rc0 == 1 and not os.path.exists(os.path.join(d0, OUT)))
    for f in os.listdir(d0):
        os.remove(os.path.join(d0, f))
    os.rmdir(d0)
    case('a secondary name in parentheses read as a named premise',
         lambda: parse_row(cells('| X | c | `A.b` (premise `C.d`, :3) | SIDE-kernel v1.9 | `F.lean` :1 | DERIVES | derived |'))[2:4] ==
         (['A.b'], ['C.d']))
    case('the statement read to its `:=`', lambda: statement(['theorem t (x : Nat) :', '    x = x := by', '  rfl'], 1) ==
         ['theorem t (x : Nat) :', '    x = x :='])
    d = tempfile.mkdtemp(prefix='leanmap_ctl_')
    try:
        io.open(os.path.join(d, 'a.md'), 'w', encoding='utf-8', newline='\n').write('# Paper A\n\n' + head + absent + '\n')
        rc = run(d, kernels, os.path.join(d, OUT), True)
        case('a build with a refused row writes no map', lambda: rc == 1 and not os.path.exists(os.path.join(d, OUT)))
        io.open(os.path.join(d, 'a.md'), 'w', encoding='utf-8', newline='\n').write('# Paper A\n\n' + head + good + '\n')
        rc2 = run(d, kernels, os.path.join(d, OUT), True)
        case('a build with every row read writes the map, its row as rendered',
             lambda: rc2 == 0 and '| `SIDEExplicitFormula.B321.classK` | SIDE-explicit-formula | v0.47, `f1bb361f` |' in
             io.open(os.path.join(d, OUT), encoding='utf-8').read())
    finally:
        for f in os.listdir(d):
            os.remove(os.path.join(d, f))
        os.rmdir(d)
    ok = 0
    for i, (w, v) in enumerate(cases, 1):
        ok += v
        print('  (%d) %-100s %s' % (i, w, 'AS WANTED' if v else 'NOT AS WANTED'))
    print('### ### **THE LEAN MAP BUILDER`S CONTROLS: %d OF %d AS WANTED.**' % (ok, len(cases)))
    return 0 if ok == len(cases) else 1


def main(argv):
    def opt(n):
        return argv[argv.index(n) + 1] if n in argv and argv.index(n) + 1 < len(argv) else None
    if argv[:1] == ['controls'] and opt('--kernels'):
        return controls(opt('--kernels'))
    if argv[:1] in (['build'], ['check']) and opt('--papers') and opt('--kernels'):
        return run(opt('--papers'), opt('--kernels'), opt('--out') or os.path.join(opt('--papers'), OUT), argv[0] == 'build')
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
