# -*- coding: utf-8 -*-
"""b871_route_check.py -- (R481)(5)(a): THE ROUTE CHECK, by one tool under this act's name, carried from tools/b831_route_check.py
(data/b871_carry_route_check.txt) and WRITTEN AGAIN for this act's five readings, committed before its run; it reads the new files and
writes one bank, data/b871_route_check.txt.

(5)(a) as the ruling gives it: for each new theorem, its name, its file and line and its hypotheses as the file binds them, each printed;
and, of the new files together, five readings:
  (R1) WHETHER THE CRITERION of [T](2)(iv) (`three_criterion`) or the statement beside the control of [T](2)(v) (`three_beside_control`)
       binds a hypothesis or an edge: YES with the line, or NO.
  (R2) WHETHER THE PRODUCT LEMMA of [T](1)(v) (`famJoin_productLemma`) binds a hypothesis other than its two configurations and a count
       for each (a binder of type FamConfig, a real constant, or famHCount of one of them): YES with the line, or NO.
  (R3) WHETHER THE CONTROL'S VERDICT IS CALLED BY NAME, `fam_criterion_control` or `controlFailureExists`, in the code of a proof (comments
       blanked), and proved a second time nowhere (no new theorem's statement holds the control's inequality with no such call in its
       proof): YES with the line, or NO.
  (R4) WHETHER ANY NEW STATEMENT ASSERTS THAT A ZERO EXISTS of psiLam, of zeta or of a Dirichlet L-function: a statement with `∃` that
       names psiLam, riemannZeta, LFunction or a configuration of them (field23Config, zetaWeilConfig, chiWeilConfig, psiConfig,
       threeConfig): YES with the line, or NO.
  (R5) WHETHER THE FILE OF (4)(d) HOLDS A NUMERAL OF THE BOX: the numerals of the corners' definitions in Schema/ZQ/OffZero/Box.lean are
       read at the same commit inside this tool and never printed; the file of (4)(d), comments included, is searched for each:
       YES with the line and the numeral not printed, or NO; the file not at the commit: NOT AT THIS COMMIT.
THE READING (b831's helpers, unchanged): each new file of tools/b871_worklist.py NEW_LEAN_FILES is read at a named commit of the kernel's
branch (git show <sha>:<path>, read only); comments are blanked before the code is read; the hypotheses of a theorem are its binder groups
between its name and the colon of its statement at bracket depth 0; its statement is its text from `theorem` to the first `:=`.
THE CONTROLS, run before every reading and printed, each planted: a criterion with a hypothesis reads YES and one with none NO (R1); a
product lemma with a further hypothesis reads YES and one with two configurations and two counts NO (R2); a proof calling the verdict by
name reads YES and one with the name in a comment alone NO (R3); a statement `∃ s, psiLam s = 0` reads YES and one with no `∃` NO (R4);
a planted numeral of a planted box found and a file with none clean (R5). A control NOT AS WANTED stops the run with nothing written.

  python -X utf8 -u tools/b871_route_check.py dry <sha>     prints the bank, writes nothing
  python -X utf8 -u tools/b871_route_check.py write <sha>   writes data/b871_route_check.txt (whole, by a scratch name moved over it)
"""
import os
import re
import subprocess
import sys

T = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(T)
D = os.path.join(ROOT, 'data')
sys.path.insert(0, T)
import b871_worklist as K   # noqa: E402
from b831_route_check import strip_comments, theorems, statement   # noqa: E402

EF = 'D:/SIDE-explicit-formula'
FILES = [p for k, p, _part, _beside in K.NEW_LEAN_FILES if k == EF]
BOX = 'SIDEExplicitFormula/Schema/ZQ/OffZero/Box.lean'
BOXFILE = 'SIDEExplicitFormula/Schema/ZQ/OffZero/RightOfLine.lean'
OUT = os.path.join(D, 'b871_route_check.txt')
CRIT = ('three_criterion', 'three_beside_control')
PROD = 'famJoin_productLemma'
VERDICT = ('fam_criterion_control', 'controlFailureExists')
ZERO_OF = ('psiLam', 'riemannZeta', 'LFunction', 'field23Config', 'zetaWeilConfig', 'chiWeilConfig', 'psiConfig', 'threeConfig')
CORNERS = ('x0', 'x1', 'y0', 'y1')


def prod_extra(groups):
    """The binder groups of the product lemma other than configurations, real constants and a count of one of them."""
    out = []
    for g in groups:
        body = g.strip()[1:-1]
        if ':' not in body:
            out.append(g)
            continue
        ty = body.split(':', 1)[1].strip()
        if ty in ('FamConfig', 'ℝ') or re.fullmatch(r'famHCount \S+ \S+', ty):
            continue
        out.append(g)
    return out


def calls(code, names):
    """[(line, name)] for each name in the code (comments blanked) outside a statement: on a line after a `:=` or `by`."""
    hits = []
    for i, l in enumerate(code.split('\n'), 1):
        for n in names:
            if re.search(r'(?<![\w.])(?:[\w.]*\.)?%s(?![\w])' % re.escape(n), l) and not re.match(r'\s*theorem\s', l):
                hits.append((i, n))
    return hits


def zero_exists(st):
    """MENDED FORWARD after its dry run at 3f50f927 read YES at psi_count_at and threeConfig_count, whose `∃` is of a count's constant:
    an `∃` whose own variable stands in a carrier of one of ZERO_OF, or at which psiLam, riemannZeta or an LFunction is 0."""
    cfgs = '|'.join(ZERO_OF)
    for m in re.finditer(r'∃\s*\(?\s*([^\s,:∈()]+)', st):
        v, rest = re.escape(m.group(1)), st[m.start():]
        if re.search(r'(?<![\w])%s\s*∈\s*[^,]*(?<![\w])(%s)(?![\w])[^,]*\.carrier' % (v, cfgs), rest):
            return True
        if re.search(r'(?<![\w])(psiLam|riemannZeta|LFunction)(?![\w])[^=,]*(?<![\w])%s(?![\w])[^=,]*=\s*0' % v, rest):
            return True
    return False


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
    hits = []
    for i, l in enumerate(text.split('\n'), 1):
        toks = set(re.findall(r'\d+(?:\.\d+)?', l))
        if toks & nums:
            hits.append(i)
    return hits


def read_file(text):
    code = strip_comments(text)
    return code, [(name, line, groups, statement(code, name)) for name, line, groups in theorems(text)]


def control():
    rows = []
    _c, a = read_file('theorem three_criterion (h : True) : True := trivial\n')
    _c, b = read_file('theorem three_criterion : True := trivial\n')
    rows.append(('(R1) a criterion with a hypothesis read YES, one with none NO', bool(a and a[0][2]) and bool(b) and not b[0][2]))
    _c, c = read_file('theorem famJoin_productLemma {Z₁ Z₂ : FamConfig} {A₁ A₂ : ℝ} (h₁ : famHCount Z₁ A₁) (h₂ : famHCount Z₂ A₂) (hx : RiemannHypothesis) : True := trivial\n')
    _c, d = read_file('theorem famJoin_productLemma {Z₁ Z₂ : FamConfig} {A₁ A₂ : ℝ} (h₁ : famHCount Z₁ A₁) (h₂ : famHCount Z₂ A₂) : True := trivial\n')
    rows.append(('(R2) a product lemma with a further hypothesis read YES, one with two configurations and two counts NO',
                 bool(c) and len(prod_extra(c[0][2])) == 1 and bool(d) and prod_extra(d[0][2]) == []))
    e_code, _e = read_file('theorem t : True := by\n  exact fam_criterion_control\n')
    f_code, _f = read_file('-- fam_criterion_control in a comment alone\ntheorem t : True := trivial\n')
    rows.append(('(R3) a proof calling the verdict by name read YES, the name in a comment alone NO', bool(calls(e_code, VERDICT)) and not calls(f_code, VERDICT)))
    _c, g = read_file('theorem t : ∃ s : ℂ, psiLam s = 0 := sorry\n')
    _c, h = read_file('theorem t {s : ℂ} (hs : psiLam s = 0) : 2 ≤ 2 := le_rfl\n')
    _c, g2 = read_file('theorem t : ∃ ρ ∈ field23Config.carrier, ρ.re ≠ 1 / 2 := sorry\n')
    _c, h2 = read_file('theorem t {E : ℝ} (hE : SignedEdge psiA E) : ∃ A₀ : ℝ, famHCount (psiConfig hE) A₀ := sorry\n')
    rows.append(('(R4) a statement that a zero of psiLam exists, and one of a point of the field`s carrier, read YES; one with no ∃, and one whose ∃ is a count`s constant, NO',
                 bool(g) and zero_exists(g[0][3]) and bool(g2) and zero_exists(g2[0][3]) and bool(h) and not zero_exists(h[0][3])
                 and bool(h2) and not zero_exists(h2[0][3])))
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
    L = ['b871 -- THE ROUTE CHECK, (R481)(5)(a), by tools/b871_route_check.py at SIDE-explicit-formula %s (the branch push-b871-three)' % sha[:8], '',
         '### read only, by git show at the commit; comments blanked before the code is read; no numeral of Schema/ZQ/OffZero/ printed ((15)).', '',
         '## THE CONTROLS'] + cl
    if not ok:
        return ok, L
    n_th, absent = 0, []
    r1, r2, r3, r4, r5 = [], None, [], [], None
    crit_seen, prod_seen = [], False
    for p in FILES:
        text = show(sha, p)
        if text is None:
            absent.append(p)
            L += ['', '## %s -- NOT AT THIS COMMIT' % p]
            continue
        code, rows = read_file(text)
        n_th += len(rows)
        L += ['', '## %s -- %d lines, %d theorems' % (p, text.count('\n'), len(rows))]
        for name, line, groups, st in rows:
            L.append('  %s  :%d  hypotheses %s' % (name, line, ' '.join(groups) if groups else '(none)'))
            if name in CRIT:
                crit_seen.append(name)
                if groups:
                    r1.append('%s :%d' % (name, line))
            if name == PROD:
                prod_seen = True
                ex = prod_extra(groups)
                r2 = ['%s :%d %s' % (name, line, g) for g in ex]
            if zero_exists(st):
                r4.append('%s :%d' % (name, line))
        r3 += ['%s :%d %s' % (p.rsplit('/', 1)[-1], i, n) for i, n in calls(code, VERDICT)]
        if p == BOXFILE:
            bt = show(sha, BOX)
            nums = box_numerals(bt) if bt else set()
            r5 = ('THE BOX NOT READ' if not nums else ['%s :%d (the numeral not printed)' % (p.rsplit('/', 1)[-1], i) for i in box_hits(text, nums)])
    L += ['',
          '## (R1) THE CRITERION OR THE STATEMENT BESIDE THE CONTROL BINDS A HYPOTHESIS OR AN EDGE: %s ; read %s' % (
              ('YES ' + ', '.join(r1)) if r1 else 'NO', ', '.join(crit_seen) or 'NONE AT THIS COMMIT'),
          '## (R2) THE PRODUCT LEMMA BINDS A HYPOTHESIS BEYOND ITS TWO CONFIGURATIONS AND A COUNT FOR EACH: %s' % (
              'NOT AT THIS COMMIT' if not prod_seen else (('YES ' + ' ; '.join(r2)) if r2 else 'NO')),
          '## (R3) THE CONTROL`S VERDICT CALLED BY NAME, PROVED A SECOND TIME NOWHERE: %s' % (('YES ' + ', '.join(r3)) if r3 else 'NO'),
          '## (R4) A NEW STATEMENT ASSERTS THAT A ZERO EXISTS OF psiLam, OF zeta OR OF A DIRICHLET L-FUNCTION: %s' % (('YES ' + ', '.join(r4)) if r4 else 'NO'),
          '## (R5) THE FILE OF (4)(d) HOLDS A NUMERAL OF THE BOX: %s' % (
              'NOT AT THIS COMMIT' if r5 is None else (r5 if isinstance(r5, str) else (('YES ' + ', '.join(r5)) if r5 else 'NO')))]
    want = (not r1 and crit_seen, prod_seen and not r2, bool(r3), not r4, r5 is None or r5 == [])
    L += ['', '### ### **THE ROUTE CHECK: theorems %d in %d files (%d not at this commit) ; (R1) %s ; (R2) %s ; (R3) %s ; (R4) %s ; (R5) %s ; AS THE EXPECTATIONS NAME (N5): %s.**' % (
        n_th, len(FILES) - len(absent), len(absent), 'YES' if r1 else 'NO', 'NOT AT THIS COMMIT' if not prod_seen else ('YES' if r2 else 'NO'),
        'YES' if r3 else 'NO', 'YES' if r4 else 'NO', 'NOT AT THIS COMMIT' if r5 is None else ('YES' if r5 else 'NO'),
        'YES' if all(bool(w) for w in want) else 'NO')]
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
