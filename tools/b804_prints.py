# -*- coding: utf-8 -*-
"""b804_prints.py -- (R414)(5), (2)(bb): THE CONTROL THAT REFUSES AN EDIT OF A FILE STANDING AT A TAG, SET TO THE LIST OF (4)(e) AND NO WIDER
ONE, AND THE THREE PRINTS BEFORE THE TAG: (i) THE FILES THAT DIFFER BETWEEN v0.56 AND THE COMMIT TO BE TAGGED, (ii) THE NAMES DECLARED AT
v0.56 IN THE TWENTY-FIVE FILES AND AT THE COMMIT, (iii) THE STATEMENT OF familyBody_of_a_one_b_one AT BOTH, WHOLE.

Carried in its differ part from tools/b802_prints.py ((R414)(2)(bb): "the tool that prints the names and lists the files differing"), the
control's list widened from b802's (the print list and the lists of imports) to (4)(e)'s by the author's choice [W2] and to nothing wider:
the files of Schema/ZQ whose names begin Fam other than FamLattice.lean and FamTheta.lean, the files of Schema/ZQ/EF whose names begin Fam,
the kernel's list of imports and its print list; a new file must be the act's one new file (tools/b804_worklist.py NEW_LEAN_FILES). Set in
the commit that plants the kernel route ((2)(bb)), before any run. The prints of the act's names by name are a part of (5) added by a
forward commit before their run. Read only in the kernel (git show, git diff).

  python -X utf8 -u tools/b804_prints.py differ dry <tip>     prints (i) to (iii), writes nothing
  python -X utf8 -u tools/b804_prints.py differ write <tip>   writes data/b804_files_differ.txt (whole, by a scratch name moved over it)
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
import b804_worklist as K   # noqa: E402

ACT = 'b804'
EF = 'D:/SIDE-explicit-formula'
BASE, BASE_TAG = '2979048e55c873fde4797719f5acb7eddafbe452', 'v0.56'
Z = 'SIDEExplicitFormula/Schema/ZQ/'
FILES = [p for k, p, _part, _beside in K.NEW_LEAN_FILES if k == EF]
EDITABLE = (Z + 'Fam*.lean', Z + 'EF/Fam*.lean')      # ### (4)(e): the files of Schema/ZQ and of Schema/ZQ/EF whose names begin Fam
NOT_EDITABLE = (Z + 'FamLattice.lean', Z + 'FamTheta.lean', Z + 'Family.lean')   # ### (4)(a), (4)(e): not edited
ALLOWED_MODIFIED = ('print_targets.txt', 'SIDEExplicitFormula.lean')   # ### the print list and the kernel's list of imports
CHAIN = (Z + 'Fam*.lean', Z + 'Family.lean', Z + 'EF/Fam*.lean')   # ### the twenty-five files of (5)(ii)
TARGET = 'familyBody_of_a_one_b_one'
OUT_DIFF = os.path.join(D, 'b804_files_differ.txt')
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
    """st: [(status, path)]; returns (rows, refusals): an added file other than the act's one new file, a modified file outside (4)(e)'s
    list, or any removed file refuses the tag."""
    rows, ref = [], []
    for s, p in st:
        if s == 'A':
            ok = p in FILES
            rows.append((s, p, 'NEW, THE ACT`S ONE NEW FILE' if ok else 'NEW, OUTSIDE THE ACT`S LIST'))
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


def cut_statement(src):
    """the statement of TARGET in the lines src, from `theorem` to the first `:=`, pure. b804 defect (d): the cut was at ':= ' and so missed
    a `:=` at the line's end (a proof in term form), keeping the `:=` in the statement; cut at ':=' whatever follows it."""
    k = [i for i, l in enumerate(src) if re.match(r'^theorem %s\b' % TARGET, l)]
    if len(k) != 1:
        return None
    s = []
    for l in src[k[0]:]:
        s.append(l)
        if ':=' in l:
            break
    t = ' '.join(x.strip() for x in s)
    return t[:t.index(':=')].strip() if ':=' in t else t


def statement(rev):
    return cut_statement(git('show', '%s:%sEF/FamMain.lean' % (rev, Z)).split(NL))


def cmd_differ(mode, tip):
    tip = git('rev-parse', tip).strip()
    raw = git('diff', '--name-status', '--no-renames', BASE, tip)
    st = [tuple(l.split('\t', 1)) for l in raw.split(NL) if l.strip()]
    rows, ref = differ_rows(st)
    ctl = [('Family.lean edited caught', bool(differ_rows(st + [('M', Z + 'Family.lean')])[1])),
           ('FamLattice.lean edited caught', bool(differ_rows(st + [('M', Z + 'FamLattice.lean')])[1])),
           ('FamTheta.lean edited caught', bool(differ_rows(st + [('M', Z + 'FamTheta.lean')])[1])),
           ('a file of the control (Schema/ZQ/Main.lean) edited caught', bool(differ_rows(st + [('M', Z + 'Main.lean')])[1])),
           ('a vendored file of Zeta23 edited caught', bool(differ_rows(st + [('M', 'Zeta23/Planted.lean')])[1])),
           ('a file under Chi edited caught', bool(differ_rows(st + [('M', 'SIDEExplicitFormula/Chi/Planted.lean')])[1])),
           ('a Fam file in a deeper folder edited caught', bool(differ_rows(st + [('M', Z + 'EF/Sub/FamPlanted.lean')])[1])),
           ('a new file outside the act`s list caught', bool(differ_rows(st + [('A', Z + 'FamPlanted.lean')])[1])),
           ('a removed file caught', bool(differ_rows(st + [('D', Z + 'FamCount.lean')])[1])),
           ('an edit of a file of the list admitted', not differ_rows([('M', Z + 'FamCount.lean'), ('M', Z + 'EF/FamMain.lean')])[1]),
           ('the rows as read passed', not ref)]
    f0, f1 = chain_files(BASE), chain_files(tip)
    d0, d1 = decls(BASE, f0), decls(tip, f1)
    absent = sorted(n for n in d0 if n not in d1)
    new = sorted(n for n in d1 if n not in d0)
    s0, s1 = statement(BASE), statement(tip)
    ctl += [('a name of v0.56 planted absent caught', bool([n for n in list(d0) + ['planted_name_b804'] if n not in d1])),
            ('the statement planted altered caught', s0 is not None and (s0 + ' ') != s1),
            ('the statement read the same in tactic form and in term form (defect (d))',
             cut_statement(['theorem %s : (Q : X) → P Q := by' % TARGET, '  intro Q']) == cut_statement(['theorem %s : (Q : X) → P Q :=' % TARGET, '  fun Q => h Q'])
             == 'theorem %s : (Q : X) → P Q' % TARGET),
            ('a statement planted altered in term form caught (defect (d))',
             cut_statement(['theorem %s : (Q : X) → P Q := by' % TARGET]) != cut_statement(['theorem %s : (Q : X) → R Q :=' % TARGET, '  h']))]
    cok = sum(1 for _w, o in ctl if o)
    lines_new = sum(len(git('show', '%s:%s' % (tip, p)).rstrip(NL).split(NL)) for s, p, _w in rows if s == 'A')
    num = git('diff', '--numstat', '--no-renames', BASE, tip)
    add = sum(int(x.split('\t')[0]) for x in num.split(NL) if x.strip() and x.split('\t')[0].isdigit())
    rem = sum(int(x.split('\t')[1]) for x in num.split(NL) if x.strip() and x.split('\t')[1].isdigit())
    L = ['b804 -- (R414)(5)(i) to (iii): THE THREE PRINTS BEFORE THE TAG, BETWEEN %s (%s) AND THE COMMIT TO BE TAGGED %s (tools/b804_prints.py)'
         % (BASE_TAG, BASE[:8], tip[:8]), '',
         '### git diff --name-status --no-renames %s %s in SIDE-explicit-formula, read only; the list of (4)(e): the files of Schema/ZQ whose' % (BASE[:8], tip[:8]),
         '### names begin Fam other than FamLattice.lean and FamTheta.lean, the files of Schema/ZQ/EF whose names begin Fam, the print list and',
         '### the kernel`s list of imports; the one new file: tools/b804_worklist.py NEW_LEAN_FILES. A file outside it differing, a name of %s' % BASE_TAG,
         '### absent, or the statement of %s not the same: no tag is cut.' % TARGET, '',
         '## THE CONTROLS, BEFORE THE ROWS']
    L += ['  %s: %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    L += ['', '## (i) THE FILES']
    for s, p, w in rows:
        L.append('  %s %s -- %s' % (s, p, w))
    L += ['  lines added %d, removed %d (git diff --numstat %s %s) ; the new file`s lines %d' % (add, rem, BASE[:8], tip[:8], lines_new),
          '', '## (ii) THE NAMES: the chain`s files at %s %d, at %s %d ; names declared at %s %d, at %s %d ; of %s absent at %s %d%s ; new at %s %d%s'
          % (BASE_TAG, len(f0), tip[:8], len(f1), BASE_TAG, len(d0), tip[:8], len(d1), BASE_TAG, tip[:8], len(absent),
             (' (%s)' % ', '.join(absent)) if absent else '', tip[:8], len(new), (' (%s)' % ', '.join(new)) if new else ''),
          '', '## (iii) THE STATEMENT OF %s' % TARGET, '  at %s: %s' % (BASE_TAG, s0), '  at %s: %s' % (tip[:8], s1),
          '  THE SAME: %s' % ('YES' if s0 is not None and s0 == s1 else 'NO')]
    ok = not ref and not absent and s0 is not None and s0 == s1 and cok == len(ctl)
    L += ['', '## THE COUNT: files differing %d ; new %d ; of the list of (4)(e) %d ; refusing the tag %d%s ; names absent %d ; statement the same %s ; '
          'CONTROLS %d OF %d AS WANTED' % (len(rows), sum(1 for r in rows if r[0] == 'A'), sum(1 for r in rows if r[0] == 'M' and r[1] not in ref),
                                          len(ref), (' (%s)' % ', '.join(ref)) if ref else '', len(absent), 'YES' if s0 == s1 else 'NO', cok, len(ctl)),
          '## THE VERDICT: %s' % ('THE TAG MAY BE CUT AT %s BY (5)' % tip[:8] if ok else 'NO TAG IS CUT: (5)(i), (ii) OR (iii) FAILED, OR A CONTROL')]
    t = NL.join(L) + NL
    print(t)
    if cok != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if mode == 'write':
        tmp = OUT_DIFF + '.part'
        with open(tmp, 'w', encoding='utf-8', newline='') as f:
            f.write(t)
        os.replace(tmp, OUT_DIFF)
        print('WROTE data/b804_files_differ.txt', len(L), 'lines')


def main():
    a = sys.argv[1:]
    if a[:1] == ['differ'] and len(a) == 3 and a[1] in ('dry', 'write'):
        return cmd_differ(a[1], a[2])
    sys.exit(__doc__)


if __name__ == '__main__':
    main()
