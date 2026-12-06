# -*- coding: utf-8 -*-
"""tools/b783_cells.py -- b783, (R393)(7), (8a) AND (9): THE PAPERS' CELLS EACH ROW CHANGES, THE SEVEN FACT ITEMS READ AT THE TAG, AND THE FILES
(9) READ HELD UNCHANGED TO THE TAGS. Written by the Write tool and committed before any run of it. Read only, save the bank.

  python -X utf8 -I -u tools/b783_cells.py controls                         the planted controls
  python -X utf8 -I -u tools/b783_cells.py read <ef_tag_rev> <sk_rev> <lv_rev> <ef_run> [--bank]
                                                                           --bank writes data/b783_cells.txt (exclusive create)

(7) THE CELLS: for each part of (4) that names a paper's cell, the paper by its title and file (the gated repository's root at its HEAD, each
read at the papers repository's HEAD as tools/b783_printnames.py reads it, Invariance Barriers from the gated copy), the part's disposition
from data/b783_second_cut.txt, the anchor phrases of the clause searched in the paper, and the lines each finds: the place of the cell the next
act that writes the paper changes ((7): "the cells are changed by the next act that writes those papers, not by this one"). A paper whose
anchors find no line is printed NOT FOUND for the seat's hand read. The cells (6)(a) changes are counted from data/b783_print_names.json.
(8a) THE FACT ITEMS: each statement [L1] to [L7] names, read at SIDE-explicit-formula's tag commit (its file by a unique ending, the line of
its declaration, the file's diff from v0.47 over .lean), and its print in the tag's prints run where the run printed it. The items are lines
of OPEN_TRAILS at each paper's next edition ((8a)); this act writes no ledger line beyond (10)'s (the ferry :5), so each is carried, read.
(9) THE FILES HELD: each kernel's .lean files changed between the commit (9)'s bank read (data/b783_pole_values.txt's head) and the commit
named here, against the files that bank lists.
Nothing of a kernel's lines or a paper's lines is banked: names, files, line numbers and commits alone.
"""
import io
import os
import re
import subprocess
import sys
import time

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b783_printnames as PN   # noqa: E402  (papers, git, kdir: committed at relay 3af9e4f4)
import b770_controls as B      # noqa: E402  (full_names, unchanged)
import b783_controls as C      # noqa: E402  (the run's artifact folder: _art, _f)

NL = '\n'
EF, SK, LV = PN.EF, PN.SK, PN.LV
BANK = os.path.join(D, 'b783_cells.txt')
V047 = 'f1bb361f'

# ### (7): the part, the paper's file at the gated root, the anchors of the clause, the change the clause gives (its words, cut short)
CELLS = [
    ('(4)(a) row 12', 'THE_RESIDUE_OF_RH_v2_4.md', [r'NontrivialZeroExistsInStrip', r'zero strictly inside the strip', r'zero inside the strip'], '(4)(a): says the premise is compiled in SIDE-explicit-formula'),
    ('(4)(a) row 12', 'PATHS_TO_THE_CRITICAL_LINE_v1_4.md', [r'NontrivialZeroExistsInStrip', r'nontrivial zero exists in the strip', r'a zero in the strip'], '(4)(a): says the premise is compiled in SIDE-explicit-formula'),
    ('(4)(b) row 13', 'THE_RESIDUE_OF_RH_v2_4.md', [r'inequalityToPositivity', r'residue_irreducible'], '(4)(b): cites the restated form, resting on row 12, the three finite-range premises, the decomposition and Li`s criterion'),
    ('(4)(c) row 8', 'THE_RESIDUE_OF_RH_v2_4.md', [r'written reading', r'neither clause alone'], '(4)(c): says "compiled" of the reading'),
    ('(4)(c) row 8', 'PATHS_TO_THE_CRITICAL_LINE_v1_4.md', [r'written reading', r'neither clause alone'], '(4)(c): says "compiled" of the reading'),
    ('(4)(d) row 14', 'THE_UNCONDITIONAL_SURROUND_v1_3.md', [r'completedRiemannZeta₀', r'SIDEBridge\.', r'not compiled at the tag'], '(4)(d): cites SIDEBridgeAtZeta; its sentence that the form is not compiled at the tag leaves'),
    ('(4)(e) row 10', 'Seven_Mechanism_Classes_v5_0.md', [r'all_pairs_excluded', r'kappa_product_formula', r'kappa_distributive'], '(4)(e): names both beside all_pairs_excluded, the Status cell reading the silence derived for rationals and integers, the pairs statement taking it by definition'),
    ('(4)(e) row 10', 'A_Place_to_Stand_v7_1.md', [r'all_pairs_excluded', r'kappa_product_formula', r'kappa_distributive'], '(4)(e): as above'),
    ('(4)(e) row 10', 'Spectral_Inertness_v3_1.md', [r'all_pairs_excluded', r'kappa_product_formula', r'kappa_distributive', r'product_formula_kappa_zero', r'adelic_norm_cpow_eq_one', r'\bP4b\b'], '(7): row 10, beside the complex exponent of the product formula'),
    ('(4)(f) row 11', 'Exhaustive_Enumeration_v3_1.md', [r'^## .*Method', r'Euclid', r'regular solid', r'Platonic'], '(4)(f): one sentence in The Method and one Correspondence row; arithmetic, no polyhedron constructed'),
    ('(4)(g) Theorem A', 'THE_RESIDUE_OF_RH_v2_4.md', [r'Appendix A', r'VerifiedZerosTo', r'finite-range', r'finite range'], '(4)(g) not begun: the written proof stands, the cell does not change'),
    ('(4)(g) Theorem A', 'BALANCE_AND_POSITIVITY_v1_0_1.md', [r'finite-range', r'finite range', r'VerifiedZerosTo', r'Theorem A'], '(4)(g) not begun: the cell does not change'),
    ('(4)(h) the barrier', 'INVARIANCE_BARRIERS_v2_2.md', [r'written argument of three lines', r'derivability_barrier', r'^## Correspondence'], '(4)(h): the theorem takes a Correspondence row, "a written argument of three lines" re-cut'),
    ('(4)(k) fano', 'THE_TWO_THREE_SUBSTRATE_AND_THE_TRIVIUM_v1_1.md', [r'0f6ce5b', r'FanoTwoDarkness\.'], '(4)(k): cites the tag v0.1.0, its Status cells take the profile'),
]
# ### (8a): the item, the paper, the names with their files as the clause gives them (at v0.47)
FACTS = [
    ('[L1]', 'the criterion paper', [('dedekind_instance', 'Schema/Dedekind.lean', 50)]),
    ('[L2]', 'the criterion paper', [('not_trivialSummandPremise', 'Schema/FamilyPremises.lean', 85)]),
    ('[L3]', 'the criterion paper', [('product_sum_not_forced', 'SaltCheckProduct.lean', 58)]),
    ('[L4]', 'the criterion paper', [('wide_detector', None, None), ('not_h2_sign_cfg_of_offline', 'Schema/Detector.lean', 120),
                                     ('online_imp_h2_sign_cfg', 'Schema/Config.lean', 52)]),
    ('[L5]', 'The Residue of the Riemann Hypothesis', [('forall_rh_upto_iff_rh', 'PlattRung.lean', 36), ('rh_upto_platt', 'PlattRung.lean', 56)]),
    ('[L6]', 'Balance and Positivity', [('liCoeff_two_pos', 'KeiperGammaBound.lean', 438), ('liCoeff_two_keiper', 'KeiperTwo.lean', 68),
                                        ('liCoeff_one_lt_tenth', 'SaltCheckKeiperSign.lean', 54), ('liCoeff_one_pos_iff', 'KeiperSign.lean', 30),
                                        ('taylorCoeff_nonneg_iff_rh', 'PageConverses.lean', 45)]),
    ('[L7]', 'Paths to the Critical Line', [('rh_iff_nb', 'NymanBeurling.lean', 89)]),
]


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def anchor_lines(text, pats, cap=12):
    out = []
    for p in pats:
        rx = re.compile(p, re.M)
        hits = [i + 1 for i, l in enumerate(text.split(NL)) if rx.search(l)]
        out.append((p, len(hits), hits[:cap]))
    return out


def tree(repo, rev):
    return [p for p in (PN.git(repo, 'ls-tree', '-r', '--name-only', rev) or '').split(NL) if p]


def by_ending(files, path):
    if path in files:
        return [path]
    return [p for p in files if p.endswith('/' + path)]


DECL_LINE = r"^\s*(?:@\[[^\]]*\]\s*)*(?:(?:private|protected|noncomputable|nonrec|partial|unsafe)\s+)*" + B.DECL_KW + r"\s+(?:\S*\.)?%s(?![\w'.!?])"


def decl_at(repo, rev, path, last):
    t = PN.git(repo, 'show', '%s:%s' % (rev, path)) or ''
    rx = re.compile(DECL_LINE % re.escape(last))
    return [i + 1 for i, l in enumerate(t.split(NL)) if rx.search(l)]


def disp_of(sc, key):
    """the part's disposition in data/b783_second_cut.txt: the capitals after the first colon of its line, to its first full stop."""
    m = re.search(r'^  %s [^:]*: ([A-Z][A-Z ,=0-9]+?)[.:]' % re.escape(key), sc, re.M)
    return m.group(1).strip() if m else 'NOT IN THE BANK'


def prints_of(axioms_text, full):
    """the print line's axioms for full in the run's axioms file, or None."""
    ls = axioms_text.split(NL)
    for i, l in enumerate(ls):
        if l.startswith("'%s' depends on axioms:" % full):
            s, j = l.split(' depends on axioms:', 1)[1].strip(), i + 1
            while ']' not in s and j < len(ls):    # ### Lean wraps a long list onto the lines after
                s, j = s + ' ' + ls[j].strip(), j + 1
            return ' '.join(s.split())
        if l.startswith("'%s' does not depend on any axioms" % full):
            return '[] (none)'
    return None


def read(efr, skr, lvr, run, bank=False):
    revs = {EF: efr, SK: skr, LV: lvr}
    for k in revs:
        full = (PN.git(PN.kdir(k), 'rev-parse', '--verify', revs[k] + '^{commit}') or '').strip()
        if not full:
            sys.exit('### %s %s not read -- NOTHING WRITTEN' % (k, revs[k]))
        revs[k] = full
    P = dict((f, (repo, path, where)) for f, repo, path, where, same in PN.papers())
    out = ['b783 -- (R393)(7), (8a) AND (9): THE PAPERS` CELLS EACH ROW CHANGES, THE SEVEN FACT ITEMS READ AT THE TAG, THE FILES (9) READ HELD (%s)' % utc()[:10], '',
           '### written by tools/b783_cells.py read --bank, committed before its run. Papers at the gated repository`s HEAD %s, read at the papers` HEAD %s' % (
               (PN.git(PN.K.GATED_DIR, 'rev-parse', 'HEAD') or '')[:8], (PN.git(PN.K.PP, 'rev-parse', 'HEAD') or '')[:8]),
           '### (Invariance Barriers from the gated copy). Kernels: %s. The prints: SIDE-explicit-formula run %s. No line of a paper or a kernel is banked.' % (
               ' ; '.join('%s %s' % (k, revs[k][:8]) for k in revs), run), '']
    sc = io.open(os.path.join(D, 'b783_second_cut.txt'), encoding='utf-8').read()
    out.append('## (7) THE CELLS: part | paper | read at | the part`s disposition (data/b783_second_cut.txt) | each anchor: its yield and its lines | the change, the clause`s')
    nf = 0
    for part, f, pats, change in CELLS:
        disp = disp_of(sc, part.split()[0])
        if f not in P:
            out.append('  %s | %s | NOT INSIDE THE GATED REPOSITORY | %s | - | %s' % (part, f, disp, change))
            nf += 1
            continue
        repo, path, where = P[f]
        text = PN.git(repo, 'show', 'HEAD:' + path) or ''
        al = anchor_lines(text, pats)
        found = any(n for _p, n, _h in al)
        nf += 0 if found else 1
        out.append('  %s | %s | %s | %s | %s | %s%s' % (part, f, where, disp, ' ; '.join('"%s" %d %s' % (p, n, h) for p, n, h in al), change,
                                                         '' if found else ' | NOT FOUND, FOR THE HAND READ'))
    out.append('  (6)(a): the Status cells reading that the axioms are not in the print, each a name printed at the tag of (5): data/b783_print_names.txt, the')
    out.append('    paper and line of each; they change at the papers act ((6)(a)), each to the profile its print gives.')
    out.append('  CELLS ROWS %d ; NOT FOUND %d' % (len(CELLS), nf))
    out.append('')
    # ### (8a)
    efrepo = PN.kdir(EF)
    files = tree(efrepo, revs[EF])
    ax = C._f(C._art('EF', run), 'axioms.txt').replace('\r', '')    # ### _f returns the file's text ('' where it stands not)
    if not ax:
        out.append('### the run`s axioms file NOT READ: no print below is a reading')
    out.append('## (8a) THE FACT ITEMS: item | paper | name | full name | file | the clause`s line | the declaration`s line at %s | the file`s .lean diff from v0.47 | the print at run %s' % (revs[EF][:8], run))
    nitems, nread = 0, 0
    for item, paper, names in FACTS:
        for last, path, line in names:
            nitems += 1
            cands = by_ending(files, path) if path else []
            if path is None:
                hits = B.decl_hits(efrepo, revs[EF], [last], ['*.lean'], lambda p: p[:-5].replace('/', '.')).get(last, set())
                cands = sorted(B._MPATH[(efrepo, mo)] for mo in hits if (efrepo, mo) in B._MPATH)
            if len(cands) != 1:
                out.append('  %s | %s | %s | - | %s | :%s | FILE %s | - | -' % (item, paper, last, path, line, 'NOT FOUND' if not cands else 'NOT ONE: %s' % cands))
                continue
            fp = cands[0]
            fulls = sorted(x for x in B.full_names(efrepo, revs[EF], fp, last))
            dl = decl_at(efrepo, revs[EF], fp, last)
            diff = (PN.git(efrepo, 'diff', '--numstat', V047, revs[EF], '--', fp) or '').strip()
            pr = prints_of(ax, fulls[0]) if len(fulls) == 1 else None
            ok = len(fulls) == 1 and (line is None or line in dl)
            nread += 1 if ok else 0
            out.append('  %s | %s | %s | %s | %s | :%s | %s | %s | %s%s' % (
                item, paper, last, ' ; '.join(fulls) or 'NO FULL NAME', fp, line, ', '.join(':%d' % x for x in dl) or 'NONE',
                diff or 'NONE', pr or ('NOT A TARGET OF THE RUN' if ax else 'THE AXIOMS FILE NOT READ'), '' if ok else ' | NOT AT THE CLAUSE`S LINE, FOR THE HAND READ'))
    out.append('  FACT NAMES %d ; READ AT THE CLAUSE`S LINE (or found where the clause gives none) %d ; each item carried to its paper`s next edition as one line of OPEN_TRAILS ((8a))' % (nitems, nread))
    out.append('')
    # ### (9)
    pv = io.open(os.path.join(D, 'b783_pole_values.txt'), encoding='utf-8').read()
    out.append('## (9) THE FILES HELD: kernel | the commit (9) read | the commit here | the .lean files changed between them | of them, files (9)`s bank names')
    for k, key in ((EF, EF), (SK, SK), (LV, LV)):
        m = re.search(r'%s (?:at )?([0-9a-f]{7,40})' % re.escape(key), pv)
        if not m:
            out.append('  %s | NOT READ IN THE BANK`S TEXT | %s | - | -' % (k, revs[k][:8]))
            continue
        base = m.group(1)
        ch = [p for p in (PN.git(PN.kdir(k), 'diff', '--name-only', base, revs[k], '--', '*.lean') or '').split(NL) if p]
        named = [p for p in ch if p in pv]
        out.append('  %s | %s | %s | %s | %s' % (k, base[:8], revs[k][:8], ch or 'NONE', named or 'NONE'))
    txt = NL.join(out) + NL
    print(txt)
    if bank:
        with io.open(BANK, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(txt)
        print('written data/b783_cells.txt (%d lines)' % txt.count(NL))


def controls():
    ok = []

    def case(what, f):
        try:
            v = bool(f())
        except Exception as e:    # noqa: BLE001
            v = False
            what += ' (raised %s)' % type(e).__name__
        ok.append(v)
        print('  CONTROL %-80s %s' % (what, 'AS WANTED' if v else 'NOT AS WANTED'))
    case('anchor lines: two hits of a phrase, one of another', lambda: anchor_lines('a X\nb\nc X Y\n', [r'X', r'Y']) == [('X', 2, [1, 3]), ('Y', 1, [3])])
    case('prints_of: a depends line and a none line', lambda: prints_of("'A.b' depends on axioms: [propext]\n'C' does not depend on any axioms\n", 'A.b') == '[propext]'
         and prints_of("'C' does not depend on any axioms\n", 'C') == '[] (none)' and prints_of("'A.bc' depends on axioms: [x]\n", 'A.b') is None)
    case('prints_of: a list wrapped onto the next line, joined', lambda: prints_of(
        "'A.b' depends on axioms: [propext,\n  Classical.choice,\n  Quot.sound]\n'C' does not depend on any axioms\n", 'A.b') == '[propext, Classical.choice, Quot.sound]')
    case('disp_of: a disposition holding "N = 1", a plain one, a part not in the bank', lambda: disp_of(
        '  (4)(c) ROW 8, X-y: COMPILED, BOTH PARTS, AT N = 1. The file\n  (4)(a) ROW 12, X: COMPILED. The\n', '(4)(c)') == 'COMPILED, BOTH PARTS, AT N = 1'
        and disp_of('  (4)(a) ROW 12, X: COMPILED. The\n', '(4)(a)') == 'COMPILED' and disp_of('  (4)(a) ROW 12, X: COMPILED.\n', '(4)(b)') == 'NOT IN THE BANK')
    case('LIVE: every part of CELLS finds its disposition in data/b783_second_cut.txt', lambda: all(
        disp_of(io.open(os.path.join(D, 'b783_second_cut.txt'), encoding='utf-8').read(), p.split()[0]) != 'NOT IN THE BANK' for p, _f, _a, _c in CELLS))
    case('LIVE: the prints run 47598596941`s axioms read, barrier_at_zeta printed in it', lambda: prints_of(
        C._f(C._art('EF', '47598596941'), 'axioms.txt').replace('\r', ''), 'SIDEExplicitFormula.Schema.Barrier.barrier_at_zeta') is not None)
    case('by_ending: a unique ending, not a part-word', lambda: by_ending(['X/Schema/Dedekind.lean', 'X/Schema/NotDedekind.lean'], 'Schema/Dedekind.lean') == ['X/Schema/Dedekind.lean'])
    case('LIVE: dedekind_instance declared in SIDE-explicit-formula at v0.47 at :50', lambda: 50 in decl_at(
        PN.kdir(EF), V047, [p for p in tree(PN.kdir(EF), V047) if p.endswith('/Schema/Dedekind.lean')][0], 'dedekind_instance'))
    case('LIVE: a planted name dedekind_instance_783 declared nowhere in that file', lambda: decl_at(
        PN.kdir(EF), V047, [p for p in tree(PN.kdir(EF), V047) if p.endswith('/Schema/Dedekind.lean')][0], 'dedekind_instance_783') == [])
    print('CONTROLS %d ; AS WANTED %d' % (len(ok), sum(ok)))
    return all(ok)


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['controls']:
        sys.exit(0 if controls() else 1)
    if a[:1] == ['read'] and len(a) >= 5:
        read(a[1], a[2], a[3], a[4], bank='--bank' in a)
        sys.exit(0)
    sys.exit(__doc__)
