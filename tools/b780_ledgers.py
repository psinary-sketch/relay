# -*- coding: utf-8 -*-
"""tools/b780_ledgers.py -- b780, (R390)(4)(f) and (9): THE LEDGERS' LINES FOR THE ONE EDITION WRITTEN, A PLACE TO STAND v7.0.

tools/b779_ledgers.py's route for one edition under this act's name: its helpers read from that tool as committed (cells, update_rows,
title_of, version_line, the possessive screen), its REGISTRY block in the form that tool's reg_block wrote, its prefix and roster controls.

  dry     compose every line in memory from the papers' HEAD, run the controls, print; nothing written ('--lines' prints the added text)
  write   the same, then append to the papers' working files REGISTRY.md, OPEN_TRAILS.md and ERRATA.md (each the HEAD text with lines
          appended, its old bytes a prefix of its new), read each back, and bank data/b780_ledgers.txt and .json (mode x)

WHAT IS COMPOSED ((R390)(4)(f), "For the edition written"):
  REGISTRY     one block in b779's form, its row found by the row-update reader from the source's file (day1/A_Place_to_Stand_v6_1.md, row
               d1-1), its cells read from the row as it stands and from the edition's own head, naming the new file as the copy of record in
               the papers' repository, and a line beneath naming its keys by count; the block says the edition stays out of the gated
               repository at this act by the author's word at the halt, v6.1 inside.
  OPEN_TRAILS  the six fact items of part 3's block [O] (:23-:28), each closed by one line in the block's words where the seat's read of the
               edition bears it out ([O]'s head; the seat's own reads govern, (R390)(9) giving the rule for an item read otherwise: it stands
               and the closing prints what the edition holds). Three name a line of OPEN_TRAILS (:20455, :20505, :20545); three stand in
               earlier closings (b779's (9) at its :602, b778's :290, b779's :532). No key's item field of part 2 cites any of them.
  ERRATA       one line: the paper's deposited edition is the one its own section "For readers of the deposited edition" names (v5.10.2),
               REGISTRY's row d1-1 giving the same version.

The lines are dated 2026-12-05, the ruling's date and the edition's. No git write; nothing fetched; no paper's file edited; no line of a
ledger above its end changed. Committed before its run.
"""
import json
import os
import re
import sys
import time

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b780_worklist as K          # noqa: E402
import b780_keys as KT             # noqa: E402
import b779_ledgers as LG          # noqa: E402
import orders as O                 # noqa: E402
import rowid as RI                 # noqa: E402
import hostmask as HM              # noqa: E402

NL = '\n'
ACT, DATE = 'b780', '2026-12-05'
PART3, PART3_SHA = 'data/b780_texts.txt', '31e1b6015f28c91f'
LEDGERS = ('REGISTRY.md', 'OPEN_TRAILS.md', 'ERRATA.md')
BANK_TXT, BANK_JSON = os.path.join(D, 'b780_ledgers.txt'), os.path.join(D, 'b780_ledgers.json')
SRC, NEW, RID = 'day1/A_Place_to_Stand_v6_1.md', 'day1/A_Place_to_Stand_v7_0.md', 'd1-1'
SPEC, INSTR = 'day1/Spectral_Inertness_v3_1.md', 'day1/Seven_Mechanism_Classes_v5_0.md'
O_HEAD_LN = 22
DEP_SECTION = '## For readers of the deposited edition'
DEP_RX = re.compile(r'^This section is for a reader of the edition deposited in ([A-Z][a-z]+ \d{4}) \((v\d+(?:\.\d+)+)\)\.')
NINE = 'The two merged contributions are not used by a kernel of the programme at its newest tag.'
HALT = ('The edition stays out of the gated repository at this act, by the author\'s word at the halt (relay `data/b780_author_answers.txt`, '
        'the answer "Stay out at this act" at 2026-12-05T09:28:13Z), and v6.1 stays inside it.')
# ### [O]: (part 3 line, the OPEN_TRAILS line or None, the label of an item with no line, what the item is)
O_ITEMS = ((23, 20455, None, 'b777`s fact item, the map of the re-cut'), (24, 20505, None, 'b778`s [F7], b777`s lines'),
           (25, 20545, None, 'b779`s [G2]'), (26, None, 'THE FACT ITEM OF b779\'s (9)', 'b779`s (9), at its closing :602'),
           (27, None, 'THE ITEM AT b778\'s CLOSING :290', 'the builder`s NOTE on row K5'),
           (28, None, 'THE ITEM AT b779\'s CLOSING :532', 'the Third`s pointer to Appendix R'))


def reg_block(row_ln, row_cells, text, ekeys):
    ver = LG.version_of(NEW)
    tag = '<!-- b780 (R390)(4)(f) ROW UPDATE, %s, EDITION [1] -->' % DATE
    L = [tag, '', '## Row update — %s (%s; b780, under the author\'s ruling `(R390)`(4)(f): the edition written beside its file, the copy of '
         'record; fold into its table at next hand edit)' % (DATE, RID), '',
         'Appended; **no row above is edited.** The edition is a new file beside its source; neither the source nor the file the row\'s File '
         'cell names is edited; the new cells are read from the edition\'s own head. **The copy of record from this block:** `%s` (%s). Bank: '
         'relay `data/b780_editions.json`. %s' % (NEW, ver, HALT), '',
         '| row | ID | File and Version cells as they stand | the source the edition is written from | the edition: version and file '
         '| the edition\'s title | the edition\'s version line |', '|:--|:--|:--|:--|:--|:--|:--|',
         '| `REGISTRY.md:%d` | %s | %s, %s | `%s` | %s (`%s`) | %s | `%s:%d` |' % (
             row_ln, RID, row_cells[2], row_cells[3], SRC, ver, NEW, LG.title_of(text).replace('|', '\\|'), NEW, LG.version_line(text, ver)),
         '', ekeys, '', tag, '', '*Appended by b780. No row above is edited. Nothing deposits.*']
    return NL.join(L)


def screened(text):
    import card as C
    sc = C.screens()
    fl = C.screen_lines(text.split(NL), sc)
    return sum(len(v) for v in fl.values()), sc['word_read']


def at(L, n, ph):
    return 1 <= n <= len(L) and ph in L[n - 1]


def run(mode):
    ctl = []

    def case(ok, words):
        ctl.append((bool(ok), words))

    case(os.path.normcase(os.path.abspath(K.PP)) == os.path.normcase(os.path.abspath(LG.K.PP)), 'the papers` place this act`s worklist names is '
         'the one the carried helpers read')
    p3b = open(os.path.join(RELAY, PART3), 'rb').read()
    case(LG.sha(p3b).startswith(PART3_SHA) and b'\r' not in p3b, 'part 3 at its delivered bytes (sha256 opening %s)' % PART3_SHA)
    P3 = p3b.decode('utf-8').split(NL)
    pp8 = LG.git('rev-parse', '--short=8', 'HEAD')[1].decode().strip()
    head = {f: LG.at_head(f) for f in LEDGERS}
    for f in LEDGERS:
        if head[f] is None or not head[f].endswith(NL) or '\r' in head[f]:
            LG.die('%s NOT READ AT HEAD, OR NOT ENDING WITH A NEWLINE, OR WITH A CARRIAGE RETURN' % f)
    case(all(open(os.path.join(K.PP, f), 'rb').read() == head[f].encode('utf-8') for f in LEDGERS), 'the three ledgers: each working file its '
         'blob at the papers` HEAD %s' % pp8)

    # ### the edition at HEAD, beside the editions bank
    eds = json.load(open(os.path.join(D, 'b780_editions.json'), encoding='utf-8'))
    pb = eds['papers'][0]
    text = LG.at_head(NEW)
    src = LG.at_head(SRC)
    case(text is not None and pb['edition'] == NEW and pb['source'] == SRC and LG.sha(text) == pb['comp_sha'] and len(text.encode('utf-8')) == pb['comp_bytes'],
         'the edition at the papers` HEAD equal to the editions bank`s composition (%d bytes, sha256 %s)' % (pb['comp_bytes'], pb['comp_sha'][:16]))
    case(src is not None and LG.sha(src) == pb['src_sha'], 'the source v6.1 at HEAD unchanged (sha256 %s)' % pb['src_sha'][:16])
    na = sum(1 for r in pb['rows'] if r.get('verdict') == 'APPLIED')
    case(na == pb['keys'] == 270 and not pb['returned'], 'the keys: %d of %d APPLIED, none returned' % (na, pb['keys']))

    # ### REGISTRY
    reg = head['REGISTRY.md']
    rows = LG.update_rows(reg)
    RL = reg.split(NL)
    if SRC not in rows:
        LG.die('NO ROW UPDATE NAMES %s' % SRC)
    ln, rid = rows[SRC]
    rc_ = LG.cells(RL[ln - 1])
    case(rc_ and rc_[0] == rid == RID, 'the row-update reader names v6.1 at REGISTRY :%d, row %s' % (ln, rid))
    ek = ('**Keys of part 2 applied:** %d of %d; the edition at part 2\'s sha256, opening %s (relay `data/b780_keys.txt`, '
          '`data/b780_editions.txt`).' % (na, pb['keys'], pb['comp_sha'][:16]))
    block = reg_block(ln, rc_, text, ek)
    reg_new = reg + NL + block + NL
    ur = LG.update_rows(reg_new)
    case(ur.get(NEW) == (ln, RID), 'the row-update reader on the composed REGISTRY names v7.0 at its row (%s :%s)' % (RID, (ur.get(NEW) or ('ABSENT',))[0]))
    case(NEW not in rows, 'PLANTED: REGISTRY at HEAD, without the block: the reader names no v7.0')
    ver = LG.version_of(NEW)
    case(ver == 'v7.0' and LG.version_line(text, ver) and LG.title_of(text), 'the edition`s title and version line read from its own head '
         '(%s at :%s)' % (ver, LG.version_line(text, ver)))

    # ### OPEN_TRAILS: the six fact items of [O], each read against the edition
    OTL = head['OPEN_TRAILS.md'].split(NL)
    TL = text.split(NL)
    SL, ML = LG.at_head(SPEC).split(NL), LG.at_head(INSTR).split(NL)
    G, R = LG.rel('data/b780_gate_APTS.txt').split(NL), LG.rel('data/b780_gate_read_APTS.txt').split(NL)
    C7, C8, C9 = (LG.rel('data/b77%d_closing.txt' % k).split(NL) for k in (7, 8, 9))
    case(P3[O_HEAD_LN - 1].startswith('---- [O] THE FACT ITEMS THIS ACT SERVES'), 'part 3 :%d is [O]`s head' % O_HEAD_LN)
    items = []
    for pl, otl, label, what in O_ITEMS:
        raw = P3[pl - 1]
        if otl:
            m = LG.O_ITEM.match(raw)
            if not m or int(m.group(1)) != otl:
                LG.die('part 3 :%d IS NOT THE FACT ITEM OF [O] AT OPEN_TRAILS :%d' % (pl, otl))
            words = m.group(2)
            ok_line = OTL[otl - 1].startswith('A FACT ITEM FOR THE NEXT EDITION OF %s' % SRC)
        else:
            words = raw.strip()
            ok_line = raw.startswith('  ') and not LG.O_ITEM.match(raw)
        items.append(dict(part3=pl, ot=otl, label=label, what=what, words=words, line_ok=ok_line, checks=[], read='', closed=None))
    case(all(x['line_ok'] for x in items), 'part 3 :23-:28, the six items of [O] in order, three at their OPEN_TRAILS lines, each line at HEAD a '
         'fact item for the monograph`s next edition (%s), three naming no line' % ', '.join(':%d' % x['ot'] for x in items if x['ot']))
    I1, I2, I3, I4, I5, I6 = items
    # [O] :23, OPEN_TRAILS :20455
    I1['checks'] = [(at(OTL, 20455, '9261578a'), 'OPEN_TRAILS :20455 names the map of 3 December by its sha256 opening 9261578a')]
    I1['read'] = ('the edition written at part 2\'s digest (relay `data/b780_editions.txt`); the map of 3 December is not set beside the edition '
                  'at this act, and no read of the seat\'s at the gate finds otherwise')
    # [O] :24, OPEN_TRAILS :20505
    I2['checks'] = [(at(OTL, 20505, '(:347 to :355)'), 'OPEN_TRAILS :20505 names b777`s closing :347 to :355'),
                    (at(C7, 347, 'THE LINES FOR THE MONOGRAPH`S NEXT EDITION'), 'b777`s closing :347 heads the lines for v7.0'),
                    (all(at(C7, n, 'FOR v7.0') for n in range(348, 355)) and at(C7, 355, 'FOR THE AUTHOR\'S READ'),
                     'b777`s closing :348-:354 each a line for v7.0, :355 a line for the author`s read'),
                    (all(at(R, n, '  [L%d] ' % k) for n, k in ((179, 1), (182, 2), (186, 3), (188, 4))), 'the gate read`s [L1] to [L4] at :179, '
                     ':182, :186, :188'),
                    (at(TL, 885, 'is constant in σ (*The Unconditional Surround of ξ*, §6)'), 'v7.0 :885 gives the Hadamard class constant '
                     'in σ beside the Surround`s §6')]
    I2['read'] = ('b777\'s closing :348 to :354, its seven lines for v7.0, each answered: :348, :350 and :351 by part 3\'s [L2] (v7.0 :1905 to '
                  ':1913), :349 by [L1], :353 by [L3] (v7.0 :2149), :354 by [L4] (v7.0 :1945), each as the seat read it at the gate (relay '
                  '`data/b780_gate_read_APTS.txt` :179 to :189), and :352, the pointer to the Surround\'s §6, by v7.0 :885; :355 is a line for '
                  'the author\'s read')
    # [O] :25, OPEN_TRAILS :20545
    c7_v7, c7_m = [x.strip() for x in TL[1910].split('|')][1:-1], [x.strip() for x in ML[230].split('|')][1:-1]
    t8 = [x.strip() for x in TL[1904].split('|')][1:-1]
    mathlib_ok = TL[2040].startswith(SL[148]) and TL[2040].endswith(NINE)
    mc_ok = at(R, 186, '[L3]') and at(TL, 2149, 'One of the seven kinds of structure in the specification of ξ')
    c7_differs = (len(c7_v7) >= 6 and c7_v7[0] == 'T8' and 'C₇' in c7_v7[1] and c7_v7[5] == 'ENCODES' and len(c7_m) >= 7 and c7_m[0] == 'C4'
                  and 'ENCODES-CONCLUSION for C₇' in c7_m[5])
    c6_differs = len(t8) >= 6 and 'DERIVES at the level of the model for C₆' in t8[5] and 'for C₆, at the level of its count of constraints' in c7_m[5]
    I3['checks'] = [(mathlib_ok, 'v7.0 :2041 opens with Spectral Inertness v3.1 :149 whole and ends with the sentence of b779`s (9)'),
                    (mc_ok, 'mechanism class: the gate read`s [L3] (:186), v7.0 :2149'),
                    (c7_differs, 'THE SEAT`S READ: v7.0 :1911 grades C₇ "%s"; the Instructions` row C4 (:231) reads "ENCODES-CONCLUSION for C₇, whose '
                     'contribution is defined constant in σ" (the gate`s ITEM 4)' % (c7_v7[5] if len(c7_v7) > 5 else '-')),
                    (c6_differs, 'THE SEAT`S READ: v7.0 :1905 reads "DERIVES at the level of the model for C₆"; row C4 reads "for C₆, at the level of '
                     'its count of constraints"')]
    I3['read'] = ('the Mathlib sentence borne out (v7.0 :2041 opens with Spectral Inertness v3.1 :149 whole); mechanism class borne out ([L3], '
                  'v7.0 :2149); the rows on the per-class statement read otherwise: v7.0\'s T8 grades C₇ ENCODES (:1905, :1911) where the '
                  'Instructions\' row C4 (:231) reads ENCODES-CONCLUSION, the gate\'s ITEM 4, and v7.0 :1905 reads "DERIVES at the level of the '
                  'model for C₆" where row C4 reads "for C₆, at the level of its count of constraints"')
    # [O] :26, b779's (9)
    I4['checks'] = [(at(C9, 602, NINE[:-1]), 'b779`s closing :602 carries the fact item of (9)'),
                    (TL[2040].endswith(NINE), 'v7.0 :2041 ends with the sentence of (9) word for word'),
                    (OTL[20566].startswith('A FACT ITEM FOR THE NEXT EDITION OF %s' % SPEC) and '[H4]' in OTL[20566],
                     'OPEN_TRAILS :20567, [H4], at Spectral Inertness` next edition')]
    I4['read'] = 'v7.0 :2041 holds the sentence of (9) word for word; for Spectral Inertness the item is carried by [H4] (OPEN_TRAILS :20567)'
    # [O] :27, b778's closing :290
    I5['checks'] = [(at(C8, 290, 'NOTE on the monograph`s row K5'), 'b778`s closing :290, the builder`s NOTE on row K5'),
                    (TL[1884].startswith('| K5 |') and 'the premise at :21' in TL[1884], 'v7.0 :1885, row K5, gives "the premise at :21"'),
                    (at(G, 201, 'ConservationBridge.ConservationHypothesis') and at(G, 201, 'Bridge/ConservationBridge.lean :21'),
                     'the gate`s report :201 reads the premise at Bridge/ConservationBridge.lean :21'),
                    (sum(l.count('NOTE') for l in G) == 0, 'the gate`s report prints no NOTE')]
    I5['read'] = ('v7.0 :1885, row K5, gives its premise at :21, and the gate\'s report reads the premise (`ConservationBridge.ConservationHypothesis`) '
                  'at that line (relay `data/b780_gate_APTS.txt` :201), printing no NOTE')
    # [O] :28, b779's closing :532
    I6['checks'] = [(at(C9, 532, 'Appendix R sets these out'), 'b779`s closing :532, the Third`s :128'),
                    (TL[1752] == '## Appendix R: Readings' and TL[1756].startswith('### R1.') and TL[1766].startswith('### R2.') and TL[1772].startswith('### R3.'),
                     'v7.0 :1753 Appendix R, R1 :1757, R2 :1767, R3 :1773'),
                    (at(R, 196, '## (9) THE THIRD IDENTITY ELEMENT`S POINTER') or at(R, 196, "## (9) THE THIRD IDENTITY ELEMENT'S POINTER"),
                     'the gate read`s (9) at :196')]
    I6['read'] = ('v7.0 :1753 holds Appendix R, its entries R1 (the quarter turn and spin, :1757), R2 (the argument π/4, :1767) and R3 (the '
                  'Alexander polynomial beside the functional equation, :1773), the three readings the Third\'s :128 names (relay '
                  '`data/b780_gate_read_APTS.txt` :196 to :201)')
    case(not (TL[1753] == '## Appendix R: Readings') and not TL[2041].endswith(NINE), 'PLANTED: Appendix R and the sentence of (9) a line off refused')
    for x in items:
        x['closed'] = x is not I3
    case(all(ok for x in items for ok, _w in x['checks']), 'EACH ITEM READ AGAINST THE EDITION AS THE BANK GIVES IT: %d checks' % sum(
        len(x['checks']) for x in items))
    case([x['closed'] for x in items] == [True, True, False, True, True, True], '[O]: FIVE CLOSED, ONE STANDING (:20545, read otherwise in part)')
    n_ot = len(OTL) - 1
    ot_head = ('**Dated head, %s, b780, `(R390)`(4)(f) and (9), with the edition written, A Place to Stand v7.0 (the papers\' %s): its lines for '
               'OPEN_TRAILS**, appended at the end of the file (its last line :%d), so that no line before them moves: each fact item of part '
               '3\'s block [O] closed by one line in the block\'s words, the edition being written, where the seat\'s read of the edition bears '
               'it out; the item at :20545 stands, read otherwise in part, its read printed in relay `data/b780_ledgers.txt` and the closing.' % (
                   DATE, pp8, n_ot))

    def oline(x):
        w = x['words'] if x['words'].endswith('.') else x['words'] + '.'
        name = 'THE FACT ITEM AT OPEN_TRAILS :%d' % x['ot'] if x['ot'] else x['label']
        return ('%s CLOSED at b780 under `(R390)`(4)(f), in the words of part 3\'s block [O] (relay `data/b780_texts.txt` :%d): %s The '
                'edition: `%s` (v7.0, the papers\' %s), written by part 2\'s %d keys, no key\'s item field citing the item; the seat\'s read: '
                '%s. %s' % (name, x['part3'], w, NEW, pp8, pb['keys'], x['read'], HALT))
    ot_lines = [ot_head] + [oline(x) for x in items if x['closed']]
    added_ot = (NL + NL).join(ot_lines)
    ot_new = head['OPEN_TRAILS.md'] + NL + added_ot + NL
    r0, r1 = dict(O.read(OTL)), dict(O.read(ot_new.split(NL)))
    s0 = {n: (o['status'], o['decided_at'], o['entry']) for n, o in r0.items()}
    s1 = {n: (o['status'], o['decided_at'], o['entry']) for n, o in r1.items()}
    case(s1 == s0, 'THE ROSTER UNCHANGED: %d orders, %d OPEN at HEAD and composed' % (len(s0), sum(1 for v in s0.values() if v[0] == 'OPEN')))
    case(not O.NAME.findall(added_ot), 'no order named in the added OPEN_TRAILS lines')
    case(':20545 CLOSED' not in added_ot and 'OPEN_TRAILS :20545 CLOSED' not in added_ot, 'no line closes the item at :20545')

    # ### ERRATA: the deposited edition its own section names
    secs = [i for i, l in enumerate(TL, 1) if l.strip() == DEP_SECTION]
    dm = [(j, DEP_RX.match(TL[j - 1])) for j in range(secs[0] + 1, min(secs[0] + 6, len(TL)) + 1) if DEP_RX.match(TL[j - 1])] if secs else []
    case(len(secs) == 1 and len(dm) == 1, 'v7.0`s own section "For readers of the deposited edition" once (:%s), its opening naming the deposited '
         'edition once (:%s)' % (secs[0] if secs else '-', dm[0][0] if dm else '-'))
    dj, dmm = dm[0] if dm else (None, None)
    dver, dwhen = (dmm.group(2), dmm.group(1)) if dmm else (None, None)
    case(dver == 'v5.10.2' and ('ms %s' % dver) in RL[ln - 1], 'REGISTRY row %s (:%d) gives the same version, "ms %s"' % (RID, ln, dver))
    case(not DEP_RX.match('This section is for a reader of the edition deposited in July 2026.'), 'PLANTED: an opening naming no version refused')
    er_line = ('**Dated line (%s, b780, `(R390)`(4)(f)) — A PLACE TO STAND v7.0: ITS DEPOSITED EDITION IS %s.** A Place to Stand v7.0 (`%s`, the '
               'papers\' %s) is written by part 2\'s keys of `(R390)`; its deposited edition is %s, deposited in %s, the one its own section "For '
               'readers of the deposited edition" names (`%s:%d`), and REGISTRY row %s gives that version (`REGISTRY.md:%d`). %s No entry is filed '
               'by this line.' % (DATE, dver, NEW, pp8, dver, dwhen, NEW, dj or 0, RID, ln, HALT))
    er_new = head['ERRATA.md'] + NL + er_line + NL

    # ### the ledgers: prefix, identifiers, backticks, possessives, row IDs, host forms, screens
    new = {'REGISTRY.md': reg_new, 'OPEN_TRAILS.md': ot_new, 'ERRATA.md': er_new}
    I = KT.ids()
    for f in LEDGERS:
        add = new[f][len(head[f]):]
        case(new[f].encode('utf-8').startswith(head[f].encode('utf-8')), '%s: its HEAD bytes a prefix of the composed bytes (%d -> %d)' % (
            f, len(head[f].encode('utf-8')), len(new[f].encode('utf-8'))))
        case(KT.idvec(head[f], I) == KT.idvec(new[f], I), '%s: identifiers not risen' % f)
        odd = [i for i, l in enumerate(add.split(NL), 1) if l.count('`') % 2]
        case(not odd, '%s: every added line carries its backticks in pairs%s' % (f, (' ; ODD ' + str(odd)) if odd else ''))
        pz = LG.POSSESSIVE.findall(add)
        case(not pz, '%s: no backtick possessive in the added lines%s' % (f, (' ; ' + str(pz[:6])) if pz else ''))
        rf = RI.refusals(head[f], new[f])
        case(not rf, '%s: no ledger row whose ID the file already holds%s' % (f, (' ; ' + str(rf)) if rf else ''))
        case(HM.count(add) == 0, '%s: host forms in the added lines %d' % (f, HM.count(add)))
        sn, wr = screened(add)
        case(sn == 0 and wr == 'READ', '%s: the card`s screens over the added lines %d ; the [Q] word %s' % (f, sn, wr))
        twice = [l for l in add.split(NL) if len(l) > 60 and not l.startswith('| row | ID |') and head[f].count(l)]
        case(not twice, '%s: no added line already at HEAD%s' % (f, (' ; ' + str(len(twice))) if twice else ''))
    named = set(re.findall(r'`((?:day1|phase1\.5|phase2)/[^`\s]+\.md)`', NL.join(new[f][len(head[f]):] for f in LEDGERS)))
    case(NEW in named and named <= {NEW, SRC, 'day1/A_Place_to_Stand.md'}, 'the paper files the added lines name: %s' % ', '.join(sorted(named)))
    case(I and len(I) >= 4, 'the identifiers read: %d (never printed)' % len(I))

    good = sum(1 for ok, _w in ctl if ok)
    W = ['b780 -- (R390)(4)(f) AND (9): THE LEDGERS` LINES FOR THE ONE EDITION WRITTEN, A PLACE TO STAND v7.0, by tools/b780_ledgers.py %s '
         '(%s); the papers` HEAD %s' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), pp8), '',
         '### No paragraph of a paper printed; cells and short phrases named by line. Each ledger appended at its end, its HEAD bytes a prefix',
         '### of its new bytes. v7.0 stays out of the gated repository at this act by the author`s word at the halt; v6.1 inside.', '',
         '## REGISTRY: ONE BLOCK, ROW %s (:%d), THE COPY OF RECORD %s (%s)' % (RID, ln, NEW, ver),
         '', '## [O], THE SIX FACT ITEMS (part 3 :23-:28), EACH READ AGAINST THE EDITION']
    for x in items:
        W.append('  part 3 :%d, %s (%s) -- %s' % (x['part3'], ':%d' % x['ot'] if x['ot'] else x['label'].replace("'", '`'), x['what'],
                                                  'CLOSED BY ONE LINE OF OPEN_TRAILS' if x['closed'] else 'STANDS, READ OTHERWISE IN PART; NO LINE'))
        W.append('    the seat`s read: %s' % x['read'].replace("'", '`'))
        W += ['    %s %s' % ('AS READ' if ok else 'NOT AS READ', w) for ok, w in x['checks']]
    W += ['', '## ERRATA: ONE LINE -- the deposited edition %s, deposited in %s, named at %s :%s ; REGISTRY :%d the same' % (dver, dwhen, NEW, dj, ln)]
    W += ['', '## THE LINES ADDED: REGISTRY 1 BLOCK ; OPEN_TRAILS %d (the head 1, fact items closed %d) ; ERRATA 1' % (
        len(ot_lines), sum(1 for x in items if x['closed']))]
    W += ['', '## THE CONTROLS'] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    verdict = ('### ### **LEDGERS: REGISTRY BLOCK 1, NAMING v7.0 THE COPY OF RECORD ; [O] 6: CLOSED %d, STANDING %d (:20545, READ OTHERWISE IN '
               'PART) ; OPEN_TRAILS LINES %d ; ERRATA 1, THE DEPOSITED EDITION %s ; EACH LEDGER A PREFIX ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
                   sum(1 for x in items if x['closed']), sum(1 for x in items if not x['closed']), len(ot_lines), dver, good, len(ctl),
                   'WRITTEN' if mode == 'write' else 'DRY'))
    W += ['', verdict]
    out = NL.join(W)
    print(out)
    if mode == 'dry' and '--lines' in sys.argv:
        for f in LEDGERS:
            print('\n## THE ADDED TEXT OF %s' % f)
            print(new[f][len(head[f]):])
    if good != len(ctl):
        LG.die('A CONTROL NOT AS WANTED')
    if mode != 'write':
        return 0
    if HM.count(out) or sum(out.lower().count(x.lower()) for x in I):
        LG.die('A HOST FORM OR AN IDENTIFIER IN THE BANK')
    for p in (BANK_TXT, BANK_JSON):
        if os.path.exists(p):
            LG.die('%s STANDS' % os.path.basename(p))
    for f in LEDGERS:
        if open(os.path.join(K.PP, f), 'rb').read() != head[f].encode('utf-8'):
            LG.die('THE WORKING FILE %s IS NOT ITS HEAD BLOB' % f)
    for f in LEDGERS:
        with open(os.path.join(K.PP, f), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(new[f])
    back = {f: open(os.path.join(K.PP, f), 'rb').read() == new[f].encode('utf-8') for f in LEDGERS}
    print('READ BACK: ' + ' ; '.join('%s %s' % (f, 'EQUAL' if back[f] else 'DIFFERS') for f in LEDGERS))
    if not all(back.values()):
        sys.exit('### A LEDGER READ BACK DIFFERS')
    J = dict(act=ACT, at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), pp_head=LG.git('rev-parse', 'HEAD')[1].decode().strip(),
             ledgers={f: dict(old_bytes=len(head[f].encode('utf-8')), new_bytes=len(new[f].encode('utf-8')), sha=LG.sha(new[f])) for f in LEDGERS},
             registry=dict(row=ln, id=RID, copy_of_record=NEW, version=ver),
             o_items=[dict(part3=x['part3'], ot=x['ot'], label=x['label'], closed=x['closed'], read=x['read'],
                           checks=[dict(ok=ok, words=w) for ok, w in x['checks']]) for x in items],
             errata=dict(deposited=dver, line=dj, registry_row=ln), controls=[dict(ok=ok, words=w) for ok, w in ctl], verdict=verdict)
    with open(BANK_TXT, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(out + NL)
    with open(BANK_JSON, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(json.dumps(J, ensure_ascii=False, indent=1) + NL)
    print('written REGISTRY.md, OPEN_TRAILS.md and ERRATA.md in the papers` working copy ; data/b780_ledgers.txt ; data/b780_ledgers.json')
    return 0


def main(argv):
    if argv[:1] == ['dry']:
        return run('dry')
    if argv[:1] == ['write']:
        return run('write')
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
