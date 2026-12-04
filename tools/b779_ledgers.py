# -*- coding: utf-8 -*-
"""tools/b779_ledgers.py -- b779, (R389)(5)(f) and (g): THE LEDGERS' LINES FOR THE EIGHT EDITIONS.

tools/b778_ledgers.py under this act's name, its REGISTRY block in the form b778's lines tool wrote (reg_block), its route, its controls on
the ledgers and its bank kept; its papers, its fact items and its ERRATA line set for (R389): eight editions, part 3's block [O]
(data/b779_texts.txt :48-:56), and the ERRATA line in (5)(f)'s words.

  dry     compose every line in memory from the papers' HEAD, run the controls, print; nothing written ('--lines' prints the added text)
  write   the same, then append to the papers' working files REGISTRY.md, OPEN_TRAILS.md and ERRATA.md (each the HEAD text with lines
          appended, its old bytes a prefix of its new), read each back, and bank data/b779_ledgers.txt and .json (mode x)

WHAT IS COMPOSED ((R389)(5)(f), for each edition written):
  REGISTRY     a block per edition in b778's form, its row found by the row-update reader from the source's file, its cells read from the
               row as it stands and from the edition's own head, naming the new file as the copy of record, and a line beneath naming its
               keys by count. (5)(g): the retitled paper's block gives both titles, the edition's head as the title of record and the
               source's head as "formerly"; no other paper is edited for the title, and [G1] carries it.
  OPEN_TRAILS  each fact item of part 3's block [O] at its line of OPEN_TRAILS at the papers' HEAD, closed by one line in the block's
               words where its edition is written, after a dated head. The keys that serve an item: those whose item field in part 2 cites
               the item's line ("OPEN_TRAILS :n"), the ids [O]'s words name, and where [O] names keys by what they touch (row C4 of the
               retitled paper; the 29 keys of The Third Identity Element), those; each read APPLIED in the editions bank. The item for every
               paper (:20501, [F5]) is served in the eight editions and left standing for every other paper, as [O]'s head says an item is
               left standing where its edition is not written. The items [O] carries (:56) are carried one line each in this bank and in
               the closing, none in OPEN_TRAILS; the roster of orders unchanged by the added lines.
  ERRATA       one line for each edition: the deposited edition its own section "For readers of the deposited edition" names, REGISTRY's
               row giving the same version; or, for a paper with no such section and no deposit word, that it has none.

The lines are dated 2026-12-04, the ruling's date and the editions'. No git write; nothing fetched; no paper's file edited; no line of a
ledger above its end changed. Committed before its run.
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
import b779_worklist as K          # noqa: E402
import b779_keys as KT             # noqa: E402
import orders as O                 # noqa: E402
import rowid as RI                 # noqa: E402
import hostmask as HM              # noqa: E402

NL = '\n'
ACT, DATE = 'b779', '2026-12-04'
EDS_COMMIT = 'd8f5213b'
PARTS = (('data/b779_keys.txt', 'da59ee6e38914976'), ('data/b779_texts.txt', '842931165ca6dcec'))
LEDGERS = ('REGISTRY.md', 'OPEN_TRAILS.md', 'ERRATA.md')
BANK_TXT, BANK_JSON = os.path.join(D, 'b779_ledgers.txt'), os.path.join(D, 'b779_ledgers.json')
PATH_RX = re.compile(r'`((?:day1|phase1\.5|phase2)/[^`]+\.md)`')

# ### the eight papers in (5)'s order (part 2's): (code, source, edition, REGISTRY ID, title as (R389) names it, part 2's key prefix)
EIGHT = (('PATHS', KT.ORDER[0], 'phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_4.md', '1.5a-5', 'Paths to the Critical Line', 'P14'),
         ('RES', KT.ORDER[1], 'phase1.5/proofs/THE_RESIDUE_OF_RH_v2_4.md', '1.5a-8', 'The Residue of the Riemann Hypothesis', 'R24'),
         ('THIRD', KT.ORDER[2], 'day1/Third_Identity_Element_v4_0.md', 'd1-6', 'The Third Identity Element of Arithmetic', 'T40'),
         ('INSTR', KT.ORDER[3], 'day1/Seven_Mechanism_Classes_v5_0.md', 'd1-5',
          'The Instructions in the Specification of ξ(s), Stage by Stage', 'M50'),
         ('SPEC', KT.ORDER[4], 'day1/Spectral_Inertness_v3_1.md', 'd1-4', 'Spectral Inertness of the Product Formula', 'I31'),
         ('WHICH', KT.ORDER[5], 'day1/Which_Structure_Confines_v3_1_0.md', 'd1-3', 'Which Structure Confines the Zeros?', 'W31'),
         ('EXH', KT.ORDER[6], 'day1/Exhaustive_Enumeration_v3_1.md', 'd1-2', 'Exhaustive Enumeration as a Mathematical Method', 'E31'),
         ('SIL', KT.ORDER[7], 'day1/Silence_of_Foundations_v3_1.md', 'd1-7', 'The Silence of Foundations', 'F31'))
CODES = [e[0] for e in EIGHT]
ED = {e[0]: dict(src=e[1], new=e[2], rid=e[3], title=e[4], pre=e[5]) for e in EIGHT}
RETITLED, FORMERLY = 'INSTR', 'The Seven Mechanism Classes of ξ(s)'
COMPANIONS = ('THIRD', 'INSTR', 'SPEC', 'WHICH', 'EXH', 'SIL')
O_LINES = (49, 54)          # ### part 3's block [O], its six items with an OPEN_TRAILS line (data/b779_texts.txt :49-:54)
O_FIVE_LINE = 55            # ### its line of the five items the author's words on b778's questions carried (:20507 to :20515)
O_CARRIED_LINE = 56         # ### its line of the items carried
# ### the five, in the line's order: (OPEN_TRAILS line, the label its line bears, the label part 3's segment bears, the paper)
FIVE = ((20507, '(c)-1', '(c)-1', 'PATHS'), (20509, '(f)-1', '(f)-1', 'PATHS'), (20511, '(b)-1', 'row R1', 'RES'),
        (20513, 'row T4', 'row T4', 'PATHS'), (20515, '(e)-1', 'pointer', 'RES'))
O_ITEM = re.compile(r'^  :(\d+) (.*)$')
KEYS_RX = re.compile(r'\bkeys? ([PRTMIWEF]\d\d-\d\d)(?: (to|and) ([PRTMIWEF]\d\d-\d\d))?')
BY_WHAT = {20495: ('INSTR', 'row C4'), 20499: ('THIRD', None)}   # ### [O]: "the keys of that paper on row C4" ; "its 29 keys"
EVERY = 20501
# ### the counts read before the tool from part 2's item fields and [O]'s words (a control on seen data)
WANT_KEYS = {20343: 6, 20449: 5, 20495: 6, 20497: 1, 20499: 29, 20501: 0, 20507: 10, 20509: 1, 20511: 3, 20513: 1, 20515: 1}
CARRIED_F = (('[F1]', 20493), ('[F6]', 20503), ('[F7]', 20505))
CARRIED = ('W-ORD-SIGN-SECTORS', 'W-ORD-MIDDLE-CUT-PAPER-ROWS', 'W-ORD-ANNEX-D-SINGLE-ZERO', 'W-ORD-NOVEMBER-RIDERS')
# ### b778's closing on each carried order (data/b778_closing.txt), read through the mask
CARRIED_AT = {'W-ORD-SIGN-SECTORS': ':219, :288', 'W-ORD-MIDDLE-CUT-PAPER-ROWS': ':220, :288', 'W-ORD-ANNEX-D-SINGLE-ZERO': ':221, :288',
              'W-ORD-NOVEMBER-RIDERS': ':222, :288'}
DEP_ID = re.compile(r'\b(?:1\.5a-5|1\.5a-8)\b')
DEP_WORD = re.compile(r'(?i)zenodo|10\.5281|\bDOI\b')
DEP_TEXT = re.compile(r'(?i)zenodo|10\.5281|\bdoi\b|deposited')
DEP_SECTION = '## For readers of the deposited edition'
DEP_SENT = re.compile(r'^The edition deposited as (v\d+(?:\.\d+)+) on (\d{1,2} [A-Z][a-z]+ \d{4})\b')
ERRATA_HEAD = re.compile(r'^#+ Errata\s*$')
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
    return 'v' + m.group(1).replace('_', '.')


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


def title_line(text):
    for i, l in enumerate(text.split(NL), 1):
        if l.startswith('# '):
            return i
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


def reg_block(n, code, row_ln, rid, row_cells, text, ekeys, src_text):
    e = ED[code]
    ver = version_of(e['new'])
    tag = '<!-- b779 (R389)(5)(f) ROW UPDATE, %s, EDITION [%d] -->' % (DATE, n)
    L = [tag, '', '## Row update — %s (%s; b779, under the author\'s ruling `(R389)`(5)(f): the edition written beside its file, the copy of '
         'record; fold into its table at next hand edit)' % (DATE, rid), '',
         'Appended; **no row above is edited.** The edition is a new file beside its source; neither the source nor the file the row\'s File '
         'cell names is edited; the new cells are read from the edition\'s own head. **The copy of record from this block:** `%s` (%s). Bank: '
         'relay `data/b779_editions.json`.' % (e['new'], ver), '',
         '| row | ID | File and Version cells as they stand | the source the edition is written from | the edition: version and file '
         '| the edition\'s title | the edition\'s version line |', '|:--|:--|:--|:--|:--|:--|:--|',
         '| `REGISTRY.md:%d` | %s | %s, %s | `%s` | %s (`%s`) | %s | `%s:%d` |' % (
             row_ln, rid, row_cells[2], row_cells[3], e['src'], ver, e['new'], title_of(text).replace('|', '\\|'), e['new'], version_line(text, ver)),
         '', ekeys]
    if code == RETITLED:
        L += ['', '**Title (`(R389)`(5)(g)):** the title of record from this edition is *%s* (the edition\'s own head, `%s:%d`); formerly *%s* '
              '(its source\'s head, `%s:%d`). The file keeps the paper\'s earlier name (relay `data/b779_keys.txt` :15). No other paper is '
              'edited for the title at this act; fact item [G1] carries it to each citing paper\'s next edition.' % (
                  title_of(text), e['new'], title_line(text), title_of(src_text), e['src'], title_line(src_text))]
    L += ['', tag, '', '*Appended by b779. No row above is edited. Nothing deposits.*']
    return NL.join(L)


def expand(a, how, b):
    if not how:
        return [a]
    if how == 'and':
        return [a, b]
    pa, na = a[:4], int(a[4:])
    pb, nb = b[:4], int(b[4:])
    return ['%s%02d' % (pa, k) for k in range(na, nb + 1)] if pa == pb and nb >= na else [a, b]


def compress(ids):
    """ids in their order, each run of one prefix written as its ends"""
    runs = []
    for k in ids:
        if runs and k[:4] == runs[-1][-1][:4] and int(k[4:]) == int(runs[-1][-1][4:]) + 1:
            runs[-1].append(k)
        else:
            runs.append([k])
    return ', '.join(r[0] if len(r) == 1 else ('%s and %s' % (r[0], r[1]) if len(r) == 2 else '%s to %s' % (r[0], r[-1])) for r in runs)


def and_list(xs):
    return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' and ' + xs[-1]


def upper_title(t):
    return t.upper().replace('Ξ', 'ξ').replace('(S)', '(s)')


def deposit_read(c, text, src_text, row_version):
    """(kind, facts) for the ERRATA line: kind 'DEPOSITED' with the version, date and line its own section names, or 'NONE'"""
    L = text.split(NL)
    secs = [i for i, l in enumerate(L, 1) if l.strip() == DEP_SECTION]
    if secs:
        i = secs[0]
        sent = [(j, DEP_SENT.match(L[j - 1])) for j in range(i + 1, min(i + 6, len(L)) + 1) if DEP_SENT.match(L[j - 1])]
        S = src_text.split(NL)
        ssec = [k for k, l in enumerate(S, 1) if l.strip() == DEP_SECTION]
        ssent = [DEP_SENT.match(S[j - 1]) for j in range(ssec[0] + 1, min(ssec[0] + 6, len(S)) + 1) if DEP_SENT.match(S[j - 1])] if ssec else []
        if len(secs) == 1 and len(sent) == 1:
            j, m = sent[0]
            return 'DEPOSITED', dict(section=i, line=j, version=m.group(1), date=m.group(2), row_version=row_version,
                                     source_version=ssent[0].group(1) if ssent else None, sections=len(secs))
        return 'UNREAD', dict(sections=len(secs), sentences=len(sent))
    eh = [i for i, l in enumerate(L, 1) if ERRATA_HEAD.match(l)]
    opening = None
    if eh:
        nxt = [l.strip() for l in L[eh[0]:eh[0] + 6] if l.strip()]
        opening = nxt[0] if nxt else None
    return 'NONE', dict(errata=eh[0] if eh else None, opening=opening, dep_words=[i for i, l in enumerate(L, 1) if DEP_TEXT.search(l)])


def errata_line(c, kind, f, src_title):
    e = ED[c]
    ver = version_of(e['new'])
    name = '%s %s' % (e['title'], ver)
    where = '`%s`, the papers\' %s' % (e['new'], EDS_COMMIT)
    if c == RETITLED:
        where = 'formerly %s; %s' % (src_title, where)
    if kind == 'DEPOSITED':
        return ('**Dated line (%s, b779, `(R389)`(5)(f)) — %s %s: ITS DEPOSITED EDITION IS %s.** %s (%s) is written by part 2\'s keys of '
                '`(R389)`; its deposited edition is %s of %s, the one its own section "For readers of the deposited edition" names '
                '(`%s:%d`), and REGISTRY row %s gives that version (`REGISTRY.md:%d`). No entry is filed by this line.' % (
                    DATE, upper_title(e['title']), ver, f['version'], name, where, f['version'], f['date'], e['new'], f['line'], e['rid'],
                    e['row_ln']))
    why = ('its own errata section (`%s:%d`) opens "%s" and names no deposit' % (e['new'], f['errata'], f['opening'].rstrip('.'))
           if f['errata'] else 'its edition holds no errata section and no deposit word')
    return ('**Dated line (%s, b779, `(R389)`(5)(f)) — %s %s: NO DEPOSITED EDITION.** %s (%s) is written by part 2\'s keys of `(R389)`; '
            'the paper has none: %s, and REGISTRY row %s, read with its row updates, names no deposit. No entry is filed by this line.' % (
                DATE, upper_title(e['title']), ver, name, where, why, e['rid']))


def run(mode):
    W, ctl = [], []

    def case(ok, words):
        ctl.append((bool(ok), words))

    for p, want in PARTS:
        case(sha(open(os.path.join(RELAY, p), 'rb').read()).startswith(want), 'the part %s at sha256 opening %s' % (p, want))
    eds_bank = json.loads(rel('data/b779_editions.json'))
    rc, _o = git('merge-base', '--is-ancestor', EDS_COMMIT, 'HEAD')
    case(rc == 0, 'the editions` commit %s an ancestor of the papers` HEAD' % EDS_COMMIT)
    texts, srcs, applied = {}, {}, {}
    for i, c in enumerate(CODES):
        t = at_head(ED[c]['new'])
        srcs[c] = at_head(ED[c]['src'])
        pb = eds_bank['papers'][i]
        texts[c] = t
        applied.update({r['id']: c for r in pb['rows'] if r.get('verdict') == 'APPLIED'})
        case(t is not None and pb['edition'] == ED[c]['new'] and pb['source'] == ED[c]['src'] and sha(t).startswith(pb['comp_sha'][:16])
             and pb['verdict'] == 'EQUAL', '%s at HEAD, its sha256 the editions bank`s composition, EQUAL to part 2`s' % ED[c]['new'])
    case(len(applied) == 161, 'the keys APPLIED in the editions bank: %d of 161' % len(applied))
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
        ED[c]['rid_read'], ED[c]['row_ln'], ED[c]['row_version'] = rid, ln, rc_[3]
        pb = eds_bank['papers'][n - 1]
        na = sum(1 for r in pb['rows'] if r.get('verdict') == 'APPLIED')
        ek = ('**Keys of part 2 applied:** %d of %d; the edition at part 2\'s sha256, opening %s (relay `data/b779_keys.txt`, '
              '`data/b779_editions.txt`).' % (na, pb['keys'], pb['comp_sha'][:16]))
        blocks.append(reg_block(n, c, ln, rid, rc_, texts[c], ek, srcs[c]))
    reg_new = reg + NL + (NL + NL).join(blocks) + NL
    ur = update_rows(reg_new)
    case(all(ur.get(ED[c]['new']) == (ED[c]['row_ln'], ED[c]['rid']) for c in CODES),
         'the row-update reader on the composed REGISTRY names each edition at its row (%s)' % ', '.join(
             '%s :%s' % (ED[c]['rid'], (ur.get(ED[c]['new']) or ('ABSENT',))[0]) for c in CODES))
    plant = reg + NL + (NL + NL).join(blocks[1:]) + NL
    case(ED['PATHS']['new'] not in update_rows(plant), 'PLANTED: the composed REGISTRY without Paths` block: the reader names no Paths v1.4')
    case(all(version_line(texts[c], version_of(ED[c]['new'])) and title_of(texts[c]) for c in CODES),
         'each edition`s title and version line read from its own head')
    P3 = rel('data/b779_texts.txt').replace('\r', '').split(NL)
    g1 = P3[58] if len(P3) > 58 else ''
    t_new, t_old = title_of(texts[RETITLED]), title_of(srcs[RETITLED])
    case(t_new.startswith(ED[RETITLED]['title']) and t_old == FORMERLY and ('title from its edition v5.0 is %s, formerly %s;' % (t_new, t_old)) in g1,
         '(5)(g): the retitled paper`s title of record from its edition`s head begins with the title (R389) names, its source`s head is the '
         'earlier title, and part 3`s [G1] (:59) gives the two as read')
    case(sum(1 for b in blocks if '(R389)`(5)(g)' in b) == 1 and '(R389)`(5)(g)' in blocks[CODES.index(RETITLED)],
         '(5)(g): one block gives both titles, the retitled paper`s')

    # ### OPEN_TRAILS: the fact items of [O], closed in the block's words
    OT = head['OPEN_TRAILS.md'].split(NL)
    keys_all = KT.parse(rel('data/b779_keys.txt'))[2]
    kord = {k['id']: i for i, k in enumerate(keys_all)}
    kitem = {k['id']: k['item'] for k in keys_all}
    code_of = {ED[c]['src']: c for c in CODES}
    items = []
    for pl in range(O_LINES[0], O_LINES[1] + 1):
        m = O_ITEM.match(P3[pl - 1])
        if not m:
            die('part 3 :%d IS NOT A FACT ITEM OF [O]' % pl)
        otl, words = int(m.group(1)), m.group(2)
        line = OT[otl - 1] if 0 < otl <= len(OT) else ''
        named = [c for c in CODES if ED[c]['src'] in line]
        cites = [k['id'] for k in keys_all if ('OPEN_TRAILS :%d)' % otl) in k['item'] or ('OPEN_TRAILS :%d;' % otl) in k['item']]
        ids = [k for mm in KEYS_RX.finditer(words) for k in expand(mm.group(1), mm.group(2), mm.group(3))]
        by = []
        if otl in BY_WHAT:
            bc, bw = BY_WHAT[otl]
            by = [k['id'] for k in keys_all if code_of.get(k['paper']) == bc and (bw is None or bw in k['item'])]
        ks = sorted(set(cites + ids + by), key=lambda k: kord.get(k, 10 ** 6))
        kp = [c for c in CODES if c in set(applied.get(k) for k in ks)]
        scope = named if named else (list(CODES) if otl == EVERY and 'EVERY PAPER' in line else [])
        eds_ = [c for c in CODES if c in scope or c in kp]
        items.append(dict(part3=pl, ot=otl, words=words, named=named, keys=ks, cites=cites, ids=ids, by=by, keys_papers=kp, editions=eds_,
                          is_fact=line.startswith('A FACT ITEM FOR '), keys_ok=all(applied.get(k) is not None for k in ks),
                          served=otl == EVERY, label=None, differing=[]))
    five = P3[O_FIVE_LINE - 1]
    fm = re.match(r'^  The five items .*?\(:20507 to :20515\): (.*?)\. The seat closes each by the key ids it finds applied', five)
    segs = fm.group(1).split('; ') if fm else []
    case(len(segs) == 5, 'part 3 :%d: the five items` line read as five segments (%d)' % (O_FIVE_LINE, len(segs)))
    for i, (otl, ot_label, seg_label, code) in enumerate(FIVE):
        seg = segs[i] if i < len(segs) else ''
        line = OT[otl - 1] if 0 < otl <= len(OT) else ''
        ids = [k for mm in KEYS_RX.finditer(seg) for k in expand(mm.group(1), mm.group(2), mm.group(3))]
        gate = sorted((k['id'] for k in keys_all if ('gate item %s' % ot_label) in k['item']), key=lambda k: kord[k])
        items.append(dict(part3=O_FIVE_LINE, ot=otl, words=seg, named=[c for c in CODES if ED[c]['src'] in line], keys=ids, cites=[], ids=ids,
                          by=[], keys_papers=[c for c in CODES if c in set(applied.get(k) for k in ids)], editions=[code],
                          is_fact=line.startswith('A FACT ITEM FOR '), keys_ok=all(applied.get(k) == code for k in ids), served=False,
                          label=(ot_label, seg_label, seg_label in seg, ot_label in line), differing=[k for k in gate if k not in ids],
                          item_labels=[(k, kitem[k].split('; ')[-1] if 'gate item' in kitem[k] else '-') for k in ids]))
    case([x['ot'] for x in items] == [20343, 20449, 20495, 20497, 20499, 20501, 20507, 20509, 20511, 20513, 20515],
         'part 3`s [O]: eleven fact items at their OPEN_TRAILS lines (%s)' % ', '.join(':%d' % x['ot'] for x in items))
    case(all(x['is_fact'] for x in items), 'each item`s line at HEAD a fact item: %s' % ', '.join(
        ':%d %s' % (x['ot'], '+'.join(x['named']) or 'EVERY PAPER') for x in items))
    case(all(x['named'] or x['ot'] == EVERY for x in items), 'each item`s line names a source of the eight, :%d alone naming every paper' % EVERY)
    case(all(x['label'][2] and x['label'][3] and x['named'] == x['editions'] for x in items if x['label']),
         'the five: each segment bears its label and each OPEN_TRAILS line its own and its one paper (%s)' % ', '.join(
             ':%d %s' % (x['ot'], x['label'][0]) for x in items if x['label']))
    case(all(x['keys_ok'] for x in items), 'each key serving an item APPLIED in the editions bank, of the paper the five`s lines name (%d keys '
         'over %d items)' % (sum(len(x['keys']) for x in items), sum(1 for x in items if x['keys'])))
    case(all(set(x['named']) <= set(x['keys_papers']) for x in items if x['ot'] != EVERY),
         'each paper an item`s line names has a key serving it (%s)' % ', '.join(':%d %s' % (x['ot'], '+'.join(x['keys_papers']) or '-')
                                                                               for x in items))
    case(all(len(x['keys']) == WANT_KEYS[x['ot']] for x in items), 'the keys serving each item, as read before the tool: %s' % ', '.join(
        ':%d %d/%d' % (x['ot'], len(x['keys']), WANT_KEYS[x['ot']]) for x in items))
    case(all(not x['differing'] for x in items if x['label']), 'the five: no key whose item field names a gate item other than the ids [O] '
         'gives (%s)' % (', '.join('%s at :%d' % (k, x['ot']) for x in items if x['label'] for k in x['differing']) or 'none'))
    x449 = [x for x in items if x['ot'] == 20449][0]
    sil449 = [c for c in COMPANIONS if c not in x449['keys_papers']]
    n_ot = len(OT) - 1
    ot_head = ('**Dated head, %s, b779, `(R389)`(5)(f), with the eight editions of (5) (the papers\' %s): its lines for OPEN_TRAILS**, appended '
               'at the end of the file (its last line :%d), so that no line before them moves: each fact item of part 3\'s block [O] closed by '
               'one line in the block\'s words where its edition is written, and the item for every paper served in the eight and left '
               'standing for the rest (relay `data/b779_ledgers.txt`). The items the block carries are carried in that bank and in the '
               'closing.' % (DATE, EDS_COMMIT, n_ot))

    def files(cs):
        return and_list(['`%s`' % ED[c]['new'] for c in cs])

    def oline(x):
        cs = x['editions']
        w = x['words'] if x['words'].endswith('.') else x['words'] + '.'
        if x['served']:
            return ('THE FACT ITEM AT OPEN_TRAILS :%d SERVED IN THE EIGHT EDITIONS at b779 under `(R389)`(5)(f), in the words of part 3\'s '
                    'block [O] (relay `data/b779_texts.txt` :%d): %s The editions: %s (%s, the papers\' %s); no key named; the check is the '
                    'seat\'s read of each heading and bold lead-in at each edition\'s gate under `(R389)`(7)(f), the clause the words name '
                    'as (6)(f). The item stands for every paper whose edition this act does not write.' % (
                        x['ot'], x['part3'], w, files(cs), ', '.join(version_of(ED[c]['new']) for c in cs), EDS_COMMIT))
        return ('THE FACT ITEM AT OPEN_TRAILS :%d CLOSED at b779 under `(R389)`(5)(f), in the words of part 3\'s block [O] (relay '
                '`data/b779_texts.txt` :%d): %s The %s: %s (%s, the papers\' %s); the keys serving it, each applied once: %s (relay '
                '`data/b779_editions.txt`).' % (
                    x['ot'], x['part3'], w, 'edition' if len(cs) == 1 else 'editions', files(cs),
                    ', '.join(version_of(ED[c]['new']) for c in cs), EDS_COMMIT, compress(x['keys'])))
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
    pl2 = ot_new + NL + 'A planted line naming `W-ORD-B779-PLANTED-NAME`.' + NL
    case(len(dict(O.read(pl2.split(NL)))) == len(s1) + 1, 'PLANTED: a new order name in an added line raises the roster by one')
    carf = [(tag, n, OT[n - 1] if 0 < n <= len(OT) else '') for tag, n in CARRIED_F]
    case(all(l.startswith('A FACT ITEM FOR ') and ("part 3's %s as written" % tag) in l for tag, _n, l in carf),
         'the three fact items [O] carries, each a fact item at its line: %s' % ', '.join('%s :%d' % (t, n) for t, n, _l in carf))
    case(all(t in P3[O_CARRIED_LINE - 1] for t, _n, _l in carf) and 'the four orders b778' in P3[O_CARRIED_LINE - 1],
         'part 3 :%d names [F1], [F6], [F7] and the four orders b778`s closing carries' % O_CARRIED_LINE)
    car = [(n, r0.get(n)) for n in CARRIED]
    case(all(o is not None and o['status'] == 'OPEN' for _n, o in car), 'the four orders, each OPEN in the roster: %s' % ', '.join(
        '%s :%s' % (n, o['entry'] if o else 'ABSENT') for n, o in car))
    clos = rel('data/b778_closing.txt').split(NL)
    case(all(n in clos[int(a.strip(':')) - 1] for n in CARRIED for a in CARRIED_AT[n].split(', ')),
         'b778`s closing names each carried order at the lines read (%s)' % '; '.join('%s %s' % (n, CARRIED_AT[n]) for n in CARRIED))
    taken = set(x['ot'] for x in items) | set(n for _t, n, _l in carf)
    others = [i for i, l in enumerate(OT, 1) if l.startswith('A FACT ITEM FOR ') and any(ED[c]['src'] in l for c in CODES) and i not in taken]

    # ### ERRATA: one line for each edition
    dep = {}
    for c in CODES:
        dep[c] = deposit_read(c, texts[c], srcs[c], ED[c]['row_version'])
    els = [errata_line(c, dep[c][0], dep[c][1], title_of(srcs[c])) for c in CODES]
    er_new = head['ERRATA.md'] + NL + (NL + NL).join(els) + NL
    case(all(NL not in el and not re.search(r'(?m)^##+ ', el) for el in els) and len(els) == 8,
         'the ERRATA additions one line for each edition, no heading of an entry')
    case(all(dep[c][0] == 'DEPOSITED' and dep[c][1]['version'] == dep[c][1]['row_version'] == dep[c][1]['source_version'] for c in COMPANIONS),
         'the six companions: each edition`s section names one deposited edition, the version REGISTRY`s row gives and its source`s section '
         'names (%s)' % ', '.join('%s %s/%s/%s' % (c, dep[c][1].get('version'), dep[c][1].get('row_version'), dep[c][1].get('source_version'))
                                  for c in COMPANIONS))
    case(all(dep[c][0] == 'NONE' and not dep[c][1]['dep_words'] for c in ('PATHS', 'RES')),
         'Paths and the Residue: no section on a deposited edition and no deposit word in the edition (Paths` errata at :%s, the Residue`s %s)' % (
             dep['PATHS'][1].get('errata'), dep['RES'][1].get('errata') or 'none'))
    pk, _pf = deposit_read('PLANT', texts['THIRD'].replace(DEP_SECTION, '## For readers'), srcs['THIRD'], 'v2.3')
    case(pk == 'NONE', 'PLANTED: The Third Identity Element with its section heading altered reads no deposited edition')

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
    case(not d2, 'the deposit read: no REGISTRY table row of 1.5a-5 or 1.5a-8 names Zenodo, 10.5281 or a DOI outside a quotation (rows %s) ; '
         'any deposit word on such a row: %s' % (d2 or 'none', ', '.join(':%d' % x for x in d1) or 'none'))
    case(dep_rows(reg + '| `1.5a-5` | planted | deposited at 10.5281/zenodo.1 |' + NL)[1], 'PLANTED: a row of 1.5a-5 naming a record outside '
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
    W += ['b779 -- (R389)(5)(f) AND (g): THE LEDGERS` LINES FOR THE EIGHT EDITIONS, by tools/b779_ledgers.py %s (%s); the papers` HEAD %s' % (
        mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), git('rev-parse', '--short=8', 'HEAD')[1].decode().strip()), '',
        '### No line of a paper printed but the errata section`s opening the ERRATA line quotes. Each ledger appended at its end, its HEAD bytes',
        '### a prefix of its new bytes; the lines dated %s, the ruling`s date and the editions`. The closures are in part 3`s words ([O],' % DATE,
        '### data/b779_texts.txt :49-:55), each open to the author`s strike.', '',
        '## THE REGISTRY BLOCKS, ONE PER EDITION, EACH NAMING THE EDITION THE COPY OF RECORD']
    for n, c in enumerate(CODES, 1):
        W.append('  [%d] %s: REGISTRY :%d, row %s (its Version cell %s) -> %s (%s)' % (
            n, ED[c]['title'], ED[c]['row_ln'], ED[c]['rid_read'], ED[c]['row_version'], ED[c]['new'], version_of(ED[c]['new'])))
    W.append('  (5)(g): block [%d] gives the title of record from the edition`s head (%s :%d) and the earlier as formerly (%s :%d)' % (
        CODES.index(RETITLED) + 1, ED[RETITLED]['new'], title_line(texts[RETITLED]), ED[RETITLED]['src'], title_line(srcs[RETITLED])))
    W += ['', '## THE FACT ITEMS OF [O], EACH CLOSED BY ONE LINE IN THE BLOCK`S WORDS: OPEN_TRAILS line | part 3 | the papers its line names | '
          'the keys serving it (those citing the line ; the ids the words name ; those by what [O] says they touch) | the editions the line names']
    for x in items:
        W.append('  :%d  part 3 :%d | %s | %s (citing %d ; named %d ; by what they touch %d) | %s%s' % (
            x['ot'], x['part3'], '+'.join(x['named']) or 'EVERY PAPER', compress(x['keys']) or 'no key', len(x['cites']), len(x['ids']),
            len(x['by']), '+'.join(x['editions']), ' ; SERVED, STANDING FOR EVERY OTHER PAPER' if x['served'] else ' ; CLOSED'))
    W += ['', '## THE FIVE ITEMS OF THE AUTHOR`S WORDS ON b778`S QUESTIONS (part 3 :%d): the key ids [O] gives, each APPLIED; each key`s item '
          'field on a gate item; an id whose item field names the gate item and [O] does not give, printed' % O_FIVE_LINE]
    for x in items:
        if x['label']:
            W.append('  :%d %s | %s | %s | differing %s' % (x['ot'], x['label'][0], compress(x['keys']), ', '.join(
                '%s %s' % (k, ('"' + lab + '"') if lab != '-' else 'no gate item') for k, lab in x['item_labels']), ', '.join(x['differing']) or 'none'))
    W += ['', '## [O]`S WORDS AT :20449, "IN EACH OF THE SIX": the keys citing the line serve %s ; the companions with none citing it %s, '
          'the line itself naming %s' % ('+'.join(x449['keys_papers']), '+'.join(sil449) or 'none', '+'.join(x449['named']))]
    W += ['', '## THE ITEMS [O] CARRIES, ONE LINE EACH (part 3 :%d), NONE IN OPEN_TRAILS' % O_CARRIED_LINE]
    for tag, n, _l in carf:
        W.append('  %s (OPEN_TRAILS :%d) carried by `(R389)`(5)(f), part 3`s block [O] (relay `data/b779_texts.txt` :%d); it stands as entered.' % (
            tag, n, O_CARRIED_LINE))
    for n, o in car:
        W.append('  %s (its entry :%s) carried by `(R389)`(5)(f), part 3`s block [O] (relay `data/b779_texts.txt` :%d), as b778`s closing carries '
                 'it (relay `data/b778_closing.txt` %s); it stands as the roster reads it, OPEN.' % (n, o['entry'], O_CARRIED_LINE, CARRIED_AT[n]))
    W += ['', '## THE OTHER FACT ITEMS AT OPEN_TRAILS NAMING ONE OF THE EIGHT SOURCES, NOT IN [O] (%d): EACH STANDS AS ENTERED; THE CLOSING '
          'NAMES THEM' % len(others)]
    for i in others:
        W.append('  :%d %s' % (i, HM.mask(OT[i - 1][:150]).replace('`', "'")))
    W += ['', '## THE ERRATA LINES: one dated line for each edition at the end; no entry filed']
    for c in CODES:
        k, f = dep[c]
        W.append('  %s %s: %s' % (c, version_of(ED[c]['new']), ('DEPOSITED %s of %s, its section :%d, its sentence :%d ; REGISTRY row %s :%d gives %s ; '
                                                                 'the source`s section %s' % (f['version'], f['date'], f['section'], f['line'],
                                                                                              ED[c]['rid'], ED[c]['row_ln'], f['row_version'],
                                                                                              f['source_version'])) if k == 'DEPOSITED' else
                                                                ('NONE: errata section %s ; deposit words in the edition %d' % (
                                                                    (':%d' % f['errata']) if f.get('errata') else 'none', len(f.get('dep_words') or [])))))
    W += ['', '## THE LINES ADDED: REGISTRY %d BLOCKS ; OPEN_TRAILS %d (the head 1, fact items closed %d, served %d) ; ERRATA %d' % (
        len(blocks), len(ot_lines), sum(1 for x in items if not x['served']), sum(1 for x in items if x['served']), len(els))]
    W += ['', '## THE CONTROLS'] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    verdict = ('### ### **LEDGERS: REGISTRY BLOCKS 8, EACH NAMING ITS EDITION THE COPY OF RECORD, ONE WITH BOTH TITLES ; OPEN_TRAILS LINES %d '
               '(THE HEAD 1, FACT ITEMS OF [O] CLOSED %d, SERVED AND STANDING %d) ; ITEMS CARRIED %d, IN THIS BANK ; OTHER FACT ITEMS STANDING '
               '%d ; ERRATA %d LINES (DEPOSITED EDITIONS NAMED %d, NONE %d) ; THE ROSTER %d, OPEN %d, UNCHANGED ; CONTROLS %d OF %d AS WANTED ; '
               '%s.**' % (len(ot_lines), sum(1 for x in items if not x['served']), sum(1 for x in items if x['served']), len(carf) + len(car),
                          len(others), len(els), sum(1 for c in CODES if dep[c][0] == 'DEPOSITED'), sum(1 for c in CODES if dep[c][0] == 'NONE'),
                          len(s1), op1, good, len(ctl), 'WRITTEN' if mode == 'write' else 'DRY'))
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
             fact_items=[dict((k, v) for k, v in x.items()) for x in items], carried=[dict(name=t, entry=n) for t, n, _l in carf] +
             [dict(name=n, entry=o['entry']) for n, o in car], other_fact_items=others, roster=dict(orders=len(s1), open=op1),
             errata=[dict(code=c, kind=dep[c][0], facts=dep[c][1]) for c in CODES],
             controls=[dict(ok=ok, words=w) for ok, w in ctl], verdict=verdict)
    with open(BANK_TXT, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(text + NL)
    with open(BANK_JSON, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(json.dumps(J, ensure_ascii=False, indent=1) + NL)
    print('written REGISTRY.md OPEN_TRAILS.md ERRATA.md in the papers` working copy ; data/b779_ledgers.txt ; data/b779_ledgers.json')
    return 0


def main(argv):
    if argv[:1] == ['dry']:
        return run('dry')
    if argv[:1] == ['write']:
        return run('write')
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
