# -*- coding: utf-8 -*-
"""tools/b778_ledgers.py -- b778, (R388)(4)(f): THE LEDGERS' LINES FOR THE THREE EDITIONS.

  dry     compose every line in memory from the papers' HEAD, run the controls, print; nothing written ('--lines' prints the added text)
  write   the same, then append to the papers' working files REGISTRY.md, OPEN_TRAILS.md and ERRATA.md (each the HEAD text with lines
          appended, its old bytes a prefix of its new), read each back, and bank data/b778_ledgers.txt and .json (mode x)

WHAT IS COMPOSED ((R388)(4)(f), for each edition written):
  REGISTRY     a block per edition in the form b777's lines tool wrote (tools/b777_ledgers.py reg_block; its three blocks at the papers'
               55fb0177), its table row read from the row as it stands and from the edition's own head, naming the new file as the copy of
               record, and a line beneath naming its keys by count
  OPEN_TRAILS  the fact items of part 3's block [O] (data/b778_texts.txt :24-:31) that name the paper, each at its line of OPEN_TRAILS
               at the papers' 55fb0177, closed by one line in the block's words, after a dated head; each item's line read at HEAD as a
               fact item naming the paper's source edition, each key the block names read APPLIED in the editions bank. The four orders
               [O] carries (:32) are carried one line each in this bank and in the closing, none in OPEN_TRAILS, as b777's closing carries
               its own (data/b777_closing.txt :299-:303); the roster of orders unchanged by the added lines, each status and deciding line
  ERRATA       one line for each edition: the paper has no deposited edition, so no key changes what a deposited edition said

The lines are dated 2026-12-04, the ruling's date and the editions' (part 2's version keys). No git write; nothing fetched; no paper's
file edited; no line of a ledger above its end changed. Committed before its run.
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
import b778_worklist as K          # noqa: E402
import b778_keys as KT             # noqa: E402
import orders as O                 # noqa: E402
import rowid as RI                 # noqa: E402
import hostmask as HM              # noqa: E402

NL = '\n'
ACT, DATE = 'b778', '2026-12-04'
EDS_COMMIT = '0f75ac7c'
PARTS = (('data/b778_keys.txt', 'a1526498c74232a8'), ('data/b778_texts.txt', '5349327a96eb8f19'))
LEDGERS = ('REGISTRY.md', 'OPEN_TRAILS.md', 'ERRATA.md')
BANK_TXT, BANK_JSON = os.path.join(D, 'b778_ledgers.txt'), os.path.join(D, 'b778_ledgers.json')
PATH_RX = re.compile(r'`((?:day1|phase1\.5|phase2)/[^`]+\.md)`')

# ### the three papers in (4)'s order (part 2's): (code, source, edition, REGISTRY ID, title as (R388) names it, part 2's key prefix)
THREE = (('PATHS', 'phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_2.md', 'phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_3.md', '1.5a-5',
          'Paths to the Critical Line', 'P13'),
         ('RES', 'phase1.5/proofs/THE_RESIDUE_OF_RH_v2_2.md', 'phase1.5/proofs/THE_RESIDUE_OF_RH_v2_3.md', '1.5a-8',
          'The Residue of the Riemann Hypothesis', 'R23'),
         ('SURR', 'phase1.5/proofs/THE_UNCONDITIONAL_SURROUND_v1_2.md', 'phase1.5/proofs/THE_UNCONDITIONAL_SURROUND_v1_3.md', '1.5a-6',
          'The Unconditional Surround of ξ', 'S13'))
CODES = [e[0] for e in THREE]
ED = {e[0]: dict(src=e[1], new=e[2], rid=e[3], title=e[4], pre=e[5]) for e in THREE}
O_LINES = (24, 31)          # ### part 3's block [O], its eight fact items (data/b778_texts.txt :24-:31)
O_CARRIED_LINE = 32         # ### its line of the four orders carried
O_ITEM = re.compile(r'^  :(\d+) (.*)$')
KEYS_RX = re.compile(r'\bkeys? ([PRS]\d\d-\d\d)(?: (to|and) ([PRS]\d\d-\d\d))?')
CARRIED = ('W-ORD-SIGN-SECTORS', 'W-ORD-MIDDLE-CUT-PAPER-ROWS', 'W-ORD-ANNEX-D-SINGLE-ZERO', 'W-ORD-NOVEMBER-RIDERS')
# ### b777's closing on each carried order (data/b777_closing.txt), read through the mask
CARRIED_AT = {'W-ORD-SIGN-SECTORS': ':301, :618', 'W-ORD-MIDDLE-CUT-PAPER-ROWS': ':618', 'W-ORD-ANNEX-D-SINGLE-ZERO': ':618',
              'W-ORD-NOVEMBER-RIDERS': ':298, :618'}
DEP_ID = re.compile(r'\b(?:1\.5a-5|1\.5a-6|1\.5a-8)\b')
DEP_WORD = re.compile(r'(?i)zenodo|10\.5281|\bDOI\b')
QUOTED = re.compile(r'“[^”]*”|"[^"]*"')
POSSESSIVE = re.compile(r'[a-z0-9]`s\b|[a-z]s` [a-z]')


def die(msg):
    sys.exit('### ' + msg + ' -- NOTHING WRITTEN')


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a):
    r = subprocess.run(['git', '-C', K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def at_head(path, rev='HEAD'):
    rc, out = git('show', '%s:%s' % (rev, path))
    return out.decode('utf-8') if rc == 0 else None


def rel(path):
    return open(os.path.join(RELAY, path), encoding='utf-8').read()


def cells(line):
    c = [x.strip() for x in line.split('|')]
    return c[1:-1] if len(c) >= 3 else []


def version_of(path):
    m = KT.PATH_VER.search(path)
    return 'v%s.%s' % (m.group(1), m.group(2))


def version_line(text, version):
    rx = re.compile(r'(?<![\w.])%s(?![\w]|\.\d)' % re.escape(version))
    for i, l in enumerate(text.split(NL), 1):
        if rx.search(l):
            return i
    return None


def title_of(text):
    for l in text.split(NL):
        if l.startswith('# '):
            return l[2:].strip()
    return None


def update_rows(reg):
    """{edition: (REGISTRY line of the row, ID)} from the row-update tables, the latest block winning (b777's reader)"""
    out = {}
    for l in reg.split(NL):
        c = cells(l)
        if len(c) == 7 and c[0].startswith('`REGISTRY.md:'):
            m = PATH_RX.search(c[4])
            if m:
                out[m.group(1)] = (int(c[0].strip('`').split(':')[1]), c[1])
    return out


def reg_block(n, code, row_ln, rid, row_cells, text, ekeys):
    e = ED[code]
    ver = version_of(e['new'])
    tag = '<!-- b778 (R388)(4)(f) ROW UPDATE, %s, EDITION [%d] -->' % (DATE, n)
    L = [tag, '', '## Row update — %s (%s; b778, under the author\'s ruling `(R388)`(4)(f): the edition written beside its file, the copy of '
         'record; fold into its table at next hand edit)' % (DATE, rid), '',
         'Appended; **no row above is edited.** The edition is a new file beside its source; neither the source nor the file the row\'s File '
         'cell names is edited; the new cells are read from the edition\'s own head. **The copy of record from this block:** `%s` (%s). Bank: '
         'relay `data/b778_editions.json`.' % (e['new'], ver), '',
         '| row | ID | File and Version cells as they stand | the source the edition is written from | the edition: version and file '
         '| the edition\'s title | the edition\'s version line |', '|:--|:--|:--|:--|:--|:--|:--|',
         '| `REGISTRY.md:%d` | %s | %s, %s | `%s` | %s (`%s`) | %s | `%s:%d` |' % (
             row_ln, rid, row_cells[2], row_cells[3], e['src'], ver, e['new'], title_of(text).replace('|', '\\|'), e['new'], version_line(text, ver)),
         '', ekeys, '', tag, '', '*Appended by b778. No row above is edited. Nothing deposits.*']
    return NL.join(L)


def expand(a, how, b):
    if not how:
        return [a]
    if how == 'and':
        return [a, b]
    pa, na = a[:4], int(a[4:])
    pb, nb = b[:4], int(b[4:])
    return ['%s%02d' % (pa, k) for k in range(na, nb + 1)] if pa == pb and nb >= na else [a, b]


def errata_line(c):
    e = ED[c]
    return ('**Dated line (%s, b778, `(R388)`(4)(f)) — %s %s CHANGES NO DEPOSITED EDITION.** %s %s (`%s`, the papers\' %s) is written by '
            'part 2\'s keys of `(R388)`; the paper has no deposited edition (REGISTRY row %s, read with its row updates, names no deposit), so '
            'no key changes what a deposited edition said, and no entry is filed.' % (
                DATE, e['title'].upper().replace('Ξ', 'ξ'), version_of(e['new']), e['title'], version_of(e['new']), e['new'], EDS_COMMIT, e['rid']))


def run(mode):
    W, ctl = [], []

    def case(ok, words):
        ctl.append((bool(ok), words))

    for p, want in PARTS:
        case(sha(open(os.path.join(RELAY, p), 'rb').read()).startswith(want), 'the part %s at sha256 opening %s' % (p, want))
    eds_bank = json.loads(rel('data/b778_editions.json'))
    rc, _o = git('merge-base', '--is-ancestor', EDS_COMMIT, 'HEAD')
    case(rc == 0, 'the editions` commit %s an ancestor of the papers` HEAD' % EDS_COMMIT)
    texts, applied = {}, {}
    for i, c in enumerate(CODES):
        t = at_head(ED[c]['new'])
        pb = eds_bank['papers'][i]
        texts[c] = t
        applied.update({r['id']: c for r in pb['rows'] if r.get('verdict') == 'APPLIED'})
        case(t is not None and pb['edition'] == ED[c]['new'] and pb['source'] == ED[c]['src'] and sha(t).startswith(pb['comp_sha'][:16])
             and pb['verdict'] == 'EQUAL', '%s at HEAD, its sha256 the editions bank`s composition, EQUAL to part 2`s' % ED[c]['new'])
    head = {f: at_head(f) for f in LEDGERS}
    for f in LEDGERS:
        if head[f] is None or not head[f].endswith(NL):
            die('%s NOT READ AT HEAD, OR NOT ENDING WITH A NEWLINE' % f)

    # ### REGISTRY
    reg = head['REGISTRY.md']
    rows = update_rows(reg)
    RL = reg.split(NL)
    blocks = []
    for n, c in enumerate(CODES, 1):
        if ED[c]['src'] not in rows:
            die('NO ROW UPDATE NAMES %s' % ED[c]['src'])
        ln, rid = rows[ED[c]['src']]
        rc_ = cells(RL[ln - 1])
        if not rc_ or rc_[0] != rid or ED[c]['rid'] != rid:
            die('REGISTRY :%d IS NOT ROW %s' % (ln, ED[c]['rid']))
        ED[c]['rid_read'], ED[c]['row_ln'] = rid, ln
        pb = eds_bank['papers'][n - 1]
        na = sum(1 for r in pb['rows'] if r.get('verdict') == 'APPLIED')
        ek = ('**Keys of part 2 applied:** %d of %d; the edition at part 2\'s sha256, opening %s (relay `data/b778_keys.txt`, '
              '`data/b778_editions.txt`).' % (na, pb['keys'], pb['comp_sha'][:16]))
        blocks.append(reg_block(n, c, ln, rid, rc_, texts[c], ek))
    reg_new = reg + NL + (NL + NL).join(blocks) + NL
    ur = update_rows(reg_new)
    case(all(ur.get(ED[c]['new']) == (ED[c]['row_ln'], ED[c]['rid']) for c in CODES),
         'the row-update reader on the composed REGISTRY names each edition at its row (%s)' % ', '.join(
             '%s :%s' % (ED[c]['rid'], (ur.get(ED[c]['new']) or ('ABSENT',))[0]) for c in CODES))
    plant = reg + NL + (NL + NL).join(blocks[1:]) + NL
    case(ED['PATHS']['new'] not in update_rows(plant), 'PLANTED: the composed REGISTRY without Paths` block: the reader names no Paths v1.3')
    case(all(version_line(texts[c], version_of(ED[c]['new'])) and title_of(texts[c]) for c in CODES),
         'each edition`s title and version line read from its own head')

    # ### OPEN_TRAILS: the fact items of [O], closed in the block's words
    OT = head['OPEN_TRAILS.md'].split(NL)
    P3 = rel('data/b778_texts.txt').replace('\r', '').split(NL)
    items = []
    for pl in range(O_LINES[0], O_LINES[1] + 1):
        m = O_ITEM.match(P3[pl - 1])
        if not m:
            die('part 3 :%d IS NOT A FACT ITEM OF [O]' % pl)
        otl, words = int(m.group(1)), m.group(2)
        line = OT[otl - 1] if 0 < otl <= len(OT) else ''
        papers = [c for c in CODES if ED[c]['src'] in line]
        ks = [k for mm in KEYS_RX.finditer(words) for k in expand(mm.group(1), mm.group(2), mm.group(3))]
        items.append(dict(part3=pl, ot=otl, words=words, papers=papers, keys=ks, is_fact=line.startswith('A FACT ITEM FOR '),
                          keys_ok=all(applied.get(k) is not None for k in ks), keys_papers=sorted(set(applied.get(k) for k in ks if applied.get(k)))))
    case(len(items) == 8 and [x['ot'] for x in items] == list(range(20457, 20472, 2)),
         'part 3`s [O]: eight fact items at OPEN_TRAILS :20457 to :20471, odd lines (%s)' % ', '.join(':%d' % x['ot'] for x in items))
    case(all(x['is_fact'] and x['papers'] for x in items), 'each item`s line at HEAD a fact item naming one of the three sources: %s' % ', '.join(
        ':%d %s' % (x['ot'], '+'.join(x['papers']) or 'NONE') for x in items))
    case(all(x['keys_ok'] for x in items), 'each key [O] names APPLIED in the editions bank (%d keys over %d items%s)' % (
        sum(len(x['keys']) for x in items), sum(1 for x in items if x['keys']),
        '' if all(x['keys_ok'] for x in items) else ' ; NOT APPLIED ' + str([k for x in items for k in x['keys'] if k not in applied])))
    case(all(set(x['keys_papers']) <= set(x['papers']) for x in items), 'each key [O] names belongs to a paper its item names (%s)' % ', '.join(
        ':%d %s' % (x['ot'], '+'.join(x['keys_papers']) or '-') for x in items))
    case(sum(1 for x in items if not x['keys']) == 1 and not items[4]['keys'] and 'with no key' in items[4]['words'],
         'one item served with no key, :20465, in its words')
    case(sum(len(x['keys']) for x in items) == 3 + 1 + 5 + 2 + 2 + 2 + 2, 'the keys [O] names counted: %d (3, 1, 5, 2, 0, 2, 2, 2)' % sum(
        len(x['keys']) for x in items))
    n_ot = len(OT) - 1
    ot_head = ('**Dated head, %s, b778, `(R388)`(4)(f), with the three editions of (4) (the papers\' %s): its lines for OPEN_TRAILS**, appended '
               'at the end of the file (its last line :%d), so that no line before them moves: each fact item of part 3\'s block [O] closed by '
               'one line in the block\'s words, each where its edition is written (relay `data/b778_ledgers.txt`). The orders the block carries '
               'are carried in that bank and in the closing.' % (DATE, EDS_COMMIT, n_ot))

    def files(cs):
        f = ['`%s`' % ED[c]['new'] for c in cs]
        return f[0] if len(f) == 1 else ', '.join(f[:-1]) + ' and ' + f[-1]

    def oline(x):
        cs = x['papers']   # ### every paper the item names: :20471 names the Residue and Paths, served in Paths by keys and standing in the Residue's own wording
        kw = ('each key it names applied once (relay `data/b778_editions.txt`)' if x['keys'] else 'no key named')
        return ('THE FACT ITEM AT OPEN_TRAILS :%d CLOSED at b778 under `(R388)`(4)(f), in the words of part 3\'s block [O] (relay '
                '`data/b778_texts.txt` :%d): %s The %s: %s (%s, the papers\' %s); %s.' % (
                    x['ot'], x['part3'], x['words'], 'edition' if len(cs) == 1 else 'editions', files(cs),
                    ', '.join(version_of(ED[c]['new']) for c in cs), EDS_COMMIT, kw))
    ol = [oline(x) for x in items]
    ot_lines = [ot_head] + ol
    added_ot = (NL + NL).join(ot_lines)
    ot_new = head['OPEN_TRAILS.md'] + NL + added_ot + NL
    case(not O.NAME.findall(added_ot), 'no order named in the added OPEN_TRAILS lines (%s)' % (sorted(set(O.NAME.findall(added_ot))) or 'none'))
    r0 = dict(O.read(OT))
    r1 = dict(O.read(ot_new.split(NL)))
    s0 = {n: (o['status'], o['decided_at'], o['entry']) for n, o in r0.items()}
    s1 = {n: (o['status'], o['decided_at'], o['entry']) for n, o in r1.items()}
    op1 = sum(1 for v in s1.values() if v[0] == 'OPEN')
    case(s0 == s1, 'THE ROSTER: %d orders, %d open at HEAD and on the composed file, each status and deciding line unchanged' % (len(s1), op1))
    pl2 = ot_new + NL + 'A planted line naming `W-ORD-B778-PLANTED-NAME`.' + NL
    case(len(dict(O.read(pl2.split(NL)))) == len(s1) + 1, 'PLANTED: a new order name in an added line raises the roster by one')
    car = [(n, r0.get(n)) for n in CARRIED]
    case(all(o is not None and o['status'] == 'OPEN' for _n, o in car), 'the four orders [O] carries (part 3 :%d), each OPEN in the roster: %s' % (
        O_CARRIED_LINE, ', '.join('%s :%s' % (n, o['entry'] if o else 'ABSENT') for n, o in car)))
    case(all(n in P3[O_CARRIED_LINE - 1] for n in CARRIED), 'the four carried orders each named on part 3 :%d' % O_CARRIED_LINE)
    clos = rel('data/b777_closing.txt').split(NL)
    case(all(n in clos[int(a.strip(':')) - 1] for n in CARRIED for a in CARRIED_AT[n].split(', ')),
         'b777`s closing names each carried order at the lines read (%s)' % '; '.join('%s %s' % (n, CARRIED_AT[n]) for n in CARRIED))
    others = [i for i, l in enumerate(OT, 1) if l.startswith('A FACT ITEM FOR ') and any(ED[c]['src'] in l for c in CODES)
              and i not in [x['ot'] for x in items]]

    # ### ERRATA: one line for each edition
    els = [errata_line(c) for c in CODES]
    er_new = head['ERRATA.md'] + NL + (NL + NL).join(els) + NL   # ### each line its own paragraph (the dry of 16:59:49Z joined them, one paragraph in the rendering)
    case(all(NL not in el and not re.search(r'(?m)^##+ ', el) for el in els) and len(els) == 3,
         'the ERRATA additions one line for each edition, no heading of an entry')

    def dep_rows(text):
        out1, out2 = [], []
        for i, l in enumerate(text.split(NL), 1):
            if l.startswith('|') and DEP_ID.search(l):
                if DEP_WORD.search(l):
                    out1.append(i)
                if DEP_WORD.search(QUOTED.sub('', l)):
                    out2.append(i)
        return out1, out2
    d1, d2 = dep_rows(reg)
    case(not d2, 'the deposit read: no REGISTRY table row of 1.5a-5, 1.5a-6 or 1.5a-8 names Zenodo, 10.5281 or a DOI outside a quotation '
         '(rows %s) ; any deposit word on such a row: %s (b777 read :1272, 1.5a-6 quoting the Surround`s opening sentence, which names A '
         'Place to Stand`s concept DOI)' % (d2 or 'none', ', '.join(':%d' % x for x in d1) or 'none'))
    case(dep_rows(reg + '| `1.5a-6` | planted | deposited at 10.5281/zenodo.1 |' + NL)[1], 'PLANTED: a row of 1.5a-6 naming a record outside '
         'a quotation is read as a deposit')

    # ### the ledgers: prefix, identifiers, rows, host forms
    new = {'REGISTRY.md': reg_new, 'OPEN_TRAILS.md': ot_new, 'ERRATA.md': er_new}
    I = KT.ids()
    for f in LEDGERS:
        case(new[f].encode('utf-8').startswith(head[f].encode('utf-8')), '%s: its HEAD bytes a prefix of the composed bytes (%d -> %d)' % (
            f, len(head[f].encode('utf-8')), len(new[f].encode('utf-8'))))
        a0, a1 = KT.idvec(head[f], I), KT.idvec(new[f], I)
        case(a0 == a1, '%s: identifiers not risen %s -> %s' % (f, a0, a1))
        add = new[f][len(head[f]):]
        odd = [i for i, l in enumerate(add.split(NL), 1) if l.count('`') % 2]
        case(not odd, '%s: every added line carries its backticks in pairs%s' % (f, (' ; ODD AT ADDED LINES ' + str(odd)) if odd else ''))
        pz = POSSESSIVE.findall(add)
        case(not pz, '%s: no backtick possessive in the added lines%s' % (f, (' ; ' + str(pz[:6])) if pz else ''))
        rf = RI.refusals(head[f], new[f])
        case(not rf, '%s: no ledger row whose ID the file already holds (tools/standing/rowid.py)%s' % (f, (' ; ' + str(rf)) if rf else ''))
        case(HM.count(add) == 0, '%s: host forms in the added lines %d' % (f, HM.count(add)))
    named = set(re.findall(r'`((?:day1|phase1\.5|phase2)/[^`\s]+\.md)`', NL.join(new[f][len(head[f]):] for f in LEDGERS)))
    case(all(at_head(p) is not None for p in named), 'every paper file the added lines name stands at HEAD: %d' % len(named))
    case(I and len(I) >= 4, 'the identifiers read: %d (never printed)' % len(I))

    # ### the record
    good = sum(1 for ok, _w in ctl if ok)
    W += ['b778 -- (R388)(4)(f): THE LEDGERS` LINES FOR THE THREE EDITIONS, by tools/b778_ledgers.py %s (%s); the papers` HEAD %s' % (
        mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), git('rev-parse', '--short=8', 'HEAD')[1].decode().strip()), '',
        '### No line of a paper printed. Each ledger appended at its end, its HEAD bytes a prefix of its new bytes; the lines dated %s, the' % DATE,
        '### ruling`s date and the editions`. The closures are in part 3`s words ([O], data/b778_texts.txt :24-:31), each open to the',
        '### author`s strike.', '',
        '## THE REGISTRY BLOCKS, ONE PER EDITION, EACH NAMING THE EDITION THE COPY OF RECORD']
    for n, c in enumerate(CODES, 1):
        W.append('  [%d] %s: REGISTRY :%d, row %s -> %s (%s)' % (n, ED[c]['title'], ED[c]['row_ln'], ED[c]['rid_read'], ED[c]['new'],
                                                               version_of(ED[c]['new'])))
    W += ['', '## THE FACT ITEMS OF [O], EACH CLOSED BY ONE LINE IN THE BLOCK`S WORDS: OPEN_TRAILS line | part 3 | the papers its line names | '
          'the keys [O] names, each APPLIED']
    for x in items:
        W.append('  :%d  part 3 :%d | %s | %s' % (x['ot'], x['part3'], '+'.join(x['papers']), ', '.join(x['keys']) or 'no key (in its words)'))
    W += ['', '## THE FOUR ORDERS [O] CARRIES, ONE LINE EACH (part 3 :%d), NONE IN OPEN_TRAILS, AS b777`S CLOSING CARRIES ITS OWN' % O_CARRIED_LINE]
    for n, o in car:
        W.append('  %s (its entry :%s) carried by `(R388)`(4)(f), part 3`s block [O] (relay `data/b778_texts.txt` :%d), as b777`s closing carries '
                 'it (relay `data/b777_closing.txt` %s); no key of part 2 cites it, and it stands as the roster reads it, OPEN.' % (
                     n, o['entry'], O_CARRIED_LINE, CARRIED_AT[n]))
    W += ['', '## THE OTHER FACT ITEMS AT OPEN_TRAILS NAMING ONE OF THE THREE SOURCES, NOT IN [O] (%d): EACH STANDS AS ENTERED; THE CLOSING '
          'NAMES THEM' % len(others)]
    for i in others:
        W.append('  :%d %s' % (i, HM.mask(OT[i - 1][:150]).replace('`', "'")))
    W += ['', '## THE ERRATA LINES: one dated line for each edition at the end; no entry filed (none of the three papers has a deposited edition)']
    W += ['', '## THE LINES ADDED: REGISTRY %d BLOCKS ; OPEN_TRAILS %d (the head 1, fact items closed %d) ; ERRATA %d' % (
        len(blocks), len(ot_lines), len(ol), len(els))]
    W += ['', '## THE CONTROLS'] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    verdict = ('### ### **LEDGERS: REGISTRY BLOCKS 3, EACH NAMING ITS EDITION THE COPY OF RECORD ; OPEN_TRAILS LINES %d (THE HEAD 1, FACT ITEMS '
               'OF [O] CLOSED %d) ; ORDERS CARRIED %d, IN THIS BANK ; OTHER FACT ITEMS STANDING %d ; ERRATA %d LINES ; THE ROSTER %d, OPEN %d, '
               'UNCHANGED ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
                   len(ot_lines), len(ol), len(car), len(others), len(els), len(s1), op1, good, len(ctl), 'WRITTEN' if mode == 'write' else 'DRY'))
    W += ['', verdict]
    text = NL.join(W)
    print(text)
    if mode == 'dry' and '--lines' in sys.argv:
        print('\n## THE ADDED TEXT, LEDGER BY LEDGER')
        for f in LEDGERS:
            print('==== %s' % f)
            print(new[f][len(head[f]):])
    if good != len(ctl):
        die('A CONTROL NOT AS WANTED')
    if mode != 'write':
        return 0
    if HM.count(text) or sum(text.lower().count(x.lower()) for x in I):
        die('A HOST FORM OR AN IDENTIFIER IN THE BANK')
    for p in (BANK_TXT, BANK_JSON):
        if os.path.exists(p):
            die('%s STANDS' % os.path.basename(p))
    for f in LEDGERS:
        p = os.path.join(K.PP, f)
        if open(p, 'rb').read() != head[f].encode('utf-8'):
            die('THE WORKING FILE %s IS NOT ITS HEAD BLOB' % f)
    for f in LEDGERS:
        with open(os.path.join(K.PP, f), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(new[f])
    back = {f: open(os.path.join(K.PP, f), 'rb').read() == new[f].encode('utf-8') for f in LEDGERS}
    print('READ BACK: ' + ' ; '.join('%s %s' % (f, 'EQUAL' if back[f] else 'DIFFERS') for f in LEDGERS))
    if not all(back.values()):
        sys.exit('### A LEDGER READ BACK DIFFERS')
    J = dict(act=ACT, at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), pp_head=git('rev-parse', 'HEAD')[1].decode().strip(),
             ledgers={f: dict(old_bytes=len(head[f].encode('utf-8')), new_bytes=len(new[f].encode('utf-8')), sha=sha(new[f])) for f in LEDGERS},
             registry=[dict(code=c, row=ED[c]['row_ln'], id=ED[c]['rid_read'], edition=ED[c]['new']) for c in CODES],
             fact_items=[dict((k, v) for k, v in x.items()) for x in items], carried=[dict(name=n, entry=o['entry']) for n, o in car],
             other_fact_items=others, roster=dict(orders=len(s1), open=op1), errata=len(els),
             controls=[dict(ok=ok, words=w) for ok, w in ctl], verdict=verdict)
    with open(BANK_TXT, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(text + NL)
    with open(BANK_JSON, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(json.dumps(J, ensure_ascii=False, indent=1) + NL)
    print('written REGISTRY.md OPEN_TRAILS.md ERRATA.md in the papers` working copy ; data/b778_ledgers.txt ; data/b778_ledgers.json')
    return 0


def main(argv):
    if argv[:1] == ['dry']:
        return run('dry')
    if argv[:1] == ['write']:
        return run('write')
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
