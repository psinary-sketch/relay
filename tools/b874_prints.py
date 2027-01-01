# -*- coding: utf-8 -*-
"""b874_prints.py -- SET AT b874 STEP ZERO ((R484)(2)(ix), (4)(e), (5)(b), (15), [T](5)(vii)), in b832's form: THE CONTROL THAT
REFUSES AN EDIT OF A FILE STANDING AT A TAG, ITS ALLOWANCE FOR THIS ACT the print list (print_targets.txt) and the list of imports
(SIDEExplicitFormula.lean) where a line of it is needed, and no other file; the new Lean files of the list of (3)(g) (the worklist's
NEW_LEAN_FILES) added; the workflow file equal to main's (244b880b); its base v0.66 at 244b880b, b873's four files standing there and a
difference of any caught ((R484)(2)(ja), set again before its first run; the earlier words below name v0.65 as b873 left them). (2)(ix): "The prints tool's planted
control and its count line on Schema/ZQ/Family.lean are set back so that any difference of that file from v0.65 is caught, its 227 lines
standing as the tag has them": Family.lean is no longer admitted at any line, its count line reads 227 at the base and at the tip and the
file the same at both, and its planted controls read a change at one line, a line added and the five lines b873 set each caught. `differ`
at the commit to be tagged prints the list of (5)(b) before the run; a file beyond the allowance: no run and no tag. b873's allowance (the
five lines of Family.lean) is replaced by this setting.

b874_prints.py -- (R484)(4)(i), (2)(eh), (14) (b832's head below kept as it carried it: (R442)(5), (2)(eb), (4), (14)): THE CONTROL THAT REFUSES AN EDIT OF A FILE STANDING AT A TAG, STANDING WHOLE, ITS
ALLOWANCE THE PRINT LIST AND THE LIST OF IMPORTS ((2) of (R439) as (R440)(2)(eb) carries it: "THE CONTROL THAT REFUSES AN EDIT OF A FILE STANDING AT A TAG stands whole: the print
list and the list of imports are its allowance"; (14): "No file of the kernel that stands at v0.62 is edited beyond its print list and its list
of imports, and the workflow file is not edited"), AND THE PRINTS BEFORE THE LEDGER LINE ((5)(ii)): (i) THE FILES THAT DIFFER BETWEEN v0.62 AND
THE HEAD OF THE BRANCH OF THE BUILD, (ii) THE NAMES DECLARED AT v0.62 IN THE FAMILY'S FILES AND THE CRITERION'S AND AT THE HEAD, (iii) THE SIX
STATEMENTS b808 named, EACH WHOLE AT BOTH.

CARRIED AT b874 from tools/b832_prints.py as b832 left it ((R484)(2)(eh); scratch mk_pr832.py): the list of (R484)(4)(i) before the run
from source, the commit to be tagged the head of the branch of the build 4a5ce557, the allowance the print list, the list of imports and the
workflow file as main holds it; b832's six files of Psi/ (the worklist's NEW_LEAN_FILES, kept at b874) the named new files; nothing differing
beyond it: the run is sent; else no run is sent, no tag is cut and the closing says so ((4)(i)). b832's text follows.
CARRIED AT b832 from tools/b830_prints.py as b830 left it ((R442)(2) keeping (R440)(2)(eb): the last act's tools are this act's, under
this act's name; scratch mk_pr831.py), the act set to b832 and b830's four files of Psi/ (NEW_LEAN_FILES_B830) admitted where each one's
blob at the tip is its blob at 8ba2ccd0, the head b830 left, as b829's four are at dc7a3fed; the act's named new files six. b830's text follows.
Carried from tools/b829_prints.py as b829 left it ((R440)(2)(eb): b829's tools are this act's, under this act's name; scratch
mk_pr830.py), itself b825's carried, the base v0.62 at ec8ac850 ((R440)(5)(ii)) and the act set to b830. b829's four files of Psi/ (the
worklist's NEW_LEAN_FILES_B829) are added against v0.62 and admitted only where each one's blob at the tip is its blob at dc7a3fed, the
head b829 left ((R440)(5)(ii): "any of b829's four files differs from its state at dc7a3fed"); any of them differing refuses. THE ALLOWANCE: a file standing at v0.62
modified only where it is print_targets.txt or SIDEExplicitFormula.lean, or where it is the workflow file and its blob at the head is the
kernel's main's; a file added only where it is one of the new files of tools/b830_worklist.py NEW_LEAN_FILES, or one of b829's four at its dc7a3fed blob (all in
SIDEExplicitFormula/Schema/Field23/Psi/, (3)(e)); no file removed; Schema/Field23.lean and b825's three files of Schema/Field23/ not
edited ((3)(e)). Any other file differing, a name of v0.62 absent, or one of the six statements not the same: by (5)(ii) the closing says
so and the branch is named as not to be continued until the navigator has read the difference. NO TAG IS CUT AT THIS ACT ((5)(iv)). Set
in the commit that plants the kernel route ((2)(eb)), before any run. Read only in the kernel (git show, git diff). The kernel's main
at the act's start is v0.62's commit itself, so the workflow file at the base is main's.

  python -X utf8 -u tools/b874_prints.py differ dry <tip>     prints (i) to (iii), writes nothing
  python -X utf8 -u tools/b874_prints.py differ write <tip>   writes data/b874_files_differ.txt (whole, by a scratch name moved over it)
"""
import fnmatch
import os
import re
import subprocess
import sys

T = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(T)
D = os.path.join(ROOT, 'data')
sys.path.insert(0, T)
import b874_worklist as K   # noqa: E402

ACT = 'b874'
EF = 'D:/SIDE-explicit-formula'
BASE, BASE_TAG = '244b880b', 'v0.66'   # ### (R484)(5)(b): the files differing between v0.66 and the commit to be tagged (set at b874 step zero before its first run)
B872 = ('SIDEExplicitFormula/Schema/Field23/Plane.lean', 'SIDEExplicitFormula/Schema/Field23/PrimeTermAlone.lean',
        'SIDEExplicitFormula/Schema/ZQ/OffZero/RightOfLine.lean', 'SIDEExplicitFormula/Schema/Field23/ThreeWeightsHigh.lean')   # ### (R484)(2)(ja): b873's four files stand at v0.66, a difference of any caught
Z = 'SIDEExplicitFormula/Schema/ZQ/'
FILES = [p for k, p, _part, _beside in K.NEW_LEAN_FILES if k == EF]   # ### b874: the new files of the list of (R484)(3)(g), the worklist's NEW_LEAN_FILES
C = 'SIDEExplicitFormula/Schema/Field23/Psi/'
ALLOWED_MODIFIED = ('print_targets.txt', 'SIDEExplicitFormula.lean')   # ### SET AT b874 step zero ((R484)(2)(iu), (4)(f), (15)): the print list, the list of imports
FAM = Z + 'Family.lean'   # ### (R484)(2)(ix): no longer admitted at any line; any difference from v0.65 caught, its 227 lines as the tag has them
FAM_LINES = 227
FAM_FIVE = {17: '`FamilyStatement` quantifies over every positive definite binary form. THIS FILE PROVES ITS BODY AT THE CONTROL: `familyBody_control`',
            19: 'logarithmic derivative, zq_explicitFormula), each transported along `famR control = rQ`. SINCE THE TAG v0.60 THE STATEMENT IS A THEOREM,',
            20: '`familyStatement_holds` (Schema/ZQ/EF/FamStatement.lean :43), at every form. Nothing here locates a zero or proves RH or GRH.',
            150: "/-- **THE FAMILY'S STATEMENT** (W-ORD-ZQ-FAMILY), a definition: its body at every positive definite binary form. Stated here; proved in",
            151: 'this file at the control (`familyBody_control`) and at every form in Schema/ZQ/EF/FamStatement.lean :43 (`familyStatement_holds`). -/'}
CHAIN = (Z + 'Fam*.lean', Z + 'Family.lean', Z + 'EF/Fam*.lean', Z + 'Criterion/*.lean')   # ### the family's files and the criterion's (b813's Criterion/), read at the base and the tip under Schema/ZQ
SIX = (('familyBody_of_a_one_b_one', 'EF/FamMain.lean'), ('familyBody_of_a_one_b_zero', 'EF/FamMainB0.lean'),
       ('familyBody_of_represents_one', 'EF/FamMainAll.lean'), ('familyBody_of_shape', 'EF/FamMain.lean'),
       ('familyBody_control_two_one_one', 'EF/FamMainAll.lean'), ('famC_control', 'EF/FamCoeffControl.lean'))   # ### b808's six ((R418)(4)(e), [T](5)), read word for word at v0.62 and at the head ((R440)(14))
WF = '.github/workflows/build-module.yml'
EDITABLE = ALLOWED_MODIFIED   # ### b874: the print list and the list of imports; the workflow file where its blob is main's; Family.lean at no line
MAIN = '244b880b'   # ### the kernel's main at the act's start (b873's forward move to v0.66), whose workflow file the tip's must equal
OUT_DIFF = os.path.join(D, 'b874_files_differ.txt')
NL = '\n'


def git(*a):
    r = subprocess.run(['git', '-C', EF] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode:
        sys.exit('### git %s exit %d -- NOTHING WRITTEN' % (' '.join(a[:2]), r.returncode))
    return r.stdout.replace('\r', '')


def editable(p):
    """SET AT b874 ((R484)(4)(f), (15)): the print list and the list of imports."""
    return p in EDITABLE


def fam_five(base_lines, tip_lines, hunks):
    """(R484)(4)(h): Family.lean differs from v0.64 at the five lines of [T](7) alone, each as [T](7) gives it, its indentation the base
    line's, the line count 227 at both, and no opener or closer of a comment in the five but :150's opener and :151's closer. Pure.
    hunks: [(old_start, old_count, new_start, new_count)] from git diff -U0. Returns (ok, why)."""
    if len(base_lines) != FAM_LINES or len(tip_lines) != FAM_LINES:
        return False, 'the line count %d at the base and %d at the tip, not %d' % (len(base_lines), len(tip_lines), FAM_LINES)
    old, new = set(), set()
    for a, b, c, d in hunks:
        old.update(range(a, a + b))
        new.update(range(c, c + d))
    if old != set(FAM_FIVE) or new != set(FAM_FIVE):
        return False, 'the lines differing %s (removed) and %s (added), not %s' % (sorted(old), sorted(new), sorted(FAM_FIVE))
    for n, want in sorted(FAM_FIVE.items()):
        b, t = base_lines[n - 1], tip_lines[n - 1]
        ind = b[:len(b) - len(b.lstrip())]
        if t != ind + want:
            return False, 'the line :%d not as [T](7) gives it' % n
        opens, closes = t.count('/-'), t.count('-/')
        if (opens, closes) != ((1, 0) if n == 150 else (0, 1) if n == 151 else (0, 0)):
            return False, 'the line :%d carries %d opener(s) and %d closer(s) of a comment' % (n, opens, closes)
    return True, 'five lines removed and five added, at :17, :19, :20, :150 and :151 alone, each as [T](7) gives it'


def differ_rows(st, wf_main=True, fam_ok=False):
    """SET AT b874 in b832's form: st: [(status, path)]; returns (rows, refusals). Admitted: a new file of the list of (3)(g); the print
    list and the list of imports modified; the workflow file modified where its blob at the tip is main's (wf_main); Family.lean modified
    where fam_five reads it at the five lines alone (fam_ok). Any other file differing, added or removed refuses the run and the tag
    ((R484)(5)(b))."""
    rows, ref = [], []
    for s, p in st:
        if s == 'M':
            if p == WF:
                ok, w = wf_main, 'THE WORKFLOW FILE, ITS BLOB %s' % ('MAIN`S' if wf_main else 'NOT MAIN`S')
            elif p == FAM:
                ok, w = fam_ok, 'Family.lean, %s' % ('AT THE FIVE LINES OF [T](7) ALONE' if fam_ok else 'NOT AT THE FIVE LINES ALONE')
            else:
                ok = editable(p)
                w = ('STANDS AT %s, OF THE ALLOWANCE' % BASE_TAG) if ok else ('STANDS AT %s AND DIFFERS, BEYOND THE ALLOWANCE' % BASE_TAG)
            rows.append((s, p, w))
        elif s == 'A':
            ok = p in FILES
            rows.append((s, p, 'NEW, OF THE LIST OF (3)(g)' if ok else 'NEW, NOT OF THE LIST OF (3)(g)'))
        else:
            ok = False
            rows.append((s, p, 'STANDS AT %s, STATUS %s' % (BASE_TAG, s)))
        if not ok:
            ref.append(p)
    return rows, ref


DECL = re.compile(r'^\s*(?:@\[[^\]]*\]\s*)?(?:noncomputable\s+|private\s+|protected\s+)*(?:def|theorem|lemma|structure|abbrev|instance|class|inductive)\s+([^\s:({\[]+)')


def chain_files(rev):
    out = []
    for p in git('ls-tree', '-r', '--name-only', rev, Z).split(NL):
        if p and any(fnmatch.fnmatchcase(p, g) and '/' not in p[len(g.rsplit('/', 1)[0]) + 1:] for g in CHAIN):
            out.append(p)
    return sorted(out)


def decls(rev, files):
    out = {}
    for p in files:
        for i, l in enumerate(git('show', '%s:%s' % (rev, p)).split(NL), 1):
            m = DECL.match(l)
            if m:
                out.setdefault(m.group(1), []).append((p, i))
    return out


def cut_statement(src, name):
    """the statement of name in the lines src, from `theorem` to the first `:=`, pure (cut at ':=' whatever follows it, b804 defect (d))."""
    k = [i for i, l in enumerate(src) if re.match(r'^theorem %s\b' % re.escape(name), l)]
    if len(k) != 1:
        return None
    s = []
    for l in src[k[0]:]:
        s.append(l)
        if ':=' in l:
            break
    t = ' '.join(x.strip() for x in s)
    return t[:t.index(':=')].strip() if ':=' in t else t


def statements(rev):
    cache, out = {}, []
    for name, f in SIX:
        if f not in cache:
            r = subprocess.run(['git', '-C', EF, 'show', '%s:%s%s' % (rev, Z, f)], capture_output=True, text=True, encoding='utf-8', errors='replace')
            cache[f] = r.stdout.replace('\r', '').split(NL) if r.returncode == 0 else []
        out.append(cut_statement(cache[f], name))
    return out


def cmd_differ(mode, tip):
    tip = git('rev-parse', tip + '^{commit}').strip()   # ### mended forward at step zero: a tag's name peeled to its commit (its first dry at v0.59 printed the tag object b9c4b179)
    base = git('rev-parse', BASE + '^{commit}').strip()
    raw = git('diff', '--name-status', '--no-renames', base, tip)
    st = [tuple(l.split('\t', 1)) for l in raw.split(NL) if l.strip()]
    wf_tip = git('rev-parse', '%s:%s' % (tip, WF)).strip()
    wf_main_blob = git('rev-parse', '%s:%s' % (MAIN, WF)).strip()
    wf_base = git('rev-parse', '%s:%s' % (base, WF)).strip()
    wf_same = wf_tip == wf_main_blob
    fb = git('show', '%s:%s' % (base, FAM)).split(NL)
    ft = git('show', '%s:%s' % (tip, FAM)).split(NL)
    fb, ft = (fb[:-1] if fb and fb[-1] == '' else fb), (ft[:-1] if ft and ft[-1] == '' else ft)
    hk = [tuple(int(x) if x else 1 for x in m.groups()) for m in re.finditer(r'^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@', git('diff', '-U0', base, tip, '--', FAM), re.M)]
    hk = [(a, (b if b is not None else 1), c, (d if d is not None else 1)) for a, b, c, d in hk]
    fam_same = fb == ft and len(fb) == FAM_LINES
    fam_ok, fam_why = False, ('Family.lean the same at both, %d lines: AS THE TAG HAS IT' % len(fb)) if fam_same else 'Family.lean DIFFERS from %s: CAUGHT' % BASE_TAG
    rows, ref = differ_rows(st, wf_same, fam_ok)
    b829_st = [x for x in st if x[1] not in (FAM,)]   # ### b874: the rows as read but Family.lean, each plant read beside them
    import copy as _cp
    # ### mended at b874 step zero, after its first dry at 48e0b264 read this plant NOT AS WANTED: v0.65 holds b873's five lines, so a copy
    # ### set to them equalled the base and planted nothing; the plant now sets the five lines back to their text at v0.64 (80f6d356), the
    # ### edit b873 made read in reverse, so that a difference at each of them is caught
    f64 = git('show', '80f6d356:%s' % FAM).split(NL)
    f5 = _cp.copy(fb)
    for n in FAM_FIVE:
        f5[n - 1] = f64[n - 1]
    h5 = [(17, 1, 17, 1), (19, 2, 19, 2), (150, 2, 150, 2)]
    f6 = list(f5)
    f6[17] = f6[17] + ' planted'
    f7 = list(f5)
    f7[18] = f7[18].replace('SINCE THE TAG', 'BEFORE THE TAG')
    f8 = list(f5) + ['planted']
    ctl = [('Family.lean at v0.66 of 227 lines (the count line)', len(fb) == FAM_LINES),
           ('each of b873`s four files edited caught', all(bool(differ_rows(b829_st + [('M', p)])[1]) for p in B872)),
           ('each of b873`s four files standing at v0.66', all(git('ls-tree', '--name-only', base, p).strip() == p for p in B872)),
           ('Schema/DetectorDrops.lean edited caught', bool(differ_rows(b829_st + [('M', 'SIDEExplicitFormula/Schema/DetectorDrops.lean')])[1])),
           ('Schema/Converse.lean edited caught', bool(differ_rows(b829_st + [('M', 'SIDEExplicitFormula/Schema/Converse.lean')])[1])),
           ('a new file in Schema/Drops outside the list caught', bool(differ_rows(b829_st + [('A', 'SIDEExplicitFormula/Schema/Drops/Planted.lean')])[1])),
           ('Family.lean edited at b873`s five lines caught (the plant set back)', fb != f5 and bool(differ_rows([('M', FAM)], True, False)[1])),
           ('Family.lean edited at one line (:18) caught', fb != f6 and bool(differ_rows([('M', FAM)], True, False)[1])),
           ('Family.lean with a line added caught (the count 227)', len(f8) != FAM_LINES and bool(differ_rows([('M', FAM)], True, False)[1])),
           ('Family.lean edited beyond any allowance caught', bool(differ_rows(b829_st + [('M', FAM)], True, False)[1])),
           ('the print list edited admitted', not differ_rows([('M', 'print_targets.txt')])[1]),
           ('the list of imports edited admitted', not differ_rows([('M', 'SIDEExplicitFormula.lean')])[1]),
           ('a new file of the list admitted', bool(FILES) and not differ_rows([('A', FILES[0])])[1]),
           ('the workflow file at main`s blob admitted, at another caught', not differ_rows([('M', WF)], True)[1] and bool(differ_rows([('M', WF)], False)[1])),
           ('FamLattice.lean edited caught', bool(differ_rows(b829_st + [('M', Z + 'FamLattice.lean')])[1])),
           ('FamLatticeB0.lean edited caught', bool(differ_rows(b829_st + [('M', Z + 'FamLatticeB0.lean')])[1])),
           ('FamLatticeAll.lean edited caught', bool(differ_rows(b829_st + [('M', Z + 'FamLatticeAll.lean')])[1])),
           ('FamTheta.lean edited caught', bool(differ_rows(b829_st + [('M', Z + 'FamTheta.lean')])[1])),
           ('FamThetaB0.lean edited caught', bool(differ_rows(b829_st + [('M', Z + 'FamThetaB0.lean')])[1])),
           ('FamThetaAll.lean edited caught', bool(differ_rows(b829_st + [('M', Z + 'FamThetaAll.lean')])[1])),
           ('Theta.lean edited caught', bool(differ_rows(b829_st + [('M', Z + 'Theta.lean')])[1])),
           ('a file of the control (Schema/ZQ/Main.lean) edited caught', bool(differ_rows(b829_st + [('M', Z + 'Main.lean')])[1])),
           ('a vendored file of Zeta23 edited caught', bool(differ_rows(b829_st + [('M', 'Zeta23/Planted.lean')])[1])),
           ('a file under Chi edited caught', bool(differ_rows(b829_st + [('M', 'SIDEExplicitFormula/Chi/LiForward.lean')])[1])),
           ('a Fam file one folder down (Schema/ZQ/OffZero/FamPlanted.lean) caught', bool(differ_rows(b829_st + [('M', Z + 'OffZero/FamPlanted.lean')])[1])),
           ('a removed file caught', bool(differ_rows(b829_st + [('D', Z + 'FamCount.lean')])[1])),
           ('a new file outside the list caught', bool(differ_rows(b829_st + [('A', Z + 'Planted.lean')])[1])),
           ('a Fam file of the chain edited caught (EF/FamMain.lean)', bool(differ_rows(b829_st + [('M', Z + 'EF/FamMain.lean')])[1])),
           ('a file of Schema/Wide edited caught (HalfScale.lean)', bool(differ_rows(b829_st + [('M', 'SIDEExplicitFormula/Schema/Wide/HalfScale.lean')])[1])),
           ('Schema/Config.lean edited caught', bool(differ_rows(b829_st + [('M', 'SIDEExplicitFormula/Schema/Config.lean')])[1])),
           ('a second workflow file edited caught', bool(differ_rows([('M', WF), ('M', '.github/workflows/planted.yml')])[1])),
           ('a new workflow file caught', bool(differ_rows([('A', '.github/workflows/planted.yml')])[1])),
           ('the workflow file removed caught', bool(differ_rows([('D', WF)])[1])),
           ('README.md edited caught ((15): no README)', bool(differ_rows([('M', WF), ('M', 'README.md')])[1])),
           ('lakefile.toml edited caught', bool(differ_rows([('M', 'lakefile.toml')])[1])),
           ('lake-manifest.json edited caught', bool(differ_rows([('M', 'lake-manifest.json')])[1])),
           ('lean-toolchain edited caught', bool(differ_rows([('M', 'lean-toolchain')])[1])),
           ('the workflow at v0.66 read the same as main`s (main at v0.66`s commit)', wf_base == wf_main_blob),
           ('ClassChar.lean edited caught ((3)(e): b825`s files not edited)', bool(differ_rows(b829_st + [('M', 'SIDEExplicitFormula/Schema/Field23/ClassChar.lean')])[1])),
           ('Duplication.lean edited caught', bool(differ_rows(b829_st + [('M', 'SIDEExplicitFormula/Schema/Field23/Duplication.lean')])[1])),
           ('FamSide.lean edited caught', bool(differ_rows(b829_st + [('M', 'SIDEExplicitFormula/Schema/Field23/FamSide.lean')])[1])),
           ('a new file in Field23/ outside Psi/ caught', bool(differ_rows(b829_st + [('A', 'SIDEExplicitFormula/Schema/Field23/Planted.lean')])[1])),
           ('a file under Chi removed caught', bool(differ_rows(b829_st + [('D', 'SIDEExplicitFormula/Chi/ZeroConfig.lean')])[1])),
           ('Schema/Field23.lean edited caught ((3)(e): not edited)', bool(differ_rows(b829_st + [('M', 'SIDEExplicitFormula/Schema/Field23.lean')])[1])),
           ('Schema/Instances.lean edited caught', bool(differ_rows(b829_st + [('M', 'SIDEExplicitFormula/Schema/Instances.lean')])[1])),
           ('GRHWeil.lean edited caught', bool(differ_rows(b829_st + [('M', 'SIDEExplicitFormula/GRHWeil.lean')])[1])),
           ('a file of Criterion/ edited caught (Criterion.lean)', bool(differ_rows(b829_st + [('M', Z + 'Criterion/Criterion.lean')])[1])),
           ('a new file in Psi/ caught', bool(differ_rows(b829_st + [('A', C + 'Planted.lean')])[1])),
           ('the new files named by the list of (3)(g)', len(FILES) >= 2)]
    f0, f1 = chain_files(base), chain_files(tip)
    d0, d1 = decls(base, f0), decls(tip, f1)
    absent = sorted(n for n in d0 if n not in d1)
    new = sorted(n for n in d1 if n not in d0)
    s0, s1 = statements(base), statements(tip)
    same = [a is not None and a == b for a, b in zip(s0, s1)]
    ctl += [('a name of v0.66 planted absent caught', bool([n for n in list(d0) + ['planted_name_b874'] if n not in d1])),
            ('each of the six found at v0.66', all(a is not None for a in s0)),
            ('a statement planted altered caught', s0[0] is not None and (s0[0] + ' ') != s1[0])]
    cok = sum(1 for _w, o in ctl if o)
    num = git('diff', '--numstat', '--no-renames', base, tip)
    add = sum(int(x.split('\t')[0]) for x in num.split(NL) if x.strip() and x.split('\t')[0].isdigit())
    rem = sum(int(x.split('\t')[1]) for x in num.split(NL) if x.strip() and x.split('\t')[1].isdigit())
    L = ['b874 -- (R484)(5)(b), [T](6)(vii): THE FILES THAT DIFFER BETWEEN %s (%s) AND THE COMMIT TO BE TAGGED %s, WITH THE NAMES AND THE SIX STATEMENTS (tools/b874_prints.py)'
         % (BASE_TAG, base[:8], tip[:8]), '',
         '### git diff --name-status --no-renames %s %s in SIDE-explicit-formula, read only; the allowance of (4)(f), (4)(h), (5)(b) and (15): the new' % (base[:8], tip[:8]),
         '### Lean files of (3)(g); print_targets.txt; SIDEExplicitFormula.lean where a line was needed; the workflow file, equal to main`s; Schema/ZQ/Family.lean at no line.',
         '### Any other file differing, a name of %s absent, or one of the six statements not the same: NO RUN IS SENT AND NO TAG IS CUT ((R484)(5)(b)).' % BASE_TAG, '',
         '## THE CONTROLS, BEFORE THE ROWS']
    L += ['  %s: %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    L += ['', '## (i) THE FILES']
    for s, p, w in rows:
        L.append('  %s %s -- %s' % (s, p, w))
    L += ['  the workflow file`s blob: at %s %s ; at main %s %s ; at %s %s ; the tip`s the same as main`s: %s'
          % (BASE_TAG, wf_base[:8], MAIN, wf_main_blob[:8], tip[:8], wf_tip[:8], 'YES' if wf_same else 'NO'),
          '  lines added %d, removed %d (git diff --numstat %s %s)' % (add, rem, base[:8], tip[:8]),
          '  Family.lean (R484)(2)(ix): %s ; its lines %d at %s, %d at %s ; the hunks %s' % ('THE SAME AS AT THE TAG' if fam_same else 'DIFFERS: CAUGHT', len(fb), BASE_TAG, len(ft), tip[:8], hk),
          '    %s' % fam_why,
          '', '## (ii) THE NAMES: the family`s files at %s %d, at %s %d ; names declared at %s %d, at %s %d ; of %s absent at %s %d%s ; new at %s %d%s'
          % (BASE_TAG, len(f0), tip[:8], len(f1), BASE_TAG, len(d0), tip[:8], len(d1), BASE_TAG, tip[:8], len(absent),
             (' (%s)' % ', '.join(absent)) if absent else '', tip[:8], len(new), (' (%s)' % ', '.join(new)) if new else ''),
          '', '## (iii) THE SIX STATEMENTS b808 NAMED, EACH WHOLE AT BOTH']
    for (name, f), a, b, ok_ in zip(SIX, s0, s1, same):
        L += ['  %s (%s%s)' % (name, Z, f), '    at %s: %s' % (BASE_TAG, a), '    at %s: %s' % (tip[:8], b), '    THE SAME: %s' % ('YES' if ok_ else 'NO')]
    added = sorted(r[1] for r in rows if r[0] == 'A')
    ok = (not ref and not absent and all(same) and fam_same and cok == len(ctl) and wf_same and added == sorted(set(added))
          and ('M', 'print_targets.txt') in [(r[0], r[1]) for r in rows] and bool(added))   # ### a pass needs the new files and the print list, Family.lean as the tag has it: no vacuous pass
    L += ['', '## THE COUNT: files differing %d ; new %d ; of the allowance %d ; refusing the run %d%s ; names absent %d ; the six the same %d of 6 ; '
          'Family.lean as the tag has it %s ; CONTROLS %d OF %d AS WANTED' % (len(rows), len(added), sum(1 for r in rows if r[1] not in ref),
                                                                             len(ref), (' (%s)' % ', '.join(ref)) if ref else '', len(absent), sum(same),
                                                                             'YES' if fam_same else 'NO', cok, len(ctl)),
          '## THE VERDICT: %s' % ('NO FILE DIFFERS BEYOND THE ALLOWANCE: THE RUN OF (5)(c) MAY BE SENT AT %s ((R484)(5)(b))' % tip[:8] if ok else 'A FILE DIFFERS BEYOND THE ALLOWANCE, OR A NAME OR A STATEMENT, OR A CONTROL, OR THE MEND NOT MADE: NO RUN AND NO TAG ((R484)(5)(b))')]
    t = NL.join(L) + NL
    print(t)
    if cok != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if mode == 'write':
        tmp = OUT_DIFF + '.part'
        with open(tmp, 'w', encoding='utf-8', newline='') as f:
            f.write(t)
        os.replace(tmp, OUT_DIFF)
        print('WROTE data/b874_files_differ.txt', len(L), 'lines')


def main():
    a = sys.argv[1:]
    if a[:1] == ['differ'] and len(a) == 3 and a[1] in ('dry', 'write'):
        return cmd_differ(a[1], a[2])
    sys.exit(__doc__)


if __name__ == '__main__':
    main()
