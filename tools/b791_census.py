"""b791 (R401)(4)(a): THE CENSUS TOOL. Lists every declaration of the nineteen modules of part 2's [P](2) at SIDE-explicit-formula v0.49
(read from the tag's blobs by git cat-file, nothing written in the kernel) with its file, its line, its length in lines and the lines of
its statement and proof that name the form, the number 23, the coefficients, the gamma base or a bound at 3/2. Comments and docstrings
are blanked before the search (line numbers kept), since the clause counts the lines of a statement and its proof, not its prose.
For the seat's read it also prints the census declarations each one's statement and proof name (its uses). A word search lists and does
not class: the classes are the seat's, read from data/b791_census_classes.json by `bank`.

  python -X utf8 -u tools/b791_census.py control   -- the two controls of (4)(a), printed and banked to data/b791_census_controls.txt
  python -X utf8 -u tools/b791_census.py rows      -- the rows of the nineteen, banked to data/b791_census_rows.json and printed
  python -X utf8 -u tools/b791_census.py bank      -- the rows with the seat's classes: data/b791_family_census.txt
  add `dry` after any mode to print and write nothing.
"""
import json, os, re, subprocess, sys

KERNEL = 'D:/SIDE-explicit-formula'
TAG = 'v0.49'
TAG_COMMIT = '6bd94cbfce87548ff08d092ee2faef855ca46d5b'
PRE = 'SIDEExplicitFormula/Schema/'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NINETEEN = ('EpsteinZQ.lean', 'ZQ/Lattice.lean', 'ZQ/Theta.lean', 'ZQ/FEPair.lean', 'ZQ/Continuation.lean', 'ZQ/RealAxis.lean',
            'ZQ/Growth.lean', 'ZQ/Bound.lean', 'ZQ/LogDeriv.lean', 'ZQ/Zeros.lean', 'ZQ/Count.lean', 'ZQ/EF/Xi.lean', 'ZQ/EF/Lines.lean',
            'ZQ/EF/Heights.lean', 'ZQ/EF/Contour.lean', 'ZQ/EF/Landau.lean', 'ZQ/EF/FullLine.lean', 'ZQ/EF/ZeroSum.lean', 'ZQ/EF/Main.lean')
NAVIGATOR_LINES = 5016
CLASSES = ('FORM-FREE', 'BY THE DISCRIMINANT', 'BY THE FORM\'S SHAPE', 'BY A BOUND AT -23')

# the five searches of (4)(a), each on comment-blanked text
NEEDLES = (
    ('form', re.compile(r'\bQ0form\b|\bQ0\b|\bfour_mul_Q0form\b|m \^ 2 \+ m \* n \+ 6 \* n \^ 2')),
    ('23', re.compile(r'(?<![\w.])23(?![\w.])')),
    ('coefficients', re.compile(r'\brQ\b|\bcQ\b|\brQ_\w+|\bcQ_\w+')),
    ('gamma base', re.compile(r'\bqBase\b|2 \* Real\.pi / Real\.sqrt|2 \* π / √')),
    ('3/2', re.compile(r'\b3 / 2\b|\b3/2\b|\(3 : ℝ\) / 2|\(3 / 2 : ℝ\)|\b1\.5\b')),
)
DECL = re.compile(r'^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial|unsafe)\s+)*'
                  r'(theorem|lemma|def|abbrev|structure|instance|class|inductive|opaque|axiom|example)\b\s*([^\s:({\[]*)')
BOUNDARY = re.compile(r'^(?:/-|end\b|namespace\b|section\b|noncomputable section\b|open\b|variable\b|#|set_option\b|@\[|attribute\b|'
                      r'local\b|notation\b|macro\b|import\b|universe\b|scoped\b|mutual\b)')


def blob(path, commit=TAG_COMMIT):
    r = subprocess.run(['git', '-C', KERNEL, 'cat-file', '-p', '%s:%s' % (commit, path)], capture_output=True)
    if r.returncode:
        sys.exit('### REFUSED: %s:%s not read: %s' % (commit[:8], path, r.stderr.decode('utf-8', 'replace').strip()))
    return r.stdout.decode('utf-8')


def blank_comments(text):
    """`/- ... -/` (nested) and `--` to the line's end replaced by spaces; newlines kept, so line numbers stand. Pure."""
    out, i, depth, n = [], 0, 0, len(text)
    while i < n:
        two = text[i:i + 2]
        if depth == 0 and two == '--':
            j = text.find('\n', i)
            j = n if j < 0 else j
            out.append(' ' * (j - i))
            i = j
        elif two == '/-':
            depth += 1
            out.append('  ')
            i += 2
        elif depth and two == '-/':
            depth -= 1
            out.append('  ')
            i += 2
        elif depth:
            out.append('\n' if text[i] == '\n' else ' ')
            i += 1
        else:
            out.append(text[i])
            i += 1
    return ''.join(out)


def declarations(text):
    """[(kind, name, first line, last line)] of the top-level declarations, 1-based; a declaration runs to the line before the next
    column-0 item, trailing blank lines dropped. Read on the raw text (its column-0 heads), so a docstring closes the one before. Pure."""
    raw = text.split('\n')
    # mended forward at the rows' dry ((R401)(2)(w)): a head is matched on the comment-blanked line, so prose inside a comment that
    # opens with `lemma` or `def` heads nothing; a raw `/-` at column 0 (a docstring or a section comment) still closes the one before
    code = blank_comments(text).split('\n')
    heads = []
    for i, (l, c) in enumerate(zip(raw, code), 1):
        m = DECL.match(c)
        if m:
            heads.append((i, m.group(1), m.group(2) or '(anonymous)'))
        elif l.startswith('/-') or BOUNDARY.match(c):
            heads.append((i, None, None))
    out = []
    for k, (i, kind, name) in enumerate(heads):
        if kind is None:
            continue
        j = heads[k + 1][0] - 1 if k + 1 < len(heads) else len(raw)
        while j > i and not raw[j - 1].strip():
            j -= 1
        out.append((kind, name, i, j))
    return out


def rows_of(path, commit=TAG_COMMIT, names_all=None):
    text = blob(PRE + path, commit)
    code = blank_comments(text).split('\n')
    rows = []
    for kind, name, a, b in declarations(text):
        span = code[a - 1:b]
        hits = {}
        for key, rx in NEEDLES:
            ln = [a + o for o, l in enumerate(span) if rx.search(l)]
            if ln:
                hits[key] = ln
        rows.append({'file': path, 'line': a, 'end': b, 'length': b - a + 1, 'kind': kind, 'name': name, 'hits': hits,
                     'code_lines': sum(1 for l in span if l.strip())})
    return rows, text.count('\n')


def short(n):
    return n.split('.')[-1]


def add_uses(allrows):
    names = {}
    for r in allrows:
        names.setdefault(short(r['name']), []).append(r)
    rx = re.compile(r'(?<![\w.\'])([A-Za-z_][\w\']*)')
    cache = {}
    for r in allrows:
        if r['file'] not in cache:
            cache[r['file']] = blank_comments(blob(PRE + r['file'])).split('\n')
        span = cache[r['file']][r['line'] - 1:r['end']]
        toks = set()
        for l in span:
            for m in rx.finditer(l):
                toks.add(m.group(1))
                toks.add(short(m.group(1)))
        r['uses'] = sorted(t for t in toks if t in names and t != short(r['name']))


def fmt(r):
    h = ' ; '.join('%s %s' % (k, ','.join(':%d' % x for x in v)) for k, v in r['hits'].items()) or 'NAMES NONE'
    u = ' ; uses ' + ', '.join(r.get('uses', [])) if r.get('uses') else ''
    return '%s :%d-:%d (%d lines) %s %s -- %s%s' % (r['file'], r['line'], r['end'], r['length'], r['kind'], r['name'], h, u)


def write(path, text, dry):
    if dry:
        print('DRY: %s not written (%d bytes)' % (path, len(text.encode('utf-8'))))
        return
    with open(os.path.join(ROOT, path), 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print('WRITTEN %s' % path)


def control(dry):
    L = ['b791 -- THE CENSUS TOOL`S TWO CONTROLS, (R401)(4)(a), BEFORE ITS ROWS (tools/b791_census.py control, SIDE-explicit-formula %s = %s)' % (TAG, TAG_COMMIT[:8]), '']
    mrows, _ = rows_of('ZQ/MultLogDeriv.lean')
    # mended forward at its dry run ((R401)(2)(w)): the clause reads "which names no form, and must return every declaration as naming
    # none"; (4)(a)'s list holds the form apart from the coefficients, so the control reads the form's column; every other column is
    # printed beside it as found, none dropped
    named = [r for r in mrows if r['hits'].get('form')]
    other = [r for r in mrows if r['hits'] and not r['hits'].get('form')]
    L.append('## (1) Schema/ZQ/MultLogDeriv.lean: %d declarations listed; NAMING THE FORM: %d ; NAMING ANOTHER OF THE FIVE AND NOT THE FORM: %d (%s)'
             % (len(mrows), len(named), len(other), ', '.join('%s :%d %s' % (r['name'], r['line'], '/'.join(r['hits'])) for r in other) or 'none'))
    L += ['  ' + fmt(r) for r in mrows]
    c1 = len(mrows) > 0 and not named
    L.append('  CONTROL (1): %s' % ('AS WANTED -- every declaration names no form' if c1 else 'NOT AS WANTED'))
    if other:
        L.append('  BESIDE IT, AS FOUND: %d of %d declarations name the control`s coefficients (rQ, cQ), the module`s section "(iii) At the control";'
                 ' [P](2)`s "stated for any sequence already" reads true of the other %d' % (len(other), len(mrows), len(mrows) - len(other)))
    erows, _ = rows_of('EpsteinZQ.lean')
    q = [r for r in erows if r['name'] == 'Q0form']
    c2 = len(q) == 1 and bool(q[0]['hits'].get('form'))
    L += ['', '## (2) Schema/EpsteinZQ.lean: %d declarations; the form`s own declaration Q0form' % len(erows)]
    L += ['  ' + fmt(r) for r in q]
    L.append('  CONTROL (2): %s' % ('AS WANTED -- Q0form listed as naming the form' if c2 else 'NOT AS WANTED'))
    # a planted control on the blanking: a needle inside a comment must not count
    planted = rows_of_text('/-- Q0form 23 rQ qBase 3 / 2 -/\ntheorem t : True := by\n  -- Q0form 23\n  trivial\n')
    c3 = planted == [('theorem', 't', {})]
    L.append('')
    L.append('## (3) THE BLANKING: a declaration whose every needle stands in its docstring or a line comment lists as naming none: %s' % ('AS WANTED' if c3 else 'NOT AS WANTED %r' % planted))
    L += ['', '### ### **CONTROLS %d OF 3 AS WANTED**' % (c1 + c2 + c3), '']
    print('\n'.join(L))
    write('data/b791_census_controls.txt', '\n'.join(L), dry)
    return c1 and c2 and c3


def rows_of_text(text):
    code = blank_comments(text).split('\n')
    out = []
    for kind, name, a, b in declarations(text):
        hits = {}
        for key, rx in NEEDLES:
            ln = [a + o for o, l in enumerate(code[a - 1:b]) if rx.search(l)]
            if ln:
                hits[key] = ln
        out.append((kind, name, hits))
    return out


def rows(dry):
    allrows, lines = [], {}
    for p in NINETEEN:
        r, n = rows_of(p)
        allrows += r
        lines[p] = n
    add_uses(allrows)
    tot = sum(lines.values())
    for r in allrows:
        print(fmt(r))
    covered = sum(r['length'] for r in allrows)
    print('### MODULES %d ; LINES %d (the navigator`s count %d: %s) ; DECLARATIONS %d ; LINES INSIDE A DECLARATION %d ; NAMING NONE OF THE FIVE %d'
          % (len(NINETEEN), tot, NAVIGATOR_LINES, 'EQUAL' if tot == NAVIGATOR_LINES else 'NOT EQUAL', len(allrows), covered,
             sum(1 for r in allrows if not r['hits'])))
    write('data/b791_census_rows.json', json.dumps({'tag': TAG, 'commit': TAG_COMMIT, 'module_lines': lines, 'rows': allrows},
                                                   ensure_ascii=False, indent=1) + '\n', dry)


def bank(dry):
    R = json.load(open(os.path.join(ROOT, 'data/b791_census_rows.json'), encoding='utf-8'))
    C = json.load(open(os.path.join(ROOT, 'data/b791_census_classes.json'), encoding='utf-8'))
    cls = C['classes']
    missing = [r['file'] + ' ' + r['name'] for r in R['rows'] if '%s %s' % (r['file'], r['name']) not in cls]
    bad = [k for k, v in cls.items() if v['class'] not in CLASSES]
    if missing or bad:
        sys.exit('### REFUSED: unclassed %d %s ; unknown class %s' % (len(missing), missing[:5], bad[:5]))
    L = ['b791 -- THE CENSUS OF THE NINETEEN MODULES, (R401)(4)(a), SIDE-explicit-formula %s = %s; one row a declaration: its file, its line, its'
         % (TAG, R['commit'][:8]),
         '### length in lines, the lines of its statement and proof naming the form, 23, the coefficients, the gamma base or a bound at 3/2 (by',
         '### tools/b791_census.py, comments blanked), the census declarations it uses, and THE SEAT`S CLASS with the ground read in its statement',
         '### and proof. A word search lists and does not class; every class below is the seat`s read. The four classes of [P](3); a declaration',
         '### holding two takes the later. Controls: data/b791_census_controls.txt.', '']
    for p in NINETEEN:
        L.append('## %s (%d lines)' % (p, R['module_lines'][p]))
        for r in [r for r in R['rows'] if r['file'] == p]:
            c = cls['%s %s' % (r['file'], r['name'])]
            L.append('  %s' % fmt(r))
            L.append('      CLASS: %s -- %s' % (c['class'], c['ground']))
        L.append('')
    L.append('## THE FOOT: THE LINES OF EACH CLASS BY MODULE (a declaration`s lines are its :first to :last; lines outside any declaration --')
    L.append('## the header, imports, namespaces, section comments -- counted apart as OUTSIDE)')
    L.append('  %-24s %10s %12s %12s %12s %9s %7s' % ('module', 'FORM-FREE', 'DISCRIMINANT', 'SHAPE', 'BOUND -23', 'OUTSIDE', 'TOTAL'))
    tot = dict((c, 0) for c in CLASSES)
    tot_out = 0
    for p in NINETEEN:
        rs = [r for r in R['rows'] if r['file'] == p]
        by = dict((c, sum(r['length'] for r in rs if cls['%s %s' % (p, r['name'])]['class'] == c)) for c in CLASSES)
        out = R['module_lines'][p] - sum(by.values())
        for c in CLASSES:
            tot[c] += by[c]
        tot_out += out
        L.append('  %-24s %10d %12d %12d %12d %9d %7d' % (p, by[CLASSES[0]], by[CLASSES[1]], by[CLASSES[2]], by[CLASSES[3]], out, R['module_lines'][p]))
    allv = sum(tot.values()) + tot_out
    L.append('  %-24s %10d %12d %12d %12d %9d %7d' % ('ALL', tot[CLASSES[0]], tot[CLASSES[1]], tot[CLASSES[2]], tot[CLASSES[3]], tot_out, allv))
    inside = sum(tot.values())
    ff_d = tot[CLASSES[0]] + tot[CLASSES[1]]
    L.append('  FORM-FREE OR BY THE DISCRIMINANT: %d of %d lines inside a declaration (%.1f%%), %d of all %d lines (%.1f%%)'
             % (ff_d, inside, 100.0 * ff_d / inside, ff_d, allv, 100.0 * ff_d / allv))
    for c in CLASSES:
        L.append('  %s: %d declarations, %d lines' % (c, sum(1 for v in cls.values() if v['class'] == c), tot[c]))
    # mended forward at the bank's dry ((R401)(2)(w), (y)): the control bank reads 12 of MultLogDeriv's 14 declarations for any sequence
    L.append('  OUTSIDE THE CENSUS BY [P](2): ZQ/OffZero, ZQ/Mechanism, ZQ/FromCoefficients.lean; ZQ/MultLogDeriv.lean, 12 of its 14 declarations')
    L.append('  stated for any sequence and 2 at the control`s coefficients, its section (iii) (data/b791_census_controls.txt (1));')
    L.append('  ZQ/CeilingWitness.lean (51 lines) named on neither side of [P](2), unclassed by the seat`s read (data/b791_misses.txt (1)).')
    L.append('')
    L.append('### ### **THE CENSUS: MODULES %d ; DECLARATIONS %d ; LINES %d ; FORM-FREE %d ; BY THE DISCRIMINANT %d ; BY THE FORM`S SHAPE %d ; BY A BOUND AT -23 %d ; OUTSIDE A DECLARATION %d**'
             % (len(NINETEEN), len(R['rows']), allv, tot[CLASSES[0]], tot[CLASSES[1]], tot[CLASSES[2]], tot[CLASSES[3]], tot_out))
    L.append('')
    print('\n'.join(L[-16:]))
    write('data/b791_family_census.txt', '\n'.join(L), dry)


if __name__ == '__main__':
    a = sys.argv[1:]
    dry = 'dry' in a
    mode = a[0] if a else ''
    if mode == 'control':
        sys.exit(0 if control(dry) else 1)
    elif mode == 'rows':
        rows(dry)
    elif mode == 'bank':
        bank(dry)
    else:
        sys.exit(__doc__)
