# -*- coding: utf-8 -*-
"""tools/b784_status.py -- b784, (R394)(6): THE STATUS CELLS FROM THE PRINTS, IN EACH COMPOSITION HELD BY (5); THE NINE EDITIONS WRITTEN.

Written by the Write tool and committed before its run. It imports tools/b784_keys.py's hold() (the nine compositions in memory, each at part
2's digest by (5)(a)) and, in each composition, at each Status cell data/b783_print_names.txt names for that paper, replaces the words
"its axioms are not in the print of the build at its tag" by "its axioms are in the print of the build at" and the tag of (R393)(5) of the
kernel at which the name printed (SIDE-explicit-formula v0.48, SIDE-kernel v1.10, SIDE-lv-conservation v0.16.0), and, where the print is
not the three standard axioms, the profile in parentheses as data/b783_axiom_prints.txt gives it ("(none)" where the print reads none). A
name the bank lists under another kernel is not touched. THE CELL: a line of the composition holding the name at word bounds (no letter,
digit, underscore or dot before it, no letter, digit or underscore after it) and the words, once. A name found on no such line, or on more
than one, is returned with its count, and its cell stands. A cell holding several names takes one replacement when their tags and profiles
agree; where they differ its names are returned and it stands. The edition written is the composition after this step ((6)); a paper for
which a name is returned is still written, each returned name carried by one line of the closing.

  dry      the nine compositions, each cell, each name's verdict, the controls; nothing written
  write    the same; then, every control as wanted, each edition written as a new file at the name part 2 gives (mode x), read back, its
           source unchanged, the eight files with no version in their names not edited; data/b784_editions.txt and .json (the form of
           b782's editions bank, the edition's own size and sha256 in comp_bytes and comp_sha, the digest after (5) beside it)

THE CONTROLS: a planted line with a name and the words takes the change; a line without the words is left; a planted name on no line and
one on two cells are returned; each composition differs from its edition at the changed lines alone, each by the one replacement. No
line of a paper printed; no git write; nothing fetched.
"""
import json
import os
import re
import sys

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b784_keys as KT      # noqa: E402
import b773_errata as E     # noqa: E402

ACT, NL, PP = 'b784', '\n', KT.PP
NAMES, PRINTS = os.path.join(D, 'b783_print_names.txt'), os.path.join(D, 'b783_axiom_prints.txt')
NAMES_SHA, PRINTS_SHA = 'c7f1b166fead2bf9', '1c5a69ec14b3f955'   # ### b783's closing :292 and :289
EBANK, EJSON = os.path.join(D, 'b784_editions.txt'), os.path.join(D, 'b784_editions.json')
OLD = 'its axioms are not in the print of the build at its tag'
NEW = 'its axioms are in the print of the build at'
STANDARD = '[propext, Classical.choice, Quot.sound]'
# ### (R393)(5): each kernel's tag and the commit it peels to, the commit each print line names
TAGS = {'SIDE-explicit-formula': ('v0.48', '3ab82ec1'), 'SIDE-kernel': ('v1.10', '96a474d5'), 'SIDE-lv-conservation': ('v0.16.0', '836ec050')}
PRINT_RX = re.compile(r'^\s+(\S+): axioms (none|\[[^\]]*\]), (SIDE-[\w-]+) at ([0-9a-f]+)')
PL_RX = re.compile(r'^\S+\.md :\d+$')


def prints():
    out = {}
    for l in open(PRINTS, encoding='utf-8').read().split(NL):
        m = PRINT_RX.match(l)
        if m:
            out.setdefault(m.group(1), set()).add((m.group(2), m.group(3), m.group(4)[:8]))
    return out


def bank_rows(papers):
    """the bank's name rows for the nine sources: dict(kern, full, name, paper, line)"""
    rows, kern = [], None
    for l in open(NAMES, encoding='utf-8').read().split(NL):
        if l.startswith('## '):
            kern = l[3:].split(':')[0]
        if l.startswith('  ') and ' | ' in l and kern:
            f = [x.strip() for x in l.strip().split(' | ')]
            pl = [x for x in f if PL_RX.match(x)]
            if pl and pl[0].split(' :')[0] in papers and len(f) > 3:
                rows.append(dict(kern=kern, full=f[0], name=f[3], paper=pl[0].split(' :')[0], line=int(pl[0].split(' :')[1])))
    return rows


def name_rx(name):
    return re.compile(r'(?<![\w.])' + re.escape(name) + r'(?!\w)')


def replacement(tag, prof):
    return NEW + ' ' + tag + ('' if prof == STANDARD else ' (%s)' % (prof[1:-1] if prof.startswith('[') else prof))


def cells_of(text, rows, P):
    """(the text after the step, per-name verdicts, per-cell records) for one composition and its bank rows"""
    L = text.split(NL)
    verdicts, bycell = [], {}
    for r in rows:
        if not r['kern'].startswith('SIDE-'):
            verdicts.append(dict(r, verdict='NOT TOUCHED: ANOTHER KERNEL', count=None, cell=None))
            continue
        rx = name_rx(r['name'])
        cl = [i for i, l in enumerate(L, 1) if rx.search(l) and OLD in l]
        pr = sorted(P.get(r['full'], set()))
        if len(pr) != 1 or pr[0][1] != r['kern'] or r['kern'] not in TAGS or pr[0][2] != TAGS[r['kern']][1]:
            verdicts.append(dict(r, verdict='RETURNED: ITS PRINT NOT READ ONCE AT THE TAG (%d)' % len(pr), count=len(cl), cell=None))
            continue
        if len(cl) != 1:
            verdicts.append(dict(r, verdict='RETURNED: FOUND ON %d CELLS' % len(cl), count=len(cl), cell=None,
                                 lines_with_name=sum(1 for l in L if rx.search(l))))
            continue
        v = dict(r, verdict='CHANGED', count=1, cell=cl[0], tag=TAGS[r['kern']][0], profile=pr[0][0])
        verdicts.append(v)
        bycell.setdefault(cl[0], []).append(v)
    # ### a name under another kernel is not touched: a cell holding one stands, its names returned
    other = set(i for r in rows if not r['kern'].startswith('SIDE-') for i, l in enumerate(L, 1) if name_rx(r['name']).search(l))
    cells = []
    for i, vs in sorted(bycell.items()):
        if i in other:
            for v in vs:
                v['verdict'] = 'RETURNED: THE CELL HOLDS A NAME THE BANK LISTS UNDER ANOTHER KERNEL'
                v['cell'] = None
            continue
        keys = set((v['tag'], v['profile']) for v in vs)
        if len(keys) != 1 or L[i - 1].count(OLD) != 1:
            for v in vs:
                v['verdict'] = 'RETURNED: THE CELL`S NAMES DIFFER IN TAG OR PROFILE, OR THE WORDS NOT ONCE'
                v['cell'] = None
            continue
        tag, prof = keys.pop()
        before = L[i - 1]
        L[i - 1] = before.replace(OLD, replacement(tag, prof), 1)
        cells.append(dict(line=i, names=[v['name'] for v in vs], tag=tag, profile=prof, kernel=vs[0]['kern']))
    return NL.join(L), verdicts, cells


def planted(P):
    """the controls on lines of the seat's own: (words, ok)"""
    full = 'SIDEExplicitFormula.B321.classK'
    pr = sorted(P.get(full, set()))
    kern = pr[0][1] if pr else 'SIDE-explicit-formula'
    base = dict(kern=kern, full=full, paper='X.md', line=1)
    t1 = 'para\n| C1 | `B321.classK` | ' + OLD + ' |\n| C2 | `other` | compiled |\n'
    a1, v1, c1 = cells_of(t1, [dict(base, name='B321.classK')], P)
    t2 = 'para\n| C1 | `other` | ' + OLD + ' |\n'
    a2, v2, _c2 = cells_of(t2, [dict(base, name='Absent.name')], P)
    t3 = '| C1 | `B321.classK` | ' + OLD + ' |\n| C2 | `B321.classK` | ' + OLD + ' |\n'
    a3, v3, _c3 = cells_of(t3, [dict(base, name='B321.classK')], P)
    t4 = '| C1 | `B321.classK` | compiled at v0.48 |\n'
    a4, v4, _c4 = cells_of(t4, [dict(base, name='B321.classK')], P)
    t5 = '| C1 | `B321.classK`, `Other.thing` | ' + OLD + ' |\n'
    a5, v5, _c5 = cells_of(t5, [dict(base, name='B321.classK'), dict(base, kern='OTHER KERNEL', full='Other.thing', name='Other.thing')], P)
    want1 = t1.replace(OLD, NEW + ' v0.48', 1)
    return [('PLANTED: a line with the name and the words takes the change (the second line left)', a1 == want1 and v1[0]['verdict'] == 'CHANGED'),
            ('PLANTED: a name on no line is returned with count 0, the text left', a2 == t2 and v2[0]['verdict'].startswith('RETURNED') and v2[0]['count'] == 0),
            ('PLANTED: a name on two cells is returned with count 2, both cells standing', a3 == t3 and v3[0]['count'] == 2),
            ('PLANTED: a line without the words is left, its name returned with count 0', a4 == t4 and v4[0]['count'] == 0),
            ('PLANTED: a cell holding a name under another kernel stands, that name not touched',
             a5 == t5 and v5[0]['verdict'].startswith('RETURNED') and v5[1]['verdict'].startswith('NOT TOUCHED')),
            ('PLANTED: the profile none is written in parentheses, the standard three not',
             replacement('v1.10', 'none') == NEW + ' v1.10 (none)' and replacement('v0.48', STANDARD) == NEW + ' v0.48')]


def run(mode):
    t0 = E.utc()
    papers, kok, kctl = KT.hold()
    nb, pb = open(NAMES, 'rb').read(), open(PRINTS, 'rb').read()
    P = prints()
    base = dict((r['source'].split('/')[-1], r['source']) for r, _cb, _s in papers)
    rows = bank_rows(base)
    I = KT.ids()
    out, recs = [], []
    for r, cb, st_ in papers:
        p = r['source'].split('/')[-1]
        prow = [x for x in rows if x['paper'] == p]
        comp = cb.decode('utf-8') if cb is not None else None
        rec = dict(r)
        rec['comp5_bytes'], rec['comp5_sha'] = r.get('comp_bytes'), r.get('comp_sha')
        rec['bank_names'] = len(prow)
        rec['bank_names_touchable'] = sum(1 for x in prow if x['kern'].startswith('SIDE-'))
        rec['bank_lines'] = len(set(x['line'] for x in prow))
        if comp is None or r.get('verdict') != 'EQUAL':
            rec['status_verdict'] = 'NOT HELD BY (5)'
            recs.append((rec, None))
            continue
        ed, verdicts, cells = cells_of(comp, prow, P)
        CL, EL = comp.split(NL), ed.split(NL)
        diff = [i for i, (a, b) in enumerate(zip(CL, EL), 1) if a != b]
        rec['cells_changed'] = len(cells)
        rec['cells'] = cells
        rec['names'] = [dict((k, v.get(k)) for k in ('name', 'full', 'kern', 'line', 'verdict', 'count', 'cell', 'tag', 'profile')) for v in verdicts]
        rec['names_changed'] = sum(1 for v in verdicts if v['verdict'] == 'CHANGED')
        rec['names_returned'] = [dict(name=v['name'], count=v['count'], why=v['verdict'], line=v['line']) for v in verdicts if v['verdict'].startswith('RETURNED')]
        rec['diff_ok'] = len(CL) == len(EL) and diff == [c['line'] for c in cells] and all(
            CL[c['line'] - 1].replace(OLD, replacement(c['tag'], c['profile']), 1) == EL[c['line'] - 1] for c in cells)
        eb = ed.encode('utf-8')
        rec['comp_bytes'], rec['comp_sha'] = len(eb), E.sha(eb)
        rec['ids_risen_status'] = sum(1 for a, b in zip(KT.idvec(comp, I), KT.idvec(ed, I)) if b > a)
        rec['screens_edition'] = E.screened(ed)[0]
        rec['status_verdict'] = 'WRITTEN WITH NAMES RETURNED' if rec['names_returned'] else 'WRITTEN'
        recs.append((rec, eb))
    pl = planted(P)
    tag_ok = all(any(x[1] == k and x[2] == c for s in P.values() for x in s) for k, (_t, c) in TAGS.items())
    held = [r for r, eb in recs if eb is not None]
    ctl = [('tools/b784_keys.py hold(): its controls %d of %d as wanted, the compositions at part 2`s digests %d of 9' % (
                sum(1 for _w, c in kctl if c), len(kctl), sum(1 for r, _cb, _s in papers if r.get('verdict') == 'EQUAL')),
            kok and sum(1 for r, _cb, _s in papers if r.get('verdict') == 'EQUAL') == 9),
           ('data/b783_print_names.txt at b783`s digest (sha256 %s, wanted %s) and data/b783_axiom_prints.txt (%s, wanted %s)' % (
               E.sha(nb)[:16], NAMES_SHA, E.sha(pb)[:16], PRINTS_SHA), E.sha(nb).startswith(NAMES_SHA) and E.sha(pb).startswith(PRINTS_SHA)),
           ('the prints at each tag`s commit: %s' % ', '.join('%s %s %s' % (k, t, c) for k, (t, c) in TAGS.items()), tag_ok),
           ('the bank`s name rows for the nine sources: %d (%s)' % (len(rows), ', '.join('%s %d' % (r['source'].split('/')[-1].split('_v')[0], r['bank_names']) for r, _e in recs)),
            len(rows) > 0),
           ('each composition differs from its edition at the changed cells alone, each by the one replacement: %d of %d' % (
               sum(1 for r in held if r['diff_ok']), len(held)), all(r['diff_ok'] for r in held) and len(held) == 9),
           ('the author`s identifiers, the account and a host`s address: no count risen by the step (risen %d)' % sum(r['ids_risen_status'] for r in held),
            all(r['ids_risen_status'] == 0 for r in held)),
           ('the card`s screens over each edition: %s' % ', '.join(str(r['screens_edition']) for r in held), all(r['screens_edition'] == 0 for r in held))]
    ctl += pl
    ok = all(c for _w, c in ctl)
    W = ['%s -- (R394)(6): THE STATUS CELLS FROM THE PRINTS, READ %s by tools/b784_status.py %s; the compositions held by tools/b784_keys.py' % (ACT, t0, mode),
         '### each name data/b783_print_names.txt gives a source, found by its name on a line of the composition with the words; the tag of (R393)(5)',
         '### and the profile from data/b783_axiom_prints.txt; no line of a paper printed. (N2): the cells changed against the bank`s count, no name returned.', '']
    for r, eb in recs:
        W.append('## %s -> %s' % (r['source'], r['edition']))
        if eb is None:
            W.append('  %s' % r['status_verdict'])
            continue
        W.append('  THE DIGEST AFTER (5): %d bytes, sha256 %s (part 2`s) ; THE BANK: name rows %d (%d under the three kernels), source lines %d' % (
            r['comp5_bytes'], r['comp5_sha'][:16], r['bank_names'], r['bank_names_touchable'], r['bank_lines']))
        for c in r['cells']:
            W.append('    cell :%d | %s | %s %s%s' % (c['line'], ', '.join(c['names']), c['kernel'], c['tag'], '' if c['profile'] == STANDARD else ' (%s)' % c['profile']))
        for n in r['names_returned']:
            W.append('    RETURNED %s (the bank`s :%d) | count %s | %s' % (n['name'], n['line'], n['count'], n['why']))
        for n in r['names']:
            if n['verdict'].startswith('NOT TOUCHED'):
                W.append('    NOT TOUCHED %s (the bank`s :%d) | %s' % (n['name'], n['line'], n['kern']))
        W.append('  CELLS CHANGED %d ; NAMES CHANGED %d OF %d ; NAMES RETURNED %d ; THE EDITION: %d bytes, sha256 %s ; %s' % (
            r['cells_changed'], r['names_changed'], r['bank_names_touchable'], len(r['names_returned']), r['comp_bytes'], r['comp_sha'][:16], r['status_verdict']))
        W.append('')
    W += ['## THE CONTROLS'] + ['  %-160s %s' % (w, 'AS WANTED' if c else 'NOT AS WANTED') for w, c in ctl]
    W += ['', '### ### **(6): CELLS CHANGED %d ; NAMES CHANGED %d ; NAMES RETURNED %d ; NOT TOUCHED (ANOTHER KERNEL) %d ; EDITIONS %d OF 9 ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
        sum(r['cells_changed'] for r in held), sum(r['names_changed'] for r in held), sum(len(r['names_returned']) for r in held),
        sum(1 for r in held for n in r['names'] if n['verdict'].startswith('NOT TOUCHED')), len(held), sum(1 for _w, c in ctl if c), len(ctl),
        ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD')]
    print(NL.join(W))
    if mode == 'dry':
        return 0 if ok else 1
    if not ok:
        E.die('A CONTROL NOT AS WANTED')
    for p in (EBANK, EJSON):
        if os.path.exists(p):
            E.die('%s STANDS ALREADY' % os.path.basename(p))
    import hostmask as HM
    sect = NL.join(W)
    if E.idcount(sect, I) or E.screened(sect)[0] or HM.count(sect):
        E.die('AN IDENTIFIER, THE ACCOUNT, A HOST FORM OR A SCREENED LINE IN THE BANK')
    wrote = []
    for r, eb in recs:
        if eb is None:
            continue
        dst = os.path.join(PP, *r['edition'].split('/'))
        with open(dst, 'xb') as f:
            f.write(eb)
        back = open(dst, 'rb').read()
        r['read_back'] = E.sha(back) == r['comp_sha'] and len(back) == r['comp_bytes']
        r['source_unchanged'] = E.git(PP, 'status', '--porcelain', '--', r['source']).strip() == '' and E.sha(KT.blob(r['source'])) == r['src_sha']
        r['written_at'] = E.utc()
        wrote.append(r)
    unv = all(E.git(PP, 'status', '--porcelain', '--', f).strip() == '' for f in KT.KEEP)
    W += ['', '## THE WRITE: edition | bytes | sha256 | read back | the source unchanged | at']
    W += ['  %s | %d | %s | %s | %s | %s' % (r['edition'], r['comp_bytes'], r['comp_sha'][:16], 'EQUAL' if r['read_back'] else 'DIFFERS',
                                          r['source_unchanged'], r['written_at']) for r in wrote]
    W += ['', '### ### **EDITIONS WRITTEN %d OF 9, EACH A NEW FILE BESIDE ITS SOURCE ; READ BACK EQUAL %d ; SOURCES UNCHANGED %d ; '
          'THE EIGHT FILES WITH NO VERSION IN THEIR NAMES NOT EDITED %s.**' % (
              len(wrote), sum(1 for r in wrote if r['read_back']), sum(1 for r in wrote if r['source_unchanged']), unv)]
    with open(EBANK, 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(W) + NL)
    J = dict(act=ACT, at=E.utc(), part2_sha256=KT.E.sha(open(KT.PART2, 'rb').read()), controls=[[w, c] for w, c in ctl],
             papers=[dict((k, v) for k, v in r.items()) for r, _eb in recs])
    with open(EJSON, 'x', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(J, ensure_ascii=False, indent=1) + NL)
    print('')
    print(NL.join(W[-(len(wrote) + 3):]))
    print('written the nine editions in the papers` repository; data/b784_editions.txt and .json')
    return 0 if len(wrote) == 9 and unv and all(r['read_back'] and r['source_unchanged'] for r in wrote) else 1


def main(argv):
    if len(argv) == 1 and argv[0] in ('dry', 'write'):
        return run(argv[0])
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
