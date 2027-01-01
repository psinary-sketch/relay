# -*- coding: utf-8 -*-
"""tools/b873_field_use.py -- (R483)(6)(c): WHERE THE CONVERSE USES EACH FIELD THAT STAYS NOT DECIDED, banked as data/b873_field_use.txt.
THIS ACT'S OWN TOOL ((R483)(2)(ja)), written at b873 with its planted controls and committed before any run of it, a dry run counted.

For each of strip, reflect_mem, mult_reflect and count, and beside them finite_window and one_le_mult as the controls on the read: every
place in the kernel's Lean files at the commit, outside the instances (Schema/Instances.lean), where the field is read, AS A PROJECTION
(`X.field`, the text before the dot a term) or THROUGH THE CONFIGURATION'S PATTERN (an anonymous constructor `<...>` that names the field
as one of its parts), comments stripped first, with its file, its line and the declaration that holds it. A field's own line in its
structure (`field :` at the head of a line of a structure) is not a read and is not counted.
For each such declaration, whether h2_sign_cfg_imp_online (Schema/Converse.lean) and online_imp_h2_sign_cfg (Schema/Config.lean) call it,
directly or through others: YES with the chain of calls by name, or NO. THE CALLS ARE READ BY NAME: the body of each declaration, from its
line to the next declaration's, comments stripped, its identifiers each taken with its dotted parts, and a part that is the last part of a
declared name taken as a call of every declaration of that name. So a call is over-read where two declarations share a last part (printed
AMBIGUOUS in the chain beside the count of them), and never under-read but where a name is reached by no identifier of the text (a
notation, an instance found by the elaborator, a `simp` set): such a declaration reads NO and the bank says that NO means "no chain by
name". The bank says of no row that it holds or fails ((R483)(6)(c)).
FOR strip, each use's line in its own terms, printed; a line of a file under Schema/ZQ/ or of SaltCheckSimplicity.lean has each numeral
masked ((R483)(15)). No other line of a file is printed.

  python -X utf8 -u tools/b873_field_use.py control          the planted controls, printed
  python -X utf8 -u tools/b873_field_use.py dry <rev>        the controls, then the bank printed, nothing written
  python -X utf8 -u tools/b873_field_use.py write <rev>      the same, then data/b873_field_use.txt written whole (a scratch name moved over it)
"""
import collections
import os
import re
import subprocess
import sys

T = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(T)
OUT = os.path.join(ROOT, 'data', 'b873_field_use.txt')
EF = 'D:/SIDE-explicit-formula'
NL = '\n'
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

FIELDS = ('strip', 'reflect_mem', 'mult_reflect', 'count')
CONTROLS = (('one_le_mult', 'SIDEExplicitFormula/Schema/Converse.lean', 170), ('finite_window', 'SIDEExplicitFormula/PowerWindow.lean', 336))
ROOTS = (('h2_sign_cfg_imp_online', 'SIDEExplicitFormula/Schema/Converse.lean'), ('online_imp_h2_sign_cfg', 'SIDEExplicitFormula/Schema/Config.lean'))
EXCLUDE = ('SIDEExplicitFormula/Schema/Instances.lean',)
MASKED = ('SIDEExplicitFormula/Schema/ZQ/', 'SaltCheckSimplicity.lean')
DECL = re.compile(r'^\s*(?:@\[[^\]]*\]\s*)?(?:(?:noncomputable|private|protected|partial|unsafe)\s+)*'
                  r'(def|theorem|lemma|structure|abbrev|instance|class|inductive)\s+([^\s:({\[]+)')
IDENT = re.compile(r"[A-Za-z_\u0370-\u03ff\u1d00-\u1dbf][A-Za-z0-9_'!?\u0370-\u03ff\u1d00-\u1dbf\u2080-\u209c.]*")


def git(*a):
    r = subprocess.run(['git', '-C', EF] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode:
        sys.exit('### git %s exit %d -- NOTHING WRITTEN' % (' '.join(a[:2]), r.returncode))
    return r.stdout.replace('\r', '')


def strip_comments(text):
    """comments replaced by spaces, the line ends kept, so that each line keeps its number; nested block comments taken by depth."""
    out, i, depth, n = [], 0, 0, len(text)
    while i < n:
        if text.startswith('/-', i):
            depth += 1
            out.append('  ')
            i += 2
            continue
        if depth and text.startswith('-/', i):
            depth -= 1
            out.append('  ')
            i += 2
            continue
        if depth:
            out.append('\n' if text[i] == '\n' else ' ')
            i += 1
            continue
        if text.startswith('--', i):
            j = text.find('\n', i)
            j = n if j < 0 else j
            out.append(' ' * (j - i))
            i = j
            continue
        out.append(text[i])
        i += 1
    return ''.join(out)


def mask(p, line):
    return re.sub(r'\d', '#', line) if any(m in p for m in MASKED) else line


def reads(field, lines):
    """[(line_no, how)] of the field read in the comment-stripped lines: a projection, or a part of an anonymous constructor."""
    # ### mended at b873 after its first dry run ran past 600 s: the pattern that took the name before the dot by an open run of name
    # ### characters backtracked at every position of every line; the dot and the field are found first and the name read backward from it
    proj = re.compile(r'\.%s(?![\w\'])' % re.escape(field))
    word = re.compile(r'(?<![\w.\'])%s(?![\w\'])' % re.escape(field))
    out = []
    for i, l in enumerate(lines, 1):
        # ### a projection: the part before the dot a term (one letter, a name opening in lower case, a bracket) or a structure of the
        # ### schema (a name holding Config); a library namespace (Finset.count, List.count) is no read of the field
        segs = []
        for m in proj.finditer(l) if ('.' + field) in l else ():
            j = m.start()
            while j > 0 and (l[j - 1].isalnum() or l[j - 1] in "_'" or '\u0370' <= l[j - 1] <= '\u03ff' or '\u2080' <= l[j - 1] <= '\u209c'):
                j -= 1
            s = l[j:m.start()]
            if s or (m.start() > 0 and l[m.start() - 1] in ')]'):
                segs.append(s or ')')
        if any(s in ('', ')', ']') or s.endswith((')', ']')) or len(s) == 1 or not s[0].isupper() or 'Config' in s for s in segs):
            out.append((i, 'PROJECTION'))
            continue
        if word.search(l) and re.match(r'^\s*%s\s*:' % re.escape(field), l) is None:
            if '⟨' in l and any(word.search(part) for part in re.findall(r'⟨([^⟨⟩]*)⟩', l)):
                out.append((i, 'PATTERN'))
    return out


def corpus(rev):
    files = [p for p in git('ls-tree', '-r', '--name-only', rev).split(NL) if p.endswith('.lean') and p not in EXCLUDE]
    C = {}
    for p in files:
        raw = git('show', '%s:%s' % (rev, p))
        C[p] = (raw.split(NL), strip_comments(raw).split(NL))
    return C


def declarations(C):
    """{file: [(line, kind, name)]} and {last part: [(file, line, name)]}."""
    D, by = {}, collections.defaultdict(list)
    for p, (_raw, src) in C.items():
        ds = []
        for i, l in enumerate(src, 1):
            m = DECL.match(l)
            if m:
                ds.append((i, m.group(1), m.group(2)))
                by[m.group(2).split('.')[-1]].append((p, i, m.group(2)))
        D[p] = ds
    return D, by


def holder(ds, line):
    k = [d for d in ds if d[0] <= line]
    return k[-1] if k else None


# ### mended at b873 after the first dry run that finished: a kernel declaration whose name is a library name's last part (a `sum` of
# ### configurations, reached by `Finset.sum`) was read as called; a part that stands straight after one of these namespaces in its
# ### identifier is a call of the library's name and gives an edge of the by-name reading alone, not of the strict one
LIB = ('Finset', 'Finsupp', 'Set', 'List', 'Multiset', 'Nat', 'Int', 'Real', 'Complex', 'Function', 'Filter', 'MeasureTheory', 'Summable',
       'HasSum', 'Polynomial', 'Matrix', 'Fin', 'Option', 'Prod', 'Equiv', 'Submodule', 'Finite', 'Fintype', 'Metric', 'Asymptotics',
       'intervalIntegral', 'Topology', 'ContinuousLinearMap', 'Module', 'Basis', 'Order', 'Iff', 'Eq', 'Or', 'And', 'Exists', 'Classical')


def kernel_spaces(C, D):
    """every namespace the kernel's files open and every part of a name they declare: a segment of these is the kernel's own."""
    out = set()
    for p, (_raw, src) in C.items():
        for l in src:
            m = re.match(r'^\s*namespace\s+(\S+)', l)
            if m:
                out.update(m.group(1).split('.'))
    for ds in D.values():
        for (_i, _k, nm) in ds:
            out.update(nm.split('.'))
    return out


def calls_of(C, D, by):
    """({(file, line): set of (file, line)} by name, the same with the edges a library name alone gives left out), from each
    declaration's body. ### mended at b873 again, after the second write read ContDiff.sum as a call of the kernel's `sum`: a part is
    reached by a library name where the segment before it opens with a capital, is longer than one letter and is no namespace and no part
    of a name of the kernel's own (LIB above is kept as the names the first mend listed; the rule reads them all)."""
    KS = kernel_spaces(C, D)
    G, S = {}, {}
    for p, ds in D.items():
        src = C[p][1]
        for j, (i, _k, nm) in enumerate(ds):
            end = ds[j + 1][0] - 1 if j + 1 < len(ds) else len(src)
            body = NL.join(src[i - 1:end])
            body = body.split(nm, 1)[1] if nm in body else body
            tgt, strict = set(), set()
            for w in IDENT.findall(body):
                segs = w.split('.')
                for k, part in enumerate(segs):
                    prev = segs[k - 1] if k > 0 else ''
                    lib = k > 0 and (prev in LIB or (len(prev) > 1 and prev[0].isupper() and prev not in KS))
                    for (q, qi, qn) in by.get(part, ()):
                        if (q, qi) != (p, i):
                            tgt.add((q, qi))
                            if not lib:
                                strict.add((q, qi))
            G[(p, i)] = tgt
            S[(p, i)] = strict
    return G, S


def chains(G, root):
    """{node: parent} by breadth from root."""
    par, todo = {root: None}, collections.deque([root])
    while todo:
        u = todo.popleft()
        for v in sorted(G.get(u, ())):
            if v not in par:
                par[v] = u
                todo.append(v)
    return par


def chain_text(par, node, names, by, S=None):
    path = []
    while node is not None:
        path.append(node)
        node = par[node]
    path.reverse()
    out = []
    for k_, n in enumerate(path):
        nm = names[n]
        k = len(by.get(nm.split('.')[-1], ()))
        lib = S is not None and k_ > 0 and n not in S.get(path[k_ - 1], ())
        out.append(nm + (' (AMBIGUOUS %d)' % k if k > 1 else '') + (' [BY A LIBRARY NAME]' if lib else ''))
    return ' -> '.join(out)


def build(rev, C=None):
    full = git('rev-parse', rev + '^{commit}').strip() if C is None else rev
    C = corpus(full) if C is None else C
    D, by = declarations(C)
    names = {(p, i): nm for p, ds in D.items() for (i, _k, nm) in ds}
    G, S = calls_of(C, D, by)
    roots = []
    for nm, p in ROOTS:
        k = [(p, i) for (i, _k, n) in D.get(p, []) if n == nm]
        roots.append((nm, p, k[0] if len(k) == 1 else None))
    pars = [(nm, chains(G, r) if r else None, chains(S, r) if r else None) for nm, _p, r in roots]
    rows = {}
    for f in FIELDS + tuple(c[0] for c in CONTROLS):
        rs = []
        for p in sorted(C):
            for (i, how) in reads(f, C[p][1]):
                h = holder(D[p], i)
                node = (p, h[0]) if h else None
                calls = []
                for nm, par, spar in pars:
                    if par is None:
                        calls.append((nm, 'NOT TRACED (the root not found once)', 'NOT TRACED'))
                    else:
                        by_name = ('YES: ' + chain_text(par, node, names, by, S)) if node in par else 'NO'
                        strict = ('YES: ' + chain_text(spar, node, names, by)) if node in spar else 'NO'
                        calls.append((nm, by_name, strict))
                rs.append((p, i, how, h[2] if h else '(no declaration above)', calls, mask(p, C[p][0][i - 1].strip())))
        rows[f] = rs
    return full, roots, rows


def render(full, roots, rows, ctl):
    L = ['b873 -- (R483)(6)(c): WHERE THE CONVERSE USES EACH FIELD THAT STAYS NOT DECIDED, READ IN SIDE-explicit-formula AT %s (tools/b873_field_use.py)' % full[:8], '',
         '### Every Lean file of the tree at the commit but Schema/Instances.lean, comments stripped; a read is a projection `X.field` or a part of an',
         '### anonymous constructor that names the field. The calls are read by name, a name`s last part taken as a call of each declaration of that',
         '### name (AMBIGUOUS n where n share it): YES carries its chain; NO means no chain by name. A link reached only by a library namespace',
         '### (Finset.sum calling a kernel `sum`) is marked [BY A LIBRARY NAME], and THE STRICT READING, beside it, is the same read with those links',
         '### left out. The bank says of no row that it holds or fails.',
         '### A line of a file under Schema/ZQ/ or of SaltCheckSimplicity.lean is printed with each numeral masked; lines are printed for strip alone.', '',
         '## THE CONTROLS, BEFORE THE ROWS']
    L += ['  %s: %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    L += ['', '## THE TWO ROOTS']
    for nm, p, r in roots:
        L.append('  %s -- %s :%s' % (nm, p, r[1] if r else 'NOT FOUND ONCE'))
    foot = []
    for f in FIELDS + tuple(c[0] for c in CONTROLS):
        rs = rows[f]
        decls = sorted(set((p, d) for p, _i, _h, d, _c, _l in rs))
        ycount = [sum(1 for r in rs if r[4][k][1].startswith('YES')) for k in range(len(ROOTS))]
        scount = [sum(1 for r in rs if r[4][k][2].startswith('YES')) for k in range(len(ROOTS))]
        L += ['', '## %s%s -- reads %d in %d declarations ; read in a declaration %s calls %d (strict %d), %s calls %d (strict %d)' % (
            f, ' (A CONTROL ON THE READ)' if f in [c[0] for c in CONTROLS] else '', len(rs), len(decls), ROOTS[0][0], ycount[0], scount[0],
            ROOTS[1][0], ycount[1], scount[1])]
        for p, i, how, d, calls, line in rs:
            L.append('  %s :%d -- %s -- in %s' % (p, i, how, d))
            for nm, c, s in calls:
                L.append('      %s: %s' % (nm, c))
                if s != c:
                    L.append('        THE STRICT READING: %s' % s)
            if f == 'strip':
                L.append('      THE LINE: %s' % line)
        foot.append('%s %d (%d, %d ; strict %d, %d)' % (f, len(rs), ycount[0], ycount[1], scount[0], scount[1]))
    L += ['', '### ### **THE FIELD-USE READ AT %s: READS (BY THE CONVERSE, BY THE FORWARD HALF) %s ; CONTROLS %d OF %d AS WANTED.**' % (
        full[:8], ' ; '.join(foot), sum(1 for _w, o in ctl if o), len(ctl))]
    return NL.join(L) + NL


def planted():
    """a corpus of three files: a root that calls a helper through a second, a field read in each and in an uncalled one, a comment."""
    a = ['theorem h2_sign_cfg_imp_online (C : W) : P := by', '  exact step_one C', '',
         'theorem step_one (C : W) : P := by', '  -- C.mult_reflect in a comment is no read', '  exact step_two C.toZeroConfig',
         'theorem lone (C : W) : Q := C.mult_reflect']
    b = ['theorem step_two (Z : Z0) : P := by', '  have := Z.reflect_mem', '  obtain ⟨c, m, o, strip, r⟩ := Z', '  exact foo',
         'structure Z0 where', '  strip : Prop']
    c = ['theorem online_imp_h2_sign_cfg (C : W) : Q := by', '  exact C.count', 'theorem libc (s : Finset N) : R := Finset.count s',
         'theorem byname (C : W) : R := WeilConfig.count C',
         'theorem withlib (C : W) : R := by', '  exact Finset.sum C step_one', 'theorem sum (Z : Z0) : P := Z.finite_window']   # ### the plant of the library-name mend
    C = {}
    for p, s in (('SIDEExplicitFormula/Schema/Converse.lean', a), ('SIDEExplicitFormula/X.lean', b), ('SIDEExplicitFormula/Schema/Config.lean', c),
                 ('SIDEExplicitFormula/Schema/ZQ/Planted.lean', ['theorem inbox (Z : Z0) : R := Z.strip 7'])):
        t = NL.join(s)
        C[p] = (t.split(NL), strip_comments(t).split(NL))
    return C


def controls(rows_real=None):
    out = []
    _f, _r, rows = build('planted0', planted())
    g = lambda f: [(p.rsplit('/', 1)[-1], i, how, d, [c[1][:3] for c in calls]) for p, i, how, d, calls, _l in rows[f]]
    out.append(('a projection through a chain of two calls read YES (reflect_mem in step_two)', g('reflect_mem') == [('X.lean', 2, 'PROJECTION', 'step_two', ['YES', 'NO'])]))
    out.append(('a read in a declaration no root calls read NO, a comment`s mention not read (mult_reflect)', g('mult_reflect') == [('Converse.lean', 7, 'PROJECTION', 'lone', ['NO', 'NO'])]))
    out.append(('a part of an anonymous constructor read as PATTERN, a structure`s own field line not read (strip)',
                [x[:4] for x in g('strip')] == [('Planted.lean', 1, 'PROJECTION', 'inbox'), ('X.lean', 3, 'PATTERN', 'step_two')]))
    out.append(('a read by the forward half alone read YES for it and NO for the converse, a library namespace`s count not read, the schema`s by name read (count)',
                g('count') == [('Config.lean', 2, 'PROJECTION', 'online_imp_h2_sign_cfg', ['NO', 'YES']), ('Config.lean', 4, 'PROJECTION', 'byname', ['NO', 'NO'])]))
    # ### withlib is reached by no root, so it cannot test a chain; the root of the forward half calls nothing, so the plant stands on
    # ### step_one: make a second corpus where the root calls withlib, whose Finset.sum reaches the kernel's `sum`
    C2 = planted()
    a2 = ['theorem h2_sign_cfg_imp_online (C : W) : P := by', '  exact withlib C']
    C2['SIDEExplicitFormula/Schema/Converse.lean'] = (a2, a2)
    _f2, _r2, rows2 = build('planted1', C2)
    fw = [(p.rsplit('/', 1)[-1], d, calls[0][1][:3], calls[0][2][:3], '[BY A LIBRARY NAME]' in calls[0][1]) for p, _i, _h, d, calls, _l in rows2['finite_window']]
    out.append(('a kernel `sum` reached only by Finset.sum read YES by name with its link marked, NO in the strict reading', fw == [('Config.lean', 'sum', 'YES', 'NO', True)]))
    # ### the second mend's plant: ContDiff, a library namespace no list named, and W.sum, a kernel structure's own (W declared in the plant)
    C3 = planted()
    c3 = ['theorem online_imp_h2_sign_cfg (C : W) : Q := by', '  exact ContDiff.sum C', 'theorem sum (Z : Z0) : P := Z.finite_window',
          'structure W where', '  x : Prop', 'theorem byW (C : W) : R := W.sum C']
    C3['SIDEExplicitFormula/Schema/Config.lean'] = (c3, c3)
    a3 = ['theorem h2_sign_cfg_imp_online (C : W) : P := by', '  exact byW C']
    C3['SIDEExplicitFormula/Schema/Converse.lean'] = (a3, a3)
    _f3, _r3, rows3 = build('planted2', C3)
    fw3 = [(d, calls[0][2][:3], calls[1][1][:3], calls[1][2][:3]) for _p, _i, _h, d, calls, _l in rows3['finite_window']]
    out.append(('ContDiff.sum read as a library name (the forward half YES by name, NO strict), W.sum of a kernel structure strict (the converse YES strict)',
                fw3 == [('sum', 'YES', 'YES', 'NO')]))
    out.append(('a line of a file under Schema/ZQ/ printed with its numeral masked', [l for p, _i, _h, _d, _c, l in rows['strip'] if 'ZQ' in p] == ['theorem inbox (Z : Z#) : R := Z.strip #']))   # ### mended at its first control run: every numeral of the line masked, the planted type's among them
    out.append(('strip_comments keeps the count of lines and strips a nested block', strip_comments('a /- b /- c -/ d -/ e\nf -- g\nh').split(NL) == ['a' + ' ' * 19 + 'e', 'f     ', 'h']))
    if rows_real is not None:
        for f, p, i in CONTROLS:
            hit = [r for r in rows_real[f] if r[0] == p and r[1] == i]
            out.append(('%s found at %s :%d with YES for %s' % (f, p.split('/', 1)[1], i, ROOTS[0][0]), len(hit) == 1 and hit[0][4][0][1].startswith('YES')))
    return out


def main():
    a = sys.argv[1:]
    if a[:1] == ['control'] and len(a) == 1:
        c = controls()
        for w, o in c:
            print('  %s: %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED'))
        print('### ### **THE PLANTED CONTROLS: %d OF %d AS WANTED.**' % (sum(1 for _w, o in c if o), len(c)))
        sys.exit(0 if all(o for _w, o in c) else 1)
    if a[:1] in (['dry'], ['write']) and len(a) == 2:
        c0 = controls()
        if not all(o for _w, o in c0):
            sys.exit('### A PLANTED CONTROL NOT AS WANTED -- NOTHING READ, NOTHING WRITTEN')
        full, roots, rows = build(a[1])
        ctl = controls(rows)
        t = render(full, roots, rows, ctl)
        print(t)
        if not all(o for _w, o in ctl) or not all(r for _n, _p, r in roots):
            sys.exit('### A CONTROL NOT AS WANTED OR A ROOT NOT FOUND -- NOTHING WRITTEN')
        if a[0] == 'write':
            tmp = OUT + '.part'
            with open(tmp, 'w', encoding='utf-8', newline='') as f:
                f.write(t)
            os.replace(tmp, OUT)
            print('WROTE data/b873_field_use.txt', t.count(NL), 'lines')
        return
    sys.exit(__doc__)


if __name__ == '__main__':
    main()
