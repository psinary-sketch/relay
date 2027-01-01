# -*- coding: utf-8 -*-
"""tools/b873_route_read.py -- (R483)(3)(h): THE ROUTE READ OF b873, EACH OBJECT OF [T](0) CHECKED AT ITS FILE AND LINE.

Carried from tools/b872_route_read.py (data/b873_carry_route_read.txt) and set at b873 step zero: its commit v0.66's 244b880b and its list of
objects [T](0) of (R483) as the texts give it (data/b873_texts.txt :2, the ferry's :61), no object of b872's left. For each object it reads the file at that
commit in SIDE-explicit-formula (git show, read only) and finds each line at which the name is declared (def, theorem, lemma, structure,
abbrev, class, instance, inductive or a field `name :` of a structure, the namespace's prefix dropped). It prints AT where a declaration
stands at the line cited, AT ANOTHER LINE with both numbers where it stands elsewhere, and NOT FOUND where none stands; (3)(h) "where an
object stands at another line or reads otherwise, the seat prints both and goes by the file". NO LINE'S TEXT IS PRINTED, so that no numeral
of Schema/ZQ/OffZero/Box.lean or of any file of that folder is printed ((R483)(15)). Its planted controls: a name planted at a line not its
own read AT ANOTHER LINE, a name absent read NOT FOUND, and a known declaration read AT. A line [T](0) cites for a READ of a field (its name
written "~name") is read for the name as a word on that line alone: READ AT THE LINE, or NOT READ THERE with the lines of the file where it is.
Beside the objects, the search of (3)(h): the names of the new declarations of the groups read absent at that commit by git grep -w, their
count printed, the folder Schema/Drops read absent, and the files of the tree that hold a finite sum over a set (the form of the count).

  python -X utf8 -u tools/b873_route_read.py dry      prints the reading, writes nothing
  python -X utf8 -u tools/b873_route_read.py write    writes data/b873_route_read.txt (new)
"""
import os
import re
import subprocess
import sys

T = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(T)
BANK = os.path.join(ROOT, 'data', 'b873_route_read.txt')
EF = 'D:/SIDE-explicit-formula'
AT = '244b880b'
S = 'SIDEExplicitFormula/'
NL = '\n'
# ### [T](0) of (R483) as the texts give it (data/b873_texts.txt :2), file by file; a path opening "=" is the repository's own (Zeta23's);
# ### a name opening "~" is a field READ at the line cited, not declared there; a name None is a line cited with no name (the end of a proof)
OBJECTS = (
    ('=Zeta23/Defs.lean', (('paperFT', 60), ('gammaOf', 121), ('reflect', 124), ('ZeroConfig', 136), ('one_le_mult', 141), ('strip', 142),
                           ('reflect_mem', 143), ('mult_reflect', 144), ('finite_window', 146), ('window', 153), ('N', 162))),
    ('RestBound.lean', (('HCount', 44), ('~finite_window', 194), ('~strip', 311))),
    ('Schema/Config.lean', (('WeilConfig', 24), ('ef', 28), ('count', 31), ('target_iff', 34), ('h2_sign_cfg', 41), ('online', 44),
                            ('zeroSide_cfg_eq', 47), ('online_imp_h2_sign_cfg', 52), (None, 74))),
    ('Schema/Converse.lean', (('dominant_summable_cfg', 28), ('~one_le_mult', 170), ('h2_sign_cfg_imp_online', 237), ('h2_sign_cfg_iff_online', 260))),
    ('Schema/Detector.lean', (('detectorBase', 40), ('base_nonzero_at_width', 44), ('not_h2_sign_cfg_of_offline', 120))),
    ('H2Sign.lean', (('classK', 24),)),
    ('=Zeta23/ExplicitFormula.lean', (('weilTest', 68), ('paperFT_weilTest', 205), ('weilTest_contDiff', 254), ('weilTest_hasCompactSupport', 261))),
    ('PowerWindow.lean', (('classK_of_real_even', 52), ('off_finite_above', 331), ('~finite_window', 336), ('~strip', 339), ('plateau_dominant', 385))),
    ('PowerLimit.lean', (('~reflect_mem', 234), ('~strip', 813), ('weighted_summable', 934))),
    ('Product.lean', (('~reflect_mem', 39), ('~mult_reflect', 49))),
    ('=Zeta23/WeilEF/VerticalLine.lean', (('differentiable_paperFT', 513),)),
    ('DecayBound.lean', (('paperFT_decay', 63),)),
    ('SaltCheckSimplicity.lean', (('toyCfg', 84), ('toy_online', 92))),
    ('Schema/DetectorDrops.lean', (('classK_zero', 44), ('WeilConfigNoEF', 52), ('drop_ef_witness', 68), ('WeilConfigNoTarget', 89),
                                   ('toWeilConfig', 96), ('drop_target_iff_holds', 106), ('classK_noK2', 113), ('classK_noK3', 118),
                                   ('drop_K2_holds', 139), ('drop_K3_holds', 148), ('classK_noK4', 159), ('drop_K4_witness', 173))),
    ('Schema/Instances.lean', (('zetaWeilConfig', 25),)),
    ('Schema/ZQ/Zeros.lean', (('zqZeroConfig', 319),)))
# ### (3)(h) "THE SEAT SEARCHES THE TREE BEFORE IT WRITES A DEFINITION": the new names of the groups as drafted (groups (a) and (b)) and the
# ### names the ruling proposes for (c) and (d), each to read absent at AT
NEW_NAMES = ('cfgCount', 'hcount_iff_cfgCount', 'WeilConfigNoOneLe', 'toNoOneLe', 'toNoOneLe_carrier', 'toNoOneLe_mult', 'toNoOneLe_rhs',
             'reflect_real', 'cfgCount_zero', 'pairCarrier', 'mem_pairCarrier', 'pairCarrier_finite', 'quarter_mem', 'noOneLeWitness',
             'noOneLeWitness_not_one_le_mult', 'drop_one_le_mult_witness', 'classK_noK1', 'classK_sub_noK1', 'WeilConfigAllTests', 'efAll',
             'drop_K1_holds_allTests', 'allTests_classK_iff_online', 'WeilConfigNoWindow')
DROPS = 'SIDEExplicitFormula/Schema/Drops'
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
    if name.startswith('~'):
        wd = re.compile(r'(?<![\w.])(?:[\w]+\.)*' + re.escape(name[1:]) + r'(?![\w\'])')
        hit = [i for i, l in enumerate(src, 1) if wd.search(l)]
        if line in hit:
            return 'READ AT THE LINE'
        return 'NOT READ THERE: the name stands as a word at %s' % (', '.join(':%d' % x for x in hit[:12]) or 'no line')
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
            ('a field read at its line read READ AT THE LINE', word(src + ['  exact Z.carrier x'], '~carrier', 7) == 'READ AT THE LINE'),
            ('a field planted at a line that does not read it read NOT READ THERE', word(src, '~carrier', 2).startswith('NOT READ THERE')),
            ('the tree search finds a name that stands (psiA, a positive control)', grep_count('psiA') > 0)]


def main(argv):
    if argv not in (['dry'], ['write']):
        sys.exit(__doc__)
    ctl = controls()
    L = ['b873 -- THE ROUTE READ OF (R483)(3)(h): EACH OBJECT OF [T](0) AT ITS FILE AND LINE IN SIDE-explicit-formula AT %s (v0.66, main`s head), by tools/b873_route_read.py' % AT, '',
         '### git show, read only; no line`s text printed (no numeral of Schema/ZQ/OffZero/ and none of the toy point printed, (R483)(15)); the file governs where the line differs.',
         '### The seat`s reads before it writes ((3)(h)), made in the session before this bank by the Read tool and the search tool at the kernel`s clone, at',
         '### main`s head: Schema/DetectorDrops.lean whole; Schema/Config.lean whole; Zeta23/Defs.lean at :118 to :177; RestBound.lean at :44, and the fields',
         '### of the zero configuration across the tree, by the search tool; Schema/Converse.lean whole; SaltCheckSimplicity.lean at :82 to :93, no numeral',
         '### of its point printed; Zeta23/ExplicitFormula.lean at :64 to :73 and :200 to :265; H2Sign.lean at :24, by the search tool.',
         '### THE SEARCH OF THE TREE (3)(h) for a count over a carrier and a multiplicity, a structure that lacks a field of the zero configuration and a',
         '### test class with evenness removed: the new names below, each read by git grep -w; the folder Schema/Drops; and the files that hold a finite',
         '### sum over a set, the form of the count.', '',
         '## THE CONTROLS']
    L += ['  %s: %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    L += ['', '## THE OBJECTS: name | file | cited line | reading']
    n = {'AT': 0, 'OTHER': 0, 'NOT': 0, 'LINE': 0, 'READ': 0, 'NOTREAD': 0}
    for f, objs in OBJECTS:
        src = show(f)
        for name, line in objs:
            w = word(src, name, line)
            k = ('AT' if w == 'AT' else 'OTHER' if w.startswith('AT ANOTHER') else 'LINE' if w.startswith('A LINE') else
                 'READ' if w == 'READ AT THE LINE' else 'NOTREAD' if w.startswith('NOT READ THERE') else 'NOT')
            n[k] += 1
            L.append('  %s | %s | :%d | %s' % (name or '(a line)', path(f), line, w))
    tot = sum(n.values())
    hits = [(nm, grep_count(nm)) for nm in NEW_NAMES]
    stand = [(nm, c) for nm, c in hits if c]
    tr = subprocess.run(['git', '-C', EF, 'ls-tree', '-d', '--name-only', AT, DROPS], capture_output=True, text=True, encoding='utf-8')
    drops = 'STANDS' if tr.stdout.strip() else 'ABSENT'
    fs = subprocess.run(['git', '-C', EF, 'grep', '-l', '∑ᶠ', AT, '--', 'SIDEExplicitFormula', 'Zeta23'], capture_output=True, text=True,
                        encoding='utf-8', errors='replace')
    fsum = sorted(l.split(':', 1)[1] for l in fs.stdout.split(NL) if l.strip())
    L += ['', '## THE SEARCH OF THE TREE AT %s FOR THE NEW NAMES OF THE GROUPS (git grep -w over SIDEExplicitFormula/)' % AT,
          '  names searched %d ; names standing %d%s' % (len(hits), len(stand), (': ' + ', '.join('%s (%d)' % x for x in stand)) if stand else ''),
          '  the folder %s at %s: %s' % (DROPS, AT, drops),
          '  the files that hold a finite sum over a set (git grep -l of the finite sum`s sign over SIDEExplicitFormula/ and Zeta23/): %d: %s' % (
              len(fsum), ', '.join(fsum) or 'none')]
    cok = sum(1 for _w, o in ctl if o)
    L += ['', '### ### **THE ROUTE READ: OBJECTS %d ; AT %d ; AT ANOTHER LINE %d ; NOT FOUND %d ; FIELDS READ AT THE LINE %d ; NOT READ THERE %d ; LINES CITED WITH NO NAME %d ; '
          'NEW NAMES %d, STANDING %d ; Schema/Drops %s ; CONTROLS %d OF %d AS WANTED.**'
          % (tot, n['AT'], n['OTHER'], n['NOT'], n['READ'], n['NOTREAD'], n['LINE'], len(hits), len(stand), drops, cok, len(ctl))]
    t = NL.join(L) + NL
    print(t)
    if cok != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if argv == ['write']:
        with open(BANK, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(t)
        print('WRITTEN data/b873_route_read.txt', len(L), 'lines')


if __name__ == '__main__':
    main(sys.argv[1:])
