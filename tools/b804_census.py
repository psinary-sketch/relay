# -*- coding: utf-8 -*-
"""b804_census.py -- (R414)(3)(e): THE SEAT'S OWN CENSUS OF THE PAIR OF HYPOTHESES a = 1 AND b = 1 IN THE TWENTY-FIVE FILES AT v0.56.

Reads SIDE-explicit-formula at v0.56 (2979048e) by git show alone: Schema/ZQ/Fam*.lean (Family.lean among them) and Schema/ZQ/EF/Fam*.lean.
Comments (-- to the line's end, /- ... -/ and /-- ... -/ blocks) are stripped before any line is classified, so that a head comment naming the
pair is not counted a use. Each remaining occurrence is put in one class:
  BIND    a line naming X.a = 1 or X.b = 1 (a binder, an arrow, a statement), or an intro / fun that takes ha hb
  HANDON  the two names side by side, `ha hb`, handed to a call
  USE     any other occurrence of ha or hb (a rewrite, a simp set, a term of its own, a projection)
Then: every declaration whose signature (its line to the first `:=`, ` where` or `|`) binds the pair, the definitions among them; every
theorem of FamLattice.lean and FamTheta.lean called from a later file with its calling lines; the lines of the control files that call a
statement of the chain; and the binder name the restatement is to use (hS) read as unused. Planted controls before the rows. The figures
are set beside the navigator's (794 lines, 242 places, three rewrites at FamLattice :32, :38, :44 and the one place at FamRealAxis :25).

  python -X utf8 -u tools/b804_census.py dry     prints the bank, writes nothing
  python -X utf8 -u tools/b804_census.py write   writes data/b804_interface_census.txt (whole, by a scratch name moved over it)
"""
import fnmatch
import os
import re
import subprocess
import sys

T = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(T)
OUT = os.path.join(ROOT, 'data', 'b804_interface_census.txt')
EF = 'D:/SIDE-explicit-formula'
REV, TAG = '2979048e55c873fde4797719f5acb7eddafbe452', 'v0.56'
Z = 'SIDEExplicitFormula/Schema/ZQ/'
EARLY = (Z + 'FamLattice.lean', Z + 'FamTheta.lean')
CONTROLS = (Z + 'FamControl.lean', Z + 'FamEdgeControl.lean', Z + 'FamZerosControl.lean', Z + 'EF/FamXiControl.lean', Z + 'EF/FamCoeffControl.lean')
NAV_LIST = ('famQR_nonneg', 'fam_one_le_qR', 'famLattice_summable', 'famQN_cast', 'famR_eq_card', 'famHasSum_fiber', 'famR_term_summable',
            'fam_summable', 'famThetaU_inversion', 'famR_one_pos')
NAV_USES = ((Z + 'FamLattice.lean', 32), (Z + 'FamLattice.lean', 38), (Z + 'FamLattice.lean', 44), (Z + 'FamRealAxis.lean', 25))
BINDERS = ('hS', 'hShape', 'hFS')   # ### mended forward: hS found used at the first dry; each candidate read, the first unused taken
NL = '\n'

W = r"(?<![\w.'])%s(?![\w'])"
RE_HA, RE_HB = re.compile(W % 'ha'), re.compile(W % 'hb')
RE_PAIR = re.compile(r"(?<![\w.'])ha hb(?![\w'])")
RE_SHAPE = re.compile(r"\b[A-Za-z_][\w']*\.(a|b) = 1\b")
RE_INTRO = re.compile(r"^\s*(?:intro|rintro)\b.*(?<![\w.'])ha hb(?![\w'])|\bfun\b[^=]*(?<![\w.'])ha hb(?![\w'])[^=]*=>")
RE_INTRO_ONE = re.compile(r"(?<![\w.'])ha hb(?![\w'])(?=[^=]*=>)|(?<=intro )(.*?)(?<![\w.'])ha hb(?![\w'])")
DECL = re.compile(r"^\s*(?:@\[[^\]]*\]\s*)?(?:noncomputable\s+|private\s+|protected\s+)*(def|theorem|lemma|structure|abbrev|instance|class|inductive)\s+([^\s:({\[]+)")


def git(*a):
    r = subprocess.run(['git', '-C', EF] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode:
        sys.exit('### git %s exit %d -- NOTHING WRITTEN' % (' '.join(a[:2]), r.returncode))
    return r.stdout.replace('\r', '')


def strip_comments(src):
    """Blank every comment character, keeping line breaks so that each line keeps its number; nested /- -/ blocks counted."""
    out, i, depth, n = [], 0, 0, len(src)
    while i < n:
        if depth == 0 and src.startswith('--', i):
            j = src.find(NL, i)
            j = n if j < 0 else j
            out.append(' ' * (j - i))
            i = j
        elif src.startswith('/-', i):
            depth += 1
            out.append('  ')
            i += 2
        elif depth and src.startswith('-/', i):
            depth -= 1
            out.append('  ')
            i += 2
        elif depth:
            out.append(NL if src[i] == NL else ' ')
            i += 1
        elif src[i] == '"':
            j = i + 1
            while j < n and src[j] != '"':
                j += 2 if src[j] == '\\' else 1
            out.append(src[i:j + 1])
            i = j + 1
        else:
            out.append(src[i])
            i += 1
    return ''.join(out)


def classify(line):
    """Returns (bind, handon, use): bind a bool; handon the count of `ha hb`; use the list of other tokens ha/hb found."""
    bind = bool(RE_SHAPE.search(line)) or bool(RE_INTRO.search(line))
    # ### mended forward (b804 step zero, the first dry's control): the binder's own `ha hb` of an intro or a fun is taken out first, and every
    # ### other `ha hb` on the line counted a hand-on (a fun applied to the pair on its own line was missed)
    rest = RE_INTRO_ONE.sub(' ', line, count=1) if RE_INTRO.search(line) else line
    handon = len(RE_PAIR.findall(rest))
    rest = RE_PAIR.sub(' ', rest)
    if RE_SHAPE.search(line):
        rest = re.sub(r"\((ha|hb)\s*:", '(', rest)    # ### the binder's own name is no use
    use = RE_HA.findall(rest) + RE_HB.findall(rest)
    return bind, handon, use


def files_at(rev):
    out = []
    for p in git('ls-tree', '-r', '--name-only', rev, Z).split(NL):
        if p and (fnmatch.fnmatchcase(p, Z + 'Fam*.lean') and '/' not in p[len(Z):] or
                  fnmatch.fnmatchcase(p, Z + 'EF/Fam*.lean') and '/' not in p[len(Z) + 3:]):
            out.append(p)
    return sorted(out)


def signature(lines, k):
    """The declaration at line k (0-based): its text to the first `:=`, ` where` or a line opening with `|`."""
    s = []
    for j in range(k, min(k + 40, len(lines))):
        l = lines[j]
        if j > k and l.strip().startswith('|'):
            break
        if ':=' in l:
            s.append(l[:l.index(':=')])
            break
        if re.search(r'\swhere\s*$', l):
            s.append(l)
            break
        s.append(l)
    return ' '.join(x.strip() for x in s)


def census(texts):
    """texts: {path: raw source}; returns the rows of the census."""
    per, uses, decls, early, ctl_calls = {}, [], [], {}, []
    stripped = dict((p, strip_comments(t).split(NL)) for p, t in texts.items())
    raw_named = 0
    for p, t in texts.items():
        for l in t.split(NL):
            if RE_HA.search(l) or RE_HB.search(l) or RE_SHAPE.search(l):
                raw_named += 1
    for p in sorted(texts):
        L = stripped[p]
        b, h, u = [], [], []
        for i, l in enumerate(L, 1):
            bind, handon, use = classify(l)
            if bind:
                b.append(i)
            if handon:
                h.append(i)
            if use:
                u.append(i)
                uses.append((p, i, l.strip(), use))
        per[p] = (b, h, u, sum(1 for l in L if RE_HA.search(l) or RE_HB.search(l) or RE_SHAPE.search(l)))
        for i, l in enumerate(L):
            m = DECL.match(l)
            if m:
                sig = signature(L, i)
                if RE_SHAPE.search(sig):
                    decls.append((p, i + 1, m.group(1), m.group(2)))
    names = {}
    for p in EARLY:
        L = stripped.get(p, [])
        for i, l in enumerate(L):
            m = DECL.match(l)
            if m:
                names[m.group(2)] = (p, i + 1, m.group(1), bool(RE_SHAPE.search(signature(L, i))))
    for n, (p0, i0, kind, binds) in names.items():
        pat = re.compile(r"(?<![\w'])%s(?![\w'])" % re.escape(n))
        hits = [(p, i) for p in sorted(texts) if p not in EARLY for i, l in enumerate(stripped[p], 1) if pat.search(l)]
        if hits:
            early[n] = (p0, i0, kind, binds, hits)
    chain = set(d[3] for d in decls)
    for p in CONTROLS:
        for i, l in enumerate(stripped.get(p, []), 1):
            hit = [n for n in chain if re.search(r"(?<![\w'])%s(?![\w'])" % re.escape(n), l)]
            if hit:
                ctl_calls.append((p, i, l.strip(), sorted(hit)))
    binder_used = dict((b, [(p, i) for p in sorted(texts) for i, l in enumerate(stripped[p], 1) if re.search(W % b, l)]) for b in BINDERS)
    return dict(per=per, uses=uses, decls=decls, early=early, ctl=ctl_calls, binder_used=binder_used, raw_named=raw_named)


def controls():
    c = []
    planted = {Z + 'FamPlanted.lean': NL.join([
        'theorem foo {Q : BinForm} (ha : Q.a = 1) (hb : Q.b = 1) : True := by',      # :1 BIND
        '  have := bar ha hb 3',                                                    # :2 HANDON
        '  rw [ha]',                                                                # :3 USE
        '  -- ha hb in a comment, rw [ha]',                                         # :4 nothing
        '  simp [hb, ha.symm]',                                                     # :5 USE twice
        '/- a block naming ha and Q.a = 1 -/',                                      # :6 nothing
        'theorem baz : (Q : BinForm) → Q.a = 1 → Q.b = 1 → True := by',             # :7 BIND
        '  intro Q ha hb',                                                          # :8 BIND
        '  exact (fun Q ha hb => trivial) Q ha hb'])}                               # :9 BIND (fun) and HANDON
    r = census(planted)
    b, h, u, _n = r['per'][Z + 'FamPlanted.lean']
    c.append(('a binder, an arrow statement and an intro read BIND (planted :1, :7, :8, :9)', b == [1, 7, 8, 9]))
    c.append(('`ha hb` handed on read HANDON (planted :2, :9)', h == [2, 9]))
    c.append(('a rewrite and a simp set read USE (planted :3, :5), the projection ha.symm among them', u == [3, 5] and len(r['uses'][1][3]) == 2))
    c.append(('a comment and a block naming the pair read nothing (planted :4, :6)', 4 not in b + h + u and 6 not in b + h + u))
    c.append(('the two declarations binding the pair found (foo, baz)', [d[3] for d in r['decls']] == ['foo', 'baz']))
    return c


def main():
    a = sys.argv[1:]
    if a not in (['dry'], ['write']):
        sys.exit(__doc__)
    fs = files_at(REV)
    texts = dict((p, git('show', '%s:%s' % (REV, p))) for p in fs)
    r = census(texts)
    ctl = controls()
    ctl.append(('the twenty-five files read at %s' % TAG, len(fs) == 25))
    # ### mended forward (b804 step zero, the first dry): the navigator's words ([T](7)(i)) are three rewrites at FamLattice :32, :38, :44 and
    # ### "through fam_eval at FamRealAxis.lean :25": the three are read USE and the fourth a hand-on to fam_eval, each in its own class
    nav3 = [(p, i) for p, i in NAV_USES[:3] if any(u[0] == p and u[1] == i for u in r['uses'])]
    p4, i4 = NAV_USES[3]
    nav4 = i4 in r['per'][p4][1] and 'fam_eval' in strip_comments(texts[p4]).split(NL)[i4 - 1]
    ctl.append(('the navigator`s three rewrites read USE by the census (a control on seen data)', len(nav3) == 3))
    ctl.append(('the navigator`s place through fam_eval read HANDON to fam_eval (a control on seen data)', nav4))
    cok = sum(1 for _w, o in ctl if o)
    total_lines = sum(len(t.rstrip(NL).split(NL)) for t in texts.values())
    named = sum(v[3] for v in r['per'].values())
    nbind = sum(len(v[0]) for v in r['per'].values())
    nhand = sum(len(v[1]) for v in r['per'].values())
    nuse = len(r['uses'])
    L = ['b804 -- (R414)(3)(e): THE SEAT`S OWN CENSUS OF THE PAIR a = 1 AND b = 1 IN THE TWENTY-FIVE FILES AT %s (%s) (tools/b804_census.py)' % (TAG, REV[:8]), '',
         '### SIDE-explicit-formula read by git show at %s alone; comments stripped before a line is classified; the classes BIND, HANDON and USE as' % REV[:8],
         '### the tool`s head defines them. A line may be in more than one class. Read by the text, not by what Lean elaborates: a use through a term',
         '### the text does not name (an instance found by unification, a definition unfolded) is not seen here, as the ruling`s own census says.', '',
         '## THE CONTROLS, BEFORE THE ROWS']
    L += ['  %s: %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    L += ['', '## (1) PER FILE: the lines that bind the pair (BIND) and the lines that hand it on (HANDON), each by its line number; USE counted']
    for p in fs:
        b, h, u, n = r['per'][p]
        L.append('  %s (%d lines): naming the pair %d ; BIND %d ; HANDON %d ; USE %d' % (p[len(Z):], len(texts[p].rstrip(NL).split(NL)), n, len(b), len(h), len(u)))
        if b:
            L.append('    BIND   :%s' % ' :'.join(str(x) for x in b))
        if h:
            L.append('    HANDON :%s' % ' :'.join(str(x) for x in h))
    L += ['', '## (2) THE PLACES OF USE: either hypothesis used by a rewrite, a simp set or a term of its own (USE), each line whole']
    for p, i, l, use in r['uses']:
        L.append('  %s :%d [%s] %s' % (p[len(Z):], i, ', '.join(use), l[:220]))
    L += ['', '## (3) THE DECLARATIONS WHOSE SIGNATURE BINDS THE PAIR: %d (definitions %d)' % (len(r['decls']), sum(1 for d in r['decls'] if d[2] in ('def', 'abbrev', 'structure')))]
    for p, i, kind, n in r['decls']:
        if kind in ('def', 'abbrev', 'structure'):
            L.append('  DEFINITION %s :%d %s' % (p[len(Z):], i, n))
    L += ['', '## (4) THE STATEMENTS OF FamLattice.lean AND FamTheta.lean CALLED FROM A LATER FILE, WITH THE CALLING LINES']
    for n in sorted(r['early'], key=lambda k: (r['early'][k][0], r['early'][k][1])):
        p0, i0, kind, binds, hits = r['early'][n]
        if kind not in ('theorem', 'lemma'):
            continue
        L.append('  %s (%s :%d, %s, the pair %s) called at %d line(s): %s' % (n, p0[len(Z):], i0, kind, 'BOUND' if binds else 'NOT BOUND', len(hits),
                                                                         ' ; '.join('%s :%d' % (p[len(Z):], i) for p, i in hits)))
    defs_called = sorted(n for n, v in r['early'].items() if v[2] not in ('theorem', 'lemma'))
    L.append('  the definitions of the two files read from later files (no field; each`s signature binding the pair: %s): %s' % (
        ', '.join(n for n in defs_called if r['early'][n][3]) or 'NONE', ', '.join(defs_called)))
    called_thm = sorted(n for n, v in r['early'].items() if v[2] in ('theorem', 'lemma'))
    L += ['', '## (5) THE LIST OF [T](1) AS THE CENSUS GIVES IT, BESIDE THE NAVIGATOR`S',
          '  the census (the theorems of (4)): %s' % ', '.join(called_thm),
          '  the navigator`s ((i) to (ix) and (xi)): %s' % ', '.join(NAV_LIST),
          '  in the census and not the navigator`s: %s' % (', '.join(n for n in called_thm if n not in NAV_LIST) or 'NONE'),
          '  in the navigator`s and not the census`s (4): %s' % (', '.join(n for n in NAV_LIST if n not in called_thm) or 'NONE')]
    L += ['', '## (6) THE CONTROL FILES` CALLS OF A STATEMENT OF THE CHAIN THAT BINDS THE PAIR (how each supplies the pair, read before [T](3))']
    for p, i, l, hit in r['ctl']:
        L.append('  %s :%d [%s] %s' % (p[len(Z):], i, ', '.join(hit), l[:200]))
    if not r['ctl']:
        L.append('  NONE')
    L += ['', '## (7) THE BINDER NAME, read for the restatement (each candidate; the first unused taken)']
    for b in BINDERS:
        u = r['binder_used'][b]
        L.append('  %s: %s' % (b, ('USED AT ' + ' ; '.join('%s :%d' % (p[len(Z):], i) for p, i in u)) if u else 'UNUSED IN THE TWENTY-FIVE FILES'))
    L.append('  TAKEN: %s' % next((b for b in BINDERS if not r['binder_used'][b]), 'NONE'))
    nav_use_lines = ' ; '.join('%s :%d' % (p[len(Z):], i) for p, i in NAV_USES)
    extra = [(p, i) for p, i, _l, _u in r['uses'] if (p, i) not in NAV_USES]
    L += ['', '## THE COUNT, BESIDE THE NAVIGATOR`S ((9))',
          '  the twenty-five files %d lines (the navigator`s 5,716) ; lines naming the pair, raw %d, comments stripped %d (the navigator`s 794) ;' % (total_lines, r['raw_named'], named),
          '  declarations whose signature binds the pair %d, lines that bind %d (the navigator`s 242 places of binding) ; lines that hand it on %d ;' % (len(r['decls']), nbind, nhand),
          '  lines of use %d (the navigator`s three rewrites and the one place: %s) ; of use beyond the navigator`s four %d%s' % (
              nuse, nav_use_lines, len(extra), (' (%s)' % ' ; '.join('%s :%d' % (p[len(Z):], i) for p, i in extra)) if extra else ''),
          '  CONTROLS %d OF %d AS WANTED' % (cok, len(ctl))]
    t = NL.join(L) + NL
    print(t)
    if cok != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if a == ['write']:
        tmp = OUT + '.part'
        with open(tmp, 'w', encoding='utf-8', newline='') as f:
            f.write(t)
        os.replace(tmp, OUT)
        print('WROTE data/b804_interface_census.txt', len(L), 'lines')


if __name__ == '__main__':
    main()
