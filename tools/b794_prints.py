# -*- coding: utf-8 -*-
"""tools/b794_prints.py -- b794, (R404)(5)(c): THE PRINT SENTENCES. A tool of this act, committed before its run.

Reads, in each of the twenty editions at the papers' HEAD (relay data/b794_editions.json, each blob at its digest), every table line whose
Status cell says that a name's axioms ARE in the print of the build at a tag ("its axioms are in the print of the build at vX", "the axioms
of `A`, `B` are in the print of the build at vX"), and finds each name's line in relay data/b793_axiom_prints.txt, or in
data/b793_banked_prints.json, at that row's kernel. The names of a cell: those its sentence names by backticks where it names them ("the
axioms of `A`"), else the row's principal names ("its axioms"); each resolved to its full name and kernel by the re-pin reader's rows of this
act (relay data/b794_repin_rows.json, the builder's reader), and where that bank holds no row for the line, from the cell's own backticked
names and its Kernel and tag cell. A print line is a line naming the axioms of the name at the kernel; a line reading NO BANKED PRINT AT THE
TAG is not one. Each cell one disposition:

  FOUND                  every name of the cell has its print line at the row's kernel, at the commit of the tag the sentence names
  FOUND, ANOTHER COMMIT  every name has its print line, one of them at a commit other than the tag's (named for the closing)
  NOT FOUND              a name of the cell has no print line at the row's kernel (named for the closing, with its paper and label)
  TAG DIFFERS            the sentence's tag is not the row's cited tag (named for the closing)

Beside them, the cells that say a name's axioms are NOT in the print of the build at its tag are listed apart, each with whether a print line
stands for its names (a sentence the banks contradict is named). (5)(c): each found, the act goes on; one not found, the cell is named in
the closing and goes to the navigator.

THE CONTROLS, BEFORE THE CELLS, THROUGH THE SAME FUNCTION ((5)(c)): the print lines read per kernel equal to b793's own count line (a mend
after the tool's first run read the SIDE-fano-darkness section, indented six spaces, as empty and named its three cells NOT FOUND); a planted cell naming a declaration absent from both banks
(`Planted794NoSuchDeclaration` at SIDE-kernel v1.12) must read NOT FOUND; a planted cell naming a declaration both read in the bank
(`SIDEExplicitFormula.B321.h2_sign` at SIDE-explicit-formula v0.51) must read FOUND; a planted cell whose sentence names v1.11 on a row at
v1.12 must read TAG DIFFERS. Where a control is not as wanted, the cells are not read and the bank says so.

  python -X utf8 -u tools/b794_prints.py dry     prints the reading; writes nothing
  python -X utf8 -u tools/b794_prints.py bank    the same, written to data/b794_print_sentences.txt and .json (mode x)

No paper, bank or kernel written but the two banks; nothing fetched; no git write; no folder of the host printed.
"""
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import time

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b794_worklist as K   # noqa: E402

PP, PP_REV = K.PP, '8c1b7120'
NL = '\n'
POS = re.compile(r'(?:(?P<its>\bits axioms)|the axioms of (?P<names>(?:`[^`]+`(?:,\s*|,?\s*and\s*)?)+))\s+are in the print of the build at (?P<tag>v[\d.]*\d|its tag)', re.I)
NEG = re.compile(r'(?:(?P<its>\bits axioms)|the axioms of (?P<names>(?:`[^`]+`(?:,\s*|,?\s*and\s*)?)+))\s+are not in the print of the build at (?P<tag>v[\d.]*\d|its tag)', re.I)
ANYPRINT = re.compile(r'in the print of the build', re.I)
TICK = re.compile(r'`([^`]+)`')
KT = re.compile(r'^(SIDE-[A-Za-z0-9-]+) (v[\d.]*\d)')


def die(m):
    sys.exit('### %s -- NOTHING WRITTEN' % m)


def git(repo, *a):
    r = subprocess.run(['git', '-C', repo] + list(a), capture_output=True)
    return r.stdout if r.returncode == 0 else None


def cells(l):
    s = l.strip()
    if s.startswith('|'):
        s = s[1:]
    if s.endswith('|'):
        s = s[:-1]
    return [c.strip() for c in s.split('|')]


def print_banks():
    """{kernel: {full name: [(bank, line or key, commit or None, text)]}} for print lines alone; and the NO BANKED PRINT names."""
    P, NO = {}, {}
    L = io.open(os.path.join(D, 'b793_axiom_prints.txt'), encoding='utf-8').read().split(NL)
    k = None
    for i, l in enumerate(L, 1):
        m = re.match(r'^## (SIDE-[A-Za-z0-9-]+)\b', l)
        if m:
            k = m.group(1)
            continue
        if l.startswith('## '):
            k = None
            continue
        m = re.match(r'^ {4,}(\S+): (.*)$', l)   # ### b794 mend: the SIDE-fano-darkness section stands at six spaces, the others at four
        if m and k:
            nm, rest = m.group(1), m.group(2)
            if rest.startswith('NO BANKED PRINT'):
                NO.setdefault(k, {}).setdefault(nm, []).append(('data/b793_axiom_prints.txt', i))
            elif rest.startswith('axioms '):
                c = re.search(r'%s at ([0-9a-f]{7,40})' % re.escape(k), rest)
                P.setdefault(k, {}).setdefault(nm, []).append(('data/b793_axiom_prints.txt', ':%d' % i, c.group(1) if c else None, rest))
    J = json.load(io.open(os.path.join(D, 'b793_banked_prints.json'), encoding='utf-8'))
    for k, v in J.items():
        if k.startswith('_') or not isinstance(v, dict):
            continue
        for nm, rest in v.items():
            if nm.startswith('_') or not isinstance(rest, str):
                continue
            if rest.startswith('NO BANKED PRINT'):
                NO.setdefault(k, {}).setdefault(nm, []).append(('data/b793_banked_prints.json', nm))
            elif rest.startswith('axioms '):
                c = re.search(r'%s at ([0-9a-f]{7,40})' % re.escape(k), rest)
                P.setdefault(k, {}).setdefault(nm, []).append(('data/b793_banked_prints.json', '[%s][%s]' % (k, nm), c.group(1) if c else None, rest))
    return P, NO


def resolve(R, paper, ln, line, m):
    """[(short, full, kernel, cited tag, role)] the names of the cell, and the row's kernel and tag."""
    rows = [d for d in R if d['paper'] == paper and d['line'] == ln]
    c = cells(line)
    if m.group('names'):
        want = TICK.findall(m.group('names'))
    else:
        want = None
    out = []
    if rows:
        pick = [d for d in rows if (d['name'] in want or d['full'] in want or d['full'].endswith('.' + d['name']) and d['name'] in want)] if want else \
               [d for d in rows if d['role'] == 'principal']
        seen = set()
        for d in pick:
            if (d['kernel'], d['full']) not in seen:
                seen.add((d['kernel'], d['full']))
                out.append((d['name'], d['full'], d['kernel'], d['cited_ref'], d['role']))
        if want:
            for w in want:
                if not any(o[0] == w or o[1] == w for o in out):
                    out.append((w, w, rows[0]['kernel'], rows[0]['cited_ref'], 'named, no row of the reader'))
        return out, 'the re-pin rows'
    kt = [KT.match(x) for x in c if KT.match(x)]
    if not kt:
        return [], 'no row of the reader and no Kernel and tag cell'
    k, tag = kt[0].group(1), kt[0].group(2)
    decl = c[2] if len(c) > 2 else ''   # ### the Declaration cell, the third of the builder's form
    names = want or TICK.findall(decl)[:1]
    return [(n, n, k, tag, 'principal') for n in names], 'the cell`s own names'


def dispose(P, NO, newest, R, paper, ln, line, m):
    names, how = resolve(R, paper, ln, line, m)
    tag = m.group('tag')
    found, miss, other = [], [], []
    if not names:
        return dict(disposition='NOT FOUND', why='no name resolved (%s)' % how, names=[], how=how, tag=tag)
    if tag != 'its tag' and any(n[3] != tag for n in names):
        return dict(disposition='TAG DIFFERS', why='the sentence names %s, the row cites %s' % (tag, ', '.join(sorted(set(n[3] for n in names)))),
                    names=[n[1] for n in names], how=how, tag=tag)
    for short, full, k, ref, role in names:
        hits = (P.get(k) or {}).get(full) or []
        if not hits:
            miss.append(dict(name=full, kernel=k, no_banked=[list(x) for x in (NO.get(k) or {}).get(full, [])]))
            continue
        tc = (newest.get(k) or {}).get('commit') or ''
        at = [h for h in hits if h[2] and tc.startswith(h[2])]
        (found if at else other).append(dict(name=full, kernel=k, where='%s %s' % (hits[0][0], hits[0][1]), commit=hits[0][2], tag_commit=tc[:8]))
    disp = 'NOT FOUND' if miss else ('FOUND, ANOTHER COMMIT' if other else 'FOUND')
    return dict(disposition=disp, names=[n[1] for n in names], how=how, tag=tag, found=found, other=other, missing=miss)


def main(argv):
    if argv not in (['dry'], ['bank']):
        print(__doc__)
        return 2
    t0 = time.time()
    eds = json.load(io.open(os.path.join(D, 'b794_editions.json'), encoding='utf-8'))['papers']
    if len(eds) != 20:
        die('THE EDITIONS BANK NAMES %d PAPERS, NOT 20' % len(eds))
    RJ = json.load(io.open(os.path.join(D, 'b794_repin_rows.json'), encoding='utf-8'))
    R, newest = RJ['rows'], RJ['newest']
    if RJ.get('papers_rev') != PP_REV:
        die('THE RE-PIN ROWS READ THE PAPERS AT %s, NOT %s' % (RJ.get('papers_rev'), PP_REV))
    P, NO = print_banks()
    H = ['b794 -- (R404)(5)(c): THE PRINT SENTENCES OF THE TWENTY EDITIONS, EACH NAME FOUND IN b793`S PRINT BANKS AT ITS KERNEL (tools/b794_prints.py, %s)' %
         time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), '',
         '### the editions at the papers` HEAD %s, each at the editions bank`s digest; the names resolved by the re-pin rows of this act' % PP_REV,
         '### (data/b794_repin_rows.json); the print lines of data/b793_axiom_prints.txt and data/b793_banked_prints.json, a NO BANKED PRINT line',
         '### not one; the tag`s commit from the re-pin rows` newest tags. Nothing fetched; no paper, bank or kernel written but this bank.', '',
         '## THE PRINT BANKS: %s' % ' ; '.join('%s %d' % (k, len(v)) for k, v in sorted(P.items())),
         '  names with NO BANKED PRINT AT THE TAG: %s' % (' ; '.join('%s %d' % (k, len(v)) for k, v in sorted(NO.items())) or 'none'), '']
    # ### the controls, through the same function
    H.append('## THE CONTROLS, BEFORE THE CELLS, THROUGH THE SAME FUNCTION')
    CP = 'planted/b794_control.md'
    cases = [('NOT FOUND', 'a planted cell naming a declaration absent from both banks',
              '| P-1 | planted | `Planted794NoSuchDeclaration` | SIDE-kernel v1.12 | `Kernel/Core.lean` :53 | DERIVES | derived; its axioms are in the print of the build at v1.12 |'),
             ('FOUND', 'a planted cell naming a declaration both read in the bank',
              '| P-2 | planted | `SIDEExplicitFormula.B321.h2_sign` | SIDE-explicit-formula v0.51 | `SIDEExplicitFormula/H2Sign.lean` :29 | definition | definition; its axioms are in the print of the build at v0.51 |'),
             ('TAG DIFFERS', 'a planted cell whose sentence names v1.11 on a row at v1.12',
              '| P-3 | planted | `seven_classes` | SIDE-kernel v1.12 | `Bridge/TheBridgeComplete.lean` :25 | DERIVES | derived; its axioms are in the print of the build at v1.11 |')]
    # ### b794 mend: the print lines read per kernel against b793's own count, its last verdict line ("<kernel> N of N printed")
    vl = [l for l in io.open(os.path.join(D, 'b793_axiom_prints.txt'), encoding='utf-8').read().split(NL) if l.startswith('### ### **b793 THE AXIOM PRINTS')]
    own = dict((m.group(1), int(m.group(2))) for m in re.finditer(r'(SIDE-[A-Za-z0-9-]+) (\d+) of \d+ printed', vl[-1] if vl else ''))
    got = dict((k, len(P.get(k) or {})) for k in own)
    cok = bool(own) and got == own
    H.append('  %s | the print lines read per kernel equal b793`s own count line: %s | read %s' % (
        'AS WANTED' if cok else 'NOT AS WANTED', ' ; '.join('%s %d' % kv for kv in sorted(own.items())) or 'NO COUNT LINE',
        ' ; '.join('%s %d' % kv for kv in sorted(got.items()))))
    for k, (want, what, line) in enumerate(cases, 1):
        m = POS.search(line)
        d = dispose(P, NO, newest, R, CP, k, line, m) if m else dict(disposition='NO SENTENCE READ')
        good = d['disposition'] == want
        cok &= good
        H.append('  %s | %s | wanted %s | got %s (%s)' % ('AS WANTED' if good else 'NOT AS WANTED', what, want, d['disposition'], ', '.join(d.get('names', [])) or '-'))
    H.append('  ### **THE CONTROLS %s**' % ('AS WANTED' if cok else 'NOT AS WANTED -- THE CELLS NOT READ'))
    cellsout, negs, unread = [], [], []
    if cok:
        for e in eds:
            raw = git(PP, 'cat-file', '-p', '%s:%s' % (PP_REV, e['edition']))
            if raw is None or not hashlib.sha256(raw).hexdigest().startswith(e['comp_sha'][:16]):
                die('%s AT %s NOT AT THE EDITIONS BANK`S DIGEST' % (e['edition'], PP_REV))
            for ln, line in enumerate(raw.decode('utf-8').split(NL), 1):
                if not line.lstrip().startswith('|') or not ANYPRINT.search(line):
                    continue
                ms = list(POS.finditer(line))
                ns = list(NEG.finditer(line))
                if not ms and not ns:
                    unread.append(dict(paper=e['edition'], line=ln, label=cells(line)[0]))
                for m in ms:
                    d = dispose(P, NO, newest, R, e['edition'], ln, line, m)
                    d.update(paper=e['edition'], line=ln, label=cells(line)[0])
                    cellsout.append(d)
                for m in ns:
                    names, how = resolve(R, e['edition'], ln, line, m)
                    pr = [n[1] for n in names if (P.get(n[2]) or {}).get(n[1])]
                    negs.append(dict(paper=e['edition'], line=ln, label=cells(line)[0], names=[n[1] for n in names], kernel=names[0][2] if names else None,
                                     printed=pr, verdict='THE BANKS HOLD A PRINT FOR %s' % ', '.join(pr) if pr else 'NO PRINT IN THE BANKS, AS THE CELL SAYS'))
        H += ['', '## EACH CELL: paper :line | label | the tag it names | the names (how resolved) | DISPOSITION | where each print line stands']
        for d in cellsout:
            where = '; '.join('%s %s' % (f['name'], f['where']) for f in d.get('found', []) + d.get('other', []))
            H.append('  %s :%d | %s | %s | %s (%s) | %s | %s' % (d['paper'].split('/')[-1], d['line'], d['label'], d['tag'], ', '.join(d['names']) or '-',
                                                               d['how'], d['disposition'], where or d.get('why', '-')))
            for x in d.get('missing', []):
                H.append('      NOT FOUND: %s at %s%s' % (x['name'], x['kernel'], (' ; a NO BANKED PRINT line at %s' % ', '.join('%s %s' % tuple(y) for y in x['no_banked'])) if x['no_banked'] else ''))
            for x in d.get('other', []):
                H.append('      ANOTHER COMMIT: %s printed at %s, the tag`s commit %s' % (x['name'], x['commit'], x['tag_commit']))
        H += ['', '## THE CELLS THAT SAY A NAME`S AXIOMS ARE NOT IN THE PRINT OF THE BUILD AT ITS TAG: %d' % len(negs)]
        H += ['  %s :%d | %s | %s at %s | %s' % (d['paper'].split('/')[-1], d['line'], d['label'], ', '.join(d['names']) or '-', d['kernel'], d['verdict']) for d in negs]
        H += ['', '## THE TABLE LINES NAMING THE PRINT OF THE BUILD IN A FORM NEITHER READING TAKES: %d' % len(unread)]
        H += ['  %s :%d | %s' % (d['paper'].split('/')[-1], d['line'], d['label']) for d in unread]
    cnt = {}
    for d in cellsout:
        cnt[d['disposition']] = cnt.get(d['disposition'], 0) + 1
    named = [d for d in cellsout if d['disposition'] != 'FOUND']
    negbad = [d for d in negs if d['printed']]
    H += ['', '## (5)(c) THE CELLS NAMED FOR THE CLOSING: %d' % (len(named) + len(negbad) + len(unread))]
    H += ['  %s :%d | %s | %s | %s' % (d['paper'].split('/')[-1], d['line'], d['label'], d['disposition'], ', '.join(d['names']) or '-') for d in named]
    H += ['  %s :%d | %s | A NOT-IN-THE-PRINT CELL THE BANKS CONTRADICT | %s' % (d['paper'].split('/')[-1], d['line'], d['label'], ', '.join(d['printed'])) for d in negbad]
    H += ['  %s :%d | %s | A PRINT SENTENCE IN A FORM NOT READ' % (d['paper'].split('/')[-1], d['line'], d['label']) for d in unread]
    held = cok and bool(cellsout) and not named and not negbad and not unread
    H.append('### ### **b794 THE PRINT SENTENCES: CONTROLS %s ; CELLS %d: FOUND %d, FOUND AT ANOTHER COMMIT %d, NOT FOUND %d, TAG DIFFERS %d ; NOT-IN-THE-PRINT CELLS %d, '
             'CONTRADICTED %d ; FORMS NOT READ %d ; NAMED %d ; (N4) %s ; %.0f s.**' % (
                 'AS WANTED' if cok else 'NOT AS WANTED', len(cellsout), cnt.get('FOUND', 0), cnt.get('FOUND, ANOTHER COMMIT', 0), cnt.get('NOT FOUND', 0),
                 cnt.get('TAG DIFFERS', 0), len(negs), len(negbad), len(unread), len(named) + len(negbad) + len(unread), 'HOLDS' if held else 'DOES NOT HOLD',
                 time.time() - t0))
    text = NL.join(H) + NL
    for bad in ('Users', 'ECHOCH', 'AppData', 'hotmail'):
        if bad in text:
            die('THE BANK WOULD HOLD A HOST FORM')
    if argv == ['bank']:
        with io.open(os.path.join(D, 'b794_print_sentences.txt'), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(text)
        with io.open(os.path.join(D, 'b794_print_sentences.json'), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(json.dumps(dict(papers_rev=PP_REV, controls_as_wanted=cok, cells=cellsout, not_in_print=negs, unread=unread, held=held),
                                indent=1, ensure_ascii=False) + NL)
        print('written data/b794_print_sentences.txt and data/b794_print_sentences.json')
    sys.stdout.write(NL.join(H[:40] + ['...'] + H[-(len(named) + len(negbad) + len(unread) + 4):]) + NL if len(H) > 60 else text)
    return 0 if cok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
