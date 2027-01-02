# -*- coding: utf-8 -*-
"""b874_route_check.py -- (R484)(5)(a): THE ROUTE CHECK, by one tool under this act's name, carried from b873's (itself b831's;
data/b874_carry_route_check.txt) and WRITTEN AGAIN at b874 for (R484)'s five readings (the carried copy held b873's five, the carry's
shift), committed before its run; it reads the new files and writes one bank, data/b874_route_check.txt.

(5)(a) as the ruling gives it: for each new theorem, its name, its file and line and its hypotheses as the file binds them, each printed;
and, of the new files together, five readings:
  (R1) WHETHER A NEW THEOREM OTHER THAN THE ONE OF [T](6)(ii) BINDS A PREMISE, a hypothesis that is a proposition about ζ, an L-function,
       the control or the archive's step: YES with the line, or NO. Read: a binder group of a new theorem whose type names riemannZeta,
       an L-function, ArchiveLastStep, a declaration of the kernel outside the new files (the control's objects among them), or one of the
       new files' objects of the control (CONTROL_NEW).
  (R2) WHETHER A PROOF IN THE NEW FILES CALLS cQ_not_nonneg, cQ_six, cQ_forty_eight, ANOTHER THEOREM THAT GIVES A COEFFICIENT'S VALUE AT A
       NUMBER GREATER THAN 1, OR A STATEMENT THAT A SEQUENCE IS OR IS NOT MULTIPLICATIVE: YES with each line and the name, or NO. Read: each
       kernel declaration the new code names, its statement read at the commit: one of the three; a statement of cQ at a numeral above 1,
       or at n with 2 ≤ n; or a statement naming Multiplicative, IsMultiplicative or Coprime.
  (R3) WHETHER THE FILE OF [T](2) (PoleShape.lean) IMPORTS A FILE OF THE CONTROL OR NAMES AN OBJECT OF IT: YES with the line, or NO. Read:
       an import of SIDEExplicitFormula, or a kernel declaration named in its code.
  (R4) WHETHER A NEW FILE IMPORTS, OPENS OR NAMES A DECLARATION OF THE ARCHIVE, its names in a file's head and in a docstring aside, OR
       WRITES A NUMERAL OF THE BOX: YES with the line, or NO. Read: an import outside Mathlib and SIDEExplicitFormula; an `open` of a
       namespace outside the library's and the kernel's; one of the eleven names of data/b874_archive_statements.txt as an identifier of the
       code (comments and docstrings blanked) where it is not a name the same theorem binds; a numeral of Schema/ZQ/OffZero/Box.lean at the
       commit (a decimal with a point, or a whole number of three digits or more) standing in the new code. No numeral of the box printed.
  (R5) WHETHER A PROOF IN THE NEW FILES CALLS A STATEMENT ABOUT THE CONTROL'S ZEROS OTHER THAN zq_ne_zero_of_real_one_lt,
       zq_ne_zero_of_three_halves_le, zq_zero_right_of_line, mem_C, aE_zero_finite AND THE STATEMENTS [T](0) NAMES (data/b874_route_read.txt's
       31 objects): YES with the name, or NO. Read: a kernel declaration named in the new code whose statement names LambdaQZeros,
       zqZeroConfig or `.carrier`, or sets zqFn or aE equal or unequal to 0 (its real and imaginary parts aside); each called kernel
       declaration is printed with its file, its line and its class.
THE READING: each new file of tools/b874_worklist.py NEW_LEAN_FILES is read at a named commit of the kernel's branch (git show, read
only); comments are blanked before the code is read (b830's helpers); the kernel's declarations are read by one git grep at the commit
over SIDEExplicitFormula/, the new folder aside. A file of the list not at the commit (a group not begun) is printed NOT AT THIS COMMIT.
THE CONTROLS, planted, run before every reading: (R1) a theorem binding `(h : zqFn s = 0)` reads YES and one binding `(hE : Differentiable
ℂ E)` NO; (R2) a proof calling cQ_six reads YES and one calling cQ_le_one NO; (R3) a file importing SIDEExplicitFormula.Schema.ZQ.Zeros
reads YES and one importing Mathlib alone NO; (R4) an identifier ramp reads YES, rampQ and a bound G NO, a planted numeral of a planted box
YES; (R5) a call of a planted statement `zqFn ρ = 0` reads YES, one of `(zqFn x).im = 0` NO. A control NOT AS WANTED stops the run with
nothing written. The expectation (N8): NO at each of the five.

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
from b830_route_check import strip_comments, theorems   # noqa: E402

EF = 'D:/SIDE-explicit-formula'
BR = 'push-b874-line'
FILES = ['SIDEExplicitFormula/' + p for _k, p in [(None, x) for x in (
    'Schema/ZQ/LastStep/Conditions.lean', 'Schema/ZQ/LastStep/PoleShape.lean', 'Schema/ZQ/LastStep/PoleSide.lean',
    'Schema/ZQ/LastStep/Ramp.lean', 'Schema/ZQ/LastStep/Transform.lean', 'Schema/ZQ/LastStep/Assembled.lean')]]
SHAPE = 'SIDEExplicitFormula/Schema/ZQ/LastStep/PoleShape.lean'
BOX = 'SIDEExplicitFormula/Schema/ZQ/OffZero/Box.lean'
OUT = os.path.join(D, 'b874_route_check.txt')
BOUND_THEOREM = 'lastStep_bound_fails'   # ### [T](6)(ii), excepted from (R1) where it is built (group (f))
CONTROL_NEW = ('zqPosZeros', 'negAE', 'PhiQ', 'kappaQ', 'rampQ', 'GRampQ', 'gRampQ')
OUTSIDE = ('riemannZeta', 'LFunction', 'DirichletCharacter.LFunction', 'ArchiveLastStep', 'zetaFn', 'psiLam', 'famC', 'famR', 'c23', 'paperFT')
CONTROL_FILES = ('SIDEExplicitFormula/Schema/ZQ/', 'SIDEExplicitFormula/Schema/EpsteinZQ.lean')   # ### the control's own files: its objects
LOCAL_INTRO = re.compile(r'(?:\bhave|\bset|\blet|\bobtain|\brintro|\bintro|\bfun|\bwith)\s*([^:=]*)')
FORBIDDEN = ('cQ_not_nonneg', 'cQ_six', 'cQ_forty_eight')
ALLOWED_ZEROS = ('zq_ne_zero_of_real_one_lt', 'zq_ne_zero_of_three_halves_le', 'zq_zero_right_of_line', 'mem_C', 'aE_zero_finite')
ARCHIVE = ('PoleData', 'WindowHypU', 'landau_window', 'poleData_abstract', 'poleData', 'ramp', 'Gchi', 'G', 'Gm', 'gm', 'zeroSet')
DECL = re.compile(r'^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|nonrec)\s+)*(theorem|lemma|def|abbrev|structure|instance|class)\s+([^\s:({\[]+)')
ID = re.compile(r"(?<![\w.'])([A-Za-z_][\w']*(?:\.[A-Za-z_][\w']*)*)")


def git(*a):
    r = subprocess.run(['git', '-C', EF] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace')
    return r.stdout if r.returncode == 0 else None


def t0_names():
    out = []
    for l in open(os.path.join(D, 'b874_route_read.txt'), encoding='utf-8'):
        m = re.match(r'^  (\S+) \| SIDEExplicitFormula/\S+ \| :\d+ \| AT\s*$', l)
        if m:
            out.append(m.group(1))
    return out


def kernel_decls(sha):
    """{short name: [(file, line)]} of the kernel's declarations at sha, the new folder aside, by one git grep."""
    txt = git('grep', '-n', '-E', r'^(@\[[^]]*\] *)?((private|protected|noncomputable|nonrec) +)*(theorem|lemma|def|abbrev|structure|instance|class) ',
              sha, '--', 'SIDEExplicitFormula/') or ''
    out = {}
    for l in txt.split('\n'):
        parts = l.split(':', 3)
        if len(parts) < 4 or '/LastStep/' in parts[1] or not any(x in parts[1] for x in CONTROL_FILES):
            continue
        m = DECL.match(parts[3])
        if m:
            out.setdefault(m.group(2).rsplit('.', 1)[-1], []).append((parts[1], int(parts[2])))
    return out


def decl_statement(sha, path, line, cache):
    """The text of a declaration from its line to its first `:=` or `where`, comments blanked, whitespace collapsed."""
    if path not in cache:
        cache[path] = strip_comments(git('show', '%s:%s' % (sha, path)) or '').split('\n')
    L = cache[path][line - 1:line + 40]
    s = ' '.join(L)
    j = min([i for i in (s.find(':='), s.find(' where')) if i >= 0] or [len(s)])
    return ' '.join(s[:j].split())


def zero_statement(st):
    if re.search(r'LambdaQZeros|zqZeroConfig|\.carrier', st):
        return True
    for f in ('zqFn', 'aE'):
        for m in re.finditer(r'(?<![\w.])%s(?![\w])' % f, st):
            tail = st[m.start():m.start() + 60]
            seg = re.split(r'[∧∨→↔,]', tail)[0]
            if re.search(r'(?:=|≠)\s*0(?![\w.])', seg) and not re.search(r'\)\.(?:im|re)', seg):
                return True
    return False


def coeff_value(name, st):
    if name in FORBIDDEN:
        return True
    if re.search(r'Multiplicative|IsMultiplicative|Coprime', st):
        return True
    for m in re.finditer(r'(?<![\w.])cQ\s+(\d+)', st):
        if int(m.group(1)) > 1:
            return True
    return bool(re.search(r'(?<![\w.])cQ(?![\w])', st) and re.search(r'2\s*≤\s*\w', st))


def binder_names(groups):
    out = []
    for g in groups:
        body = g.strip()[1:-1]
        if ':' in body:
            out += body.split(':', 1)[0].split()
    return out


def read_new(text):
    """(code, [(name, line, groups, end line)]) of a new file, pure."""
    code = strip_comments(text)
    th = theorems(text)
    rows = []
    starts = [ln for _n, ln, _g in th] + [10 ** 9]
    for i, (name, line, groups) in enumerate(th):
        rows.append((name, line, groups, starts[i + 1] - 1))
    return code, rows


def idents(code):
    """[(line, identifier)] of the code, a field access (a dotted name opening with a lower-case part) and a name the code introduces
    locally (after have, set, let, obtain, rintro, intro, fun or with, up to its `:` or `=`) aside, pure."""
    local = set()
    for l in code.split('\n'):
        for m in LOCAL_INTRO.finditer(l):
            local |= set(ID.findall(m.group(1)))
    out = []
    for i, l in enumerate(code.split('\n'), 1):
        if re.match(r'\s*(namespace|end|open|import)\b', l):
            continue
        for m in ID.finditer(l):
            tok = m.group(1)
            if '.' in tok and tok[0].islower():
                continue
            if tok in local:
                continue
            out.append((i, tok))
    return out


def scan(files, decls, stmt_of, box_nums, t0):
    """The five readings over {path: text}, pure in its arguments; stmt_of(name) gives a kernel declaration's statement and place."""
    new_names = set()
    parsed = {}
    for p, text in files.items():
        code, rows = read_new(text)
        parsed[p] = (code, rows)
        for l in code.split('\n'):
            m = DECL.match(l)
            if m:
                new_names.add(m.group(2).rsplit('.', 1)[-1])
    kern = set(decls) - new_names
    r1, r2, r3, r4, r5, calls_all, hyps = [], [], [], [], [], [], []
    for p, (code, rows) in parsed.items():
        f = p.rsplit('/', 1)[-1]
        for name, line, groups, _end in rows:
            for g in groups:
                body = g.strip()[1:-1]
                if ':' not in body:
                    continue
                ty = body.split(':', 1)[1]
                toks = set(x.rsplit('.', 1)[-1] for x in ID.findall(ty) if not x[0].islower() or '.' not in x) | set(ID.findall(ty))
                hit = sorted(((toks & (kern | set(CONTROL_NEW))) | (toks & set(OUTSIDE))) - set(binder_names(groups)))
                hyps.append('%s :%d %s%s' % (name, line, ' '.join(g.split()), (' -- NAMES ' + ', '.join(hit)) if hit else ''))
                if hit and name != BOUND_THEOREM:
                    r1.append('%s %s :%d %s' % (f, name, line, ', '.join(hit)))
        for i, l in enumerate(code.split('\n'), 1):
            m = re.match(r'\s*import\s+(\S+)', l)
            if m:
                mod = m.group(1)
                if p == SHAPE and mod.startswith('SIDEExplicitFormula'):
                    r3.append('%s :%d import %s' % (f, i, mod))
                if not (mod.startswith('Mathlib') or mod.startswith('SIDEExplicitFormula')):
                    r4.append('%s :%d import %s' % (f, i, mod))
            m = re.match(r'\s*open\s+(.*)$', l)
            if m:
                for ns in m.group(1).split():
                    if ns not in ('MeasureTheory', 'Filter', 'Topology', 'Set', 'Real', 'Complex', 'Finset', 'BigOperators', 'Nat') \
                            and not ns.startswith('SIDEExplicitFormula'):
                        r4.append('%s :%d open %s' % (f, i, ns))
        seen = set()
        for i, tok in idents(code):
            short = tok.rsplit('.', 1)[-1]
            if short in ARCHIVE and tok == short:
                enc = [r for r in rows if r[1] <= i <= r[3]]
                if not (enc and short in binder_names(enc[0][2])):
                    r4.append('%s :%d names %s' % (f, i, short))
            enc = [r for r in rows if r[1] <= i <= r[3]]
            if enc and short in binder_names(enc[0][2]):
                continue
            if short in kern and (p, short) not in seen:
                seen.add((p, short))
                st, place = stmt_of(short)
                z = zero_statement(st)
                cv = coeff_value(short, st)
                cls = 'ABOUT THE ZEROS' if z else ('A COEFFICIENT`S VALUE OR A PRODUCT RULE' if cv else 'other')
                allowed = short in ALLOWED_ZEROS or short in t0
                calls_all.append('%s :%d %s (%s) -- %s%s' % (f, i, short, place, cls, ', allowed by (5)(a) or [T](0)' if z and allowed else ''))
                if p == SHAPE:
                    r3.append('%s :%d names %s' % (f, i, short))
                if cv:
                    r2.append('%s :%d %s' % (f, i, short))
                if z and not allowed:
                    r5.append('%s :%d %s' % (f, i, short))
        for num in box_nums:
            if re.search(r'(?<![\w.])%s(?![\w])' % re.escape(num), code):
                r4.append('%s writes a numeral of the box (its value not printed)' % f)
    return dict(r1=r1, r2=r2, r3=r3, r4=r4, r5=r5, calls=calls_all, hyps=hyps)


def box_numerals(text):
    code = strip_comments(text or '')
    return sorted(set(re.findall(r'(?<![\w.])\d+\.\d+(?![\w])', code)) | set(re.findall(r'(?<![\w.])\d{3,}(?![\w.])', code)))


def control():
    decls = {'zqFn': [('K', 1)], 'cQ_six': [('K', 2)], 'cQ_le_one': [('K', 3)], 'bad0': [('K', 4)], 'okim': [('K', 5)]}
    st = {'zqFn': 'def zqFn (s : ℂ) : ℂ', 'cQ_six': 'theorem cQ_six : cQ 6 = 7', 'cQ_le_one': 'theorem cQ_le_one {n : ℕ} (h : n ≤ 1) : cQ n = 0',
          'bad0': 'theorem bad0 : zqFn ρ = 0', 'okim': 'theorem okim (x : ℝ) : (zqFn x).im = 0'}
    so = lambda n: (st[n], 'K:1')   # noqa: E731
    def run(path, text, nums=()):
        return scan({path: text}, decls, so, list(nums), [])
    a = run('x/A.lean', 'theorem t {s : ℂ} (h : zqFn s = 0) : True := trivial\n')
    b = run('x/A.lean', 'theorem t {E : ℂ → ℂ} (hE : Differentiable ℂ E) : True := trivial\n')
    c = run('x/A.lean', 'theorem t : True := by\n  exact absurd cQ_six id\n')
    d = run('x/A.lean', 'theorem t : True := by\n  exact absurd cQ_le_one id\n')
    e = run(SHAPE, 'import SIDEExplicitFormula.Schema.ZQ.Zeros\ntheorem t : True := trivial\n')
    f = run(SHAPE, 'import Mathlib.Analysis.Complex.RemovableSingularity\ntheorem t : True := trivial\n')
    g = run('x/A.lean', 'theorem t : True := by\n  exact ramp\n')
    h = run('x/A.lean', 'theorem t (G : ℂ) : True := by\n  exact rampQ G\n')
    i = run('x/A.lean', 'theorem t : True := by\n  exact 0.61803\n', box_numerals('theorem box : x = 0.61803 := rfl\n'))
    j = run('x/A.lean', 'theorem t : True := by\n  exact bad0\n')
    k = run('x/A.lean', 'theorem t : True := by\n  exact okim\n')
    rows = [('(R1) a binder on zqFn read YES, one on a variable function NO', bool(a['r1']) and not b['r1']),
            ('(R2) a call of cQ_six read YES, one of cQ_le_one NO', bool(c['r2']) and not d['r2']),
            ('(R3) the file of [T](2) importing a file of the control read YES, one importing Mathlib alone NO', bool(e['r3']) and not f['r3']),
            ('(R4) the identifier ramp read YES, rampQ and a bound G NO, a planted numeral of a planted box YES',
             bool(g['r4']) and not h['r4'] and bool(i['r4'])),
            ('(R5) a call of a statement zqFn = 0 read YES, one of (zqFn x).im = 0 NO', bool(j['r5']) and not k['r5'])]
    return all(r[1] for r in rows), ['  %s: %s' % (r[0], 'AS WANTED' if r[1] else 'NOT AS WANTED') for r in rows]


def bank(sha):
    ok, cl = control()
    L = ['b874 -- THE ROUTE CHECK, (R484)(5)(a), by tools/b874_route_check.py at SIDE-explicit-formula %s (the branch %s)' % (sha[:8], BR), '',
         '### read only, by git show and one git grep at the commit; comments blanked before the code is read; no numeral of the box printed ((15)).', '',
         '## THE CONTROLS'] + cl
    if not ok:
        return ok, L
    files, absent = {}, []
    for p in FILES:
        t = git('show', '%s:%s' % (sha, p))
        if t is None:
            absent.append(p)
        else:
            files[p] = t
    decls = kernel_decls(sha)
    cache = {}
    def stmt_of(n):
        path, line = decls[n][0]
        return decl_statement(sha, path, line, cache), '%s :%d%s' % (path.replace('SIDEExplicitFormula/', ''), line, ' and %d more' % (len(decls[n]) - 1) if len(decls[n]) > 1 else '')
    t0 = t0_names()
    box = box_numerals(git('show', '%s:%s' % (sha, BOX)))
    r = scan(files, decls, stmt_of, box, t0)
    n_th = 0
    for p in FILES:
        if p not in files:
            L += ['', '## %s -- NOT AT THIS COMMIT' % p]
            continue
        _code, rows = read_new(files[p])
        n_th += len(rows)
        L += ['', '## %s -- %d lines, %d theorems' % (p, files[p].count('\n'), len(rows))]
        for name, line, groups, _e in rows:
            L.append('  %s  :%d  binders %s' % (name, line, ' '.join(' '.join(g.split()) for g in groups) if groups else '(none)'))
    L += ['', '## THE BINDER GROUPS OF THE NEW THEOREMS: %d' % len(r['hyps'])] + ['  ' + x for x in r['hyps']]
    L += ['', '## THE KERNEL`S DECLARATIONS THE NEW CODE NAMES (the kernel read at %s: %d names; [T](0) %d names; the box`s numerals %d, not printed): %d' % (
        sha[:8], len(decls), len(t0), len(box), len(r['calls']))] + ['  ' + x for x in r['calls']]
    yn = lambda k: ('YES ' + ' ; '.join(r[k])) if r[k] else 'NO'   # noqa: E731
    L += ['',
          '## (R1) A NEW THEOREM OTHER THAN THE ONE OF [T](6)(ii) BINDS A PREMISE ON ζ, AN L-FUNCTION, THE CONTROL OR THE ARCHIVE`S STEP: ' + yn('r1'),
          '## (R2) A PROOF CALLS cQ_not_nonneg, cQ_six, cQ_forty_eight, A COEFFICIENT`S VALUE ABOVE 1 OR A PRODUCT RULE: ' + yn('r2'),
          '## (R3) THE FILE OF [T](2) IMPORTS A FILE OF THE CONTROL OR NAMES AN OBJECT OF IT: ' + yn('r3'),
          '## (R4) A NEW FILE IMPORTS, OPENS OR NAMES A DECLARATION OF THE ARCHIVE, OR WRITES A NUMERAL OF THE BOX: ' + yn('r4'),
          '## (R5) A PROOF CALLS A STATEMENT ABOUT THE CONTROL`S ZEROS BEYOND THE FIVE AND [T](0)`S: ' + yn('r5')]
    want = all(not r[k] for k in ('r1', 'r2', 'r3', 'r4', 'r5'))
    L += ['', '### ### **THE ROUTE CHECK: theorems %d in %d files (%d not at this commit) ; (R1) %s ; (R2) %s ; (R3) %s ; (R4) %s ; (R5) %s ; AS THE EXPECTATION NAMES (N8): %s.**' % (
        n_th, len(files), len(absent), *['YES' if r[k] else 'NO' for k in ('r1', 'r2', 'r3', 'r4', 'r5')], 'YES' if want else 'NO')]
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
