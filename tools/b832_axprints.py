# -*- coding: utf-8 -*-
"""tools/b832_axprints.py -- (R442)(4)(iii), THE PRINTS TAKEN BY NAME FROM THE RUN FROM SOURCE at the commit to be tagged, READ BEFORE THE
TAG IS CUT: carried at b832 from tools/b831_axprints.py by (R442)(2)(eh) (scratch mk_ax832.py): the 120 names that b831's bank of prints
lists (a control reads them equal to data/b831_axiom_prints.txt's names), each read in the run's own axioms file, one line each in the form
of b825's bank of prints; the run the one dispatch of this act, the restore off; b831's 26 kept marked [b831]. b831's text follows.
tools/b831_axprints.py -- (R441)(5), the prints by name, carried at b831 from tools/b830_axprints.py (scratch
mk_ax831.py), the act b831, the runs folder D:/b831-runs, this act`s names those appended against 8ba2ccd0 (the head b830 left), the
names 120 (b829`s 59, b830`s 35, this act`s 26). b830`s text follows. (R440)(5)(iii): THE PRINTS TAKEN BY NAME FROM THE LAST GREEN DISPATCH, one line for each name in the form of
b825's bank of prints, read from the run's own axioms file ("THE PRINTS ARE TAKEN BY NAME from the last green dispatch: each new theorem is
in the print list, the seat reads the axioms file for each name, and one line is banked for each in the form of b825's bank of prints. A name
that prints an axiom beyond the standard three, or sorryAx: the print's own line is in the closing, and the row goes to the navigator").
Carried from tools/b829_axprints.py at b830 ((R440)(5)(iii), the close`s tools carried under the act`s name), itself b825`s carried;
its parsing (joined, axioms_of, decl_lines, rows_of, closure_of) unchanged -- joined reads a long entry wrapped over several lines as one
(data/b809_misses.txt (1)); the base v0.62 (ec8ac850), no one target (the act's names are its four groups' theorems), the act b830, the
runs folder D:/b830-runs, the declarations read in the files of Schema/Field23/Psi/*.lean (b829's four and this act's four). NO TAG IS CUT AT THIS ACT ((5)(iv)).

THE NAMES: the lines the commit appends to print_targets.txt against v0.62 (b829's 59 and this act's 35; this act's read apart as
those appended against dc7a3fed, the head b829 left). THE RUN: the last green dispatch of the branch of the build
(the restore on; no run from source is sent at this act, (5)(iv)), its ref.txt naming the commit, its build exit read. Where the axioms file stops before a name, the stop is printed. THE CLOSURE
of the same run is read as a control beside the file (the two equal on every name both hold), not in its place.

  dry <run> <sha>       print the bank; nothing written
  write <run> <sha>     the same, written to data/b832_axiom_prints.txt where every control reads as wanted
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
BASE, BASE_TAG = 'ec8ac850ff05ff28e3fd72fe0117118baee8d10b', 'v0.62'
TARGET = None   # ### b829: no one target; the names are the act's own
C = 'SIDEExplicitFormula/Schema/Field23/Psi/'
STD = ('propext', 'Classical.choice', 'Quot.sound')
OUT = os.path.join(D, 'b832_axiom_prints.txt')
B831_BANK = os.path.join(D, 'b831_axiom_prints.txt')   # ### (R442)(4)(iii): the 120 names b831's bank of prints lists
RUNS = 'D:/b832-runs'
B829_HEAD = '8ba2ccd0'   # ### b831: the head b830 left; this act's names are those appended against it (the name kept, its value the last act's head)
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
    rows_d = json.load(io.open(os.path.join(D, 'b832_dispatch_rows.json'), encoding='utf-8'))
    disp = [r for r in rows_d if r.get('kind') == 'dispatch' and r.get('run') == run]
    if len(disp) != 1 or disp[0].get('sha') != tip:
        sys.exit('### RUN %d IS NOT ONE DISPATCH OF THIS ACT AT %s -- NOTHING WRITTEN' % (run, tip[:8]))
    ref = io.open(os.path.join(run_dir, 'ref.txt'), encoding='utf-8').read()
    if tip not in ref:
        sys.exit('### THE RUN`S ref.txt DOES NOT NAME %s -- NOTHING WRITTEN' % tip[:8])
    exit_ = io.open(os.path.join(run_dir, 'build_exit.txt'), encoding='utf-8').read().strip()
    axt = io.open(os.path.join(run_dir, 'axioms.txt'), encoding='utf-8').read()
    new = appended(BASE, tip)
    nms = list(dict.fromkeys(new))
    own = appended(B829_HEAD, tip)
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
    ctl.append(('the 120 names appended against v0.62, each once', len(new) == 120 and len(set(new)) == 120))
    ctl.append(('b831`s 26 names appended against %s, each once, each among the 120' % B829_HEAD, len(own) == 26 and len(set(own)) == 26 and set(own) <= set(new)))
    b831n = [m.group(1) for m in re.finditer(r'(?m)^    (\S+?)(?: \[b831\])?: axioms ', io.open(B831_BANK, encoding='utf-8').read())]
    ctl.append(('the 120 names the same as b831`s bank of prints lists (%d there), each once' % len(b831n), len(b831n) == 120 and set(b831n) == set(nms) and len(nms) == 120))
    stop = [(i, l) for i, l in enumerate(axt.replace('\r', '').split(NL), 1) if 'maximum number of errors' in l]
    errs = sum(1 for l in axt.split(NL) if ': error' in l)
    cok = sum(1 for _w, o in ctl if o)
    within = sum(1 for _n, p, _l, _d in rows if set(p) <= set(STD))
    nodecl = [n for n, _p, _l, d in rows if d is None]
    L = ['b832 -- (R442)(4)(iii): THE PRINTS TAKEN BY NAME FROM THE RUN FROM SOURCE AT THE COMMIT TO BE TAGGED, THE HEAD OF THE BRANCH OF THE BUILD, IN THE FORM OF b825`S BANK OF PRINTS (tools/b832_axprints.py)', '',
         '### the names: the %d lines %s appends to print_targets.txt against %s (%s), b829`s 59, b830`s 35 and b831`s 26 (those appended against 8ba2ccd0), the 120 of b831`s bank of prints'
         % (len(new), tip[:8], BASE_TAG, BASE[:8]),
         '### (git, read only); the run from source: dispatch %d, run %d, RUNS/ef-%d, its ref.txt naming %s, its build'
         % (disp[0]['n'], run, run, tip[:8]),
         '### exit %s, its targets the print list`s own modules (data/b832_dispatch_rows.json); each declaration`s line in the build`s files at %s. The'
         % (exit_, tip[:8]),
         '### closure of the same run is a control beside the axioms file, not in its place. Read before the tag is cut ((4)(iii)).', '',
         '## THE CONTROLS, BEFORE THE ROWS']
    L += ['  %s: %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    L += ['', '## SIDE-explicit-formula at %s, the head of push-b829-psi' % tip[:8],
          '  the axioms file: names printed %d ; error lines %d ; the print stopped: %s'
          % (len(ax), errs, ('axioms.txt :%d "%s"' % (stop[0][0], stop[0][1].strip())) if stop else 'NO (no maxErrors line)'),
          '  THE BUILD`S NAMES']
    for n, p, ln, d in rows:
        L.append('    %s%s: axioms %s, SIDE-explicit-formula at %s, run %d; read at %s :%s ; axioms file :%d'
                 % (n, ' [b831]' if n in own else '', ('[%s]' % ', '.join(p)) if p else 'none', tip[:8], run, d[0] if d else '?', d[1] if d else '?', ln))
    for n, why in bad:
        L.append('    %s: %s' % (n, why))
    L += ['', '## THE COUNT: names %d (new %d, b831`s %d, the target %s) ; printed %d ; within [propext, Classical.choice, Quot.sound] %d ; outside or sorryAx %d ; '
          'absent %d ; declaration line not read %d ; CONTROLS %d OF %d AS WANTED'
          % (len(nms), len(new), len(own), 'NONE (no one target at this act)', len(rows), within, sum(1 for _n, w in bad if w != 'ABSENT'), sum(1 for _n, w in bad if w == 'ABSENT'),
             len(nodecl), cok, len(ctl)),
          '## THE READING: %s' % ('every name printed within the three, none sorryAx, at %s' % tip[:8]
                                  if not bad and cok == len(ctl) else 'A NAME ABSENT, OUTSIDE THE THREE OR sorryAx, OR A CONTROL, AT %s: BY (4)(vi) NO TAG IS CUT, THE PRINT`S OWN LINE IS IN THE CLOSING AND THE ROW GOES TO THE NAVIGATOR' % tip[:8])]
    t = NL.join(L) + NL
    print(t)
    if nodecl:
        print('### DECLARATION LINES NOT READ:', nodecl)
    if cok != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if mode == 'write':
        with io.open(OUT, 'x', encoding='utf-8', newline='\n') as f:
            f.write(t)
        print('WROTE data/b832_axiom_prints.txt', len(L), 'lines')


if __name__ == '__main__':
    main()
