# -*- coding: utf-8 -*-
"""b808_prints.py -- (R418)(5), (2)(bn), (4)(e), (14): THE CONTROL THAT REFUSES AN EDIT OF A FILE STANDING AT A TAG, SET FOR THIS ACT TO THE
LIST OF (4)(e) ("THE CONTROL THAT REFUSES AN EDIT OF A FILE STANDING AT A TAG is set for this act to the list of (4)(e), in the route's own
commit, as b804 set it, and stands whole again at the act's close"), AND THE THREE PRINTS BEFORE THE TAG: (i) THE FILES THAT DIFFER BETWEEN
v0.59 AND THE COMMIT TO BE TAGGED, (ii) THE NAMES DECLARED AT v0.59 IN THE FAMILY'S FILES AND AT THE COMMIT, (iii) THE SIX STATEMENTS OF
(4)(e), EACH WHOLE AT BOTH.

Carried from tools/b807_prints.py ((R418)(2)(bn): "the tool that lists the files differing and the names declared"), with b804's list of
the files that may be edited (tools/b804_prints.py EDITABLE, (2)(bn): "and from b804 ... its reads before the tag: the files differing, the
names of the earlier tag all present, a named statement the same"), the base set to v0.59 ((R418)(5)) and the act to b808. THE LIST OF
(4)(e): the files of Schema/ZQ and of Schema/ZQ/EF whose names begin Fam, other than FamLattice.lean, FamLatticeB0.lean, FamLatticeAll.lean,
FamTheta.lean, FamThetaB0.lean and FamThetaAll.lean; Family.lean is not edited ((4)(e)); the kernel's list of imports and its print list;
and new files beside them (a new file of Schema/ZQ or Schema/ZQ/EF whose name begins Fam, the act's own named in tools/b808_worklist.py
NEW_LEAN_FILES). Any other file differing, any file removed, a name of v0.59 absent, or one of the six statements not the same: no tag is
cut. Set in the commit that plants the kernel route ((2)(bn)), before any run. Read only in the kernel (git show, git diff).

  python -X utf8 -u tools/b808_prints.py differ dry <tip>     prints (i) to (iii), writes nothing
  python -X utf8 -u tools/b808_prints.py differ write <tip>   writes data/b808_files_differ.txt (whole, by a scratch name moved over it)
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
import b808_worklist as K   # noqa: E402

ACT = 'b808'
EF = 'D:/SIDE-explicit-formula'
BASE, BASE_TAG = '210abede', 'v0.59'
Z = 'SIDEExplicitFormula/Schema/ZQ/'
FILES = [p for k, p, _part, _beside in K.NEW_LEAN_FILES if k == EF]
EDITABLE = (Z + 'Fam*.lean', Z + 'EF/Fam*.lean')      # ### (4)(e): the files of Schema/ZQ and of Schema/ZQ/EF whose names begin Fam
NOT_EDITABLE = tuple(Z + f for f in ('FamLattice.lean', 'FamLatticeB0.lean', 'FamLatticeAll.lean', 'FamTheta.lean', 'FamThetaB0.lean',
                                     'FamThetaAll.lean', 'Family.lean'))   # ### (4)(e): the lattice and theta files of the tiers and of every form, and Family.lean
ALLOWED_MODIFIED = ('print_targets.txt', 'SIDEExplicitFormula.lean')   # ### (4)(e): the print list and the kernel's list of imports
CHAIN = (Z + 'Fam*.lean', Z + 'Family.lean', Z + 'EF/Fam*.lean')   # ### the family's files, and the act's new files beside them
SIX = (('familyBody_of_a_one_b_one', 'EF/FamMain.lean'), ('familyBody_of_a_one_b_zero', 'EF/FamMainB0.lean'),
       ('familyBody_of_represents_one', 'EF/FamMainAll.lean'), ('familyBody_of_shape', 'EF/FamMain.lean'),
       ('familyBody_control_two_one_one', 'EF/FamMainAll.lean'), ('famC_control', 'EF/FamCoeffControl.lean'))   # ### (4)(e), [T](5): word for word
OUT_DIFF = os.path.join(D, 'b808_files_differ.txt')
NL = '\n'


def git(*a):
    r = subprocess.run(['git', '-C', EF] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode:
        sys.exit('### git %s exit %d -- NOTHING WRITTEN' % (' '.join(a[:2]), r.returncode))
    return r.stdout.replace('\r', '')


def editable(p):
    if p in NOT_EDITABLE:
        return False
    return any(fnmatch.fnmatchcase(p, g) and '/' not in p[len(g.rsplit('/', 1)[0]) + 1:] for g in EDITABLE)


def differ_rows(st):
    """st: [(status, path)]; returns (rows, refusals): a file outside the list of (4)(e) added or modified, or any removed file, refuses the tag."""
    rows, ref = [], []
    for s, p in st:
        if s == 'A':
            ok = editable(p)
            rows.append((s, p, ('NEW, ONE OF THE ACT`S NAMED NEW FILES' if p in FILES else 'NEW, BESIDE THE FILES OF (4)(e)') if ok else 'NEW, OUTSIDE THE LIST OF (4)(e)'))
        elif s == 'M':
            ok = editable(p) or p in ALLOWED_MODIFIED
            rows.append((s, p, ('STANDS AT %s, OF THE LIST OF (4)(e)' % BASE_TAG) if ok else ('STANDS AT %s AND DIFFERS, OUTSIDE (4)(e)' % BASE_TAG)))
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
    rows, ref = differ_rows(st)
    ctl = [('Family.lean edited caught', bool(differ_rows(st + [('M', Z + 'Family.lean')])[1])),
           ('FamLattice.lean edited caught', bool(differ_rows(st + [('M', Z + 'FamLattice.lean')])[1])),
           ('FamLatticeB0.lean edited caught', bool(differ_rows(st + [('M', Z + 'FamLatticeB0.lean')])[1])),
           ('FamLatticeAll.lean edited caught', bool(differ_rows(st + [('M', Z + 'FamLatticeAll.lean')])[1])),
           ('FamTheta.lean edited caught', bool(differ_rows(st + [('M', Z + 'FamTheta.lean')])[1])),
           ('FamThetaB0.lean edited caught', bool(differ_rows(st + [('M', Z + 'FamThetaB0.lean')])[1])),
           ('FamThetaAll.lean edited caught', bool(differ_rows(st + [('M', Z + 'FamThetaAll.lean')])[1])),
           ('Theta.lean edited caught', bool(differ_rows(st + [('M', Z + 'Theta.lean')])[1])),
           ('a file of the control (Schema/ZQ/Main.lean) edited caught', bool(differ_rows(st + [('M', Z + 'Main.lean')])[1])),
           ('a vendored file of Zeta23 edited caught', bool(differ_rows(st + [('M', 'Zeta23/Planted.lean')])[1])),
           ('a file under Chi edited caught', bool(differ_rows(st + [('M', 'SIDEExplicitFormula/Chi/LiForward.lean')])[1])),
           ('a Fam file one folder down (Schema/ZQ/OffZero/FamPlanted.lean) caught', bool(differ_rows(st + [('M', Z + 'OffZero/FamPlanted.lean')])[1])),
           ('a removed file caught', bool(differ_rows(st + [('D', Z + 'FamCount.lean')])[1])),
           ('a new file outside the list caught', bool(differ_rows(st + [('A', Z + 'Planted.lean')])[1])),
           ('the chain`s files of (4)(e) edited admitted (FamShape, FamBound, FamCount, EF/FamMain, EF/FamLandau)',
            not differ_rows([('M', Z + f) for f in ('FamShape.lean', 'FamBound.lean', 'FamCount.lean', 'EF/FamMain.lean', 'EF/FamLandau.lean')])[1]),
           ('the print list and the list of imports edited admitted', not differ_rows([('M', 'print_targets.txt'), ('M', 'SIDEExplicitFormula.lean')])[1]),
           ('the act`s named new files admitted', len(FILES) >= 1 and not differ_rows([('A', p) for p in FILES])[1]),
           ('the rows as read passed', not ref)]
    f0, f1 = chain_files(base), chain_files(tip)
    d0, d1 = decls(base, f0), decls(tip, f1)
    absent = sorted(n for n in d0 if n not in d1)
    new = sorted(n for n in d1 if n not in d0)
    s0, s1 = statements(base), statements(tip)
    same = [a is not None and a == b for a, b in zip(s0, s1)]
    ctl += [('a name of v0.59 planted absent caught', bool([n for n in list(d0) + ['planted_name_b808'] if n not in d1])),
            ('each of the six found at v0.59', all(a is not None for a in s0)),
            ('a statement planted altered caught', s0[0] is not None and (s0[0] + ' ') != s1[0])]
    cok = sum(1 for _w, o in ctl if o)
    num = git('diff', '--numstat', '--no-renames', base, tip)
    add = sum(int(x.split('\t')[0]) for x in num.split(NL) if x.strip() and x.split('\t')[0].isdigit())
    rem = sum(int(x.split('\t')[1]) for x in num.split(NL) if x.strip() and x.split('\t')[1].isdigit())
    fam_same = git('rev-parse', '%s:%sFamily.lean' % (base, Z)).strip() == git('rev-parse', '%s:%sFamily.lean' % (tip, Z)).strip()
    L = ['b808 -- (R418)(5): THE FILES THAT DIFFER BETWEEN %s (%s) AND THE COMMIT TO BE TAGGED %s, WITH THE NAMES AND THE SIX STATEMENTS (tools/b808_prints.py)'
         % (BASE_TAG, base[:8], tip[:8]), '',
         '### git diff --name-status --no-renames %s %s in SIDE-explicit-formula, read only; the list of (4)(e): the Fam files of Schema/ZQ and' % (base[:8], tip[:8]),
         '### Schema/ZQ/EF but the six lattice and theta files, Family.lean not edited, the print list, the kernel`s list of imports and new files',
         '### beside them. A file outside the list differing, a file removed, a name of %s absent, or one of the six statements not the same: no tag is cut.' % BASE_TAG, '',
         '## THE CONTROLS, BEFORE THE ROWS']
    L += ['  %s: %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    L += ['', '## (i) THE FILES']
    for s, p, w in rows:
        L.append('  %s %s -- %s' % (s, p, w))
    L += ['  lines added %d, removed %d (git diff --numstat %s %s) ; Family.lean the same blob at both: %s' % (add, rem, base[:8], tip[:8], 'YES' if fam_same else 'NO'),
          '', '## (ii) THE NAMES: the family`s files at %s %d, at %s %d ; names declared at %s %d, at %s %d ; of %s absent at %s %d%s ; new at %s %d%s'
          % (BASE_TAG, len(f0), tip[:8], len(f1), BASE_TAG, len(d0), tip[:8], len(d1), BASE_TAG, tip[:8], len(absent),
             (' (%s)' % ', '.join(absent)) if absent else '', tip[:8], len(new), (' (%s)' % ', '.join(new)) if new else ''),
          '', '## (iii) THE SIX STATEMENTS OF (4)(e), EACH WHOLE AT BOTH']
    for (name, f), a, b, ok_ in zip(SIX, s0, s1, same):
        L += ['  %s (%s%s)' % (name, Z, f), '    at %s: %s' % (BASE_TAG, a), '    at %s: %s' % (tip[:8], b), '    THE SAME: %s' % ('YES' if ok_ else 'NO')]
    ok = not ref and not absent and all(same) and fam_same and cok == len(ctl)
    L += ['', '## THE COUNT: files differing %d ; new %d ; of the list %d ; refusing the tag %d%s ; names absent %d ; the six the same %d of 6 ; '
          'Family.lean unaltered %s ; CONTROLS %d OF %d AS WANTED' % (len(rows), sum(1 for r in rows if r[0] == 'A'), sum(1 for r in rows if r[1] not in ref),
                                                                     len(ref), (' (%s)' % ', '.join(ref)) if ref else '', len(absent), sum(same),
                                                                     'YES' if fam_same else 'NO', cok, len(ctl)),
          '## THE VERDICT: %s' % ('THE TAG MAY BE CUT AT %s BY (5)' % tip[:8] if ok else 'NO TAG IS CUT: (5) FAILED, OR A CONTROL')]
    t = NL.join(L) + NL
    print(t)
    if cok != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if mode == 'write':
        tmp = OUT_DIFF + '.part'
        with open(tmp, 'w', encoding='utf-8', newline='') as f:
            f.write(t)
        os.replace(tmp, OUT_DIFF)
        print('WROTE data/b808_files_differ.txt', len(L), 'lines')


def main():
    a = sys.argv[1:]
    if a[:1] == ['differ'] and len(a) == 3 and a[1] in ('dry', 'write'):
        return cmd_differ(a[1], a[2])
    sys.exit(__doc__)


if __name__ == '__main__':
    main()
