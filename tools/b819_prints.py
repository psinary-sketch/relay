# -*- coding: utf-8 -*-
"""tools/b819_prints.py -- (R429)(2)(cu), (4), (5): THE NAME AND ITS CAUSE, AND ITS AXIOM PRINT, IN (P)'S FORM, as b818's bank:
"<name>: axioms <profile>, <kernel> at <commit>, run <id>; read at <file> :<line>", the profile the print's own list ("none" where it reads
"does not depend on any axioms"), the file and line the declaration's at the cited tag as b818's list gives them (data/b818_print_list.json).
Carried from tools/b818_prints.py by (R429)(2)(cu) ("the print tool with its kernels set to the one"): its form of a line, its profile, its
classifier, its append-only bank (b819's own bank, data/b819_axiom_prints.txt; b818's stands as pushed and is not edited, (5)).

ONE SECTION A CALL, in this order, each appended under its own head, refused where a section before it does not yet stand or its own stands:
  HEAD   (4): the name and its cause, read and banked in the head of the bank: the tag at the remote (one ls-remote) against the commit the
         map cites; the lakefile at the tag's commit (its library, its globs, a root file of the library's name or none); the line of the
         workflow at main that writes the imports; b818's run's read (data/b818_axiom_prints.txt :56 to :60); the modules of the library's
         folder at the tag's commit in git's order; the name's line in print_targets.txt at the tag. Each printed as (4) says it or not.
  GT     (5)(a), (b), (c): dispatch 1's read row in data/b819_dispatch_rows.json and its downloaded axioms file; with no read row, --cause
  GT2    (5)(d): dispatch 2's, the second course; written only where dispatch 2 was rowed; the names the other modules declare printed as
         unknown counted apart and no finding
  foot   the count and the verdict line, appended last
Every line from a run's log or print has its folders masked ((5)(c): "the cause is printed in a line from the log with no folder").

THE CLASSIFIER, the one function every line passes through: a cited name with no axioms line, or not declared at its kernel's cited tag, is
NOT PRINTED; a print line whose commit is not the tag's commit is a lead and NOT PRINTED AT THE TAG; a print line at the tag's commit is
PRINTED, flagged where its profile holds an axiom outside the three standard ones.
THE FOUR CONTROLS OF (R429)(2)(cu), run before the run that rests on them, through the classifier: the three of (R428)(2)(cr), a planted name
that stands at no tag of its kernel (NOT PRINTED), a planted print line whose commit is not the tag's (NOT PRINTED AT THE TAG) and
SIDE-simplicity's banked line at its tag v0.1.2 (PRINTED); and the fourth, b818's section for this kernel, a run that built and printed no
line (run 49720932264, its read row and data/b818_axiom_prints.txt :56 to :60), which must read NOT PRINTED and not PRINTED.

  python -X utf8 -u tools/b819_prints.py control [--bank]        the four controls (data/b819_prints_control.txt with --bank)
  python -X utf8 -u tools/b819_prints.py section <S> dry|write [--cause <CAUSE>]
  python -X utf8 -u tools/b819_prints.py foot dry|write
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
RUNS = 'D:/b819-runs'
STANDARD = ('propext', 'Classical.choice', 'Quot.sound')
OUT = os.path.join(D, 'b819_axiom_prints.txt')
CONTROL_BANK = os.path.join(D, 'b819_prints_control.txt')
GD = 'D:/Leveled-Foundations-Safe'
KEYS = {'GT': 'SIDE-grh-transfer', 'GT2': 'SIDE-grh-transfer', 'HEAD': 'SIDE-grh-transfer'}
TAGS = {'GT': 'v0.5.1', 'GT2': 'v0.5.1', 'HEAD': 'v0.5.1'}   # ### (R429)(4): the cited tag
ORDER = ('HEAD', 'GT', 'GT2')
DISPATCHED = ('GT', 'GT2')
ITEM = {'GT': 'printsGT', 'GT2': 'printsGT2'}   # ### tools/b819_controls.py's items: (5)(a) dispatch 1, (5)(d) dispatch 2
CLAUSE = {'GT': '(5)(a)', 'GT2': '(5)(d)'}
CAUSES = ('THE TAG READS ANOTHER COMMIT', 'THE RUN NOT RETURNED', 'THE DISPATCH REFUSED')
NAME = 'SIDEGRHTransfer.grh_structural_exhaustiveness_proved'
FOLDER = 'SIDEGRHTransfer'
B818_RUN = '49720932264'   # ### b818's run in this kernel, data/b818_axiom_prints.txt :56 to :60


def mask(s):
    """(R429)(5)(c): a line from a run's log or print with no folder: each quoted or bare absolute path set to a placeholder."""
    s = re.sub(r"'(/[^']*|[A-Za-z]:[\\/][^']*)'", "'<the runner`s folder>'", s or '')
    return re.sub(r'(?<![\w.])(/home/[^\s:\'"]+|/github/[^\s:\'"]+|[A-Za-z]:[\\/][^\s:\'"]+)', '<the runner`s folder>', s)


def unknown_lines(axt):
    """(R429)(5)(d), (10): the lines of the axioms file that print a name as unknown, counted apart and no finding."""
    return [l for l in (axt or '').replace('\r', '').split(NL) if 'unknown' in l.lower()]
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
    planted = 'SIDESimplicity.noSuchDeclarationPlanted819'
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
    # ### (R429)(2)(cu), the fourth: b818's section for this kernel, a run that built and printed no line, read through the classifier from its
    # ### read row and its downloaded axioms file, must read NOT PRINTED and not PRINTED; the bank's own line :60 read beside it
    rows = json.load(io.open(os.path.join(D, 'b818_dispatch_rows.json'), encoding='utf-8'))
    rr = [r for r in rows if r.get('kind') == 'read' and str(r.get('run')) == B818_RUN]
    r8 = rr[0] if rr else {}
    art8 = os.path.join('D:/b818-runs', 'gt-%s' % B818_RUN, 'build-module-%s' % B818_RUN)
    axt8 = B._f(art8, 'axioms.txt') if os.path.isdir(art8) else ''
    ax8 = B.axioms_of(axt8)
    tgt = (git('D:/SIDE-grh-transfer', 'rev-parse', 'v0.5.1^{commit}') or '').strip()
    d8 = declared_at('SIDE-grh-transfer', tgt or '6e149db3', NAME)
    lc8 = r8.get('built_ref') if (r8.get('verdict') == 'KERNEL' and r8.get('built_ref')) else None
    v3 = classify(NAME, 'SIDE-grh-transfer', 'v0.5.1', tgt, lc8, ax8.get(NAME), bool(d8))
    bank8 = io.open(os.path.join(D, 'b818_axiom_prints.txt'), encoding='utf-8').read().split(NL)
    l60 = bank8[60 - 1] if len(bank8) >= 60 else ''
    out.append(('b818`s section for SIDE-grh-transfer (run %s, built %s, its axioms file %s, data/b818_axiom_prints.txt :60) reads NOT PRINTED and not PRINTED' % (
        B818_RUN, (r8.get('built_ref') or 'NONE')[:8], 'read, %d lines' % len(axt8.replace('\r', '').rstrip(NL).split(NL)) if axt8 else 'NOT FOUND'),
        bool(r8) and v3[0] == 'NOT PRINTED' and l60.strip().startswith(NAME + ': NOT PRINTED') and bool(d8),
        '%s ; %s ; the bank`s :60 %s' % (v3 + (mask(l60.strip())[:90],))))
    return out


def cmd_control(argv):
    out = controls()
    L = ['## THE FOUR CONTROLS OF (R429)(2)(cu), through the classifier of tools/b819_prints.py (%s)' % now()]
    L += ['  %s -- %s -- %s' % ('AS WANTED' if ok else 'NOT AS WANTED', n, d) for n, ok, d in out]
    good = sum(1 for _n, ok, _d in out if ok)
    L.append('### ### **THE PRINT TOOL`S CONTROLS: %d OF %d AS WANTED.**' % (good, len(out)))
    print(NL.join(L))
    if '--bank' in argv:
        with io.open(CONTROL_BANK, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write('b819 -- THE CONTROLS OF tools/b819_prints.py, (R429)(2)(cu), run before the run that rests on them' + NL + NL + NL.join(L) + NL)
        print('written data/b819_prints_control.txt')
    return 0 if good == len(out) else 1


# ================================================================================ the sections
def drows():
    p = os.path.join(D, 'b819_dispatch_rows.json')   # ### b819's own rows; b818's read by the fourth control alone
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
    disp = [r for r in rows if r.get('kind') in ('dispatch', 'dispatch_refused') and r.get('kernel') == KEYS[k] and r.get('item') == ITEM[k]]
    runs_ = set(str(r.get('run')) for r in disp if r.get('run'))
    reads = [r for r in rows if r.get('kind') == 'read' and r.get('kernel') == KEYS[k] and str(r.get('run')) in runs_]
    L, c = [], dict(cited=len(names), printed=0, outside=0, not_printed=0, unknown_lines=0)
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
    art = os.path.join(RUNS, 'gt-%s' % r['run'], 'build-module-%s' % r['run'])   # ### tools/b819_controls.py's folder, by the kernel's key GT
    axt = B._f(art, 'axioms.txt')
    ax = B.axioms_of(axt)
    unk = unknown_lines(axt)
    c['unknown_lines'] = len(unk)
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
    L.append('  THE TARGET SENT: %s' % (d.get('target') or 'NONE'))
    L.append('  THE LINES PRINTING A NAME AS UNKNOWN ((5)(d), (10); counted apart, no finding): %d' % len(unk))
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
    return [mask(x) for x in L], c


def sec_head():
    """(R429)(4): the name and its cause, each read printed as (4) says it or not."""
    K_ = 'D:/SIDE-grh-transfer'
    names = cited('GT')
    n0 = [x for x in names if x[0] == NAME]
    c8, path, line = (n0[0][2], n0[0][3], n0[0][4]) if n0 else ('', '', 0)
    refs, rc = remote_refs(KEYS['HEAD'])
    pk = peeled(refs, TAGS['HEAD']) or ''
    lf = git(K_, 'show', '%s:lakefile.lean' % (pk or c8)) or ''
    libs = re.findall(r'^\s*lean_lib\s+[«]?([A-Za-z_][A-Za-z0-9_]*)', lf, re.M)
    globs = re.findall(r'globs\s*:=\s*#\[([^\]]*)\]', lf)
    root = git(K_, 'cat-file', '-e', '%s:%s.lean' % (pk or c8, FOLDER))
    wf = (git(K_, 'show', 'main:.github/workflows/build-module.yml') or '').split(NL)
    imp = [(i, l.strip()) for i, l in enumerate(wf, 1) if 'import $m' in l and '$TARGET' in l]
    ls = (git(K_, 'ls-tree', '-r', '--name-only', pk or c8, FOLDER + '/') or '').split(NL)
    fold = [p[:-5].replace('/', '.') for p in ls if p.startswith(FOLDER + '/') and p.endswith('.lean')]
    pt = (git(K_, 'show', '%s:print_targets.txt' % (pk or c8)) or '').split(NL)
    ptl = [i for i, l in enumerate(pt, 1) if l.strip() == NAME]
    b8 = io.open(os.path.join(D, 'b818_axiom_prints.txt'), encoding='utf-8').read().split(NL)
    rows8 = io.open(os.path.join(D, 'b818_print_rows.txt'), encoding='utf-8').read().split(NL)
    mp = (git(GD, 'show', 'HEAD:MAP_OF_LEAN.md') or '').split(NL)
    mrow = [(i, l) for i, l in enumerate(mp, 1) if NAME.split('.')[-1] in l and 'grh' in l.lower()]
    tag_eq = bool(pk) and pk.startswith(c8)
    # ### b819 mend: the row reads "(BALANCE_AND_POSITIVITY_v1_0_7.md :140), T1 |" (data/b818_print_rows.txt :30, read), not "| T1 |"
    t1ok = len(rows8) >= 30 and NAME in rows8[30 - 1] and '), T1 |' in rows8[30 - 1] and rows8[30 - 1].rstrip().endswith('| WAITS')
    reads = [
        ('THE TAG AT THE REMOTE (one ls-remote): %s peeled %s ; main %s ; the commit the map cites %s (data/b818_print_list.json, the gated map`s row %s)' % (
            TAGS['HEAD'], (pk or 'ABSENT')[:8], (refs.get('refs/heads/main') or '-')[:8], c8,
            ', '.join(':%d' % i for i, _l in mrow[:2]) or 'NOT FOUND'), tag_eq and rc == 0),
        ('THE LAKEFILE AT THE TAG`S COMMIT: lakefile.lean, its libraries %s, its globs %s ; a root file %s.lean at the commit: %s' % (
            libs, [g.strip() for g in globs], FOLDER, 'PRESENT' if root is not None else 'NONE'), libs == [FOLDER] and root is None and any('submodules' in g for g in globs)),
        ('THE LINE OF THE WORKFLOW AT main THAT WRITES THE IMPORTS: %s' % ('; '.join(':%d %s' % x for x in imp) or 'NOT FOUND'), len(imp) == 1),
        ('b818`S RUN %s: %s ; %s' % (B818_RUN, mask(b8[58 - 1].strip())[:600] if len(b8) >= 58 else 'NOT READ', b8[60 - 1].strip()[:120] if len(b8) >= 60 else 'NOT READ'),
         len(b8) >= 60 and 'object file' in b8[58 - 1] and 'of module %s does not exist' % FOLDER in b8[58 - 1] and b8[60 - 1].strip().startswith(NAME + ': NOT PRINTED')),
        ('THE NAME: declared at %s :%d at the tag (b818`s list) ; in print_targets.txt at the tag at %s ; cited by the row T1 of Balance and Positivity (data/b818_print_rows.txt :30: %s)' % (
            path, line, ', '.join(':%d' % i for i in ptl) or 'NOT FOUND', 'T1, WAITS' if t1ok else 'NOT AS READ'),
         path == 'SIDEGRHTransfer/GRHBridge.lean' and line == 139 and ptl == [21] and t1ok),
    ]
    L = ['## (R429)(4): THE NAME AND ITS CAUSE, %s in %s at %s' % (NAME, KEYS['HEAD'], TAGS['HEAD'])]
    for w, ok in reads:
        L.append('  %s -- %s' % (w, 'AS (4) SAYS' if ok else 'NOT AS (4) SAYS'))
    L.append('  THE MODULES OF THE LIBRARY`S FOLDER %s/ AT %s, IN THE ORDER GIT LISTS THEM (%d), THE TARGET OF (5)(a): %s' % (FOLDER, (pk or c8)[:8], len(fold), ' '.join(fold)))
    if not tag_eq:
        L.append('    %s: NOT PRINTED, THE TAG READS ANOTHER COMMIT ; the remote %s, the map %s ; read at %s :%d -- no run is sent, the kernel goes to the navigator ((4))' % (
            NAME, (pk or 'ABSENT')[:8], c8, path, line))
    c = dict(reads=len(reads), as_said=sum(1 for _w, ok in reads if ok), modules=len(fold), tag_equal=int(tag_eq))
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
    return text is not None and any(l.startswith('### appended ') and l.endswith('the section %s; every line above stands as pushed' % k) for l in text.split(NL))


def cmd_section(k, mode, cause):
    if k not in ORDER:
        sys.exit('### NOT A SECTION OF (R429)(4) OR (5): %r (%s)' % (k, ' '.join(ORDER)))
    text = bank_text()
    if stands(text, k):
        sys.exit('### THE SECTION %s STANDS ALREADY -- nothing written (a pushed bank takes appends only)' % k)
    before = [x for x in ORDER[:ORDER.index(k)] if not stands(text, x)]
    if before:
        sys.exit('### THE SECTIONS BEFORE %s NOT YET WRITTEN: %s -- the order (4), (5)(a), (5)(d); nothing written' % (k, ', '.join(before)))
    if k == 'GT2' and not [r for r in drows() if r.get('item') == 'printsGT2' and r.get('kind') in ('dispatch', 'dispatch_refused')]:
        sys.exit('### NO DISPATCH 2 ROWED: the second course of (5)(d) not taken; no section GT2 -- nothing written')
    if k in DISPATCHED:
        L, c = sec_dispatched(k, cause)
    else:
        L, c = sec_head()
    head = [] if text is not None else [
        'b819 -- (R429)(4), (5): THE NAME AND ITS CAUSE, AND ITS AXIOM PRINT, IN (P)`S FORM (tools/b819_prints.py)', '',
        '### Each line "<name>: axioms <profile>, <kernel> at <commit>, run <id>; read at <file> :<line>", the profile the print`s own list, "none"',
        '### where the print reads "does not depend on any axioms"; the commit the cited tag`s, read at the remote; the file and line the declaration`s',
        '### at the cited tag (data/b818_print_list.json). The head of (4), then the run of (5)(a), then the second course of (5)(d) where taken, each',
        '### appended once read; every line above a section stands as pushed; folders masked ((5)(c)). b818`s bank stands as pushed. No kernel written; no tag cut.', '']
    add = head + ['### appended %s by tools/b819_prints.py: the section %s; every line above stands as pushed' % (now(), k)] + L + [
        '  THE SECTION`S COUNT: ' + ', '.join('%s %s' % kv for kv in sorted(c.items())), '']
    out = (text or '') + NL.join(add) + NL
    print(NL.join(add))
    if mode == 'write':
        with io.open(OUT + '.tmp', 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(out)
        os.replace(OUT + '.tmp', OUT)
        print('appended to data/b819_axiom_prints.txt: %d lines now' % out.count(NL))


def cmd_foot(mode):
    text = bank_text()
    used2 = bool([r for r in drows() if r.get('item') == 'printsGT2' and r.get('kind') in ('dispatch', 'dispatch_refused')])
    missing = [k for k in ORDER if not stands(text, k) and (k != 'GT2' or used2)]
    if missing:
        sys.exit('### THE SECTIONS NOT YET WRITTEN: %s -- no foot' % ', '.join(missing))
    if '### ### **b819 THE AXIOM PRINT' in text:
        sys.exit('### THE FOOT STANDS ALREADY -- nothing written')
    cnt = [l for l in text.split(NL) if l.startswith('  THE SECTION`S COUNT: ') and 'cited' in l]
    secs = [l[3:].split(':')[0] for l in text.split(NL) if l.startswith('## SIDE-')]
    tot = dict(printed=0, not_printed=0, outside=0, unknown_lines=0)
    for l in cnt:
        for kk, vv in re.findall(r'(\w+) (\d+)', l[len('  THE SECTION`S COUNT: '):]):
            if kk in tot:
                tot[kk] += int(vv)
    lines = text.split(NL)
    nps = [l.strip() for l in lines if re.match(r'^    \S+: NOT PRINTED', l)]
    pr = [l.strip() for l in lines if re.match(r'^    %s: axioms ' % re.escape(NAME), l)]
    outs = [l.strip() for l in lines if '### OUTSIDE THE STANDARD THREE' in l]
    hd = [l for l in lines if l.startswith('  THE SECTION`S COUNT: ') and 'as_said' in l]
    L = ['## THE COUNT BY RUN: ' + ' ; '.join('%s: %s' % (s, c[len('  THE SECTION`S COUNT: '):]) for s, c in zip(secs, cnt)),
         '## THE HEAD OF (4): %s' % (hd[0][len('  THE SECTION`S COUNT: '):] if hd else 'NOT FOUND'),
         '## THE SECOND COURSE OF (5)(d): %s' % ('USED' if used2 else 'NOT USED'),
         '## THE NAME`S LINES PRINTED (%d):' % len(pr)] + ['    ' + x for x in pr] + ['## THE NAME`S LINES NOT PRINTED (%d):' % len(nps)] + ['    ' + x for x in nps] + [
         '## THE NAMES OUTSIDE THE STANDARD THREE (%d):' % len(outs)] + ['    ' + x for x in outs]
    L.append('### ### **b819 THE AXIOM PRINT OF %s: %s ; RUNS READ %d ; THE SECOND COURSE %s ; LINES PRINTING A NAME AS UNKNOWN %d ; OUTSIDE THE STANDARD THREE %d.**' % (
        NAME, 'PRINTED' if pr else 'NOT PRINTED', len(cnt), 'USED' if used2 else 'NOT USED', tot['unknown_lines'], tot['outside']))
    print(NL.join(L))
    if mode == 'write':
        with io.open(OUT + '.tmp', 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(text + '### appended %s by tools/b819_prints.py: the foot; every line above stands as pushed' % now() + NL + NL.join(L) + NL)
        os.replace(OUT + '.tmp', OUT)
        print('appended the foot to data/b819_axiom_prints.txt')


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
