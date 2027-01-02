# -*- coding: utf-8 -*-
"""tools/b874_route_read.py -- (R484)(3)(h): THE ROUTE READ OF b874, EACH OBJECT OF [T](0) CHECKED AT ITS FILE AND LINE.

Carried from tools/b873_route_read.py (data/b874_carry_route_read.txt) and WRITTEN AGAIN for this act at step zero: its commit v0.67's
e3c0ed39, main's head; its list of objects [T](0) of (R484) as the ferry gives it (data/b874_ferry.txt :61), no object of b873's left. For
each object it reads the file at that commit in SIDE-explicit-formula (git show, read only) and finds each line at which the name is
declared (def, theorem, lemma, structure, abbrev, class, instance, inductive, the namespace's prefix dropped). It prints AT where a
declaration stands at the line cited, AT ANOTHER LINE with both numbers where it stands elsewhere, and NOT FOUND where none stands; (3)(h)
"where an object stands at another line or reads otherwise, the seat prints both and goes by the file". NO LINE'S TEXT IS PRINTED, so that
no numeral of Schema/ZQ/OffZero/ is printed ((R484)(15)). Its planted controls: a name planted at a line not its own read AT ANOTHER LINE,
a name absent read NOT FOUND, a known declaration read AT, a prefix not read as its name.
Beside the objects: the files (3)(h) names to be read, each with its line count and its count of declarations (read whole by the seat's
Read tool in the session, the numerals of OffZero/ masked in what is printed, which here is nothing); THE SEARCH OF THE TREE of (3)(h):
the names of [T](0)'s last paragraph and of the act's proposed declarations read absent at that commit by git grep -w, the folder
Schema/ZQ/LastStep read absent, and the files that hold a divided slope, an order of an analytic function or an integral over (0, ∞) of
a complex exponential; and the library's statements the leads of [T](8) name, each at its file and line at the library's pin.

  python -X utf8 -u tools/b874_route_read.py dry      prints the reading, writes nothing
  python -X utf8 -u tools/b874_route_read.py write    writes data/b874_route_read.txt (new)
"""
import os
import re
import subprocess
import sys

T = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(T)
BANK = os.path.join(ROOT, 'data', 'b874_route_read.txt')
EF = 'D:/SIDE-explicit-formula'
ML = EF + '/.lake/packages/mathlib'
AT = 'e3c0ed39'
S = 'SIDEExplicitFormula/'
NL = '\n'
# ### [T](0) of (R484) (data/b874_ferry.txt :61), file by file, each path under SIDEExplicitFormula/
OBJECTS = (
    ('Schema/ZQ/Continuation.lean', (('qBase_ne', 33), ('zqFn', 122), ('zqFn_agrees', 138), ('zqFn_holomorphic', 147), ('zqFn_real', 206))),
    ('Schema/EpsteinZQ.lean', (('qBase', 72), ('LambdaQZeros', 92))),
    ('Schema/ZQ/Zeros.lean', (('zq_analyticOnNhd', 27), ('zq_conj', 65), ('aE', 98), ('aE_differentiable', 104), ('aE_eq', 121), ('aE_one', 125),
                              ('aE_zero_finite', 132), ('mem_C', 145), ('C_re_gt', 173), ('zq_order_ne_top', 222), ('zq_analyticAt', 233),
                              ('zqZeroConfig', 319))),
    ('Schema/ZQ/LogDeriv.lean', (('cQ', 63), ('cQ_conv', 84), ('uQ_summable', 266), ('cC', 273), ('cC_summable', 307),
                                 ('zq_ne_zero_of_three_halves_le', 341), ('zq_logDeriv', 396))),
    ('Schema/ZQ/RealAxis.lean', (('zq_ne_zero_of_real_one_lt', 23),)),
    ('Schema/ZQ/OffZero/RightOfLine.lean', (('zq_zero_right_of_line', 36),)),
    ('Schema/ZQ/Mechanism/CoeffSign.lean', (('cQ_six', 247), ('cQ_forty_eight', 281), ('cQ_not_nonneg', 291))))
# ### (3)(h): the files the seat reads before it writes
READS = ('Schema/ZQ/Zeros.lean', 'Schema/ZQ/LogDeriv.lean', 'Schema/ZQ/RealAxis.lean', 'Schema/ZQ/Continuation.lean',
         'Schema/ZQ/OffZero/RightOfLine.lean', 'Schema/ZQ/EF/Landau.lean', 'Schema/ZQ/EF/Contour.lean')
# ### (3)(h) THE SEARCH OF THE TREE: the names of [T](0)'s last paragraph, and the names the act proposes for its groups
NEW_NAMES = ('PoleData', 'WindowHypU', 'LastStepConditions', 'WindowBound', 'ArchiveLastStep', 'zqPosZeros', 'rampQ', 'gQ', 'PhiQ',
             'kappaQ', 'poleShape', 'entire_pole_shape', 'zq_poleSide', 'rampQ_measurable', 'rampQ_growth', 'rampQ_laplace',
             'lastStep_conditions', 'zq_lastStep')
LASTSTEP = 'SIDEExplicitFormula/Schema/ZQ/LastStep'
TREE_FORMS = (('a divided slope (dslope)', r'\bdslope\b'), ('the order of an analytic function (analyticOrderAt)', r'\banalyticOrderAt\b'),
              ('an integral over (0, oo) of a complex exponential (Ioi with cexp or Complex.exp)', r'Ioi.*(cexp|Complex\.exp)'),
              ('the floor of a real in a sum bound (Nat.floor or the floor sign)', r'(Nat\.floor|⌊[^⌋]*⌋₊).*cQ|cQ.*(Nat\.floor|⌊[^⌋]*⌋₊)'))
# ### [T](8)'s leads: the library's statements, each by its last name, searched at the library's pin
LIB = (('(i) the order', 'analyticOrderAt'), ('(i) the order as a natural', 'analyticOrderAt_eq_natCast'), ('(i) the order finite', 'analyticOrderAt_ne_top'),
       ('(i) the factor at a zero', 'exists_eventuallyEq_pow_smul_nonzero_iff'), ('(ii) the divided slope', 'dslope'),
       ('(ii) the slope off the point', 'dslope_of_ne'), ('(iii) eventually 0 or eventually not 0', 'eventually_eq_zero_or_eventually_ne_zero'),
       ('(vii) the transform of an exponential', 'integral_exp_mul_complex_Ioi'), ('(viii) the integral of a sum', 'integral_tsum'))
KW = r'(?:def|theorem|lemma|structure|abbrev|class|instance|inductive|axiom|opaque)'


def show(f):
    r = subprocess.run(['git', '-C', EF, 'show', '%s:%s' % (AT, S + f)], capture_output=True, text=True, encoding='utf-8', errors='replace')
    return r.stdout.replace('\r', '').split(NL) if r.returncode == 0 else None


def grep_count(name):
    r = subprocess.run(['git', '-C', EF, 'grep', '-c', '-w', name, AT, '--', 'SIDEExplicitFormula'], capture_output=True, text=True,
                       encoding='utf-8', errors='replace')
    return sum(int(l.rsplit(':', 1)[1]) for l in r.stdout.split(NL) if l.strip())


def grep_files(pat):
    r = subprocess.run(['git', '-C', EF, 'grep', '-l', '-E', pat, AT, '--', 'SIDEExplicitFormula'], capture_output=True, text=True,
                       encoding='utf-8', errors='replace')
    return sorted(l.split(':', 1)[1] for l in r.stdout.split(NL) if l.strip())


def lib_decl(name):
    pat = r'^\s*(@\[[^]]*\]\s*)?((noncomputable|protected|private|nonrec)\s+)*(def|theorem|lemma)\s+([A-Za-z_.]+\.)?' + re.escape(name) + r'([^A-Za-z0-9_.]|$)'
    r = subprocess.run(['git', '-C', ML, 'grep', '-n', '-E', pat, 'HEAD', '--', 'Mathlib'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    return [':'.join(l.split(':')[1:3]) for l in r.stdout.split(NL) if l.strip()]


def decl_lines(src, name):
    pat = re.compile(r'^\s*(?:@\[[^\]]*\]\s*)?(?:(?:noncomputable|private|protected|scoped)\s+)*' + KW + r'\s+(?:[\w.]+\.)?' + re.escape(name) + r'(?![\w.\'])')
    return [i for i, l in enumerate(src, 1) if pat.match(l)]


def word(src, name, line):
    if src is None:
        return 'FILE NOT FOUND'
    at = decl_lines(src, name)
    if line in at:
        return 'AT'
    if at:
        return 'AT ANOTHER LINE: cited :%d, declared at %s' % (line, ', '.join(':%d' % x for x in at))
    return 'NOT FOUND'


def controls():
    src = ['namespace X', 'theorem foo_bar : True := trivial', '', 'def baz := 1', 'structure Q where', '  carrier : Nat']
    return [('a known declaration read AT', word(src, 'foo_bar', 2) == 'AT'),
            ('a name planted at a line not its own read AT ANOTHER LINE', word(src, 'baz', 2).startswith('AT ANOTHER LINE')),
            ('a name absent read NOT FOUND', word(src, 'qux', 2) == 'NOT FOUND'),
            ('a prefix of a name not read as the name', word(src, 'foo', 2) == 'NOT FOUND'),
            ('the tree search finds a name that stands (zqFn, a positive control)', grep_count('zqFn') > 0),
            ('the library search finds a statement that stands (dslope_of_ne, a positive control)', len(lib_decl('dslope_of_ne')) == 1)]


def main(argv):
    if argv not in (['dry'], ['write']):
        sys.exit(__doc__)
    ctl = controls()
    mlhead = subprocess.run(['git', '-C', ML, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
    L = ['b874 -- THE ROUTE READ OF (R484)(3)(h): EACH OBJECT OF [T](0) AT ITS FILE AND LINE IN SIDE-explicit-formula AT %s (v0.67, main`s head), by tools/b874_route_read.py' % AT, '',
         '### git show, read only; no line`s text printed (no numeral of Schema/ZQ/OffZero/ printed, (R484)(15)); the file governs where the line differs.',
         '### The seat`s reads before it writes ((3)(h)): the files below, read by the Read tool in the session at the kernel`s clone at main`s head before',
         '### group (a) is written; the library`s statements of [T](8) read at the library`s pin %s.' % mlhead[:8], '',
         '## THE CONTROLS']
    L += ['  %s: %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    L += ['', '## THE OBJECTS: name | file | cited line | reading']
    n = {'AT': 0, 'OTHER': 0, 'NOT': 0}
    for f, objs in OBJECTS:
        src = show(f)
        for name, line in objs:
            w = word(src, name, line)
            n['AT' if w == 'AT' else 'OTHER' if w.startswith('AT ANOTHER') else 'NOT'] += 1
            L.append('  %s | %s | :%d | %s' % (name, S + f, line, w))
    tot = sum(n.values())
    L += ['', '## THE FILES (3)(h) NAMES TO BE READ: file | lines | declarations']
    for f in READS:
        src = show(f)
        L.append('  %s | %s | %s' % (S + f, len(src) if src else 'FILE NOT FOUND', len(decl_lines_any(src)) if src else '-'))
    hits = [(nm, grep_count(nm)) for nm in NEW_NAMES]
    stand = [(nm, c) for nm, c in hits if c]
    tr = subprocess.run(['git', '-C', EF, 'ls-tree', '-d', '--name-only', AT, LASTSTEP], capture_output=True, text=True, encoding='utf-8')
    lastst = 'STANDS' if tr.stdout.strip() else 'ABSENT'
    L += ['', '## THE SEARCH OF THE TREE AT %s ((3)(h), git grep over SIDEExplicitFormula/)' % AT,
          '  the names of [T](0)`s last paragraph and the act`s proposed names, by git grep -w: searched %d ; standing %d%s' % (
              len(hits), len(stand), (': ' + ', '.join('%s (%d)' % x for x in stand)) if stand else ''),
          '  the folder %s: %s' % (LASTSTEP, lastst)]
    for w, pat in TREE_FORMS:
        fs = grep_files(pat)
        L.append('  the files that hold %s: %d: %s' % (w, len(fs), ', '.join(fs) or 'none'))
    L += ['', '## THE LIBRARY`S STATEMENTS OF [T](8)`S LEADS AT THE LIBRARY`S PIN %s: lead | name | file:line of each declaration' % mlhead[:8]]
    nlib = 0
    for w, nm in LIB:
        at = lib_decl(nm)
        nlib += 1 if at else 0
        L.append('  %s | %s | %s' % (w, nm, ', '.join(at) or 'NOT FOUND'))
    cok = sum(1 for _w, o in ctl if o)
    L += ['', '### ### **THE ROUTE READ: OBJECTS %d ; AT %d ; AT ANOTHER LINE %d ; NOT FOUND %d ; FILES TO BE READ %d ; NAMES SEARCHED %d, STANDING %d ; '
          'Schema/ZQ/LastStep %s ; LIBRARY LEADS %d, FOUND %d ; CONTROLS %d OF %d AS WANTED.**'
          % (tot, n['AT'], n['OTHER'], n['NOT'], len(READS), len(hits), len(stand), lastst, len(LIB), nlib, cok, len(ctl))]
    t = NL.join(L) + NL
    print(t)
    if cok != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if argv == ['write']:
        with open(BANK, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(t)
        print('WRITTEN data/b874_route_read.txt', len(L), 'lines')


def decl_lines_any(src):
    pat = re.compile(r'^\s*(?:@\[[^\]]*\]\s*)?(?:(?:noncomputable|private|protected|scoped)\s+)*' + KW + r'\s')
    return [i for i, l in enumerate(src, 1) if pat.match(l)]


if __name__ == '__main__':
    main(sys.argv[1:])
