# -*- coding: utf-8 -*-
"""b798_prints.py -- (R408)(5): THE FILES THAT DIFFER FROM v0.52, AND THE PRINTS OF THE ACT'S STATEMENTS AT THE TAG v0.53, IN (P)'S FORM.

Carried from tools/b797_prints.py ((R408)(2)(ak): "the print reader that reads a wrapped line, the files-differing tool", one tool's two modes
at b797, data/b798_misses.txt (1)), set for (5)'s "BEFORE THE TAG the seat prints the list of files that differ between v0.52 and the commit
to be tagged; where any file that stands at v0.52 differs, other than the list of imports and the print list, no tag is cut". The commit to be
tagged: the act's last commit whose build returned green with no sorry, a3e9409b (dispatch 3, run 48883587118, its ref.txt naming a3e9409b,
its build exit 0, sorry 0). The names: the lines a3e9409b appends to print_targets.txt against v0.52 (1ea46d63), read by git; their axioms
from that run's downloaded axioms file; each declaration's line in the act's new files at a3e9409b (tools/b798_worklist.py NEW_LEAN_FILES).
The tag's peel read at the clone (git for-each-ref) and at the remote (the gated push's capture). Planted controls before the rows in each
mode. No paper's cell is named. The runs' folder is named by its role.

  python -X utf8 -u tools/b798_prints.py differ dry     prints the files-differ bank, writes nothing
  python -X utf8 -u tools/b798_prints.py differ write   writes data/b798_files_differ.txt (whole, by a scratch name moved over it)
  python -X utf8 -u tools/b798_prints.py dry            prints the prints bank, writes nothing (after the tag)
  python -X utf8 -u tools/b798_prints.py write          writes data/b798_axiom_prints.txt (whole, by a scratch name moved over it)
"""
import os
import re
import subprocess
import sys

T = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(T)
D = os.path.join(ROOT, 'data')
sys.path.insert(0, T)
import b798_worklist as K   # noqa: E402

ACT = 'b798'
EF = 'D:/SIDE-explicit-formula'
BASE, BASE_TAG = '1ea46d6390112e8bfd06e9a813bf673c0380b070', 'v0.52'
TIP, TAG, RUN, DISPATCH = 'a3e9409bdcffb2715cc7a56e8a65993da44c6537', 'v0.53', 48883587118, 3
RUN_DIR = 'D:/b798-runs/ef-48883587118/build-module-48883587118'   # ### printed as RUNS/ef-48883587118 (the controls tool's role)
FILES = [p for k, p, _part, _beside in K.NEW_LEAN_FILES if k == EF]
ALLOWED_MODIFIED = ('print_targets.txt', 'SIDEExplicitFormula.lean', 'lakefile.toml', 'lakefile.lean')   # ### the print list and the lists of imports
CAPTURE = os.path.join(D, 'b798_SIDE-explicit-formula_push-b798-tier1b_push_out.txt')
STD = ('propext', 'Classical.choice', 'Quot.sound')
OUT = os.path.join(D, 'b798_axiom_prints.txt')
OUT_DIFF = os.path.join(D, 'b798_files_differ.txt')
NL = '\n'


def git(*a):
    r = subprocess.run(['git', '-C', EF] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode:
        sys.exit('### git %s exit %d -- NOTHING WRITTEN' % (' '.join(a[:2]), r.returncode))
    return r.stdout.replace('\r', '')


def names():
    old = set(git('show', '%s:print_targets.txt' % BASE).split(NL))
    new = [x for x in git('show', '%s:print_targets.txt' % TIP).split(NL) if x.strip()]
    return [x for x in new if x not in old]


def joined(text):
    """### mended forward at b797 by (R401)(2)(w): Lean wraps a long name's list of axioms over lines that open with a space ('... [propext,'
    / ' Classical.choice,' / ' Quot.sound]'); each such entry is joined to its opening line, which keeps its own line number."""
    out = []
    for i, l in enumerate(text.replace('\r', '').split(NL), 1):
        if out and l[:1] == ' ' and out[-1][1].startswith("'") and '[' in out[-1][1] and not out[-1][1].rstrip().endswith(']'):
            out[-1] = (out[-1][0], out[-1][1].rstrip() + ' ' + l.strip())
        else:
            out.append((i, l))
    return out


def axioms_of(text):
    out = {}
    for i, l in joined(text):
        m = re.match(r"^'([^']+)' depends on axioms: \[([^\]]*)\]\s*$", l)
        if m:
            out[m.group(1)] = ([x.strip() for x in m.group(2).split(',') if x.strip()], i)
            continue
        m = re.match(r"^'([^']+)' does not depend on any axioms\s*$", l)
        if m:
            out[m.group(1)] = ([], i)
    return out


def decl_lines(srcs, nms):
    """srcs: {path: text}; the one line in the one file declaring each name, else None."""
    out = {}
    for n in nms:
        short = n.split('Schema.ZQFamily.', 1)[1]
        pat = re.compile(r'^\s*(?:@\[[^\]]*\]\s*)?(?:noncomputable\s+|private\s+|protected\s+)*(?:def|theorem|lemma|structure|abbrev|instance|class|inductive)\s+%s(?=[\s:({\[]|$)'
                         % re.escape(short))
        hit = [(p, i) for p, src in srcs.items() for i, l in enumerate(src.split(NL), 1) if pat.match(l)]
        out[n] = hit[0] if len(hit) == 1 else None
    return out


def rows_of(nms, ax, dl):
    rows, bad = [], []
    for n in nms:
        if n not in ax:
            bad.append((n, 'ABSENT'))
            continue
        prof, ln = ax[n]
        if 'sorryAx' in prof:
            bad.append((n, 'sorryAx'))
        elif not set(prof) <= set(STD):
            bad.append((n, 'OUTSIDE THE THREE'))
        rows.append((n, prof, ln, dl.get(n)))
    return rows, bad


def controls(nms, ax, dl):
    c = []
    ax1 = dict(ax)
    ax1[nms[0]] = (ax[nms[0]][0] + ['sorryAx'], ax[nms[0]][1])
    c.append(('a name printing sorryAx caught', bool(rows_of(nms, ax1, dl)[1])))
    ax2 = dict((k, v) for k, v in ax.items() if k != nms[-1])
    c.append(('a name absent from the axioms file caught', bool(rows_of(nms, ax2, dl)[1])))
    ax3 = dict(ax)
    ax3[nms[1]] = (['Classical.choice', 'Lean.ofReduceBool'], ax[nms[1]][1])
    c.append(('a name outside the three caught', bool(rows_of(nms, ax3, dl)[1])))
    c.append(('the rows as read passed', not rows_of(nms, ax, dl)[1]))
    return c


def differ_rows(st):
    """st: [(status, path)]; returns (rows, refusals): an added file outside the act's list, or a modified or removed file outside the
    print list and the lists of imports, refuses the tag."""
    rows, ref = [], []
    for s, p in st:
        if s == 'A':
            ok = p in FILES
            rows.append((s, p, 'NEW, THE ACT`S LIST' if ok else 'NEW, OUTSIDE THE ACT`S LIST'))
        elif s == 'M':
            ok = p in ALLOWED_MODIFIED
            rows.append((s, p, 'STANDS AT %s, THE PRINT LIST OR THE IMPORTS' % BASE_TAG if ok else 'STANDS AT %s AND DIFFERS' % BASE_TAG))
        else:
            ok = False
            rows.append((s, p, 'STANDS AT %s, STATUS %s' % (BASE_TAG, s)))
        if not ok:
            ref.append(p)
    return rows, ref


def cmd_differ(mode):
    raw = git('diff', '--name-status', '--no-renames', BASE, TIP)
    st = [tuple(l.split('\t', 1)) for l in raw.split(NL) if l.strip()]
    rows, ref = differ_rows(st)
    ctl = [('a file standing at %s edited caught' % BASE_TAG, bool(differ_rows(st + [('M', 'SIDEExplicitFormula/Schema/ZQ/Family.lean')])[1])),
           ('a new file outside the act`s list caught', bool(differ_rows(st + [('A', 'SIDEExplicitFormula/Schema/ZQ/Planted.lean')])[1])),
           ('a removed file caught', bool(differ_rows(st + [('D', 'SIDEExplicitFormula/Schema/ZQ/Lattice.lean')])[1])),
           ('the rows as read passed', not ref)]
    cok = sum(1 for _w, o in ctl if o)
    lines = {}
    for s, p, _w in rows:
        if s == 'A':
            lines[p] = len(git('show', '%s:%s' % (TIP, p)).rstrip(NL).split(NL))
    tip_fam = git('show', '%s:SIDEExplicitFormula/Schema/ZQ/Family.lean' % TIP)
    base_fam = git('show', '%s:SIDEExplicitFormula/Schema/ZQ/Family.lean' % BASE)
    L = ['b798 -- (R408)(5): THE FILES THAT DIFFER BETWEEN %s (%s) AND THE COMMIT TO BE TAGGED %s, PRINTED BEFORE THE TAG (tools/b798_prints.py)'
         % (BASE_TAG, BASE[:8], TIP[:8]), '',
         '### git diff --name-status --no-renames %s %s in SIDE-explicit-formula, read only; the act`s list: tools/b798_worklist.py NEW_LEAN_FILES;'
         % (BASE[:8], TIP[:8]),
         '### a file standing at %s may differ only as the print list or a list of imports ((4)(e), (5)); else no tag is cut.' % BASE_TAG, '',
         '## THE CONTROLS, BEFORE THE ROWS']
    L += ['  %s: %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    L += ['', '## THE FILES']
    for s, p, w in rows:
        L.append('  %s %s -- %s%s' % (s, p, w, (' ; %d lines' % lines[p]) if p in lines else ''))
    L += ['', '## THE COUNT: files differing %d ; new %d, of the act`s list %d of %d ; standing at %s and differing %d, the print list or the imports %d ; '
          'refusing the tag %d%s ; the new files` lines %d (the plan 1004) ; Family.lean at %s equal to %s: %s ; CONTROLS %d OF %d AS WANTED'
          % (len(rows), sum(1 for r in rows if r[0] == 'A'), sum(1 for r in rows if r[0] == 'A' and r[1] in FILES), len(FILES), BASE_TAG,
             sum(1 for r in rows if r[0] != 'A'), sum(1 for r in rows if r[0] == 'M' and r[1] in ALLOWED_MODIFIED), len(ref),
             (' (%s)' % ', '.join(ref)) if ref else '', sum(lines.values()), TIP[:8], BASE_TAG, 'YES' if tip_fam == base_fam else 'NO', cok, len(ctl)),
          '## THE VERDICT: %s' % ('THE TAG MAY BE CUT AT %s BY (5)' % TIP[:8] if not ref and tip_fam == base_fam and cok == len(ctl)
                                  else 'NO TAG IS CUT: A FILE STANDING AT %s DIFFERS OR A CONTROL FAILED' % BASE_TAG)]
    t = NL.join(L) + NL
    print(t)
    if cok != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if mode == 'write':
        tmp = OUT_DIFF + '.part'
        with open(tmp, 'w', encoding='utf-8', newline='') as f:
            f.write(t)
        os.replace(tmp, OUT_DIFF)
        print('WROTE data/b798_files_differ.txt', len(L), 'lines')


def main():
    a = sys.argv[1:]
    if a[:1] == ['differ'] and len(a) == 2 and a[1] in ('dry', 'write'):
        return cmd_differ(a[1])
    mode = a[0] if a else ''
    if mode not in ('dry', 'write') or len(a) != 1:
        sys.exit(__doc__)
    ref = open(os.path.join(RUN_DIR, 'ref.txt'), encoding='utf-8').read()
    if TIP not in ref:
        sys.exit('### THE RUN`S ref.txt DOES NOT NAME %s -- NOTHING WRITTEN' % TIP[:8])
    exit_ = open(os.path.join(RUN_DIR, 'build_exit.txt'), encoding='utf-8').read().strip()
    axt = open(os.path.join(RUN_DIR, 'axioms.txt'), encoding='utf-8').read()
    nms = names()
    ax = axioms_of(axt)
    srcs = dict((p, git('show', '%s:%s' % (TIP, p))) for p in FILES)
    dl = decl_lines(srcs, nms)
    ctl = controls(nms, ax, dl)
    rows, bad = rows_of(nms, ax, dl)
    loc = git('for-each-ref', '--format=%(objectname) %(*objectname)', 'refs/tags/%s' % TAG).split()
    cap = open(CAPTURE, encoding='utf-8').read().replace('\r', '')
    pk = re.findall(r'(?m)^push_gated: tag %s peeled local ([0-9a-f]{40}) remote ([0-9a-f]{40})\s*$' % re.escape(TAG), cap)
    tag_ok = len(loc) == 2 and loc[1] == TIP and bool(pk) and all(x == y == TIP for x, y in pk)
    within = sum(1 for _n, p, _l, _d in rows if p and set(p) <= set(STD))
    none_ = sum(1 for _n, p, _l, _d in rows if not p)
    nodecl = [n for n, _p, _l, d in rows if d is None]
    cok = sum(1 for _w, o in ctl if o)
    L = ['b798 -- (R408)(5): THE PRINTS OF THE ACT`S STATEMENTS AT THE TAG %s, IN (P)`S FORM (tools/b798_prints.py)' % TAG, '',
         '### the names: the %d lines %s appends to print_targets.txt against %s (%s; git, read only); their axioms from the prints run`s axioms file'
         % (len(nms), TIP[:8], BASE_TAG, BASE[:8]),
         '### (dispatch %d, run %d, RUNS/ef-%d, its ref.txt naming %s, its build exit %s; data/b798_dispatch_rows.json); each declaration`s line'
         % (DISPATCH, RUN, RUN, TIP[:8], exit_),
         '### in the act`s new files at %s. No paper`s cell is named at this act ((7)).' % TIP[:8], '',
         '## THE CONTROLS, BEFORE THE ROWS']
    L += ['  %s: %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    L += ['', '## SIDE-explicit-formula, the tag %s (object %s, peeled %s at the clone; at the remote %s)'
          % (TAG, (loc[0] if loc else 'NONE')[:8], (loc[1] if len(loc) == 2 else 'NONE')[:8], ', '.join(y[:8] for _x, y in pk) or 'NOT READ'),
          '  THE ACT`S STATEMENTS OF (4)(a) TO (4)(d)']
    for n, p, ln, d in rows:
        L.append('    %s: axioms %s, SIDE-explicit-formula at %s, run %d; read at %s :%s ; axioms file :%d'
                 % (n, ('[%s]' % ', '.join(p)) if p else 'none', TIP[:8], RUN, d[0] if d else '?', d[1] if d else '?', ln))
    for n, why in bad:
        L.append('    %s: %s' % (n, why))
    L += ['', '## THE COUNT: names %d ; printed %d ; within [propext, Classical.choice, Quot.sound] %d ; none %d ; outside or sorryAx %d ; absent %d ; '
          'declaration line not read %d ; the tag %s peeled %s at the clone and at the remote: %s ; CONTROLS %d OF %d AS WANTED'
          % (len(nms), len(rows), within, none_, sum(1 for _n, w in bad if w != 'ABSENT'), sum(1 for _n, w in bad if w == 'ABSENT'), len(nodecl),
             TAG, TIP[:8], 'YES' if tag_ok else 'NO', cok, len(ctl))]
    t = NL.join(L) + NL
    print(t)
    if nodecl:
        print('### DECLARATION LINES NOT READ:', nodecl)
    if cok != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if mode == 'write':
        tmp = OUT + '.part'
        with open(tmp, 'w', encoding='utf-8', newline='') as f:
            f.write(t)
        os.replace(tmp, OUT)
        print('WROTE data/b798_axiom_prints.txt', len(L), 'lines')


if __name__ == '__main__':
    main()
