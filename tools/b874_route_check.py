# -*- coding: utf-8 -*-
"""b874_route_check.py -- (R484)(5)(a): THE ROUTE CHECK, by one tool under this act's name, carried from b873's (itself b831's;
data/b874_carry_route_check.txt) and WRITTEN AGAIN at b874 step zero for (R484)'s five readings, committed before its run; it reads the new
files and writes one bank, data/b874_route_check.txt.

(5)(a) as the ruling gives it: for each new theorem, its name, its file and line and its hypotheses as the file binds them, each printed;
and, of the new files together, five readings:
  (R1) WHETHER A NEW THEOREM BINDS A HYPOTHESIS THAT IS A STATEMENT ABOUT A FUNCTION, membership of a test class aside: YES with the line,
       or NO. Each binder group is read as A VARIABLE (its type one of VAR_TYPES, a real number among them), A CONFIGURATION (its type a
       structure the kernel or this act defines, CONFIG_TYPES: (4)(e) "a configuration of a structure the kernel or this act defines and a
       real number among them"), THE TEST CLASS (`classK k` or `classK_noK1 k`), or A HYPOTHESIS; every hypothesis is printed with its
       theorem and line, and it reads ABOUT A FUNCTION where it names a function of the kernel or of the library (FUNCS) or applies a
       bound variable of function type.
  (R2) WHETHER EACH WITNESS BINDS NOTHING, its statement opening with its quantifier over a configuration or a test: YES, or NO with the
       line. The witnesses are WITNESSES below, each read where it stands at the commit; one not at the commit is printed NOT BUILT.
  (R3) WHETHER h2_sign_cfg_imp_online AND h2_sign_cfg_iff_online ARE CALLED BY NAME in the new files (in the code, comments blanked,
       outside a theorem's own line), and neither proved a second time (no new theorem whose statement is one of theirs as
       Schema/Converse.lean states it at the same commit): YES with each line, or NO.
  (R4) WHETHER THE COUNT'S EQUIVALENCE OF [T](1)(ii) IS PROVED BY THE DEFINITIONS ALONE, its proof printed whole: YES where the proof is
       `Iff.rfl` or `rfl`, alone or after `by`, `exact` and unfoldings of named definitions, and no other tactic or lemma; or NO with the proof.
  (R5) WHETHER ANY NEW STATEMENT NAMES zetaWeilConfig, THE CONTROL'S CONFIGURATION (zqZeroConfig) OR THE ZEROS OF A FUNCTION (a function of
       ZERO_OF named in the statement): YES with the line, or NO.
THE READING (b830's helpers, unchanged): each new file of tools/b874_worklist.py NEW_LEAN_FILES is read at a named commit of the kernel's
branch (git show <sha>:<path>, read only); comments are blanked before the code is read; the hypotheses of a theorem are its binder groups
between its name and the colon of its statement at bracket depth 0; its statement is its text from `theorem` to the first `:=`. A file of
the list not at the commit (a group not begun) is printed NOT AT THIS COMMIT and read for nothing.
THE CONTROLS, run before every reading and printed, each planted: a theorem binding `(h : riemannZeta s = 0)` reads ABOUT A FUNCTION and
one binding a configuration, its variables and `classK k` alone binds no hypothesis (R1); a witness with no binder opening with `∃` reads
YES, one with a binder and one opening with `∀` read NO (R2); a proof calling the two by name reads YES, a name in a comment alone NO, and a
new theorem restating h2_sign_cfg_iff_online's statement is caught (R3); a proof `Iff.rfl` and one `by unfold HCount; rfl` read YES, one by
`simp` NO (R4); a statement naming zetaWeilConfig and one naming riemannZeta read YES, one naming neither NO (R5). A control NOT AS WANTED
stops the run with nothing written. The expectation (N6): NO, YES, YES with its lines, YES, NO.

  python -X utf8 -u tools/b874_route_check.py dry <sha>     prints the bank, writes nothing
  python -X utf8 -u tools/b874_route_check.py write <sha>   writes data/b874_route_check.txt (whole, by a scratch name moved over it)
"""
import os
import re
import subprocess
import sys

T = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(T)
D = os.path.join(ROOT, 'data')
sys.path.insert(0, T)
import b874_worklist as K   # noqa: E402
from b830_route_check import strip_comments, theorems, statement   # noqa: E402

EF = 'D:/SIDE-explicit-formula'
BR = 'push-b874-line'
FILES = [p for k, p, _part, _beside in K.NEW_LEAN_FILES if k == EF]
OUT = os.path.join(D, 'b874_route_check.txt')
CONVERSE = 'SIDEExplicitFormula/Schema/Converse.lean'
CALLED = ('h2_sign_cfg_imp_online', 'h2_sign_cfg_iff_online')
COUNT_IFF = 'hcount_iff_cfgCount'
WITNESSES = ('drop_one_le_mult_witness', 'drop_K1_witness', 'drop_finite_window_witness')
VAR_TYPES = ('ℝ', 'ℕ', 'ℤ', 'ℂ', 'ℝ → ℂ', 'Set ℂ', 'ℂ → ℕ')
CONFIG_TYPES = ('Zeta23.ZeroConfig', 'ZeroConfig', 'WeilConfig', 'Schema.WeilConfig', 'WeilConfigNoOneLe', 'WeilConfigAllTests',
                'WeilConfigNoWindow')
FUNCS = ('riemannZeta', 'LFunction', 'psiLam', 'zqFn', 'zetaFn', 'famC', 'famR', 'lc', 'cQ', 'rQ', 'psiA', 'c23', 'primeTermQ',
         'poleTerm', 'famArch', 'EulerProduct', 'Multiplicative', 'IsMultiplicative', 'HasSum', 'Summable', 'Tendsto', 'DifferentiableAt',
         'AnalyticAt', 'ArithmeticFunction', 'vonMangoldt', 'quadraticChar', 'Complex.log', 'Real.log', 'paperFT', 'Zeta23.paperFT')
ZERO_OF = ('psiLam', 'riemannZeta', 'LFunction', 'zqFn', 'zetaFn', 'IsNontrivialZero', 'zeroMult', 'zerosIn')
NAMED = ('zetaWeilConfig', 'zqZeroConfig')


def classify(group):
    """('VAR' | 'CONFIG' | 'TESTCLASS' | 'HYP', its binder) for one binder group, pure."""
    body = group.strip()[1:-1].strip()
    if ':' not in body:
        return 'HYP', group
    _names, ty = body.split(':', 1)
    ty = ' '.join(ty.split())
    if ty in VAR_TYPES:
        return 'VAR', group
    if ty in CONFIG_TYPES:
        return 'CONFIG', group
    if re.fullmatch(r'(?:B321\.)?classK \S+|classK_noK1 \S+', ty):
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
    n = re.search(r'(?m)^(?:theorem|def|lemma|structure|end|namespace|/-|/--)', code[j:])
    return code[j:j + n.start()] if n else code[j:]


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


def by_definitions(body):
    """Whether a proof is `Iff.rfl` or `rfl`, alone or after `by`, `exact` and unfoldings of named definitions, pure."""
    b = ' '.join(body.replace(';', '\n').split())
    return re.fullmatch(r':=\s*(?:by\s+(?:(?:unfold|delta)\s+[\w.\s]+?\s+)*(?:exact\s+)?)?(?:Iff\.rfl|rfl)', b) is not None


def names_in(st, names):
    return [n for n in names if re.search(r'(?<![\w])(?:[\w.]*\.)?%s(?![\w])' % re.escape(n), st)]


def read_file(text):
    code = strip_comments(text)
    return code, [(name, line, groups, statement(code, name)) for name, line, groups in theorems(text)]


def control():
    rows = []
    _c, a = read_file('theorem t {s : ℂ} (h : riemannZeta s = 0) : True := trivial\n')
    _c, b = read_file('theorem t (C : WeilConfigAllTests) {k : ℝ → ℂ} (hk : B321.classK k) (A₀ : ℝ) (S : Set ℂ) : True := trivial\n')
    ha = [g for g in a[0][2] if classify(g)[0] == 'HYP'] if a else []
    hb = [g for g in b[0][2] if classify(g)[0] == 'HYP'] if b else ['x']
    rows.append(('(R1) a hypothesis on riemannZeta read ABOUT A FUNCTION, a configuration, variables and classK alone read no hypothesis',
                 len(ha) == 1 and about_function(ha[0], fvars_of(a[0][2])) and hb == []))
    _c, w1 = read_file('theorem drop_one_le_mult_witness :\n    ∃ C : WeilConfigNoOneLe, True := ⟨planted, trivial⟩\n')
    _c, w2 = read_file('theorem drop_one_le_mult_witness (C : WeilConfigNoOneLe) : True := trivial\n')
    _c, w3 = read_file('theorem drop_one_le_mult_witness : ∀ C : WeilConfigNoOneLe, True := fun _ => trivial\n')
    ok2 = lambda r: bool(r) and r[0][2] == [] and body_statement(r[0][3]).startswith('∃')   # noqa: E731
    rows.append(('(R2) a witness with no binder opening with ∃ read YES, one with a binder and one opening with ∀ read NO',
                 ok2(w1) and not ok2(w2) and not ok2(w3)))
    e_code, _e = read_file('theorem t : True := by\n  exact (h2_sign_cfg_imp_online C h, h2_sign_cfg_iff_online C)\n')
    f_code, _f = read_file('-- h2_sign_cfg_iff_online in a comment alone\ntheorem t : True := trivial\n')
    theirs = 'h2_sign_cfg C ↔ online C'
    _g, g = read_file('theorem again (C : WeilConfig) : h2_sign_cfg C ↔ online C := by\n  planted\n')
    rows.append(('(R3) the two called by name read YES, a name in a comment alone NO, a statement of h2_sign_cfg_iff_online proved again caught',
                 len({n for _i, n in calls(e_code, CALLED)}) == 2 and not calls(f_code, CALLED) and bool(g) and body_statement(g[0][3]) == theirs))
    r4a, _x = read_file('theorem c (Z : Zeta23.ZeroConfig) (A₀ : ℝ) : P ↔ Q :=\n  Iff.rfl\n')
    r4b, _x = read_file('theorem c (Z : Zeta23.ZeroConfig) (A₀ : ℝ) : P ↔ Q := by\n  unfold B321.HCount; rfl\n')
    r4c, _x = read_file('theorem c (Z : Zeta23.ZeroConfig) (A₀ : ℝ) : P ↔ Q := by\n  simp [cfgCount]\n')
    rows.append(('(R4) a proof Iff.rfl and one by unfold and rfl read YES, one by simp NO',
                 by_definitions(body_of(r4a, 'c')) and by_definitions(body_of(r4b, 'c')) and not by_definitions(body_of(r4c, 'c'))))
    rows.append(('(R5) a statement naming zetaWeilConfig and one naming riemannZeta read YES, one naming neither NO',
                 names_in('theorem t : 0 ≤ zetaWeilConfig.rhs k', NAMED + ZERO_OF) == ['zetaWeilConfig']
                 and names_in('theorem t : riemannZeta s = 0', NAMED + ZERO_OF) == ['riemannZeta']
                 and names_in('theorem t : ∃ C : WeilConfigNoOneLe, True', NAMED + ZERO_OF) == []))
    ok = all(r[1] for r in rows)
    return ok, ['  %s: %s' % (r[0], 'AS WANTED' if r[1] else 'NOT AS WANTED') for r in rows]


def show(sha, path):
    r = subprocess.run(['git', '-C', EF, 'show', '%s:%s' % (sha, path)], capture_output=True, text=True, encoding='utf-8')
    return r.stdout if r.returncode == 0 else None


def bank(sha):
    ok, cl = control()
    L = ['b874 -- THE ROUTE CHECK, (R484)(5)(a), by tools/b874_route_check.py at SIDE-explicit-formula %s (the branch %s)' % (sha[:8], BR), '',
         '### read only, by git show at the commit; comments blanked before the code is read; no numeral of the toy point or of the box printed ((15)).', '',
         '## THE CONTROLS'] + cl
    if not ok:
        return ok, L
    ct = show(sha, CONVERSE)
    theirs = {n: (body_statement(statement(strip_comments(ct), n)) if ct else None) for n in CALLED}
    n_th, absent = 0, []
    r1_hyps, r1_fun, r2, r3, r3_again, r4, r5 = [], [], [], [], [], None, []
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
            bs = body_statement(st)
            if name in WITNESSES:
                good = groups == [] and bs.startswith('∃')
                r2.append((name, '%s :%d' % (f, line), good))
            for n, s in theirs.items():
                if s and bs == s:
                    r3_again.append('%s :%d restates %s' % (name, line, n))
            if name == COUNT_IFF:
                r4 = (f, line, body_of(code, name))
            hit = names_in(st, NAMED + ZERO_OF)
            if hit:
                r5.append('%s :%d %s' % (name, line, ', '.join(hit)))
        r3 += ['%s :%d %s' % (f, i, n) for i, n in calls(code, CALLED)]
    called = sorted({x.rsplit(' ', 1)[-1] for x in r3})
    both = len(called) == 2 and not r3_again
    built = [w for w in r2]
    r2ok = bool(built) and all(g for _n, _l, g in built)
    r4ok = r4 is not None and by_definitions(r4[2])
    L += ['', '## THE HYPOTHESES BOUND BY THE NEW THEOREMS, beyond their variables, their configurations and the test class: %d' % len(r1_hyps)]
    L += ['  ' + x for x in r1_hyps]
    L += ['',
          '## (R1) A NEW THEOREM BINDS A HYPOTHESIS THAT IS A STATEMENT ABOUT A FUNCTION, THE TEST CLASS ASIDE: %s' % (('YES ' + ' ; '.join(r1_fun)) if r1_fun else 'NO'),
          '## (R2) EACH WITNESS BINDS NOTHING, ITS STATEMENT OPENING WITH ITS QUANTIFIER: %s ; %s' % (
              'YES' if r2ok else ('NO ' + ', '.join('%s %s' % (n, l) for n, l, g in built if not g) if built else 'NO WITNESS AT THIS COMMIT'),
              ' ; '.join(['%s at %s %s' % (n, l, 'binds nothing, opens with its quantifier' if g else 'BINDS OR OPENS OTHERWISE') for n, l, g in built]
                         + ['%s NOT BUILT' % w for w in WITNESSES if w not in [n for n, _l, _g in built]])),
          '## (R3) h2_sign_cfg_imp_online AND h2_sign_cfg_iff_online CALLED BY NAME, NEITHER PROVED A SECOND TIME: %s%s' % (
              ('YES ' + ', '.join(r3)) if both else 'NO', (' ; called %s ; restated %s' % (', '.join(called) or 'none', ', '.join(r3_again) or 'none')) if not both else ''),
          '## (R4) THE COUNT`S EQUIVALENCE PROVED BY THE DEFINITIONS ALONE: %s' % (
              'NOT AT THIS COMMIT' if r4 is None else '%s, %s at %s :%d, its proof whole: %s' % ('YES' if r4ok else 'NO', COUNT_IFF, r4[0], r4[1], ' '.join(r4[2].split()))),
          '## (R5) A NEW STATEMENT NAMES zetaWeilConfig, THE CONTROL`S CONFIGURATION OR THE ZEROS OF A FUNCTION: %s' % (('YES ' + ' ; '.join(r5)) if r5 else 'NO')]
    want = (not r1_fun, r2ok, both, r4ok, not r5)
    L += ['', '### ### **THE ROUTE CHECK: theorems %d in %d files (%d not at this commit) ; (R1) %s ; (R2) %s ; (R3) %s ; (R4) %s ; (R5) %s ; AS THE EXPECTATIONS NAME (N6): %s.**' % (
        n_th, len(FILES) - len(absent), len(absent), 'YES' if r1_fun else 'NO', 'YES' if r2ok else 'NO', 'YES' if both else 'NO',
        'NOT AT THIS COMMIT' if r4 is None else ('YES' if r4ok else 'NO'), 'YES' if r5 else 'NO', 'YES' if all(want) else 'NO')]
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
