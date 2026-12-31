# -*- coding: utf-8 -*-
"""b869, (R479)(6): set by scratch mk_gate844.py: its count 20 and its labels, the twenty of this act.

b869, (R479)(6): set by scratch mk_gate843.py: its count 17 and its labels, the twenty of this act.

b869, (R479)(6): set by scratch mk_gate842.py after the carry: its count 20 and its labels, the twenty of this act; the first paper of
part 2 A Place to Stand, its label "Place", as at b840.

b869, (R479)(2)(ff): set by scratch mk_gate840.py after the carry: its count 7 and its labels, the seven of this act. b869, (R479)(2)(fc): set by scratch mk_gate839.py after the carry: the carry's label "(R479)(2)(ew)" read as (2)(fc); its count 17
stands, the twenty of this act. tools/b869_refcompare.py -- b869, (R479)(2)(cx), the gate reads of the papers acts before this one, the reference tool run as b782's (7)
ran it: b869, (R479)(2)(ew): carried from tools/b836_refcompare.py by tools/standing/carry.py (data/b869_carry_refcompare.txt; b836 ->
b869, R446 -> R479), then by scratch mk_gate837.py its count 17 and its labels (THE TWENTY PAPERS), each edition held to its
edition_sha where the editions bank gives one (the criterion paper, (4)(e)); the first paper of part 2 A Place to Stand, its label
"Place", as at b836. b836's paragraph, as carried (its b836 read as b869): b869, (R479)(2)(et): carried from tools/b835_refcompare.py by tools/standing/carry.py (data/b869_carry_refcompare.txt; b835 ->
b869, R445 -> R479), then by scratch mk_gate836.py its count 20 and its labels (THE TWENTY PAPERS); the first paper of part 2 A Place to
Stand, its label "Place". b835's paragraph, as carried (its b835 read as b869): b869, (R479)(2)(eq): carried from tools/b834_refcompare.py by tools/standing/carry.py (data/b869_carry_refcompare.txt; b834 ->
b869, R444 -> R479), then by scratch mk_gate835.py its count 6 and its labels (THE SIX PAPERS); the first paper of part 2 the criterion
paper, as at b834. b834's paragraph, as carried (its b834 read as b869): b869, (R479)(2)(en): carried from tools/b833_refcompare.py by tools/standing/carry.py (data/b869_carry_refcompare.txt; b833 ->
b869, R443 -> R479), then by scratch mk_gate834.py its count 7, its labels (THE SEVEN PAPERS) and the first paper's label (Weil, the
criterion paper first in part 2). b833's paragraph, as carried: b833, (R443)(2)(ek): carried from tools/b828_refcompare.py by tools/standing/carry.py (data/b869_carry_refcompare.txt; b828 ->
b869, R438 -> R479), then by scratch mk_gate833.py its count 3 and its labels (THE THREE PAPERS), the label (2)(ek). b828's set its count
2; b827's paragraph, as carried: b869, (R479)(2)(ds): carried from tools/b826_refcompare.py by tools/standing/carry.py (data/b869_carry_refcompare.txt; b826 ->
b869, R436 -> R479), then by scratch mk_gate827.py the label (2)(ds); its count 3 and its labels as b826 set them. b826's paragraph, as
carried: b869, (R479)(2)(dp): carried from tools/b823_refcompare.py by tools/standing/carry.py (data/b869_carry_refcompare.txt), then by
scratch mk_gate826.py its count 3, its labels (THE THREE PAPERS) and the first paper's label (Structure) set. b823's paragraph, as carried:
b869, (R479)(2)(dg): carried from tools/b822_refcompare.py by tools/standing/fold.py carry (data/b869_carry_refcompare.txt), then by
scratch mk_gate823.py its count 5, its labels (THE FIVE PAPERS) and the first paper's label (Balance) set. b822's paragraph, as carried:
b869, (R479)(2)(dd): carried from tools/b822_refcompare.py by tools/standing/fold.py carry (data/b869_carry_refcompare.txt), then by
the Edit tool its count 8, its labels (THE EIGHT PAPERS) and the first paper's label (Invariance) set. b822's paragraph, as carried:
b869, (R479)(2)(da): carried from tools/b822_refcompare.py by tools/standing/fold.py carry (data/b869_carry_refcompare.txt), then by the
Edit tool its count 10, its labels and the first paper's label (Simplicity) set; b822's words follow as carried: tools/b817_refcompare.py carried
under this act's name by scratch carry820.py and set by the Edit tool for the editions written
of (R479)(4), each EQUAL, The Control at Discriminant -23 among them (no --accepted route used at this act) -- tools/refcompare.py's
comparison, as kept, reading the blocks [MAP] of (R387), (R388) and (R390); each reference line no map holds set beside the source banks and
BIBLIOGRAPHY.md for the seat's hand read; the author's words [W10] and [W11] marked where they apply. The titles read from each edition's own
head (tools/b775_safe_papermap.py title_of); the editions in part 2's order, the bank's. b812's reading, carried: where the References open with a
list, the comparison reads the list alone (data/b803_misses.txt (7)); the tool is not changed for it, and the seat reads A Place to Stand's
rows beside b796's.

  dry     read and compare, print; nothing written
  write   the same, then bank data/b869_refcompare.txt (mode x)

WHY A WRAPPER, BESIDE, [W10] AND [W11]: as tools/b794_refcompare.py's head says them, unchanged.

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
import b869_worklist as K      # noqa: E402
import b869_keys as KT         # noqa: E402
import b775_safe_papermap as PM   # noqa: E402
import hostmask as HM          # noqa: E402

ACT, NL = 'b869', '\n'
BANK = os.path.join(D, 'b869_refcompare.txt')
# ### b817 mend, THE AUTHOR'S WORD [W9] (15:55:20Z): with --accepted, The Control at Discriminant -23 v1.11 alone
# ### (data/b869_editions_accepted.json), banked apart, for its gate; the comparison as kept
ACC = '--accepted' in sys.argv
if ACC:
    BANK = os.path.join(D, 'b869_refcompare_accepted.txt')
NED = 1   # ### b869, (R479)(6), (2)(io): the one edition written, The Control at Discriminant -23 v1.32 (scratch set869.py)
MAPS = (('b777', '(R387)'), ('b778', '(R388)'), ('b780', '(R390)'))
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

    # ### b869, (R479)(2)(da): the ten editions written by keys, in part 2's order (the editions bank's papers whose verdict is EQUAL, the
    # ### control paper the tenth)
    eds = [e for e in json.load(open(os.path.join(D, 'b869_editions.json'), encoding='utf-8'))['papers'] if e.get('verdict') == 'EQUAL']
    if ACC:
        eds = [e for e in json.load(open(os.path.join(D, 'b869_editions_accepted.json'), encoding='utf-8'))['papers']
               if e.get('verdict') == 'ACCEPTED BY THE AUTHOR`S WORD [W9]' and e.get('read_back')]
    case(len(eds) == NED and len(set(e['edition'] for e in eds)) == NED,
         'the control paper`s edition v1.11, accepted by the author`s word [W9]' if ACC else
         'the one edition written by part 2, EQUAL to part 2`s digest')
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
    for e in eds:
        t = at_head(e['edition'])
        title = (PM.title_of(t) or RW.stem(e['edition'])) if t is not None else RW.stem(e['edition'])
        case(t is not None and sha(t).startswith((e.get('edition_sha') or e['comp_sha'])[:16]), '%s at the papers` HEAD at its bank`s digest (after (5) and (6))' % e['edition'])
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
    case(len(papers) == NED, '%s compared' % ('one paper' if ACC else 'the one paper'))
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
        # ### b817 mend (defect (d)), carried: the label is the first paper's own. b869, (R479)(2)(da): the first paper of part 2 is Simplicity of
        # ### Riemann Zeros (data/b869_editions.json, its first row), its title holding the word "Simplicity" (b822's line read "Pair")
        # ### b869, (R479)(2)(dd): the first paper of part 2 is Invariance Barriers in Analytic Number Theory (data/b869_editions.json, its
        # ### first row), its title holding the word "Invariance" (b822's line read "Simplicity")
        lab = 'Control'   # ### b869 component 3 ((R479)(2)(io)): the one paper of part 2 is The Control at Discriminant -23, its title holding the word "Control"; the dry of 01:53:46Z read this control NOT AS WANTED on b867's carried "Weil" (the criterion paper) and wrote nothing. As carried, b867's: the first paper of part 2 is the criterion paper (data/b869_editions.json, its first row), its title holding the word "Weil"; the first write (19:03:41Z) read this control NOT AS WANTED on the carried "Place" and wrote nothing. As carried: the first paper of part 2 is A Place to Stand (data/b869_editions.json, its first row; b835's line read "Weil"; b869 the same first paper)
        case(not pairs(dict(label='PATHS'), t0n, e0['edition']) and pairs(dict(label=lab), t0n, e0['edition']),
             'PLANTED: the label PATHS does not pair with the first paper (%s), the label %s does' % (t0n, lab))
    case(RW.find_rows('- A. Watkins, *A t*, 2004. Read whole.', ['Watkins'], [('b0', 'SRC-1', 'Watkins, A t (2004)')]) == [('b0', 'SRC-1', 'BY ITS AUTHORS AND YEAR')],
         'PLANTED: find_rows reads a row by its authors and year')
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    phead = subprocess.run(['git', '-C', K.PP, 'rev-parse', '--short=8', 'HEAD'], capture_output=True).stdout.decode().strip()
    out = ['%s -- (R479)(2)(cx), AS b782`S (7) RAN IT: EACH REFERENCE LINE OF THE ONE PAPER SET BESIDE THE MAPS OF (R387), (R388) AND (R390) BY '
           'tools/refcompare.py`s COMPARISON, AS KEPT, through tools/b869_refcompare.py %s (%s); the papers` HEAD %s' % (ACT, mode, stamp, phead), '',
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
    verdict = ('### ### **REFCOMPARE FOR b869: PAPERS %d ; ROWS %d ; AGREES %d ; DIFFERS %d ; NOT IN THE MAP %d (SAYING READ %d, NO SOURCE ROW FOUND %d, '
               'FOR THE HAND READ) ; BODY WORKS WITH NO REFERENCE LINE %d ; [W10] LINES THE BODY DOES NOT NAME %d, NOT ITEMS ; [W11] LINES %d ; %s ; '
               'CONTROLS %d OF %d AS WANTED ; %s.**' % (len(papers), tot['rows'], tot['agrees'], tot['differs'], tot['notmap'], tot['read_notmap'],
                                                     tot['rowless'], tot['works_none'], tot['unnamed'], tot['hist'], ' ; '.join(per), good, len(ctl),
                                                     'WRITTEN' if mode == 'write' else 'DRY'))
    out += ['', verdict]
    text = NL.join(out)
    if ACC:
        text = text.replace('EACH REFERENCE LINE OF THE NINETEEN PAPERS', 'EACH REFERENCE LINE OF THE CONTROL PAPER`S EDITION v1.11, ACCEPTED BY THE AUTHOR`S WORD [W9],')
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
    print('written data/%s (%d bytes, sha256 %s) ; identifiers read %d, in the bank 0 ; host forms 0' % (
        os.path.basename(BANK), len((text + NL).encode('utf-8')), sha(text + NL)[:16], len(I)))
    return 0


def main(argv):
    if argv[:1] in (['dry'], ['write']):
        return run(argv[0])
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
