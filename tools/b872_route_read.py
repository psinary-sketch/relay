# -*- coding: utf-8 -*-
"""tools/b872_route_read.py -- (R482)(3)(h): THE ROUTE READ OF b872, EACH OBJECT OF [T](0) CHECKED AT ITS FILE AND LINE.

Carried from tools/b871_route_read.py (data/b872_carry_route_read.txt) and set at b872 step zero: its commit v0.65's 48e0b264 and its list of
objects [T](0) of (R482) as the ferry gives it (data/b872_ferry.txt :61), no object of b871's left. For each object it reads the file at that
commit in SIDE-explicit-formula (git show, read only) and finds each line at which the name is declared (def, theorem, lemma, structure,
abbrev, class, instance, inductive or a field `name :` of a structure, the namespace's prefix dropped). It prints AT where a declaration
stands at the line cited, AT ANOTHER LINE with both numbers where it stands elsewhere, and NOT FOUND where none stands; (3)(h) "where an
object stands at another line or reads otherwise, the seat prints both and goes by the file". NO LINE'S TEXT IS PRINTED, so that no numeral
of Schema/ZQ/OffZero/Box.lean or of any file of that folder is printed ((R482)(15)). Its planted controls: a name planted at a line not its
own read AT ANOTHER LINE, a name absent read NOT FOUND, and a known declaration read AT. Beside the objects, the search of (3)(h): the names
of the new declarations of the four groups read absent at that commit by git grep -w, their count printed.

  python -X utf8 -u tools/b872_route_read.py dry      prints the reading, writes nothing
  python -X utf8 -u tools/b872_route_read.py write    writes data/b872_route_read.txt (new)
"""
import os
import re
import subprocess
import sys

T = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(T)
BANK = os.path.join(ROOT, 'data', 'b872_route_read.txt')
EF = 'D:/SIDE-explicit-formula'
AT = '48e0b264'
S = 'SIDEExplicitFormula/'
NL = '\n'
# ### [T](0) of (R482) as the ferry gives it (data/b872_ferry.txt :61), file by file; the second form's counts at ClassChar :71 to :115 and the
# ### control's counts at CoeffSign :178 to :190 named by the seat from the file (the ferry names them by their values)
OBJECTS = (
    ('Schema/ZQ/Family.lean', (('control', 55), ('famR', 58), ('famR_control', 170), ('famR_control_fun', 176), ('famArch', 131),
                               ('famArch_control', 192))),
    ('Schema/EpsteinZQ.lean', (('rQ', 59), ('primeTermQ', 112))),
    ('Schema/ZQ/EF/FamStatement.lean', (('formTwoOneThree', 47), ('famR_formTwoOneThree_one', 65))),
    ('Schema/ZQ/LogDeriv.lean', (('rQ_one', 56), ('cQ', 63))),
    ('Schema/ZQ/Mechanism/NoEuler.lean', (('rQ_two', 81), ('rQ_three', 85), ('rQ_six', 89), ('rQ_six_ne', 94), ('zq_coeff_not_multiplicative', 99),
                                          ('rQ_half_one', 107))),
    ('Schema/ZQ/MultLogDeriv.lean', (('lc', 36), ('lc_eq_zero_of_not_isPrimePow', 174), ('cQ_eq_lc', 195), ('mul_of_lc_eq_zero', 345),
                                     ('lc_eq_zero_iff_mul', 350))),
    ('Schema/ZQ/EF/FamCoeffControl.lean', (('famC_control', 21), ('famC_control_fun', 38))),
    ('Schema/Field23.lean', (('field23Config', 67), ('field23_beside_control', 111))),
    ('Schema/Field23/FamSide.lean', (('c23', 183), ('c23_nonneg', 193), ('field23_rhs_fam', 233), ('field23_minus_control', 242),
                                     ('field23_one_sign_fam', 249))),
    ('H2Sign.lean', (('classK', 24),)),
    ('B321Identity.lean', (('poleTerm', 29),)),
    ('Schema/Field23/ClassChar.lean', (('psiA', 40), ('bound213', 49), ('famR213_of', 59), ('famR213_two', 71), ('famR213_three', 82),
                                       ('famR213_four', 93), ('famR213_six', 104), ('famR213_eight', 115), ('psiA_one', 128), ('psiA_two', 133),
                                       ('psiA_three', 138), ('psiA_six', 148), ('lc_psiA_two', 167), ('lc_psiA_three', 173), ('lc_psiA_four', 179),
                                       ('lc_psiA_six', 185), ('lc_psiA_eight', 191), ('psiA_six_mul', 210), ('cQ_six_ne_zero', 214),
                                       ('psiA_mul_where_control_not', 221))),
    ('Schema/Field23/ThreeChars.lean', (('three_criterion', 113), ('three_beside_control', 137))),
    ('Schema/Field23/ThreeWeights.lean', (('threeWeight', 44), ('threeWeight_primeTerm', 52), ('three_side_joined', 63), ('quad23_four', 79),
                                          ('vonMangoldt_four', 87), ('not_isPrimePow_six', 97), ('vonMangoldt_six', 101), ('c23_two', 107),
                                          ('c23_three', 114), ('c23_four', 121), ('c23_six', 128), ('c23_eight', 133), ('threeWeight_values', 167),
                                          ('threeWeight_beside_control', 175))),
    ('Schema/ZQ/Mechanism/CoeffSign.lean', (('rQ_twelve', 178), ('rQ_sixteen', 182), ('rQ_twenty_four', 186), ('rQ_forty_eight', 190),
                                            ('cQ_twelve', 259), ('cQ_sixteen', 266), ('cQ_twenty_four', 272), ('cQ_forty_eight', 281))),
    ('Window/CQLeast.lean', (('cQ_least_negative', 30),)),
    ('Schema/ZQ/Zeros.lean', (('zqZeroConfig', 319),)),
    ('Schema/ZQ/OffZero/SP4.lean', (('zq_offline_zero', 32),)),
    ('Schema/ZQ/OffZero/Carrier.lean', (('carrier_of_box', 21),)),
    ('Schema/ZQ/OffZero/Located.lean', (('zq_offline_zero_located', 25),)),
    ('Schema/ZQ/OffZero/Box.lean', (('x0', 21), ('x1', 22), ('y0', 23), ('y1', 24))))
# ### (3)(h) "THE SEAT SEARCHES THE TREE BEFORE IT WRITES A DEFINITION": the new names of the four groups, each to read absent at AT
NEW_NAMES = ('fieldA', 'planeA', 'fieldA_one', 'fieldA_two', 'fieldA_three', 'fieldA_six', 'fieldA_values', 'planeA_one', 'planeA_zero_end',
             'planeA_one_end', 'planeA_two', 'planeA_three', 'planeA_six', 'planeA_values', 'control_on_plane', 'plane_statement',
             'plane_with_control', 'plane_span', 'plane_control_third', 'plane_control_zero', 'lc_fieldA_one', 'lc_fieldA_two',
             'lc_fieldA_three', 'lc_fieldA_six', 'plane_control_weights', 'c23_off_primePow', 'control_weight_iff_mul', 'control_weight_six',
             'prime_term_alone', 'half_lt_x0', 'zq_zero_right_of_line_located', 'zq_zero_right_of_line', 'bound213_high', 'famR213_twelve',
             'famR213_sixteen', 'famR213_twenty_four', 'famR213_forty_eight', 'psiA_twelve', 'psiA_sixteen', 'psiA_twenty_four',
             'psiA_forty_eight', 'lc_psiA_twelve', 'lc_psiA_sixteen', 'lc_psiA_twenty_four', 'lc_psiA_forty_eight', 'not_isPrimePow_twelve',
             'not_isPrimePow_twenty_four', 'not_isPrimePow_forty_eight', 'quad23_sixteen', 'vonMangoldt_sixteen', 'c23_twelve', 'c23_sixteen',
             'c23_twenty_four', 'c23_forty_eight', 'threeWeight_twelve', 'threeWeight_sixteen', 'threeWeight_twenty_four',
             'threeWeight_forty_eight', 'threeWeight_high_values', 'threeWeight_high_beside_control')
KW = r'(?:def|theorem|lemma|structure|abbrev|class|instance|inductive|axiom|opaque)'


def path(f):
    return f[1:] if f.startswith('=') else S + f


def show(f):
    r = subprocess.run(['git', '-C', EF, 'show', '%s:%s' % (AT, path(f))], capture_output=True, text=True, encoding='utf-8', errors='replace')
    return r.stdout.replace('\r', '').split(NL) if r.returncode == 0 else None


def grep_count(name):
    r = subprocess.run(['git', '-C', EF, 'grep', '-c', '-w', name, AT, '--', 'SIDEExplicitFormula'], capture_output=True, text=True,
                       encoding='utf-8', errors='replace')
    return sum(int(l.rsplit(':', 1)[1]) for l in r.stdout.split(NL) if l.strip())


def decl_lines(src, name):
    """the lines (1-based) at which name is declared in src, pure: a keyword then the name (any namespace prefix dropped), or a field."""
    pat = re.compile(r'^\s*(?:@\[[^\]]*\]\s*)?(?:(?:noncomputable|private|protected|scoped)\s+)*' + KW + r'\s+(?:[\w.]+\.)?' + re.escape(name) + r'(?![\w.\'])')
    fld = re.compile(r'^\s+' + re.escape(name) + r'\s*:')
    return [i for i, l in enumerate(src, 1) if pat.match(l) or fld.match(l)]


def word(src, name, line):
    if src is None:
        return 'FILE NOT FOUND'
    if name is None:
        return 'A LINE CITED WITH NO NAME: the file holds %d lines, the line %s' % (len(src), 'STANDS' if line <= len(src) else 'PAST THE END')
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
            ('a field of a structure read AT', word(src, 'carrier', 6) == 'AT'),
            ('the tree search finds a name that stands (psiA, a positive control)', grep_count('psiA') > 0)]


def main(argv):
    if argv not in (['dry'], ['write']):
        sys.exit(__doc__)
    ctl = controls()
    L = ['b872 -- THE ROUTE READ OF (R482)(3)(h): EACH OBJECT OF [T](0) AT ITS FILE AND LINE IN SIDE-explicit-formula AT %s (v0.65, main`s head), by tools/b872_route_read.py' % AT, '',
         '### git show, read only; no line`s text printed (no numeral of Schema/ZQ/OffZero/ printed, (R482)(15)); the file governs where the line differs.',
         '### The seat`s reads before it writes, made in the session before this bank by the Read tool and git grep at the kernel`s clone: ClassChar.lean',
         '### whole; FamSide.lean at :1 to :40 and :176 to :255; MultLogDeriv.lean at :34 to :47, :170 to :197 and :340 to :354; NoEuler.lean at :76 to',
         '### :115; FamCoeffControl.lean whole; FamStatement.lean at :47 and :65 by git grep; ThreeWeights.lean whole; CoeffSign.lean at the values of',
         '### [T](4) by git grep; Window/CQLeast.lean at :14 to :47 by git grep; Located.lean, Carrier.lean and Box.lean with every numeral masked.',
         '### THE SEARCH OF THE TREE (3)(h) for the sequence (r0 + 2 r1)/2 and for a combination of two sequences by a real parameter: no definition',
         '### named fieldA or planeA and none matching plane, combo, lerp or segment; the new names of the four groups below, each read by git grep -w.', '',
         '## THE CONTROLS']
    L += ['  %s: %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    L += ['', '## THE OBJECTS: name | file | cited line | reading']
    n = {'AT': 0, 'OTHER': 0, 'NOT': 0, 'LINE': 0}
    for f, objs in OBJECTS:
        src = show(f)
        for name, line in objs:
            w = word(src, name, line)
            k = 'AT' if w == 'AT' else 'OTHER' if w.startswith('AT ANOTHER') else 'LINE' if w.startswith('A LINE') else 'NOT'
            n[k] += 1
            L.append('  %s | %s | :%d | %s' % (name or '(a line)', path(f), line, w))
    tot = sum(n.values())
    hits = [(nm, grep_count(nm)) for nm in NEW_NAMES]
    stand = [(nm, c) for nm, c in hits if c]
    L += ['', '## THE SEARCH OF THE TREE AT %s FOR THE NEW NAMES OF THE FOUR GROUPS (git grep -w over SIDEExplicitFormula/)' % AT,
          '  names searched %d ; names standing %d%s' % (len(hits), len(stand), (': ' + ', '.join('%s (%d)' % x for x in stand)) if stand else '')]
    cok = sum(1 for _w, o in ctl if o)
    L += ['', '### ### **THE ROUTE READ: OBJECTS %d ; AT %d ; AT ANOTHER LINE %d ; NOT FOUND %d ; LINES CITED WITH NO NAME %d ; NEW NAMES %d, STANDING %d ; CONTROLS %d OF %d AS WANTED.**'
          % (tot, n['AT'], n['OTHER'], n['NOT'], n['LINE'], len(hits), len(stand), cok, len(ctl))]
    t = NL.join(L) + NL
    print(t)
    if cok != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if argv == ['write']:
        with open(BANK, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(t)
        print('WRITTEN data/b872_route_read.txt', len(L), 'lines')


if __name__ == '__main__':
    main(sys.argv[1:])
