# -*- coding: utf-8 -*-
"""b831_route_check.py -- (R441)(5): THE ROUTE CHECK, by one tool under this act's name, carried from tools/b830_route_check.py and
committed before its run, which reads the new files and writes one bank, data/b831_route_check.txt.

(5) as the ruling gives it: (i) each sum over zeros is over psiConfig, and no statement has a term at 0 or 1; (ii) for [T](3), the family's
famZq_explicitFormula at the control is cited in the file's head; (iii) for [T](4), the statement's hypotheses printed.

THE READING (b830's, unchanged in kind). Each new file of tools/b831_worklist.py NEW_LEAN_FILES is read at a named commit of the kernel's
branch (git show <sha>:<path>, read only); a file not standing at that commit is printed NOT AT THIS COMMIT. Comments are blanked before the
code is read. THE HYPOTHESES of a theorem are its binder groups between its name and the colon of its statement at bracket depth 0.
THE STATEMENT of a theorem is its text from `theorem` to the first `:=`, whitespace collapsed.
(i)(a) A SUM OVER ZEROS in a statement is an occurrence of `famZeroSide (`, `∑' ρ` or `∑ ρ ∈`; the statement reads YES where it names
`psiConfig`. (i)(b) A TERM AT 0 OR 1 in a statement is an occurrence of `poleTerm`, `Hfn k 0`, `Hfn k 1`, `famHfn_zero_eq` or
`famHfn_one_eq`; every hit is printed. The one statement the ruling names beside the criterion, the field's side (`field23_psi_sides`,
(R441)(4)(d) "the arithmetic sides at the field ... and this one"), carries the field's pole term by the ruling's own word and is printed
apart; the verdict of (i)(b) is over every other statement.
(ii) Formula.lean's head (its first block comment) names `famZq_explicitFormula`. (iii) psi_criterion's binder groups and statement.

THE CONTROL, run before every reading and printed: a synthetic file whose one theorem sums over another configuration with a pole term must
read NO at (i)(a) and one hit at (i)(b), and the same with psiConfig and no pole term YES and none; a head without the citation must read NO.
A control NOT AS WANTED stops the run with nothing written.

  python -X utf8 -u tools/b831_route_check.py dry <sha>     prints the bank, writes nothing
  python -X utf8 -u tools/b831_route_check.py write <sha>   writes data/b831_route_check.txt (whole, by a scratch name moved over it)
"""
import os
import re
import subprocess
import sys

T = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(T)
D = os.path.join(ROOT, 'data')
sys.path.insert(0, T)
import b831_worklist as K   # noqa: E402
from b830_route_check import strip_comments, theorems, statement   # noqa: E402

EF = 'D:/SIDE-explicit-formula'
FILES = [p for k, p, _part, _beside in K.NEW_LEAN_FILES if k == EF]
OUT = os.path.join(D, 'b831_route_check.txt')
SUMS = ("famZeroSide (", "∑' ρ", "∑ ρ ∈")
POLES = ('poleTerm', 'Hfn k 0', 'Hfn k 1', 'famHfn_zero_eq', 'famHfn_one_eq')
APART = ('field23_psi_sides',)


def read_file(text):
    """[(name, line, groups, statement, sums YES/NO/None, pole hits)] for each theorem of the code."""
    code = strip_comments(text)
    res = []
    for name, line, groups in theorems(text):
        st = statement(code, name)
        has_sum = any(s in st for s in SUMS)
        res.append((name, line, groups, st, (('YES' if 'psiConfig' in st else 'NO') if has_sum else None),
                    [p for p in POLES if p in st]))
    return res


def head(text):
    m = re.match(r'\s*/-(.*?)-/', text, re.S)
    return m.group(1) if m else ''


CONTROL_BAD = '''theorem ctl_bad (k : ℝ → ℂ) : famZeroSide (otherConfig hE) k = poleTerm k := by
  rfl
'''
CONTROL_GOOD = '''-- poleTerm in a comment alone
theorem ctl_good (k : ℝ → ℂ) : famZeroSide (psiConfig hE) k = 0 := by
  rfl
'''


def control():
    b, g = read_file(CONTROL_BAD), read_file(CONTROL_GOOD)
    h0 = 'famZq_explicitFormula' in head('/- a head with no citation -/\ntheorem x : True := trivial\n')
    h1 = 'famZq_explicitFormula' in head('/- cites famZq_explicitFormula -/\n')
    ok = (len(b) == 1 and b[0][4] == 'NO' and b[0][5] == ['poleTerm'] and len(g) == 1 and g[0][4] == 'YES' and g[0][5] == []
          and not h0 and h1)
    return ok, ('THE CONTROL: another configuration with a pole term read sums %s, poles %r (want NO, [poleTerm]) ; psiConfig with the '
                'pole in a comment read sums %s, poles %r (want YES, []) ; a head without the citation %s, with it %s (want NO, YES) -- %s') % (
        b[0][4] if b else None, b[0][5] if b else None, g[0][4] if g else None, g[0][5] if g else None,
        'YES' if h0 else 'NO', 'YES' if h1 else 'NO', 'AS WANTED' if ok else 'NOT AS WANTED')


def show(sha, path):
    r = subprocess.run(['git', '-C', EF, 'show', '%s:%s' % (sha, path)], capture_output=True, text=True, encoding='utf-8')
    if r.returncode != 0:
        return None
    return r.stdout


def bank(sha):
    ok, cl = control()
    L = ['b831 -- THE ROUTE CHECK, (R441)(5), by tools/b831_route_check.py at SIDE-explicit-formula %s (the branch push-b829-psi)' % sha[:8], '',
         '## ' + cl]
    if not ok:
        return ok, L
    n_th, sums_yes, sums_no, poles, apart, absent, cite, crit = 0, 0, [], [], [], [], None, None
    for p in FILES:
        text = show(sha, p)
        if text is None:
            absent.append(p)
            L += ['', '## %s -- NOT AT THIS COMMIT' % p]
            continue
        rows = read_file(text)
        n_th += len(rows)
        L += ['', '## %s -- %d lines, %d theorems' % (p, text.count('\n'), len(rows))]
        for name, line, groups, st, s, ph in rows:
            L.append('  %s  :%d  hypotheses %s' % (name, line, ' '.join(groups) if groups else '(none)'))
            if s is not None:
                L.append('      a sum over zeros in the statement, over psiConfig: %s' % s)
                if s == 'YES':
                    sums_yes += 1
                else:
                    sums_no.append(name)
            if ph:
                L.append('      a term at 0 or 1 in the statement: %s%s' % (', '.join(ph), ' (APART: the field`s side, by the ruling`s word)' if name in APART else ''))
                (apart if name in APART else poles).append(name)
            if name == 'psi_criterion':
                crit = (groups, st)
        if p.endswith('/Formula.lean'):
            cite = 'famZq_explicitFormula' in head(text)
    L += ['', '## (i)(a) THE SUMS OVER ZEROS: statements with one %d ; over psiConfig %d ; not over psiConfig %d %s' % (
        sums_yes + len(sums_no), sums_yes, len(sums_no), ', '.join(sums_no)),
          '## (i)(b) A TERM AT 0 OR 1 IN A STATEMENT: %d %s ; printed apart (the field`s side) %d %s' % (
        len(poles), ', '.join(poles), len(apart), ', '.join(apart)),
          '## (ii) Formula.lean`s head cites famZq_explicitFormula: %s' % ('NOT AT THIS COMMIT' if cite is None else ('YES' if cite else 'NO')),
          '## (iii) psi_criterion: %s' % ('NOT AT THIS COMMIT' if crit is None else 'hypotheses %s ; statement %s' % (
              ' '.join(crit[0]) if crit[0] else '(none)', crit[1]))]
    L += ['', '### THE ROUTE CHECK: theorems %d in %d files (%d not at this commit) ; sums over psiConfig %s ; a term at 0 or 1 %s ; the citation %s ; the criterion`s hypotheses %s' % (
        n_th, len(FILES) - len(absent), len(absent), 'YES' if not sums_no and sums_yes else 'NO', 'NONE' if not poles else 'PRESENT',
        'NOT AT THIS COMMIT' if cite is None else ('YES' if cite else 'NO'),
        'NOT AT THIS COMMIT' if crit is None else ('NONE' if not crit[0] else 'PRINTED'))]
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
