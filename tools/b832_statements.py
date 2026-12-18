# -*- coding: utf-8 -*-
"""tools/b832_statements.py -- (R442)(5): THE BANK OF THE BUILD'S STATEMENTS, for the papers act, made while the run of (4) goes:
data/b832_statements.txt, read from the files of SIDEExplicitFormula/Schema/Field23/Psi/ at the commit to be tagged (4a5ce557), read only
in the kernel (git show at the commit; no file of the kernel is opened from its working tree and none is written).

(i) EVERY DECLARATION of those files, each to its `:=`, with its name, its kind, its file and its line, in the order of the files as the
build wrote them (b829's four, b830's four, b831's six: the worklist's NEW_LEAN_FILES_B829, NEW_LEAN_FILES_B830, NEW_LEAN_FILES).
(ii) THE STATEMENTS A PAPER MAY CITE, set apart at the head, each whole with the lines of its docstring: CITE below, the seat's list of the
clause's items, each with the item it answers.
(iii) FOR EACH OF THOSE, ITS HYPOTHESES as the file binds them (the binder groups before the statement's colon), printed, and the three
readings of the route checks of b829, b830 and b831, each by its bank and line (ROUTE below, each line read from its bank at the run).
(iv) FOR THE CRITERION, the names of the build its proof body calls, read from the file, each with its file and line.
(v) WHERE THE TAG IS CUT the head gives the tag and its commit (--tag, read peeled to the commit at the kernel's clone), each line number one at
the tag. The bank says of no statement what its grade is. No figure of a zero is computed or printed ((14)).

  python -X utf8 -u tools/b832_statements.py control                  the planted controls, printed
  python -X utf8 -u tools/b832_statements.py dry <rev> [--tag <t>]    prints the bank, writes nothing
  python -X utf8 -u tools/b832_statements.py write <rev> [--tag <t>]  writes data/b832_statements.txt (whole, by a scratch name moved over it)
"""
import os
import re
import subprocess
import sys

T = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(T)
D = os.path.join(ROOT, 'data')
sys.path.insert(0, T)
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b832_worklist as K   # noqa: E402

EF = 'D:/SIDE-explicit-formula'
PSI = 'SIDEExplicitFormula/Schema/Field23/Psi/'
FILES = ([p for k, p, _a, _b in K.NEW_LEAN_FILES_B829 if k == EF] + [p for k, p, _a, _b in K.NEW_LEAN_FILES_B830 if k == EF]
         + [p for k, p, _a, _b in K.NEW_LEAN_FILES if k == EF])
OUT = os.path.join(D, 'b832_statements.txt')
NL = '\n'
# ### (5)(ii): the clause's items, each with the names the seat reads as answering it (the order the clause gives)
CITE = (('the definition psiLam', ('psiLam',)),
        ('the definition psiFn', ('psiFn',)),
        ('the functional equation', ('psiLam_one_sub', 'psiFn_FE')),
        ('the series for Re s > 1', ('psi_series', 'psiFn_LSeries')),
        ('the existence of an edge', ('psi_exists_edge',)),
        ('the two half-planes with no zero', ('psiLam_ne_zero_of_edge_le', 'psiLam_ne_zero_of_re_le')),
        ('the configuration with its membership statement', ('psiConfig', 'psiConfig_mem_iff')),
        ('the orders of the two functions set beside each other', ('psi_order_eq',)),
        ('the count', ('psi_exists_count', 'psiCount_holds')),
        ('the explicit formula with no pole term', ('psi_explicitFormula',)),
        ('the criterion', ('psi_criterion',)),
        ('the statement of the three arithmetic sides at the field', ('field23_psi_sides',)))
CRITERION = 'psi_criterion'
# ### (5)(iii): the three readings of the route checks, each by its bank and the opening of its line (read from the bank at the run)
ROUTE = (('b829', 'data/b829_route_check.txt', '### THE ROUTE CHECK:'),
         ('b830', 'data/b830_route_check.txt', '### THE ROUTE CHECK:'),
         ('b831', 'data/b831_route_check.txt', '### THE ROUTE CHECK:'))
DECL = re.compile(r'^\s*(?:@\[[^\]]*\]\s*)?((?:noncomputable\s+|private\s+|protected\s+)*)(def|theorem|lemma|structure|abbrev|instance|class|inductive)\s+([^\s:({\[]+)')
IDENT = re.compile(r"[A-Za-z_\u0370-\u03ff][A-Za-z0-9_'\u0370-\u03ff.]*")


def git(*a):
    r = subprocess.run(['git', '-C', EF] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode:
        sys.exit('### git %s exit %d -- NOTHING WRITTEN' % (' '.join(a[:2]), r.returncode))
    return r.stdout.replace('\r', '')


def cut(src, i):
    """the declaration at line i (1-based) of src to its first `:=`, the lines joined; (text, last line)."""
    s = []
    for k in range(i - 1, len(src)):
        s.append(src[k])
        if ':=' in src[k]:
            break
    t = NL.join(s)
    return (t[:t.index(':=')].rstrip() if ':=' in t else t.rstrip()), i + len(s) - 1


def docstring(src, i):
    """the docstring's lines just above line i (attribute lines skipped), or []."""
    k = i - 2
    while k >= 0 and src[k].strip().startswith('@['):
        k -= 1
    if k < 0 or not src[k].rstrip().endswith('-/'):
        return []
    j = k
    while j >= 0 and '/--' not in src[j]:
        j -= 1
    return src[j:k + 1] if j >= 0 else []


def binders(stmt, name):
    """the binder groups ((..), {..}, [..], ⦃..⦄) after the name and before the statement's top-level colon."""
    t = ' '.join(x.strip() for x in stmt.split(NL))
    p = t.find(name)
    if p < 0:
        return []
    t = t[p + len(name):]
    out, depth, cur = [], 0, ''
    OPEN, CLOSE = '({[⦃', ')}]⦄'
    for ch in t:
        if depth == 0 and ch == ':':
            break
        if ch in OPEN:
            depth += 1
        if depth > 0:
            cur += ch
        if ch in CLOSE:
            depth -= 1
            if depth == 0:
                out.append(cur.strip())
                cur = ''
    return out


def strip_comments(lines):
    t = NL.join(lines)
    t = re.sub(r'/-.*?-/', ' ', t, flags=re.S)
    return re.sub(r'--[^\n]*', ' ', t)


def read(rev):
    """[(file, src, [(line, mods, kind, name)])] for the files in FILES order at rev."""
    out = []
    for p in FILES:
        src = git('show', '%s:%s' % (rev, p)).split(NL)
        ds = []
        for i, l in enumerate(src, 1):
            m = DECL.match(l)
            if m:
                ds.append((i, m.group(1).strip(), m.group(2), m.group(3)))
        out.append((p, src, ds))
    return out


def body_calls(src, ds, name, known):
    """the build's names the proof body of `name` calls: the text after its `:=` to the next declaration, comments stripped."""
    k = [d for d in ds if d[3] == name]
    if len(k) != 1:
        return None
    i = k[0][0]
    nxt = [d[0] for d in ds if d[0] > i]
    end = (nxt[0] - 1) if nxt else len(src)
    t = strip_comments(src[i - 1:end])
    t = t[t.index(':=') + 2:] if ':=' in t else ''
    seen = []
    for w in IDENT.findall(t):
        for cand in [w] + w.split('.'):   # ### mended at its first control: a dotted call (foo.trans, Psi.psiLam) read by each of its parts
            if cand in known and cand != name and cand not in seen:
                seen.append(cand)
                break
    return seen


def build(rev, tag=None):
    full = git('rev-parse', rev + '^{commit}').strip()
    tagged = None
    if tag:
        tagged = subprocess.run(['git', '-C', EF, 'rev-parse', '-q', '--verify', tag + '^{commit}'], capture_output=True, text=True).stdout.strip()
    R = read(full)
    where = {}
    for p, src, ds in R:
        for (i, mods, kind, nm) in ds:
            where.setdefault(nm, []).append((p, i, kind, src))
    known = set(where)
    L = ['b832 -- (R442)(5): THE BANK OF THE BUILD`S STATEMENTS, READ FROM %s AT %s (tools/b832_statements.py)' % (PSI, full[:8]), '']
    if tag and tagged == full:
        L.append('### THE TAG: %s at %s (read peeled at the kernel`s clone); each line number below is one at the tag.' % (tag, full))
    elif tag:
        L.append('### THE TAG NAMED %s DOES NOT READ AT %s (it reads %s): NOT GIVEN AS THE TAG.' % (tag, full[:8], tagged[:8] if tagged else 'ABSENT'))
    else:
        L.append('### THE COMMIT TO BE TAGGED: %s, the head of the branch of the build push-b829-psi; NO TAG AT THE WRITING (the head names it where it is cut).' % full)
    L += ['### Read only, by git show at the commit, in the order the build wrote the files: %d files, %d declarations. Each statement is cut at its first `:=`.' % (
        len(R), sum(len(ds) for _p, _s, ds in R)),
          '### The bank says of no statement what its grade is: the grade is the navigator`s read, written in the papers act`s keys. No figure of a zero is printed.', '']
    rt = []
    for act, bank, opener in ROUTE:
        ls = open(os.path.join(ROOT, bank), encoding='utf-8').read().split(NL)
        k = [n for n, l in enumerate(ls, 1) if l.startswith(opener)]
        rt.append((act, bank, k[0] if len(k) == 1 else None, ls[k[0] - 1] if len(k) == 1 else None))
    L.append('## (ii), (iii) THE STATEMENTS A PAPER MAY CITE, EACH WHOLE WITH ITS DOCSTRING, ITS HYPOTHESES AND THE ROUTE CHECKS')
    missing = []
    for item, names in CITE:
        L += ['', '### %s' % item.upper()]
        for nm in names:
            if len(where.get(nm, [])) != 1:
                missing.append(nm)
                L.append('  %s: NOT FOUND ONCE (%d)' % (nm, len(where.get(nm, []))))
                continue
            p, i, kind, src = where[nm][0]
            st, last = cut(src, i)
            L.append('  %s %s -- %s :%d-:%d' % (kind, nm, p, i, last))
            for d in docstring(src, i):
                L.append('    | ' + d)
            for s in st.split(NL):
                L.append('    ' + s)
            bs = binders(st, nm)
            L.append('    THE HYPOTHESES AS THE FILE BINDS THEM: %s' % (' ; '.join(bs) if bs else 'NONE (no binder before the statement`s colon)'))
    L += ['', '### THE THREE READINGS OF THE ROUTE CHECKS, EACH BY ITS BANK AND LINE (the same three for each statement above)']
    for act, bank, n, line in rt:
        L.append('  %s: relay %s :%s -- %s' % (act, bank, n, line))
    cr = where.get(CRITERION, [])
    calls = None
    if len(cr) == 1:
        p, i, _k, src = cr[0]
        ds = [d for (pp, s_, ds_) in R if pp == p for d in ds_]
        calls = body_calls(src, ds, CRITERION, known)
    L += ['', '## (iv) THE NAMES OF THE BUILD THE CRITERION`S PROOF BODY CALLS (%s, read from the file, comments stripped)' % CRITERION]
    if calls is None:
        L.append('  THE CRITERION NOT FOUND ONCE')
    else:
        for nm in calls:
            for (p, i, kind, _s) in where[nm]:
                L.append('  %s %s -- %s :%d' % (kind, nm, p, i))
        L.append('  names %d' % len(calls))
    L += ['', '## (i) EVERY DECLARATION, EACH TO ITS `:=`, IN THE ORDER OF THE FILES AS THE BUILD WROTE THEM']
    n = 0
    for p, src, ds in R:
        L += ['', '### %s -- %d lines, %d declarations' % (p, len(src) - (1 if src and src[-1] == '' else 0), len(ds))]
        for (i, mods, kind, nm) in ds:
            st, last = cut(src, i)
            n += 1
            L.append('  [%d] %s%s %s -- :%d-:%d' % (n, (mods + ' ') if mods else '', kind, nm, i, last))
            for s in st.split(NL):
                L.append('    ' + s)
    L += ['', '### ### **THE STATEMENTS BANK: FILES %d ; DECLARATIONS %d ; CITABLE ITEMS %d, NAMES %d, NOT FOUND %d%s ; ROUTE READINGS %d OF 3 ; THE CRITERION`S CALLS %s ; AT %s%s.**' % (
        len(R), n, len(CITE), sum(len(x[1]) for x in CITE), len(missing), (' (%s)' % ', '.join(missing)) if missing else '',
        sum(1 for r in rt if r[2]), 'NOT FOUND' if calls is None else len(calls), full[:8], (' ; THE TAG %s' % tag) if tag and tagged == full else ' ; NO TAG')]
    ok = not missing and all(r[2] for r in rt) and calls is not None and len(R) == 14 and (not tag or tagged == full)
    return NL.join(L) + NL, ok


def controls():
    out = []
    src = ['/-- the doc', '  of x. -/', '@[simp]', 'theorem foo (a : Nat) {b : Nat} [Inst b] (h : a = b) :', '    a + 0 = b := by', '  simp [h]', 'def bar : Nat := 3']
    st, last = cut(src, 4)
    out.append(('a statement cut at its first := over two lines', st.endswith('a + 0 = b') and last == 5))
    out.append(('its docstring found above an attribute', docstring(src, 4) == ['/-- the doc', '  of x. -/']))
    out.append(('its four binders read, the colon of a binder not taken', binders(st, 'foo') == ['(a : Nat)', '{b : Nat}', '[Inst b]', '(h : a = b)']))
    out.append(('a statement with no binder reads none', binders('theorem baz : 1 = 1', 'baz') == []))
    out.append(('no docstring where none stands', docstring(src, 7) == []))
    ds = [(4, '', 'theorem', 'foo'), (7, '', 'def', 'bar')]
    src2 = ['theorem crit : P := by', '  -- uses bar in a comment', '  exact foo.trans bar_x', 'def bar_x : Nat := 1']
    c = body_calls(src2, [(1, '', 'theorem', 'crit'), (4, '', 'def', 'bar_x')], 'crit', {'crit', 'foo', 'bar', 'bar_x'})
    out.append(('the criterion`s calls read from its body, a name in a comment not read', c == ['foo', 'bar_x']))
    out.append(('the files fourteen, all under Psi/', len(FILES) == 14 and all(p.startswith(PSI) for p in FILES)))
    out.append(('the citable list twelve items', len(CITE) == 12))
    return out


def main():
    a = sys.argv[1:]
    if a[:1] == ['control']:
        c = controls()
        for w, o in c:
            print('  %s: %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED'))
        print('### ### **THE CONTROLS: %d OF %d AS WANTED.**' % (sum(1 for _w, o in c if o), len(c)))
        sys.exit(0 if all(o for _w, o in c) else 1)
    if a[:1] in (['dry'], ['write']) and len(a) in (2, 4):
        tag = a[3] if len(a) == 4 and a[2] == '--tag' else None
        c = controls()
        if not all(o for _w, o in c):
            sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
        t, ok = build(a[1], tag)
        print(t)
        print('the controls %d of %d as wanted ; the bank %s' % (len(c), len(c), 'WHOLE' if ok else 'NOT WHOLE'))
        if a[0] == 'write':
            if not ok:
                sys.exit('### THE BANK NOT WHOLE -- NOTHING WRITTEN')
            if tag:
                # ### mended at b832 after the tag was cut: data/b832_statements.txt was pushed, and a pushed bank is never rewritten
                # ### (tools/standing/pushcheck.py); the form with the tag is a bank of its own, written once (mode x)
                out = os.path.join(D, 'b832_statements_tagged.txt')
                with open(out, 'x', encoding='utf-8', newline='') as f:
                    f.write(t)
                print('WROTE data/b832_statements_tagged.txt', t.count(NL), 'lines')
                return
            tmp = OUT + '.part'
            with open(tmp, 'w', encoding='utf-8', newline='') as f:
                f.write(t)
            os.replace(tmp, OUT)
            print('WROTE data/b832_statements.txt', t.count(NL), 'lines')
        return
    sys.exit(__doc__)


if __name__ == '__main__':
    main()
