"""b793 (R403)(4): THE RE-PIN TABLE. Reads the Correspondence tables of every paper inside the gated repository at e3f4cd13 (its head on the
day) by the row reader of the Lean map builder committed there (build_lean_map.py at e3f4cd13, loaded from its blob, never from a working
file), and beside them the tables of b792's papers that did not enter, named OUTSIDE (the papers' repository at db8fb6fb); for each kernel a
row cites, the newest tag at its remote (one ls-remote of the kernel's origin, its heads and tags) with its commit and whether the remote's
main stands at it or past it; for each declaration of each row, the name found at the newest tag by the builder's finder (decl_rx, full_name)
and its statement read by the builder's statement reader, set beside the same read at the cited tag; one disposition each:

  SAME               the name at the newest tag in the file the row states and within the lines it states, the statement's text equal
  MOVED              the name found at the newest tag, the statement's text equal, the file or the line other than the row states
  STATEMENT DIFFERS  the name found at the newest tag, the statement's text not equal to the cited tag's (both printed whole)
  GONE               the name not found at the newest tag (with the full names of the same last part found there, if any)

The controls run first, through the same function as the rows ((4)(e)): a planted row whose name stands at no tag (GONE); a planted row
whose line is off by one (MOVED); the two rows of the map at SIDE-kernel v1.11, written as rows (SAME). Where a control is not as wanted
the rows are not read and the bank says so. Nothing is fetched; no paper, map or kernel is written ((4)(f)); no folder of the host printed.

  python -X utf8 -u tools/b793_repin.py dry      prints the reading; writes nothing
  python -X utf8 -u tools/b793_repin.py bank     the same, written to data/b793_repin.txt and data/b793_repin_rows.json (mode x)
"""
import io
import json
import re
import subprocess
import sys
import time
import types

GD, GD_REV = 'D:/Leveled-Foundations-Safe', 'e3f4cd13'
PP, PP_REV = 'D:/MY-DOwnloads/PLACE-papers', 'db8fb6fb'
OUTSIDE = ('phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_v1_6.md', 'phase1.5/proofs/THE_EXCLUSION_ARGUMENT_FOR_XI_STEP_BY_STEP_v1_0.md',
           'phase1.5/proofs/THE_ALPOGE_ARCHIVE_BESIDE_WEILS_CRITERION_v1_0.md')
ROOT = 'D:/'
NL = '\n'
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')


def git(repo, *a):
    r = subprocess.run(['git', '-C', repo] + list(a), capture_output=True)
    return r.stdout if r.returncode == 0 else None


def builder():
    src = git(GD, 'cat-file', '-p', '%s:build_lean_map.py' % GD_REV)
    B = types.ModuleType('build_lean_map_e3f4cd13')
    exec(compile(src, 'build_lean_map.py@%s' % GD_REV, 'exec'), B.__dict__)
    return B, len(src)


def papers(B):
    """[(where, path, title, text)]: the papers inside at GD_REV by the builder's own rule (the .md files at the top other than NOT_PAPERS),
    then the three outside at PP_REV."""
    out = []
    for f in sorted((git(GD, 'ls-tree', '--name-only', GD_REV) or b'').decode('utf-8').split(NL)):
        if f.endswith('.md') and f not in B.NOT_PAPERS:
            t = git(GD, 'cat-file', '-p', '%s:%s' % (GD_REV, f)).decode('utf-8')
            out.append(('INSIDE', f, B.title_of(t) or f, t))
    for f in OUTSIDE:
        t = git(PP, 'cat-file', '-p', '%s:%s' % (PP_REV, f)).decode('utf-8')
        out.append(('OUTSIDE', f, B.title_of(t) or f, t))
    return out


def vkey(t):
    return tuple(int(x) for x in re.findall(r'\d+', t))


def remote(k):
    """(newest tag, its peeled commit, the remote's main, tag count, the error) from one ls-remote of the kernel's origin."""
    r = subprocess.run(['git', '-C', ROOT + k, 'ls-remote', 'origin'], capture_output=True)
    if r.returncode != 0:
        return None, None, None, 0, (r.stderr.decode('utf-8', 'replace').strip().split(NL) or ['?'])[-1][:120]
    refs = {}
    for l in r.stdout.decode('utf-8').split(NL):
        if '\t' in l:
            sha, ref = l.split('\t', 1)
            refs[ref] = sha
    tags = sorted(set(x[len('refs/tags/'):].replace('^{}', '') for x in refs if x.startswith('refs/tags/')), key=vkey)
    if not tags:
        return None, None, refs.get('refs/heads/main'), 0, None
    t = tags[-1]
    return t, refs.get('refs/tags/%s^{}' % t) or refs.get('refs/tags/' + t), refs.get('refs/heads/main'), len(tags), None


class Finder(object):
    """the builder's finder and statement reader over a kernel at a ref, with the whole tree's .lean files searched where the row's
    file does not hold the name."""

    def __init__(self, B, K):
        self.B, self.K, self.memo = B, K, {}

    def hits(self, k, ref, path, name):
        L = self.K.lines(k, ref, path) or []
        rx = self.B.decl_rx(name)
        return [(path, i) for i, l in enumerate(L, 1) if rx.match(l)]

    def tree_hits(self, k, ref, name):
        key = (k, ref, name)
        if key not in self.memo:
            out = []
            for p in sorted(self.K.tree(k, ref) or ()):
                if p.endswith('.lean'):
                    out += self.hits(k, ref, p, name)
            self.memo[key] = out
        return self.memo[key]

    def full(self, k, ref, path, line):
        return self.B.full_name(self.K.lines(k, ref, path), line)

    def stmt(self, k, ref, path, line):
        return self.B.statement(self.K.lines(k, ref, path) or [], line)


def stated_ranges(B, c, prefix, K, kr):
    """[(path at the cited tag, a, b)] the lines the row states, by the builder's own path reader and resolver."""
    files, _b = B.path_lines(c[4])
    dfiles, dl = B.path_lines(c[2])
    out = []
    for path, lines in files + dfiles:
        rs = B.resolve(K, kr, path, prefix)
        if rs:
            out += [(rs[0][0], rs[0][2], a, b) for a, b in lines]
            if (path, lines) in files:
                out += [(rs[0][0], rs[0][2], n, n) for n in dl]
    return out


def dispose(B, K, F, c, prefix, newest):
    """the dispositions of one row: [dict]; and the reasons the builder's reader refuses it, if any (its names read anyway)."""
    p = B.parse_row(c)
    if p is None:
        return [], ['a row of %d cells' % len(c)]
    kr, _files, prin, sec, _dl, _df = p
    placed, why, _notes = B.read_row(K, c, prefix)
    st = stated_ranges(B, c, prefix, K, kr)
    out = []
    by = dict((d['name'], d) for d in placed)
    for nm in prin + sec:
        d = by.get(nm)
        cited = None
        if d:
            cited = (d['kernel'], d['ref'], d['path'], d['line'], d['full'])
        else:
            for k, ref in kr:     # ### the name at the cited tag where the row's stated line does not hold it: the finder's first hit
                h = [x for _k, f, _a, _b in st if _k == k for x in F.hits(k, ref, f, nm)] or F.tree_hits(k, ref, nm)
                if h:
                    cited = (k, ref, h[0][0], h[0][1], F.full(k, ref, h[0][0], h[0][1]) or nm)
                    break
        k = cited[0] if cited else (kr[0][0] if kr else None)
        ref = cited[1] if cited else (kr[0][1] if kr else None)
        nt = (newest.get(k) or {}).get('tag')
        row = dict(name=nm, role='principal' if nm in prin else 'secondary', kernel=k, cited_ref=ref, newest=nt,
                   stated=['%s :%d-:%d' % (f, a, b) for _k, f, a, b in st if _k == k])
        if cited:
            row.update(cited_path=cited[2], cited_line=cited[3], full=cited[4],
                       cited_stmt=F.stmt(k, ref, cited[2], cited[3]))
        else:
            row.update(cited_path=None, cited_line=None, full=nm, cited_stmt=None)
        if not nt or K.commit(k, nt) is None:
            row.update(disposition='UNREAD', why='the newest tag %s not in the clone' % nt if nt else 'no newest tag read')
            out.append(row)
            continue
        want = row['full']
        cand = []
        if cited:
            cand = [h for h in F.hits(k, nt, cited[2], nm) if (F.full(k, nt, h[0], h[1]) or nm) == want]
        if not cand:
            cand = [h for h in F.tree_hits(k, nt, nm) if (F.full(k, nt, h[0], h[1]) or nm) == want]
        if not cand:
            same = sorted(set(F.full(k, nt, h[0], h[1]) or nm for h in F.tree_hits(k, nt, nm)))
            row.update(disposition='GONE', same_last_part=same)
            out.append(row)
            continue
        path, line = cand[0]
        ns = F.stmt(k, nt, path, line)
        row.update(new_path=path, new_line=line, new_stmt=ns, new_commit=K.commit(k, nt))
        if row['cited_stmt'] is None:
            row.update(disposition='STATEMENT DIFFERS', why='the name absent at the cited tag, found at the newest')
        elif ns != row['cited_stmt']:
            row.update(disposition='STATEMENT DIFFERS')
        elif any(_k == k and f == path and a <= line <= b for _k, f, a, b in st):
            row.update(disposition='SAME')
        else:
            row.update(disposition='MOVED')
        out.append(row)
    return out, why


def map_rows_at(B, kernel, tag):
    """the rows of MAP_OF_LEAN.md at GD_REV whose kernel is `kernel` and whose tag cell names `tag`, as (full, path, line)."""
    t = git(GD, 'cat-file', '-p', '%s:MAP_OF_LEAN.md' % GD_REV).decode('utf-8')
    out = []
    for l in t.split(NL):
        if l.startswith('| `'):
            c = B.cells(l)
            if len(c) == 7 and c[1] == kernel and re.search(r'(^|; )%s, ' % re.escape(tag), c[2]):
                m = re.match(r'`([^`]+)` :(\d+)', c[3])
                if m:
                    out.append((c[0].strip('`'), m.group(1), int(m.group(2))))
    return out


def controls(B, K, F, newest):
    """(lines, all as wanted)."""
    L, ok = [], True
    mr = map_rows_at(B, 'SIDE-kernel', 'v1.11')
    L.append('  the map`s rows at SIDE-kernel v1.11 (MAP_OF_LEAN.md at %s): %d -- %s' % (GD_REV, len(mr), '; '.join('%s at %s :%d' % x for x in mr)))
    ok &= len(mr) == 2
    cases = []
    if mr:
        full, path, line = mr[0]
        cases.append(('GONE', 'a planted row whose name stands at no tag', ['P-1', 'planted', '`Planted793NoSuchDeclaration`', 'SIDE-kernel v1.11',
                                                                              '`%s` :%d' % (path, line), '-', '-']))
        cases.append(('MOVED', 'a planted row whose line is off by one (%s stated at :%d, declared at :%d)' % (full, line + 1, line),
                      ['P-2', 'planted', '`%s`' % full, 'SIDE-kernel v1.11', '`%s` :%d' % (path, line + 1), '-', '-']))
    for full, path, line in mr:
        cases.append(('SAME', 'the map`s row %s at SIDE-kernel v1.11' % full, ['P-3', 'the map', '`%s`' % full, 'SIDE-kernel v1.11', '`%s` :%d' % (path, line), '-', '-']))
    for want, what, c in cases:
        ds, _why = dispose(B, K, F, c, None, newest)
        got = [d['disposition'] for d in ds]
        good = got == [want]
        ok &= good
        L.append('  %s | %s | wanted %s | got %s%s' % ('AS WANTED' if good else 'NOT AS WANTED', what, want, ', '.join(got) or 'NONE',
                                                       (' (newest %s at %s :%s)' % (ds[0].get('newest'), ds[0].get('new_path'), ds[0].get('new_line'))) if ds else ''))
    return L, ok and len(cases) == 4


def main(argv):
    if argv not in (['dry'], ['bank']):
        print(__doc__)
        return 2
    t0 = time.time()
    B, nb = builder()
    K = B.Kernels(ROOT)
    F = Finder(B, K)
    P = papers(B)
    # ### the rows, read once: their kernels and cited refs
    rows, alpo = [], []
    for where, f, title, text in P:
        tb = B.tables(text)
        for _h, trs, prefix in tb:
            for ln, c in trs:
                rows.append((where, f, ln, c, prefix))
        if not tb:
            raw = text.split(NL)
            hd = [i for i, l in enumerate(raw, 1) if l.lstrip().startswith('|') and B.cells(l)[:3] == ['Label', 'Claim', 'Declaration']]
            for h in hd:
                j = h + 1
                while j < len(raw) and raw[j].lstrip().startswith('|'):
                    alpo.append((where, f, j + 1, B.cells(raw[j])))
                    j += 1
            alpo = [a for a in alpo if not set(a[3][0]) <= set('-: ')]
    kernels = sorted(set(k for _w, _f, _l, c, _p in rows for k, _r in ((B.parse_row(c) or ([],))[0])))
    cited = {}
    for _w, _f, _l, c, _p in rows:
        for k, r in (B.parse_row(c) or ([],))[0]:
            cited.setdefault(k, set()).add(r)
    H = ['b793 -- (R403)(4): THE RE-PIN TABLE, EACH CORRESPONDENCE ROW READ AT ITS KERNEL`S NEWEST TAG (tools/b793_repin.py, %s)' % time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
         '',
         '### the papers inside the gated repository at %s by the builder`s own rule (build_lean_map.py at %s, %d bytes, loaded from its blob), and' % (GD_REV, GD_REV, nb),
         '### b792`s three papers that did not enter, OUTSIDE, at the papers` repository %s; each kernel`s newest tag from one ls-remote of its origin;' % PP_REV,
         '### each declaration found at the newest tag by the builder`s finder and its statement read by its statement reader. Nothing fetched; no',
         '### paper, map or kernel written ((4)(f)); no folder of the host printed.', '']
    H.append('## THE PAPERS: %d inside, %d outside ; THE ROWS READ BY THE BUILDER`S READER %d ; THE KERNELS CITED %d' % (
        sum(1 for p in P if p[0] == 'INSIDE'), sum(1 for p in P if p[0] == 'OUTSIDE'), len(rows), len(kernels)))
    for where, f, title, text in P:
        n = sum(1 for r in rows if r[1] == f)
        H.append('  %-7s %s : rows %d%s' % (where, f, n, '' if n or where == 'INSIDE' else ' (its table`s header is not the builder`s; rows below, unread)'))
    H += ['', '## (b) THE NEWEST TAGS, ONE LINE A KERNEL: the tags the rows cite ; the newest at the remote with its commit ; the remote`s main at it or past it']
    newest = {}
    for k in kernels:
        t, c, m, n, err = remote(k)
        rel = '-'
        if err:
            rel = 'THE REMOTE READ REFUSED: %s' % err
        elif t and c and m:
            rel = 'AT IT' if m == c else ('PAST IT' if git(ROOT + k, 'merge-base', '--is-ancestor', c, m) is not None else
                                         ('NOT A DESCENDANT' if K.commit(k, m) else 'MAIN %s NOT IN THE CLONE' % m[:8]))
        newest[k] = dict(tag=t, commit=c, main=m, tags=n, relation=rel, local=bool(t and K.commit(k, t)))
        H.append('  %-26s cites %-30s newest %-9s %s ; main %s %s ; tags %d ; in the clone %s' % (
            k, ', '.join(sorted(cited.get(k, ()), key=lambda r: (not r.startswith('v'), vkey(r)))), t or 'NONE', (c or '-')[:8], (m or '-')[:8], rel, n,
            'YES' if newest[k]['local'] else 'NO'))
    H += ['', '## (e) THE CONTROLS, BEFORE THE ROWS, THROUGH THE SAME FUNCTION']
    cl, cok = controls(B, K, F, newest)
    H += cl
    H.append('  ### **THE CONTROLS %s**' % ('AS WANTED' if cok else 'NOT AS WANTED -- THE ROWS NOT READ'))
    allrows = []
    if cok:
        H += ['', '## (c) EACH ROW AT THE NEWEST TAG: where | paper :line | label | name | kernel cited -> newest | DISPOSITION | the place']
        for where, f, ln, c, prefix in rows:
            ds, why = dispose(B, K, F, c, prefix, newest)
            for d in ds:
                d.update(where=where, paper=f, line=ln, label=c[0], refused=why)
                allrows.append(d)
                pl = ('%s :%s' % (d.get('new_path'), d.get('new_line'))) if d.get('new_path') else '-'
                if d['disposition'] == 'MOVED':
                    pl = 'stated %s ; at %s %s :%s' % (', '.join(d['stated']) or 'no line', d['newest'], d['new_path'], d['new_line'])
                H.append('  %s | %s :%d | %s | %s | %s %s -> %s | %s | %s%s' % (where, f.split('/')[-1], ln, c[0], d['full'], d['kernel'], d['cited_ref'], d['newest'],
                                                                         d['disposition'], pl, (' | the builder`s reader: %s' % ' ; '.join(why)) if why else ''))
                if d['disposition'] == 'GONE':
                    H.append('      the same last part at %s: %s' % (d['newest'], ', '.join(d['same_last_part']) or 'NONE'))
                if d['disposition'] == 'STATEMENT DIFFERS':
                    H.append('      AT THE CITED TAG %s (%s :%s):' % (d['cited_ref'], d['cited_path'], d['cited_line']))
                    H += ['        ' + x for x in (d['cited_stmt'] or ['(absent)'])]
                    H.append('      AT THE NEWEST TAG %s (%s :%s):' % (d['newest'], d['new_path'], d['new_line']))
                    H += ['        ' + x for x in d['new_stmt']]
        if alpo:
            H += ['', '## THE ROWS OF A TABLE THE BUILDER`S READER DOES NOT READ (six cells, no Kernel and tag cell): each named, no disposition written']
            H += ['  %s | %s :%d | %s | %s' % (w, f.split('/')[-1], ln, c[0], c[2][:100]) for w, f, ln, c in alpo]
    cnt = {}
    for d in allrows:
        cnt[d['disposition']] = cnt.get(d['disposition'], 0) + 1
    decls = len(set((d['kernel'], d['full']) for d in allrows))
    H += ['', '## THE COUNT: dispositions %d over %d rows, %d declarations ; %s ; rows unread by the builder`s reader %d ; %.0f s' % (
        len(allrows), len(rows), decls, ' ; '.join('%s %d' % kv for kv in sorted(cnt.items())) or 'NONE', len(alpo), time.time() - t0)]
    H.append('### ### **b793 THE RE-PIN TABLE: CONTROLS %s ; ROWS %d ; DISPOSITIONS %d: SAME %d, MOVED %d, STATEMENT DIFFERS %d, GONE %d, UNREAD %d ; UNREAD ROWS OF A SIX-CELL TABLE %d.**' % (
        'AS WANTED' if cok else 'NOT AS WANTED', len(rows), len(allrows), cnt.get('SAME', 0), cnt.get('MOVED', 0), cnt.get('STATEMENT DIFFERS', 0),
        cnt.get('GONE', 0), cnt.get('UNREAD', 0), len(alpo)))
    text = NL.join(H) + NL
    if argv == ['bank']:
        with io.open('D:/relay/data/b793_repin.txt', 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(text)
        with io.open('D:/relay/data/b793_repin_rows.json', 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(json.dumps(dict(gated=GD_REV, papers_rev=PP_REV, newest=newest, controls_as_wanted=cok, rows=allrows,
                                     unread_six_cell=[dict(where=w, paper=f, line=ln, label=c[0]) for w, f, ln, c in alpo]),
                                indent=1, ensure_ascii=False) + NL)
        print('written data/b793_repin.txt and data/b793_repin_rows.json')
    else:
        sys.stdout.write(text if len(text) < 60000 else NL.join(H[:80] + ['...'] + H[-6:]) + NL)
    return 0 if cok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
