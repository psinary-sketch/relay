# -*- coding: utf-8 -*-
"""b829_route_check.py -- (R439)(5)(i), (2)(dy): THE ROUTE CHECK, by one new tool under this act's name, committed before its run, which reads
the new files and writes one bank, data/b829_route_check.txt.

(5)(i) in its own words: "for each new theorem, its name, its file and line and its hypotheses as the file binds them, each printed; and, of
the new files together, whether any names famContinuation_ne_zero_of_real_one_lt, famZqFn_ne_zero_of_real_one_lt or
famXi_ne_zero_of_real_one_lt, the family's three statements of the real axis beyond 1, or the family's carrier LambdaQZeros, YES with the
line or NO; and whether the carrier of the configuration of [T](3) is, as stated, the set of every s at which the completed function is 0,
YES or NO with the statement printed."

THE READING. Each new file of tools/b829_worklist.py NEW_LEAN_FILES is read at a named commit of the kernel's branch (git show <sha>:<path>,
read only). "Names" is read in the code: comments (`--` to the line's end, `/- ... -/` blocks, doc comments among them) are blanked before the
four names are searched, each as a whole identifier. A mention in a comment is printed apart, under its own heading, and is not a YES of
(5)(i): a head that says what the file does not use names it in prose (feedback: a gate must strip prose). THE HYPOTHESES of a theorem are
its binder groups, `(..)`, `{..}`, `[..]`, between its name and the colon of its statement at bracket depth 0, printed as written. THE
CARRIER: the `carrier :=` field of `def psiConfig` printed, and `psiConfig_mem_iff` printed whole; YES where the field is
`{s : ℂ | psiLam s = 0}` and the iff states `s ∈ (psiConfig hE).carrier ↔ psiLam s = 0` with no hypothesis on `s` but the variable itself.

THE CONTROL, run before every reading and printed: a synthetic file holding one of the four names in code, one in a line comment and one in
a block comment, with a theorem of two binder groups; the reading must give YES at the code line alone, two comment mentions, and the two
groups. A control NOT AS WANTED stops the run with nothing written.

  python -X utf8 -u tools/b829_route_check.py dry <sha>     prints the bank, writes nothing
  python -X utf8 -u tools/b829_route_check.py write <sha>   writes data/b829_route_check.txt (whole, by a scratch name moved over it)
"""
import os
import re
import subprocess
import sys

T = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(T)
D = os.path.join(ROOT, 'data')
sys.path.insert(0, T)
import b829_worklist as K   # noqa: E402

EF = 'D:/SIDE-explicit-formula'
FILES = [p for k, p, _part, _beside in K.NEW_LEAN_FILES if k == EF]
NAMES = ('famContinuation_ne_zero_of_real_one_lt', 'famZqFn_ne_zero_of_real_one_lt', 'famXi_ne_zero_of_real_one_lt', 'LambdaQZeros')
OUT = os.path.join(D, 'b829_route_check.txt')


def strip_comments(text):
    """The text with every comment blanked to spaces, line ends kept, so line numbers stand. Nested block comments counted."""
    out, i, n, depth = [], 0, len(text), 0
    while i < n:
        if depth == 0 and text.startswith('--', i):
            j = text.find('\n', i)
            j = n if j < 0 else j
            out.append(' ' * (j - i))
            i = j
        elif text.startswith('/-', i):
            depth += 1
            out.append('  ')
            i += 2
        elif depth > 0 and text.startswith('-/', i):
            depth -= 1
            out.append('  ')
            i += 2
        elif depth > 0:
            out.append('\n' if text[i] == '\n' else ' ')
            i += 1
        else:
            out.append(text[i])
            i += 1
    return ''.join(out)


def name_hits(text):
    """(code hits, comment hits): lists of (name, line number, the line stripped) for each of NAMES as a whole identifier."""
    code = strip_comments(text)
    raw_lines, code_lines = text.split('\n'), code.split('\n')
    ch, mh = [], []
    for nm in NAMES:
        rx = re.compile(r'(?<![A-Za-z0-9_.])' + re.escape(nm) + r'(?![A-Za-z0-9_])')
        for k, (rl, cl) in enumerate(zip(raw_lines, code_lines), 1):
            if rx.search(cl):
                ch.append((nm, k, rl.strip()))
            elif rx.search(rl):
                mh.append((nm, k, rl.strip()))
    return ch, mh


def theorems(text):
    """[(name, line, [binder groups])] for each `theorem` in the code."""
    code = strip_comments(text)
    res = []
    for m in re.finditer(r'(?m)^theorem\s+([^\s({\[:]+)', code):
        name, line = m.group(1), code.count('\n', 0, m.start()) + 1
        i, depth, groups, start = m.end(), 0, [], None
        while i < len(code):
            c = code[i]
            if c in '({[':
                if depth == 0:
                    start = i
                depth += 1
            elif c in ')}]':
                depth -= 1
                if depth == 0 and start is not None:
                    groups.append(' '.join(code[start:i + 1].split()))
                    start = None
            elif c == ':' and depth == 0:
                break
            i += 1
        res.append((name, line, groups))
    return res


CONTROL = '''/- a head naming LambdaQZeros in prose -/
-- famZqFn_ne_zero_of_real_one_lt in a line comment
theorem ctl_one {E : ℝ} (h : 1 < E) : famXi_ne_zero_of_real_one_lt = 0 := by
  rfl
'''


def control():
    ch, mh = name_hits(CONTROL)
    th = theorems(CONTROL)
    ok = (ch == [('famXi_ne_zero_of_real_one_lt', 3, 'theorem ctl_one {E : ℝ} (h : 1 < E) : famXi_ne_zero_of_real_one_lt = 0 := by')]
          and sorted(n for n, _k, _l in mh) == ['LambdaQZeros', 'famZqFn_ne_zero_of_real_one_lt']
          and th == [('ctl_one', 3, ['{E : ℝ}', '(h : 1 < E)'])])
    return ok, 'THE CONTROL: code hits %d (want 1, line 3), comment mentions %d (want 2), binder groups %r (want 2) -- %s' % (
        len(ch), len(mh), th[0][2] if th else None, 'AS WANTED' if ok else 'NOT AS WANTED')


def show(sha, path):
    r = subprocess.run(['git', '-C', EF, 'show', '%s:%s' % (sha, path)], capture_output=True, text=True, encoding='utf-8')
    if r.returncode != 0:
        raise SystemExit('### git show %s:%s refused: %s' % (sha[:8], path, r.stderr.strip()))
    return r.stdout


def bank(sha):
    ok, cl = control()
    L = ['b829 -- THE ROUTE CHECK, (R439)(5)(i), by tools/b829_route_check.py at SIDE-explicit-formula %s (the branch push-b829-psi)' % sha[:8], '',
         '## ' + cl]
    if not ok:
        return ok, L
    allc, allm, n_th = [], [], 0
    for p in FILES:
        text = show(sha, p)
        th = theorems(text)
        n_th += len(th)
        L += ['', '## %s -- %d lines, %d theorems' % (p, text.count('\n'), len(th))]
        for name, line, groups in th:
            L.append('  %s  :%d  hypotheses %s' % (name, line, ' '.join(groups) if groups else '(none)'))
        ch, mh = name_hits(text)
        allc += [(p,) + h for h in ch]
        allm += [(p,) + h for h in mh]
    L += ['', '## THE FAMILY`S STATEMENTS OF THE REAL AXIS BEYOND 1 AND ITS CARRIER, NAMED IN THE CODE OF THE NEW FILES (comments blanked)']
    for nm in NAMES:
        hits = [h for h in allc if h[1] == nm]
        L.append('  %s: %s' % (nm, 'YES ' + '; '.join('%s:%d %s' % (h[0].split('/')[-1], h[2], h[3]) for h in hits) if hits else 'NO'))
    L += ['', '## THE SAME NAMES IN COMMENTS (prose, not a YES of (5)(i)), printed apart: %d' % len(allm)]
    for h in allm:
        L.append('  %s  %s:%d  %s' % (h[1], h[0].split('/')[-1], h[2], h[3][:200]))
    cfg = show(sha, [p for p in FILES if p.endswith('/Config.lean')][0])
    field = [ln.strip() for ln in cfg.split('\n') if ln.strip().startswith('carrier :=')]
    iff = re.search(r'theorem psiConfig_mem_iff[^\n]*(?:\n  [^\n]*)*', cfg)
    iff_t = ' '.join(iff.group(0).split()) if iff else ''
    yes = (field == ['carrier := {s : ℂ | psiLam s = 0}']
           and 'theorem psiConfig_mem_iff {E : ℝ} (hE : SignedEdge psiA E) (s : ℂ) : s ∈ (psiConfig hE).carrier ↔ psiLam s = 0' in iff_t)
    L += ['', '## THE CARRIER OF THE CONFIGURATION OF [T](3), AS STATED: %s' % ('YES' if yes else 'NO'),
          '  the field: %s' % ('; '.join(field) or 'NOT FOUND'), '  the statement: %s' % (iff_t or 'NOT FOUND')]
    yes_names = [nm for nm in NAMES if any(h[1] == nm for h in allc)]
    L += ['', '### THE ROUTE CHECK: theorems %d in %d files ; the real axis beyond 1 named in code: %s ; LambdaQZeros in code: %s ; the carrier the zero set: %s ; comment mentions %d' % (
        n_th, len(FILES), 'YES' if [n for n in yes_names if n != 'LambdaQZeros'] else 'NO', 'YES' if 'LambdaQZeros' in yes_names else 'NO',
        'YES' if yes else 'NO', len(allm))]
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
