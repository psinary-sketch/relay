# -*- coding: utf-8 -*-
"""b818 (R428)(4): THE LIST, banked as data/b818_print_list.txt (and data/b818_print_list.json for the tools after it).

From the gated repository's MAP_OF_LEAN.md at its head, by the builder's row reader: the Lean map builder committed in the gated repository
(build_lean_map.py, loaded from its blob at the gated HEAD, never from a working file, as tools/b817_repin.py loads it) builds the map in
memory from the papers' blobs at that HEAD and the kernels' local clones at each row's tag, writing nothing (its check mode's reading, the
map rendered and set beside the map's blob byte for byte); every declaration a row cites in a kernel other than SIDE-explicit-formula,
SIDE-kernel and SIDE-lv-conservation is one line: the kernel, the tag and the commit the map gives, the file and the line, the papers and
labels that cite it, and what its Status cell says of a print today (IN THE PRINT, NOT IN THE PRINT, or NOTHING; a cell naming another
declaration than its row's is printed so). A second method reads the same rows from the map's own text by its cells and must agree.

(4)(b): beside the list, b793's list of its (6)(d) (data/b793_axiom_prints.txt, the twelve kernels' sections, :379 to :437) and the order's
own count (PLACE-papers OPEN_TRAILS.md :20900 at 3be5b773): each name of today's list that b793's did not hold, each name of b793's that
today's does not hold, each kernel whose cited tag is another than the one b793 read, and the order's count by kernel against today's names
with no banked print at the tag; where there is none, NONE. (4)(c): the navigator's read, a lead and no result, set beside the list.

Nothing is fetched; no paper, map or kernel is written; no folder of the host printed.

  python -X utf8 -u tools/b818_list.py dry      prints the reading; writes nothing
  python -X utf8 -u tools/b818_list.py bank     the same, written to data/b818_print_list.txt and .json (mode x)
"""
import datetime as DT
import io
import json
import re
import subprocess
import sys
import types

GD, GD_WANT = 'D:/Leveled-Foundations-Safe', '3f7b6a00'      # ### (R428) SCOPE READ: the gated repository at 3f7b6a00
PP, PP_REV = 'D:/MY-DOwnloads/PLACE-papers', '3be5b773'        # ### OPEN_TRAILS :20900 at the papers' 3be5b773
KROOT = 'D:/'                                                  # ### the kernels' clones, one per kernel by its name (tools/b817_plan.py KERNELS)
R = 'D:/relay/'
NL = '\n'
LARGE = ('SIDE-explicit-formula', 'SIDE-kernel', 'SIDE-lv-conservation')
TWELVE = ('SIDE-archimedean', 'SIDE-bijection', 'SIDE-class-number-anomaly', 'SIDE-cosmo', 'SIDE-dirichlet-mod-24', 'SIDE-frobenius',
          'SIDE-grh-transfer', 'SIDE-li-map', 'SIDE-meta', 'SIDE-rcurve', 'SIDE-spinor', 'SIDE-trivium')     # ### the order's twelve
THREE = ('SIDE-fano-darkness', 'SIDE-compression', 'SIDE-simplicity')                                       # ### (6)(a): printed at b783 and b793
LEAD = dict(total=32, kernels=15, twelve=25, three=7,                                                       # ### (4)(c), the navigator's read
            by={'SIDE-archimedean': 1, 'SIDE-bijection': 1, 'SIDE-class-number-anomaly': 4, 'SIDE-cosmo': 1, 'SIDE-dirichlet-mod-24': 4,
                'SIDE-frobenius': 5, 'SIDE-grh-transfer': 1, 'SIDE-li-map': 2, 'SIDE-meta': 1, 'SIDE-rcurve': 3, 'SIDE-spinor': 1,
                'SIDE-trivium': 1, 'SIDE-fano-darkness': 5, 'SIDE-compression': 1, 'SIDE-simplicity': 1},
            dm24_not_in=4, fano_in=5)
B793_SPAN = (379, 437)          # ### data/b793_axiom_prints.txt: the twelve kernels' sections of its (6)(d), read at step zero
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')


def git(repo, *a):
    r = subprocess.run(['git', '-C', repo] + list(a), capture_output=True)
    return r.stdout if r.returncode == 0 else None


def die(m):
    print('### %s -- NOTHING WRITTEN' % m)
    sys.exit(1)


def builder(rev):
    src = git(GD, 'cat-file', '-p', '%s:build_lean_map.py' % rev)
    if src is None:
        die('THE BUILDER`S BLOB NOT READ AT %s' % rev)
    B = types.ModuleType('build_lean_map_%s' % rev)
    exec(compile(src, 'build_lean_map.py@%s' % rev, 'exec'), B.__dict__)
    return B, src


def papers(B, rev):
    """[(file, title, text)] as the builder's papers_in reads them, from the blobs at rev."""
    names = (git(GD, 'ls-tree', '--name-only', rev) or b'').decode('utf-8').split(NL)
    out = []
    for f in sorted(n for n in names if n.endswith('.md') and n not in B.NOT_PAPERS):
        t = git(GD, 'cat-file', '-p', '%s:%s' % (rev, f)).decode('utf-8')
        out.append((f, B.title_of(t) or f, t))
    return out


def says(cell):
    if re.search(r'\bnot in the print\b', cell):
        return 'NOT IN THE PRINT'
    if re.search(r'\bin the print\b', cell):
        return 'IN THE PRINT'
    return 'NOTHING'


def other_names(cell, full):
    short = full.split('.')[-1]
    return sorted(set(n for n in re.findall(r'`([^`]+)`', cell) if n != full and n.split('.')[-1] != short and '.' in n))


def map_rows_by_cells(text, kernels):
    """the second method: (name, kernel, tag, commit, file, line) for each map row of the kernels, read from the map's own cells."""
    out = set()
    for l in text.split(NL):
        c = [x.strip() for x in l.split(' | ')]
        if l.startswith('| `') and len(c) >= 7 and c[1] in kernels:
            m = re.match(r'^(v[\w.\-]+), `([0-9a-f]{8})`$', c[2])
            f = re.match(r'^`([^`]+)` :(\d+)$', c[3])
            out.add((c[0][3:-1], c[1], m.group(1) if m else c[2], m.group(2) if m else '', f.group(1) if f else c[3], int(f.group(2)) if f else 0))
    return out


def b793_list():
    """{kernel: dict(tag, commit, names {name: 'NO BANKED PRINT' | 'PRINTED'})} from b793's (6)(d) sections."""
    L = io.open(R + 'data/b793_axiom_prints.txt', encoding='utf-8').read().split(NL)
    out, k = {}, None
    for l in L[B793_SPAN[0] - 1:B793_SPAN[1]]:
        m = re.match(r'^## (SIDE-[\w-]+), \(6\): the newest tag (\S+) at ([0-9a-f]{8})', l)
        if m:
            k = m.group(1)
            out[k] = dict(tag=m.group(2), commit=m.group(3), names={})
            continue
        m = re.match(r'^    (\S+): (NO BANKED PRINT AT THE TAG|axioms )', l)
        if m and k:
            out[k]['names'][m.group(1)] = 'NO BANKED PRINT' if m.group(2).startswith('NO') else 'PRINTED'
    return out


def order_count():
    t = git(PP, 'cat-file', '-p', '%s:OPEN_TRAILS.md' % PP_REV).decode('utf-8').split(NL)
    line = t[20900 - 1]
    if 'W-ORD-PRINTS-TWELVE-KERNELS' not in line:
        die('OPEN_TRAILS :20900 AT %s DOES NOT HOLD THE ORDER' % PP_REV)
    m = re.search(r'^\[L2\] AN ORDER, W-ORD-PRINTS-TWELVE-KERNELS: (\d+) names .*?\((SIDE-[^)]*)\)', line)
    by = dict((a, int(b)) for a, b in re.findall(r'(SIDE-[\w-]+) (\d+)', m.group(2)))
    return int(m.group(1)), by


def main(mode):
    now = DT.datetime.now(DT.timezone.utc).replace(microsecond=0, tzinfo=None).isoformat() + 'Z'
    head = (git(GD, 'rev-parse', 'HEAD') or b'').decode().strip()
    if not head.startswith(GD_WANT):
        die('THE GATED HEAD %s IS NOT %s' % (head[:8], GD_WANT))
    dirty = (git(GD, 'status', '--porcelain') or b'').decode().strip()
    B, bsrc = builder(head)
    wbytes = open(GD + '/build_lean_map.py', 'rb').read()
    mapblob = git(GD, 'cat-file', '-p', '%s:MAP_OF_LEAN.md' % head).decode('utf-8')
    P = papers(B, head)
    K = B.Kernels(KROOT)
    rows, refused, notes, counts = B.build(P, K)
    rendered = B.render(rows, counts)
    agree = counts['citations'] == counts['second'] and not refused
    eq_map = rendered == mapblob
    O = []
    o = O.append
    o('b818 -- (R428)(4): THE LIST, EVERY DECLARATION THE PAPERS INSIDE THE GATE CITE IN THE FIFTEEN KERNELS OTHER THAN THE THREE LARGE, BY THE BUILDER`S ROW READER (%s)' % now)
    o('')
    o('### by tools/b818_list.py, committed before its run. The Lean map builder committed in the gated repository, loaded from its blob at the')
    o('### gated HEAD and run in memory over the papers` blobs there and the kernels` local clones at each row`s tag: its check mode`s reading,')
    o('### writing nothing. Each line: the name | the kernel | the tag and its commit as the map gives them | the file and line | the papers and')
    o('### labels that cite it | what each citing row`s Status cell says of a print today. No paper, map or kernel written; nothing fetched.')
    o('')
    o('## THE BUILDER AND THE MAP')
    o('  the gated HEAD %s (wanted %s) ; the tree %s ; build_lean_map.py from its blob, %d bytes, its working file %s' % (
        head[:8], GD_WANT, 'CLEAN' if not dirty else 'NOT CLEAN', len(bsrc), 'EQUAL' if wbytes == bsrc else 'NOT EQUAL'))
    o('  THE CHECK, IN MEMORY: papers %d ; tables %d ; rows %d ; declarations %d ; citations %d, by a second method %d, %s ; REFUSED %d ; notes %d' % (
        counts['papers'], counts['tables'], counts['rows'], counts['declarations'], counts['citations'], counts['second'],
        'EQUAL' if agree else 'NOT EQUAL', counts['refused'], len(notes)))
    o('  THE MAP RENDERED FROM THE PAPERS AT %s SET BESIDE MAP_OF_LEAN.md`S BLOB THERE: %s' % (head[:8], 'EQUAL, BYTE FOR BYTE' if eq_map else 'NOT EQUAL'))
    for f, ln, lab, why in refused:
        o('  REFUSED %s :%d %s: %s' % (f, ln, lab, ' ; '.join(why)))
    o('')
    want = TWELVE + THREE
    picked = sorted(((k, full), m) for (k, full), m in rows.items() if k in want)
    others = sorted(set(k for (k, _f) in rows if k not in want + LARGE))
    J = []
    o('## THE LIST ((4)(a)), ONE LINE A NAME, BY KERNEL')
    for (k, full), m in picked:
        pl = sorted(m['places'])
        place = '; '.join('%s, %s' % (r, c) for r, c, _p, _i in pl)
        fl = '; '.join('%s :%d' % (p, i) for _r, _c, p, i in pl)
        cites = [dict(paper=t, label=l, grade=g, status=s, role=r, says=says(s), names_other=other_names(s, full)) for t, l, g, s, r in m['cites']]
        by = '; '.join('%s, %s%s' % (c['paper'], c['label'], '' if c['role'] == 'principal' else ' (named premise)') for c in cites)
        sy = '; '.join('%s%s' % (c['says'], (' (THE CELL NAMES ' + ', '.join(c['names_other']) + ', NOT ITS ROW`S OWN)') if c['names_other'] else '')
                       for c in cites)
        o('  %s | %s | %s | %s | %s | THE STATUS SAYS: %s' % (full, k, place, fl, by, sy))
        J.append(dict(name=full, kernel=k, places=[dict(tag=r, commit=c, path=p, line=i) for r, c, p, i in pl], cites=cites,
                      group='TWELVE' if k in TWELVE else 'THREE'))
    byk = {}
    for j in J:
        byk[j['kernel']] = byk.get(j['kernel'], 0) + 1
    n12 = sum(v for k, v in byk.items() if k in TWELVE)
    n3 = sum(v for k, v in byk.items() if k in THREE)
    o('  THE COUNT: %d names in %d kernels ; in the twelve of the order %d ; in the three printed at b783 and b793 %d ; by kernel: %s' % (
        len(J), len(byk), n12, n3, ', '.join('%s %d' % (k, byk[k]) for k in sorted(byk))))
    o('  THE KERNELS OF THE MAP OUTSIDE THE FIFTEEN AND THE THREE LARGE: %s' % (', '.join(others) if others else 'NONE'))
    o('')
    second = map_rows_by_cells(mapblob, want)
    first = set((j['name'], j['kernel'], p['tag'], p['commit'], p['path'], p['line']) for j in J for p in j['places'])
    o('## THE SECOND METHOD: the same rows read from the map`s own cells at %s: %d ; the builder`s %d ; %s' % (
        head[:8], len(second), len(first), 'EQUAL' if first == second else 'DIFFER: builder only %s ; cells only %s' % (
            sorted(first - second), sorted(second - first))))
    o('')
    B7 = b793_list()
    tot, oby = order_count()
    today12 = dict((j['name'], j) for j in J if j['kernel'] in TWELVE)
    b793names = dict((n, (k, v)) for k, d in B7.items() for n, v in d['names'].items())
    d1 = sorted(set(today12) - set(b793names))
    d2 = sorted(set(b793names) - set(today12))
    d3 = []
    for k in TWELVE:
        tt = sorted(set((p['tag'], p['commit']) for j in J if j['kernel'] == k for p in j['places']))
        b = B7.get(k)
        if b is None or tt != [(b['tag'], b['commit'])]:
            d3.append('%s: today %s ; b793 read %s' % (k, tt, (b['tag'], b['commit']) if b else 'NO SECTION'))
    nobank = {}
    for n, j in today12.items():
        if b793names.get(n, (None, 'NO BANKED PRINT'))[1] != 'PRINTED':
            nobank[j['kernel']] = nobank.get(j['kernel'], 0) + 1
    d4 = ['%s: the order %d ; today with no banked print at the tag %d' % (k, oby.get(k, 0), nobank.get(k, 0))
          for k in TWELVE if oby.get(k, 0) != nobank.get(k, 0)]
    o('## THE THREE DIFFERENCES ((4)(b)), b793`S LIST (data/b793_axiom_prints.txt :%d-:%d: %d names in %d kernels, %d with a banked print at the tag) '
      'AND THE ORDER`S COUNT (OPEN_TRAILS :20900 at %s: %d names)' % (B793_SPAN[0], B793_SPAN[1], len(b793names), len(B7),
                                                                    sum(1 for v in b793names.values() if v[1] == 'PRINTED'), PP_REV, tot))
    o('  (i)   THE NAMES OF TODAY`S LIST IN THE TWELVE THAT b793`S DID NOT HOLD: %s' % (', '.join(d1) if d1 else 'NONE'))
    o('  (ii)  THE NAMES OF b793`S THAT TODAY`S DOES NOT HOLD: %s' % (', '.join(d2) if d2 else 'NONE'))
    o('  (iii) THE KERNELS WHOSE CITED TAG IS ANOTHER THAN THE ONE b793 READ: %s' % (' ; '.join(d3) if d3 else 'NONE'))
    o('  THE ORDER`S OWN COUNT BESIDE TODAY`S NAMES WITH NO BANKED PRINT AT THE TAG (%d, the order %d): %s' % (
        sum(nobank.values()), tot, ' ; '.join(d4) if d4 else 'NONE DIFFERS'))
    o('')
    dm = sum(1 for j in J if j['kernel'] == 'SIDE-dirichlet-mod-24' and any(c['says'] == 'NOT IN THE PRINT' for c in j['cites']))
    fa = sum(1 for j in J if j['kernel'] == 'SIDE-fano-darkness' and all(c['says'] == 'IN THE PRINT' for c in j['cites']))
    lead = [('names', LEAD['total'], len(J)), ('kernels', LEAD['kernels'], len(byk)), ('in the twelve', LEAD['twelve'], n12),
            ('in the three', LEAD['three'], n3), ('SIDE-dirichlet-mod-24 rows saying not in the print', LEAD['dm24_not_in'], dm),
            ('SIDE-fano-darkness rows saying in the print', LEAD['fano_in'], fa)] + [
        ('%s' % k, LEAD['by'][k], byk.get(k, 0)) for k in sorted(LEAD['by'])]
    off = [x for x in lead if x[1] != x[2]]
    o('## THE NAVIGATOR`S READ ((4)(c)), A LEAD AND NO RESULT, SET BESIDE THE LIST: %d figures, %s' % (
        len(lead), 'EACH AS READ' if not off else 'READ OTHERWISE: ' + ' ; '.join('%s lead %d list %d' % x for x in off)))
    o('')
    v = ('### ### **b818 THE LIST: %d NAMES IN %d KERNELS (THE TWELVE %d, THE THREE %d) ; THE BUILDER`S CHECK REFUSED %d, CITATIONS %s, THE MAP %s ; '
         'THE SECOND METHOD %s ; (4)(b) (i) %s (ii) %s (iii) %s ; THE ORDER`S COUNT %s ; THE LEAD %s.**' % (
             len(J), len(byk), n12, n3, counts['refused'], 'EQUAL' if agree else 'NOT EQUAL', 'EQUAL' if eq_map else 'NOT EQUAL',
             'EQUAL' if first == second else 'DIFFERS', len(d1) or 'NONE', len(d2) or 'NONE', len(d3) or 'NONE',
             'NONE DIFFERS' if not d4 else '%d DIFFER' % len(d4), 'AS READ' if not off else '%d READ OTHERWISE' % len(off)))
    o(v)
    text = NL.join(O) + NL
    print(text)
    ok = head.startswith(GD_WANT) and not dirty and wbytes == bsrc and agree and eq_map and first == second
    if mode == 'bank':
        if not ok:
            die('THE BUILDER, THE MAP OR THE SECOND METHOD NOT AS READ')
        with io.open(R + 'data/b818_print_list.txt', 'x', encoding='utf-8', newline='\n') as f:
            f.write(text)
        with io.open(R + 'data/b818_print_list.json', 'x', encoding='utf-8', newline='\n') as f:
            f.write(json.dumps(dict(at=now, gated=head[:8], names=J, b793=dict((k, dict(tag=d['tag'], commit=d['commit'], names=d['names'])) for k, d in B7.items()),
                                    order=dict(total=tot, by=oby), differences=dict(i=d1, ii=d2, iii=d3, order=d4)), indent=1, ensure_ascii=False) + NL)
        print('written data/b818_print_list.txt and data/b818_print_list.json')
    return 0 if ok else 1


if __name__ == '__main__':
    if sys.argv[1:] not in (['dry'], ['bank']):
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
