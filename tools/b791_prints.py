# -*- coding: utf-8 -*-
"""b791_prints.py -- (R401)(5), (6): THE PRINTS OF THE ACT'S STATEMENTS AT THE TAG v0.50, IN (P)'S FORM.

Each statement of (4)(c) that compiled is added to SIDE-explicit-formula's print targets (the lines a0202fa4 appends to print_targets.txt
against 6bd94cbf, read by git) and printed at the tag of (5): its axioms read from the prints run's downloaded axioms file (dispatch 2, run
48388098450, its ref.txt naming a0202fa4), each name with its declaration's line in SIDEExplicitFormula/Schema/ZQ/Family.lean at a0202fa4.
The tag's peel read at the clone (git for-each-ref) and at the remote (the gated push's capture, data/b791_SIDE-explicit-formula_
push-b791-family_push_out.txt). Four planted controls before the rows: a name printing sorryAx caught; a name absent from the axioms file
caught; a name outside the three caught; the rows as read passed. No paper's cell is named ((6)). The runs' folder is named by its role.

  python -X utf8 -u tools/b791_prints.py dry     prints the bank, writes nothing
  python -X utf8 -u tools/b791_prints.py write   writes data/b791_axiom_prints.txt (whole, by a scratch name moved over it)
"""
import os
import re
import subprocess
import sys

T = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(T)
D = os.path.join(ROOT, 'data')
sys.path.insert(0, T)
import b791_worklist as K   # noqa: E402

ACT = 'b791'
EF = 'D:/SIDE-explicit-formula'
BASE, TIP, TAG, RUN = '6bd94cbf', 'a0202fa4e4820da50a656eab64db6a046ea8f87c', 'v0.50', 48388098450
RUN_DIR = 'D:/b791-runs/ef-48388098450/build-module-48388098450'   # ### printed as RUNS/ef-48388098450 (the controls tool's role)
FILE = 'SIDEExplicitFormula/Schema/ZQ/Family.lean'
CAPTURE = os.path.join(D, 'b791_SIDE-explicit-formula_push-b791-family_push_out.txt')
STD = ('propext', 'Classical.choice', 'Quot.sound')
OUT = os.path.join(D, 'b791_axiom_prints.txt')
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


def axioms_of(text):
    out = {}
    for i, l in enumerate(text.replace('\r', '').split(NL), 1):
        m = re.match(r"^'([^']+)' depends on axioms: \[([^\]]*)\]\s*$", l)
        if m:
            out[m.group(1)] = ([x.strip() for x in m.group(2).split(',') if x.strip()], i)
            continue
        m = re.match(r"^'([^']+)' does not depend on any axioms\s*$", l)
        if m:
            out[m.group(1)] = ([], i)
    return out


def decl_lines(src, nms):
    lines = src.split(NL)
    out = {}
    for n in nms:
        short = n.split('Schema.ZQFamily.', 1)[1]
        last = short.split('.')[-1]
        pat = re.compile(r'^\s*(?:@\[[^\]]*\]\s*)?(?:noncomputable\s+|private\s+|protected\s+)*(?:def|theorem|lemma|structure|abbrev|instance|class|inductive)\s+(?:%s|%s)\b'
                         % (re.escape(short), re.escape(last)))
        hit = [i for i, l in enumerate(lines, 1) if pat.match(l)]
        if not hit and '.' in short:
            # ### a field of a structure: its line inside the structure's body, by the field's own name at its line's start
            st = short.split('.')[0]
            s0 = next((i for i, l in enumerate(lines, 1) if re.match(r'^\s*structure\s+%s\b' % re.escape(st), l)), None)
            if s0:
                hit = [i for i, l in enumerate(lines[s0:], s0 + 1) if re.match(r'^\s+%s\s*:' % re.escape(last), l)][:1]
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


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    if mode not in ('dry', 'write'):
        sys.exit(__doc__)
    ref = open(os.path.join(RUN_DIR, 'ref.txt'), encoding='utf-8').read()
    if TIP not in ref:
        sys.exit('### THE RUN`S ref.txt DOES NOT NAME %s -- NOTHING WRITTEN' % TIP[:8])
    exit_ = open(os.path.join(RUN_DIR, 'build_exit.txt'), encoding='utf-8').read().strip()
    axt = open(os.path.join(RUN_DIR, 'axioms.txt'), encoding='utf-8').read()
    nms = names()
    ax = axioms_of(axt)
    dl = decl_lines(git('show', '%s:%s' % (TIP, FILE)), nms)
    ctl = controls(nms, ax, dl)
    rows, bad = rows_of(nms, ax, dl)
    loc = git('for-each-ref', '--format=%(objectname) %(*objectname)', 'refs/tags/%s' % TAG).split()
    cap = open(CAPTURE, encoding='utf-8').read().replace('\r', '')
    pk = re.findall(r'(?m)^push_gated: tag %s peeled local ([0-9a-f]{40}) remote ([0-9a-f]{40})\s*$' % re.escape(TAG), cap)
    tag_ok = len(loc) == 2 and loc[1] == TIP and bool(pk) and all(a == b == TIP for a, b in pk)
    within = sum(1 for _n, p, _l, _d in rows if p and set(p) <= set(STD))
    none_ = sum(1 for _n, p, _l, _d in rows if not p)
    nodecl = [n for n, _p, _l, d in rows if d is None]
    cok = sum(1 for _w, o in ctl if o)
    L = ['b791 -- (R401)(5), (6): THE PRINTS OF THE ACT`S STATEMENTS AT THE TAG %s, IN (P)`S FORM (tools/b791_prints.py)' % TAG, '',
         '### the names: the %d lines %s appends to print_targets.txt against %s (git, read only); their axioms from the prints run`s axioms file'
         % (len(nms), TIP[:8], BASE),
         '### (dispatch 2, run %d, RUNS/ef-%d, its ref.txt naming %s, its build exit %s; data/b791_dispatch_rows.json row 4); each declaration`s line'
         % (RUN, RUN, TIP[:8], exit_),
         '### in %s at %s. No paper`s cell is named at this act ((6)).' % (FILE, TIP[:8]), '',
         '## THE CONTROLS, BEFORE THE ROWS']
    L += ['  %s: %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    L += ['', '## SIDE-explicit-formula, the tag %s (object %s, peeled %s at the clone; at the remote %s)'
          % (TAG, (loc[0] if loc else 'NONE')[:8], (loc[1] if len(loc) == 2 else 'NONE')[:8], ', '.join(b[:8] for _a, b in pk) or 'NOT READ'),
          '  THE ACT`S STATEMENTS OF (4)(c)']
    for n, p, ln, d in rows:
        L.append('    %s: axioms %s, SIDE-explicit-formula at %s, run %d; read at %s :%s ; axioms file :%d'
                 % (n, ('[%s]' % ', '.join(p)) if p else 'none', TIP[:8], RUN, FILE, d if d else '?', ln))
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
        print('WROTE data/b791_axiom_prints.txt', len(L), 'lines')


if __name__ == '__main__':
    main()
