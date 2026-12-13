# -*- coding: utf-8 -*-
"""b808_census.py -- (R418)(3)(e): THE SEAT'S OWN CENSUS OF THE COUNT AT 1, THE TAIL, THE EDGE AND THE NINTH FIELD IN THE FAMILY'S FILES AT v0.59.

Reads SIDE-explicit-formula at v0.59 (210abede) by git show alone: Schema/ZQ/Fam*.lean and Schema/ZQ/EF/Fam*.lean. Comments (-- to the
line's end, /- ... -/ and /-- ... -/ blocks, nested) are stripped before any line is classified (b804's stripper, carried whole), so that
a head comment naming the count at 1 is not counted. For each file:
  STMT   a line of a statement (a theorem's signature, its line to the first `:=` or ` where`) or of a definition (def, abbrev, structure:
         its signature and its body to the next declaration or blank line) that names the count at 1 (`famR X 1`), the tail
         (`famTail`, `famTailTerm`) or the edge (`FamEdge`, `famEdge...`)
  NINTH  a line of a proof that uses the ninth field: `famR_one_pos` by name (the field, `hShape.famR_one_pos`, or the theorem of
         FamRealAxis.lean :24 that reads it), each put in one kind: FIELD (the structure's own line), SUPPLY (a `famR_one_pos :=` that
         builds the field), READS (the theorem of :24 reading the field), USE (any other)
  PROOF  a line of a proof that names the count at 1, the tail or the edge (a count beside STMT, for the size of the edits)
Then, for each file of Schema/ZQ/EF and for FamLogDeriv.lean: whether its theorems are steps to the fourth clause alone. The test is
the import graph at v0.59: the first three clauses of FamilyBody are proved in familyBody_of_shape (EF/FamMain.lean :234) by
famZqFn, famZeroConfig, famZqFn_continuation, famZeros_holds, famCount_holds and exists_famEdge_nat, declared in FamCont.lean,
FamZeros.lean, FamCount.lean and FamBound.lean; a file outside the import closure of those four files cannot be used by those terms.
Beside it, the names each such file declares are searched in the seven files of the chain (word match on stripped text), the count
printed. A file that states a FamilyBody (the assembly) or names `control` is said so. Planted controls before the rows. The figures
are set beside the navigator's ((R418)(3)(a) and [T](7)(i)), on raw text and on stripped text both, the difference printed.

  python -X utf8 -u tools/b808_census.py dry     prints the bank, writes nothing
  python -X utf8 -u tools/b808_census.py write   writes data/b808_lead_census.txt (whole, by a scratch name moved over it)
"""
import fnmatch
import os
import re
import subprocess
import sys

T = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(T)
OUT = os.path.join(ROOT, 'data', 'b808_lead_census.txt')
EF = 'D:/SIDE-explicit-formula'
REV, TAG = '210abede', 'v0.59'
Z = 'SIDEExplicitFormula/Schema/ZQ/'
NL = '\n'
CHAIN7 = tuple(Z + f for f in ('FamFEPair.lean', 'FamCont.lean', 'FamRealAxis.lean', 'FamBound.lean', 'FamGrowth.lean', 'FamZeros.lean',
                                'FamCount.lean'))
CLAUSE13_FILES = tuple(Z + f for f in ('FamCont.lean', 'FamZeros.lean', 'FamCount.lean', 'FamBound.lean'))
NAV_ONE = {'FamBound.lean': 22, 'FamGrowth.lean': 16, 'FamLogDeriv.lean': 17, 'FamRealAxis.lean': 3, 'FamCount.lean': 2, 'EF/FamLandau.lean': 1}
NAV_TAIL_BOUND, NAV_TAIL_OTHER, NAV_TAIL_OTHER_FILES = 51, 76, 15
NAV_NINTH = (('FamRealAxis.lean', 24), ('FamRealAxis.lean', 50), ('FamBound.lean', 126), ('FamLogDeriv.lean', 144), ('FamLogDeriv.lean', 240))

RE_ONE = re.compile(r"\bfamR [A-Za-z_][\w']* 1\b")
RE_TAIL = re.compile(r"\b(famTail\w*|FamEdge|famEdge\w*)\b")
RE_NINTH = re.compile(r"\bfamR_one_pos\b")
DECL = re.compile(r"^\s*(?:@\[[^\]]*\]\s*)?(?:noncomputable\s+|private\s+|protected\s+)*(def|theorem|lemma|structure|abbrev|instance|class|inductive)\s+([^\s:({\[]+)")
IMPORT = re.compile(r"^import\s+(\S+)")


def git(*a):
    r = subprocess.run(['git', '-C', EF] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode:
        sys.exit('### git %s exit %d -- NOTHING WRITTEN' % (' '.join(a[:2]), r.returncode))
    return r.stdout.replace('\r', '')


def strip_comments(src):
    """b804's: blank every comment character, keeping line breaks so that each line keeps its number; nested /- -/ blocks counted."""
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


def files_at(rev):
    out = []
    for p in git('ls-tree', '-r', '--name-only', rev, Z).split(NL):
        if p and (fnmatch.fnmatchcase(p, Z + 'Fam*.lean') and '/' not in p[len(Z):] or
                  fnmatch.fnmatchcase(p, Z + 'EF/Fam*.lean') and '/' not in p[len(Z) + 3:]):
            out.append(p)
    return sorted(out)


def regions(L):
    """For each line (1-based) the kind of region it stands in: 'sig' (a theorem's signature), 'def' (a definition's signature and
    body), 'proof' (a theorem's proof) or 'out' (before any declaration); and the declaration's name and keyword."""
    kind, owner = {}, {}
    cur, name, kw = 'out', None, None
    in_sig = False
    for i, l in enumerate(L, 1):
        m = DECL.match(l)
        if m:
            kw, name = m.group(1), m.group(2)
            cur = 'def' if kw in ('def', 'abbrev', 'structure', 'class', 'inductive', 'instance') else 'sig'
            in_sig = cur == 'sig'
        elif cur == 'def' and not l.strip():
            cur = 'out'
        elif cur in ('sig', 'proof') and not l.strip():
            cur = 'out'
        kind[i] = cur
        owner[i] = (kw, name)
        if in_sig and (':=' in l or re.search(r'\swhere\s*$', l)):
            # the rest of the theorem is its proof; a `where` instance builds a structure, its lines are its proof
            in_sig = False
            if ':=' in l and l.index(':=') < len(l) - 2 and l[l.index(':=') + 2:].strip():
                kind[i] = 'sig'
            cur = 'proof'
    return kind, owner


def classify_file(p, raw):
    L = strip_comments(raw).split(NL)
    kind, owner = regions(L)
    stmt, ninth, proof = [], [], []
    for i, l in enumerate(L, 1):
        hit_one, hit_tail, hit_ninth = bool(RE_ONE.search(l)), bool(RE_TAIL.search(l)), bool(RE_NINTH.search(l))
        k = kind.get(i, 'out')
        kw, nm = owner.get(i, (None, None))
        if (hit_one or hit_tail) and k in ('sig', 'def'):
            stmt.append((i, 'ONE' if hit_one else '', 'TAIL/EDGE' if hit_tail else '', nm, l.strip()))
        elif (hit_one or hit_tail) and k == 'proof':
            proof.append((i, 'ONE' if hit_one else '', 'TAIL/EDGE' if hit_tail else '', nm, l.strip()))
        if hit_ninth:
            s = l.strip()
            if kw == 'structure':
                c = 'FIELD'
            elif re.match(r"famR_one_pos\s*:=", s):
                c = 'SUPPLY'
            elif nm == 'famR_one_pos' and k == 'sig':
                c = 'DECL'
            elif nm == 'famR_one_pos':
                c = 'READS'
            elif k == 'sig':
                c = 'DECL'
            else:
                c = 'USE'
            ninth.append((i, c, nm, s))
    raw_one = sum(1 for l in raw.split(NL) if RE_ONE.search(l))
    raw_tail = sum(1 for l in raw.split(NL) if RE_TAIL.search(l))
    names = [m.group(2) for m in (DECL.match(l) for l in L) if m]
    imports = [m.group(1) for m in (IMPORT.match(l) for l in raw.split(NL)) if m]
    return dict(stmt=stmt, ninth=ninth, proof=proof, raw_one=raw_one, raw_tail=raw_tail, names=names, imports=imports, stripped=L)


def mod_to_path(m):
    return m.replace('.', '/') + '.lean'


def closure(start, texts_imports):
    seen, todo = set(), list(start)
    while todo:
        p = todo.pop()
        if p in seen:
            continue
        seen.add(p)
        for m in texts_imports.get(p, ()):
            q = mod_to_path(m)
            if q in texts_imports:
                todo.append(q)
    return seen


def controls():
    """Planted controls: each kind found where planted and nowhere else."""
    src = NL.join([
        '/- famR Q 1 in a head comment, FamEdge too -/',
        'def famTailTerm (Q : BinForm) (k : ℕ) : ℝ :=',
        '  if k = 1 then 0 else famR Q k',
        '',
        'structure S (Q : BinForm) : Prop where',
        '  famR_one_pos : 1 ≤ famR Q 1',
        '',
        'theorem t1 {Q : BinForm} (hE : FamEdge Q E) : famTail Q E < famR Q 1 := by',
        '  have h := famR_one_pos hShape  -- famR Q 1 in a line comment',
        '  exact hE.2',
        '',
        'theorem famR_one_pos {Q : BinForm} (hShape : S Q) : 1 ≤ famR Q 1 :=',
        '  hShape.famR_one_pos',
        '',
        'theorem t2 (Q : BinForm) : S Q where',
        '  famR_one_pos := le_rfl',
        '',
        'theorem t3 (x : ℝ) : x = x := by',
        '  have : famTail Q 2 = famTail Q 2 := rfl',
        '  rfl',
    ])
    c = classify_file('control', src)
    got_stmt = [(i, o, t) for i, o, t, _, _ in c['stmt']]
    got_ninth = [(i, k) for i, k, _, _ in c['ninth']]
    got_proof = [i for i, _, _, _, _ in c['proof']]
    want_stmt = [(2, '', 'TAIL/EDGE'), (6, 'ONE', ''), (8, 'ONE', 'TAIL/EDGE'), (12, 'ONE', '')]
    want_ninth = [(6, 'FIELD'), (9, 'USE'), (12, 'DECL'), (13, 'READS'), (16, 'SUPPLY')]
    want_proof = [19]
    ok = got_stmt == want_stmt and got_ninth == want_ninth and got_proof == want_proof
    lines = ['  control STMT  found %s wanted %s' % (got_stmt, want_stmt),
             '  control NINTH found %s wanted %s' % (got_ninth, want_ninth),
             '  control PROOF found %s wanted %s (the head comment and the line comment not counted)' % (got_proof, want_proof),
             '  CONTROLS %s' % ('3 OF 3 AS WANTED' if ok else 'NOT AS WANTED')]
    return ok, lines


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    if mode not in ('dry', 'write'):
        sys.exit('usage: b808_census.py dry|write')
    ok, cl = controls()
    out = ['b808 -- STEP ZERO, (R418)(3)(e): THE SEAT`S OWN CENSUS OF THE COUNT AT 1, THE TAIL, THE EDGE AND THE NINTH FIELD, AT %s (%s)' % (TAG, REV),
           '', '### written by tools/b808_census.py, committed before its run; read by git show at the tag alone; comments stripped before a line is classified',
           '', '## THE PLANTED CONTROLS'] + cl
    if not ok:
        print(NL.join(out))
        sys.exit('### CONTROLS NOT AS WANTED -- NOTHING WRITTEN')
    rev = git('rev-parse', TAG + '^{commit}').strip()
    if not rev.startswith(REV):
        sys.exit('### %s peels to %s, not %s -- NOTHING WRITTEN' % (TAG, rev[:8], REV))
    files = files_at(rev)
    res = dict((p, classify_file(p, git('show', '%s:%s' % (rev, p)))) for p in files)
    imps = dict((p, r['imports']) for p, r in res.items())
    out += ['', '## THE FILES READ: %d (Schema/ZQ/Fam*.lean and Schema/ZQ/EF/Fam*.lean at %s)' % (len(files), rev[:8])]
    out += ['', '## (i) STATEMENT AND DEFINITION LINES THAT NAME THE COUNT AT 1, THE TAIL OR THE EDGE, FILE BY FILE (stripped text)']
    tot_stmt = tot_proof = 0
    for p in files:
        r = res[p]
        if not r['stmt']:
            continue
        out.append('  %s : %d lines' % (p[len(Z):], len(r['stmt'])))
        for i, o, t, nm, s in r['stmt']:
            out.append('    :%d [%s] (%s) %s' % (i, '+'.join(x for x in (o, t) if x), nm, s[:150]))
        tot_stmt += len(r['stmt'])
    out.append('  TOTAL STATEMENT AND DEFINITION LINES %d' % tot_stmt)
    out += ['', '## (ii) LINES THAT USE THE NINTH FIELD, BY ITS NAME OR THROUGH famR_one_pos (stripped text), each with its kind']
    uses = []
    for p in files:
        for i, c, nm, s in res[p]['ninth']:
            out.append('  %s:%d %s (%s) %s' % (p[len(Z):], i, c, nm, s[:140]))
            if c in ('USE', 'READS'):
                uses.append((p[len(Z):], i))
    out.append('  THE USES IN A PROOF (READS and USE): %s' % ', '.join('%s :%d' % u for u in uses))
    nav = [('%s' % f, l) for f, l in NAV_NINTH]
    same = sorted(uses) == sorted(nav)
    out.append('  BESIDE THE NAVIGATOR`S [T](7)(i) (%s): %s' % (', '.join('%s :%d' % u for u in nav),
               'THE SAME FIVE PLACES' if same else 'DIFFERENT: seat only %s ; navigator only %s' % (
                   sorted(set(uses) - set(nav)), sorted(set(nav) - set(uses)))))
    out += ['', '## (iii) PROOF LINES THAT NAME THE COUNT AT 1, THE TAIL OR THE EDGE (stripped text), counted file by file (the size of the edits)']
    for p in files:
        n = len(res[p]['proof'])
        if n:
            n1 = sum(1 for x in res[p]['proof'] if x[1])
            out.append('  %s : %d lines (of which %d name the count at 1)' % (p[len(Z):], n, n1))
            tot_proof += n
    out.append('  TOTAL PROOF LINES %d' % tot_proof)
    out += ['', '## (iv) BESIDE THE NAVIGATOR`S COUNTS ((R418)(3)(a)), raw text (comments kept, as a script over the text reads) and stripped']
    for f, nv in NAV_ONE.items():
        p = Z + f
        r = res.get(p)
        if not r:
            out.append('  %s : ABSENT at the tag' % f)
            continue
        s1 = sum(1 for x in r['stmt'] + r['proof'] if x[1])
        out.append('  the count at 1, %s : navigator %d ; seat raw %d ; seat stripped %d ; difference raw-navigator %+d' % (f, nv, r['raw_one'], s1, r['raw_one'] - nv))
    others1 = [(p[len(Z):], res[p]['raw_one']) for p in files if res[p]['raw_one'] and p[len(Z):] not in NAV_ONE]
    out.append('  the count at 1 in files the navigator did not name (raw): %s' % (others1 or 'NONE'))
    rb = res[Z + 'FamBound.lean']['raw_tail']
    oth = [(p[len(Z):], res[p]['raw_tail']) for p in files if p != Z + 'FamBound.lean' and res[p]['raw_tail']]
    out.append('  the tail or the edge, FamBound.lean : navigator %d ; seat raw %d ; difference %+d' % (NAV_TAIL_BOUND, rb, rb - NAV_TAIL_BOUND))
    out.append('  the tail or the edge, other files : navigator %d lines in %d files ; seat raw %d lines in %d files ; difference %+d lines, %+d files' % (
        NAV_TAIL_OTHER, NAV_TAIL_OTHER_FILES, sum(n for _, n in oth), len(oth), sum(n for _, n in oth) - NAV_TAIL_OTHER, len(oth) - NAV_TAIL_OTHER_FILES))
    for f, n in oth:
        out.append('    %s %d' % (f, n))
    out += ['', '## (v) FOR EACH FILE OF Schema/ZQ/EF AND FOR FamLogDeriv.lean: ARE ITS THEOREMS STEPS TO THE FOURTH CLAUSE ALONE?',
            '  the first three clauses rest on %s; their import closure at the tag:' % ', '.join(x[len(Z):] for x in CLAUSE13_FILES)]
    clo = closure(CLAUSE13_FILES, imps)
    out.append('    %s' % ', '.join(sorted(x[len(Z):] for x in clo if x.startswith(Z))))
    chain_text = NL.join(NL.join(res[p]['stripped']) for p in CHAIN7)
    four = [p for p in files if p.startswith(Z + 'EF/') or p == Z + 'FamLogDeriv.lean']
    n_alone = 0
    for p in four:
        r = res[p]
        inclo = p in clo
        refs = sorted(set(nm for nm in r['names'] if re.search(r"(?<![\w.'])%s(?![\w'])" % re.escape(nm), chain_text)))
        stripped = NL.join(r['stripped'])
        assembly = bool(re.search(r'\bFamilyBody\b', stripped))
        control = bool(re.search(r'\bcontrol\b', stripped))
        alone = not inclo and not refs
        n_alone += alone
        out.append('  %s : %s ; in the closure %s ; its names in the seven files %d%s%s' % (
            p[len(Z):], 'FOURTH CLAUSE ALONE' if alone else 'NOT FOURTH ALONE', 'YES' if inclo else 'NO', len(refs),
            (' (%s)' % ', '.join(refs)) if refs else '', (' ; STATES A FamilyBody (the assembly: clauses 1 to 3 by the chain, the fourth by this file`s steps)' if assembly else '')
            + (' ; names the control' if control else '')))
    out.append('  FILES FOURTH CLAUSE ALONE %d OF %d' % (n_alone, len(four)))
    out += ['', '### ### **THE CENSUS: %d FILES ; %d STATEMENT AND DEFINITION LINES NAME THE COUNT AT 1, THE TAIL OR THE EDGE ; %d PROOF LINES ; THE NINTH FIELD USED IN A PROOF AT %d PLACES (%s) ; %d OF %d FOURTH-CLAUSE FILES ALONE ; CONTROLS 3 OF 3**' % (
        len(files), tot_stmt, tot_proof, len(uses), 'THE NAVIGATOR`S FIVE' if same else 'NOT THE NAVIGATOR`S FIVE', n_alone, len(four))]
    text = NL.join(out) + NL
    print(text)
    if mode == 'dry':
        print('DRY, NOTHING WRITTEN')
        return
    tmp = OUT + '.part'
    with open(tmp, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(text)
    os.replace(tmp, OUT)
    print('WRITTEN', OUT)


if __name__ == '__main__':
    main()
