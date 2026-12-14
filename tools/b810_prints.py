# -*- coding: utf-8 -*-
"""b810_prints.py -- (R420)(2)(bt), (4)(d), (4)(f), (15): THE CONTROL THAT REFUSES AN EDIT OF A FILE STANDING AT A TAG, SET FOR THIS ACT TO
THE ONE FILE OF (4)(d) ("THE CONTROL THAT REFUSES AN EDIT OF A FILE STANDING AT A TAG is set for this act to the one file of (4)(d), in the
route's own commit, and stands whole again at the act's close"), AND THE READS BEFORE THE MERGE OF (4)(f): (i) THE FILES THAT DIFFER BETWEEN
b969d759 (v0.60) AND THE COMMIT TO BE BROUGHT TO MAIN, (ii) THE NAMES DECLARED IN THE FAMILY'S FILES AT BOTH, (iii) THE SIX STATEMENTS b808
READ, EACH WHOLE AT BOTH.

Carried from tools/b808_prints.py ((R420)(2)(bt): "the tool that lists the files differing"), its list of the files that may be edited set
to the one file of (4)(d), .github/workflows/build-module.yml, and no wider one; the base v0.60 at b969d759 ((4)(c)) and the act b810.
(4)(f): "main moving from b969d759 to a commit that differs from it in the one file of (d) and in nothing else; the seat prints the list of
files differing before the push, and where a second file differs main is not moved." Any other file differing (a Lean file, print_targets.txt,
lakefile.toml, lake-manifest.json, lean-toolchain, a second workflow), any file removed or added, a name of v0.60 absent, or one of the six
statements not the same: MAIN IS NOT MOVED. No tag is cut at this act. Set in the commit that plants the kernel route ((2)(bt)), before any
run. Read only in the kernel (git show, git diff).

  python -X utf8 -u tools/b810_prints.py differ dry <tip>     prints (i) to (iii), writes nothing
  python -X utf8 -u tools/b810_prints.py differ write <tip>   writes data/b810_files_differ.txt (whole, by a scratch name moved over it)
"""
import fnmatch
import os
import re
import subprocess
import sys

T = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(T)
D = os.path.join(ROOT, 'data')

ACT = 'b810'
EF = 'D:/SIDE-explicit-formula'
BASE, BASE_TAG = 'b969d759', 'v0.60'
Z = 'SIDEExplicitFormula/Schema/ZQ/'
WF = '.github/workflows/build-module.yml'
EDITABLE = (WF,)            # ### (4)(d): THE ONE FILE, and no other
CHAIN = (Z + 'Fam*.lean', Z + 'Family.lean', Z + 'EF/Fam*.lean')   # ### the family's files, read for (ii)
SIX = (('familyBody_of_a_one_b_one', 'EF/FamMain.lean'), ('familyBody_of_a_one_b_zero', 'EF/FamMainB0.lean'),
       ('familyBody_of_represents_one', 'EF/FamMainAll.lean'), ('familyBody_of_shape', 'EF/FamMain.lean'),
       ('familyBody_control_two_one_one', 'EF/FamMainAll.lean'), ('famC_control', 'EF/FamCoeffControl.lean'))   # ### b808's six, read the same
OUT_DIFF = os.path.join(D, 'b810_files_differ.txt')
NL = '\n'


def git(*a):
    r = subprocess.run(['git', '-C', EF] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode:
        sys.exit('### git %s exit %d -- NOTHING WRITTEN' % (' '.join(a[:2]), r.returncode))
    return r.stdout.replace('\r', '')


def editable(p):
    return p in EDITABLE


def differ_rows(st):
    """st: [(status, path)]; returns (rows, refusals): any file but the one file of (4)(d) modified, or any file added or removed, refuses the merge."""
    rows, ref = [], []
    for s, p in st:
        if s == 'M':
            ok = editable(p)
            rows.append((s, p, ('STANDS AT %s, THE ONE FILE OF (4)(d)' % BASE_TAG) if ok else ('STANDS AT %s AND DIFFERS, NOT THE ONE FILE OF (4)(d)' % BASE_TAG)))
        elif s == 'A':
            ok = False
            rows.append((s, p, 'NEW, NOT THE ONE FILE OF (4)(d)'))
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
    tip = git('rev-parse', tip + '^{commit}').strip()
    base = git('rev-parse', BASE + '^{commit}').strip()
    raw = git('diff', '--name-status', '--no-renames', base, tip)
    st = [tuple(l.split('\t', 1)) for l in raw.split(NL) if l.strip()]
    rows, ref = differ_rows(st)
    ctl = [('Family.lean edited caught', bool(differ_rows(st + [('M', Z + 'Family.lean')])[1])),
           ('a Fam file edited caught (FamCount.lean)', bool(differ_rows(st + [('M', Z + 'FamCount.lean')])[1])),
           ('the print list edited caught', bool(differ_rows(st + [('M', 'print_targets.txt')])[1])),
           ('the list of imports edited caught', bool(differ_rows(st + [('M', 'SIDEExplicitFormula.lean')])[1])),
           ('lakefile.toml edited caught', bool(differ_rows(st + [('M', 'lakefile.toml')])[1])),
           ('lake-manifest.json edited caught', bool(differ_rows(st + [('M', 'lake-manifest.json')])[1])),
           ('lean-toolchain edited caught', bool(differ_rows(st + [('M', 'lean-toolchain')])[1])),
           ('a second workflow file edited caught', bool(differ_rows(st + [('M', '.github/workflows/planted.yml')])[1])),
           ('a vendored file of Zeta23 edited caught', bool(differ_rows(st + [('M', 'Zeta23/Planted.lean')])[1])),
           ('a removed file caught', bool(differ_rows(st + [('D', Z + 'FamCount.lean')])[1])),
           ('a new file caught', bool(differ_rows(st + [('A', Z + 'Planted.lean')])[1])),
           ('the one file removed caught', bool(differ_rows([('D', WF)])[1])),
           ('the one file edited admitted', not differ_rows([('M', WF)])[1]),
           ('the rows as read passed', not ref)]
    f0, f1 = chain_files(base), chain_files(tip)
    d0, d1 = decls(base, f0), decls(tip, f1)
    absent = sorted(n for n in d0 if n not in d1)
    new = sorted(n for n in d1 if n not in d0)
    s0, s1 = statements(base), statements(tip)
    same = [a is not None and a == b for a, b in zip(s0, s1)]
    ctl += [('a name of v0.60 planted absent caught', bool([n for n in list(d0) + ['planted_name_b810'] if n not in d1])),
            ('each of the six found at v0.60', all(a is not None for a in s0)),
            ('a statement planted altered caught', s0[0] is not None and (s0[0] + ' ') != s1[0])]
    cok = sum(1 for _w, o in ctl if o)
    num = git('diff', '--numstat', '--no-renames', base, tip)
    add = sum(int(x.split('\t')[0]) for x in num.split(NL) if x.strip() and x.split('\t')[0].isdigit())
    rem = sum(int(x.split('\t')[1]) for x in num.split(NL) if x.strip() and x.split('\t')[1].isdigit())
    L = ['b810 -- (R420)(4)(f): THE FILES THAT DIFFER BETWEEN %s (%s) AND THE COMMIT TO BE BROUGHT TO MAIN %s, WITH THE NAMES AND THE SIX STATEMENTS (tools/b810_prints.py)'
         % (BASE_TAG, base[:8], tip[:8]), '',
         '### git diff --name-status --no-renames %s %s in SIDE-explicit-formula, read only; THE ONE FILE of (4)(d): %s.' % (base[:8], tip[:8], WF),
         '### Any other file differing, a file added or removed, a name of %s absent, or one of the six statements not the same: main is not moved. No tag is cut.' % BASE_TAG, '',
         '## THE CONTROLS, BEFORE THE ROWS']
    L += ['  %s: %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    L += ['', '## (i) THE FILES']
    for s, p, w in rows:
        L.append('  %s %s -- %s' % (s, p, w))
    if not rows:
        L.append('  NONE: the tip is the base`s tree')
    L += ['  lines added %d, removed %d (git diff --numstat %s %s)' % (add, rem, base[:8], tip[:8]),
          '', '## (ii) THE NAMES: the family`s files at %s %d, at %s %d ; names declared at %s %d, at %s %d ; of %s absent at %s %d%s ; new at %s %d%s'
          % (BASE_TAG, len(f0), tip[:8], len(f1), BASE_TAG, len(d0), tip[:8], len(d1), BASE_TAG, tip[:8], len(absent),
             (' (%s)' % ', '.join(absent)) if absent else '', tip[:8], len(new), (' (%s)' % ', '.join(new)) if new else ''),
          '', '## (iii) THE SIX STATEMENTS, EACH WHOLE AT BOTH']
    for (name, f), a, b, ok_ in zip(SIX, s0, s1, same):
        L += ['  %s (%s%s)' % (name, Z, f), '    at %s: %s' % (BASE_TAG, a), '    at %s: %s' % (tip[:8], b), '    THE SAME: %s' % ('YES' if ok_ else 'NO')]
    one = [r for r in rows if r[1] == WF and r[0] == 'M']
    ok = not ref and len(one) == 1 and len(rows) == 1 and not absent and not new and all(same) and cok == len(ctl)
    L += ['', '## THE COUNT: files differing %d ; the one file %s ; refusing the merge %d%s ; names absent %d, new %d ; the six the same %d of 6 ; '
          'CONTROLS %d OF %d AS WANTED' % (len(rows), 'DIFFERS' if one else 'DOES NOT DIFFER', len(ref), (' (%s)' % ', '.join(ref)) if ref else '',
                                           len(absent), len(new), sum(same), cok, len(ctl)),
          '## THE VERDICT: %s' % ('MAIN MAY BE MOVED TO %s BY (4)(f), THE ONE FILE DIFFERING AND NOTHING ELSE ; NO TAG' % tip[:8] if ok else
                                 'MAIN IS NOT MOVED: (4)(f) NOT MET, OR A CONTROL')]
    t = NL.join(L) + NL
    print(t)
    if cok != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if mode == 'write':
        tmp = OUT_DIFF + '.part'
        with open(tmp, 'w', encoding='utf-8', newline='') as f:
            f.write(t)
        os.replace(tmp, OUT_DIFF)
        print('WROTE data/b810_files_differ.txt', len(L), 'lines')


def main():
    a = sys.argv[1:]
    if a[:1] == ['differ'] and len(a) == 3 and a[1] in ('dry', 'write'):
        return cmd_differ(a[1], a[2])
    sys.exit(__doc__)


if __name__ == '__main__':
    main()
