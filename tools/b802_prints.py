# -*- coding: utf-8 -*-
"""b802_prints.py -- (R412)(5): THE FILES THAT DIFFER FROM v0.55, AND THE PRINTS OF THE ACT'S STATEMENTS AT THE TAG v0.56, IN (P)'S FORM.

Carried from tools/b802_prints.py ((R412)(2): "the one tool that prints the names and lists the files differing"), b802's as it stands, set
for (5)'s "the files differing from v0.55 printed first", the tag cut where the group of (4)(d) has compiled. The commit to be tagged: the act's
last commit, 2979048e, the print list's (dispatch 7, run 49015753030, the prints, its ref.txt naming 2979048e), over 36f4ff4e where (4)(d)
compiled (dispatch 6, run 49014610110, exit 0, sorry 0). The names: the lines 2979048e appends to print_targets.txt against v0.55 (58d5eef0),
read by git; their axioms from that run's downloaded axioms file; each declaration's line in the act's new files at 2979048e
(tools/b802_worklist.py NEW_LEAN_FILES). The tag's peel read at the clone (git for-each-ref) and at the remote (the gated push's capture).
Planted controls before the rows in each mode. No paper's cell is named. The runs' folder is named by its role.

  python -X utf8 -u tools/b802_prints.py differ dry     prints the files-differ bank, writes nothing
  python -X utf8 -u tools/b802_prints.py differ write   writes data/b802_files_differ.txt (whole, by a scratch name moved over it)
  python -X utf8 -u tools/b802_prints.py dry            prints the prints bank, writes nothing (after the tag)
  python -X utf8 -u tools/b802_prints.py write          writes data/b802_axiom_prints.txt (whole, by a scratch name moved over it)
"""
import os
import re
import subprocess
import sys

T = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(T)
D = os.path.join(ROOT, 'data')
sys.path.insert(0, T)
import b802_worklist as K   # noqa: E402

ACT = 'b802'
EF = 'D:/SIDE-explicit-formula'
BASE, BASE_TAG = '58d5eef0692b9fe374a71d9bd2e291c539e5ca8d', 'v0.55'
TIP, TAG, RUN, DISPATCH = '2979048e55c873fde4797719f5acb7eddafbe452', 'v0.56', 49015753030, 7
RUN_DIR = 'D:/b802-runs/ef-49015753030/build-module-49015753030'   # ### printed as RUNS/ef-49015753030 (the controls tool's role)
FILES = [p for k, p, _part, _beside in K.NEW_LEAN_FILES if k == EF]
ALLOWED_MODIFIED = ('print_targets.txt', 'SIDEExplicitFormula.lean', 'lakefile.toml', 'lakefile.lean')   # ### the print list and the lists of imports
CAPTURE = os.path.join(D, 'b802_SIDE-explicit-formula_push-b802-tier1e_push_out.txt')
STD = ('propext', 'Classical.choice', 'Quot.sound')
OUT = os.path.join(D, 'b802_axiom_prints.txt')
OUT_DIFF = os.path.join(D, 'b802_files_differ.txt')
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


def closure_of():
    """### b802 mend forward: the prints run's closure records, {name: (sorted axioms, the record's place)} (closure.jsonl.gz, read only)."""
    import gzip
    import json
    out = {}
    with gzip.open(os.path.join(RUN_DIR, 'closure.jsonl.gz'), 'rt', encoding='utf-8') as f:
        for i, line in enumerate(f, 1):
            r = json.loads(line)
            if 'n' in r:
                out[r['n']] = (sorted(r.get('a', [])), i)
    return out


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
    L = ['b802 -- (R412)(5): THE FILES THAT DIFFER BETWEEN %s (%s) AND THE COMMIT TO BE TAGGED %s, PRINTED BEFORE THE TAG (tools/b802_prints.py)'
         % (BASE_TAG, BASE[:8], TIP[:8]), '',
         '### git diff --name-status --no-renames %s %s in SIDE-explicit-formula, read only; the act`s list: tools/b802_worklist.py NEW_LEAN_FILES;'
         % (BASE[:8], TIP[:8]),
         '### a file standing at %s may differ only as the print list or a list of imports ((4)(d), (5)); else no tag is cut.' % BASE_TAG, '',
         '## THE CONTROLS, BEFORE THE ROWS']
    L += ['  %s: %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    L += ['', '## THE FILES']
    for s, p, w in rows:
        L.append('  %s %s -- %s%s' % (s, p, w, (' ; %d lines' % lines[p]) if p in lines else ''))
    L += ['', '## THE COUNT: files differing %d ; new %d, of the act`s list %d of %d ; standing at %s and differing %d, the print list or the imports %d ; '
          'refusing the tag %d%s ; the new files` lines %d ; Family.lean at %s equal to %s: %s ; CONTROLS %d OF %d AS WANTED'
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
        print('WROTE data/b802_files_differ.txt', len(L), 'lines')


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
    # ### b802 mend forward (events (29), defect (k)): the axioms file of the prints run reaches none of the act's names (Lean's maxErrors);
    # ### the rows FROM THE AXIOMS FILE are printed as read (each ABSENT, the cause read in the run's own files), and the SECOND READING, the
    # ### closure of the same run (Lean.collectAxioms, CircuitClosure.lean :11), is printed beside them under its own name, with the planted
    # ### controls run over it (where the rows pass) and its agreement with the axioms file on every name the file printed as a control.
    rows_f, bad_f = rows_of(nms, ax, dl)
    clo = closure_of()
    agree = lambda a_: bool(a_) and all(n in clo and sorted(clo[n][0]) == sorted(p) for n, (p, _l) in a_.items())
    planted = dict(ax)
    if planted:
        k0 = sorted(planted)[0]
        planted[k0] = (planted[k0][0] + ['sorryAx'], planted[k0][1])
    ctl = controls(nms, clo, dl) + [('the closure equal to the axioms file on every name the file printed (%d)' % len(ax), agree(ax)),
                                    ('a printed name planted unequal to its closure caught', not agree(planted))]
    rows, bad = rows_of(nms, clo, dl)
    axl = open(os.path.join(RUN_DIR, 'Axioms.lean'), encoding='utf-8').read().replace('\r', '').split(NL)
    first = next((i for i, l in enumerate(axl, 1) if l.strip() == '#print axioms %s' % nms[0]), None)
    stop = [(i, l) for i, l in enumerate(axt.replace('\r', '').split(NL), 1) if 'maximum number of errors' in l]
    imports = [l for l in axl if l.startswith('import ')]
    loc = git('for-each-ref', '--format=%(objectname) %(*objectname)', 'refs/tags/%s' % TAG).split()
    cap = open(CAPTURE, encoding='utf-8').read().replace('\r', '')
    pk = re.findall(r'(?m)^push_gated: tag %s peeled local ([0-9a-f]{40}) remote ([0-9a-f]{40})\s*$' % re.escape(TAG), cap)
    tag_ok = len(loc) == 2 and loc[1] == TIP and bool(pk) and all(x == y == TIP for x, y in pk)
    within = sum(1 for _n, p, _l, _d in rows if p and set(p) <= set(STD))
    none_ = sum(1 for _n, p, _l, _d in rows if not p)
    nodecl = [n for n, _p, _l, d in rows if d is None]
    cok = sum(1 for _w, o in ctl if o)
    absent_f = sum(1 for _n, w in bad_f if w == 'ABSENT')
    L = ['b802 -- (R412)(5): THE PRINTS OF THE ACT`S STATEMENTS AT THE TAG %s, IN (P)`S FORM, AND THE SECOND READING OF THE SAME RUN (tools/b802_prints.py)' % TAG, '',
         '### the names: the %d lines %s appends to print_targets.txt against %s (%s; git, read only); the prints run: dispatch %d, run %d,'
         % (len(nms), TIP[:8], BASE_TAG, BASE[:8], DISPATCH, RUN),
         '### RUNS/ef-%d, its ref.txt naming %s, its build exit %s (data/b802_dispatch_rows.json); each declaration`s line in the act`s new files'
         % (RUN, TIP[:8], exit_),
         '### at %s. THE FIRST READING is the run`s axioms file (b799`s form); THE SECOND READING is the same run`s closure (closure.jsonl.gz,' % TIP[:8],
         '### Lean.collectAxioms, the traversal #print axioms makes; its line is the record`s place in the file), printed beside the first under its',
         '### own name, not in its place. No paper`s cell is named at this act.', '',
         '## THE CONTROLS, BEFORE THE ROWS (run over the second reading, where the rows pass; and the two readings against each other)']
    L += ['  %s: %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    L += ['', '## SIDE-explicit-formula, the tag %s (object %s, peeled %s at the clone; at the remote %s)'
          % (TAG, (loc[0] if loc else 'NONE')[:8], (loc[1] if len(loc) == 2 else 'NONE')[:8], ', '.join(y[:8] for _x, y in pk) or 'NOT READ'),
          '  THE FIRST READING, THE AXIOMS FILE: the act`s names printed %d of %d ; absent %d' % (len(nms) - len(bad_f), len(nms), absent_f),
          '    the print file`s imports: %s ; the act`s first name at Axioms.lean :%s ; the print stopped: %s'
          % (', '.join(l[7:] for l in imports), first if first else '?',
             ('axioms.txt :%d "%s"' % (stop[0][0], stop[0][1].strip())) if stop else 'NO STOP LINE READ'),
          '    the axioms file printed %d names, each also in the second reading (the control above)' % len(ax)]
    for n, why in bad_f:
        L.append('    %s: %s' % (n, why))
    L += ['  THE SECOND READING, THE CLOSURE OF THE SAME RUN: THE ACT`S STATEMENTS OF (4)(a) TO (4)(d)']
    for n, p, ln, d in rows:
        L.append('    %s: axioms %s, SIDE-explicit-formula at %s, run %d; read at %s :%s ; closure record %d'
                 % (n, ('[%s]' % ', '.join(p)) if p else 'none', TIP[:8], RUN, d[0] if d else '?', d[1] if d else '?', ln))
    for n, why in bad:
        L.append('    %s: %s' % (n, why))
    L += ['', '## THE COUNT: names %d ; THE AXIOMS FILE printed %d, absent %d ; THE CLOSURE read %d, within [propext, Classical.choice, Quot.sound] %d, '
          'none %d, outside or sorryAx %d, absent %d ; declaration line not read %d ; the tag %s peeled %s at the clone and at the remote: %s ; '
          'CONTROLS %d OF %d AS WANTED'
          % (len(nms), len(nms) - len(bad_f), absent_f, len(rows), within, none_, sum(1 for _n, w in bad if w != 'ABSENT'),
             sum(1 for _n, w in bad if w == 'ABSENT'), len(nodecl), TAG, TIP[:8], 'YES' if tag_ok else 'NO', cok, len(ctl)),
          '## THE READING: the prints of (5) in b799`s form NOT OBTAINED for the act`s names (the axioms file stopped before them); by the second '
          'reading, %d of %d within the three' % (within, len(nms))]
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
        print('WROTE data/b802_axiom_prints.txt', len(L), 'lines')


if __name__ == '__main__':
    main()
