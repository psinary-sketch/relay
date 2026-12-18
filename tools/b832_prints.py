# -*- coding: utf-8 -*-
"""b832_prints.py -- (R442)(4)(i), (2)(eh), (14) (b831's head below kept as it carried it: (R441)(5), (2)(eb), (4), (14)): THE CONTROL THAT REFUSES AN EDIT OF A FILE STANDING AT A TAG, STANDING WHOLE, ITS
ALLOWANCE THE PRINT LIST AND THE LIST OF IMPORTS ((2) of (R439) as (R440)(2)(eb) carries it: "THE CONTROL THAT REFUSES AN EDIT OF A FILE STANDING AT A TAG stands whole: the print
list and the list of imports are its allowance"; (14): "No file of the kernel that stands at v0.62 is edited beyond its print list and its list
of imports, and the workflow file is not edited"), AND THE PRINTS BEFORE THE LEDGER LINE ((5)(ii)): (i) THE FILES THAT DIFFER BETWEEN v0.62 AND
THE HEAD OF THE BRANCH OF THE BUILD, (ii) THE NAMES DECLARED AT v0.62 IN THE FAMILY'S FILES AND THE CRITERION'S AND AT THE HEAD, (iii) THE SIX
STATEMENTS b808 named, EACH WHOLE AT BOTH.

CARRIED AT b832 from tools/b831_prints.py as b831 left it ((R442)(2)(eh); scratch mk_pr832.py): the list of (R442)(4)(i) before the run
from source, the commit to be tagged the head of the branch of the build 4a5ce557, the allowance the print list, the list of imports and the
workflow file as main holds it; b831's six files of Psi/ (the worklist's NEW_LEAN_FILES, kept at b832) the named new files; nothing differing
beyond it: the run is sent; else no run is sent, no tag is cut and the closing says so ((4)(i)). b831's text follows.
CARRIED AT b831 from tools/b830_prints.py as b830 left it ((R441)(2) keeping (R440)(2)(eb): the last act's tools are this act's, under
this act's name; scratch mk_pr831.py), the act set to b831 and b830's four files of Psi/ (NEW_LEAN_FILES_B830) admitted where each one's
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

  python -X utf8 -u tools/b832_prints.py differ dry <tip>     prints (i) to (iii), writes nothing
  python -X utf8 -u tools/b832_prints.py differ write <tip>   writes data/b832_files_differ.txt (whole, by a scratch name moved over it)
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
import b832_worklist as K   # noqa: E402

ACT = 'b832'
EF = 'D:/SIDE-explicit-formula'
BASE, BASE_TAG = 'ec8ac850', 'v0.62'
Z = 'SIDEExplicitFormula/Schema/ZQ/'
FILES = [p for k, p, _part, _beside in K.NEW_LEAN_FILES if k == EF]
FILES_B829 = [p for k, p, _part, _beside in K.NEW_LEAN_FILES_B829 if k == EF]   # ### b829's four, admitted at their dc7a3fed blobs alone ((R440)(5)(ii))
B829_HEAD = 'dc7a3fed'   # ### the head b829 left on the branch of the build ((R440)(2), (5)(ii))
FILES_B830 = [p for k, p, _part, _beside in K.NEW_LEAN_FILES_B830 if k == EF]   # ### b830's four, admitted at their 8ba2ccd0 blobs alone (b831)
B830_HEAD = '8ba2ccd0'   # ### the head b830 left on the branch of the build (b831 step zero)
C = 'SIDEExplicitFormula/Schema/Field23/Psi/'   # ### (3)(e): the folder of the act's new files, beside b829's four and b825's three files of Schema/Field23/
ALLOWED_MODIFIED = ('print_targets.txt', 'SIDEExplicitFormula.lean')   # ### (2)(eb), (14): the print list and the kernel's list of imports, the allowance
CHAIN = (Z + 'Fam*.lean', Z + 'Family.lean', Z + 'EF/Fam*.lean', Z + 'Criterion/*.lean')   # ### the family's files and the criterion's (b813's Criterion/), read at the base and the tip under Schema/ZQ
SIX = (('familyBody_of_a_one_b_one', 'EF/FamMain.lean'), ('familyBody_of_a_one_b_zero', 'EF/FamMainB0.lean'),
       ('familyBody_of_represents_one', 'EF/FamMainAll.lean'), ('familyBody_of_shape', 'EF/FamMain.lean'),
       ('familyBody_control_two_one_one', 'EF/FamMainAll.lean'), ('famC_control', 'EF/FamCoeffControl.lean'))   # ### b808's six ((R418)(4)(e), [T](5)), read word for word at v0.62 and at the head ((R440)(14))
WF = '.github/workflows/build-module.yml'
MAIN = 'ec8ac850'   # ### the kernel's main at the act's start (b830 step zero: equal to its tracking ref and to v0.62's commit), the workflow file at the base therefore main's
OUT_DIFF = os.path.join(D, 'b832_files_differ.txt')
NL = '\n'


def git(*a):
    r = subprocess.run(['git', '-C', EF] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode:
        sys.exit('### git %s exit %d -- NOTHING WRITTEN' % (' '.join(a[:2]), r.returncode))
    return r.stdout.replace('\r', '')


def editable(p):
    """(2)(eb), (14): no file standing at v0.62 is editable; the allowance is ALLOWED_MODIFIED alone, read in differ_rows."""
    return False


def differ_rows(st, wf_main=False, b829_same=(), b830_same=None):
    """st: [(status, path)]; returns (rows, refusals): a file added that is not one of the act's named new files, a file modified that
    is not the print list or the list of imports, or any removed file, refuses the branch's continuation ((2)(eb), (5)(ii), (14)); one of b829's
    four added is admitted only where it stands in `b829_same`, the paths whose blob at the tip is their blob at dc7a3fed ((R440)(5)(ii)). MENDED FORWARD at component 3, before
    any run against a tip: (5)(i) names a third allowance, "the workflow file as main holds it"; the workflow file is admitted where
    `wf_main` is true, that is where its blob at the tip equals its blob at the kernel's main MAIN, and refused otherwise."""
    rows, ref = [], []
    if b830_same is None:
        b830_same = tuple(FILES_B830)   # ### b831: a call that names no blob reading admits b830's four as read elsewhere
    for s, p in st:
        if s == 'A' and p in FILES_B830:
            ok = p in b830_same
            rows.append((s, p, 'NEW AT v0.62, ONE OF b830`S FOUR OF Psi/, ITS BLOB THE SAME AS AT %s' % B830_HEAD if ok else 'NEW AT v0.62, ONE OF b830`S FOUR OF Psi/, DIFFERING FROM ITS BLOB AT %s' % B830_HEAD))
        elif s == 'A' and p in FILES_B829:
            ok = p in b829_same
            rows.append((s, p, 'NEW AT v0.62, ONE OF b829`S FOUR OF Psi/, ITS BLOB THE SAME AS AT %s' % B829_HEAD if ok else 'NEW AT v0.62, ONE OF b829`S FOUR OF Psi/, DIFFERING FROM ITS BLOB AT %s' % B829_HEAD))
        elif s == 'A':
            ok = p in FILES
            rows.append((s, p, 'NEW, ONE OF THE ACT`S NAMED NEW FILES OF Psi/' if ok else 'NEW, NOT ONE OF THE ACT`S NAMED NEW FILES'))
        elif s == 'M' and p == WF and wf_main:
            ok = True
            rows.append((s, p, 'STANDS AT %s AND DIFFERS AS THE KERNEL`S MAIN %s HOLDS IT, THE BLOB THE SAME AT BOTH ((5)(i)`S ALLOWANCE)' % (BASE_TAG, MAIN)))
        elif s == 'M':
            ok = p in ALLOWED_MODIFIED
            rows.append((s, p, ('STANDS AT %s, THE ALLOWANCE (THE PRINT LIST OR THE LIST OF IMPORTS)' % BASE_TAG) if ok else ('STANDS AT %s AND DIFFERS, OUTSIDE THE ALLOWANCE' % BASE_TAG)))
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
    blob = lambda r, p: subprocess.run(['git', '-C', EF, 'rev-parse', '-q', '--verify', '%s:%s' % (r, p)], capture_output=True, text=True).stdout.strip()
    b829_same = tuple(p for p in FILES_B829 if blob(tip, p) and blob(tip, p) == blob(B829_HEAD, p))
    b830_same = tuple(p for p in FILES_B830 if blob(tip, p) and blob(tip, p) == blob(B830_HEAD, p))
    rows, ref = differ_rows(st, wf_same, b829_same, b830_same)
    b829_st = [x for x in st if x[1] not in b829_same and x[1] not in b830_same]   # ### the rows as read less b829's four at their blobs, so each plant is read alone
    ctl = [('Family.lean edited caught', bool(differ_rows(b829_st + [('M', Z + 'Family.lean')])[1])),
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
           ('the workflow file edited caught', bool(differ_rows(b829_st + [('M', '.github/workflows/build-module.yml')])[1])),
           ('the workflow file differing from main`s caught', bool(differ_rows([('M', WF)], False)[1])),
           ('the workflow file as main holds it admitted', not differ_rows([('M', WF)], True)[1]),
           ('a second workflow file admitted with main`s blob caught', bool(differ_rows([('M', '.github/workflows/planted.yml')], True)[1])),
           ('the workflow at v0.62 read the same as main`s (main at the tag at step zero)', wf_base == wf_main_blob),
           ('ClassChar.lean edited caught ((3)(e): b825`s files not edited)', bool(differ_rows(b829_st + [('M', 'SIDEExplicitFormula/Schema/Field23/ClassChar.lean')])[1])),
           ('Duplication.lean edited caught', bool(differ_rows(b829_st + [('M', 'SIDEExplicitFormula/Schema/Field23/Duplication.lean')])[1])),
           ('FamSide.lean edited caught', bool(differ_rows(b829_st + [('M', 'SIDEExplicitFormula/Schema/Field23/FamSide.lean')])[1])),
           ('a new file in Field23/ outside Psi/ caught', bool(differ_rows(b829_st + [('A', 'SIDEExplicitFormula/Schema/Field23/Planted.lean')])[1])),
           ('a file under Chi removed caught', bool(differ_rows(b829_st + [('D', 'SIDEExplicitFormula/Chi/ZeroConfig.lean')])[1])),
           ('Schema/Field23.lean edited caught ((3)(e): not edited)', bool(differ_rows(b829_st + [('M', 'SIDEExplicitFormula/Schema/Field23.lean')])[1])),
           ('Schema/Instances.lean edited caught', bool(differ_rows(b829_st + [('M', 'SIDEExplicitFormula/Schema/Instances.lean')])[1])),
           ('GRHWeil.lean edited caught', bool(differ_rows(b829_st + [('M', 'SIDEExplicitFormula/GRHWeil.lean')])[1])),
           ('a file of Criterion/ edited caught (Criterion.lean)', bool(differ_rows(b829_st + [('M', Z + 'Criterion/Criterion.lean')])[1])),
           ('a new file in Psi/ not named caught', bool(differ_rows(b829_st + [('A', C + 'Planted.lean')])[1])),
           ('the print list and the list of imports edited admitted', not differ_rows([('M', 'print_targets.txt'), ('M', 'SIDEExplicitFormula.lean')])[1]),
           ('the act`s six named new files admitted', len(FILES) == 6 and all(p.startswith(C) for p in FILES) and not differ_rows([('A', p) for p in FILES])[1]),
           ('four of them admitted where (c) and (d) are not begun', not differ_rows([('A', p) for p in FILES[:4]])[1]),
           ('b830`s four at their 8ba2ccd0 blobs admitted', len(FILES_B830) == 4 and not differ_rows([('A', p) for p in FILES_B830], False, (), tuple(FILES_B830))[1]),
           ('one of b830`s four altered caught', bool(differ_rows([('A', p) for p in FILES_B830], False, (), tuple(FILES_B830[1:]))[1])),
           ('b830`s four read at the tip the same as at 8ba2ccd0', len(b830_same) == 4),
           ('b829`s four at their dc7a3fed blobs admitted', len(FILES_B829) == 4 and not differ_rows([('A', p) for p in FILES_B829], False, tuple(FILES_B829))[1]),
           ('one of b829`s four altered caught ((5)(ii))', bool(differ_rows([('A', p) for p in FILES_B829], False, tuple(FILES_B829[1:]))[1])),
           ('b829`s four read at the tip the same as at dc7a3fed', len(b829_same) == 4),
           ('the rows as read passed', not ref)]
    f0, f1 = chain_files(base), chain_files(tip)
    d0, d1 = decls(base, f0), decls(tip, f1)
    absent = sorted(n for n in d0 if n not in d1)
    new = sorted(n for n in d1 if n not in d0)
    s0, s1 = statements(base), statements(tip)
    same = [a is not None and a == b for a, b in zip(s0, s1)]
    ctl += [('a name of v0.62 planted absent caught', bool([n for n in list(d0) + ['planted_name_b832'] if n not in d1])),
            ('each of the six found at v0.62', all(a is not None for a in s0)),
            ('a statement planted altered caught', s0[0] is not None and (s0[0] + ' ') != s1[0])]
    cok = sum(1 for _w, o in ctl if o)
    num = git('diff', '--numstat', '--no-renames', base, tip)
    add = sum(int(x.split('\t')[0]) for x in num.split(NL) if x.strip() and x.split('\t')[0].isdigit())
    rem = sum(int(x.split('\t')[1]) for x in num.split(NL) if x.strip() and x.split('\t')[1].isdigit())
    fam_same = git('rev-parse', '%s:%sFamily.lean' % (base, Z)).strip() == git('rev-parse', '%s:%sFamily.lean' % (tip, Z)).strip()
    L = ['b832 -- (R442)(4)(i): THE FILES THAT DIFFER BETWEEN %s (%s) AND THE COMMIT TO BE TAGGED, THE HEAD OF THE BRANCH OF THE BUILD %s, WITH THE NAMES AND THE SIX STATEMENTS (tools/b832_prints.py)'
         % (BASE_TAG, base[:8], tip[:8]), '',
         '### git diff --name-status --no-renames %s %s in SIDE-explicit-formula, read only; the allowance of (2)(eb) and (14): the print list and' % (base[:8], tip[:8]),
         '### the kernel`s list of imports modified, the named new files of Field23/Psi/ added, b829`s four at their dc7a3fed blobs and b830`s at their 8ba2ccd0 blobs, no other file differing and none removed.',
         '### A file outside the allowance differing, a file removed, a name of %s absent, or one of the six statements not the same: no run is sent, no tag is cut and the closing says so ((R442)(4)(i)).' % BASE_TAG, '',
         '## THE CONTROLS, BEFORE THE ROWS']
    L += ['  %s: %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    L += ['', '## (i) THE FILES']
    for s, p, w in rows:
        L.append('  %s %s -- %s' % (s, p, w))
    L += ['  the workflow file`s blob: at %s %s ; at main %s %s ; at %s %s ; the tip`s the same as main`s: %s'
          % (BASE_TAG, wf_base[:8], MAIN, wf_main_blob[:8], tip[:8], wf_tip[:8], 'YES' if wf_same else 'NO'),
          '  lines added %d, removed %d (git diff --numstat %s %s) ; Family.lean the same blob at both: %s' % (add, rem, base[:8], tip[:8], 'YES' if fam_same else 'NO'),
          '', '## (ii) THE NAMES: the family`s files at %s %d, at %s %d ; names declared at %s %d, at %s %d ; of %s absent at %s %d%s ; new at %s %d%s'
          % (BASE_TAG, len(f0), tip[:8], len(f1), BASE_TAG, len(d0), tip[:8], len(d1), BASE_TAG, tip[:8], len(absent),
             (' (%s)' % ', '.join(absent)) if absent else '', tip[:8], len(new), (' (%s)' % ', '.join(new)) if new else ''),
          '', '## (iii) THE SIX STATEMENTS b808 NAMED, EACH WHOLE AT BOTH']
    for (name, f), a, b, ok_ in zip(SIX, s0, s1, same):
        L += ['  %s (%s%s)' % (name, Z, f), '    at %s: %s' % (BASE_TAG, a), '    at %s: %s' % (tip[:8], b), '    THE SAME: %s' % ('YES' if ok_ else 'NO')]
    ok = not ref and not absent and all(same) and fam_same and cok == len(ctl)
    L += ['', '## THE COUNT: files differing %d ; new %d ; of the list %d ; refusing the tag %d%s ; names absent %d ; the six the same %d of 6 ; '
          'Family.lean unaltered %s ; CONTROLS %d OF %d AS WANTED' % (len(rows), sum(1 for r in rows if r[0] == 'A'), sum(1 for r in rows if r[1] not in ref),
                                                                     len(ref), (' (%s)' % ', '.join(ref)) if ref else '', len(absent), sum(same),
                                                                     'YES' if fam_same else 'NO', cok, len(ctl)),
          '## THE VERDICT: %s' % ('NO FILE STANDING AT v0.62 DIFFERS BEYOND THE ALLOWANCE: THE RUN FROM SOURCE MAY BE SENT AT %s ((R442)(4)(i))' % tip[:8] if ok else 'A FILE STANDING AT v0.62 DIFFERS BEYOND THE ALLOWANCE, OR A NAME OR A STATEMENT, OR A CONTROL: NO RUN IS SENT AND NO TAG IS CUT ((R442)(4)(i))')]
    t = NL.join(L) + NL
    print(t)
    if cok != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if mode == 'write':
        tmp = OUT_DIFF + '.part'
        with open(tmp, 'w', encoding='utf-8', newline='') as f:
            f.write(t)
        os.replace(tmp, OUT_DIFF)
        print('WROTE data/b832_files_differ.txt', len(L), 'lines')


def main():
    a = sys.argv[1:]
    if a[:1] == ['differ'] and len(a) == 3 and a[1] in ('dry', 'write'):
        return cmd_differ(a[1], a[2])
    sys.exit(__doc__)


if __name__ == '__main__':
    main()
