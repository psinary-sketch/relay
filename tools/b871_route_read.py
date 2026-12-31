# -*- coding: utf-8 -*-
"""tools/b871_route_read.py -- (R481)(3)(h): THE ROUTE READ OF b871, EACH OBJECT OF [T](0) CHECKED AT ITS FILE AND LINE.

For each object [T](0) names with its file and line, the tool reads the file at v0.64's commit 80f6d356 in SIDE-explicit-formula (git show,
read only) and finds each line at which the name is declared (def, theorem, lemma, structure, abbrev, class, instance, inductive or a field
`name :` of a structure, the namespace's prefix dropped). It prints AT where a declaration stands at the line cited, AT ANOTHER LINE with
both numbers where it stands elsewhere, and NOT FOUND where none stands; [T](0)(3)(h) "where an object stands at another line or reads
otherwise, the seat prints both and goes by the file". NO LINE'S TEXT IS PRINTED, so that no numeral of Schema/ZQ/OffZero/Box.lean or of
any file of that folder is printed ((R481)(15)). Its planted controls: a name planted at a line not its own read AT ANOTHER LINE, a name
absent read NOT FOUND, and a known declaration read AT.

  python -X utf8 -u tools/b871_route_read.py dry      prints the reading, writes nothing
  python -X utf8 -u tools/b871_route_read.py write    writes data/b871_route_read.txt (new)
"""
import os
import re
import subprocess
import sys

T = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(T)
BANK = os.path.join(ROOT, 'data', 'b871_route_read.txt')
EF = 'D:/SIDE-explicit-formula'
AT = '80f6d356'
S = 'SIDEExplicitFormula/'
NL = '\n'
# ### [T](0) as the ferry gives it (data/b871_ferry.txt :61), file by file; a line [T](0) cites with no name is read by its line alone
OBJECTS = (
    ('Schema/Config.lean', (('WeilConfig', 24), ('zeroSide_cfg', 37), ('h2_sign_cfg', 41))),
    ('=Zeta23/Defs.lean', (('ZeroConfig', 136),)),
    ('RestBound.lean', (('HCount', 44),)),
    ('Schema/Converse.lean', (('h2_sign_cfg_iff_target', 265),)),
    ('Product.lean', (('reflect_reflect', 31), ('reflect_mem_iff', 36), ('onMult', 44), ('sumZ_N', 77), ('sumZ_count', 94), ('zeroSide_summable', 104),
                      ('sum_ef', 111), ('sum_target_iff', 130), ('sum', 142), ('sum_carrier', 150), ('sum_mult', 152), ('sum_rhs', 154), ('sum_target', 156),
                      ('ProductLemma', 160), ('productLemma_holds', 169))),
    ('Doubling.lean', (('sum_self_carrier', 26), ('sum_self_mult', 30), ('doubling_iff', 38))),
    ('Schema/ZQ/Family.lean', (('control', 55), ('famR', 58), ('FamConfig', 82), ('ofWide', 93), ('famWindow', 104), ('famN', 107), ('famHCount', 110),
                               ('famZeroSide', 123), ('famArch', 131), ('FamExplicitFormula', 135), ('famArch_control', 192))),
    ('Schema/ZQ/Criterion/Halves.lean', (('fam_detector', 28), ('fam_online_nonneg', 41), ('fam_config_criterion', 65))),
    ('Schema/ZQ/EF/FamZeroSum.lean', (('famZero_sum_summable', 94),)),
    ('H2Sign.lean', (('classK', 24),)),
    ('B321Identity.lean', (('poleTerm', 29),)),
    ('Schema/EpsteinZQ.lean', (('primeTermQ', 112),)),
    ('AdmissibleWeights.lean', (('primeTermQ_combo', 31),)),
    ('Schema/ZQ/MultLogDeriv.lean', (('lc', 36), ('cQ_eq_lc', 195))),
    ('Schema/Field23.lean', (('chi23', 44), ('field23Config', 67), ('field23_rhs', 71), ('field23_instance', 77), ('field23Coeff', 94),
                             ('field23_coeff_nonneg', 97), ('field23_beside_control', 111))),
    ('Schema/Instances.lean', (('zetaWeilConfig', 25), ('chiWeilConfig', 51))),
    ('GRHWeil.lean', (('GRH_chi', 53),)),
    ('Schema/Field23/FamSide.lean', (('c23', 183), ('c23_cast', 186), ('c23_nonneg', 193), ('prime_sum_23', 207), ('field23_rhs_fam', 233),
                                     ('field23_minus_control', 242), ('field23_one_sign_fam', 249))),
    ('Schema/Field23/ClassChar.lean', (('psiA', 40), ('bound213', 49), ('famR213_of', 59), (None, 71), (None, 82), (None, 93), (None, 104), (None, 115),
                                       ('psiA_one', 128), ('psiA_values', 159), ('lc_psiA_two', 167), ('lc_psiA_three', 173), ('lc_psiA_four', 179),
                                       ('lc_psiA_six', 185), ('lc_psiA_eight', 191), ('lc_psiA_values', 198), ('lc_psiA_both_signs', 203),
                                       ('psiA_mul_where_control_not', 221), ('control_lc_two_sequences', 229), ('psiA_beside_field_and_control', 246))),
    ('Schema/ZQ/EF/FamStatement.lean', (('familyStatement_holds', 43), ('formTwoOneThree', 47))),
    ('Schema/Field23/Psi/Completed.lean', (('psiLam', 43),)),
    ('Schema/Field23/Psi/Edge.lean', (('SignedEdge', 45), ('psi_exists_edge_nat', 125))),
    ('Schema/Field23/Psi/Config.lean', (('psiConfig', 133), ('psiConfig_spec', 144), ('psiConfig_mem_iff', 150))),
    ('Schema/Field23/Psi/Count.lean', (('psi_exists_count', 379),)),
    ('Schema/Field23/Psi/Formula.lean', (('psi_explicitFormula', 60),)),
    ('Schema/Field23/Psi/Criterion.lean', (('psi_famZeroSide_edge', 36), ('psi_criterion', 42), ('field23_psi_sides', 56))),
    ('Schema/ZQ/Criterion/Control.lean', (('fam_control_offline', 35), ('fam_criterion_control', 47))),
    ('Schema/ZQ/EF/FamCoeffControl.lean', (('famC_control', 21), ('famC_control_fun', 38))),
    ('Window/ArithNeg.lean', (('controlFailureExists', 31),)),
    ('Window/CQLeast.lean', (('cQ_least_negative', 30),)),
    ('Schema/ZQ/Mechanism/CoeffSign.lean', ((None, 178), (None, 182), (None, 186), (None, 190), ('cQ_two', 227), ('cQ_three', 233), ('cQ_four', 240),
                                            ('cQ_six', 247), ('cQ_eight', 253), ('cQ_twelve', 259), ('cQ_sixteen', 266), ('cQ_twenty_four', 272),
                                            ('cQ_forty_eight', 281))),
    ('Schema/ZQ/Zeros.lean', (('zqZeroConfig', 319),)),
    ('Schema/ZQ/OffZero/SP4.lean', (('zq_offline_zero', 32),)),
    ('Schema/ZQ/OffZero/Carrier.lean', (('carrier_of_box', 21),)),
    ('Schema/ZQ/OffZero/Located.lean', (('zq_offline_zero_located', 25),)),
    ('Schema/ZQ/OffZero/Box.lean', (('x0', 21), ('x1', 22), ('y0', 23), ('y1', 24))),
    ('Schema/ZQ/FamZeros.lean', (('famZeroConfig', 307),)),
    ('Schema/Barrier.lean', (('zetaWide', 84),)),
    ('Schema/PartAlone.lean', (('fourConfig', 52),)),
    ('Schema/Wide/Converse.lean', (('c2Config', 359), ('c2bConfig', 381))),
    ('Schema/Wide/PositiveControl.lean', (('pcConfig', 51),)),
    ('Schema/ZQ/EF/FamHeights.lean', (('famSum_mult_windows', 55),)))
KW = r'(?:def|theorem|lemma|structure|abbrev|class|instance|inductive|axiom|opaque)'


def path(f):
    return f[1:] if f.startswith('=') else S + f


def show(f):
    r = subprocess.run(['git', '-C', EF, 'show', '%s:%s' % (AT, path(f))], capture_output=True, text=True, encoding='utf-8', errors='replace')
    return r.stdout.replace('\r', '').split(NL) if r.returncode == 0 else None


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
            ('a field of a structure read AT', word(src, 'carrier', 6) == 'AT')]


def main(argv):
    if argv not in (['dry'], ['write']):
        sys.exit(__doc__)
    ctl = controls()
    L = ['b871 -- THE ROUTE READ OF (R481)(3)(h): EACH OBJECT OF [T](0) AT ITS FILE AND LINE IN SIDE-explicit-formula AT %s (v0.64), by tools/b871_route_read.py' % AT, '',
         '### git show, read only; no line`s text printed (no numeral of Schema/ZQ/OffZero/ printed, (R481)(15)); the file governs where the line differs.',
         '### The seat`s reads before it writes, made in the session before this bank, by the Read tool and by git grep at the kernel`s clone: Product.lean whole;',
         '### Schema/Config.lean; Schema/ZQ/Family.lean :1 to :200; Schema/ZQ/Criterion/Halves.lean whole; Schema/Field23/Psi/Criterion.lean whole; the',
         '### statements of FamZeroSum, Psi/Config, Count, Edge, Formula, FamSide, Field23, Control, Instances, GRHWeil, MultLogDeriv, Zeta23/Defs and RestBound',
         '### by git grep. Doubling.lean, AdmissibleWeights.lean :31, CoeffSign.lean and Located, Carrier and Box are read here at their lines alone.',
         '### THE SEARCH OF THE TREE for a reading of a configuration of the schema as the family`s and for a sum of two of the family`s: the names of the',
         '### new declarations of groups (a) and (b) read absent by git grep -w at main 8228e207 (data/b871_new_files.txt); the navigator`s list of the',
         '### configurations the tree declares is read below; none of them is a reading or a sum, by their names and files as [T](0) gives them.', '',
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
    cok = sum(1 for _w, o in ctl if o)
    L += ['', '### ### **THE ROUTE READ: OBJECTS %d ; AT %d ; AT ANOTHER LINE %d ; NOT FOUND %d ; LINES CITED WITH NO NAME %d ; CONTROLS %d OF %d AS WANTED.**'
          % (tot, n['AT'], n['OTHER'], n['NOT'], n['LINE'], cok, len(ctl))]
    t = NL.join(L) + NL
    print(t)
    if cok != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if argv == ['write']:
        with open(BANK, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(t)
        print('WRITTEN data/b871_route_read.txt', len(L), 'lines')


if __name__ == '__main__':
    main(sys.argv[1:])
