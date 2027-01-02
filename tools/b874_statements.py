# -*- coding: utf-8 -*-
"""tools/b874_statements.py -- (R484)(6)(a): THE BANK OF THE BUILD'S STATEMENTS, for the papers act that follows, made while the run of
(5)(c) goes: data/b874_statements.txt, read from the act's new files of (3)(g) (the worklist's NEW_LEAN_FILES) at the commit to be tagged,
the head of push-b874-line; read only in the kernel (git show at the commit; no file of the kernel is opened from its working tree and none is
written). SET AT b874 STEP ZERO from b873's tool as the fold carried it (data/b874_carry_statements.txt).
(i) EVERY DECLARATION of those files, each to its `:=`, with its name, its kind, its file and its line, in the order of the files as the
build wrote them.
(ii) THE STATEMENTS A PAPER MAY CITE, set apart at the head, each whole with the lines of its docstring: CITE below, the clause's list in its
order (the three definitions of [T](1); the pole shape of [T](2); the four conditions in one statement of [T](3)(vii), with the set and its
membership; and, where built, the smoothed sum with its two conditions, the transform's identity, the seven in one statement and the
statement on the bound; set at b874 component 6 before the first run, the carried copy having held b873's five). An item "where built"
whose file does not stand at the commit is printed NOT BUILT and is no miss.
(iii) FOR EACH OF THOSE, ITS HYPOTHESES as the file binds them (the binder groups before the statement's colon), printed, and the readings
of the route check of (5)(a) by its bank and line (ROUTE below, read from its bank at the run).
(iv) FOR THE JOINING STATEMENT (CRITERION below, the carried name kept), the names its proof body calls, read from the file, each with its
file and line.
(v) WHERE THE TAG IS CUT the head gives the tag and its commit (--tag, read peeled to the commit at the kernel's clone), each line number one at
the tag. The bank says of no statement what its grade is. No figure of a zero is computed or printed, and no numeral of the box ((15)).

  python -X utf8 -u tools/b874_statements.py control                  the planted controls, printed
  python -X utf8 -u tools/b874_statements.py dry <rev> [--tag <t>]    prints the bank, writes nothing
  python -X utf8 -u tools/b874_statements.py write <rev> [--tag <t>]  writes data/b874_statements.txt (whole, by a scratch name moved over it)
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
import b874_worklist as K   # noqa: E402

EF = 'D:/SIDE-explicit-formula'
PSI = 'SIDEExplicitFormula/Schema/Field23/Psi/'
LISTED = [p for k, p, _a, _b in K.NEW_LEAN_FILES if k == EF]   # ### SET AT b874 ((R484)(6)(a)): the new files of the list of (3)(g), read where each stands at the commit
FILES = list(LISTED)
OUT = os.path.join(D, 'b874_statements.txt')
NL = '\n'
# ### (5)(ii): the clause's items, each with the names the seat reads as answering it (the order the clause gives)
LSD = 'SIDEExplicitFormula/Schema/ZQ/LastStep/'
# ### SET AT b874 component 6 before its first run (the carried copy held b873's five items, the carry's shift), (R484)(6)(a) in the clause's
# ### order; the third field: the file of an item "where built"; an item whose file does not stand at the commit names no declaration (no
# ### name of a file not written is guessed) and is printed NOT BUILT
CITE = (('the three definitions of [T](1)', ('LastStepConditions', 'WindowBound', 'ArchiveLastStep'), None),
        ('the pole shape of [T](2)', ('entire_pole_shape',), None),
        ('the four conditions in one statement of [T](3)(vii), with the set and its membership', ('zq_poleSide', 'zqPosZeros', 'mem_zqPosZeros_iff'), None),
        ('the smoothed sum with its two conditions, where built', ('rampQ', 'GRampQ', 'gRampQ', 'gRampQ_measurable', 'gRampQ_growth'), LSD + 'Ramp.lean'),
        ('the transform`s identity, where built', (), LSD + 'Transform.lean'),
        ('the seven in one statement, where built', (), LSD + 'Assembled.lean'),
        ('the statement on the bound, where built, with the lines of its docstring that name its premise', (), LSD + 'Assembled.lean'))
CRITERION = 'zq_poleSide'   # ### (R484)(6)(a): "FOR THE STATEMENT OF THE FOUR CONDITIONS AND, WHERE BUILT, FOR THE SEVEN, the names its proof body calls" (the seven not built: its file does not stand)
# ### b874: the kernel's names outside the build that the statement of the four may call, each read at its file at the commit; none named,
# ### the build's own names read from the new files
EXTERNAL = {}
# ### (5)(iii): the three readings of the route checks, each by its bank and the opening of its line (read from the bank at the run)
ROUTE = (('b874', 'data/b874_route_check.txt', '### ### **THE ROUTE CHECK:'),)   # ### SET AT b874: the one route check of (5)(a), by its foot line
DECL = re.compile(r'^\s*(?:@\[[^\]]*\]\s*)?((?:noncomputable\s+|private\s+|protected\s+)*)(def|theorem|lemma|structure|abbrev|instance|class|inductive)\s+([^\s:({\[]+)')
IDENT = re.compile(r"[A-Za-z_\u0370-\u03ff][A-Za-z0-9_'\u0370-\u03ff.]*")


def git(*a):
    r = subprocess.run(['git', '-C', EF] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode:
        sys.exit('### git %s exit %d -- NOTHING WRITTEN' % (' '.join(a[:2]), r.returncode))
    return r.stdout.replace('\r', '')


def cut(src, i):
    """the declaration at line i (1-based) of src to its first `:=`, the lines joined; (text, last line). MENDED AT b874 component 6 before
    its first write: a structure is read whole to its last field (its first blank line), and a declaration in the `where` form is cut at
    its `where` (the carried copy ran both into the next declaration)."""
    s = []
    struct = bool(re.search(r'(^|\s)structure\s', src[i - 1]))
    for k in range(i - 1, len(src)):
        if struct:
            if not src[k].strip():
                break
            s.append(src[k])
            continue
        s.append(src[k])
        if ':=' in src[k] or re.search(r'\swhere\s*$', src[k]):
            break
    t = NL.join(s)
    if struct:
        return t.rstrip(), i + len(s) - 1
    if ':=' in t:
        return t[:t.index(':=')].rstrip(), i + len(s) - 1
    return re.sub(r'\s+where\s*$', '', t.rstrip()), i + len(s) - 1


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
    FILES[:] = [p for p in LISTED if subprocess.run(['git', '-C', EF, 'cat-file', '-e', '%s:%s' % (full, p)], capture_output=True).returncode == 0]
    R = read(full)
    where = {}
    for p, src, ds in R:
        for (i, mods, kind, nm) in ds:
            where.setdefault(nm, []).append((p, i, kind, src))
    known = set(where)
    L = ['b874 -- (R484)(6)(a): THE BANK OF THE BUILD`S STATEMENTS, READ FROM THE NEW FILES OF (3)(g) AT %s (tools/b874_statements.py) ; listed %d, standing at the commit %d' % (
        full[:8], len(LISTED), len(R)), '']
    if tag and tagged == full:
        L.append('### THE TAG: %s at %s (read peeled at the kernel`s clone); each line number below is one at the tag.' % (tag, full))
    elif tag:
        L.append('### THE TAG NAMED %s DOES NOT READ AT %s (it reads %s): NOT GIVEN AS THE TAG.' % (tag, full[:8], tagged[:8] if tagged else 'ABSENT'))
    else:
        L.append('### THE COMMIT TO BE TAGGED: %s, the head of the branch of the build push-b874-line; NO TAG AT THE WRITING (the head names it where it is cut).' % full)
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
    for item, names, built in CITE:
        L += ['', '### %s' % item.upper()]
        if built and built not in FILES:
            L.append('  NOT BUILT: %s does not stand at the commit (no miss)' % built)
            continue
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
    L += ['', '### THE READING OF THE ROUTE CHECK, BY ITS BANK AND LINE (the same for each statement above)']
    for act, bank, n, line in rt:
        L.append('  %s: relay %s :%s -- %s' % (act, bank, n, line))
    cr = where.get(CRITERION, [])
    calls = None
    if len(cr) == 1:
        p, i, _k, src = cr[0]
        ds = [d for (pp, s_, ds_) in R if pp == p for d in ds_]
        calls = body_calls(src, ds, CRITERION, known | set(EXTERNAL))
    L += ['', '## (iv) THE NAMES THE PROOF BODY OF THE STATEMENT OF THE FOUR CONDITIONS CALLS (%s, read from the file, comments stripped), of the build and of the kernel ; THE SEVEN IN ONE STATEMENT: NOT BUILT, its file not standing' % CRITERION]
    if calls is None:
        L.append('  THE STATEMENT OF THE FOUR CONDITIONS NOT FOUND ONCE')
    else:
        for nm in calls:
            if nm in where:
                for (p, i, kind, _s) in where[nm]:
                    L.append('  %s %s -- %s :%d (the build)' % (kind, nm, p, i))
            else:
                es = git('show', '%s:%s' % (full, EXTERNAL[nm])).split(NL)
                at = [(i, m.group(2)) for i, l in enumerate(es, 1) for m in [DECL.match(l)] if m and m.group(3) == nm]
                L.append('  %s %s -- %s :%s (the kernel)' % (at[0][1] if len(at) == 1 else '?', nm, EXTERNAL[nm], at[0][0] if len(at) == 1 else 'NOT FOUND ONCE'))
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
    L += ['', '### ### **THE STATEMENTS BANK: FILES %d ; DECLARATIONS %d ; CITABLE ITEMS %d, NAMES %d, NOT FOUND %d%s ; ROUTE READINGS %d OF 1 ; THE JOINING STATEMENT`S CALLS %s ; AT %s%s.**' % (
        len(R), n, len(CITE), sum(len(x[1]) for x in CITE), len(missing), (' (%s)' % ', '.join(missing)) if missing else '',
        sum(1 for r in rt if r[2]), 'NOT FOUND' if calls is None else len(calls), full[:8], (' ; THE TAG %s' % tag) if tag and tagged == full else ' ; NO TAG')]
    ok = not missing and all(r[2] for r in rt) and calls is not None and len(R) >= 2 and (not tag or tagged == full)
    return NL.join(L) + NL, ok


def controls():
    out = []
    src = ['/-- the doc', '  of x. -/', '@[simp]', 'theorem foo (a : Nat) {b : Nat} [Inst b] (h : a = b) :', '    a + 0 = b := by', '  simp [h]', 'def bar : Nat := 3']
    st, last = cut(src, 4)
    out.append(('a statement cut at its first := over two lines', st.endswith('a + 0 = b') and last == 5))
    out.append(('its docstring found above an attribute', docstring(src, 4) == ['/-- the doc', '  of x. -/']))
    out.append(('its four binders read, the colon of a binder not taken', binders(st, 'foo') == ['(a : Nat)', '{b : Nat}', '[Inst b]', '(h : a = b)']))
    out.append(('a statement with no binder reads none', binders('theorem baz : 1 = 1', 'baz') == []))
    sx = ['structure S (g : Nat) : Prop where', '  a : g = g', '  b : True', '', '/-- next -/', 'def W : Nat := 1', 'theorem z : S 0 where', '  a := rfl']
    out.append(('a structure read whole to its last field, the next declaration not taken', cut(sx, 1) == ('structure S (g : Nat) : Prop where\n  a : g = g\n  b : True', 3)))
    out.append(('a theorem in the where form cut at its where', cut(sx, 7) == ('theorem z : S 0', 7)))
    out.append(('no docstring where none stands', docstring(src, 7) == []))
    ds = [(4, '', 'theorem', 'foo'), (7, '', 'def', 'bar')]
    src2 = ['theorem crit : P := by', '  -- uses bar in a comment', '  exact foo.trans bar_x', 'def bar_x : Nat := 1']
    c = body_calls(src2, [(1, '', 'theorem', 'crit'), (4, '', 'def', 'bar_x')], 'crit', {'crit', 'foo', 'bar', 'bar_x'})
    out.append(('the criterion`s calls read from its body, a name in a comment not read', c == ['foo', 'bar_x']))
    out.append(('the files listed six, the new files of (3)(g)', len(LISTED) == 6))
    out.append(('the citable list seven items, four of them where built', len(CITE) == 7 and sum(1 for c in CITE if c[2]) == 4 and all(c[2] in LISTED for c in CITE if c[2])))
    c2 = body_calls(['theorem crit : P := by', '  exact ext_name C.toWeilConfig h'], [(1, '', 'theorem', 'crit')], 'crit', {'crit', 'ext_name'})
    out.append(('a call of a planted kernel name outside the build read from the body', c2 == ['ext_name']))
    c3 = body_calls(['theorem four : P :=', '  ⟨zqPosZeros_pos, PhiQ_diff⟩'], [(1, '', 'theorem', 'four')], 'four', {'four', 'zqPosZeros_pos', 'PhiQ_diff'})
    out.append(('an anonymous constructor`s parts read as calls', c3 == ['zqPosZeros_pos', 'PhiQ_diff']))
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
                # ### mended at b874 after the tag was cut: data/b874_statements.txt was pushed, and a pushed bank is never rewritten
                # ### (tools/standing/pushcheck.py); the form with the tag is a bank of its own, written once (mode x)
                out = os.path.join(D, 'b874_statements_tagged.txt')
                with open(out, 'x', encoding='utf-8', newline='') as f:
                    f.write(t)
                print('WROTE data/b874_statements_tagged.txt', t.count(NL), 'lines')
                return
            tmp = OUT + '.part'
            with open(tmp, 'w', encoding='utf-8', newline='') as f:
                f.write(t)
            os.replace(tmp, OUT)
            print('WROTE data/b874_statements.txt', t.count(NL), 'lines')
        return
    sys.exit(__doc__)


if __name__ == '__main__':
    main()
