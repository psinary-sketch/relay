"""b783, ruling (R393)(9): the values Mathlib assigns at a pole or a zero denominator, listed for the cited statements.

For each Lean statement that a paper inside the gated repository cites in a Correspondence row from SIDE-explicit-formula, SIDE-kernel
or SIDE-lv-conservation (read from the gated repository's MAP_OF_LEAN.md, generated from those rows), each use in the statement's file
of a lemma below is listed, one line a use, and placed: inside a proof (a declaration's body, after its `:=`), in the type of a
statement (before its `:=`), in a comment, or not placed. The kernels are read at the act's commits named on the command line, which
carry every statement of the tag of (5) that a paper cites.

THE LEMMAS: the four the clause names (div_zero, inv_zero, Complex.Gamma_zero, riemannZeta_one) and, as "another lemma that names a
value at a pole or a zero denominator": Real.Gamma_zero (Gamma_zero in any namespace), Gamma_neg_nat_eq_zero (Gamma at its other
poles), inv_eq_zero and div_eq_zero_iff (the zero denominator's value inside an equivalence). Matched as identifiers, in any namespace.

usage:
  python -X utf8 -u tools/b783_pole_values.py control
  python -X utf8 -u tools/b783_pole_values.py run EF=<rev> SK=<rev> LV=<rev> [--write]     banks data/b783_pole_values.txt with --write
The navigator's read of SIDE-explicit-formula at v0.47 for the four names, seen data ((9)), is counted again as a control at f1bb361f.
"""
import os
import re
import subprocess
import sys
import time

ACT = 'b783'
RELAY = os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace('\\', '/')
PARENT = os.path.dirname(RELAY)
GATED = PARENT + '/Leveled-Foundations-Safe'
KERNELS = {'EF': ('SIDE-explicit-formula', PARENT + '/SIDE-explicit-formula'),
           'SK': ('SIDE-kernel', PARENT + '/SIDE-kernel'),
           'LV': ('SIDE-lv-conservation', PARENT + '/SIDE-lv-conservation')}
EF_V047 = 'f1bb361f'
BANK = RELAY + '/data/b783_pole_values.txt'
FOUR = ['div_zero', 'inv_zero', 'Complex.Gamma_zero', 'riemannZeta_one']
LEMMAS = ['div_zero', 'inv_zero', 'Gamma_zero', 'Gamma_neg_nat_eq_zero', 'riemannZeta_one', 'inv_eq_zero', 'div_eq_zero_iff']
IDENT = re.compile(r'(?<![A-Za-z0-9_.\'])((?:[A-Za-z_][A-Za-z0-9_]*\.)*(%s))(?![A-Za-z0-9_\'])' % '|'.join(LEMMAS))
DECL = re.compile(r'^\s*(?:@\[[^\]]*\]\s*)*(?:(?:private|protected|noncomputable|nonrec|partial|unsafe|scoped)\s+)*'
                  r'(theorem|lemma|def|abbrev|instance|example|structure|class|inductive|axiom|opaque)\b\s*([^\s:({\[]*)')


def comment_mask(text):
    """a list of booleans, True where the character stands in a comment (line comments, nested block comments). Strings skipped. Pure."""
    n, i, depth, m = len(text), 0, 0, [False] * len(text)
    instr = False
    while i < n:
        if depth == 0 and not instr and text.startswith('--', i):
            j = text.find('\n', i)
            j = n if j < 0 else j
            for k in range(i, j):
                m[k] = True
            i = j
            continue
        if not instr and text.startswith('/-', i):
            depth += 1
            m[i] = m[i + 1] = True
            i += 2
            continue
        if depth > 0 and text.startswith('-/', i):
            depth -= 1
            m[i] = m[i + 1] = True
            i += 2
            continue
        if depth > 0:
            m[i] = True
            i += 1
            continue
        c = text[i]
        if c == '"' and (i == 0 or text[i - 1] != '\\'):
            instr = not instr
        i += 1
    return m


def place_uses(text):
    """each use of a lemma in the text: (line, column, the identifier, the lemma, the place, the declaration's kind and name).
    The place: 'comment', 'type' (after a declaration's head and before its first `:=` outside comments), 'body' (after it), or
    'not placed' (no declaration before it). Pure."""
    m = comment_mask(text)
    starts = [0]
    for i, c in enumerate(text):
        if c == '\n':
            starts.append(i + 1)
    lines = text.split('\n')
    decls = []
    for ln, l in enumerate(lines):
        mm = DECL.match(l)
        if mm and not m[starts[ln] + mm.start(1)]:
            decls.append((starts[ln] + mm.start(1), mm.group(1), mm.group(2) or '(anonymous)'))
    out = []
    for mo in IDENT.finditer(text):
        pos = mo.start(1)
        ln = max(k for k in range(len(starts)) if starts[k] <= pos)
        col = pos - starts[ln]
        if m[pos]:
            out.append((ln + 1, col + 1, mo.group(1), mo.group(2), 'comment', '', ''))
            continue
        before = [d for d in decls if d[0] <= pos]
        if not before:
            out.append((ln + 1, col + 1, mo.group(1), mo.group(2), 'not placed', '', ''))
            continue
        d0, kind, name = before[-1]
        if kind in ('structure', 'class', 'inductive'):
            place = 'type'
        else:
            place = 'body' if body_start(text, m, d0, pos) is not None else 'type'
        out.append((ln + 1, col + 1, mo.group(1), mo.group(2), place, kind, name))
    return out


OPEN, CLOSE = '([{⦃⟨', ')]}⦄⟩'


def body_start(text, m, d0, end):
    """the position where a declaration's body begins, if before end: the first `:=` at bracket depth 0 outside comments, a `where`
    at depth 0, or a line whose first character is `|` (the arms of a definition by cases); None if none stands before end. Pure."""
    depth, i = 0, d0
    while i < end:
        if m[i]:
            i += 1
            continue
        c = text[i]
        if c in OPEN:
            depth += 1
        elif c in CLOSE:
            depth = max(0, depth - 1)
        elif depth == 0:
            if text.startswith(':=', i):
                return i
            if (text.startswith('where', i) and (i == 0 or not (text[i - 1].isalnum() or text[i - 1] in '_.'))
                    and (i + 5 >= len(text) or not (text[i + 5].isalnum() or text[i + 5] in "_'"))):
                return i
            if c == '|' and i > d0 and text[text.rfind('\n', 0, i) + 1:i].strip() == '':
                return i
        i += 1
    return None


def control():
    t1 = ('theorem a (x : Real) : x / 0 = 0 := by\n  rw [div_zero]\n'
          '-- div_zero in a line comment\n'
          '/- a block /- nested inv_zero -/ still div_zero -/\n'
          'theorem b (h : (0 : Real)⁻¹ = 0 := inv_zero) : True := trivial\n'
          'def c : Real := Real.Gamma_zero ▸ 0\n'
          'theorem d : True := by simp [Nat.div_zero, div_zero_iff_x]\n')
    got = [(u[0], u[2], u[4], u[6]) for u in place_uses(t1)]
    want = [(2, 'div_zero', 'body', 'a'), (3, 'div_zero', 'comment', ''), (4, 'inv_zero', 'comment', ''), (4, 'div_zero', 'comment', ''),
            (5, 'inv_zero', 'type', 'b'), (6, 'Real.Gamma_zero', 'body', 'c'), (7, 'Nat.div_zero', 'body', 'd')]
    cases = [('the planted file: each use placed', got == want, got)]
    t2 = 'riemannZeta_one\ntheorem e : True := trivial\n'
    g2 = [(u[0], u[4]) for u in place_uses(t2)]
    cases.append(('a use before any declaration not placed', g2 == [(1, 'not placed')], g2))
    t3 = '/-- doc naming div_zero -/\ntheorem f : True := trivial\n'
    g3 = [(u[0], u[4]) for u in place_uses(t3)]
    cases.append(('a docstring use is a comment', g3 == [(1, 'comment')], g3))
    t4 = "theorem g : True := by\n  have := inv_eq_zero (G := Real)\n  exact div_eq_zero_iff'.mpr\n"
    g4 = [(u[0], u[2], u[4]) for u in place_uses(t4)]
    cases.append(("primed and suffixed names not matched, the plain one placed", g4 == [(2, 'inv_eq_zero', 'body')], g4))
    t5 = 'def h : Nat → Nat\n  | 0 => (div_zero 1).symm ▸ 0\n  | n => n\n'
    g5 = [(u[0], u[4]) for u in place_uses(t5)]
    cases.append(('a definition by cases: its arms are its body', g5 == [(2, 'body')], g5))
    t6 = 'theorem k (x : Real) (hx : x / 0 = div_zero x ▸ 0) : True := trivial\n'
    g6 = [(u[0], u[4]) for u in place_uses(t6)]
    cases.append(('a use inside a binder of the type is in the type', g6 == [(1, 'type')], g6))
    good = 0
    for title, ok, g in cases:
        good += ok
        print('  CASE %-62s %s' % (title, 'AS WANTED' if ok else 'NOT AS WANTED: %r' % (g,)))
    print('### CONTROL: CASES %d ; AS WANTED %d' % (len(cases), good))
    return 0 if good == len(cases) else 1


def git(repo, *args):
    r = subprocess.run(['git', '-C', repo] + list(args), capture_output=True)
    return r.returncode, r.stdout.decode('utf-8', 'replace')


def read_map():
    rc, head = git(GATED, 'rev-parse', 'HEAD')
    rc, text = git(GATED, 'show', 'HEAD:MAP_OF_LEAN.md')
    rows = []
    for l in text.split('\n'):
        if not l.startswith('| `'):
            continue
        cells = [c.strip() for c in l.strip().strip('|').split('|')]
        if len(cells) < 7:
            continue
        decl = cells[0].strip('`')
        kernel = cells[1]
        fm = re.match(r'`([^`]+)`\s*:(\d+)', cells[3])
        rows.append({'decl': decl, 'kernel': kernel, 'tag': cells[2], 'file': fm.group(1) if fm else None,
                     'line': int(fm.group(2)) if fm else None, 'cited': cells[-1]})
    return head.strip(), rows


def navigator_control():
    repo = KERNELS['EF'][1]
    rc, out = git(repo, 'grep', '-n', '-F', '-e', 'div_zero', '-e', 'inv_zero', '-e', 'Complex.Gamma_zero', '-e', 'riemannZeta_one', EF_V047, '--', '*.lean')
    hits = [l for l in out.split('\n') if l.strip()]
    files = sorted(set(l.split(':')[1] for l in hits))
    four = re.compile(r'(?<![A-Za-z0-9_.\'])((?:[A-Za-z_][A-Za-z0-9_]*\.)*(div_zero|inv_zero|Complex\.Gamma_zero|Gamma_zero|riemannZeta_one))(?![A-Za-z0-9_\'])')
    uses = []
    for f in files:
        rc, text = git(repo, 'show', '%s:%s' % (EF_V047, f))
        for u in place_uses(text):
            if u[3] in ('div_zero', 'inv_zero', 'riemannZeta_one') or (u[3] == 'Gamma_zero' and u[2].endswith('Complex.Gamma_zero')):
                uses.append((f,) + u)
    return hits, files, uses


def navigator_lines(P):
    hits, files, uses = navigator_control()
    lines = sorted(set((u[0], u[1]) for u in uses))
    lf = sorted(set(u[0] for u in uses))
    own = [x for x in lines if x[0].startswith('SIDEExplicitFormula/')]
    ownf = sorted(set(x[0] for x in own))
    ownplaces = sorted(set(u[5] for u in uses if u[0].startswith('SIDEExplicitFormula/')))
    vend = [x for x in lines if x[0].startswith('Vendored/')]
    z23 = [x for x in lines if x[0].startswith('Zeta23/')]
    P('  THE NAVIGATOR`S READ AS A CONTROL ((9): "fourteen lines in nine files, eight of them this laboratory`s own and each inside a proof, the')
    P('  rest in the vendored files, not read"), at SIDE-explicit-formula %s over every .lean file. As plain strings the four names stand on %d' % (EF_V047, len(hits)))
    P('  lines in %d files, riemannZeta_one among them as the head of riemannZeta_one_sub; as identifiers, each use placed by this tool:' % len(files))
    P('  LINES %d IN %d FILES (the navigator: 14 in 9, %s) ; IN SIDEExplicitFormula/ %d LINES IN %d FILES (the navigator`s own: 8, %s), THEIR PLACES %s ;' % (
        len(lines), len(lf), 'EQUAL' if (len(lines), len(lf)) == (14, 9) else 'NOT EQUAL', len(own), len(ownf),
        'EQUAL' if len(own) == 8 else 'NOT EQUAL', ', '.join(ownplaces)))
    P('  THE REST %d LINES: Vendored/ %d, Zeta23/ %d (Zeta23/FromPNTPlus and Zeta23/RvM, the navigator`s "vendored files").' % (
        len(lines) - len(own), len(vend), len(z23)))
    for u in uses:
        P('    %s :%d %s ; %s%s' % (u[0], u[1], u[3], u[5], (' of %s %s' % (u[6], u[7])) if u[6] else ''))


def run(revs, write):
    out = []
    P = out.append
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    head, rows = read_map()
    P('%s -- (R393)(9): THE VALUES MATHLIB ASSIGNS AT A POLE OR A ZERO DENOMINATOR, EACH USE IN THE FILE OF A CITED STATEMENT, ONE LINE A USE (%s)' % (ACT, stamp[:10]))
    P('')
    P('### by tools/b783_pole_values.py run at %s. The cited statements: the rows of MAP_OF_LEAN.md in Leveled-Foundations-Safe at %s' % (stamp, head[:8]))
    P('### (generated from the Correspondence tables of the papers inside) whose kernel is one of the three. The kernels read at %s.' % ', '.join(
        '%s %s' % (KERNELS[k][0], revs[k][:8]) for k in ('EF', 'SK', 'LV')))
    P('### The lemmas, matched as identifiers in any namespace: %s; the four the clause names and, as lemmas naming a value at a pole or a' % ', '.join(LEMMAS))
    P('### zero denominator, Gamma_zero in Real, Gamma_neg_nat_eq_zero, inv_eq_zero and div_eq_zero_iff. Each line: the kernel, the file and')
    P('### line, the identifier, the place (body: inside a declaration after its :=, a proof for a theorem; type: before its :=; comment), the')
    P('### declaration, and for a use in the type of a cited statement its paper and row.')
    P('')
    cited = [r for r in rows if r['kernel'] in [v[0] for v in KERNELS.values()]]
    P('  THE MAP: rows %d ; in the three kernels %d (SIDE-explicit-formula %d, SIDE-kernel %d, SIDE-lv-conservation %d) ; with no file read %d' % (
        len(rows), len(cited), *[sum(1 for r in cited if r['kernel'] == KERNELS[k][0]) for k in ('EF', 'SK', 'LV')],
        sum(1 for r in cited if not r['file'])))
    byfile = {}
    for r in cited:
        if r['file']:
            byfile.setdefault((r['kernel'], r['file']), []).append(r)
    P('  THE FILES OF CITED STATEMENTS: %d' % len(byfile))
    P('')
    counts = {'body': 0, 'type': 0, 'comment': 0, 'not placed': 0}
    typed_cited, absent = [], []
    nuse = 0
    for (kernel, f) in sorted(byfile):
        k = [x for x in KERNELS if KERNELS[x][0] == kernel][0]
        repo = KERNELS[k][1]
        rc, text = git(repo, 'show', '%s:%s' % (revs[k], f))
        if rc != 0:
            absent.append((kernel, f))
            P('  %s %s: ABSENT AT %s' % (kernel, f, revs[k][:8]))
            continue
        names = {r['decl'].split('.')[-1]: r for r in byfile[(kernel, f)]}
        for (ln, col, ident, lemma, place, kind, name) in place_uses(text):
            nuse += 1
            counts[place] += 1
            note = ''
            if place == 'type':
                r = names.get(name)
                if r:
                    typed_cited.append((kernel, f, ln, ident, name, r))
                    note = ' ; IN THE TYPE OF A CITED STATEMENT: %s, cited by %s' % (r['decl'], r['cited'])
                else:
                    note = ' ; in the type of a statement no paper cites by this map'
            P('  %s %s :%d col %d: %s ; %s%s%s' % (kernel, f, ln, col, ident, place,
                                                  (' of %s %s' % (kind, name)) if kind else '', note))
    P('')
    P('  THE COUNT: uses %d ; inside a body (a proof, or a definition`s body) %d ; in a type %d ; in a comment %d ; not placed %d ; files absent %d' % (
        nuse, counts['body'], counts['type'], counts['comment'], counts['not placed'], len(absent)))
    P('  IN THE TYPE OF A CITED STATEMENT: %d%s' % (len(typed_cited), '' if not typed_cited else ' -- ' + ' ; '.join(
        '%s %s :%d %s (%s)' % (t[0], t[1], t[2], t[3], t[5]['cited']) for t in typed_cited)))
    P('')
    navigator_lines(P)
    P('')
    P('### FOOT: each use inside a body stands inside a proof or a definition`s body and not in a statement`s type, and the papers take no line')
    P('### for it ((9)); a use in the type of a cited statement is named above with its paper and row; a use the read cannot place is named as')
    P('### not placed. The read is textual: a type that consults such a value without naming one of these lemmas, and a lemma that simp or')
    P('### another tactic uses without its name in the text, are not found by it.')
    text = '\n'.join(out) + '\n'
    print(text, end='')
    if write:
        data = text.encode('utf-8')
        tmp = BANK + '.tmp'
        with open(tmp, 'wb') as f:
            f.write(data)
        os.replace(tmp, BANK)
        print('### BANKED: data/b783_pole_values.txt, %d bytes, %d lines' % (len(data), text.count('\n')))
    return 0 if not absent else 1


if __name__ == '__main__':
    a = sys.argv[1:]
    if a == ['control']:
        sys.exit(control())
    if a and a[0] == 'run':
        revs = dict(x.split('=', 1) for x in a[1:] if '=' in x)
        if set(revs) == {'EF', 'SK', 'LV'} and set(x for x in a[1:] if '=' not in x) <= {'--write'}:
            sys.exit(run(revs, '--write' in a[1:]))
    print(__doc__)
    sys.exit(2)
