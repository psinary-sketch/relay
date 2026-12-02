# -*- coding: utf-8 -*-
"""tools/b775_rows.py -- b775, (R385)(4)(c): THE ROW TOOL. Each row of each Correspondence of the eighteen compositions read again at its
kernel's stated tag (the clones' local refs; no fetch, no write to any kernel), and the rows of a text whose kernels stand at later tags
read again at the act's tags as well (text [2] at SIDE-explicit-formula v0.46 and SIDE-kernel v1.8: "each row's tag and line are read
again by the act's row tool and the cells follow the tool"). Written by the Write tool and committed before any run of it (N2).

  python -X utf8 -I -u tools/b775_rows.py read <P1..P18|all> --in <dir> [--bank]     each row's verdict; --bank writes
                                                                                    data/b775_rows.txt and .json
  python -X utf8 -I -u tools/b775_rows.py controls                                  the planted controls (a synthetic tree; one
                                                                                    live plant on text [1]'s first row needs --in)

THE COMPOSITIONS: each text found by its size and digest and composed by tools/b775_edition.py (imported, committed at relay 4b2ff813 and
1d6c5cd1), fields unfilled, in memory alone.
THE TABLES: each table whose header row reads Label | Claim | Declaration | Kernel and tag | File and line | Grade | Status.
THE CELLS. Kernel and tag: one or more 'SIDE-<name> <ref>' joined by ';', the ref a tag (v...) or a commit (7 to 40 hex), backticks
dropped. File and line: the .lean paths in order, each followed by its lines (:n), ranges (:a-:b, en dash or hyphen) and parenthesised
lines (:n), each line belonging to the path before it. Declaration: each backticked name; a name outside parentheses is PRINCIPAL, one
inside a parenthesis SECONDARY; a line (:n) in the Declaration cell belongs to every path of the row.
THE PATHS: each resolved in each kernel of the row at its ref, exactly or by a unique ending ('/' and the path) in the tree's file list
(text [2]'s paths are written under SIDEExplicitFormula/).
A NAME IS DECLARED AT A LINE where that line of the file opens a declaration of the name's last component: optional attributes and a
doc comment, the modifiers private, protected, noncomputable, unsafe, partial, nonrec, then theorem, lemma, def, abbrev, instance,
structure, class, inductive, opaque or axiom, then the name with an optional dotted prefix (b760's pattern, widened by the kinds).
THE VERDICT OF A ROW: AT where every principal name is declared at one of the row's stated lines (or within a stated range) and every
stated line of the File and line cell holds a name of the row; MISS otherwise (a principal name not at a stated line, a stated line
holding none of the row's names, a path not in the kernel at its ref, a cell not read). A secondary name declared in the row's files
at no stated line is UNLINED, and one in none of them UNPLACED: each printed for the seat's hand read, neither a MISS. (4)(c): a
declaration the tool does not find at its line stops that edition, and the closing names it.
Nothing of a kernel's lines is printed or banked: names, paths, line numbers and commits alone.
"""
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
import b775_edition as Ed   # noqa: E402

NL = '\n'
RBANK, RJSON = os.path.join(D, 'b775_rows.txt'), os.path.join(D, 'b775_rows.json')
HEADER = ['Label', 'Claim', 'Declaration', 'Kernel and tag', 'File and line', 'Grade', 'Status']
# ### the act's tags, as the ruling's SCOPE READ names them (data/b775_ferry.txt :3), each asserted against the clone
ACT_TAGS = {'SIDE-explicit-formula': ('v0.47', 'f1bb361f'), 'SIDE-kernel': ('v1.9', '4705c562'), 'SIDE-lv-conservation': ('v0.15.0', '803b29d6')}
KREF_RX = re.compile(r'(SIDE-[A-Za-z0-9-]+)\s+`?([0-9a-f]{7,40}|v[0-9](?:[0-9A-Za-z.\-]*[0-9A-Za-z])?)`?')
FTOK_RX = re.compile(r'([A-Za-z0-9_./\-]+\.lean)|:(\d+)(?:\s*[\u2013\-]\s*:?(\d+))?')
KW =r'(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|opaque|axiom)'
MOD = r'(?:(?:private|protected|noncomputable|unsafe|partial|nonrec)\s+)*'


def die(w):
    sys.exit('### %s -- NOTHING WRITTEN' % w)


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def decl_rx(name):
    short = name.split('.')[-1]
    return re.compile(r"^\s*(?:@\[[^\]]*\]\s*)*(?:/--.*?-/\s*)?" + MOD + KW + r"\s+(?:[^\s(:{\[]*\.)?" + re.escape(short) +
                      r"(?![\w'.!?\u2080-\u2089])")


def cells(l):
    s = l.strip()
    s = s[1:] if s.startswith('|') else s
    s = s[:-1] if s.endswith('|') else s
    return [c.strip() for c in re.split(r'(?<!\\)\|', s)]


PREFIX_RX = re.compile(r'Paths are under `([^`\s]+/)`')


def tables(text):
    """[(line of the header, [(line, cells)], prefix)] for each table whose header is HEADER; the prefix the one the lines above the
    header (back to the nearest heading) state by 'Paths are under `X/`' (text [2]'s table), else None."""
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
    """(paths [(path, [(a, b)])], lines before any path [n]) read from a cell in order."""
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


def parse_row(c):
    """(kernels [(kernel, ref)], files [(path, [(a, b)])], principal [names], secondary [names], dlines [n], dfiles [(path, [(a, b)])])
    or None. A path in the Declaration cell, with the lines after it, is a place of its own (text [3]'s K6 and K9); a line of the
    Declaration cell before any path there belongs to every path of the File and line cell."""
    if len(c) != 7:
        return None
    kr = [(m.group(1), m.group(2)) for m in (KREF_RX.search(p) for p in c[3].split(';')) if m]
    files, _b = path_lines(c[4])
    dfiles, dl = path_lines(c[2])
    depth, prin, sec = 0, [], []
    k = 0
    s = c[2]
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
            if nm and not re.search(r'\s', nm) and not nm.endswith('.lean') and re.search(r'[A-Za-z]', nm):
                (sec if depth else prin).append(nm)
            k = e
        k += 1
    return kr, files, prin, sec, dl, dfiles


class Kernels(object):
    """the clones at the data volume's root by each kernel's name; commits, trees and files read by git, cached; the path never printed."""

    def __init__(self):
        self.c, self.trees, self.files = {}, {}, {}

    def _git(self, k, *a):
        r = subprocess.run(['git', '-C', 'D:/' + k] + list(a), capture_output=True)
        return r.stdout if r.returncode == 0 else None

    def commit(self, k, ref):
        if (k, ref) not in self.c:
            o = self._git(k, 'rev-parse', '--verify', ref + '^{commit}')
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


def resolve(K, kr, path, prefix=None):
    """[(kernel, ref, full path)] where the path stands under the table's stated prefix, else exactly, else by a unique ending, in each
    kernel of the row at its ref."""
    out = []
    for k, ref in kr:
        t = K.tree(k, ref)
        if t is None:
            continue
        if prefix and prefix + path in t:
            out.append((k, ref, prefix + path))
            continue
        if path in t:
            out.append((k, ref, path))
            continue
        ends = [p for p in t if p.endswith('/' + path)]
        if len(ends) == 1:
            out.append((k, ref, ends[0]))
    return out


def check_row(K, c, refs=None, prefix=None):
    """the row's verdict dict; refs maps a kernel to the ref read in place of the cell's (the later read); prefix the table's stated one.
    A principal name at no stated line is a MISS where the File and line cell states at least as many lines as the row has principal
    names, and otherwise UNLINED (a name the cell joins to another's line, text [18]'s "`zq_zeros`, with `zqZeroConfig`")."""
    p = parse_row(c)
    if p is None:
        return dict(verdict='MISS', why=['a row of %d cells' % len(c)])
    kr, files, prin, sec, dl, dfiles = p
    if refs:
        kr = [(k, refs.get(k, r)) for k, r in kr]
    why, notes = [], []
    if not kr:
        why.append('no kernel read in the Kernel and tag cell')
    if not files:
        why.append('no path read in the File and line cell')
    if not prin:
        why.append('no principal name read in the Declaration cell')
    for k, r in kr:
        if K.commit(k, r) is None:
            why.append('%s %s: no such ref in the clone' % (k, r))
    places = []        # ### (kernel, ref, full path, [(a, b)] stated, the cell it is stated in)
    for cell, fl in (('file', files), ('declaration', dfiles)):
        for path, lines in fl:
            rs = resolve(K, kr, path, prefix)
            if not rs:
                why.append('%s: in no kernel of the row at its ref' % path)
                continue
            if len(rs) > 1:
                notes.append('%s: stands in %d kernels of the row, the first taken' % (path, len(rs)))
            places.append(rs[0] + (lines, cell))
    found = {}
    for nm in prin + sec:
        rx = decl_rx(nm)
        hits = []
        for k, r, full, _l, _c in places:
            L = K.lines(k, r, full) or []
            hits += [(full, i) for i, l in enumerate(L, 1) if rx.match(l)]
        found[nm] = sorted(set(hits))
    stated = ([(full, a, b) for _k, _r, full, lines, _c in places for a, b in lines] +
              [(full, n, n) for _k, _r, full, _l, cell in places if cell == 'file' for n in dl])
    n_file_lines = sum(len(lines) for _k, _r, _f, lines, cell in places if cell == 'file') + len(dl)

    def at(nm):
        return [(f, i) for f, i in found[nm] if any(f == sf and a <= i <= b for sf, a, b in stated)]
    names = []
    for nm in prin:
        a = at(nm)
        names.append(dict(name=nm, role='principal', at=a, declared=found[nm]))
        if not a:
            if found[nm] and len(prin) > n_file_lines:
                notes.append('UNLINED %s (declared at %s ; %d principal names, %d stated lines)' % (
                    nm, ', '.join('%s :%d' % h for h in found[nm][:3]), len(prin), n_file_lines))
            else:
                why.append('%s: %s' % (nm, 'declared at %s, no stated line' % ', '.join('%s :%d' % h for h in found[nm][:3])
                                       if found[nm] else 'declared in none of the row`s files'))
    for nm in sec:
        a = at(nm)
        names.append(dict(name=nm, role='secondary', at=a, declared=found[nm]))
        if not a:
            notes.append('%s %s' % ('UNLINED' if found[nm] else 'UNPLACED', nm))
    for _k, _r, full, lines, _c in places:
        for a, b in lines:
            if not any(f == full and a <= i <= b for nm in prin + sec for f, i in found[nm]):
                why.append('%s :%d%s holds none of the row`s names' % (full, a, '-:%d' % b if b != a else ''))
    return dict(verdict='MISS' if why else 'AT', why=why, notes=notes, kernels=[(k, r, (K.commit(k, r) or '-')[:8]) for k, r in kr],
                places=[(k, r, f, l, cl) for k, r, f, l, cl in places], names=names)


def compositions(indir, which):
    want = Ed.wanted()
    got, _seen = Ed.find(indir, want)
    show = Ed.pp_show_head()
    out = {}
    for k in (Ed.KEYS if which == 'all' else [which]):
        if k not in got:
            out[k] = None
            continue
        r, cb = Ed.compose_one(k, got[k], show)
        out[k] = (r, cb.decode('utf-8') if cb is not None else None)
    return out


def tag_checks(K):
    return [('%s %s peels to %s, the ruling`s %s' % (k, t, (K.commit(k, t) or 'NONE')[:8], c), (K.commit(k, t) or '').startswith(c))
            for k, (t, c) in sorted(ACT_TAGS.items())]


def route_read(which, indir, bank):
    K = Kernels()
    tc = tag_checks(K)
    for w, ok in tc:
        print('  %s : %s' % (w, 'AS WANTED' if ok else 'NOT AS WANTED'))
    if not all(ok for _w, ok in tc):
        die('THE ACT`S TAGS DO NOT PEEL AS THE RULING READ THEM')
    comps = compositions(indir, which)
    rows_out, per = [], []
    for key in sorted(comps, key=lambda x: int(x[1:])):
        v = comps[key]
        if v is None or v[1] is None:
            per.append((key, 'NOT COMPOSED', 0, 0, 0, 0, 0))
            print('%-4s NOT COMPOSED' % key)
            continue
        tabs = tables(v[1])
        n = at_ = miss = later_n = later_at = 0
        notes_n = 0
        for hl, rows, pre in tabs:
            for ln, c in rows:
                r = check_row(K, c, prefix=pre)
                r.update(key=key, table=hl, line=ln, label=c[0] if c else '', prefix=pre)
                later = dict((k, ACT_TAGS[k][0]) for k, ref, _c in (r.get('kernels') or []) if k in ACT_TAGS and ref != ACT_TAGS[k][0])
                if later:
                    r2 = check_row(K, c, later, pre)
                    r['later'] = dict(refs=later, verdict=r2['verdict'], why=r2['why'], kernels=r2.get('kernels'))
                    later_n += 1
                    later_at += r2['verdict'] == 'AT'
                n += 1
                at_ += r['verdict'] == 'AT'
                miss += r['verdict'] == 'MISS'
                notes_n += len(r.get('notes') or [])
                rows_out.append(r)
        per.append((key, 'READ', len(tabs), n, at_, miss, notes_n, later_n, later_at))
        print('%-4s tables %d ; rows %3d ; AT %3d ; MISS %d ; notes %d%s' % (
            key, len(tabs), n, at_, miss, notes_n, ' ; read again at the act`s tags %d, AT %d' % (later_n, later_at) if later_n else ''))
        for r in rows_out:
            if r['key'] != key:
                continue
            if r['verdict'] != 'AT':
                print('      MISS %s (composition :%d): %s' % (r['label'], r['line'], ' ; '.join(r['why'])[:400]))
            for x in r.get('notes') or []:
                print('      note %s (composition :%d): %s' % (r['label'], r['line'], x[:200]))
            if r.get('later') and r['later']['verdict'] != 'AT':
                print('      LATER MISS %s (composition :%d) at %s: %s' % (r['label'], r['line'], r['later']['refs'], ' ; '.join(r['later']['why'])[:300]))
    tot = sum(1 for _r in rows_out)
    tat = sum(1 for r in rows_out if r['verdict'] == 'AT')
    tl = sum(1 for r in rows_out if r.get('later'))
    tla = sum(1 for r in rows_out if r.get('later') and r['later']['verdict'] == 'AT')
    foot = ('### ### **THE ROWS READ AGAIN: %d ; AT %d ; MISS %d ; NOTES %d ; READ AGAIN AT THE ACT`S TAGS %d, AT %d ; KERNELS READ %d (no fetch, '
            'no write).**' % (tot, tat, tot - tat, sum(len(r.get('notes') or []) for r in rows_out), tl, tla, len(K.c)))
    print(foot)
    if bank:
        if which != 'all':
            die('--bank WITH all ALONE')
        W = ['b775 -- (R385)(4)(c): EACH CORRESPONDENCE ROW OF THE EIGHTEEN COMPOSITIONS READ AGAIN AT ITS TAG, by tools/b775_rows.py read all '
             '(%s); names, paths, lines and commits alone, no line of a kernel' % utc(), '']
        W += ['  %s : %s' % (w, 'AS WANTED' if ok else 'NOT AS WANTED') for w, ok in tc] + ['']
        W += ['## BY TEXT']
        for p in per:
            W.append('  %s' % ' ; '.join(str(x) for x in p))
        W += ['', '## EVERY ROW NOT AT, AND EVERY NOTE']
        for r in rows_out:
            if r['verdict'] != 'AT':
                W.append('  %s %s (composition :%d) MISS: %s' % (r['key'], r['label'], r['line'], ' ; '.join(r['why'])))
            for x in r.get('notes') or []:
                W.append('  %s %s (composition :%d) note: %s' % (r['key'], r['label'], r['line'], x))
            if r.get('later'):
                W.append('  %s %s (composition :%d) read again at %s: %s%s' % (r['key'], r['label'], r['line'],
                                                                             ', '.join('%s %s' % kv for kv in sorted(r['later']['refs'].items())),
                                                                             r['later']['verdict'], (': ' + ' ; '.join(r['later']['why'])) if r['later']['why'] else ''))
        W += ['', foot]
        with open(RBANK + '.tmp', 'wb') as f:
            f.write((NL.join(W) + NL).encode('utf-8'))
        os.replace(RBANK + '.tmp', RBANK)
        with open(RJSON + '.tmp', 'wb') as f:
            f.write((json.dumps(dict(act='b775', at=utc(), tags=[(w, ok) for w, ok in tc], rows=rows_out), ensure_ascii=False, indent=1) + NL).encode('utf-8'))
        os.replace(RJSON + '.tmp', RJSON)
        print('written data/b775_rows.txt and .json')
    return 0


# ================================================================================ THE PLANTED CONTROLS
class Fake(Kernels):
    """a synthetic kernel: one ref, one tree, its files' lines given."""

    def __init__(self, files):
        Kernels.__init__(self)
        self.f = files

    def commit(self, k, ref):
        return 'c0ffee00' if (k, ref) == ('SIDE-x', 'v1') else None

    def tree(self, k, ref):
        return set(self.f) if self.commit(k, ref) else None

    def lines(self, k, ref, path):
        return self.f.get(path) if self.commit(k, ref) else None


def route_controls(indir):
    F = Fake({'Pkg/A.lean': ['namespace N', '', '@[simp] theorem foo : True := trivial', 'def bar : Nat := 1', '', 'lemma baz : True := trivial',
                             '/-- doc -/ noncomputable def qux : Nat := 2', 'end N'],
              'Pkg/S.lean': ['theorem sfoo : True := trivial'], 'Zed/S.lean': ['def other : Nat := 0'],
              'Pkg/C.lean': ['', 'structure Cfg where', '  x : Nat']})
    row = lambda d, f, k='SIDE-x v1': ['L', 'claim', d, k, f, 'DERIVES', 'derived']   # noqa: E731
    out = []
    # ### each planted MISS names the one reason it plants, and the row must give that reason alone: a MISS for another reason is NOT AS
    # ### WANTED (b775 defect (j): the first run's plants passed on a ref the pattern could not read)
    cases = [('a principal at its line and a secondary at its own (:4) read AT', row('`N.foo` (the def: `N.bar`, :4)', '`Pkg/A.lean` :3'), 'AT', 0, None),
             ('a path given by its ending (A.lean) resolved and read AT', row('`N.foo`', '`A.lean` :3'), 'AT', 0, None),
             ('a principal within a stated range read AT', row('`N.baz`', 'Pkg/A.lean :5\u2013:6'), 'AT', 0, None),
             ('a doc comment and modifier before the keyword read AT', row('`qux`', 'Pkg/A.lean :7'), 'AT', 0, None),
             ('two lines of one path, two principals', row('`N.foo`; `N.baz`', 'Pkg/A.lean :3, :6'), 'AT', 0, None),
             ('a secondary with no line, declared in the file: AT with one note UNLINED', row('`N.foo` (with `N.bar`)', 'Pkg/A.lean :3'), 'AT', 1, None),
             ('PLANTED: the principal`s line one off', row('`N.foo`', '`Pkg/A.lean` :4'), 'MISS', None, ('no stated line', 'holds none')),
             ('PLANTED: the principal`s name mutated', row('`N.fooo`', '`Pkg/A.lean` :3'), 'MISS', None, ('declared in none', 'holds none')),
             ('PLANTED: a stated line holding none of the row`s names', row('`N.foo`', '`Pkg/A.lean` :3, :2'), 'MISS', None, ('holds none',)),
             ('PLANTED: a path in no kernel of the row', row('`N.foo`', '`Pkg/B.lean` :3'), 'MISS', None, ('in no kernel', 'declared in none')),
             ('PLANTED: a ref not in the clone', row('`N.foo`', '`Pkg/A.lean` :3', 'SIDE-x v2'), 'MISS', None,
              ('no such ref', 'in no kernel', 'declared in none')),
             ('PLANTED: a row of six cells', ['L', 'c', '`N.foo`', 'SIDE-x v1', 'Pkg/A.lean :3', 'DERIVES'], 'MISS', None, ('a row of 6 cells',)),
             # ### the readings the hand read of the first run's residue asked for (b775 events (29))
             ('an ending two paths share, read under the table`s stated prefix Pkg/', row('`sfoo`', '`S.lean` :1'), 'AT', 0, None, 'Pkg/'),
             ('PLANTED: the same ending with no prefix stated', row('`sfoo`', '`S.lean` :1'), 'MISS', None, ('in no kernel', 'declared in none')),
             ('a secondary placed by its own path and line in the Declaration cell', row('`N.foo` (the structure: `Cfg`, `Pkg/C.lean` :2)',
                                                                                       '`Pkg/A.lean` :3'), 'AT', 0, None),
             ('PLANTED: that path`s line one off', row('`N.foo` (the structure: `Cfg`, `Pkg/C.lean` :3)', '`Pkg/A.lean` :3'), 'MISS', None,
              ('holds none',)),
             ('two principals and one stated line, the second declared in the file: AT with one note UNLINED',
              row('`N.foo`, with `N.bar`', 'Pkg/A.lean :3'), 'AT', 1, None),
             ('PLANTED: two principals and two stated lines, the second line off', row('`N.foo`; `N.baz`', 'Pkg/A.lean :3, :5'), 'MISS', None,
              ('no stated line', 'holds none'))]
    for case in cases:
        w, c, want, nn, reasons = case[:5]
        r = check_row(F, c, prefix=case[5] if len(case) > 5 else None)
        ok = r['verdict'] == want and (nn is None or len(r.get('notes') or []) == nn)
        if reasons is not None:
            # ### every reason given is one of those planted, and each planted reason is given
            ok = ok and all(any(x in y for x in reasons) for y in r['why']) and all(any(x in y for y in r['why']) for x in reasons)
        out.append(('%s -> %s%s' % (w, r['verdict'], (' (%s)' % '; '.join(r['why'])[:90]) if r['why'] else ''), ok))
    # ### the later read: a row whose cell names v0 read again at v1 (the ref map), the cell's own ref absent
    r = check_row(F, row('`N.foo`', 'Pkg/A.lean :3', 'SIDE-x v0'), {'SIDE-x': 'v1'})
    out.append(('a row at a ref the clone lacks, read again at the later ref by the map -> %s' % r['verdict'], r['verdict'] == 'AT'))
    # ### the parse of the four kernel-cell shapes the compositions carry
    for cell, want in (('SIDE-explicit-formula v0.47', [('SIDE-explicit-formula', 'v0.47')]), ('SIDE-kernel `v1.9`', [('SIDE-kernel', 'v1.9')]),
                       ('SIDE-kernel `v1.9`; SIDE-frobenius `v0.1.0`', [('SIDE-kernel', 'v1.9'), ('SIDE-frobenius', 'v0.1.0')]),
                       ('SIDE-fano-darkness `0f6ce5b`, a commit', [('SIDE-fano-darkness', '0f6ce5b')])):
        p = parse_row(['L', 'c', '`x`', cell, 'A.lean :1', 'g', 's'])
        out.append(('the kernel cell %r read as %s' % (cell, p[0]), p[0] == want))
    K = Kernels()
    for w, ok in tag_checks(K):
        out.append((w, ok))
    # ### the live plant: text [1]'s first row, read at its tag and then with its line one off
    if indir:
        comps = compositions(indir, 'P1')
        tabs = tables(comps['P1'][1]) if comps.get('P1') and comps['P1'][1] else []
        if tabs and tabs[0][1]:
            ln, c = tabs[0][1][0]
            r1 = check_row(K, c)
            c2 = list(c)
            c2[4] = re.sub(r':(\d+)', lambda m: ':%d' % (int(m.group(1)) + 1), c2[4], count=1)
            r2 = check_row(K, c2)
            out.append(('LIVE: text [1]`s first row (composition :%d) at its tag -> %s' % (ln, r1['verdict']), r1['verdict'] == 'AT'))
            out.append(('LIVE PLANTED: the same row with its line one off -> %s' % r2['verdict'], r2['verdict'] == 'MISS'))
        else:
            out.append(('LIVE: text [1]`s first row not read', False))
    for w, o in out:
        print('  %-150s %s' % (w[:150], 'AS WANTED' if o else 'NOT AS WANTED'))
    print('### ### **THE ROW TOOL`S CONTROLS: %d OF %d AS WANTED.**' % (sum(1 for _w, o in out if o), len(out)))
    return 0 if all(o for _w, o in out) else 1


def main(argv):
    def opt(name):
        return argv[argv.index(name) + 1] if name in argv and argv.index(name) + 1 < len(argv) else None
    if argv[:1] == ['read'] and len(argv) >= 2 and (argv[1] in Ed.KEYS or argv[1] == 'all') and opt('--in'):
        return route_read(argv[1], os.path.abspath(opt('--in')), '--bank' in argv)
    if argv[:1] == ['controls']:
        return route_controls(os.path.abspath(opt('--in')) if opt('--in') else None)
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
