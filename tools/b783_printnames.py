# -*- coding: utf-8 -*-
"""tools/b783_printnames.py -- b783, (R393)(6)(a): THE NAMES WHOSE STATUS CELL, IN A PAPER INSIDE THE GATED REPOSITORY, READS THAT ITS AXIOMS
ARE NOT IN THE PRINT OF THE BUILD AT ITS TAG, LISTED BY KERNEL FROM THE PAPERS AT THE PAPERS REPOSITORY'S HEAD, EACH WITH ITS PAPER AND LINE.
Written by the Write tool and committed before any run of it.

  python -X utf8 -I -u tools/b783_printnames.py controls                               the planted controls, each naming what it plants
  python -X utf8 -I -u tools/b783_printnames.py read <ef_rev> <sk_rev> <lv_rev> [--bank]  the list; --bank writes data/b783_print_names.txt
                                                                                       and .json (exclusive create)

THE PAPERS: each .md at the root of the gated repository's HEAD save its two maps (MAP_*) and its GATE.md, read at the papers repository's
HEAD at the one path of that basename outside archive/; a paper whose papers path stands under phase1.5/method is read from the gated copy
instead ((R393)(15): no file of phase1.5/method is opened beyond THE_METHOD_CANON.md), and each such read is printed with whether the
gated blob equals the papers' blob (the tree's record of it; the papers' file itself not opened).
THE PHRASE SEARCHED (the governing one): "not in the print of the build at its tag". Printed beside it, the yield of the wider shapes
"not in the print", "axioms (are|is) not", "not printed" and "no print", and each line of a wider shape not holding the governing phrase,
for the seat's hand read.
THE ROW: a table line of seven cells (tools/b775_rows.py's cells and parse_row, unchanged). THE NAMES OF A ROW: where its Status cell reads
"the axioms of `A`, `B` ... are not in the print", the names it gives there; where it reads "its axioms are not in the print", the
Declaration cell's principal names, a written range "`X1` to `X4`" opened into each of its members. A line holding the phrase that is
not such a row, or a row whose Status cell names neither form, is printed UNREAD for the hand read and gives no name.
THE KERNEL: each name read against each kernel of its row at the commit given for that kernel (the act's last commit there); a kernel
this act does not build is listed with the name for the closing ((6)(a): "stand under the order"), not resolved.
THE RESOLUTION, in an act kernel: the full names of the declarations of the name's last word in the row's own files (tools/
b770_controls.py's full_names, unchanged), the name matching where a full name equals it or ends in "." and it; none there, then the
whole tree's declaration lines (b770_controls.decl_hits) the same way. RESOLVED where one full name is found (its module and file named);
AMBIGUOUS where several; ABSENT where none ((6)(a): "a name absent at the tag, named as a miss for the paper that cites it").
ALREADY A TARGET: the full name standing in the kernel's targets at that commit (SIDE-explicit-formula's print_targets.txt lines,
SIDE-lv-conservation's print_targets.txt second fields, SIDE-kernel's workflow build-module.yml as a whole token).
Nothing of a kernel's lines is printed or banked: names, modules, paths, line numbers and commits alone. No folder is printed.
"""
import io
import json
import os
import re
import subprocess
import sys
import time

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b783_worklist as K      # noqa: E402
import b775_rows as R5         # noqa: E402  (cells, parse_row, Kernels, resolve: unchanged)
import b770_controls as B      # noqa: E402  (full_names, decl_hits: unchanged)

NL = '\n'
EF, SK, LV = 'SIDE-explicit-formula', 'SIDE-kernel', 'SIDE-lv-conservation'
ACT_KERNELS = (EF, SK, LV)
PHRASE = 'not in the print of the build at its tag'
WIDE = [('not in the print', re.compile(r'not in the print', re.I)), ('axioms (are|is) not', re.compile(r'axioms (?:are |is )?not', re.I)),
        ('not printed', re.compile(r'not printed', re.I)), ('no print', re.compile(r'\bno print\b', re.I))]
STATUS_NAMED = re.compile(r'the axioms of\s+((?:`[^`]+`(?:\s*,\s*(?:and\s+)?|\s+and\s+)?)+)\s*(?:are|is)\s+not in the print', re.I)
STATUS_ITS = re.compile(r'\bits axioms are not in the print', re.I)
RANGE = re.compile(r'`([^`\s]*?)(\d+)`\s+to\s+`([^`\s]*?)(\d+)`')
BANK_T, BANK_J = os.path.join(D, 'b783_print_names.txt'), os.path.join(D, 'b783_print_names.json')


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def git(repo, *a):
    r = subprocess.run(['git', '-C', repo] + list(a), capture_output=True)
    return r.stdout.decode('utf-8', 'replace').replace('\r', '') if r.returncode == 0 else None


def kdir(k):
    return 'D:/' + k


def names_of_row(c):
    """(names, form) of a seven-cell row whose Status cell holds the phrase; form STATUS, DECL or UNREAD."""
    status = c[6]
    m = STATUS_NAMED.search(status)
    if m:
        return re.findall(r'`([^`]+)`', m.group(1)), 'STATUS'
    if STATUS_ITS.search(status):
        p = R5.parse_row(c)
        prin = list(p[2]) if p else []
        for r in RANGE.finditer(c[2]):
            if r.group(1) == r.group(3) and int(r.group(2)) < int(r.group(4)):
                # ### the range opened in place, in its written order (the control of 02:19Z read 1, 4, 2, 3 when the members were appended)
                seq = [r.group(1) + str(i) for i in range(int(r.group(2)), int(r.group(4)) + 1)]
                at = prin.index(seq[0]) if seq[0] in prin else len(prin)
                prin = [x for x in prin if x not in seq]
                prin[at:at] = seq
        return prin, 'DECL'
    return [], 'UNREAD'


def papers():
    """[(basename, repo, path, where, gated blob == papers blob or None)] at each repository's HEAD."""
    gd, pp = K.GATED_DIR, K.PP
    root = [f for f in (git(gd, 'ls-tree', '--name-only', 'HEAD') or '').split(NL) if f.endswith('.md')]
    ppfiles = (git(pp, 'ls-files') or '').split(NL)
    out = []
    for f in sorted(root):
        if f.startswith('MAP_') or f == 'GATE.md':
            continue
        cands = [p for p in ppfiles if (p == f or p.endswith('/' + f)) and not p.startswith('archive/')]
        gblob = (git(gd, 'rev-parse', 'HEAD:' + f) or '').strip()
        if len(cands) == 1 and cands[0].startswith('phase1.5/method/'):
            pline = (git(pp, 'ls-tree', 'HEAD', '--', cands[0]) or '').split()
            out.append((f, gd, f, 'THE GATED COPY (the papers` path under phase1.5/method, not opened)',
                        (pline[2] == gblob) if len(pline) >= 3 else None))
        elif len(cands) == 1:
            pblob = (git(pp, 'rev-parse', 'HEAD:' + cands[0]) or '').strip()
            out.append((f, pp, cands[0], cands[0], pblob == gblob))
        else:
            out.append((f, gd, f, 'THE GATED COPY (the papers` candidates %d)' % len(cands), None))
    return out


class Targets(object):
    def __init__(self, revs):
        self.t = {}
        e = git(kdir(EF), 'show', revs[EF] + ':print_targets.txt') or ''
        self.t[EF] = set(l.strip() for l in e.split(NL) if l.strip())
        v = git(kdir(LV), 'show', revs[LV] + ':print_targets.txt') or ''
        self.t[LV] = set(l.split()[1] for l in v.split(NL) if len(l.split()) >= 2)
        self.wf = git(kdir(SK), 'show', revs[SK] + ':.github/workflows/build-module.yml') or ''

    def has(self, k, full):
        if k == SK:
            return re.search(r"(?<![\w.])%s(?![\w.'])" % re.escape(full), self.wf) is not None
        return full in self.t.get(k, set())


def match(full_set, name):
    return sorted(x for x in full_set if x == name or x.endswith('.' + name))


def resolve_name(Kc, k, rev, name, row_paths):
    """(state, full, path, where) of name in kernel k at rev."""
    repo, last = kdir(k), name.split('.')[-1]
    hits = {}
    for p in row_paths:
        for x in match(B.full_names(repo, rev, p, last), name):
            hits.setdefault(x, set()).add(p)
    where = 'THE ROW`S FILE'
    if not hits:
        where = 'ELSEWHERE IN THE TREE'
        mods = B.decl_hits(repo, rev, [last], ['*.lean'], lambda p: p[:-5].replace('/', '.')).get(last, set())
        for mo in sorted(mods):
            p = B._MPATH.get((repo, mo))
            if p:
                for x in match(B.full_names(repo, rev, p, last), name):
                    hits.setdefault(x, set()).add(p)
    if len(hits) == 1:
        full = list(hits)[0]
        paths = sorted(hits[full])
        return 'RESOLVED', full, paths[0], where if len(paths) == 1 else where + ' (%d files)' % len(paths)
    if not hits:
        return 'ABSENT', None, None, 'no declaration of %s matching' % last
    return 'AMBIGUOUS', ' | '.join(sorted(hits)), None, where


def read(revs, bank=False):
    for k in ACT_KERNELS:
        full = (git(kdir(k), 'rev-parse', '--verify', revs[k] + '^{commit}') or '').strip()
        if not full:
            sys.exit('### %s: the commit %s not read -- NOTHING WRITTEN' % (k, revs[k]))
        revs[k] = full
    gh = (git(K.GATED_DIR, 'rev-parse', 'HEAD') or '').strip()
    ph = (git(K.PP, 'rev-parse', 'HEAD') or '').strip()
    gclean = not (git(K.GATED_DIR, 'status', '--porcelain') or '').strip()
    print('THE GATED REPOSITORY at %s (%s) ; THE PAPERS at %s ; %s' % (gh[:8], 'clean' if gclean else 'NOT CLEAN', ph[:8],
          ' ; '.join('%s at %s' % (k, revs[k][:8]) for k in ACT_KERNELS)))
    Kc = R5.Kernels()
    tg = Targets(revs)
    P = papers()
    rows, unread, wide_only, yields = [], [], [], []
    for f, repo, path, where, same in P:
        text = git(repo, 'show', 'HEAD:' + path)
        if text is None:
            sys.exit('### %s not read -- NOTHING WRITTEN' % f)
        L = text.split(NL)
        y = dict(governing=0)
        for n, rx in WIDE:
            y[n] = 0
        for i, l in enumerate(L):
            gov = PHRASE in l
            y['governing'] += 1 if gov else 0
            wides = [n for n, rx in WIDE if rx.search(l)]
            for n in wides:
                y[n] += 1
            if wides and not gov:
                wide_only.append((f, i + 1, wides))
            if not gov:
                continue
            c = R5.cells(l) if l.lstrip().startswith('|') else None
            if not c or len(c) != 7:
                unread.append((f, i + 1, 'NOT A SEVEN-CELL ROW'))
                continue
            names, form = names_of_row(c)
            if not names:
                unread.append((f, i + 1, 'THE STATUS CELL NAMES NEITHER FORM' if form == 'UNREAD' else 'NO NAME IN THE DECLARATION CELL'))
                continue
            p = R5.parse_row(c)
            kr = p[0] if p else []
            paths = [x[0] for x in (p[1] if p else [])] + [x[0] for x in (p[5] if p else [])]
            for nm in names:
                rows.append(dict(paper=f, line=i + 1, name=nm, form=form, kernels=kr, paths=paths, label=c[0]))
        yields.append((f, where, same, len(L) - 1, y))
    # ### the resolution
    for r in rows:
        r['outcome'] = None
        act = [(k, ref) for k, ref in r['kernels'] if k in ACT_KERNELS]
        other = [(k, ref) for k, ref in r['kernels'] if k not in ACT_KERNELS]
        tried = []
        for k, ref in act:
            rp = []
            for pth in r['paths']:
                for kk, _ref, fp in R5.resolve(Kc, [(k, revs[k])], pth):
                    rp.append(fp)
            st, full, fpath, wh = resolve_name(Kc, k, revs[k], r['name'], rp)
            tried.append((k, st, full, fpath, wh))
        res = [t for t in tried if t[1] == 'RESOLVED']
        if len(res) == 1:
            k, st, full, fpath, wh = res[0]
            r.update(kernel=k, outcome='RESOLVED', full=full, path=fpath, module=fpath[:-5].replace('/', '.'), where=wh,
                     target=tg.has(k, full), ref=dict(r['kernels']).get(k))
        elif len(res) > 1:
            r.update(kernel=' ; '.join(t[0] for t in res), outcome='AMBIGUOUS', full=' | '.join(t[2] for t in res), where='several kernels')
        elif other and not any(t[1] == 'AMBIGUOUS' for t in tried):
            r.update(kernel=' ; '.join('%s %s' % o for o in other), outcome='OTHER KERNEL',
                     where=('not declared in %s at the act`s commit ; ' % ', '.join(t[0] for t in tried) if tried else '') + 'stands under the order')
        elif tried:
            t = [x for x in tried if x[1] == 'AMBIGUOUS'] or tried
            r.update(kernel=' ; '.join(x[0] for x in t), outcome=t[0][1], full=t[0][2], where=t[0][4])
        else:
            r.update(kernel='-', outcome='NO KERNEL READ', where='the Kernel and tag cell read no kernel')
    # ### the print
    out = []
    out.append('b783 -- (R393)(6)(a): THE NAMES WHOSE STATUS CELL READS THAT THEIR AXIOMS ARE NOT IN THE PRINT OF THE BUILD AT ITS TAG, BY KERNEL, EACH WITH ITS PAPER AND LINE (%s)' % utc()[:10])
    out.append('')
    out.append('### written by tools/b783_printnames.py read --bank, committed before its run. The papers: the gated repository at %s, each paper read at' % gh[:8])
    out.append('### the papers repository`s HEAD %s at its one path outside archive/, a paper under phase1.5/method from the gated copy. The phrase searched:' % ph[:8])
    out.append('### "%s". The kernels read at the act`s last commits: %s.' % (PHRASE, ' ; '.join('%s %s' % (k, revs[k][:8]) for k in ACT_KERNELS)))
    out.append('')
    out.append('## THE PAPERS AND THE YIELDS: paper | lines | the governing phrase | ' + ' | '.join(n for n, _ in WIDE) + ' | read at | gated blob equal')
    tot = dict(governing=0)
    for n, _ in WIDE:
        tot[n] = 0
    for f, where, same, nl, y in yields:
        for kk in tot:
            tot[kk] += y[kk]
        out.append('  %s | %d | %d | %s | %s | %s' % (f, nl, y['governing'], ' | '.join(str(y[n]) for n, _ in WIDE), where, same))
    out.append('  TOTAL over %d papers | the governing phrase %d | %s' % (len(yields), tot['governing'], ' | '.join('%s %d' % (n, tot[n]) for n, _ in WIDE)))
    out.append('')
    out.append('## LINES OF A WIDER SHAPE WITHOUT THE GOVERNING PHRASE (for the hand read): %d' % len(wide_only))
    for f, ln, w in wide_only:
        out.append('  %s :%d | %s' % (f, ln, ', '.join(w)))
    out.append('')
    out.append('## LINES OF THE PHRASE GIVING NO NAME (UNREAD, for the hand read): %d' % len(unread))
    for f, ln, why in unread:
        out.append('  %s :%d | %s' % (f, ln, why))
    out.append('')
    by = {}
    for r in rows:
        by.setdefault((r['outcome'], r.get('kernel')), []).append(r)
    out.append('## THE COUNTS: name-cites %d (a name cited at two lines counted twice) ; by outcome and kernel: %s' % (
        len(rows), ' ; '.join('%s %s %d' % (o, k, len(v)) for (o, k), v in sorted(by.items(), key=lambda kv: (str(kv[0][0]), str(kv[0][1]))))))
    for k in ACT_KERNELS:
        rr = [r for r in rows if r['outcome'] == 'RESOLVED' and r['kernel'] == k]
        uniq = sorted(set(r['full'] for r in rr))
        newt = sorted(set(r['full'] for r in rr if not r['target']))
        out.append('')
        out.append('## %s: cites %d ; distinct full names %d ; already in the targets at %s %d ; to be added %d' % (
            k, len(rr), len(uniq), revs[k][:8], len(uniq) - len(newt), len(newt)))
        out.append('### full name | module | file | the paper`s name | paper :line | the row`s kernel ref | read in | already a target')
        for r in sorted(rr, key=lambda r: (r['full'], r['paper'], r['line'])):
            out.append('  %s | %s | %s | %s | %s :%d | %s | %s | %s' % (r['full'], r['module'], r['path'], r['name'], r['paper'], r['line'],
                                                                     r.get('ref'), r['where'], 'TARGET' if r['target'] else 'TO ADD'))
    for oc in ('OTHER KERNEL', 'ABSENT', 'AMBIGUOUS', 'NO KERNEL READ'):
        rr = [r for r in rows if r['outcome'] == oc]
        out.append('')
        out.append('## %s: %d' % (oc, len(rr)))
        for r in sorted(rr, key=lambda r: (str(r.get('kernel')), r['name'], r['paper'], r['line'])):
            out.append('  %s | %s | %s :%d | %s%s' % (r['name'], r.get('kernel'), r['paper'], r['line'], r['where'],
                                                    (' | ' + r['full']) if r.get('full') else ''))
    txt = NL.join(out) + NL
    print(txt)
    if bank:
        with io.open(BANK_T, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(txt)
        js = json.dumps(dict(at=utc(), gated=gh, papers=ph, revs=revs, phrase=PHRASE, rows=rows,
                             add=dict((k, sorted(set((r['module'], r['full']) for r in rows if r['outcome'] == 'RESOLVED'
                                                     and r['kernel'] == k and not r['target']))) for k in ACT_KERNELS)),
                        indent=1, ensure_ascii=False, default=list) + NL
        with io.open(BANK_J, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(js)
        print('written data/b783_print_names.txt (%d lines) and data/b783_print_names.json' % (txt.count(NL)))


def controls():
    ok = []

    def case(what, f):
        try:
            v = bool(f())
        except Exception as e:      # noqa: BLE001
            v = False
            what += ' (raised %s)' % type(e).__name__
        ok.append(v)
        print('  CONTROL %-78s %s' % (what, 'AS WANTED' if v else 'NOT AS WANTED'))
    row = lambda decl, st: R5.cells('| X1 | a claim | %s | SIDE-kernel v1.9 | `Kernel/A.lean` :3 | DERIVES | %s |' % (decl, st))
    case('a row whose Status says "its axioms": the principal names', lambda: names_of_row(
        row('`Foo.bar` (beside `Foo.baz`)', 'derived; its axioms are not in the print of the build at its tag')) == (['Foo.bar'], 'DECL'))
    case('a row whose Status names the axioms of two: those two', lambda: names_of_row(
        row('`Foo.bar`', 'derived; the axioms of `A.b`, `C` are not in the print of the build at its tag')) == (['A.b', 'C'], 'STATUS'))
    case('a row naming five with "and": the five', lambda: len(names_of_row(row('`v1`', 'the axioms of `a1`, `a2`, `a3`, `a4` and `a5` are not in the print of the build at its tag'))[0]) == 5)
    case('a written range `E.F3_s_1` to `E.F3_s_4`: four names', lambda: names_of_row(
        row('`E.F3_s_1` to `E.F3_s_4`', 'derived; its axioms are not in the print of the build at its tag'))[0] == ['E.F3_s_1', 'E.F3_s_2', 'E.F3_s_3', 'E.F3_s_4'])
    case('a Status cell with neither form: UNREAD, no name', lambda: names_of_row(row('`Foo.bar`', 'derived; printed at the tag')) == ([], 'UNREAD'))
    case('a prose line of the phrase is not a seven-cell row', lambda: len(R5.cells('where a row`s axioms are %s, the cell says so' % PHRASE)) != 7)
    case('match: a full name ending in the written name', lambda: match({'SIDEExplicitFormula.B321.classK', 'X.classK2'}, 'B321.classK') == ['SIDEExplicitFormula.B321.classK'])
    case('match: no part-word suffix (classK against XclassK)', lambda: match({'A.XclassK'}, 'classK') == [])
    # ### live: the kernel's own trees, read only
    case('LIVE: B321.classK in SIDE-explicit-formula at 75d79b62 RESOLVED in H2Sign.lean', lambda: resolve_name(
        None, EF, '75d79b62', 'B321.classK', ['SIDEExplicitFormula/H2Sign.lean'])[:3] == ('RESOLVED', 'SIDEExplicitFormula.B321.classK', 'SIDEExplicitFormula/H2Sign.lean'))
    case('LIVE: a planted name B321.classK_no_such_783 ABSENT', lambda: resolve_name(
        None, EF, '75d79b62', 'B321.classK_no_such_783', ['SIDEExplicitFormula/H2Sign.lean'])[0] == 'ABSENT')
    case('LIVE: Trivium.stormer_bound found elsewhere when the row`s file is wrong', lambda: resolve_name(
        None, SK, '21fe5eac', 'Trivium.stormer_bound', ['Kernel/Core.lean'])[0:2] == ('RESOLVED', 'Trivium.stormer_bound'))
    case('LIVE: the barrier`s name a target at 75d79b62 and not at 3c93acde', lambda: Targets(dict(
        [(EF, '75d79b62'), (SK, '21fe5eac'), (LV, '44d3bde0')])).has(EF, 'SIDEExplicitFormula.Schema.Barrier.barrier_at_zeta') and not Targets(dict(
            [(EF, '3c93acde'), (SK, '21fe5eac'), (LV, '44d3bde0')])).has(EF, 'SIDEExplicitFormula.Schema.Barrier.barrier_at_zeta'))
    case('LIVE: SK`s workflow names SIDEBridgeAtZeta.xi_catalogue at 21fe5eac and not at 4705c562', lambda: Targets(dict(
        [(EF, '75d79b62'), (SK, '21fe5eac'), (LV, '44d3bde0')])).has(SK, 'SIDEBridgeAtZeta.xi_catalogue') and not Targets(dict(
            [(EF, '75d79b62'), (SK, '4705c562'), (LV, '44d3bde0')])).has(SK, 'SIDEBridgeAtZeta.xi_catalogue'))
    print('CONTROLS %d ; AS WANTED %d' % (len(ok), sum(ok)))
    return all(ok)


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['controls']:
        sys.exit(0 if controls() else 1)
    if a[:1] == ['read'] and len(a) >= 4:
        read({EF: a[1], SK: a[2], LV: a[3]}, bank='--bank' in a)
        sys.exit(0)
    sys.exit(__doc__)
