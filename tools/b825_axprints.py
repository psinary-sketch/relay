# -*- coding: utf-8 -*-
"""tools/b825_axprints.py -- (R435)(5)(iii), (vi), N3: THE PRINTS TAKEN BY NAME FROM THE RUN FROM SOURCE AND READ BEFORE THE TAG, one line
for each name in the form of data/b808_axiom_prints.txt, read from the run's own axioms file ("each new theorem of a group that compiled is
in the print list, the seat reads the axioms file for each name by (2)(dm), and one line is banked for each in the form of
data/b808_axiom_prints.txt"; (vi): "A name that prints an axiom beyond the standard three, or sorryAx: no tag is cut on that commit").
Carried from tools/b808_axprints.py by (R435)(2)(dm) ("the prints tool that takes its targets by name and reads the axioms file for each");
its parsing (joined, axioms_of, decl_lines, rows_of, closure_of) unchanged -- joined reads a long entry wrapped over several lines as one
(data/b809_misses.txt (1), (2)(dm)); the base v0.61 (9644ae03), the target field23_rhs_fam, the act b825, the runs folder
D:/b825-runs, the declarations read in the act's new files (Schema/Field23/*.lean). THE TAG IS NOT CUT BEFORE THIS BANK IS READ
((5)(iii), data/b808_defects.txt (g)).

THE NAMES: the lines the commit appends to print_targets.txt against v0.61, the target of [T](2) among them. THE RUN: the run from source
of (5)(ii), its ref.txt naming the commit, its build exit read. Where the axioms file stops before a name, the stop is printed. THE CLOSURE
of the same run is read as a control beside the file (the two equal on every name both hold), not in its place.

  dry <run> <sha>       print the bank; nothing written
  write <run> <sha>     the same, written to data/b825_axiom_prints.txt where every control reads as wanted
"""
import gzip
import io
import json
import os
import re
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
T = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(os.path.dirname(T), 'data')
EF = 'D:/SIDE-explicit-formula'
BASE, BASE_TAG = '9644ae03b890f46a8bc8e8ca2a0e05c6e2dc4abf', 'v0.61'
TARGET = 'SIDEExplicitFormula.Schema.Field23.field23_rhs_fam'
C = 'SIDEExplicitFormula/Schema/Field23/'
STD = ('propext', 'Classical.choice', 'Quot.sound')
OUT = os.path.join(D, 'b825_axiom_prints.txt')
RUNS = 'D:/b825-runs'
NL = '\n'


def git(*a):
    r = subprocess.run(['git', '-C', EF] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode:
        sys.exit('### git %s exit %d -- NOTHING WRITTEN' % (' '.join(a[:2]), r.returncode))
    return r.stdout.replace('\r', '')


def appended(old, new):
    o = set(git('show', '%s:print_targets.txt' % old).split(NL))
    return [x.strip() for x in git('show', '%s:print_targets.txt' % new).split(NL) if x.strip() and x not in o]


def joined(text):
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
    out = {}
    for n in nms:
        short = n.split('Schema.Field23.', 1)[1] if 'Schema.Field23.' in n else n.rsplit('.', 1)[-1]   # ### b825: the act's names stand under Schema.Field23 (b813's under Schema.ZQFamily), mended after its first dry stopped on the split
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


def closure_of(run_dir):
    out = {}
    p = os.path.join(run_dir, 'closure.jsonl.gz')
    if not os.path.exists(p):
        return out
    with gzip.open(p, 'rt', encoding='utf-8') as f:
        for i, line in enumerate(f, 1):
            r = json.loads(line)
            if 'n' in r:
                out[r['n']] = (sorted(r.get('a', [])), i)
    return out


def main():
    a = sys.argv[1:]
    if len(a) != 3 or a[0] not in ('dry', 'write'):
        sys.exit(__doc__)
    mode, run, tip = a[0], int(a[1]), git('rev-parse', a[2]).strip()
    run_dir = '%s/ef-%d/build-module-%d' % (RUNS, run, run)
    rows_d = json.load(io.open(os.path.join(D, 'b825_dispatch_rows.json'), encoding='utf-8'))
    disp = [r for r in rows_d if r.get('kind') == 'dispatch' and r.get('run') == run]
    if len(disp) != 1 or disp[0].get('sha') != tip:
        sys.exit('### RUN %d IS NOT ONE DISPATCH OF THIS ACT AT %s -- NOTHING WRITTEN' % (run, tip[:8]))
    ref = io.open(os.path.join(run_dir, 'ref.txt'), encoding='utf-8').read()
    if tip not in ref:
        sys.exit('### THE RUN`S ref.txt DOES NOT NAME %s -- NOTHING WRITTEN' % tip[:8])
    exit_ = io.open(os.path.join(run_dir, 'build_exit.txt'), encoding='utf-8').read().strip()
    axt = io.open(os.path.join(run_dir, 'axioms.txt'), encoding='utf-8').read()
    new = appended(BASE, tip)
    nms = list(dict.fromkeys(new + [TARGET]))
    ax = axioms_of(axt)
    files = [p for p in git('ls-tree', '-r', '--name-only', tip, C).split(NL) if p.endswith('.lean')]
    srcs = dict((p, git('show', '%s:%s' % (tip, p))) for p in files)
    dl = decl_lines(srcs, nms)
    rows, bad = rows_of(nms, ax, dl)
    clo = closure_of(run_dir)
    both = [n for n in nms if n in ax and n in clo]
    agree = all(sorted(ax[n][0]) == clo[n][0] for n in both)
    ctl = []
    ax1 = dict(ax)
    if nms[0] in ax1:
        ax1[nms[0]] = (ax1[nms[0]][0] + ['sorryAx'], ax1[nms[0]][1])
    ctl.append(('a name printing sorryAx caught', bool(rows_of(nms, ax1, dl)[1])))
    ctl.append(('a name absent from the axioms file caught', bool(rows_of(nms, dict((k, v) for k, v in ax.items() if k != nms[-1]), dl)[1])))
    ax3 = dict(ax)
    if nms[1] in ax3:
        ax3[nms[1]] = (['Classical.choice', 'Lean.ofReduceBool'], ax3[nms[1]][1])
    ctl.append(('a name outside the three caught', bool(rows_of(nms, ax3, dl)[1])))
    ctl.append(('the rows as read passed', not bad))
    ctl.append(('the closure of the same run equal to the axioms file on every name both hold (%d of %d)' % (len(both), len(nms)), bool(both) and agree))
    ctl.append(('the target of [T](2) among the names appended', TARGET in new))
    stop = [(i, l) for i, l in enumerate(axt.replace('\r', '').split(NL), 1) if 'maximum number of errors' in l]
    errs = sum(1 for l in axt.split(NL) if ': error' in l)
    cok = sum(1 for _w, o in ctl if o)
    within = sum(1 for _n, p, _l, _d in rows if set(p) <= set(STD))
    nodecl = [n for n, _p, _l, d in rows if d is None]
    L = ['b825 -- (R435)(5)(iii): THE PRINTS TAKEN BY NAME FROM THE RUN FROM SOURCE AT THE COMMIT TO BE TAGGED, READ BEFORE THE TAG, IN THE FORM OF data/b808_axiom_prints.txt (tools/b825_axprints.py)', '',
         '### the names: the %d lines %s appends to print_targets.txt against %s (%s), [T](2)`s field23_rhs_fam among them'
         % (len(new), tip[:8], BASE_TAG, BASE[:8]),
         '### (git, read only); the run from source: dispatch %d, run %d, RUNS/ef-%d, its ref.txt naming %s, its build'
         % (disp[0]['n'], run, run, tip[:8]),
         '### exit %s, its targets the print list`s own modules (data/b825_dispatch_rows.json); each declaration`s line in the act`s files at %s. The'
         % (exit_, tip[:8]),
         '### closure of the same run is a control beside the axioms file, not in its place. No tag is cut before this bank is read ((5)(iii)).', '',
         '## THE CONTROLS, BEFORE THE ROWS']
    L += ['  %s: %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    L += ['', '## SIDE-explicit-formula at %s, the commit to be tagged' % tip[:8],
          '  the axioms file: names printed %d ; error lines %d ; the print stopped: %s'
          % (len(ax), errs, ('axioms.txt :%d "%s"' % (stop[0][0], stop[0][1].strip())) if stop else 'NO (no maxErrors line)'),
          '  THE ACT`S NEW NAMES, THE TARGET OF [T](2) AMONG THEM']
    for n, p, ln, d in rows:
        L.append('    %s: axioms %s, SIDE-explicit-formula at %s, run %d; read at %s :%s ; axioms file :%d'
                 % (n, ('[%s]' % ', '.join(p)) if p else 'none', tip[:8], run, d[0] if d else '?', d[1] if d else '?', ln))
    for n, why in bad:
        L.append('    %s: %s' % (n, why))
    L += ['', '## THE COUNT: names %d (new %d, the target %s) ; printed %d ; within [propext, Classical.choice, Quot.sound] %d ; outside or sorryAx %d ; '
          'absent %d ; declaration line not read %d ; CONTROLS %d OF %d AS WANTED'
          % (len(nms), len(new), 'AMONG THEM' if TARGET in new else 'ADDED', len(rows), within, sum(1 for _n, w in bad if w != 'ABSENT'), sum(1 for _n, w in bad if w == 'ABSENT'),
             len(nodecl), cok, len(ctl)),
          '## THE READING: %s' % ('every name printed within the three, none sorryAx: (5)(iv)`s condition on the prints holds at %s' % tip[:8]
                                  if not bad and cok == len(ctl) else 'A NAME ABSENT, OUTSIDE THE THREE OR sorryAx, OR A CONTROL, AT %s: BY (5)(vi) NO TAG IS CUT ON THAT COMMIT' % tip[:8])]
    t = NL.join(L) + NL
    print(t)
    if nodecl:
        print('### DECLARATION LINES NOT READ:', nodecl)
    if cok != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if mode == 'write':
        with io.open(OUT, 'x', encoding='utf-8', newline='\n') as f:
            f.write(t)
        print('WROTE data/b825_axiom_prints.txt', len(L), 'lines')


if __name__ == '__main__':
    main()
