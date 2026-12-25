# -*- coding: utf-8 -*-
"""b852 -- (R462)(16)(d): EACH ROW OF EACH CORRESPONDENCE BESIDE THE BANKED PRINTS.

usage: python -X utf8 -I -u tools/b852_rows_in_prints.py [write]

For each of the twenty papers inside and each row of its Correspondence, in the paper's order: the row's label, each declaration it
names, the kernel and the tag it cites, and for each declaration whether a banked print of a build of that kernel at that tag holds a
line for it, with the line's axioms: FOUND AT ITS TAG; FOUND AT AN EARLIER TAG OF THE SAME KERNEL, with the tag, where the file the row
names is unaltered between the two; A DEFINITION, NO LINE; or NOT FOUND IN A BANKED PRINT. The rows are the re-pin reader's bank
(data/b852_repin_rows.json); the tags' commits the gated map's (MAP_OF_LEAN.md at the gated repository). The prints, each read as text
with nothing of it run: for SIDE-explicit-formula at v0.63 the axioms file (5)(d)(i) read, the run data/b832_print_comparison.txt
names; for each other kernel the print banks of the relay in (P)'s form ("<name>: axioms <profile>, <kernel> at <commit>, run <id>"),
found by a search of the relay's tracked banks, each bank named in the table's head. A name not found stops nothing and builds
nothing. Dry by default: nothing is written without the word write. No toolchain is called; git reads alone.
"""
import collections
import hashlib
import importlib.util
import io
import json
import os
import re
import subprocess
import sys
import time

RELAY = 'D:/relay'
GATED = 'D:/Leveled-Foundations-Safe'
KROOT = 'D:/'
RUN = '50266615026'
OUT_T = os.path.join(RELAY, 'data', 'b852_rows_in_prints.txt')
OUT_J = os.path.join(RELAY, 'data', 'b852_rows_in_prints.json')
spec = importlib.util.spec_from_file_location('pc832', os.path.join(RELAY, 'tools', 'b832_print_comparison.py'))
PC = importlib.util.module_from_spec(spec)
spec.loader.exec_module(PC)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import b852_worklist as _WL   # noqa: E402
PP = _WL.PP   # the papers' place from the worklist, and the run folder from the comparison tool: no folder typed here
ISDEF = re.compile(r'^\s*(?:@\[[^\]]*\]\s*)*(?:(?:private|protected|noncomputable|partial|unsafe)\s+)*(def|abbrev|structure|class|inductive|instance|opaque)\b')
PLINE = re.compile(r"^\s+(\S+): axioms (none|\[[^\]]*\]), (SIDE-[a-z0-9-]+) at ([0-9a-f]{7,40})")
# the second form (b818): a print over the tag's sources at another commit, the tag and its commit named in the line
PLINE2 = re.compile(r"^\s+(\S+): axioms (none|\[[^\]]*\]), (SIDE-[a-z0-9-]+) PRINTED OVER THE TAG`S SOURCES at ([0-9a-f]{7,40}) \((v[0-9][0-9.]*) ([0-9a-f]{7,40})\)")
LINES = []


def out(s=''):
    LINES.append(s)


def git(repo, *a):
    r = subprocess.run(['git', '-C', repo] + list(a), capture_output=True)
    return r.returncode, r.stdout.decode('utf-8', 'replace')


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def ef_print():
    t = io.open(os.path.join(PC.art(PC.SOURCE_DIR, RUN), 'axioms.txt'), encoding='utf-8', errors='replace').read()
    ent, err, rep, wr = PC.parse(t)
    return {n: (list(ax), l) for n, (ax, l) in ent.items()}, dict(entries=len(ent), errors=len(err), repeated=len(rep), wrapped=wr,
                                                                  sha=hashlib.sha256(t.encode('utf-8')).hexdigest()[:16])


def banked_prints():
    """(kernel, commit8) -> name -> (axioms list, bank, line); the later bank by its act number governs a name printed twice."""
    rc, o = git(RELAY, 'grep', '-l', '-E', r"^ +[^ :]+: axioms (none|\[[^]]*\]), SIDE-[a-z0-9-]+ (at|PRINTED OVER THE TAG`S SOURCES at) [0-9a-f]{7,40}", '--', 'data')
    files = sorted(set(o.split()), key=lambda f: (int((re.search(r'b(\d+)_', f) or re.search(r'(\d+)', f)).group(1)), f))
    P = collections.defaultdict(dict)
    yields = []
    for f in files:
        n = 0
        rc, t = git(RELAY, 'show', 'HEAD:' + f)
        for i, line in enumerate(t.split('\n'), 1):
            m2 = PLINE2.match(line)
            m = m2 or PLINE.match(line)
            if not m:
                continue
            ax = [] if m.group(2) == 'none' else [x.strip() for x in m.group(2)[1:-1].split(',') if x.strip()]
            if m2:   # keyed at the tag's commit the line names, the line's own words kept beside it
                P[(m2.group(3), m2.group(6)[:8])][m2.group(1)] = (ax, '%s, PRINTED OVER THE TAG`S SOURCES at %s' % (f, m2.group(4)[:8]), i)
            else:
                P[(m.group(3), m.group(4)[:8])][m.group(1)] = (ax, f, i)
            n += 1
        yields.append((f, n))
    return P, yields


def map_tags():
    """(kernel, tag) -> commit8, from the gated map's rows."""
    rc, t = git(GATED, 'show', 'HEAD:MAP_OF_LEAN.md')
    T = {}
    for line in t.split('\n'):
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        if len(c) >= 3:
            m = re.match(r'^(v[0-9][0-9.]*), `([0-9a-f]{7,8})`$', c[2])
            if m and c[1].startswith('SIDE-'):
                T[(c[1], m.group(1))] = m.group(2)
    return T


def classify(name, kernel, tag, commit, isdef, path, prints, earlier, unaltered):
    """the reading of one declaration. prints: (kernel, commit8) -> name -> entry; earlier(kernel, commit) -> [(tag, commit8)] of the
    kernel's prints before the tag, newest first; unaltered(kernel, c_old, c_new, path) -> bool. Pure but for the two helpers."""
    e = prints.get((kernel, commit), {}).get(name)
    if e:
        return 'FOUND AT ITS TAG', e, None
    if isdef:
        return 'A DEFINITION, NO LINE', None, None
    for t2, c2 in earlier(kernel, commit):
        e = prints.get((kernel, c2), {}).get(name)
        if e and unaltered(kernel, c2, commit, path):
            return 'FOUND AT AN EARLIER TAG', e, t2
    return 'NOT FOUND IN A BANKED PRINT', None, None


def controls():
    pr = {('K', 'c2'): {'a': (['propext'], 'bank', 3)}, ('K', 'c1'): {'b': ([], 'bank0', 5), 'c': ([], 'bank0', 6)}}
    ear = lambda k, c: [('v0.1', 'c1')] if c == 'c2' else []
    un = lambda k, a, b, p: p == 'same.lean'
    cases = [(('a', 'K', 'v0.2', 'c2', False, 'x.lean'), 'FOUND AT ITS TAG'),
             (('b', 'K', 'v0.2', 'c2', False, 'same.lean'), 'FOUND AT AN EARLIER TAG'),
             (('c', 'K', 'v0.2', 'c2', False, 'moved.lean'), 'NOT FOUND IN A BANKED PRINT'),
             (('d', 'K', 'v0.2', 'c2', True, 'x.lean'), 'A DEFINITION, NO LINE'),
             (('a', 'K', 'v0.2', 'c3', False, 'x.lean'), 'NOT FOUND IN A BANKED PRINT')]
    ok = all(classify(*a, prints=pr, earlier=ear, unaltered=un)[0] == w for a, w in cases)
    m = PLINE.match('    SIDEX.y_z: axioms [propext, Quot.sound], SIDE-x-y at abcdef12, run 1; read at X/Y.lean :3')
    ok2 = bool(m) and m.group(1) == 'SIDEX.y_z' and m.group(4) == 'abcdef12' and not PLINE.match('SIDEX.y: axioms none, SIDE-x at abcdef12')
    return [(ok, 'planted: a name at its tag, at an earlier tag with its file unaltered, at an earlier tag with its file altered, a '
                 'definition with no line, and a tag with no print, each read as wanted'),
            (ok2, 'planted: a line in (P)`s form read with its name and commit; the same form unindented not read')]


def main():
    write = sys.argv[1:] == ['write']
    out('b852 -- (R462)(16)(d): EACH ROW OF EACH CORRESPONDENCE BESIDE THE BANKED PRINTS (tools/b852_rows_in_prints.py, begun %s)' % utc())
    out('')
    out('### For each of the twenty papers inside and each row of its Correspondence, in the paper`s order: the label, each declaration, the kernel')
    out('### and tag cited, and the reading: FOUND AT ITS TAG ; FOUND AT AN EARLIER TAG (the file the row names unaltered between the two) ; A')
    out('### DEFINITION, NO LINE ; NOT FOUND IN A BANKED PRINT. Every print read as text, nothing of it run; no toolchain called. A name not found')
    out('### stops nothing and builds nothing: it goes to the navigator.')
    out('')
    C = controls()
    out('#### THE CONTROLS')
    for ok, w in C:
        out('  %s -- %s' % (w, 'AS WANTED' if ok else 'NOT AS WANTED'))
    if not all(ok for ok, _w in C):
        out('### ### **CONTROLS NOT AS WANTED: NOTHING READ, NOTHING WRITTEN.**')
        print('\n'.join(LINES))
        return 1
    RR = json.load(io.open(os.path.join(RELAY, 'data', 'b852_repin_rows.json'), encoding='utf-8'))
    # ### b852, (R462)(2) and (16)(d): a row the re-pin reader reads GONE (row B3 of A Place to Stand, which leaves by a key) stands in no
    # ### Correspondence of the twenty as they stand, and is set aside by its disposition and counted, not read beside the prints.
    gone = [r for r in RR['rows'] if r.get('disposition') == 'GONE']
    rows = [r for r in RR['rows'] if r.get('disposition') != 'GONE']
    out('### THE ROWS THE RE-PIN READER READS GONE, SET ASIDE AS STANDING IN NO CORRESPONDENCE: %d (%s)'
        % (len(gone), ', '.join('%s %s of %s' % (r['label'], r['full'], os.path.basename(r['paper'])) for r in gone) or 'none'))
    T = map_tags()
    EF, efc = ef_print()
    P, yields = banked_prints()
    # ### b852, (R462)(18)(d): the run's axioms file merged with, not put in the place of, the relay's banked lines at v0.63 -- the run's line
    # ### governs a name both hold; a name the run's file lacks keeps its banked line (the three of rows T9, T10). b852 step zero: the carry's
    # ### substitution had named data/b852_axiom_prints.txt, which no act writes; (R462)(16)(d) names "b851's bank of the four prints,
    # ### data/b851_axiom_prints.txt", which does not stand (the intake's one mismatch); the four prints b851's table read are
    # ### data/b849_axiom_prints.txt (data/b851_rows_in_prints.txt :42), found by banked_prints()'s own search
    _efk = ('SIDE-explicit-formula', T[('SIDE-explicit-formula', 'v0.63')])
    P[_efk] = dict(P.get(_efk, {}), **{n: (ax, 'the axioms file of run %s' % RUN, l) for n, (ax, l) in EF.items()})
    out('')
    out('## THE PRINTS READ')
    out('  SIDE-explicit-formula at v0.63 (%s): the axioms file of run %s from source, the one data/b832_print_comparison.txt names, read from '
        'its run folder: entries %d ; wrapped %s ; error lines %d ; names printed twice %d ; sha256 %s'
        % (T[('SIDE-explicit-formula', 'v0.63')], RUN, efc['entries'], efc['wrapped'], efc['errors'], efc['repeated'], efc['sha']))
    out('  the relay`s banks in (P)`s form, each with the lines read in that form (%d banks):' % len(yields))
    for f, n in yields:
        out('    %s : %d lines' % (f, n))
    kc = collections.defaultdict(set)
    for (k, c) in P:
        kc[k].add(c)
    tagof = {(k, c): t for (k, t), c in T.items()}
    out('  the kernels` prints by commit, each with the tag the gated map gives it where it gives one:')
    for k in sorted(kc):
        out('    %s : %s' % (k, ' ; '.join('%s (%s, %d names)' % (c, tagof.get((k, c), 'NO TAG OF THE MAP'), len(P[(k, c)])) for c in sorted(kc[k]))))
    anc = {}

    def earlier(k, c):
        res = []
        for c2 in kc.get(k, ()):
            if c2 == c:
                continue
            key = (k, c2, c)
            if key not in anc:
                rc, _o = git(KROOT + k, 'merge-base', '--is-ancestor', c2, c)
                anc[key] = rc == 0
            if anc[key]:
                rc, d = git(KROOT + k, 'log', '-1', '--format=%ct', c2)
                res.append((tagof.get((k, c2), 'the commit %s' % c2), c2, int(d.strip() or 0)))
        return [(t, c2) for t, c2, _d in sorted(res, key=lambda x: -x[2])]

    def unaltered(k, c2, c, path):
        rc, _o = git(KROOT + k, 'diff', '--quiet', c2, c, '--', path)
        return rc == 0

    order = []
    by = collections.OrderedDict()
    for r in rows:
        if r['paper'] not in by:
            by[r['paper']] = collections.OrderedDict()
            order.append(r['paper'])
        by[r['paper']].setdefault(r['label'], []).append(r)
    J = []
    foot = collections.OrderedDict()
    notfound = []
    out('')
    out('## THE ROWS, A PAPER AT A TIME')
    for p in order:
        rc, t = git(PP, 'show', 'HEAD:' + p)
        title = next((l[2:].strip() for l in t.split('\n') if l.startswith('# ')), p)
        out('')
        out('### %s (%s)' % (title, os.path.basename(p)))
        cnt = collections.Counter()
        for lab, rs in sorted(by[p].items(), key=lambda kv: min(x['line'] for x in kv[1])):
            for r in sorted(rs, key=lambda x: x['line']):
                c = T.get((r['kernel'], r['cited_ref']))
                isdef = bool(r.get('cited_stmt') and ISDEF.match(r['cited_stmt'][0]))
                if c is None:
                    rd, e, t2 = 'NOT FOUND IN A BANKED PRINT', None, None
                    why = ' (the gated map gives no commit for %s at %s)' % (r['kernel'], r['cited_ref'])
                else:
                    rd, e, t2 = classify(r['full'], r['kernel'], r['cited_ref'], c, isdef, r['cited_path'], P, earlier, unaltered)
                    why = ''
                cnt[rd] += 1
                ax = ('[%s]' % ', '.join(e[0]) if e[0] else 'none') if e else ''
                src = ('%s :%s' % (e[1], e[2])) if e else ''
                out('  %s | %s | %s at %s | %s%s%s%s' % (lab, r['full'], r['kernel'], r['cited_ref'], rd,
                                                       (' %s' % t2) if t2 else '', (' ; axioms %s ; %s' % (ax, src)) if e else '', why))
                J.append(dict(paper=p, title=title, label=lab, line=r['line'], name=r['full'], kernel=r['kernel'], tag=r['cited_ref'],
                              commit=c, reading=rd, earlier_tag=t2, axioms=e[0] if e else None, source=src or None))
                if rd == 'NOT FOUND IN A BANKED PRINT':
                    notfound.append((title, lab, r['full'], r['kernel'], r['cited_ref']))
        foot[title] = cnt
        out('  THE PAPER`S COUNT: rows %d ; declarations %d ; %s' % (len(by[p]), sum(cnt.values()), ' ; '.join(
            '%s %d' % (w, cnt[w]) for w in ('FOUND AT ITS TAG', 'FOUND AT AN EARLIER TAG', 'A DEFINITION, NO LINE', 'NOT FOUND IN A BANKED PRINT'))))
    out('')
    out('## THE NAMED ROWS OF (16)(d)')
    for lab in ('X5', 'C33b', 'E15', 'R7b', 'N18'):
        hit = [j for j in J if j['label'] == lab]
        for j in hit:
            out('  %s | %s | %s | %s at %s | %s%s' % (lab, j['title'], j['name'], j['kernel'], j['tag'], j['reading'],
                                                    (' %s' % j['earlier_tag']) if j['earlier_tag'] else ''))
        if not hit:
            out('  %s | NO ROW OF THAT LABEL IN THE RE-PIN READER`S BANK: the row read at the gated papers, its Lean names from its cells' % lab)
            rc, g = git(GATED, 'grep', '-n', '-E', r'^\| *%s *\|' % re.escape(lab), '--', '*.md')
            for gl in g.split('\n'):
                if not gl.strip():
                    continue
                gf, gn, row = gl.split(':', 2)
                km = re.search(r'compiled in (SIDE-[a-z0-9-]+) at (v[0-9][0-9.]*)', row)
                names = re.findall(r'`([A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_\']*)+)`', row)
                if not km or not names:
                    out('  %s | %s :%s | NO KERNEL AND TAG OR NO NAME READ IN THE ROW' % (lab, gf, gn))
                    continue
                k, tg = km.group(1), km.group(2)
                c = T.get((k, tg))
                for nm in names:
                    rd, e, t2 = classify(nm, k, tg, c, False, '', P, earlier, lambda *a: False) if c else ('NOT FOUND IN A BANKED PRINT', None, None)
                    out('  %s | %s :%s | %s | %s at %s | %s%s' % (lab, gf, gn, nm, k, tg, rd, (' ; axioms %s ; %s :%s' % (
                        ('[%s]' % ', '.join(e[0]) if e[0] else 'none'), e[1], e[2])) if e else ''))
                    J.append(dict(paper=gf, title=gf, label=lab, line=int(gn), name=nm, kernel=k, tag=tg, commit=c, reading=rd,
                                  earlier_tag=t2, axioms=e[0] if e else None, source=None, from_the_row=True))
    out('')
    out('## THE NAMES NOT FOUND IN A BANKED PRINT (%d), for the navigator' % len(notfound))
    for n in notfound:
        out('  %s | %s | %s | %s at %s' % n)
    tot = collections.Counter()
    for c in foot.values():
        tot.update(c)
    out('')
    out('## THE FOOT, A PAPER AT A TIME')
    for title, c in foot.items():
        out('  %s : %s' % (title, ' ; '.join('%s %d' % (w, c[w]) for w in ('FOUND AT ITS TAG', 'FOUND AT AN EARLIER TAG', 'A DEFINITION, NO LINE', 'NOT FOUND IN A BANKED PRINT'))))
    out('### ### **(16)(d) THE ROWS IN THE PRINTS: PAPERS %d ; ROWS %d ; DECLARATIONS %d ; FOUND AT ITS TAG %d ; FOUND AT AN EARLIER TAG %d ; '
        'A DEFINITION, NO LINE %d ; NOT FOUND IN A BANKED PRINT %d ; NAMES NOT FOUND %d.**'
        % (len(foot), sum(len(by[p]) for p in order), sum(tot.values()), tot['FOUND AT ITS TAG'], tot['FOUND AT AN EARLIER TAG'],
           tot['A DEFINITION, NO LINE'], tot['NOT FOUND IN A BANKED PRINT'], len(set((n[2], n[3], n[4]) for n in notfound))))
    if not write:
        out('### DRY: NOTHING WRITTEN')
        print('\n'.join(LINES))
        return 0
    body = '\n'.join(LINES) + '\n'
    io.open(OUT_T, 'w', encoding='utf-8', newline='\n').write(body)
    jb = json.dumps(dict(rows=J, foot={k: dict(v) for k, v in foot.items()}), ensure_ascii=False, indent=1) + '\n'
    io.open(OUT_J, 'w', encoding='utf-8', newline='\n').write(jb)
    for f, b in ((OUT_T, body), (OUT_J, jb)):
        rb = io.open(f, encoding='utf-8').read()
        print('written %s, %d lines, sha256 %s ; read back %s' % ('data/' + os.path.basename(f), b.count('\n'),
              hashlib.sha256(b.encode('utf-8')).hexdigest()[:16], 'EQUAL' if rb == b else 'NOT EQUAL'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
