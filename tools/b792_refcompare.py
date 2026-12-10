# -*- coding: utf-8 -*-
"""tools/b792_refcompare.py -- b792, (R402)(2)(u), b790's gate reads, the reference tool run as b782's (7) ran it: tools/b782_refcompare.py under this
act's name for the four papers of (R402)(8), two editions written under (R402)(5) and two papers entered as files under (6) -- tools/refcompare.py's comparison, as kept, reading the blocks [MAP] of (R387), (R388) and (R390); each reference line no map holds set beside the source banks and
BIBLIOGRAPHY.md for the seat's hand read; the author's words [W10] and [W11] marked where they apply.

  dry     read and compare, print; nothing written
  write   the same, then bank data/b792_refcompare.txt (mode x)

WHY A WRAPPER. tools/refcompare.py (kept, not edited) reads its [MAP] from the act's own part 3, which for (R394) holds no block [MAP]; and
it pairs a map line with an edition by a version of two parts, where several editions carry three. b782's (7) read the blocks
[MAP] of (R387), (R388) and (R390), and so does this tool (data/b777_texts.txt, data/b778_texts.txt, data/b780_texts.txt, each read at the size and digest its
ferry gives, by tools/b779_refcompare.py's reader of any label and any number of parts). Each map line is set beside each edition by its
label's words: a line pairs with an edition where every word of its label stands in the edition's title or file stem. Where no line pairs,
the edition is compared against a map line of no entries, so that the kept comparison (RC.compare, unchanged) prints each of its reference
lines NOT IN THE MAP, with what the line says of itself, the works the body names with or without a reference line, and the reference
lines none of whose body lines names all their authors.

BESIDE, FOR THE SEAT'S HAND READ ((6)(b): "a line not in any map is read by the seat's hand against BIBLIOGRAPHY.md and the source banks"):
for each line NOT IN THE MAP that says it was read, the rows of the relay's source banks (data/b<NNN>_sources.json, every one) its work may
stand on, by tools/b779_refcompare.py's find_rows (an arXiv number; all its authors and a year; all its authors where the row or the line
names no year), and the lines of BIBLIOGRAPHY.md at the papers' HEAD naming all its authors. None of this is a verdict.

[W10]: "at a gate, a reference line the checking tool fails to match to a name in the body, where the line exists, is not an item": the
lines none of whose body lines names all their authors are printed under that word, as not items. [W11]: each reference line reading
"Not read; named for the history" is printed once, for that paper's next edition to take the words [W11] gives.

No git write; nothing fetched; no paper and no ledger written. Committed before its run.
"""
import hashlib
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
import refcompare as RC        # noqa: E402
import b779_refcompare as RW   # noqa: E402
import b792_worklist as K      # noqa: E402
import b792_keys as KT         # noqa: E402
import hostmask as HM          # noqa: E402

ACT, NL = 'b792', '\n'
BANK = os.path.join(D, 'b792_refcompare.txt')
MAPS = (('b777', '(R387)'), ('b778', '(R388)'), ('b780', '(R390)'))
TITLES = ('Index Arity at the Critical Line',
          'The Control at Discriminant \u221223',
          'The Exclusion Argument for \u03be(s), Step by Step',
          "The Alp\u00f6ge Archive Beside Weil's Criterion and Its Control at Discriminant \u221223")   # ### (R402)(8)'s titles in its order; zipped with the editions bank and the files bank, read as one list
HIST = 'named for the history'
STOPW = {'the', 'of', 'a', 'an', 'and', 'on', 'in', 'to', 'v'}


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def at_head(path):
    r = subprocess.run(['git', '-C', K.PP, 'show', 'HEAD:' + path], capture_output=True)
    return r.stdout.decode('utf-8') if r.returncode == 0 else None


def words(s):
    return set(w for w in re.findall(r'[a-z0-9ξ]+', s.lower().replace('_', ' ')) if w not in STOPW)


def pairs(ml, title, path):
    lw = words(ml['label'])
    return bool(lw) and lw <= (words(title) | words(RW.stem(path)))


def version(path):
    v = re.search(r'_v(\d+(?:_\d+)+)\.md$', path)
    return 'v' + v.group(1).replace('_', '.') if v else '?'


def source_rows():
    rows, read = [], []
    for f in sorted(os.listdir(D)):
        m = re.match(r'^(b\d+)_sources\.json$', f)
        if not m:
            continue
        try:
            j = json.load(open(os.path.join(D, f), encoding='utf-8'))
            rs = j.get('rows', []) if isinstance(j, dict) else []
        except Exception:  # noqa: BLE001
            read.append('%s NOT READ' % f)
            continue
        n = 0
        for r in rs:
            w = str(r.get('work') or '')
            if r.get('row') and w:
                rows.append((m.group(1), r.get('row'), w))
                n += 1
        read.append('%s %d' % (f, n))
    return rows, read


def bib_lines(bib, auth):
    if not auth:
        return []
    return [i for i, l in enumerate(bib.split(NL), 1) if all(re.search(r'(?<![\w])%s(?![\w])' % re.escape(a), l) for a in auth)]


def bulleted(text):
    """b786: an edition whose References section holds no line opening '- ' (A Place to Stand writes each reference as a paragraph) is read
    in its own form, as b781 read it (tools/b781_gate.py :106, "each non-blank paragraph line after the heading '## References'"): on a copy,
    each non-blank line of the section not opening '#' takes '- ' before it, every line number kept. Returns (the copy, the lines so read);
    an edition with a bulleted section, or none, is returned unchanged with 0. The kept comparison (RC) is not edited."""
    i0, R = RC.references(text)
    if i0 is None or R:
        return text, 0
    L = text.split(NL)
    lv0 = len(RC.H.match(L[i0 - 1]).group(1))
    n = 0
    for i in range(i0, len(L)):
        m = RC.H.match(L[i])
        if m and len(m.group(1)) <= lv0:
            break
        if L[i].strip() and not L[i].startswith('#'):
            L[i] = '- ' + L[i]
            n += 1
    return NL.join(L), n


def hist_lines(text):
    _i0, R = RC.references(bulleted(text)[0])
    return [(r['ln'], RC.opening(r['line'], 7)) for r in R if HIST in r['line'].lower()]


def run(mode):
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))

    # ### b792: the two editions by keys and the two papers entered as files by (6), read as one list in (8)'s order (the figures apart)
    eds = json.load(open(os.path.join(D, 'b792_editions.json'), encoding='utf-8'))['papers'] + [
        dict(source=None, edition=f['path'], comp_sha=f['sha256'], verdict='ENTERED AS A FILE')
        for f in json.load(open(os.path.join(D, 'b792_files.json'), encoding='utf-8'))['files'] if f['path'].endswith('.md')]
    case(len(eds) == 4 and [e.get('verdict') for e in eds] == ['EQUAL', 'EQUAL', 'ENTERED AS A FILE', 'ENTERED AS A FILE']
         and [e['edition'].split('/')[-1].rsplit('_v', 1)[0] for e in eds] == [
        'INDEX_ARITY_AT_THE_CRITICAL_LINE', 'THE_EPSTEIN_CONTROL_OBJECT', 'THE_EXCLUSION_ARGUMENT_FOR_XI_STEP_BY_STEP',
        'THE_ALPOGE_ARCHIVE_BESIDE_WEILS_CRITERION'],
        'the four papers in (8)`s order, the order TITLES is zipped with: the two editions EQUAL to part 2`s digest, the two papers ENTERED AS A FILE')
    laid, mapread = [], []
    for act, rl in MAPS:
        tx, dg = RW.texts_at_digest(act)
        ml = RW.map_lines(tx)
        case(tx is not None and len(ml) > 0, '%s`s part 3 (data/%s_texts.txt) at the size and digest its ferry gives (%s), its [MAP] lines %d' % (
            rl, act, dg, len(ml)))
        for x in ml:
            laid.append((act, rl, x))
        mapread.append('%s data/%s_texts.txt: %s' % (rl, act, ' ; '.join('%s %s (:%d, %d entries)' % (x['label'], x['version'], x['line'],
                                                                                                      len(x['entries'])) for x in ml) or 'none'))
    bib = at_head('BIBLIOGRAPHY.md') or ''
    case(bib.count(NL) > 100, 'BIBLIOGRAPHY.md at the papers` HEAD read (%d lines)' % bib.count(NL))
    srows, sread = source_rows()
    case(len(srows) > 100, 'the relay`s source banks read: %d rows over %d banks' % (len(srows), len(sread)))
    banks = RC.Banks(ACT, K.PP)
    papers, table, own = [], [], []
    pb = '# P\n\nBody.\n\n## References\n\nAlpha, A. (1901). A work. Read whole.\n\nBeta, B. (1902). Another. Not read.\n\n## Glossary\n\nx\n'
    pbt, pbn = bulleted(pb)
    case(pbn == 2 and [r['ln'] for r in RC.references(pbt)[1]] == [7, 9] and pbt.split(NL)[12] == 'x' and bulleted(pbt) == (pbt, 0)
         and bulleted('# P\n\n## References\n\n- A. B, x. Read whole.\n') == ('# P\n\n## References\n\n- A. B, x. Read whole.\n', 0),
         'PLANTED: a References section of two paragraphs read as two lines at :7 and :9, the next heading`s section untouched ; a bulleted '
         'section unchanged')
    for e, title in zip(eds, TITLES):
        t = at_head(e['edition'])
        case(t is not None and sha(t).startswith(e['comp_sha'][:16]), '%s at the papers` HEAD at its bank`s digest (after (5) and (6))' % e['edition'])
        if t is None:
            continue
        t, nbul = bulleted(t)
        if nbul:
            own.append('%s: ITS REFERENCES ARE PARAGRAPHS, READ IN THEIR OWN FORM (b781`s reading): %d LINES' % (e['edition'], nbul))
        pr = [(act, rl, x) for act, rl, x in laid if pairs(x, title, e['edition'])]
        if len(pr) > 1:
            # ### b784's reading, a case b782's (7) did not meet (none of its six paired): the lines that pair are one paper's map across the
            # ### rulings, merged in the order MAPS reads them, an entry of a later line replacing an earlier one of the same name (the dry of
            # ### 05:50:16Z held on Paths v1.5 and Residue v2.5, each paired by (R387)'s and (R388)'s lines; data/b784_misses.txt)
            if len(set(x['label'] for _a, _r, x in pr)) != 1:
                case(False, '%s: map lines of more than one label pair with it' % e['edition'])
                pr = []
            else:
                ent = []
                for _a, _r, x in pr:
                    for en in x['entries']:
                        ent = [o for o in ent if o[0] != en[0]] + [en]
                mrg = dict(pr[-1][2])
                mrg['entries'] = ent
                case(len(ent) == len(set(o[0] for o in ent)) and len(ent) >= max(len(x['entries']) for _a, _r, x in pr),
                     '%s: %d map lines of the label %s merged in the rulings` order (%s), %d entries' % (
                         e['edition'], len(pr), pr[0][2]['label'], ' + '.join('%s %s %d' % (r_, x['version'], len(x['entries'])) for _a, r_, x in pr),
                         len(ent)))
                pr = pr[-1:] + pr[:-1]
                pr[0] = (pr[0][0], ' + '.join(r_ for _a, r_, _x in sorted(pr, key=lambda z: [m[0] for m in MAPS].index(z[0]))), mrg)
        mp = dict(pr[0][2]) if pr else dict(label=RW.stem(e['edition']), version=version(e['edition']), entries=[], line=0)
        res = RC.compare(t, mp, banks)
        papers.append((e, title, mp, res, t, pr))
        table.append('  %s | %s | %s' % (e['edition'], version(e['edition']), ('%s %s %s :%d' % (pr[0][1], pr[0][2]['label'], pr[0][2]['version'],
                                                                                           pr[0][2]['line'])) if pr else 'NO MAP LINE PAIRS'))
    case(len(papers) == 4, 'four papers compared')
    # ### planted controls on the first paper
    if papers:
        e0, t0n, mp0, res0, t0, _pr0 = papers[0]
        R0 = res0['R']
        case(bool(R0) and all(r['verdict'] == 'NOT IN THE MAP' for r in res0['rows']) == (not mp0['entries']),
             'the first paper: each of its %d reference lines NOT IN THE MAP where no map line pairs with it (%s)' % (
                 len(R0), 'no map line pairs' if not mp0['entries'] else 'a map line pairs'))
        if R0:
            r1 = R0[0]
            pm = dict(label=mp0['label'], version=mp0['version'], line=0, entries=[(' '.join(r1['authors'][:1]) or 'X', 'b777:SRC-R0')])
            x = next(r for r in RC.compare(t0, pm, banks)['rows'] if r['ln'] == r1['ln'])
            case(x['verdict'] == 'DIFFERS', 'PLANTED: a map line naming the first paper`s :%d by its first author, its row b777:SRC-R0 (no bank holds '
                 'it): the line compared, %s' % (r1['ln'], x['verdict']))
            L = t0.split(NL)
            L.insert(R0[-1]['ln'], '- Q. Zzyzx, *A planted work*, Planted J. 1 (1901), 1–2. Not read; named for the history; the attribution is classical.')
            case([o for _l, o in hist_lines(NL.join(L)) if 'Zzyzx' in o] and not hist_lines(t0) == hist_lines(NL.join(L)),
                 'PLANTED: a line "Not read; named for the history" found by the [W11] reader')
            L = t0.split(NL)
            L.insert(2, 'As Zzyzx 1901 showed, a planted work.')
            pr_ = RC.compare(NL.join(L), mp0, banks)
            case(any(w[1] == 'Zzyzx' and w[4] for w in pr_['works']), 'PLANTED: a work the body names by author and year with no reference line printed')
        # ### b792: the first paper of this act is Index Arity at the Critical Line, as at b792
        case(not pairs(dict(label='PATHS'), t0n, e0['edition']) and pairs(dict(label='INDEX ARITY'), t0n, e0['edition']),
             'PLANTED: the label PATHS does not pair with the first paper (Index Arity at the Critical Line), the label INDEX ARITY does')
    case(RW.find_rows('- A. Watkins, *A t*, 2004. Read whole.', ['Watkins'], [('b0', 'SRC-1', 'Watkins, A t (2004)')]) == [('b0', 'SRC-1', 'BY ITS AUTHORS AND YEAR')],
         'PLANTED: find_rows reads a row by its authors and year')
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    phead = subprocess.run(['git', '-C', K.PP, 'rev-parse', '--short=8', 'HEAD'], capture_output=True).stdout.decode().strip()
    out = ['%s -- (R402)(2)(u), AS b782`S (7) RAN IT: EACH REFERENCE LINE OF THE FOUR PAPERS SET BESIDE THE MAPS OF (R387), (R388) AND (R390) BY '
           'tools/refcompare.py`s COMPARISON, AS KEPT, through tools/b792_refcompare.py %s (%s); the papers` HEAD %s' % (ACT, mode, stamp, phead), '',
           '### THE KEPT VERDICT: AGREES or DIFFERS for a line a map holds; NOT IN THE MAP for one no map holds, which (6)(b) gives to the seat`s hand',
           '### read against BIBLIOGRAPHY.md and the source banks, printed beside each such line and outside every verdict. Opening words only of',
           '### each paper`s lines; no other line of a paper printed. [W10]: a line the tool fails to match to a name in the body, where the line',
           '### exists, is not an item. [W11]: a line "Not read; named for the history" is printed once.', '',
           '## THE MAPS READ'] + ['  ' + m for m in mapread] + ['', '## EACH EDITION BESIDE THE MAP LINES (a line pairs where every word of its '
                                                                     'label stands in the edition`s title or stem)'] + table + [
           '', '## THE SOURCE BANKS READ: ' + ' ; '.join(sread),
           '## THE EDITIONS READ IN THEIR OWN FORM (b786`s reading): ' + (' ; '.join(own) or 'NONE'), '']
    tot = dict(rows=0, agrees=0, differs=0, notmap=0, works_none=0, unnamed=0, hist=0, read_notmap=0, rowless=0)
    per = []
    for e, title, mp, res, t, pr in papers:
        ag = sum(1 for r in res['rows'] if r['verdict'] == 'AGREES')
        df = [r for r in res['rows'] if r['verdict'] == 'DIFFERS']
        nm = [r for r in res['rows'] if r['verdict'] == 'NOT IN THE MAP']
        wn = [w for w in res['works'] if w[4]]
        hl = hist_lines(t)
        Rby = dict((r['ln'], r) for r in res['R'])
        per.append('%s %d LINES, NOT IN THE MAP %d' % (RW.stem(e['edition']), len(res['rows']), len(nm)))
        out += ['## %s %s (%s, its References from :%d, the body to :%d): ROWS %d ; AGREES %d ; DIFFERS %d ; NOT IN THE MAP %d' % (
            RW.stem(e['edition']), version(e['edition']), e['edition'], res['i0'] or 0, res['body_end'] - 1, len(res['rows']), ag, len(df), len(nm))]
        for r in res['rows']:
            car = (' ; ITS CARRIER ' + ', '.join(':%d' % x for x in r['line_carriers'])) if r['line_carriers'] else ''
            out.append('  :%d %s | MAP %s = %s | THE LINE: %s%s | %s%s' % (
                r['ln'], r['open'], r['key'] or '-', r['target'] or '-', r['kind'], car, r['verdict'],
                (' -- ' + ' ; '.join(r['reasons'])) if r['reasons'] else ''))
            if r['verdict'] == 'NOT IN THE MAP' and r['kind'].startswith('READ'):
                tot['read_notmap'] += 1
                rl = Rby[r['ln']]
                au = RW.authors_over(rl['line'])
                fr = RW.find_rows(rl['line'], au, srows)
                bl = bib_lines(bib, au)
                tot['rowless'] += not fr
                out.append('      BESIDE, FOR THE HAND READ: authors %s ; source rows %s ; BIBLIOGRAPHY.md lines %s' % (
                    ', '.join(au) or '-', ' ; '.join('%s:%s %s' % x for x in fr[:6]) or 'NONE FOUND', ', '.join(':%d' % x for x in bl[:8]) or 'none'))
        out.append('  THE WORKS THE BODY NAMES (%d; with no reference line %d) ; THE MATCHERS` YIELD: %s:' % (len(res['works']), len(wn), res['yld']))
        for w in res['works']:
            out.append('    :%d %s %s -- %s [%s]' % (w[0], w[1], w[2] or '(no year)', w[3], w[5]))
        out.append('  [W10] THE REFERENCE LINES NONE OF WHOSE BODY LINES NAMES ALL THEIR AUTHORS (%d), each line existing, NOT ITEMS:' % len(res['unnamed']))
        for ln, op, cof in res['unnamed']:
            out.append('    :%d %s%s' % (ln, op, (' -- THE CARRIER OF ' + ', '.join(':%d' % x for x in cof)) if cof else ''))
        out.append('  [W11] THE LINES "Not read; named for the history" (%d)%s' % (len(hl), ''.join(' ; :%d %s' % x for x in hl)))
        out.append('')
        for k_, n_ in (('rows', len(res['rows'])), ('agrees', ag), ('differs', len(df)), ('notmap', len(nm)), ('works_none', len(wn)),
                       ('unnamed', len(res['unnamed'])), ('hist', len(hl))):
            tot[k_] += n_
    out += ['## THE CONTROLS'] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    good = sum(1 for ok, _w in ctl if ok)
    verdict = ('### ### **REFCOMPARE FOR b792: PAPERS %d ; ROWS %d ; AGREES %d ; DIFFERS %d ; NOT IN THE MAP %d (SAYING READ %d, NO SOURCE ROW FOUND %d, '
               'FOR THE HAND READ) ; BODY WORKS WITH NO REFERENCE LINE %d ; [W10] LINES THE BODY DOES NOT NAME %d, NOT ITEMS ; [W11] LINES %d ; %s ; '
               'CONTROLS %d OF %d AS WANTED ; %s.**' % (len(papers), tot['rows'], tot['agrees'], tot['differs'], tot['notmap'], tot['read_notmap'],
                                                     tot['rowless'], tot['works_none'], tot['unnamed'], tot['hist'], ' ; '.join(per), good, len(ctl),
                                                     'WRITTEN' if mode == 'write' else 'DRY'))
    out += ['', verdict]
    text = NL.join(out)
    print(HM.mask(text))
    if good != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if mode != 'write':
        return 0
    I = KT.ids()
    if HM.count(text) or not I or sum(text.lower().count(i.lower()) for i in I if i):
        sys.exit('### A HOST FORM OR AN IDENTIFIER IN THE BANK, OR NO IDENTIFIER READ -- NOTHING WRITTEN')
    with open(BANK, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(text + NL)
    print('written data/b792_refcompare.txt (%d bytes, sha256 %s) ; identifiers read %d, in the bank 0 ; host forms 0' % (
        len((text + NL).encode('utf-8')), sha(text + NL)[:16], len(I)))
    return 0


def main(argv):
    if argv[:1] in (['dry'], ['write']):
        return run(argv[0])
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
