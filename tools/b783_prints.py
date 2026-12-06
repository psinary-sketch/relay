# -*- coding: utf-8 -*-
"""tools/b783_prints.py -- b783, (R393)(5), (6) AND (6)(a): THE FOUR TAGS AND THE PRINTS AT THEM, EACH NAME IN (P)'S FORM. Written by the
Write tool and committed before any run of it. Read only, save the bank.

  python -X utf8 -I -u tools/b783_prints.py controls           the planted and live controls
  python -X utf8 -I -u tools/b783_prints.py read [--bank]      --bank writes data/b783_axiom_prints.txt (exclusive create)

For each kernel this act dispatched: the tag of (5) read from its gated push's capture and from the clone (annotated, peeled to the commit),
the prints run at the tag read from its artifact folder (the build's exit, the ref built, the axioms file's lines, digest and profiles, any
line that is not a print), the names the act added to the kernel's print targets between the tag before (the tag the ruling's SCOPE READ
names) and this tag, each sorted into the act's statements of (4) and the names (6)(a) lists (data/b783_print_names.json), and each printed
as b774 printed its own: "<name>: axioms <profile>, <kernel> at <commit>, run <id>; read at <file> :<line>", the line the declaration's at
the tag; for (6)(a)'s names the papers and lines that cite them follow. SIDE-fano-darkness's five from data/b783_fano_prints.txt, built at
the seat. The names (6)(a) lists in a kernel this act does not build, each with its kernel. The names no target reaches and the names absent
at the tag, each named or NONE. No line of a kernel is banked: names, profiles, files, line numbers, commits and runs alone.
"""
import hashlib
import io
import json
import os
import re
import sys
import time
from collections import Counter

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b783_printnames as PN   # noqa: E402  (git, kdir, the kernel names: committed at relay 3af9e4f4)
import b783_cells as CE        # noqa: E402  (prints_of, decl_at: committed at relay d0d3f5a1)
import b783_controls as C      # noqa: E402  (the run's artifact folder: _art, _f)

NL = '\n'
EF, SK, LV = PN.EF, PN.SK, PN.LV
FANO = 'SIDE-fano-darkness'
BANK = os.path.join(D, 'b783_axiom_prints.txt')
SK_TABLE = '.github/workflows/build-module.yml'
# ### kernel, tag, the tag's commit, the tag before, its commit, the commit dispatched last before the tag, dispatch, item, run, the targets' file
TAGS = [
    (EF, 'v0.48', '3ab82ec1', 'v0.47', 'f1bb361f', '75d79b62', 6, 'printsEF', '47598596941', 'print_targets.txt'),
    (SK, 'v1.10', '96a474d5', 'v1.9', '4705c562', '2559f8a1', 7, 'printsSK', '47598838028', SK_TABLE),
    (LV, 'v0.16.0', '836ec050', 'v0.15.0', '803b29d6', '44d3bde0', 8, 'printsLV', '47599029658', 'print_targets.txt'),
]
CAPTURE = {EF: 'b783_SIDE-explicit-formula_push-b783-printsef_push_out.txt', SK: 'b783_SIDE-kernel_push-b783-printssk_push_out.txt',
           LV: 'b783_SIDE-lv-conservation_push-b783-printslv_push_out.txt', FANO: 'b783_SIDE-fano-darkness_push-b783-fanotag_push_out.txt'}
FANO_TAG = ('v0.1.0', '0f6ce5b1')
PRINT = re.compile(r"^'(.+)' (depends on axioms:|does not depend on any axioms)")


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def show(repo, rev, path):
    return (PN.git(repo, 'show', '%s:%s' % (rev, path)) or '').replace('\r', '')


def table_rows(text):
    """SIDE-kernel's print table: the rows of the heredoc into out/prints/table.txt, each (module, [names])."""
    ls = text.split(NL)
    at = [i for i, l in enumerate(ls) if "out/prints/table.txt <<'EOF'" in l]
    if len(at) != 1:
        return None
    out = []
    for l in ls[at[0] + 1:]:
        if l.strip() == 'EOF':
            return out
        p = l.split()
        if len(p) >= 2:
            out.append((p[0], p[1:]))
    return None


def target_pairs(text, sk):
    """the targets as (module or None, full name), in order."""
    if sk:
        rows = table_rows(text)
        return None if rows is None else [(m, n) for m, ns in rows for n in ns]
    out = []
    for l in text.split(NL):
        p = l.split()
        if len(p) == 2:
            out.append((p[0], p[1]))
        elif len(p) == 1:
            out.append((None, p[0]))
    return out


def added(old, new):
    o = set(old)
    return [x for x in new if x not in o]


def capture_reads(text, tag):
    """from a gated push's capture: the main read back, the tag made (commit, object) and its peel (local, remote); the last of each."""
    rb = re.findall(r'main read back at the remote: ([0-9a-f]{40})', text)
    mk = re.findall(r'tag %s made at the read-back ([0-9a-f]{40}) \(([0-9a-f]{40})\)' % re.escape(tag), text)
    pl = re.findall(r'tag %s peeled local ([0-9a-f]{40}) remote ([0-9a-f]{40})' % re.escape(tag), text)
    return (rb[-1] if rb else None), (mk[-1] if mk else None), (pl[-1] if pl else None)


def axioms_read(text):
    ls = text.split(NL)
    prints, other = [], []
    for l in ls:
        if not l.strip() or l[:1] in ' \t':
            continue
        m = PRINT.match(l)
        (prints if m else other).append(m.group(1) if m else l)
    prof = Counter()
    for n in prints:
        prof[profile(text, n)] += 1
    return prints, other, prof


def profile(text, full):
    p = CE.prints_of(text, full)
    return None if p is None else ('none' if p == '[] (none)' else p)


def where(repo, rev, path, full):
    last = full.split('.')[-1]
    return CE.decl_at(repo, rev, path, last)


def kernel_section(k, tag, rev, btag, brev, last, n, item, run, tfile, rows_json, out, tally):
    repo = PN.kdir(k)
    full = (PN.git(repo, 'rev-parse', '--verify', rev + '^{commit}') or '').strip()
    tobj = (PN.git(repo, 'rev-parse', '--verify', 'refs/tags/' + tag) or '').strip()
    tpeel = (PN.git(repo, 'rev-parse', '--verify', tag + '^{commit}') or '').strip()
    ttype = (PN.git(repo, 'cat-file', '-t', 'refs/tags/' + tag) or '').strip()
    cap = io.open(os.path.join(D, CAPTURE[k]), encoding='utf-8').read() if os.path.exists(os.path.join(D, CAPTURE[k])) else ''
    rb, mk, pl = capture_reads(cap, tag)
    art = C._art({EF: 'EF', SK: 'SK', LV: 'LV'}[k], run)
    ax = C._f(art, 'axioms.txt').replace('\r', '')
    bexit = C._f(art, 'build_exit.txt').strip()
    ref = C._f(art, 'ref.txt')
    prints, other, prof = axioms_read(ax)
    out.append('## %s, (6) and (6)(a): dispatch %d (item %s), run %s, at main %s = the tag %s, the targets` file %s' % (k, n, item, run, rev, tag, tfile))
    tag_ok = bool(full) and tpeel == full and ttype == 'tag' and mk is not None and mk[0] == full and pl is not None and pl[0] == pl[1] == full and rb == full
    out.append('  THE TAG: %s, annotated (%s), its object %s, peeled to %s at the clone ; the capture: main read back %s, the tag made at %s (object %s), '
               'peeled local %s remote %s ; %s' % (tag, ttype or 'NOT READ', tobj[:8] or '-', tpeel[:8] or '-', (rb or '-')[:8], (mk[0] if mk else '-')[:8],
                                                 (mk[1] if mk else '-')[:8], (pl[0] if pl else '-')[:8], (pl[1] if pl else '-')[:8],
                                                 'EQUAL, EACH AT %s' % full[:8] if tag_ok else 'NOT EQUAL, FOR THE HAND READ'))
    out.append('  THE READ: build exit %s ; the ref built %s ; the axioms file %d lines, sha256 %s, print lines %d: %s ; other lines %d%s ; sorryAx %s' % (
        bexit or 'NOT READ', 'EQUAL' if full and full in ref else 'NOT READ AS %s' % rev, ax.count(NL), hashlib.sha256(ax.encode('utf-8')).hexdigest()[:16] if ax else '-',
        len(prints), ', '.join('%d %s' % (c, p) for p, c in prof.most_common()), len(other),
        (' (' + ' | '.join(o[:100] for o in other[:3]) + ')') if other else '', 'PRESENT' if 'sorryAx' in ax else 'absent'))
    since = [p for p in (PN.git(repo, 'diff', '--name-only', last, rev) or '').split(NL) if p]
    lean = [p for p in (PN.git(repo, 'diff', '--name-only', brev, rev, '--', '*.lean') or '').split(NL) if p]
    out.append('  THE COMMITS SINCE THE LAST DISPATCH (%s to %s): %s ; the .lean files since %s (%s): %s' % (last, rev, ', '.join(since) or 'NONE', btag, brev, ', '.join(lean) or 'NONE'))
    sk = k == SK
    old = target_pairs(show(repo, brev, tfile), sk)
    new = target_pairs(show(repo, rev, tfile), sk)
    if old is None or new is None:
        out.append('  THE TARGETS NOT READ -- NOTHING PRINTED FOR THIS KERNEL')
        tally['unread'] += 1
        return
    add = added(old, new)
    want = dict((r['full'], r) for r in rows_json if r.get('kernel') == k and r.get('outcome') == 'RESOLVED')
    cites = {}
    for r in rows_json:
        if r.get('kernel') == k and r.get('outcome') == 'RESOLVED':
            cites.setdefault(r['full'], []).append('%s :%d' % (r['paper'], r['line']))
    newfiles = [p for p in (PN.git(repo, 'diff', '--name-only', '--diff-filter=A', brev, rev, '--', '*.lean') or '').split(NL) if p]
    act = [(m, f) for m, f in add if f not in want]
    sixa = [(m, f) for m, f in add if f in want]
    out.append('  THE TARGETS ADDED SINCE %s: %d ; the act`s statements of (4) %d ; the names (6)(a) lists %d (of %d in its list for this kernel)' % (
        btag, len(add), len(act), len(sixa), len(set(want))))
    for title, group in (('THE ACT`S STATEMENTS OF (4), AT THE TAG', act), ('(6)(a)`S NAMES, EACH WITH THE PAPERS AND LINES THAT CITE IT', sixa)):
        out.append('  %s:' % title)
        for m, f in group:
            if f in want:
                path = want[f]['path']    # ### the file (6)(a)'s list resolved the name in
            elif m:
                path = m.replace('.', '/') + '.lean'
            else:
                hit = [p for p in newfiles if where(repo, rev, p, f)]
                path = hit[0] if len(hit) == 1 else None
            ls = where(repo, rev, path, f) if path else []
            pr = profile(ax, f)
            tally['lines'] += 1
            tally['act' if group is act else 'sixa'] += 1
            if pr is None:
                tally['unprinted'].append('%s (%s)' % (f, k))
            else:
                tally['prof'][pr] += 1
            if not ls:
                tally['unplaced'].append('%s (%s)' % (f, k))
            line = '    %s: axioms %s, %s at %s, run %s; read at %s :%s' % (f, pr or 'NOT PRINTED', k, rev, run, path or 'NO FILE', ls[0] if ls else 'NOT FOUND')
            if len(ls) > 1:
                line += ' (also %s)' % ', '.join(':%d' % x for x in ls[1:])
            if group is sixa:
                line += ' ; cited at %s' % ', '.join(cites.get(f, []))
            out.append(line)
    tally['missing6a'] += len(set(want) - set(f for _m, f in sixa))
    tally['tags'].append((k, tag, tag_ok))


def read(bank=False):
    j = json.load(io.open(os.path.join(D, 'b783_print_names.json'), encoding='utf-8'))
    rows = j['rows']
    out = ['b783 -- THE AXIOM PRINTS OF (R393)(6) AND (6)(a) AT THE TAGS OF (5): EACH KERNEL`S PRINTS RUN AT ITS TAG, SIDE-fano-darkness BUILT AT THE SEAT,',
           'AND THE NAMES (6)(a) LISTS IN KERNELS THIS ACT DOES NOT BUILD (%s)' % utc()[:10], '',
           '### Each printed line in (P)`s form, as b774`s: "<name>: axioms <profile>, <kernel> at <commit>, run <id>; read at <file> :<line>", the line the',
           '### declaration`s at the tag. The profile is the print`s own list; "none" where the print reads "does not depend on any axioms". Written by',
           '### tools/b783_prints.py read --bank, committed before its run; the names the act added to each kernel`s targets read from the targets` file at',
           '### the tag before and at the tag; (6)(a)`s list from data/b783_print_names.json. Each statement of (4) was read at its text before its run',
           '### was read (data/b783_second_cut.txt). No tag is moved; each was cut by tools/push_gated.sh after main`s read-back.', '']
    tally = {'lines': 0, 'act': 0, 'sixa': 0, 'prof': Counter(), 'unprinted': [], 'unplaced': [], 'missing6a': 0, 'unread': 0, 'tags': []}
    for t in TAGS:
        kernel_section(*t, rows_json=rows, out=out, tally=tally)
        out.append('')
    # ### SIDE-fano-darkness
    fp = io.open(os.path.join(D, 'b783_fano_prints.txt'), encoding='utf-8').read().split(NL)
    fl = [(i + 1, l) for i, l in enumerate(fp) if l.startswith('    FanoTwoDarkness.') and ': axioms ' in l]
    repo = PN.kdir(FANO)
    tpeel = (PN.git(repo, 'rev-parse', '--verify', FANO_TAG[0] + '^{commit}') or '').strip()
    ttype = (PN.git(repo, 'cat-file', '-t', 'refs/tags/' + FANO_TAG[0]) or '').strip()
    cap = io.open(os.path.join(D, CAPTURE[FANO]), encoding='utf-8').read() if os.path.exists(os.path.join(D, CAPTURE[FANO])) else ''
    rb, mk, pl = capture_reads(cap, FANO_TAG[0])
    fok = tpeel.startswith(FANO_TAG[1]) and ttype == 'tag' and rb == tpeel and mk is not None and mk[0] == tpeel and pl is not None and pl[0] == pl[1] == tpeel
    out.append('## %s, (4)(k) and (5): built at the seat at %s, the kernel taking no commit; the tag %s cut there' % (FANO, FANO_TAG[1], FANO_TAG[0]))
    out.append('  THE TAG: %s, annotated (%s), its object %s, peeled to %s at the clone ; the capture: main read back %s (no push of main: the remote`s main '
               'stood at it), the tag made at %s, peeled local %s remote %s ; %s' % (
                   FANO_TAG[0], ttype or 'NOT READ', (mk[1] if mk else '-')[:8], tpeel[:8] or '-', (rb or '-')[:8], (mk[0] if mk else '-')[:8],
                   (pl[0] if pl else '-')[:8], (pl[1] if pl else '-')[:8], 'EQUAL, EACH AT %s' % tpeel[:8] if fok else 'NOT EQUAL, FOR THE HAND READ'))
    out.append('  THE FIVE, from data/b783_fano_prints.txt at the lines given (built at the seat, no run):')
    for i, l in fl:
        out.append('  %s (data/b783_fano_prints.txt :%d)' % (l, i))
        tally['prof'][re.search(r': axioms (\[[^\]]*\]|none),', l).group(1)] += 1
    tally['tags'].append((FANO, FANO_TAG[0], fok))
    out.append('')
    # ### (6)(a)'s names in kernels this act does not build
    other = [r for r in rows if r.get('kernel') not in (EF, SK, LV)]
    out.append('## (6)(a)`S NAMES IN KERNELS THIS ACT DOES NOT BUILD, EACH STANDING UNDER W-ORD-PRINT-TARGETS: %d cites, %d names' % (
        len(other), len(set((r.get('kernel'), r.get('full') or r.get('name')) for r in other))))
    for r in other:
        out.append('    %s: %s ; cited at %s :%d' % (r.get('full') or r.get('name'), r.get('kernel') or 'NO KERNEL', r['paper'], r['line']))
    out.append('')
    out.append("## NAMES THE KERNELS' TARGETS CANNOT REACH ((6)): %s" % ('NONE. Every name added to a target printed at its tag.' if not tally['unprinted'] and not tally['unread']
                                                                      else '; '.join(tally['unprinted']) or 'A TARGETS FILE NOT READ'))
    out.append('## NAMES ABSENT AT THE TAG ((6)(a)): %s' % ('NONE. Each name of the list stands among its kernel`s targets at the tag.' if not tally['missing6a'] else '%d' % tally['missing6a']))
    out.append('## DECLARATIONS NOT PLACED AT THE TAG: %s' % ('NONE.' if not tally['unplaced'] else '; '.join(tally['unplaced']) + ' -- FOR THE HAND READ'))
    out.append('')
    out.append('## THE COUNT: lines printed in (P)`s form at the three dispatched kernels %d (the act`s statements %d, (6)(a)`s names %d) and %d at %s ; '
               'profiles over all %d: %s ; not printed %d ; not placed %d ; absent %d ; the tags %d, each EQUAL at the clone and at the remote: %s' % (
                   tally['lines'], tally['act'], tally['sixa'], len(fl), FANO, tally['lines'] + len(fl),
                   ', '.join('%d %s' % (c, p) for p, c in tally['prof'].most_common()), len(tally['unprinted']), len(tally['unplaced']), tally['missing6a'],
                   len(tally['tags']), 'YES' if all(ok for _k, _t, ok in tally['tags']) else 'NO (%s)' % ', '.join('%s %s' % (k, t) for k, t, ok in tally['tags'] if not ok)))
    txt = NL.join(out) + NL
    print(txt)
    if bank:
        with io.open(BANK, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(txt)
        print('written data/b783_axiom_prints.txt (%d lines)' % txt.count(NL))


def controls():
    ok = []

    def case(what, f):
        try:
            v = bool(f())
        except Exception as e:    # noqa: BLE001
            v = False
            what += ' (raised %s)' % type(e).__name__
        ok.append(v)
        print('  CONTROL %-86s %s' % (what, 'AS WANTED' if v else 'NOT AS WANTED'))
    yml = "steps:\n  - run: |\n      cat > out/prints/table.txt <<'EOF'\n          Kernel.A A.x A.y\n          Bridge.B b\n      EOF\n      Kernel.C c\n"
    case('table_rows: the heredoc`s rows alone, not a row-shaped line after EOF', lambda: table_rows(yml) == [('Kernel.A', ['A.x', 'A.y']), ('Bridge.B', ['b'])])
    case('table_rows: no heredoc read as None, not as empty', lambda: table_rows('Kernel.A A.x\n') is None)
    case('target_pairs: "<module> <name>" and a bare name', lambda: target_pairs('M.a M.a.x\nN.y\n\n', False) == [('M.a', 'M.a.x'), (None, 'N.y')])
    case('added: the new not in the old, in order, an inserted line found', lambda: added([(None, 'a'), (None, 'c')], [(None, 'a'), (None, 'b'), (None, 'c'), (None, 'd')]) == [(None, 'b'), (None, 'd')])
    cap = ('push_gated: main read back at the remote: %s\npush_gated: tag v9 made at the read-back %s (%s)\npush_gated: tag v9 peeled local %s remote %s\n' % (
        'a' * 40, 'a' * 40, 'b' * 40, 'a' * 40, 'a' * 40))
    case('capture_reads: the read-back, the tag made and its peel', lambda: capture_reads(cap, 'v9') == ('a' * 40, ('a' * 40, 'b' * 40), ('a' * 40, 'a' * 40)))
    case('capture_reads: another tag`s lines not read as this tag`s', lambda: capture_reads(cap, 'v1')[1:] == (None, None))
    ax = "'A.b' depends on axioms: [propext,\n Quot.sound]\n'C'' does not depend on any axioms\nerror: x\n"
    case('axioms_read: a wrapped print, a primed name, an other line', lambda: axioms_read(ax)[0] == ['A.b', "C'"] and axioms_read(ax)[1] == ['error: x']
         and dict(axioms_read(ax)[2]) == {'[propext, Quot.sound]': 1, 'none': 1})
    # ### LIVE: the targets each tag added, sorted, against the counts banked at steps 28 to 30 and the second cut
    j = json.load(io.open(os.path.join(D, 'b783_print_names.json'), encoding='utf-8'))
    for k, tag, rev, btag, brev, last, n, item, run, tfile in TAGS:
        want = set(r['full'] for r in j['rows'] if r.get('kernel') == k and r.get('outcome') == 'RESOLVED')
        exp = {EF: (22, 25), SK: (19, 38), LV: (2, 18)}[k]

        def f(k=k, rev=rev, brev=brev, tfile=tfile, want=want, exp=exp):
            a = added(target_pairs(show(PN.kdir(k), brev, tfile), k == SK), target_pairs(show(PN.kdir(k), rev, tfile), k == SK))
            return (sum(1 for _m, x in a if x not in want), sum(1 for _m, x in a if x in want)) == exp
        case('LIVE: %s`s targets added from %s to %s: the act`s %d, (6)(a)`s %d' % (k, btag, tag, exp[0], exp[1]), f)
    case('LIVE: Barrier.barrier_at_zeta placed at the tag v0.48 in Schema/Barrier.lean', lambda: len(where(PN.kdir(EF), '3ab82ec1', 'SIDEExplicitFormula/Schema/Barrier.lean',
                                                                                                           'SIDEExplicitFormula.Schema.Barrier.barrier_at_zeta')) == 1)
    print('CONTROLS %d ; AS WANTED %d' % (len(ok), sum(ok)))
    return all(ok)


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['controls']:
        sys.exit(0 if controls() else 1)
    if a[:1] == ['read']:
        read(bank='--bank' in a)
        sys.exit(0)
    sys.exit(__doc__)
