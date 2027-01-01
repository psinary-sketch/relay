# -*- coding: utf-8 -*-
"""b872_route_check.py -- (R482)(5)(a): THE ROUTE CHECK, by one tool under this act's name, carried from b871's (itself b831's;
data/b872_carry_route_check.txt) and WRITTEN AGAIN at b872 step zero for (R482)'s five readings, committed before its run; it reads the new
files and writes one bank, data/b872_route_check.txt.

(5)(a) as the ruling gives it: for each new theorem, its name, its file and line and its hypotheses as the file binds them, each printed;
and, of the new files together, five readings:
  (R1) WHETHER A NEW THEOREM BINDS A HYPOTHESIS THAT IS A STATEMENT ABOUT A FUNCTION, membership of the test class aside: YES with the
       line, or NO. Each binder group is read as a VARIABLE (its type one of ℝ, ℕ, ℤ, ℂ or ℝ → ℂ), THE TEST CLASS (`classK k`), or A
       HYPOTHESIS; every hypothesis is printed with its theorem and line, and it reads ABOUT A FUNCTION where it names a function of the
       kernel or of the library (FUNCS below) or applies a bound variable of function type.
  (R2) WHETHER THE PLANE STATEMENT of [T](1)(iv) (`plane_statement`) binds anything but its real number: YES with the line, or NO.
  (R3) WHETHER field23_minus_control, lc_eq_zero_iff_mul AND rQ_six_ne ARE CALLED BY NAME in the new files (in the code, comments blanked,
       outside a theorem's own line), and none of the three proved a second time (no new theorem whose statement is one of theirs as the
       kernel states it at the same commit): YES with each line, or NO.
  (R4) WHETHER ANY NEW STATEMENT ASSERTS THAT A ZERO EXISTS, the statement of [T](3)(ii) aside (a theorem whose proof calls
       zq_offline_zero_located, each set aside printed): a statement with `∃` whose variable stands in a carrier of a configuration, or at
       which a function of ZERO_OF is 0: YES with the line, or NO.
  (R5) WHETHER THE FILE OF (4)(c) HOLDS A NUMERAL OF THE BOX: the numerals of the corners' definitions in Schema/ZQ/OffZero/Box.lean are read
       at the same commit inside this tool and never printed; the file of (4)(c), comments included, is searched for each: YES with the line
       and the numeral not printed, or NO; the file not at the commit: NOT AT THIS COMMIT.
THE READING (b830's helpers, unchanged): each new file of tools/b872_worklist.py NEW_LEAN_FILES is read at a named commit of the kernel's
branch (git show <sha>:<path>, read only); comments are blanked before the code is read; the hypotheses of a theorem are its binder groups
between its name and the colon of its statement at bracket depth 0; its statement is its text from `theorem` to the first `:=`.
THE CONTROLS, run before every reading and printed, each planted: a theorem binding `(h : riemannZeta s = 0)` reads YES and one binding its
variables and `classK k` alone NO (R1); a plane statement binding a second hypothesis reads YES and one binding `(α : ℝ)` alone NO (R2); a
proof calling the three by name reads YES and one with a name in a comment alone NO, and a new theorem restating rQ_six_ne's statement is
caught (R3); a statement `∃ ρ ∈ zqZeroConfig.carrier, ...` reads YES, one with no `∃` NO, and one calling zq_offline_zero_located set aside
(R4); a planted numeral of a planted box found and a file with none clean (R5). A control NOT AS WANTED stops the run with nothing written.
The expectation (N6): NO, NO, YES with its lines, NO, NO.

  python -X utf8 -u tools/b872_route_check.py dry <sha>     prints the bank, writes nothing
  python -X utf8 -u tools/b872_route_check.py write <sha>   writes data/b872_route_check.txt (whole, by a scratch name moved over it)
"""
import os
import re
import subprocess
import sys

T = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(T)
D = os.path.join(ROOT, 'data')
sys.path.insert(0, T)
import b872_worklist as K   # noqa: E402
from b830_route_check import strip_comments, theorems, statement   # noqa: E402

EF = 'D:/SIDE-explicit-formula'
BR = 'push-b872-line'
FILES = [p for k, p, _part, _beside in K.NEW_LEAN_FILES if k == EF]
BOX = 'SIDEExplicitFormula/Schema/ZQ/OffZero/Box.lean'
BOXFILE = 'SIDEExplicitFormula/Schema/ZQ/OffZero/RightOfLine.lean'
OUT = os.path.join(D, 'b872_route_check.txt')
PLANE = 'plane_statement'
CALLED = (('field23_minus_control', 'SIDEExplicitFormula/Schema/Field23/FamSide.lean'),
          ('lc_eq_zero_iff_mul', 'SIDEExplicitFormula/Schema/ZQ/MultLogDeriv.lean'),
          ('rQ_six_ne', 'SIDEExplicitFormula/Schema/ZQ/Mechanism/NoEuler.lean'))
ASIDE_CALL = 'zq_offline_zero_located'
VAR_TYPES = ('ℝ', 'ℕ', 'ℤ', 'ℂ', 'ℝ → ℂ')
FUNCS = ('riemannZeta', 'LFunction', 'psiLam', 'zqFn', 'zetaFn', 'famC', 'famR', 'lc', 'cQ', 'rQ', 'psiA', 'fieldA', 'planeA', 'c23',
         'primeTermQ', 'poleTerm', 'famArch', 'EulerProduct', 'Multiplicative', 'IsMultiplicative', 'HasSum', 'Summable', 'Tendsto',
         'DifferentiableAt', 'AnalyticAt', 'ArithmeticFunction', 'vonMangoldt', 'quadraticChar', 'Complex.log', 'Real.log')
ZERO_OF = ('psiLam', 'riemannZeta', 'LFunction', 'zqFn')
CORNERS = ('x0', 'x1', 'y0', 'y1')


def classify(group):
    """('VAR' | 'TESTCLASS' | 'HYP', its binder) for one binder group, pure."""
    body = group.strip()[1:-1].strip()
    if ':' not in body:
        return 'HYP', group
    names, ty = body.split(':', 1)
    ty = ' '.join(ty.split())
    if ty in VAR_TYPES:
        return 'VAR', group
    if re.fullmatch(r'(?:B321\.)?classK \S+', ty):
        return 'TESTCLASS', group
    return 'HYP', group


def about_function(group, fvars):
    """Whether a hypothesis names a function of FUNCS or applies a bound variable of function type (fvars), pure."""
    ty = group.strip()[1:-1].split(':', 1)[-1]
    if any(re.search(r'(?<![\w.])%s(?![\w])' % re.escape(f), ty) for f in FUNCS):
        return True
    return any(re.search(r'(?<![\w.])%s\s+[\w(]' % re.escape(v), ty) for v in fvars)


def fvars_of(groups):
    out = []
    for g in groups:
        body = g.strip()[1:-1]
        if ':' in body and '→' in body.split(':', 1)[1]:
            out += body.split(':', 1)[0].split()
    return out


def calls(code, names):
    """[(line, name)] for each name in the code (comments blanked), on a line that is not a theorem's own opening line."""
    hits = []
    for i, l in enumerate(code.split('\n'), 1):
        for n in names:
            if re.search(r'(?<![\w])(?:[\w.]*\.)?%s(?![\w])' % re.escape(n), l) and not re.match(r'\s*theorem\s', l):
                hits.append((i, n))
    return hits


def body_of(code, name):
    """The text of theorem name's proof, from its first `:=` to the next line opening a declaration, pure."""
    m = re.search(r'(?m)^theorem\s+' + re.escape(name) + r'(?![\w])', code)
    if not m:
        return ''
    j = code.find(':=', m.start())
    if j < 0:
        return ''
    n = re.search(r'(?m)^(?:theorem|def|lemma|end|namespace|/-)', code[j:])
    return code[j:j + n.start()] if n else code[j:]


def zero_exists(st):
    """An `∃` whose own variable stands in a carrier, or at which a function of ZERO_OF is 0."""
    for m in re.finditer(r'∃\s*\(?\s*([^\s,:∈()]+)', st):
        v, rest = re.escape(m.group(1)), st[m.start():]
        if re.search(r'(?<![\w])%s\s*∈\s*[^,]*\.carrier' % v, rest):
            return True
        if re.search(r'(?<![\w])(%s)(?![\w])[^=,]*(?<![\w])%s(?![\w])[^=,]*=\s*0' % ('|'.join(ZERO_OF), v), rest):
            return True
    return False


def aside_names(bodies):
    """b872 mend (events (23)): the new theorems whose proof reaches ASIDE_CALL, by name in its own body or through a new theorem of the
    files read that reaches it, to a fixed point. (R482)(5)(a) sets aside "the statement of [T](3)(ii) ... which says it of the control's
    and calls zq_offline_zero_located"; [T](3)(ii) "may carry the box's four inequalities beside it", so the statement and its located form
    stand as two theorems, the one called from the other. bodies: {name: proof body}. Returns {name: the name it reaches through}."""
    got = {n: ASIDE_CALL for n, b in bodies.items() if re.search(r'(?<![\w.])%s(?![\w])' % re.escape(ASIDE_CALL), b)}
    while True:
        new = {}
        for n, b in bodies.items():
            if n in got:
                continue
            for m in got:
                if m != n and re.search(r'(?<![\w.])%s(?![\w])' % re.escape(m), b):
                    new[n] = m
                    break
        if not new:
            return got
        got.update(new)


def body_statement(st):
    """The statement with its `theorem <name> <binders> :` head dropped, whitespace collapsed, pure."""
    s = re.sub(r'^theorem\s+\S+', '', st).strip()
    depth, i = 0, 0
    while i < len(s):
        c = s[i]
        if c in '({[':
            depth += 1
        elif c in ')}]':
            depth -= 1
        elif c == ':' and depth == 0:
            return ' '.join(s[i + 1:].split())
        i += 1
    return ' '.join(s.split())


def box_numerals(box_text):
    """The numerals of the corners' definitions, read and never printed."""
    nums = set()
    for l in strip_comments(box_text).split('\n'):
        if re.match(r'\s*(noncomputable\s+)?def\s+(%s)\b' % '|'.join(CORNERS), l):
            for m in re.findall(r'\d+(?:\.\d+)?', l.split(':=', 1)[-1] if ':=' in l else l):
                nums.add(m)
    return nums


def box_hits(text, nums):
    """[(line)] where a numeral of the box stands in the file, comments included; the numeral not returned."""
    return [i for i, l in enumerate(text.split('\n'), 1) if set(re.findall(r'\d+(?:\.\d+)?', l)) & nums]


def read_file(text):
    code = strip_comments(text)
    return code, [(name, line, groups, statement(code, name)) for name, line, groups in theorems(text)]


def control():
    rows = []
    _c, a = read_file('theorem t {s : ℂ} (h : riemannZeta s = 0) : True := trivial\n')
    _c, b = read_file('theorem t {k : ℝ → ℂ} (hk : classK k) (α : ℝ) (n : ℕ) : True := trivial\n')
    ha = [g for g in a[0][2] if classify(g)[0] == 'HYP'] if a else []
    hb = [g for g in b[0][2] if classify(g)[0] == 'HYP'] if b else ['x']
    rows.append(('(R1) a hypothesis on riemannZeta read ABOUT A FUNCTION, variables and classK alone read no hypothesis',
                 len(ha) == 1 and about_function(ha[0], fvars_of(a[0][2])) and hb == []))
    _c, c = read_file('theorem plane_statement (α : ℝ) (h : α ≠ 2) : True := trivial\n')
    _c, d = read_file('theorem plane_statement (α : ℝ) : True := trivial\n')
    rows.append(('(R2) a plane statement with a second binder read YES, one with (α : ℝ) alone NO',
                 bool(c) and len(c[0][2]) == 2 and bool(d) and d[0][2] == ['(α : ℝ)']))
    e_code, _e = read_file('theorem t : True := by\n  exact ⟨field23_minus_control hk, lc_eq_zero_iff_mul _ h, rQ_six_ne⟩\n')
    f_code, _f = read_file('-- rQ_six_ne in a comment alone\ntheorem t : True := trivial\n')
    want_st = '(rQ 6 : ℝ) / 2 ≠ ((rQ 2 : ℝ) / 2) * ((rQ 3 : ℝ) / 2)'
    _g, g = read_file('theorem again : (rQ 6 : ℝ) / 2 ≠ ((rQ 2 : ℝ) / 2) * ((rQ 3 : ℝ) / 2) := by\n  norm_num\n')
    rows.append(('(R3) the three called by name read YES, a name in a comment alone NO, a statement of rQ_six_ne proved again caught',
                 len({n for _i, n in calls(e_code, [x for x, _p in CALLED])}) == 3 and not calls(f_code, ['rQ_six_ne'])
                 and bool(g) and body_statement(g[0][3]) == want_st))
    h_code, h = read_file('theorem t : ∃ ρ ∈ zqZeroConfig.carrier, 1 / 2 < ρ.re := by\n  obtain ⟨ρ, hρ, h⟩ := zq_offline_zero_located\n  exact ⟨ρ, hρ, h⟩\n')
    _i, i = read_file('theorem u : ∃ ρ ∈ zqZeroConfig.carrier, 1 / 2 < ρ.re := planted\n')
    _j, j = read_file('theorem v (α : ℝ) : α = α := rfl\n')
    rows.append(('(R4) a point of a carrier read YES, set aside where its proof calls zq_offline_zero_located, one with no ∃ NO',
                 bool(h) and zero_exists(h[0][3]) and ASIDE_CALL in body_of(h_code, 't') and bool(i) and zero_exists(i[0][3])
                 and ASIDE_CALL not in body_of(_i, 'u') and bool(j) and not zero_exists(j[0][3])))
    k_code, _k = read_file('theorem p : ∃ ρ ∈ zqZeroConfig.carrier, 1 / 2 < ρ.re ∧ True := by\n  obtain ⟨ρ, hρ, h⟩ := zq_offline_zero_located\n  exact ⟨ρ, hρ, h, trivial⟩\n'
                           'theorem q : ∃ ρ ∈ zqZeroConfig.carrier, 1 / 2 < ρ.re := by\n  obtain ⟨ρ, hρ, h, _⟩ := p\n  exact ⟨ρ, hρ, h⟩\n'
                           'theorem r : ∃ ρ ∈ zqZeroConfig.carrier, 1 / 2 < ρ.re := by\n  obtain ⟨ρ, hρ, h⟩ := planted_p\n  exact ⟨ρ, hρ, h⟩\n')
    ka = aside_names({n: body_of(k_code, n) for n in ('p', 'q', 'r')})
    rows.append(('(R4) mend: a statement reaching zq_offline_zero_located through a new theorem set aside, one through a name not of the files read YES',
                 ka == {'p': ASIDE_CALL, 'q': 'p'}))
    pn = box_numerals('def x0 : ℝ := 7 / 9\ndef y1 : ℝ := 31\n')
    rows.append(('(R5) a planted box`s numerals found in a planted file, a file with none clean (the numerals not printed)',
                 bool(pn) and box_hits('theorem t : (1 / 2 : ℝ) < 7 / 9 := by norm_num\n', pn) == [1] and box_hits('theorem t : (1 / 2 : ℝ) < x0 := by norm_num [x0]\n', pn) == []))
    ok = all(r[1] for r in rows)
    return ok, ['  %s: %s' % (r[0], 'AS WANTED' if r[1] else 'NOT AS WANTED') for r in rows]


def show(sha, path):
    r = subprocess.run(['git', '-C', EF, 'show', '%s:%s' % (sha, path)], capture_output=True, text=True, encoding='utf-8')
    return r.stdout if r.returncode == 0 else None


def bank(sha):
    ok, cl = control()
    L = ['b872 -- THE ROUTE CHECK, (R482)(5)(a), by tools/b872_route_check.py at SIDE-explicit-formula %s (the branch %s)' % (sha[:8], BR), '',
         '### read only, by git show at the commit; comments blanked before the code is read; no numeral of Schema/ZQ/OffZero/ printed ((15)).', '',
         '## THE CONTROLS'] + cl
    if not ok:
        return ok, L
    theirs = {}
    for n, p in CALLED:
        t = show(sha, p)
        theirs[n] = body_statement(statement(strip_comments(t), n)) if t else None
    n_th, absent = 0, []
    r1_hyps, r1_fun, r2, r3, r3_again, r4, r4_aside, r5 = [], [], None, [], [], [], [], None
    bodies, zeros = {}, []
    for p in FILES:
        text = show(sha, p)
        if text is None:
            absent.append(p)
            L += ['', '## %s -- NOT AT THIS COMMIT' % p]
            continue
        code, rows = read_file(text)
        n_th += len(rows)
        f = p.rsplit('/', 1)[-1]
        L += ['', '## %s -- %d lines, %d theorems' % (p, text.count('\n'), len(rows))]
        for name, line, groups, st in rows:
            kinds = [classify(g) for g in groups]
            L.append('  %s  :%d  binders %s' % (name, line, ' '.join('%s[%s]' % (g, k) for k, g in kinds) if groups else '(none)'))
            fv = fvars_of(groups)
            for k, g in kinds:
                if k == 'HYP':
                    fun = about_function(g, fv)
                    r1_hyps.append('%s :%d %s -- %s' % (name, line, g, 'ABOUT A FUNCTION' if fun else 'not about a function'))
                    if fun:
                        r1_fun.append('%s :%d %s' % (name, line, g))
            if name == PLANE:
                r2 = [g for g in groups if g != '(α : ℝ)']
                r2 = ['%s :%d %s' % (name, line, g) for g in r2]
            bs = body_statement(st)
            for n, s in theirs.items():
                if s and bs == s:
                    r3_again.append('%s :%d restates %s' % (name, line, n))
            bodies[name] = body_of(code, name)
            if zero_exists(st):
                zeros.append((name, line))
        r3 += ['%s :%d %s' % (f, i, n) for i, n in calls(code, [x for x, _p in CALLED])]
        if p == BOXFILE:
            bt = show(sha, BOX)
            nums = box_numerals(bt) if bt else set()
            r5 = ('THE BOX NOT READ' if not nums else ['%s :%d (the numeral not printed)' % (f, i) for i in box_hits(text, nums)])
    aside = aside_names(bodies)
    for name, line in zeros:
        if name in aside:
            r4_aside.append('%s :%d%s' % (name, line, '' if aside[name] == ASIDE_CALL else ' (through %s)' % aside[name]))
        else:
            r4.append('%s :%d' % (name, line))
    called = sorted({x.rsplit(' ', 1)[-1] for x in r3})
    all3 = len(called) == 3 and not r3_again
    L += ['', '## THE HYPOTHESES BOUND BY THE NEW THEOREMS, beyond their variables and the test class: %d' % len(r1_hyps)] + ['  ' + x for x in r1_hyps]
    L += ['',
          '## (R1) A NEW THEOREM BINDS A HYPOTHESIS THAT IS A STATEMENT ABOUT A FUNCTION, THE TEST CLASS ASIDE: %s' % (('YES ' + ' ; '.join(r1_fun)) if r1_fun else 'NO'),
          '## (R2) THE PLANE STATEMENT BINDS ANYTHING BUT ITS REAL NUMBER: %s' % ('NOT AT THIS COMMIT' if r2 is None else (('YES ' + ' ; '.join(r2)) if r2 else 'NO')),
          '## (R3) field23_minus_control, lc_eq_zero_iff_mul AND rQ_six_ne CALLED BY NAME, NONE PROVED A SECOND TIME: %s%s' % (
              ('YES ' + ', '.join(r3)) if all3 else 'NO', (' ; called %s ; restated %s' % (', '.join(called) or 'none', ', '.join(r3_again) or 'none')) if not all3 else ''),
          '## (R4) A NEW STATEMENT ASSERTS THAT A ZERO EXISTS, [T](3)(ii) ASIDE: %s ; set aside (their proofs reach %s, by name or through a new theorem that does): %s' % (
              ('YES ' + ', '.join(r4)) if r4 else 'NO', ASIDE_CALL, ', '.join(r4_aside) or 'none'),
          '## (R5) THE FILE OF (4)(c) HOLDS A NUMERAL OF THE BOX: %s' % (
              'NOT AT THIS COMMIT' if r5 is None else (r5 if isinstance(r5, str) else (('YES ' + ', '.join(r5)) if r5 else 'NO')))]
    r5w = 'NOT AT THIS COMMIT' if r5 is None else ('BOX NOT READ' if isinstance(r5, str) else ('YES' if r5 else 'NO'))
    want = (not r1_fun, r2 == [], all3, not r4, r5 == [] or r5 is None)
    L += ['', '### ### **THE ROUTE CHECK: theorems %d in %d files (%d not at this commit) ; (R1) %s ; (R2) %s ; (R3) %s ; (R4) %s ; (R5) %s ; AS THE EXPECTATIONS NAME (N6): %s.**' % (
        n_th, len(FILES) - len(absent), len(absent), 'YES' if r1_fun else 'NO', 'NOT AT THIS COMMIT' if r2 is None else ('YES' if r2 else 'NO'),
        'YES' if all3 else 'NO', 'YES' if r4 else 'NO', r5w, 'YES' if all(want) else 'NO')]
    return ok, L


def main(argv):
    if len(argv) != 3 or argv[1] not in ('dry', 'write'):
        raise SystemExit(__doc__.strip().split('\n')[-2].strip() + '\n' + __doc__.strip().split('\n')[-1].strip())
    ok, L = bank(argv[2])
    text = '\n'.join(L) + '\n'
    print(text)
    if not ok:
        raise SystemExit('### THE CONTROL NOT AS WANTED -- nothing written')
    if argv[1] == 'write':
        tmp = OUT + '.tmp'
        with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
            f.write(text)
        os.replace(tmp, OUT)
        print('written %s' % os.path.relpath(OUT, ROOT))


if __name__ == '__main__':
    main(sys.argv)
