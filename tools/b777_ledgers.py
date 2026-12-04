# -*- coding: utf-8 -*-
"""tools/b777_ledgers.py -- b777, (R387)(4)(e): THE LEDGERS' LINES FOR THE THREE EDITIONS.

  dry     compose every line in memory from the papers' HEAD, run the controls, print; nothing written
  write   the same, then append to the papers' working files REGISTRY.md, OPEN_TRAILS.md and ERRATA.md (each the HEAD text with lines
          appended, its old bytes a prefix of its new), read each back, and bank data/b777_ledgers.txt and .json (mode x)

WHAT IS COMPOSED ((R387)(4)(e), for each edition written):
  REGISTRY  a block per edition in the form b776's lines tool wrote (tools/b776_ledgers.py reg_block; REGISTRY :1907-:1921 at the papers'
            034df3d4), its table row read from the row as it stands and from the edition's own head, naming the new file as the copy of
            record, and a line beneath naming its keys by count
  OPEN_TRAILS  the orders that name one of the three papers at its next edition, each served or carried with one line, after a dated head;
            found by b776's matchers (version 1: "next edition" with a paper's file stem or title; version 2: the papers' other names on
            the lines version 1 left), their yield printed, each OPEN order on a yielded line read by hand (ORDERS below), and the roster's
            other OPEN orders naming a line of the three papers read and set apart (NOT_NEXT); the fact items and carried items the
            matchers yield are listed in the bank by line, each standing as entered: (4)(e) names the orders
  ERRATA    one line: none of the three papers has a deposited edition, so no key changes what a deposited edition said

The lines are dated 2026-12-03, the ruling's date and the editions' (part 2's version keys), as b776's were dated by its ruling. No git
write; nothing fetched; no paper's file edited; no line of a ledger above its end changed. Committed before its run.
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
import b777_worklist as K          # noqa: E402
import b777_keys as KT             # noqa: E402
import orders as O                 # noqa: E402
import rowid as RI                 # noqa: E402
import hostmask as HM              # noqa: E402

NL = '\n'
ACT, DATE = 'b777', '2026-12-03'
EDS_COMMIT = '981355ef'
PARTS = (('data/b777_keys.txt', '78d64456ca029311'), ('data/b777_texts.txt', 'f4b60423cd1bab91'))
LEDGERS = ('REGISTRY.md', 'OPEN_TRAILS.md', 'ERRATA.md')
BANK_TXT, BANK_JSON = os.path.join(D, 'b777_ledgers.txt'), os.path.join(D, 'b777_ledgers.json')
PATH_RX = re.compile(r'`((?:day1|phase1\.5|phase2)/[^`]+\.md)`')

# ### the three papers in (4)'s order (part 2's): (code, source, edition, REGISTRY ID, title as (R387) names it)
THREE = (('PATHS', 'phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_1.md', 'phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_2.md', '1.5a-5',
          'Paths to the Critical Line'),
         ('RES', 'phase1.5/proofs/THE_RESIDUE_OF_RH_v2_1.md', 'phase1.5/proofs/THE_RESIDUE_OF_RH_v2_2.md', '1.5a-8',
          'The Residue of the Riemann Hypothesis'),
         ('SURR', 'phase1.5/proofs/THE_UNCONDITIONAL_SURROUND_v1_1.md', 'phase1.5/proofs/THE_UNCONDITIONAL_SURROUND_v1_2.md', '1.5a-6',
          'The Unconditional Surround of ξ'))
CODES = [e[0] for e in THREE]
ED = {e[0]: dict(src=e[1], new=e[2], rid=e[3], title=e[4]) for e in THREE}

# ### b776's matchers for the three papers (tools/b776_ledgers.py M1, M2), both run, their yields printed
M1 = [('PATHS', r'PATHS_TO_THE_CRITICAL_LINE|Paths to the Critical Line'), ('RES', r'THE_RESIDUE_OF_RH|Residue of the Riemann Hypothesis|Residue of RH'),
      ('SURR', r'THE_UNCONDITIONAL_SURROUND|Unconditional Surround')]
M2 = [('PATHS', r'\bPaths\b'), ('RES', r'\bthe Residue\b'), ('SURR', r'\bthe Surround\b')]
NE = re.compile(r'(?i)next editions?')

# ### THE HAND READING (scratch nextd777.py and otwin777.py at the papers' 981355ef, read only, masked): each OPEN order on a line the
# ### matchers yield, by its entry and the lines read, with its disposition: (name, entry, papers, kind, lines read, what it orders)
ORDERS = (
    ('W-ORD-SIGN-SECTORS', 18883, ('RES', 'SURR'), 'CARRIED', (18883, 20357),
     "the sentence that the positive assembly facing the prime sum is the pole term plus the archimedean term, read at each named paper's "
     "next edition as a reading on its bench of even test functions and giving way there to the order's three statements; its trigger also "
     "the next runner build of SIDE-explicit-formula"),
    ('W-ORD-MIDDLE-CUT-PAPER-ROWS', 19743, ('SURR',), 'CARRIED', (19925, 20393),
     "the paper rows of the middle cut, each waiting for the act after the tag that holds its row, row 1 naming The Unconditional Surround "
     "at :61 as that line numbers it"),
    ('W-ORD-STANDING-IN-ONE-PLACE', 19781, ('PATHS', 'RES', 'SURR'), 'GATE', (19781, 20375),
     "each sentence of a current edition outside One Page that states where the Hypothesis stands, classed and re-cut at each paper's next "
     "edition, its condition that an edition is not entered while its own list holds a line stating a standing apart from One Page's"),
    ('W-ORD-ANNEX-D-SINGLE-ZERO', 19919, ('PATHS',), 'CARRIED', (19919, 19921, 20391),
     "a passage of the held document (a double zero on the line excluded exactly where the zero is a simple crossing, with the compiled "
     "statements named at the tag they then hold) enters Annex D of Paths to the Critical Line, its condition that paper's next re-cut act"))
# ### the roster's other OPEN orders on a line naming one of the three papers, read by hand and set apart: none names a next edition
NOT_NEXT = (
    ('W-ORD-SOURCE-BUILD', 'named on :19743 in its entry (aa) on the larger runner`s rate, not at a paper`s edition'),
    ('W-ORD-POWER-SWEEP', 'its line :11219 names THE_RESIDUE_OF_RH.md :247, the tag line, as a place entered'),
    ('W-ORD-DEPRECATIONS', 'its line :11678 names THE_RESIDUE_OF_RH.md :253, the discharge line, as a place entered'),
    ('W-ORD-PREMISE-NONTRIVIALZEROEXISTSINSTRIP', 'its line :20161 names the rows of the Residue`s v2_0 resting on the premise; carried to the '
     'Lean act`s second cut by (R387)(11)'),
    ('W-ORD-PRINT-TARGETS', 'its entry :14446 names cells of Paths and the Surround by line, their profiles not printed'),
    ('W-ORD-PROSE-PINS', 'its entry :14452 names rows of Paths and the Surround by line and commit'),
    ('W-ORD-NOVEMBER-RIDERS', 'its lines :19805 and :19807 name scope notes on Paths and the Surround waiting on the author`s word; part 3`s '
     'block [O] disposes of it under (R387)(9)'),
    ('W-ORD-FINITE-RANGE-PREMISE', 'its entry :20165 names Theorem A of the Residue for a compiled statement'))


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
    """{edition: (REGISTRY line of the row, ID)} from the row-update tables (b776_ledgers.b775_rows' reading), the latest block winning"""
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
    tag = '<!-- b777 (R387)(4)(e) ROW UPDATE, %s, EDITION [%d] -->' % (DATE, n)
    L = [tag, '', '## Row update — %s (%s; b777, under the author\'s ruling `(R387)`(4)(e): the edition written beside its file, the copy of '
         'record; fold into its table at next hand edit)' % (DATE, rid), '',
         'Appended; **no row above is edited.** The edition is a new file beside its source; neither the source nor the file the row\'s File '
         'cell names is edited; the new cells are read from the edition\'s own head. **The copy of record from this block:** `%s` (%s). Bank: '
         'relay `data/b777_editions.json`.' % (e['new'], ver), '',
         '| row | ID | File and Version cells as they stand | the source the edition is written from | the edition: version and file '
         '| the edition\'s title | the edition\'s version line |', '|:--|:--|:--|:--|:--|:--|:--|',
         '| `REGISTRY.md:%d` | %s | %s, %s | `%s` | %s (`%s`) | %s | `%s:%d` |' % (
             row_ln, rid, row_cells[2], row_cells[3], e['src'], ver, e['new'], title_of(text).replace('|', '\\|'), e['new'], version_line(text, ver)),
         '', ekeys, '', tag, '', '*Appended by b777. No row above is edited. Nothing deposits.*']
    return NL.join(L)


def files_of(codes):
    fl = ['`%s`' % ED[c]['new'] for c in codes]
    return fl[0] if len(fl) == 1 else ', '.join(fl[:-1]) + ' and ' + fl[-1]


def titles_of(codes):
    t = [ED[c]['title'] for c in codes]
    return t[0] if len(t) == 1 else ', '.join(t[:-1]) + ' and ' + t[-1]


def order_line(o):
    name, entry, papers, kind, lines, what = o
    many = len(papers) > 1
    where = ', '.join(':%d' % x for x in lines)
    head = ('THE ORDER `%s` (its entry :%d) AT THE EDITIONS OF b777, under `(R387)`(4)(e): %s (OPEN_TRAILS %s). It names %s at %s next '
            'edition; ' % (name, entry, what, where, titles_of(papers), 'each paper\'s' if many else 'its'))
    eds = '%s (%s, the papers\' %s)' % ('the editions this act writes' if many else 'the edition this act writes', files_of(papers), EDS_COMMIT)
    if kind == 'GATE':
        return head + ('no key of part 2 cites it; the gate of `(R387)`(6)(d) reads it at each of %s, the edition\'s list printed in that '
                       'paper\'s gate bank, and an edition is not entered while its list holds a line stating a standing apart from One '
                       'Page\'s. The order stands for every paper outside this act.' % eds)
    if name == 'W-ORD-SIGN-SECTORS':
        return head + ('no key of part 2 cites it, and %s do not take it, part 2 fixing each edition\'s text. The order stands as the roster '
                       'reads it, its trigger unchanged; part 3\'s block [O] carries it with its reason under `(R387)`(9), and it is carried '
                       'to each paper\'s edition after this one.' % eds)
    if name == 'W-ORD-ANNEX-D-SINGLE-ZERO':
        return head + ('the place it names is Annex D of `%s` (%s, its heading at :%d), the file the row\'s File cell names; the editions from '
                       'v1.0 carry no annex, and %s, written by part 2\'s keys alone, holds no Annex D, so the order is not served by it. The '
                       'order stands as the roster reads it and is carried to the paper\'s edition after this one; where its passage enters an '
                       'edition with no annex, the closing of b777 names for the navigator.' % (ANNEX_FILE, ANNEX_VER, ANNEX_LN, eds))
    return head + ('no key of part 2 cites it, and %s does not take it. The order stands as the roster reads it, its trigger unchanged, and is '
                   'carried to the paper\'s edition after this one.' % eds)


def errata_line():
    return ('**Dated line (%s, b777, `(R387)`(4)(e)) — THE THREE EDITIONS OF THE READS CHANGE NO DEPOSITED EDITION.** Paths to the Critical '
            'Line v1.2, The Residue of the Riemann Hypothesis v2.2 and The Unconditional Surround of ξ v1.2 (%s, the papers\' %s) are written by '
            'part 2\'s keys of `(R387)`; none of the three papers has a deposited edition (REGISTRY rows 1.5a-5, 1.5a-8 and 1.5a-6, read with '
            'their row updates, name no deposit), so no key changes what a deposited edition said, and no entry is filed.' % (
                DATE, files_of(CODES), EDS_COMMIT))


# ### the place W-ORD-ANNEX-D-SINGLE-ZERO names (OPEN_TRAILS :19919): Annex D of the file with no version in its name, v0.7; the editions
# ### from v1.0 carry no annex (scratch annexd777b.py and annexd777c.py, read only, masked; data/b777_defects.txt (i))
ANNEX_FILE, ANNEX_VER, ANNEX_LN = 'phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE.md', 'v0.7', 464
ANX = re.compile(r'(?im)^#{1,6}\s.*\b(?:annex|appendix)\b')
DEP_ID = re.compile(r'\b(?:1\.5a-5|1\.5a-6|1\.5a-8)\b')
DEP_WORD = re.compile(r'(?i)zenodo|10\.5281|\bDOI\b')
QUOTED = re.compile(r'“[^”]*”|"[^"]*"')
APOS = (re.compile(r'(?<=[a-z0-9])`(?=s\b)'), re.compile(r'(?<=s)`(?= [a-z])'))
POSSESSIVE = re.compile(r'[a-z0-9]`s\b|[a-z]s` [a-z]')


def matched(OT, ER):
    h1, h2, he = {}, {}, {}
    for i, l in enumerate(OT, 1):
        if NE.search(l):
            w = [k for k, rx in M1 if re.search('(?i)' + rx, l)]
            if w:
                h1[i] = w
    for i, l in enumerate(OT, 1):
        if i not in h1 and NE.search(l):
            w = [k for k, rx in M2 if re.search(rx, l)]
            if w:
                h2[i] = w
    for i, l in enumerate(ER, 1):
        if NE.search(l):
            w = sorted(set(k for k, rx in M1 + M2 if re.search('(?i)' + rx, l)))
            if w:
                he[i] = w
    return h1, h2, he


def run(mode):
    W, ctl = [], []

    def case(ok, words):
        ctl.append((bool(ok), words))

    for p, want in PARTS:
        case(sha(open(os.path.join(RELAY, p), 'rb').read()).startswith(want), 'the part %s at sha256 opening %s' % (p, want))
    eds_bank = json.loads(rel('data/b777_editions.json'))
    rc, _o = git('merge-base', '--is-ancestor', EDS_COMMIT, 'HEAD')
    case(rc == 0, 'the editions` commit %s an ancestor of the papers` HEAD' % EDS_COMMIT)
    texts = {}
    for i, c in enumerate(CODES):
        t = at_head(ED[c]['new'])
        pb = eds_bank['papers'][i]
        texts[c] = t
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
        applied = sum(1 for r in pb['rows'] if r.get('verdict') == 'APPLIED')
        ek = ('**Keys of part 2 applied:** %d of %d; the edition at part 2\'s sha256, opening %s (relay `data/b777_keys.txt`, '
              '`data/b777_editions.txt`).' % (applied, pb['keys'], pb['comp_sha'][:16]))
        blocks.append(reg_block(n, c, ln, rid, rc_, texts[c], ek))
    reg_new = reg + NL + (NL + NL).join(blocks) + NL
    ur = update_rows(reg_new)
    case(all(ur.get(ED[c]['new']) == (ED[c]['row_ln'], ED[c]['rid']) for c in CODES),
         'the row-update reader on the composed REGISTRY names each edition at its row (%s)' % ', '.join(
             '%s :%s' % (ED[c]['rid'], (ur.get(ED[c]['new']) or ('ABSENT',))[0]) for c in CODES))
    plant = reg + NL + (NL + NL).join(blocks[1:]) + NL
    case(ED['PATHS']['new'] not in update_rows(plant), 'PLANTED: the composed REGISTRY without Paths` block: the reader names no Paths v1.2')
    case(all(version_line(texts[c], version_of(ED[c]['new'])) and title_of(texts[c]) for c in CODES),
         'each edition`s title and version line read from its own head')

    # ### OPEN_TRAILS: the orders
    OT, ER = head['OPEN_TRAILS.md'].split(NL), head['ERRATA.md'].split(NL)
    h1, h2, he = matched(OT, ER)
    r0 = dict(O.read(OT))
    opn = set(n for n, o in r0.items() if o['status'] == 'OPEN')
    on_lines = {}
    for i in list(h1) + list(h2):
        for n in set(O.NAME.findall(OT[i - 1])):
            on_lines.setdefault(n, []).append(i)
    open_on = set(n for n in on_lines if n in opn)
    want_on = set(o[0] for o in ORDERS) | {'W-ORD-SOURCE-BUILD'}
    case(open_on == want_on, 'THE OPEN ORDERS ON THE MATCHERS` LINES equal to the hand reading: read %d, hand %d%s' % (
        len(open_on), len(want_on), (' ; NOT IN THE HAND ' + str(sorted(open_on - want_on)) + ' ; NOT ON A LINE ' + str(sorted(want_on - open_on)))
        if open_on != want_on else ''))
    m3 = set(n for n in opn if any(n in l and any(re.search('(?i)' + rx, l) for _k, rx in M1) for l in OT))
    want_m3 = set(o[0] for o in ORDERS) | set(x[0] for x in NOT_NEXT)
    case(m3 == want_m3, 'THE ROSTER`S OPEN ORDERS ON ANY LINE NAMING ONE OF THE THREE equal to the hand reading (orders %d, set apart %d): '
         'read %d%s' % (len(ORDERS), len(NOT_NEXT), len(m3), (' ; NOT IN THE HAND ' + str(sorted(m3 - want_m3)) + ' ; NOT READ ' +
                                                              str(sorted(want_m3 - m3))) if m3 != want_m3 else ''))
    for o in ORDERS:
        x = r0.get(o[0])
        case(x is not None and x['status'] == 'OPEN' and x['entry'] == o[1], 'the order %s OPEN at its entry :%s in the roster (the hand gives :%d)' % (
            o[0], x['entry'] if x else 'ABSENT', o[1]))
        case(all(o[0] in OT[i - 1] for i in o[4]),
             'the order %s named on each line the hand read (%s)' % (o[0], ', '.join(':%d' % i for i in o[4])))
    old = at_head(ANNEX_FILE)
    ol_ = old.split(NL) if old else []
    case(old is not None and len(ol_) >= ANNEX_LN and re.match(r'^## ANNEX D\b', ol_[ANNEX_LN - 1])
         and re.search(r'(?m)^Version \*\*%s\b' % re.escape(ANNEX_VER), old),
         'the place W-ORD-ANNEX-D-SINGLE-ZERO names: %s at HEAD, its version %s, its heading ANNEX D at :%d' % (ANNEX_FILE, ANNEX_VER, ANNEX_LN))
    v1s = ['phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_%d.md' % k for k in (0, 1, 2)]
    na = [len(ANX.findall(at_head(p) or '# annex')) for p in v1s]
    case(na == [0, 0, 0], 'the editions v1.0, v1.1 and v1.2 at HEAD hold no heading naming an annex or an appendix: %s' % na)
    case(len(ANX.findall(old or '')) >= 4, 'PLANTED: the same reader over the file the order names finds its annex headings: %d' % len(
        ANX.findall(old or '')))
    items = [('OPEN_TRAILS', i) for i in sorted(set(h1) | set(h2)) if not (set(O.NAME.findall(OT[i - 1])) & set(o[0] for o in ORDERS))]
    items += [('ERRATA', i) for i in sorted(he)]
    n_ot = len(OT) - 1
    ot_head = ('**Dated head, %s, b777, `(R387)`(4)(e), with the three editions of (4) (the papers\' %s): its lines for OPEN_TRAILS**, appended '
               'at the end of the file (its last line :%d), so that no line before them moves: each order naming one of the three papers at its '
               'next edition, one line serving or carrying it (relay `data/b777_ledgers.txt`). The fact items and carried items that name the '
               'three papers at their next edition are listed in that bank by line, each standing as entered: `(R387)`(4)(e) names the orders.'
               % (DATE, EDS_COMMIT, n_ot))
    ol = [order_line(o) for o in ORDERS]
    ot_lines = [ot_head] + ol
    added_ot = (NL + NL).join(ot_lines)
    ot_new = head['OPEN_TRAILS.md'] + NL + added_ot + NL
    new_names = set(O.NAME.findall(added_ot)) - set(O.NAME.findall(head['OPEN_TRAILS.md']))
    case(not new_names, 'no order name new to OPEN_TRAILS in the added lines%s' % ((' ; NEW ' + ' '.join(sorted(new_names))) if new_names else ''))
    r1 = dict(O.read(ot_new.split(NL)))
    s0 = {n: (o['status'], o['decided_at'], o['entry']) for n, o in r0.items()}
    s1 = {n: (o['status'], o['decided_at'], o['entry']) for n, o in r1.items()}
    op0, op1 = sum(1 for v in s0.values() if v[0] == 'OPEN'), sum(1 for v in s1.values() if v[0] == 'OPEN')
    case(s0 == s1 and len(s0) == 248 and op0 == 78, 'THE ROSTER: %d orders, %d open at HEAD ; %d, %d on the composed file, each status and '
         'deciding line unchanged' % (len(s0), op0, len(s1), op1))
    pl = ot_new + NL + 'A planted line: `W-ORD-SIGN-SECTORS` CARRIED again.' + NL
    sp = {n: (o['status'], o['decided_at'], o['entry']) for n, o in O.read(pl.split(NL))}
    case(sp != s1, 'PLANTED: a line with a capital entry word beside an order moves its deciding line, and the control reads it')
    pl2 = ot_new + NL + 'A planted line naming `W-ORD-B777-PLANTED-NAME`.' + NL
    case(len(dict(O.read(pl2.split(NL)))) == 249, 'PLANTED: a new order name in an added line raises the roster to 249')

    # ### ERRATA: one line
    el = errata_line()
    er_new = head['ERRATA.md'] + NL + el + NL
    case(NL not in el and not re.search(r'(?m)^##+ ', el), 'the ERRATA addition one line, no heading of an entry')
    # ### the deposit read: a table row naming one of the three IDs and a deposit word OUTSIDE a quotation. The first predicate (any deposit
    # ### word on the row) read one row, REGISTRY :1272 (1.5a-6), whose DOI is A Place to Stand's concept DOI inside the Surround's own
    # ### opening sentence as the row quotes it (scratch regdep777.py): not a deposit of the Surround. Both readings printed.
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
    case(d1 == [1272] and not d2, 'the deposit read: no REGISTRY table row of 1.5a-5, 1.5a-6 or 1.5a-8 names Zenodo, 10.5281 or a DOI outside a '
         'quotation (rows %s) ; any deposit word on such a row: %s, the row 1.5a-6 quoting the paper`s opening sentence, which names A Place '
         'to Stand`s concept DOI' % (d2 or 'none', ', '.join(':%d' % x for x in d1) or 'none'))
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
    W += ['b777 -- (R387)(4)(e): THE LEDGERS` LINES FOR THE THREE EDITIONS, by tools/b777_ledgers.py %s (%s); the papers` HEAD %s' % (
        mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), git('rev-parse', '--short=8', 'HEAD')[1].decode().strip()), '',
        '### No line of a paper printed. Each ledger appended at its end, its HEAD bytes a prefix of its new bytes; the lines dated %s, the' % DATE,
        '### ruling`s date and the editions`. The dispositions are the seat`s, from its hand reading of each line the matchers yield, each open',
        '### to the author`s strike. THE MATCHERS` LINEAGE: b776`s version 1 and version 2 for the three papers, both run.', '',
        '## THE REGISTRY BLOCKS, ONE PER EDITION, EACH NAMING THE EDITION THE COPY OF RECORD']
    for n, c in enumerate(CODES, 1):
        W.append('  [%d] %s: REGISTRY :%d, row %s -> %s (%s)' % (n, ED[c]['title'], ED[c]['row_ln'], ED[c]['rid_read'], ED[c]['new'],
                                                               version_of(ED[c]['new'])))
    W += ['', '## THE ORDERS NAMING EACH PAPER AT ITS NEXT EDITION (matcher 1 %d lines, matcher 2 %d, ERRATA %d), BY PAPER' % (len(h1), len(h2), len(he))]
    for c in CODES:
        W.append('  %s (%s):' % (ED[c]['title'], ED[c]['new']))
        for o in ORDERS:
            if c in o[2]:
                W.append('    %s (entry :%d) -- %s' % (o[0], o[1], {'CARRIED': 'CARRIED BY ONE LINE', 'GATE': 'READ AT THIS ACT`S GATE, (6)(d), BY ONE LINE'}[o[3]]))
    W += ['', '## THE ROSTER`S OTHER OPEN ORDERS ON A LINE NAMING ONE OF THE THREE, READ AND SET APART: NONE NAMES A NEXT EDITION (%d)' % len(NOT_NEXT)]
    W += ['  %s -- %s' % x for x in NOT_NEXT]
    W += ['', '## THE OTHER LINES THE MATCHERS YIELD: FACT ITEMS AND CARRIED ITEMS, NOT ORDERS (%d); EACH STANDS AS ENTERED, NOT READ AGAINST THE '
          'EDITION AT THIS ACT ((R387)(4)(e) NAMES THE ORDERS; PART 2 FIXES EACH EDITION)' % len(items)]
    for led, i in items:
        L_ = OT if led == 'OPEN_TRAILS' else ER
        W.append('  %s :%d %s' % (led, i, HM.mask(L_[i - 1][:110]).replace('`', "'")))
    W += ['', '## THE ERRATA LINE: one dated line at the end; no entry filed (none of the three papers has a deposited edition)']
    W += ['', '## THE LINES ADDED: REGISTRY %d BLOCKS ; OPEN_TRAILS %d (the head 1, orders %d) ; ERRATA 1' % (len(blocks), len(ot_lines), len(ol))]
    W += ['', '## THE CONTROLS'] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    verdict = ('### ### **LEDGERS: REGISTRY BLOCKS 3, EACH NAMING ITS EDITION THE COPY OF RECORD ; OPEN_TRAILS LINES %d (THE HEAD 1, ORDERS %d: '
               'CARRIED %d, AT THE GATE %d) ; ORDERS SET APART %d ; ITEMS LISTED %d ; ERRATA 1 LINE ; THE ROSTER %d, OPEN %d, UNCHANGED ; '
               'CONTROLS %d OF %d AS WANTED ; %s.**' % (
                   len(ot_lines), len(ol), sum(1 for o in ORDERS if o[3] == 'CARRIED'), sum(1 for o in ORDERS if o[3] == 'GATE'), len(NOT_NEXT),
                   len(items), len(s1), op1, good, len(ctl), 'WRITTEN' if mode == 'write' else 'DRY'))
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
             orders=[dict(name=o[0], entry=o[1], papers=list(o[2]), kind=o[3], lines=list(o[4])) for o in ORDERS],
             set_apart=[dict(name=n, why=w) for n, w in NOT_NEXT], items=['%s:%d' % x for x in items],
             yield_=dict(m1=sorted(h1), m2=sorted(h2), errata=sorted(he)), roster=dict(orders=len(s1), open=op1),
             controls=[dict(ok=ok, words=w) for ok, w in ctl], verdict=verdict)
    with open(BANK_TXT, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(text + NL)
    with open(BANK_JSON, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(json.dumps(J, ensure_ascii=False, indent=1) + NL)
    print('written REGISTRY.md OPEN_TRAILS.md ERRATA.md in the papers` working copy ; data/b777_ledgers.txt ; data/b777_ledgers.json')
    return 0


def main(argv):
    if argv[:1] == ['dry']:
        return run('dry')
    if argv[:1] == ['write']:
        return run('write')
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
