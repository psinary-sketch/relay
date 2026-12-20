# -*- coding: utf-8 -*-
"""b841_route_check.py -- (R451)(5): THE ROUTE CHECK, THE LIST OF FILES DIFFERING AND THE PRINTS BY NAME, by one tool under this act's name,
committed before its run, carried from tools/b829_route_check.py (the reading: comments blanked, binder groups at depth 0) and from
tools/b793_prints.py (the form of a print line: "<name>: axioms <profile>, <kernel> at <commit>, run <id>; read at <file> :<line>").

(5)(i), to data/b841_route_check.txt: for each new theorem its name, file, line and hypotheses as the file binds them, printed whole; of
couplings_determine_Phi, whether its hypotheses are exactly the premise and C2, C4, C5 at one function, YES or NO with the statement; whether
HeckeThetaUnique is declared by `def` with type Prop, YES or NO with its lines; whether the file declares `axiom`, `opaque`, an instance or a
`sorry` in its code, each YES with the line or NO; whether hecke_hypotheses_at_theta compiles at the last green dispatch, YES, NO or NOT BEGUN.
(5)(ii), to the same bank: the files differing between v0.18.0 and the commit read, each with its status; any file standing at v0.18.0 other
than print_targets.txt and lakefile.lean that differs is printed as BEYOND THE ALLOWANCE.
(5)(iii), to data/b841_axiom_prints.txt: one line for each name the act added to print_targets.txt, read from the last read row of
data/b841_dispatch_rows.json whose verdict is KERNEL, its downloaded axioms file read by b770_controls.axioms_of.

THE CONTROLS, run before every reading and printed: a synthetic file (a def of a Prop, an opaque in code, axiom and sorry in comments alone, a
theorem of two binder groups) and a synthetic axioms text (one name with sorryAx, one with none). A control NOT AS WANTED stops the run with
nothing written. No folder of the host is printed; the kernel's paths are printed relative to its root.

  python -X utf8 -u tools/b841_route_check.py control       the controls alone; writes nothing
  python -X utf8 -u tools/b841_route_check.py dry <sha>     prints both banks; writes nothing
  python -X utf8 -u tools/b841_route_check.py write <sha>   writes both banks whole (each by a scratch name moved over it)
"""
import io
import json
import os
import re
import subprocess
import sys

T = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(T)
D = os.path.join(ROOT, 'data')
for p_ in (T, os.path.join(T, 'standing')):
    if p_ not in sys.path:
        sys.path.insert(0, p_)
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b770_controls as B   # noqa: E402  (its pure reader: axioms_of)

NL = '\n'
KERNEL, KDIR = 'SIDE-lv-conservation', 'D:/SIDE-lv-conservation'
BASE, BASE_TAG = '3ab443b2', 'v0.18.0'
NEW_FILE = 'SIDELvConservation/DeterminationAtPhi.lean'
ALLOWED = ('print_targets.txt', 'lakefile.lean')
RUNS = 'D:/b841-runs'
GROUPS = (('(a) the premise and the bound', '1a93ce6d'), ('(b) the determination', '9b623bdd'), ('(c) the two controls', 'c4297e16'))
STANDARD = ('propext', 'Classical.choice', 'Quot.sound')
PREMISE = 'HeckeThetaUnique'
TARGET = 'couplings_determine_Phi'
WANT_GROUPS = ['(hH : HeckeThetaUnique)', '(Φ : ℝ → ℂ)', '(h2 : C2_halfplane_nonvanishing Φ)', '(h4 : C4_modularity Φ)', '(h5 : C5_input Φ)']
WANT_CONCL = '∀ t : ℝ, 0 < t → Φ t = Phi t'
CONTROL_NAME = 'hecke_hypotheses_at_theta'
FORBIDDEN = ('axiom', 'opaque', 'instance', 'sorry')
OUT_RC = os.path.join(D, 'b841_route_check.txt')
OUT_PR = os.path.join(D, 'b841_axiom_prints.txt')


def git(*a):
    r = subprocess.run(['git', '-C', KDIR] + list(a), capture_output=True)
    if r.returncode != 0:
        raise SystemExit('### git %s refused: %s' % (' '.join(a[:2]), r.stderr.decode('utf-8', 'replace').strip()))
    return r.stdout.decode('utf-8', 'replace').replace('\r', '')


def strip_comments(text):
    """The text with every comment blanked to spaces, line ends kept, so line numbers stand. Nested block comments counted (b829's reader)."""
    out, i, n, depth = [], 0, len(text), 0
    while i < n:
        if depth == 0 and text.startswith('--', i):
            j = text.find('\n', i)
            j = n if j < 0 else j
            out.append(' ' * (j - i))
            i = j
        elif text.startswith('/-', i):
            depth += 1
            out.append('  ')
            i += 2
        elif depth > 0 and text.startswith('-/', i):
            depth -= 1
            out.append('  ')
            i += 2
        elif depth > 0:
            out.append('\n' if text[i] == '\n' else ' ')
            i += 1
        else:
            out.append(text[i])
            i += 1
    return ''.join(out)


def theorems(code):
    """[(name, line, [binder groups], statement after the colon to `:=`)] for each `theorem` at a line's start in the code."""
    res = []
    for m in re.finditer(r'(?m)^theorem\s+([^\s({\[:]+)', code):
        name, line = m.group(1), code.count('\n', 0, m.start()) + 1
        i, depth, groups, start = m.end(), 0, [], None
        while i < len(code):
            c = code[i]
            if c in '({[':
                if depth == 0:
                    start = i
                depth += 1
            elif c in ')}]':
                depth -= 1
                if depth == 0 and start is not None:
                    groups.append(' '.join(code[start:i + 1].split()))
                    start = None
            elif c == ':' and depth == 0 and not code.startswith(':=', i):
                break
            i += 1
        j = code.find(':=', i)
        concl = ' '.join(code[i + 1:j].split()) if j > i else ''
        res.append((name, line, groups, concl))
    return res


def decl_line(code, short):
    m = re.search(r'(?m)^(?:noncomputable\s+)?(?:theorem|def|lemma)\s+' + re.escape(short) + r'(?![A-Za-z0-9_\'])', code)
    return code.count('\n', 0, m.start()) + 1 if m else None


def premise(text, code):
    """(YES|NO, the lines printed whole): `def HeckeThetaUnique : Prop :=` at a line's start in the code, its lines to the next blank line."""
    m = re.search(r'(?m)^def ' + PREMISE + r' : Prop :=', code)
    if not m:
        return 'NO', []
    k = code.count('\n', 0, m.start())
    raw = text.split('\n')
    out = []
    while k < len(raw) and raw[k].strip():
        out.append(raw[k])
        k += 1
    return 'YES', out


def forbidden(text, code):
    """{word: [(line, the line stripped)]} for each forbidden word as a whole identifier in the code."""
    raw, cl = text.split('\n'), code.split('\n')
    hits = {}
    for w in FORBIDDEN:
        rx = re.compile(r"(?<![A-Za-z0-9_.'])" + w + r"(?![A-Za-z0-9_'])")
        hits[w] = [(k, raw[k - 1].strip()) for k, l in enumerate(cl, 1) if rx.search(l)]
    return hits


CONTROL_LEAN = '''/- a head that says sorry in prose -/
-- an axiom named in a line comment
def P : Prop := True
opaque Q : Nat
theorem t1 (h : P) {n : Nat} : n = n := by
  rfl
'''
CONTROL_AX = "'A.x' depends on axioms: [propext, sorryAx]\n'A.y' does not depend on any axioms\n"


def control():
    code = strip_comments(CONTROL_LEAN)
    th = theorems(code)
    fb = forbidden(CONTROL_LEAN, code)
    pm = re.search(r'(?m)^def P : Prop :=', code) is not None
    ax = B.axioms_of(CONTROL_AX)
    ok = (th == [('t1', 5, ['(h : P)', '{n : Nat}'], 'n = n')] and pm
          and [k for k, _ in fb['opaque']] == [4] and not fb['axiom'] and not fb['sorry'] and not fb['instance']
          and ax == {'A.x': ('propext', 'sorryAx'), 'A.y': ()})
    return ok, ('THE CONTROLS: theorems %r (want t1 at :5, two groups, the statement n = n) ; the def of a Prop %s ; opaque at %r (want [4]) ; '
                'axiom %d, sorry %d, instance %d in code (want 0 each, two in comments) ; the axioms reader %r (want A.x with sorryAx, A.y none) -- %s'
                % ([(a, b, c, d) for a, b, c, d in th], 'FOUND' if pm else 'NOT FOUND', [k for k, _ in fb['opaque']], len(fb['axiom']),
                   len(fb['sorry']), len(fb['instance']), ax, 'AS WANTED' if ok else 'NOT AS WANTED'))


def listed(rev):
    out = []
    for l in git('show', '%s:print_targets.txt' % rev).split(NL):
        f = l.split()
        if f and not f[0].startswith('#'):
            out.append(f[-1])
    return out


def last_green():
    rows = json.load(io.open(os.path.join(D, 'b841_dispatch_rows.json'), encoding='utf-8'))
    reads = [r for r in rows if r.get('verdict') and r.get('kernel') == KERNEL]
    green = [r for r in reads if r.get('verdict') == 'KERNEL']
    return (green[-1] if green else None), len(reads)


def profile(a):
    return 'none' if a == () else '[%s]' % ', '.join(a)


def banks(sha):
    ok, cl = control()
    rc = ['b841 -- THE ROUTE CHECK AND THE FILES DIFFERING, (R451)(5)(i) and (ii), by tools/b841_route_check.py at %s %s (the branch push-b841-determination)' % (KERNEL, sha[:8]),
          '', '## ' + cl]
    pr = ['b841 -- THE PRINTS BY NAME, (R451)(5)(iii), IN b793`S FORM, by tools/b841_route_check.py', '', '## ' + cl]
    if not ok:
        return ok, rc, pr, {}
    full = git('rev-parse', sha).strip()
    text = git('show', '%s:%s' % (full, NEW_FILE))
    code = strip_comments(text)
    th = theorems(code)
    g, nreads = last_green()
    ax = B.axioms_of(B._f(os.path.join(RUNS, 'lv-%s' % g['run'], 'build-module-%s' % g['run']), 'axioms.txt')) if g else {}
    # (i) each new theorem
    rc += ['', '## (5)(i) THE NEW THEOREMS OF %s at %s -- %d lines, %d theorems, each with its hypotheses as the file binds them' % (NEW_FILE, full[:8], text.count('\n'), len(th))]
    for name, line, groups, concl in th:
        rc.append('  %s  %s :%d' % (name, NEW_FILE, line))
        rc.append('      hypotheses: %s' % (' '.join(groups) if groups else '(none)'))
        rc.append('      statement : %s' % concl)
    t = [x for x in th if x[0] == TARGET]
    exact = bool(t) and t[0][2] == WANT_GROUPS and t[0][3] == WANT_CONCL
    rc += ['', '## (5)(i) THE HYPOTHESES OF %s EXACTLY THE PREMISE AND THE THREE CONDITIONS AT ONE FUNCTION: %s' % (TARGET, 'YES' if exact else 'NO')]
    rc.append('  as compiled: %s' % (('theorem %s %s : %s' % (TARGET, ' '.join(t[0][2]), t[0][3])) if t else 'NOT FOUND'))
    rc.append('  as wanted  : theorem %s %s : %s' % (TARGET, ' '.join(WANT_GROUPS), WANT_CONCL))
    pyes, plines = premise(text, code)
    rc += ['', '## (5)(i) THE PREMISE %s DECLARED BY `def` WITH TYPE Prop: %s' % (PREMISE, pyes)] + ['  ' + l for l in plines]
    fb = forbidden(text, code)
    rc += ['', '## (5)(i) THE NEW FILE DECLARES, IN ITS CODE (comments blanked):']
    for w in FORBIDDEN:
        rc.append('  %s: %s' % (w, ('YES ' + '; '.join(':%d %s' % h for h in fb[w])) if fb[w] else 'NO'))
    cline = decl_line(code, CONTROL_NAME)
    cax = ax.get('SIDELvConservation.' + CONTROL_NAME)
    cyes = 'NOT BEGUN' if cline is None else ('YES' if (cax is not None and set(cax) <= set(STANDARD)) else 'NO')
    rc += ['', '## (5)(i) THE CONTROL OF [T](4)(ii), %s, COMPILES (the premise`s hypotheses met by the theta function): %s' % (CONTROL_NAME, cyes),
           '  at %s :%s ; its axioms at the last green dispatch %s' % (NEW_FILE, cline, profile(cax) if cax is not None else 'NO AXIOMS LINE')]
    # the line counts of the groups, for (N4)
    rc += ['', '## THE NEW FILE`S LINES AT EACH GROUP`S COMMIT (for the navigator`s (N4), the two required groups being (a) and (b))']
    for lab, c in GROUPS:
        rc.append('  %s at %s: %d lines' % (lab, c, git('show', '%s:%s' % (c, NEW_FILE)).count('\n')))
    # (ii) the files differing
    diff = [l.split('\t') for l in git('diff', '--name-status', '%s..%s' % (BASE, full)).split(NL) if l.strip()]
    beyond = [d for d in diff if d[-1] != NEW_FILE and d[-1] not in ALLOWED]
    rc += ['', '## (5)(ii) THE FILES DIFFERING BETWEEN %s (%s) AND %s: %d' % (BASE_TAG, BASE, full[:8], len(diff))]
    for d in diff:
        rc.append('  %s  %s%s' % (d[0], d[-1], '' if d not in beyond else '  ### BEYOND THE ALLOWANCE'))
    # (iii) the prints
    added = [n for n in listed(full) if n not in set(listed(BASE))]
    c = dict(names=len(added), within=0, outside=0, missing=0)
    pr += ['', '### Each line "<name>: axioms <profile>, <kernel> at <commit>, run <id>; read at <file> :<line>", the profile the print`s own list.',
           '## THE LAST GREEN DISPATCH: %s' % (('dispatch %s (item %s), run %s, at %s, verdict %s, sorry warnings %s, sorryAx %s ; of %d read rows' % (
               g.get('n'), g.get('item'), g['run'], (g.get('built_ref') or '')[:8], g.get('verdict'), g.get('sorry_warnings'), g.get('sorryAx'), nreads)) if g else 'NONE'),
           '## THE NAMES THE ACT ADDED TO print_targets.txt (%s against %s): %d' % (full[:8], BASE, len(added))]
    for n in added:
        a = ax.get(n)
        place = '%s :%s' % (NEW_FILE, decl_line(code, n.split('.')[-1]))
        if a is None:
            c['missing'] += 1
            pr.append('  %s: NO AXIOMS LINE in run %s, %s at %s; read at %s' % (n, g['run'] if g else '-', KERNEL, full[:8], place))
            continue
        out = set(a) - set(STANDARD)
        c['outside' if out else 'within'] += 1
        pr.append('  %s: axioms %s, %s at %s, run %s; read at %s%s' % (n, profile(a), KERNEL, (g.get('built_ref') or '')[:8], g['run'], place,
                                                                  '' if not out else '  ### OUTSIDE THE STANDARD THREE: %s' % ', '.join(sorted(out))))
    pr.append('')
    pr.append('### ### **b841 THE PRINTS: %d names ; within the standard three %d ; outside %d ; no axioms line %d.**' % (c['names'], c['within'], c['outside'], c['missing']))
    s = dict(exact=exact, premise=pyes, forbidden=dict((w, len(fb[w])) for w in FORBIDDEN), control=cyes, differ=len(diff), beyond=len(beyond), **c)
    rc += ['', '### ### **b841 THE ROUTE CHECK: theorems %d ; the hypotheses exact %s ; the premise a def of a Prop %s ; axiom %s ; opaque %s ; instance %s ; sorry %s ; the control %s ; files differing %d, beyond the allowance %d.**' % (
        len(th), 'YES' if exact else 'NO', pyes, *['YES' if fb[w] else 'NO' for w in FORBIDDEN], cyes, len(diff), len(beyond))]
    return ok, rc, pr, s


def write(path, lines):
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(lines) + NL)
    os.replace(tmp, path)
    print('written %s' % os.path.relpath(path, ROOT))


def main(argv):
    if argv[1:] == ['control']:
        ok, cl = control()
        print(cl)
        return 0 if ok else 1
    if len(argv) != 3 or argv[1] not in ('dry', 'write'):
        print(__doc__)
        return 2
    ok, rc, pr, s = banks(argv[2])
    print(NL.join(rc) + NL)
    print(NL.join(pr) + NL)
    if not ok:
        raise SystemExit('### THE CONTROLS NOT AS WANTED -- nothing written')
    if argv[1] == 'write':
        write(OUT_RC, rc)
        write(OUT_PR, pr)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
