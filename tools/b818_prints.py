# -*- coding: utf-8 -*-
"""tools/b818_prints.py -- (R428)(2)(cr), (5), (6): THE AXIOM PRINTS OF EVERY CITED NAME OF THE LIST OF (4), IN (P)'S FORM, as b793's bank:
"<name>: axioms <profile>, <kernel> at <commit>, run <id>; read at <file> :<line>" (or "built at the seat" in the place of the run), the
profile the print's own list ("none" where it reads "does not depend on any axioms"), the file and line the declaration's at the cited tag as
the list of (4) gives them (data/b818_print_list.json). Carried from tools/b793_prints.py by (R428)(2)(cr): its kernels set to the twelve
and its clause letters to (R428)'s; its form of a line, its profile, its append-only bank (a pushed bank takes appends only, b793 defect).

ONE SECTION A CALL, in the order of (5) and then (6), each appended under its own head once its kernel is read, and refused where a section
before it in ORDER does not yet stand or where its own stands already ((R428)(2)(cs): "the order of the sections in the bank is the order
of (5)"):
  M24 AR BJ CN CO GT LM RC SP TV   (5)(a), (5)(b): the run's read row in data/b818_dispatch_rows.json and its downloaded axioms file;
                                   M24 with b757's banked line of units24_iso_signs set beside its own ((5)); a kernel with no read row
                                   takes --cause, one of CAUSES, and its names print NOT PRINTED with it
  MT                               (5)(c): SIDE-meta built at the seat, data/b818_meta_prints.txt's line of the cited name
  FB                               (5)(d): SIDE-frobenius's tag and branch rebuild-b721 read at the remote (one ls-remote), the files that
                                   differ between them, and b723's run 40885967139 (data/b723_axiom.txt :120 to :131)
  FD CP SM                         (6)(a): the seven lines banked at b783 and b793, each tag read at its remote (one ls-remote a call)
  EF                               (6)(b): MAP_OF_LEAN.md :170 and :172 at the gated HEAD and SIDE-explicit-formula's list at v0.61
  foot                             the count by kernel and the verdict line, appended last

THE CLASSIFIER, the one function every line passes through ((R428)(5)(e), (f)): a cited name with no axioms line, or not declared at its
kernel's cited tag, is NOT PRINTED; a print line whose commit is not the tag's commit is a lead and NOT PRINTED AT THE TAG, both commits
printed; a print line at the tag's commit is PRINTED, flagged where its profile holds an axiom outside the three standard ones.
THE THREE CONTROLS OF (2)(cr), run before any section that rests on them, through the classifier: a planted name that stands at no tag of its
kernel (NOT PRINTED); a planted print line whose commit is not the tag's (a lead, NOT PRINTED AT THE TAG); SIDE-simplicity's banked line at
its tag v0.1.2 (PRINTED).

  python -X utf8 -u tools/b818_prints.py control [--bank]        the three controls (data/b818_prints_control.txt with --bank)
  python -X utf8 -u tools/b818_prints.py section <S> dry|write [--cause <CAUSE>]
  python -X utf8 -u tools/b818_prints.py foot dry|write
Read only of every kernel and of the gated repository; no folder of the host printed; nothing fetched but the ls-remote of a section.
"""
import io
import json
import os
import re
import subprocess
import sys
import time
import types

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
for p_ in (T, os.path.join(T, 'standing')):
    if p_ not in sys.path:
        sys.path.insert(0, p_)
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b770_controls as B   # noqa: E402  (its pure readers: axioms_of, _f)

NL = '\n'
RUNS = 'D:/b818-runs'
STANDARD = ('propext', 'Classical.choice', 'Quot.sound')
OUT = os.path.join(D, 'b818_axiom_prints.txt')
CONTROL_BANK = os.path.join(D, 'b818_prints_control.txt')
GD = 'D:/Leveled-Foundations-Safe'
KEYS = {'M24': 'SIDE-dirichlet-mod-24', 'AR': 'SIDE-archimedean', 'BJ': 'SIDE-bijection', 'CN': 'SIDE-class-number-anomaly', 'CO': 'SIDE-cosmo',
        'GT': 'SIDE-grh-transfer', 'LM': 'SIDE-li-map', 'RC': 'SIDE-rcurve', 'SP': 'SIDE-spinor', 'TV': 'SIDE-trivium', 'MT': 'SIDE-meta',
        'FB': 'SIDE-frobenius', 'FD': 'SIDE-fano-darkness', 'CP': 'SIDE-compression', 'SM': 'SIDE-simplicity', 'EF': 'SIDE-explicit-formula'}
TAGS = {'M24': 'v0.2.0', 'AR': 'v0.1.1', 'BJ': 'v0.2.1', 'CN': 'v0.2.1', 'CO': 'v0.3.1', 'GT': 'v0.5.1', 'LM': 'v0.1.1', 'RC': 'v0.1.1',
        'SP': 'v0.1.2', 'TV': 'v0.1.2', 'MT': 'v0.3', 'FB': 'v0.1.0', 'FD': 'v0.1.0', 'CP': 'v0.2.0', 'SM': 'v0.1.2', 'EF': 'v0.61'}
ORDER = ('M24', 'AR', 'BJ', 'CN', 'CO', 'GT', 'LM', 'RC', 'SP', 'TV', 'MT', 'FB', 'FD', 'CP', 'SM', 'EF')
DISPATCHED = ORDER[:10]
CLAUSE = dict([('M24', '(5)(a)')] + [(k, '(5)(b)') for k in DISPATCHED[1:]] + [('MT', '(5)(c)'), ('FB', '(5)(d)'), ('FD', '(6)(a)'),
                                                                                ('CP', '(6)(a)'), ('SM', '(6)(a)'), ('EF', '(6)(b)')])
CAUSES = ('THE TAG READS ANOTHER COMMIT', 'NOT IN THE LIST AT THE TAG', 'NOT BEGUN', 'THE RUN NOT RETURNED', 'THE DISPATCH REFUSED')
FB_BRANCH, FB_RUN, FB_FILES = 'rebuild-b721', '40885967139', ('.github/workflows/build-module.yml', 'print_targets.txt')
# ### the banked lines (6)(a) copies, each read at step zero (scratch banked818.py) and set from (R428)(6)(a)'s own words
COPIES = {'FD': ('b783_axiom_prints.txt', (161, 162, 163, 164, 165)), 'CP': ('b793_axiom_prints.txt', (365,)), 'SM': ('b793_axiom_prints.txt', (374,))}
B757 = ('b757_outcomes.txt', 90, 'SIDEDirichletMod24.units24_iso_signs', '43836415096')   # ### (5): b757's run 43836415096 built e5ebdd15
PLINE = re.compile(r'^\s*(\S+): axioms (none|\[[^\]]*\]), (SIDE-[\w-]+) at ([0-9a-f]{7,40}), (run (\d+)|built at the seat)')


def git(repo, *a):
    r = subprocess.run(['git', '-C', repo] + list(a), capture_output=True)
    return r.stdout.decode('utf-8', 'replace').replace('\r', '') if r.returncode == 0 else None


def now():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def profile(a):
    return 'none' if not a else '[%s]' % ', '.join(a)


def prof_of(s):
    return () if s == 'none' else tuple(x.strip() for x in s.strip('[]').split(',') if x.strip())


def plist():
    return json.load(io.open(os.path.join(D, 'b818_print_list.json'), encoding='utf-8'))


def cited(k):
    """[(name, tag, commit8, path, line)] the list of (4)'s names in kernel k."""
    return sorted((n['name'], n['places'][0]['tag'], n['places'][0]['commit'], n['places'][0]['path'], n['places'][0]['line'])
                  for n in plist()['names'] if n['kernel'] == KEYS[k])


_BUILDER = {}


def builder():
    """the Lean map builder committed in the gated repository, from its blob at the gated HEAD (its decl_rx, as tools/b818_list.py loads it)."""
    if not _BUILDER:
        head = git(GD, 'rev-parse', 'HEAD').strip()
        src = git(GD, 'cat-file', '-p', '%s:build_lean_map.py' % head)
        M = types.ModuleType('build_lean_map_%s' % head[:8])
        exec(compile(src, 'build_lean_map.py@%s' % head[:8], 'exec'), M.__dict__)
        _BUILDER['B'] = M
    return _BUILDER['B']


def declared_at(kernel, commit, name):
    """[(path, line)] where `name` is declared at `commit` of the kernel, by the builder's finder over the tree's .lean files."""
    rx = builder().decl_rx(name)
    out = []
    for p in (git('D:/' + kernel, 'ls-tree', '-r', '--name-only', commit) or '').split(NL):
        if p.endswith('.lean'):
            out += [(p, i) for i, l in enumerate((git('D:/' + kernel, 'show', '%s:%s' % (commit, p)) or '').split(NL), 1) if rx.match(l)]
    return out


def classify(name, kernel, tag, tag_commit, line_commit, axioms, declared):
    """(verdict, words) for one cited name. Pure in its arguments: `declared` whether the name is declared at the tag's commit;
    `line_commit` the commit the print line built (None where there is no line); `axioms` the print's tuple, or None."""
    if not declared:
        return 'NOT PRINTED', 'NOT DECLARED AT THE TAG: no declaration of %s at %s %s' % (name, tag, tag_commit[:8])
    if axioms is None or line_commit is None:
        return 'NOT PRINTED', 'NO AXIOMS LINE'
    if not tag_commit.startswith(line_commit[:8]) and not line_commit.startswith(tag_commit[:8]):
        return 'NOT PRINTED AT THE TAG', 'a lead and not a print at the tag: %s at %s, the tag %s at %s' % (profile(axioms), line_commit[:8], tag, tag_commit[:8])
    out = sorted(set(axioms) - set(STANDARD))
    return 'PRINTED', ('OUTSIDE THE STANDARD THREE: %s' % ', '.join(out)) if out else 'within the standard three'


def remote_refs(kernel):
    r = subprocess.run(['git', '-C', 'D:/' + kernel, 'ls-remote', 'origin'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    return (dict((l.split('\t')[1], l.split('\t')[0]) for l in r.stdout.split(NL) if '\t' in l), r.returncode)


def peeled(refs, tag):
    return refs.get('refs/tags/%s^{}' % tag) or refs.get('refs/tags/' + tag)


# ================================================================================ the three controls of (2)(cr)
def controls():
    out = []
    sm = io.open(os.path.join(D, 'b793_axiom_prints.txt'), encoding='utf-8').read().split(NL)[374 - 1]
    m = PLINE.match(sm)
    refs, rc = remote_refs('SIDE-simplicity')
    tc = peeled(refs, 'v0.1.2') or ''
    planted = 'SIDESimplicity.noSuchDeclarationPlanted818'
    d0 = declared_at('SIDE-simplicity', tc or '967f747c', planted)
    v0 = classify(planted, 'SIDE-simplicity', 'v0.1.2', tc, tc, ('propext',), bool(d0))
    out.append(('a planted name that stands at no tag of its kernel reads NOT PRINTED', v0[0] == 'NOT PRINTED' and not d0, '%s ; %s' % v0))
    nm = m.group(1) if m else ''
    d1 = declared_at('SIDE-simplicity', tc or '967f747c', nm)
    lead = '049d17f0'   # ### b698's banked print of the same name at the README cut's tip, its tree the tag's (data/b793_events.txt (31))
    v1 = classify(nm, 'SIDE-simplicity', 'v0.1.2', tc, lead, prof_of(m.group(2)) if m else None, bool(d1))
    out.append(('a planted print line whose commit is not the tag`s reads as a lead and not as a print at the tag', v1[0] == 'NOT PRINTED AT THE TAG',
                '%s ; %s' % v1))
    v2 = classify(nm, 'SIDE-simplicity', 'v0.1.2', tc, m.group(4) if m else None, prof_of(m.group(2)) if m else None, bool(d1))
    out.append(('SIDE-simplicity`s banked line at its tag (data/b793_axiom_prints.txt :374) reads PRINTED', v2[0] == 'PRINTED' and bool(m) and rc == 0,
                '%s ; %s ; the tag v0.1.2 at the remote %s ; the line`s commit %s' % (v2 + ((tc or 'NOT READ')[:8], m.group(4) if m else 'NOT READ'))))
    return out


def cmd_control(argv):
    out = controls()
    L = ['## THE THREE CONTROLS OF (R428)(2)(cr), through the classifier of tools/b818_prints.py (%s)' % now()]
    L += ['  %s -- %s -- %s' % ('AS WANTED' if ok else 'NOT AS WANTED', n, d) for n, ok, d in out]
    good = sum(1 for _n, ok, _d in out if ok)
    L.append('### ### **THE PRINT TOOL`S CONTROLS: %d OF %d AS WANTED.**' % (good, len(out)))
    print(NL.join(L))
    if '--bank' in argv:
        with io.open(CONTROL_BANK, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write('b818 -- THE CONTROLS OF tools/b818_prints.py, (R428)(2)(cr), run before any section that rests on them' + NL + NL + NL.join(L) + NL)
        print('written data/b818_prints_control.txt')
    return 0 if good == len(out) else 1


# ================================================================================ the sections
def drows():
    p = os.path.join(D, 'b818_dispatch_rows.json')
    return json.load(io.open(p, encoding='utf-8')) if os.path.exists(p) else []


def tag_line(k, refs, rc):
    pk = peeled(refs, TAGS[k])
    return pk, '  THE TAG AT THE REMOTE: %s peeled %s ; main %s%s' % (TAGS[k], (pk or 'ABSENT')[:8], (refs.get('refs/heads/main') or '-')[:8],
                                                                     '' if rc == 0 else ' ; THE REMOTE READ REFUSED')


def sec_dispatched(k, cause):
    names = cited(k)
    refs, rc = remote_refs(KEYS[k])
    pk, tl = tag_line(k, refs, rc)
    rows = drows()
    disp = [r for r in rows if r.get('kind') in ('dispatch', 'dispatch_refused') and r.get('kernel') == KEYS[k]]
    reads = [r for r in rows if r.get('kind') == 'read' and r.get('kernel') == KEYS[k]]
    L, c = [], dict(cited=len(names), printed=0, outside=0, not_printed=0)
    if not reads:
        if cause not in CAUSES:
            sys.exit('### NO RUN READ IN %s: a section with no read row takes --cause, one of %s -- nothing written' % (KEYS[k], ' | '.join(CAUSES)))
        d = disp[0] if disp else {}
        L.append('## %s, %s: the cited tag %s ; %s%s' % (KEYS[k], CLAUSE[k], TAGS[k], cause,
                                                         (' ; dispatch %s, run %s' % (d.get('n'), d.get('run'))) if d else ' ; no dispatch sent'))
        L.append(tl)
        for n, _t, c8, path, line in names:
            c['not_printed'] += 1
            L.append('    %s: NOT PRINTED, %s ; the map`s commit %s%s ; read at %s :%d' % (n, cause, c8, (', the remote`s ' + pk[:8]) if pk and not pk.startswith(c8) else '',
                                                                                     path, line))
        return L, c
    r, d = reads[-1], ([x for x in disp if int(x.get('run') or 0) == int(reads[-1]['run'])] or [{}])[0]
    sha = d.get('sha') or ''
    art = os.path.join(RUNS, '%s-%s' % (k.lower(), r['run']), 'build-module-%s' % r['run'])
    ax = B.axioms_of(B._f(art, 'axioms.txt'))
    built = r.get('built_ref') or ''
    L.append('## %s, %s: dispatch %s (item %s), run %s, the ref sent %s through the workflow at %s; the cited tag %s' % (
        KEYS[k], CLAUSE[k], d.get('n'), d.get('item'), r['run'], sha[:8], r.get('at_ref'), TAGS[k]))
    L.append(tl)
    L.append('  THE READ: verdict %s ; build exit %s ; the ref built %s (%s) ; the axioms print %s ; the axioms file %s lines, sha256 %s ; sorryAx %s' % (
        r.get('verdict'), r.get('build_exit'), built[:8] or 'NONE', 'EQUAL TO THE REF SENT' if r.get('built_equal') else 'NOT EQUAL', r.get('axioms_print'),
        r.get('axioms_file_lines'), (r.get('axioms_sha256') or '')[:16], 'present' if r.get('sorryAx') else 'absent'))
    if r.get('verdict') != 'KERNEL':
        why = [x for x in (r.get('errors') or []) if x][:1]
        L.append('  THE CAUSE, A LINE FROM THE LOG: %s' % (why[0][:200] if why else 'NO ERROR LINE ; verdict %s' % r.get('verdict')))
    L.append('  THE CITED NAMES, ONE LINE EACH (%d):' % len(names))
    for n, _t, c8, path, line in names:
        dec = declared_at(KEYS[k], pk or c8, n)
        line_commit = built if (r.get('verdict') == 'KERNEL' and built) else None
        v, w = classify(n, KEYS[k], TAGS[k], pk or '', line_commit, ax.get(n), bool(dec) and bool(pk) and pk.startswith(c8))
        if v == 'PRINTED':
            c['printed'] += 1
            c['outside'] += w.startswith('OUTSIDE')
            L.append('    %s: axioms %s, %s at %s, run %s; read at %s :%d%s' % (n, profile(ax[n]), KEYS[k], pk[:8], r['run'], path, line,
                                                                              '  ### ' + w if w.startswith('OUTSIDE') else ''))
        else:
            c['not_printed'] += 1
            L.append('    %s: %s, %s ; run %s ; read at %s :%d' % (n, v, w, r['run'], path, line))
    if k == 'M24':
        b = io.open(os.path.join(D, B757[0]), encoding='utf-8').read().split(NL)[B757[1] - 1]
        mine = [l for l in L if l.strip().startswith(B757[2] + ':')]
        L.append('  BESIDE IT ((5)): b757`s banked line of %s, run %s at e5ebdd15 (data/%s :%d): %s ; this act`s: %s' % (
            B757[2], B757[3], B757[0], B757[1], ' '.join(b.split()), mine[0].strip() if mine else 'NO LINE'))
    return L, c


def sec_meta():
    names = cited('MT')
    refs, rc = remote_refs(KEYS['MT'])
    pk, tl = tag_line('MT', refs, rc)
    p = os.path.join(D, 'b818_meta_prints.txt')
    if not os.path.exists(p):
        sys.exit('### data/b818_meta_prints.txt NOT WRITTEN -- the build at the seat comes first ((5)(c)); nothing written')
    t = io.open(p, encoding='utf-8').read().split(NL)
    v = [l for l in t if l.startswith('### VERDICT')]
    L = ['## SIDE-meta, (5)(c): built at the seat from the blobs at the tag`s commit, outside every tracked tree (data/b818_meta_prints.txt, %s)' % (
        v[0][4:] if v else 'NO VERDICT LINE'), tl]
    c = dict(cited=len(names), printed=0, outside=0, not_printed=0)
    for n, _t, c8, path, line in names:
        hit = [(i, PLINE.match(l)) for i, l in enumerate(t, 1) if PLINE.match(l) and PLINE.match(l).group(1) == n]
        i, m = hit[0] if hit else (None, None)
        dec = declared_at(KEYS['MT'], pk or c8, n)
        vv, w = classify(n, KEYS['MT'], TAGS['MT'], pk or '', m.group(4) if m else None, prof_of(m.group(2)) if m else None,
                         bool(dec) and bool(pk) and pk.startswith(c8))
        if vv == 'PRINTED':
            c['printed'] += 1
            c['outside'] += w.startswith('OUTSIDE')
            L.append('    %s: axioms %s, SIDE-meta at %s, built at the seat; read at %s :%d (data/b818_meta_prints.txt :%d)%s' % (
                n, m.group(2), pk[:8], path, line, i, '  ### ' + w if w.startswith('OUTSIDE') else ''))
        else:
            c['not_printed'] += 1
            L.append('    %s: %s, %s ; read at %s :%d' % (n, vv, w, path, line))
    return L, c


def sec_frobenius():
    names = cited('FB')
    refs, rc = remote_refs(KEYS['FB'])
    pk = peeled(refs, TAGS['FB'])
    br = refs.get('refs/heads/' + FB_BRANCH)
    loc_t = (git('D:/SIDE-frobenius', 'rev-parse', TAGS['FB'] + '^{commit}') or '').strip()
    loc_b = (git('D:/SIDE-frobenius', 'rev-parse', '--verify', '-q', 'origin/' + FB_BRANCH) or '').strip()
    diff = (git('D:/SIDE-frobenius', 'diff', '--name-only', '%s..%s' % (pk, br)) or '').split() if pk and br else []
    par = (git('D:/SIDE-frobenius', 'rev-list', '--parents', '-n', '1', br) or '').split() if br else []
    ab = git('D:/relay', 'show', 'HEAD:data/b723_axiom.txt').split(NL)
    run_line = ab[123 - 1]
    two = sorted(diff) == sorted(FB_FILES)
    L = ['## SIDE-frobenius, (5)(d): the tag %s and the branch %s read at the remote (one ls-remote), the files that differ between them, and b723`s run %s' % (
        TAGS['FB'], FB_BRANCH, FB_RUN)]
    L.append('  THE TAG AT THE REMOTE: %s peeled %s (the local clone %s) ; THE BRANCH %s at the remote %s (the local tracking ref %s), its parent %s%s' % (
        TAGS['FB'], (pk or 'ABSENT')[:8], loc_t[:8], FB_BRANCH, (br or 'ABSENT')[:8], loc_b[:8] or 'NONE', ' '.join(x[:8] for x in par[1:]) or 'NONE',
        '' if rc == 0 else ' ; THE REMOTE READ REFUSED'))
    L.append('  THE FILES THAT DIFFER BETWEEN THE TAG AND THE BRANCH (%d): %s ; %s' % (len(diff), ', '.join(diff) or 'NONE',
                                                                                    'THE TWO FILES (5)(d) NAMES AND NO OTHER' if two else 'NOT THE TWO FILES ALONE'))
    L.append('  THE RUN: %s (data/b723_axiom.txt :123)' % ' '.join(run_line.split())[:240])
    c = dict(cited=len(names), printed_over=0, not_printed=0, outside=0)
    for n, _t, c8, path, line in names:
        hit = [(i, l) for i, l in enumerate(ab, 1) if 120 <= i <= 131 and "'%s' depends on axioms:" % n in l]
        if not two or not hit or not pk or not pk.startswith(c8) or not br or not loc_b.startswith(br[:8]):
            c['not_printed'] += 1
            L.append('    %s: NOT PRINTED AT THE TAG ; the files that differ %s ; read at %s :%d' % (n, ', '.join(diff) or 'NONE READ', path, line))
            continue
        i, l = hit[0]
        a = prof_of(l.split('depends on axioms:')[1].strip())
        out = sorted(set(a) - set(STANDARD))
        c['printed_over'] += 1
        c['outside'] += bool(out)
        L.append('    %s: axioms %s, SIDE-frobenius PRINTED OVER THE TAG`S SOURCES at %s (%s %s), run %s at %s, the two files %s; read at %s :%d (data/b723_axiom.txt :%d)%s' % (
            n, profile(a), br[:8], TAGS['FB'], pk[:8], FB_RUN, br[:8], ' and '.join(FB_FILES), path, line, i, '  ### OUTSIDE THE STANDARD THREE: ' + ', '.join(out) if out else ''))
    return L, c


def sec_copied(k):
    names = cited(k)
    refs, rc = remote_refs(KEYS[k])
    pk, tl = tag_line(k, refs, rc)
    bank, lines = COPIES[k]
    src = io.open(os.path.join(D, bank), encoding='utf-8').read().split(NL)
    L = ['## %s, (6)(a): the tag read at the remote, the banked line%s copied from data/%s :%s as read' % (
        KEYS[k], 's' if len(lines) > 1 else '', bank, ', :'.join(str(i) for i in lines)), tl]
    c = dict(cited=len(names), stands=0, not_printed=0, outside=0)
    for i in lines:
        m = PLINE.match(src[i - 1])
        own = [x for x in names if m and x[0] == m.group(1)]
        ok = bool(m) and bool(pk) and pk.startswith(m.group(4)[:8]) and bool(own) and own[0][2] == m.group(4)[:8]
        c['stands' if ok else 'not_printed'] += 1
        c['outside'] += bool(m) and bool(set(prof_of(m.group(2))) - set(STANDARD))
        L.append('    %s%s' % (src[i - 1].strip(), '' if ok else '  ### THE TAG READS ANOTHER COMMIT THAN THE BANKED LINE`S, OR THE NAME NOT IN THE LIST: the remote %s' % (pk or 'ABSENT')[:8]))
    missing = [x[0] for x in names if not any(PLINE.match(src[i - 1]) and PLINE.match(src[i - 1]).group(1) == x[0] for i in lines)]
    if missing:
        L.append('  ### NAMES OF THE LIST WITH NO BANKED LINE COPIED: %s' % ', '.join(missing))
    return L, c


def sec_ef():
    head = git(GD, 'rev-parse', 'HEAD').strip()
    mp = git(GD, 'show', '%s:MAP_OF_LEAN.md' % head).split(NL)
    tc = (git('D:/SIDE-explicit-formula', 'rev-parse', 'v0.61^{commit}') or '').strip()
    pt = git('D:/SIDE-explicit-formula', 'show', '%s:print_targets.txt' % tc) or ''
    toks = set(l.split()[-1] for l in pt.split(NL) if l.strip() and not l.strip().startswith('#'))
    L = ['## SIDE-explicit-formula, (6)(b): MAP_OF_LEAN.md :170 and :172 at the gated HEAD %s, read beside the kernel`s list of names at v0.61 (%s, print_targets.txt, %d names); nothing built, no list written' % (
        head[:8], tc[:8], len(toks))]
    c = dict(rows=0, definition_in=0, statement_in=0)
    for ln in (170, 172):
        cells = [x.strip() for x in mp[ln - 1].split(' | ')]
        full = cells[0].strip('|` ')
        defin = full.split('.')[-1] in ('famLead',) or full.endswith('famLead')
        st = [x for x in re.findall(r'`([^`]+)`', cells[5] if len(cells) > 5 else '') if '.' in x and x != full]
        L.append('  :%d %s ; the Status cell: %s' % (ln, full, cells[5][:200] if len(cells) > 5 else 'NOT READ'))
        L.append('      %s IN THE LIST AT v0.61: %s%s' % (full, 'YES' if full in toks else 'NO',
                                                       ''.join(' ; %s IN THE LIST: %s' % (s, 'YES' if s in toks else 'NO') for s in st)))
        c['rows'] += 1
        c['definition_in' if defin else 'statement_in'] += full in toks
    return L, c


def bank_text():
    return io.open(OUT, encoding='utf-8').read() if os.path.exists(OUT) else None


def stands(text, k):
    return text is not None and any(l.startswith('## %s, ' % KEYS[k]) for l in text.split(NL))


def cmd_section(k, mode, cause):
    if k not in ORDER:
        sys.exit('### NOT A SECTION OF (R428)(5) OR (6): %r (%s)' % (k, ' '.join(ORDER)))
    text = bank_text()
    if stands(text, k):
        sys.exit('### THE SECTION OF %s STANDS ALREADY -- nothing written (a pushed bank takes appends only)' % KEYS[k])
    before = [x for x in ORDER[:ORDER.index(k)] if not stands(text, x)]
    if before:
        sys.exit('### THE SECTIONS BEFORE %s NOT YET WRITTEN: %s -- the order of the sections is the order of (5) ((R428)(2)(cs)); nothing written' % (
            KEYS[k], ', '.join(KEYS[x] for x in before)))
    if k in DISPATCHED:
        L, c = sec_dispatched(k, cause)
    elif k == 'MT':
        L, c = sec_meta()
    elif k == 'FB':
        L, c = sec_frobenius()
    elif k == 'EF':
        L, c = sec_ef()
    else:
        L, c = sec_copied(k)
    head = [] if text is not None else [
        'b818 -- (R428)(5), (6): THE AXIOM PRINTS OF EVERY CITED NAME OF THE LIST OF (4), IN (P)`S FORM (tools/b818_prints.py)', '',
        '### Each line "<name>: axioms <profile>, <kernel> at <commit>, run <id>; read at <file> :<line>" ("built at the seat" in the place of the run),',
        '### the profile the print`s own list, "none" where the print reads "does not depend on any axioms"; the commit the cited tag`s, read at the',
        '### remote; the file and line the declaration`s at the cited tag (data/b818_print_list.json). One section a kernel in the order of (5), then (6),',
        '### each appended once its kernel is read; every line above a section stands as pushed. No kernel written; no tag cut.', '']
    add = head + ['### appended %s by tools/b818_prints.py: the section of %s; every line above stands as pushed' % (now(), KEYS[k])] + L + [
        '  THE SECTION`S COUNT: ' + ', '.join('%s %s' % kv for kv in sorted(c.items())), '']
    out = (text or '') + NL.join(add) + NL
    print(NL.join(add))
    if mode == 'write':
        with io.open(OUT + '.tmp', 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(out)
        os.replace(OUT + '.tmp', OUT)
        print('appended to data/b818_axiom_prints.txt: %d lines now' % out.count(NL))


def cmd_foot(mode):
    text = bank_text()
    missing = [k for k in ORDER if not stands(text, k)]
    if missing:
        sys.exit('### THE SECTIONS NOT YET WRITTEN: %s -- no foot' % ', '.join(KEYS[k] for k in missing))
    if '### ### **b818 THE AXIOM PRINTS' in text:
        sys.exit('### THE FOOT STANDS ALREADY -- nothing written')
    cnt = [l for l in text.split(NL) if l.startswith('  THE SECTION`S COUNT: ')]
    secs = [l[3:].split(',')[0] for l in text.split(NL) if l.startswith('## SIDE-')]
    tot = dict(printed=0, printed_over=0, stands=0, not_printed=0, outside=0)
    for l in cnt:
        for kk, vv in re.findall(r'(\w+) (\d+)', l[len('  THE SECTION`S COUNT: '):]):
            if kk in tot:
                tot[kk] += int(vv)
    nps = [l.strip() for l in text.split(NL) if re.match(r'^    \S+: NOT PRINTED', l)]
    outs = [l.strip() for l in text.split(NL) if '### OUTSIDE THE STANDARD THREE' in l]
    L = ['## THE COUNT BY KERNEL: ' + ' ; '.join('%s: %s' % (s, c[len('  THE SECTION`S COUNT: '):]) for s, c in zip(secs, cnt)),
         '## THE NAMES NOT PRINTED (%d):' % len(nps)] + ['    ' + x for x in nps] + ['## THE NAMES OUTSIDE THE STANDARD THREE (%d):' % len(outs)] + ['    ' + x for x in outs]
    L.append('### ### **b818 THE AXIOM PRINTS: PRINTED %d ; PRINTED OVER THE TAG`S SOURCES %d ; STANDING FROM b783 AND b793 %d ; NOT PRINTED %d ; OUTSIDE THE STANDARD THREE %d.**' % (
        tot['printed'], tot['printed_over'], tot['stands'], tot['not_printed'], tot['outside']))
    print(NL.join(L))
    if mode == 'write':
        with io.open(OUT + '.tmp', 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(text + '### appended %s by tools/b818_prints.py: the foot; every line above stands as pushed' % now() + NL + NL.join(L) + NL)
        os.replace(OUT + '.tmp', OUT)
        print('appended the foot to data/b818_axiom_prints.txt')


def main(argv):
    if argv[:1] == ['control']:
        return cmd_control(argv[1:])
    if argv[:1] == ['section'] and len(argv) >= 3 and argv[2] in ('dry', 'write'):
        cause = argv[argv.index('--cause') + 1] if '--cause' in argv and argv.index('--cause') + 1 < len(argv) else None
        return cmd_section(argv[1], argv[2], cause)
    if argv[:1] == ['foot'] and len(argv) == 2 and argv[1] in ('dry', 'write'):
        return cmd_foot(argv[1])
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]) or 0)
