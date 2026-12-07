# -*- coding: utf-8 -*-
"""tools/b785_cells.py -- b785, (R395)(6), (6)(a) AND (7): THE PAPERS' CELLS EACH PART CHANGES, AND EACH DECLARATION'S NAME, FILE AND LINE AT
THE TAG OF (5) WITH ITS PRINT. Carried from tools/b783_cells.py (its anchor reader and its prints reader, the same forms). Written by the Write
tool and committed before any run of it. Read only, save the bank.

  python -X utf8 -I -u tools/b785_cells.py controls                                         the planted controls
  python -X utf8 -I -u tools/b785_cells.py read <ef_rev> <sk_rev> <lv_rev> <ef_run> <sk_run> <lv_run> [--bank]
                                                                                           --bank writes data/b785_cells.txt (exclusive create)

(7) THE CELLS: for each part of (4) that compiles, the paper by its title's file inside the gated repository at its HEAD (each read at the
papers repository's HEAD as tools/b783_printnames.py reads it, Invariance Barriers from the gated copy), the part's disposition read from
data/b785_dispatch_rows.json (the read row of the dispatch that built it), the clause's anchor phrases searched in the paper, and the lines
each finds: the place of the cell the next act that writes the paper changes ((7): "No cell is changed at this act"). A paper whose anchors
find no line is printed NOT FOUND for the seat's hand read.
THE DECLARATIONS: each statement the part names, its full name, file and declaration line at the rev given (the tag's commit), and its print in
that kernel's prints run. (6)(a): b784's seven names, each with its paper and cell as b784's closing (11) gives them, and its print at the tag.
Nothing of a kernel's lines or a paper's lines is banked: names, files, line numbers, commits and prints alone.
"""
import io
import json
import os
import re
import sys
import time

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b783_printnames as PN   # noqa: E402  (papers, git, kdir: committed at relay 3af9e4f4)
import b770_controls as B      # noqa: E402  (full_names, DECL_KW: unchanged)
import b785_controls as C      # noqa: E402  (the run's artifact folder: _art, _f)

NL = '\n'
EF, SK, LV = PN.EF, PN.SK, PN.LV
KEY = {EF: 'EF', SK: 'SK', LV: 'LV'}
BANK = os.path.join(D, 'b785_cells.txt')
ROWS = os.path.join(D, 'b785_dispatch_rows.json')

# ### the part, the dispatch whose read row gives its disposition (multconv: the last read row of that item)
PARTS = {'(4)(a)': ('theoremA', 5), '(4)(b)': ('barrier', 6), '(4)(c)': ('drops', 10), '(4)(d)': ('fixedpoint', 9),
         '(4)(e)': ('field23', 12), '(4)(f)(i)': ('field23', 12), '(4)(f)(ii)': ('multconv', None)}

# ### (7): the part, the paper's file at the gated root, the anchors, the change the clause gives (its words, cut short)
CELLS = [
    ('(4)(a)', 'THE_RESIDUE_OF_RH_v2_5.md', [r'Appendix A', r'finite range', r'finite-range', r'VerifiedZerosTo'], '(4)(a): the papers` finite-range rows cite Theorem A; its cells named here'),
    ('(4)(a)', 'BALANCE_AND_POSITIVITY_v1_0_2.md', [r'finite-range', r'finite range', r'Theorem A'], '(4)(a): as above'),
    ('(4)(a)', 'PATHS_TO_THE_CRITICAL_LINE_v1_5.md', [r'finite-range', r'finite range', r'Theorem A'], '(4)(a): as above'),
    ('(4)(b)', 'INVARIANCE_BARRIERS_v2_3.md', [r'\bB4\b', r'barrier_at_zeta', r'derivability_barrier', r'weaker'], '(4)(b): the row B4 names barrier_at_zeta_T at its tag, its grade DERIVES for five properties with T3 in the paper`s form, the note on the weaker list leaves the row; the shape at zeta stated with Gammaℝ as its own alternative'),
    ('(4)(c)', 'ONE_PAGE_PROOF_v3_2.md', [r'^## .*Correspondence', r'online_imp_h2_sign_cfg', r'not_h2_sign_cfg_of_offline', r'h2_sign_cfg_iff_online'], '(4)(c): the rows WITNESS COMPILED (ef, K4) named for the criterion paper`s Correspondence'),
    ('(4)(d)', 'Third_Identity_Element_v4_1.md', [r'\bT2\b', r'balance_theorem', r'no Lean statement'], '(4)(d): the row T2 of the table of statements with no Lean statement, a Correspondence row at the following edition'),
    ('(4)(e)', 'THE_EPSTEIN_CONTROL_OBJECT_v1_2.md', [r'^## .*5', r'prime side', r'one sign', r'cQ_least_negative', r'quadratic character'], '(4)(e): the sentence of (4)(e), "At the control`s field the zeta function`s prime side has one sign ..."'),
    ('(4)(e)', 'INVARIANCE_BARRIERS_v2_3.md', [r'^## .*5', r'prime side', r'one sign', r'Dedekind'], '(4)(e): as above'),
    ('(4)(f)(i)', 'INVARIANCE_BARRIERS_v2_3.md', [r'multiplicative', r'logarithmic derivative', r'zq_coeff_not_multiplicative'], '(4)(f): (i), (iii), (iv) compiled; cells of §5'),
    ('(4)(f)(i)', 'THE_EPSTEIN_CONTROL_OBJECT_v1_2.md', [r'multiplicative', r'logarithmic derivative', r'zq_coeff_not_multiplicative'], '(4)(f): as above'),
    ('(4)(f)(ii)', 'INVARIANCE_BARRIERS_v2_3.md', [r'converse', r'multiplicative'], '(4)(f)(ii): the written converse of §5 named for a row in its place'),
]

# ### the declarations: part, kernel, file, the names
DECLS = [
    ('(4)(a)', LV, 'SIDELvConservation/TheoremA.lean', ['TheoremAStatement', 'theoremA']),
    ('(4)(b)', EF, 'SIDEExplicitFormula/Schema/Barrier.lean', ['GammaShape', 'ToolsT', 'gammaShape_zeta', 'gammaShape_control', 'barrier_at_zeta_T']),
    ('(4)(c)', EF, 'SIDEExplicitFormula/Schema/DetectorDrops.lean', ['drop_ef_witness', 'drop_target_iff_holds', 'drop_K2_holds', 'drop_K3_holds', 'drop_K4_witness']),
    ('(4)(d)', SK, 'Kernel/FixedPoint.lean', ['fixed_point_div', 'balance_real', 'balance_theorem_of_real']),
    ('(4)(e)', EF, 'SIDEExplicitFormula/Schema/Field23.lean', ['chi23', 'chi23_ne_one', 'chi23_isPrimitive', 'field23Config', 'field23_instance', 'field23_coeff_nonneg', 'field23_beside_control']),
    ('(4)(f)(i)', EF, 'SIDEExplicitFormula/Schema/ZQ/MultLogDeriv.lean', ['lc', 'lc_coprime', 'lc_eq_zero_of_not_isPrimePow', 'cQ_eq_lc', 'rQ_half_not_multiplicative_of_lc', 'lc_one_eq_zero_of_not_isPrimePow']),
    ('(4)(f)(ii)', EF, 'SIDEExplicitFormula/Schema/ZQ/MultLogDeriv.lean', ['mul_of_lc_coprime', 'mul_of_lc_eq_zero', 'lc_eq_zero_iff_mul']),
]

# ### (6)(a): b784's seven names (data/b784_closing.txt :436-:442), each with its paper, its line there and its kernel
SEVEN = [
    ('SIDELvConservation.RegisterPentagon.XRealization', LV, 'The Residue of the Riemann Hypothesis', 228),
    ('SIDELvConservation.RegisterPentagon.xRealization_to_zeroActingPairing', LV, 'The Residue of the Riemann Hypothesis', 228),
    ('Enumera.F2_gap_free', SK, 'The Third Identity Element of Arithmetic', 188),
    ('Enumera.F3_stormer_2', SK, 'The Third Identity Element of Arithmetic', 189),
    ('Enumera.F3_stormer_3', SK, 'The Third Identity Element of Arithmetic', 189),
    ('Enumera.F4_norm', SK, 'The Third Identity Element of Arithmetic', 194),
    ('SIDELvConservation.RegisterPentagon.ZeroActingPairing', LV, 'Paths to the Critical Line', 274),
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


DECL_LINE = r"^\s*(?:@\[[^\]]*\]\s*)*(?:(?:private|protected|noncomputable|nonrec|partial|unsafe)\s+)*" + B.DECL_KW + r"\s+(?:\S*\.)?%s(?![\w'.!?])"


def decl_lines(text, last):
    rx = re.compile(DECL_LINE % re.escape(last))
    return [i + 1 for i, l in enumerate(text.split(NL)) if rx.search(l)]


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


def disposition(rows, item, n):
    """the read row's verdict for dispatch n (or, n None, the last read row of item), as 'VERDICT (dispatch n, run r)', or 'NOT READ'."""
    reads = [r for r in rows if r.get('kind') == 'read' and (r.get('n') == n if n is not None else r.get('item') == item)]
    if not reads:
        return 'NOT READ'
    r = reads[-1]
    v = r.get('verdict') or '-'
    if v != 'KERNEL':
        # ### b785 dispatch 13: the item's own run did not build (held, not started, cancelled); a prints run that built the same
        # commit whole and read KERNEL gives the disposition, the item's own read named beside it
        shas = set(d.get('sha') for d in rows if d.get('kind') == 'dispatch' and d.get('item') == item and d.get('n') == r.get('n'))
        pr = [p for p in rows if p.get('kind') == 'read' and str(p.get('item', '')).startswith('prints') and p.get('verdict') == 'KERNEL'
              and p.get('built_ref') in shas]
        if pr:
            p = pr[-1]
            return 'COMPILED AT THE PRINTS RUN (dispatch %s, run %s, sorry %s ; its own dispatch %s %s)' % (
                p.get('n'), p.get('run'), p.get('sorry_warnings'), r.get('n'), v)
    return '%s (dispatch %s, run %s, sorry %s)' % ('COMPILED' if v == 'KERNEL' else v, r.get('n'), r.get('run'), r.get('sorry_warnings'))


def read(efr, skr, lvr, efrun, skrun, lvrun, bank=False):
    revs = {EF: efr, SK: skr, LV: lvr}
    runs = {EF: efrun, SK: skrun, LV: lvrun}
    for k in revs:
        full = (PN.git(PN.kdir(k), 'rev-parse', '--verify', revs[k] + '^{commit}') or '').strip()
        if not full:
            sys.exit('### %s %s not read -- NOTHING WRITTEN' % (k, revs[k]))
        revs[k] = full
    ax = dict((k, C._f(C._art(KEY[k], runs[k]), 'axioms.txt').replace('\r', '')) for k in runs)
    rows = json.load(io.open(ROWS, encoding='utf-8'))
    P = dict((f, (repo, path, where)) for f, repo, path, where, same in PN.papers())
    out = ['b785 -- (R395)(6), (6)(a) AND (7): THE PAPERS` CELLS EACH PART CHANGES, EACH DECLARATION AT THE TAG WITH ITS PRINT, AND b784`S SEVEN NAMES (%s)' % utc()[:10], '',
           '### written by tools/b785_cells.py read --bank, committed before its run. Papers at the gated repository`s HEAD %s, read at the papers` HEAD %s' % (
               (PN.git(PN.K.GATED_DIR, 'rev-parse', 'HEAD') or '')[:8], (PN.git(PN.K.PP, 'rev-parse', 'HEAD') or '')[:8]),
           '### (Invariance Barriers from the gated copy). Kernels: %s. The prints: %s. No line of a paper or a kernel is banked. No cell is changed at this act.' % (
               ' ; '.join('%s %s' % (k, revs[k][:8]) for k in revs), ' ; '.join('%s run %s%s' % (k, runs[k], '' if ax[k] else ' (AXIOMS FILE NOT READ)') for k in runs)), '']
    out.append('## (7) THE CELLS: part | paper | read at | the part`s disposition (data/b785_dispatch_rows.json) | each anchor: its yield and its lines | the change, the clause`s')
    nf = 0
    for part, f, pats, change in CELLS:
        disp = disposition(rows, *PARTS[part])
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
    out.append('  CELLS ROWS %d ; NOT FOUND %d' % (len(CELLS), nf))
    out.append('')
    out.append('## THE DECLARATIONS AT THE TAG: part | kernel | full name | file | the declaration`s line at the rev | the print at the kernel`s prints run')
    nd, nl, npr = 0, 0, 0
    for part, k, fp, names in DECLS:
        text = PN.git(PN.kdir(k), 'show', '%s:%s' % (revs[k], fp)) or ''
        for last in names:
            nd += 1
            fulls = sorted(x for x in B.full_names(PN.kdir(k), revs[k], fp, last)) if text else []
            dl = decl_lines(text, last)
            pr = prints_of(ax[k], fulls[0]) if len(fulls) == 1 else None
            nl += 1 if len(dl) == 1 else 0
            npr += 1 if pr else 0
            out.append('  %s | %s | %s | %s | %s | %s' % (part, k, ' ; '.join(fulls) or ('%s (FULL NAME NOT READ)' % last), fp,
                                                       ', '.join(':%d' % x for x in dl) or 'NOT FOUND', pr or ('NOT PRINTED' if ax[k] else 'THE AXIOMS FILE NOT READ')))
    out.append('  DECLARATIONS %d ; AT ONE LINE %d ; PRINTED %d' % (nd, nl, npr))
    out.append('')
    out.append('## (6)(a) b784`S SEVEN NAMES, PRINTED AGAIN AT THE TAG: full name | kernel | paper | its line there (b784`s closing (11)) | the print at the kernel`s prints run')
    ns = 0
    for full, k, paper, line in SEVEN:
        pr = prints_of(ax[k], full)
        ns += 1 if pr else 0
        out.append('  %s | %s | %s | :%d | %s' % (full, k, paper, line, pr or ('NOT PRINTED' if ax[k] else 'THE AXIOMS FILE NOT READ')))
    out.append('  SEVEN NAMES %d ; PRINTED %d ; each taken by hand at its paper`s next edition, no paper touched ((6)(a))' % (len(SEVEN), ns))
    txt = NL.join(out) + NL
    print(txt)
    if bank:
        with io.open(BANK, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(txt)
        print('written data/b785_cells.txt (%d lines)' % txt.count(NL))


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
        "'A.b' depends on axioms: [propext,\n  Classical.choice,\n  Quot.sound]\n", 'A.b') == '[propext, Classical.choice, Quot.sound]')
    case('decl_lines: a theorem found, a part-word not', lambda: decl_lines('theorem lc_coprime (a)\ntheorem lc_coprime_x\ndef lc (a)\n', 'lc_coprime') == [1]
         and decl_lines('theorem lc_coprime (a)\ndef lc (a)\n', 'lc') == [2])
    case('disposition: a read row KERNEL by its number, the last of an item, an absent one', lambda: disposition(
        [{'kind': 'read', 'n': 5, 'run': 1, 'verdict': 'KERNEL', 'sorry_warnings': 0}, {'kind': 'read', 'n': 7, 'item': 'm', 'run': 2, 'verdict': 'BREAKS'},
         {'kind': 'read', 'n': 8, 'item': 'm', 'run': 3, 'verdict': 'KERNEL', 'sorry_warnings': 0}], 'x', 5).startswith('COMPILED (dispatch 5')
        and disposition([{'kind': 'read', 'n': 7, 'item': 'm', 'run': 2, 'verdict': 'BREAKS'}, {'kind': 'read', 'n': 8, 'item': 'm', 'run': 3, 'verdict': 'KERNEL'}], 'm', None).startswith('COMPILED (dispatch 8')
        and disposition([], 'm', None) == 'NOT READ')
    hr = [{'kind': 'dispatch', 'n': 13, 'item': 'm', 'sha': 's1'}, {'kind': 'read', 'n': 13, 'item': 'm', 'run': 4, 'verdict': 'HELD IN QUEUE'},
          {'kind': 'read', 'n': 17, 'item': 'printsEF', 'run': 5, 'verdict': 'KERNEL', 'built_ref': 's1', 'sorry_warnings': 0}]
    case('disposition: a held run taken from a prints run KERNEL at its commit, and not from one at another commit', lambda: disposition(
        hr, 'm', None).startswith('COMPILED AT THE PRINTS RUN (dispatch 17') and disposition(
        [dict(x, built_ref='s2') if x.get('n') == 17 else x for x in hr], 'm', None).startswith('HELD IN QUEUE'))
    case('LIVE: the dispatch rows give (4)(a) COMPILED at dispatch 5', lambda: disposition(json.load(io.open(ROWS, encoding='utf-8')), 'theoremA', 5).startswith('COMPILED (dispatch 5'))
    case('LIVE: every part of CELLS and DECLS stands in PARTS', lambda: all(p in PARTS for p, _f, _a, _c in CELLS) and all(p in PARTS for p, _k, _f, _n in DECLS))
    case('LIVE: theoremA declared in TheoremA.lean at 385d1fbc, a planted theoremA_785 not', lambda: (
        lambda t: len(decl_lines(t, 'theoremA')) == 1 and decl_lines(t, 'theoremA_785') == [])(
        PN.git(PN.kdir(LV), 'show', '385d1fbc:SIDELvConservation/TheoremA.lean') or ''))
    case('LIVE: every paper of CELLS stands inside the gated repository', lambda: all(f in dict((x[0], 1) for x in PN.papers()) for _p, f, _a, _c in CELLS))
    print('CONTROLS %d ; AS WANTED %d' % (len(ok), sum(ok)))
    return all(ok)


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['controls']:
        sys.exit(0 if controls() else 1)
    if a[:1] == ['read'] and len(a) >= 7:
        read(a[1], a[2], a[3], a[4], a[5], a[6], bank='--bank' in a)
        sys.exit(0)
    sys.exit(__doc__)
