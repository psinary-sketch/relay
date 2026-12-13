# -*- coding: utf-8 -*-
"""b805_prints.py -- (R415)(5), (2)(be): THE CONTROL THAT REFUSES AN EDIT OF A FILE STANDING AT A TAG, STANDING AGAIN WHOLE (THE PRINT LIST
AND THE LIST OF IMPORTS ITS ALLOWANCE), AND THE PRINT BEFORE THE TAG: (i) THE FILES THAT DIFFER BETWEEN v0.57 AND THE COMMIT TO BE TAGGED;
BESIDE IT, (ii) THE NAMES DECLARED AT v0.57 IN THE CHAIN'S FILES AND AT THE COMMIT AND (iii) THE STATEMENT OF familyBody_of_shape AT BOTH,
WHOLE, so that the tag holds every earlier statement unaltered ((5)).

Carried in its differ part from tools/b804_prints.py ((R415)(2)(be): "the tool that lists the files differing and the names declared"),
the control's list set back from b804's (4)(e) to the allowance before b804 ((2)(be): "THE CONTROL THAT REFUSES AN EDIT OF A FILE
STANDING AT A TAG stands again whole, as before b804: the print list and the list of imports are its allowance"); a new file must be one
of the act's three new files (tools/b805_worklist.py NEW_LEAN_FILES, (3)(e)). Set in the commit that plants the kernel route ((2)(be)),
before any run. Read only in the kernel (git show, git diff).

  python -X utf8 -u tools/b805_prints.py differ dry <tip>     prints (i) to (iii), writes nothing
  python -X utf8 -u tools/b805_prints.py differ write <tip>   writes data/b805_files_differ.txt (whole, by a scratch name moved over it)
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
import b805_worklist as K   # noqa: E402

ACT = 'b805'
EF = 'D:/SIDE-explicit-formula'
BASE, BASE_TAG = '97cf6974', 'v0.57'
Z = 'SIDEExplicitFormula/Schema/ZQ/'
FILES = [p for k, p, _part, _beside in K.NEW_LEAN_FILES if k == EF]
ALLOWED_MODIFIED = ('print_targets.txt', 'SIDEExplicitFormula.lean')   # ### (2)(be), (4)(d): the print list and the kernel's list of imports, the whole allowance
CHAIN = (Z + 'Fam*.lean', Z + 'Family.lean', Z + 'EF/Fam*.lean')   # ### the chain's files, FamShape.lean among them, and the act's new files beside them
TARGET = 'familyBody_of_shape'
OUT_DIFF = os.path.join(D, 'b805_files_differ.txt')
NL = '\n'


def git(*a):
    r = subprocess.run(['git', '-C', EF] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode:
        sys.exit('### git %s exit %d -- NOTHING WRITTEN' % (' '.join(a[:2]), r.returncode))
    return r.stdout.replace('\r', '')


def differ_rows(st):
    """st: [(status, path)]; returns (rows, refusals): an added file other than the act's three new files, a modified file other than the
    print list and the list of imports, or any removed file refuses the tag."""
    rows, ref = [], []
    for s, p in st:
        if s == 'A':
            ok = p in FILES
            rows.append((s, p, 'NEW, ONE OF THE ACT`S THREE NEW FILES' if ok else 'NEW, OUTSIDE THE ACT`S LIST'))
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


def cut_statement(src):
    """the statement of TARGET in the lines src, from `theorem` to the first `:=`, pure (cut at ':=' whatever follows it, b804 defect (d))."""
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
    base = git('rev-parse', BASE).strip()
    raw = git('diff', '--name-status', '--no-renames', base, tip)
    st = [tuple(l.split('\t', 1)) for l in raw.split(NL) if l.strip()]
    rows, ref = differ_rows(st)
    ctl = [('FamShape.lean edited caught', bool(differ_rows(st + [('M', Z + 'FamShape.lean')])[1])),
           ('FamLattice.lean edited caught', bool(differ_rows(st + [('M', Z + 'FamLattice.lean')])[1])),
           ('FamTheta.lean edited caught', bool(differ_rows(st + [('M', Z + 'FamTheta.lean')])[1])),
           ('Family.lean edited caught', bool(differ_rows(st + [('M', Z + 'Family.lean')])[1])),
           ('a file of the chain (FamCount.lean) edited caught, the lift of (R414)(14) ended', bool(differ_rows(st + [('M', Z + 'FamCount.lean')])[1])),
           ('EF/FamMain.lean edited caught', bool(differ_rows(st + [('M', Z + 'EF/FamMain.lean')])[1])),
           ('a file of the control (Schema/ZQ/Main.lean) edited caught', bool(differ_rows(st + [('M', Z + 'Main.lean')])[1])),
           ('a vendored file of Zeta23 edited caught', bool(differ_rows(st + [('M', 'Zeta23/Planted.lean')])[1])),
           ('a new file outside the act`s list caught', bool(differ_rows(st + [('A', Z + 'FamPlanted.lean')])[1])),
           ('a removed file caught', bool(differ_rows(st + [('D', Z + 'FamCount.lean')])[1])),
           ('the print list and the list of imports edited admitted', not differ_rows([('M', 'print_targets.txt'), ('M', 'SIDEExplicitFormula.lean')])[1]),
           ('the act`s three new files admitted', len(FILES) == 3 and not differ_rows([('A', p) for p in FILES])[1]),
           ('the rows as read passed', not ref)]
    f0, f1 = chain_files(base), chain_files(tip)
    d0, d1 = decls(base, f0), decls(tip, f1)
    absent = sorted(n for n in d0 if n not in d1)
    new = sorted(n for n in d1 if n not in d0)
    s0, s1 = statement(base), statement(tip)
    ctl += [('a name of v0.57 planted absent caught', bool([n for n in list(d0) + ['planted_name_b805'] if n not in d1])),
            ('the statement planted altered caught', s0 is not None and (s0 + ' ') != s1)]
    cok = sum(1 for _w, o in ctl if o)
    lines_new = sum(len(git('show', '%s:%s' % (tip, p)).rstrip(NL).split(NL)) for s, p, _w in rows if s == 'A')
    num = git('diff', '--numstat', '--no-renames', base, tip)
    add = sum(int(x.split('\t')[0]) for x in num.split(NL) if x.strip() and x.split('\t')[0].isdigit())
    rem = sum(int(x.split('\t')[1]) for x in num.split(NL) if x.strip() and x.split('\t')[1].isdigit())
    L = ['b805 -- (R415)(5): THE FILES THAT DIFFER BETWEEN %s (%s) AND THE COMMIT TO BE TAGGED %s, WITH THE NAMES AND THE STATEMENT BESIDE (tools/b805_prints.py)'
         % (BASE_TAG, base[:8], tip[:8]), '',
         '### git diff --name-status --no-renames %s %s in SIDE-explicit-formula, read only; the allowance: the print list and the kernel`s list' % (base[:8], tip[:8]),
         '### of imports; the three new files: tools/b805_worklist.py NEW_LEAN_FILES. A file standing at %s differing beyond the allowance, a' % BASE_TAG,
         '### name of %s absent, or the statement of %s not the same: no tag is cut.' % (BASE_TAG, TARGET), '',
         '## THE CONTROLS, BEFORE THE ROWS']
    L += ['  %s: %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    L += ['', '## (i) THE FILES']
    for s, p, w in rows:
        L.append('  %s %s -- %s' % (s, p, w))
    L += ['  lines added %d, removed %d (git diff --numstat %s %s) ; the new files` lines %d' % (add, rem, base[:8], tip[:8], lines_new),
          '', '## (ii) THE NAMES: the chain`s files at %s %d, at %s %d ; names declared at %s %d, at %s %d ; of %s absent at %s %d%s ; new at %s %d%s'
          % (BASE_TAG, len(f0), tip[:8], len(f1), BASE_TAG, len(d0), tip[:8], len(d1), BASE_TAG, tip[:8], len(absent),
             (' (%s)' % ', '.join(absent)) if absent else '', tip[:8], len(new), (' (%s)' % ', '.join(new)) if new else ''),
          '', '## (iii) THE STATEMENT OF %s' % TARGET, '  at %s: %s' % (BASE_TAG, s0), '  at %s: %s' % (tip[:8], s1),
          '  THE SAME: %s' % ('YES' if s0 is not None and s0 == s1 else 'NO')]
    ok = not ref and not absent and s0 is not None and s0 == s1 and cok == len(ctl)
    L += ['', '## THE COUNT: files differing %d ; new %d ; of the allowance %d ; refusing the tag %d%s ; names absent %d ; statement the same %s ; '
          'CONTROLS %d OF %d AS WANTED' % (len(rows), sum(1 for r in rows if r[0] == 'A'), sum(1 for r in rows if r[0] == 'M' and r[1] not in ref),
                                          len(ref), (' (%s)' % ', '.join(ref)) if ref else '', len(absent), 'YES' if s0 == s1 else 'NO', cok, len(ctl)),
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
        print('WROTE data/b805_files_differ.txt', len(L), 'lines')


def main():
    a = sys.argv[1:]
    if a[:1] == ['differ'] and len(a) == 3 and a[1] in ('dry', 'write'):
        return cmd_differ(a[1], a[2])
    sys.exit(__doc__)


if __name__ == '__main__':
    main()
