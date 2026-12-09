"""b791 (R401)(4)(b): THE THREE DESIGN POINTS' PRINTED READS. Each search prints its pattern and its yield; nothing is classed here and
nothing written in any kernel. Reads SIDE-explicit-formula at v0.49 (6bd94cbf) by git cat-file and git grep, Mathlib at the kernel's pin
(lake-manifest.json) by git grep in its package clone, and the census banks of this act.

  python -X utf8 -u tools/b791_design.py [dry]   -- prints, and banks data/b791_design_points.txt unless `dry`
"""
import json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import b791_census as C

ROOT = C.ROOT
KERNEL = C.KERNEL
MATHLIB = os.path.join(KERNEL, '.lake', 'packages', 'mathlib')


def git(*a, cwd=KERNEL):
    r = subprocess.run(['git', '-C', cwd] + list(a), capture_output=True)
    return r.returncode, r.stdout.decode('utf-8', 'replace')


def pin():
    m = json.load(open(os.path.join(KERNEL, 'lake-manifest.json'), encoding='utf-8'))
    rev = [p['rev'] for p in m['packages'] if p['name'] == 'mathlib'][0]
    _, head = git('rev-parse', 'HEAD', cwd=MATHLIB)
    return rev, head.strip()


def grep_at(rev, pattern, paths, cwd):
    code, out = git('grep', '-n', '-E', pattern, rev, '--', *paths, cwd=cwd)
    hits = [l for l in out.split('\n') if l.strip()]
    return code, hits


def main(dry):
    L = ['b791 -- THE THREE DESIGN POINTS OF (R401)(4)(b), THEIR PRINTED READS (tools/b791_design.py); every search with its pattern and its yield', '']
    R = json.load(open(os.path.join(ROOT, 'data/b791_census_rows.json'), encoding='utf-8'))
    K = json.load(open(os.path.join(ROOT, 'data/b791_census_classes.json'), encoding='utf-8'))['classes']
    # ---- point one
    L.append('## [P](4) DESIGN POINT ONE: THE DECLARATIONS THAT USE r_Q(1) = 2')
    pat1 = r'\brQ_one\b|\bboxF_one\b|\bwQ_one\b|\brQ_half_one\b'
    L.append('  (a) the census rows whose statement or proof names %s (the tool`s uses, comments blanked):' % pat1)
    rx1 = re.compile(pat1)
    users = [r for r in R['rows'] if any(rx1.match(u) for u in r['uses']) or r['name'] in ('rQ_one', 'boxF_one', 'wQ_one')]
    for r in users:
        L.append('      %s :%d %s -- %s' % (r['file'], r['line'], r['name'], K['%s %s' % (r['file'], r['name'])]['class']))
    L.append('      YIELD %d declarations, %d lines' % (len(users), sum(r['length'] for r in users)))
    own = [(k, v) for k, v in K.items() if 'r_Q(1)' in v['ground'] and k.split(' ', 1)[1] not in [u['name'] for u in users]]
    L.append('  (b) beside them, the rows whose seat`s ground names r_Q(1) without the lemma (the recursion`s division and the constants 2 and 4):')
    for k, v in own:
        L.append('      %s -- %s' % (k, v['ground'][:160]))
    L.append('      YIELD %d' % len(own))
    code, hits = grep_at(C.TAG_COMMIT, pat1, ['SIDEExplicitFormula/Schema/ZQ'], KERNEL)
    files = sorted(set(h.split(':')[1] for h in hits))
    L.append('  (c) git grep -E "%s" at %s over Schema/ZQ (comments included, a lead): YIELD %d lines in %d files: %s'
             % (pat1, C.TAG, len(hits), len(files), ', '.join(f.replace('SIDEExplicitFormula/Schema/', '') for f in files)))
    L.append('')
    # ---- point two
    L.append('## [P](5) DESIGN POINT TWO: THE DECLARATIONS OF THE WIDE DIRECTORY THAT READ THE STRIP`S TWO NUMBERS (WideConfig, Wide/Config.lean :28-:38)')
    pat2 = r'\.strip\b|\bstrip\s*:|-1 / 2|3 / 2|\(-1 / 2 : ℝ\)'
    code, wl = git('ls-tree', '-r', '--name-only', C.TAG_COMMIT, '--', 'SIDEExplicitFormula/Schema/Wide')
    rx2 = re.compile(pat2)
    total = 0
    wfiles = [f for f in wl.split('\n') if f.endswith('.lean')]
    for f in wfiles:
        text = C.blob(f)
        code_lines = C.blank_comments(text).split('\n')
        decls = C.declarations(text)
        for kind, name, a, b in decls:
            ln = [a + o for o, l in enumerate(code_lines[a - 1:b]) if rx2.search(l)]
            if ln:
                total += 1
                L.append('      %s :%d-:%d %s %s -- reads at %s' % (f.replace('SIDEExplicitFormula/Schema/', ''), a, b, kind, name, ','.join(':%d' % x for x in ln)))
    L.append('  pattern "%s" over the %d files of Schema/Wide at %s, comments blanked: YIELD %d declarations' % (pat2, len(wfiles), C.TAG, total))
    code, sh = grep_at(C.TAG_COMMIT, r'\.strip\b', ['SIDEExplicitFormula'], KERNEL)
    L.append('  beside it, git grep -E "\\.strip\\b" over SIDEExplicitFormula at %s (every reader of a configuration`s strip field, any class, comments included): YIELD %d lines' % (C.TAG, len(sh)))
    for h in sh:
        p = h.split(':')
        L.append('      %s :%s' % (p[1].replace('SIDEExplicitFormula/', ''), p[2]))
    L.append('')
    # ---- point three
    rev, head = pin()
    L.append('## [P](6) DESIGN POINT THREE: THE KERNEL OF MATHLIB FOR EACH TIER, AT THE KERNEL`S PIN')
    L.append('  the pin: lake-manifest.json mathlib rev %s ; the package clone`s HEAD %s ; %s' % (rev, head, 'EQUAL' if rev == head else 'NOT EQUAL'))
    L.append('  the control`s own use at %s: Schema/ZQ/Theta.lean :86 HurwitzZeta.evenKernel at the shift n/2 in UnitAddCircle, :110 HurwitzZeta.evenKernel_functional_equation' % C.TAG)
    # mended forward at its dry ((R401)(2)(w)): Mathlib states these as `lemma`; the first matcher read `theorem` alone and yielded 0 for
    # names the control's Theta.lean calls at v0.49 -- each pattern now takes either keyword, and the names Theta.lean calls are a positive
    # control: each must yield at least 1 or the read is NOT AS WANTED
    D = r'(theorem|lemma|def|noncomputable def) '
    pats = (('the even kernel`s inversion, for every shift a : UnitAddCircle', D + r'evenKernel_functional_equation\b', True),
            ('the even kernel as a sum over Z at a real shift', D + r'hasSum_int_evenKernel\b', True),
            ('the cosine kernel as a sum over Z (the character cos 2 pi a k)', D + r'hasSum_int_cosKernel\b', True),
            ('the definition of the even kernel', D + r'evenKernel\b', True),
            ('the two-variable Jacobi theta`s inversion at a general z', D + r'jacobiTheta₂_functional_equation\b', False),
            ('a theta of a general positive definite binary quadratic form', r'theta.*QuadraticForm|QuadraticForm.*theta|Epstein', False))
    found = {}
    ctl = []
    for what, p, control in pats:
        code, hits = grep_at(rev, p, ['Mathlib'], MATHLIB)
        found[p] = hits
        if control:
            ctl.append(len(hits) >= 1)
        L.append('  pattern "%s" (%s): YIELD %d%s%s' % (p, what, len(hits), ' [a name Theta.lean calls: the positive control]' if control else '',
                                                    (' -- ' + ' ; '.join(':'.join(h.split(':')[1:3]) for h in hits[:3])) if hits else ''))
    L.append('  THE POSITIVE CONTROL: %d of %d names Theta.lean calls found at the pin -- %s' % (sum(ctl), len(ctl), 'AS WANTED' if all(ctl) else 'NOT AS WANTED'))
    L.append('')
    print('\n'.join(L))
    if not dry:
        with open(os.path.join(ROOT, 'data/b791_design_points.txt'), 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(L) + '\n')
        print('WRITTEN data/b791_design_points.txt')
    else:
        print('DRY, NOTHING WRITTEN')


if __name__ == '__main__':
    main('dry' in sys.argv[1:])
