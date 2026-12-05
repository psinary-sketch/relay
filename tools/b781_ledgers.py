# -*- coding: utf-8 -*-
"""tools/b781_ledgers.py -- b781, (R391)(5)(f): THE LEDGERS' LINES FOR THE ONE EDITION WRITTEN, A PLACE TO STAND v7.1.

tools/b780_ledgers.py's route for one edition under this act's name: the helpers read from tools/b779_ledgers.py as committed (cells,
update_rows, title_of, version_line, the possessive screen), its REGISTRY block in the form b780 wrote, its prefix controls.

  dry     compose every line in memory from the papers' HEAD, run the controls, print; nothing written ('--lines' prints the added text)
  write   the same, then append to the papers' working files REGISTRY.md and ERRATA.md (each the HEAD text with lines appended, its old
          bytes a prefix of its new), read each back, and bank data/b781_ledgers.txt and .json (mode x)

WHAT IS COMPOSED ((R391)(5)(f): "one REGISTRY block for the edition in the form b780 wrote; one ERRATA line for the grade word and the
pointer, in the form b780 wrote"):
  REGISTRY     one block in b780's form, its row found by the row-update reader from the source's file (day1/A_Place_to_Stand_v7_0.md, row
               d1-1), its cells read from the row as it stands and from the edition's own head, naming the new file as the copy of record in
               the papers' repository, and a line beneath naming its keys by count; the block says the edition goes to the gate of (6) at
               this act, v6.1 inside till an edition enters by that clause.
  ERRATA       one line: the grade word of the seventh class and of the pairing of classes (rows T8 and I5), ENCODES in v7.0 and in v6.1,
               ENCODES-CONCLUSION in v7.1 with the word defined at the head of its Correspondence ([O4], the author's word [W5]); and the
               pointer of section 20.1, to section 5 of the Epstein paper in v7.0, to section 1 in v7.1 ([O5]). Every line it cites is a
               control of this tool, read at the papers' HEAD.
  The fact items of (8) and (4)(g) go to OPEN_TRAILS by their own tool at Component 5 (the ferry's order); this tool writes none.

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
import b781_worklist as K          # noqa: E402
import b781_keys as KT             # noqa: E402
import b779_ledgers as LG          # noqa: E402
import rowid as RI                 # noqa: E402
import hostmask as HM              # noqa: E402

NL = '\n'
ACT, DATE = 'b781', '2026-12-05'
PARTS = (('data/b781_keys.txt', 'a89a0ce1ce0cac01'), ('data/b781_texts.txt', 'ea62b74058b154ec'))
LEDGERS = ('REGISTRY.md', 'ERRATA.md')
BANK_TXT, BANK_JSON = os.path.join(D, 'b781_ledgers.txt'), os.path.join(D, 'b781_ledgers.json')
SRC, NEW, RID = 'day1/A_Place_to_Stand_v7_0.md', 'day1/A_Place_to_Stand_v7_1.md', 'd1-1'
INSIDE, BARE = 'day1/A_Place_to_Stand_v6_1.md', 'day1/A_Place_to_Stand.md'
N_KEYS = 9
GATE = ('The edition goes to the gate of `(R391)`(6) at this act; v6.1 stays inside the gated repository till an edition enters it by that '
        'clause, and v7.0 did not enter it (relay `data/b780_closing.txt` :468).')
# ### the rows of the grade word: (line, row, the grade cell, 'eq' the cell itself or 'end' the cell's ending), each edition at the papers' HEAD
ROWS_V70 = ((1905, 'T8', 'ENCODES for C₇', 'end'), (1911, 'T8', 'ENCODES', 'eq'), (1926, 'I5', 'ENCODES', 'eq'), (1927, 'I5', 'ENCODES', 'eq'))
ROWS_V71 = ((1905, 'T8', 'ENCODES-CONCLUSION for C₇', 'end'), (1911, 'T8', 'ENCODES-CONCLUSION', 'eq'),
            (1927, 'I5', 'ENCODES-CONCLUSION', 'eq'), (1928, 'I5', 'ENCODES-CONCLUSION', 'eq'))
ROWS_V61 = ((1920, 'T8', 'ENCODES for C₇', 'end'), (1926, 'T8', 'ENCODES', 'eq'), (1941, 'I5', 'ENCODES', 'eq'), (1942, 'I5', 'ENCODES', 'eq'))
DEF_LN, PTR_LN, EXTRA_LN = 1873, 1130, 1912
PTR = 'Discriminant −23*, §%d).'
PLAIN = re.compile(r'\bENCODES\b(?!-)')


def reg_block(row_ln, row_cells, text, ekeys):
    ver = LG.version_of(NEW)
    tag = '<!-- b781 (R391)(5)(f) ROW UPDATE, %s, EDITION [1] -->' % DATE
    L = [tag, '', '## Row update — %s (%s; b781, under the author\'s ruling `(R391)`(5)(f): the edition written beside its file, the copy of '
         'record; fold into its table at next hand edit)' % (DATE, RID), '',
         'Appended; **no row above is edited.** The edition is a new file beside its source; neither the source, nor v6.1, nor the file the '
         'row\'s File cell names is edited; the new cells are read from the edition\'s own head. **The copy of record from this block:** `%s` '
         '(%s). Bank: relay `data/b781_editions.json`. %s' % (NEW, ver, GATE), '',
         '| row | ID | File and Version cells as they stand | the source the edition is written from | the edition: version and file '
         '| the edition\'s title | the edition\'s version line |', '|:--|:--|:--|:--|:--|:--|:--|',
         '| `REGISTRY.md:%d` | %s | %s, %s | `%s` | %s (`%s`) | %s | `%s:%d` |' % (
             row_ln, RID, row_cells[2], row_cells[3], SRC, ver, NEW, LG.title_of(text).replace('|', '\\|'), NEW, LG.version_line(text, ver)),
         '', ekeys, '', tag, '', '*Appended by b781. No row above is edited. Nothing deposits.*']
    return NL.join(L)


def screened(text):
    import card as C
    sc = C.screens()
    fl = C.screen_lines(text.split(NL), sc)
    return sum(len(v) for v in fl.values()), sc['word_read']


def rows_ok(L, spec):
    """each (line, row, grade, how) of spec read in L: the row's first cell and its grade cell (the sixth) as spec gives them"""
    out = []
    for n, row, g, how in spec:
        c = LG.cells(L[n - 1]) if 1 <= n <= len(L) else []
        ok = len(c) > 5 and c[0] == row and (c[5] == g if how == 'eq' else c[5].endswith(g))
        out.append((n, ok))
    return all(ok for _n, ok in out), out


def run(mode):
    ctl = []

    def case(ok, words):
        ctl.append((bool(ok), words))

    case(os.path.normcase(os.path.abspath(K.PP)) == os.path.normcase(os.path.abspath(LG.K.PP)), 'the papers` place this act`s worklist names is '
         'the one the carried helpers read')
    for p, want in PARTS:
        b = open(os.path.join(RELAY, p), 'rb').read()
        case(LG.sha(b).startswith(want) and b'\r' not in b, '%s at its delivered bytes (sha256 opening %s)' % (p, want))
    pp8 = LG.git('rev-parse', '--short=8', 'HEAD')[1].decode().strip()
    head = {f: LG.at_head(f) for f in LEDGERS}
    for f in LEDGERS:
        if head[f] is None or not head[f].endswith(NL) or '\r' in head[f]:
            LG.die('%s NOT READ AT HEAD, OR NOT ENDING WITH A NEWLINE, OR WITH A CARRIAGE RETURN' % f)
    case(all(open(os.path.join(K.PP, f), 'rb').read() == head[f].encode('utf-8') for f in LEDGERS), 'the two ledgers: each working file its '
         'blob at the papers` HEAD %s' % pp8)

    # ### the edition at HEAD, beside the editions bank
    eds = json.load(open(os.path.join(D, 'b781_editions.json'), encoding='utf-8'))
    pb = eds['papers'][0]
    text, src, ins = LG.at_head(NEW), LG.at_head(SRC), LG.at_head(INSIDE)
    case(text is not None and pb['edition'] == NEW and pb['source'] == SRC and LG.sha(text) == pb['comp_sha'] and len(text.encode('utf-8')) == pb['comp_bytes'],
         'the edition at the papers` HEAD equal to the editions bank`s composition (%d bytes, sha256 %s)' % (pb['comp_bytes'], pb['comp_sha'][:16]))
    case(src is not None and LG.sha(src) == pb['src_sha'], 'the source v7.0 at HEAD unchanged (sha256 %s)' % pb['src_sha'][:16])
    case(ins is not None and LG.at_head(INSIDE, 'HEAD~1') == ins and LG.at_head(BARE, 'HEAD~1') == LG.at_head(BARE),
         'v6.1 and the file with no version in its name the same at HEAD as before the edition`s commit')
    na = sum(1 for r in pb['rows'] if r.get('verdict') == 'APPLIED')
    case(na == pb['keys'] == N_KEYS and not pb['returned'], 'the keys: %d of %d APPLIED, none returned' % (na, pb['keys']))

    # ### REGISTRY
    reg = head['REGISTRY.md']
    rows = LG.update_rows(reg)
    RL = reg.split(NL)
    if SRC not in rows:
        LG.die('NO ROW UPDATE NAMES %s' % SRC)
    ln, rid = rows[SRC]
    rc_ = LG.cells(RL[ln - 1])
    case(rc_ and rc_[0] == rid == RID, 'the row-update reader names v7.0 at REGISTRY :%d, row %s' % (ln, rid))
    ek = ('**Keys of part 2 applied:** %d of %d, mending the five items b780\'s closing carries to the edition and setting its version; the '
          'edition at part 2\'s sha256, opening %s (relay `data/b781_keys.txt`, `data/b781_editions.txt`).' % (na, pb['keys'], pb['comp_sha'][:16]))
    block = reg_block(ln, rc_, text, ek)
    reg_new = reg + NL + block + NL
    ur = LG.update_rows(reg_new)
    case(ur.get(NEW) == (ln, RID), 'the row-update reader on the composed REGISTRY names v7.1 at its row (%s :%s)' % (RID, (ur.get(NEW) or ('ABSENT',))[0]))
    case(NEW not in rows, 'PLANTED: REGISTRY at HEAD, without the block: the reader names no v7.1')
    ver = LG.version_of(NEW)
    case(ver == 'v7.1' and LG.version_line(text, ver) and LG.title_of(text), 'the edition`s title and version line read from its own head '
         '(%s at :%s)' % (ver, LG.version_line(text, ver)))

    # ### ERRATA: the grade word and the pointer, each line cited read at HEAD
    TL, SL, IL = text.split(NL), src.split(NL), ins.split(NL)
    g70, r70 = rows_ok(SL, ROWS_V70)
    g71, r71 = rows_ok(TL, ROWS_V71)
    g61, r61 = rows_ok(IL, ROWS_V61)
    case(g70, 'v7.0 grades ENCODES at T8 and I5: %s' % ', '.join(':%d %s' % (n, 'AS READ' if ok else 'NOT AS READ') for n, ok in r70))
    case(g71, 'v7.1 grades ENCODES-CONCLUSION at the same rows: %s' % ', '.join(':%d %s' % (n, 'AS READ' if ok else 'NOT AS READ') for n, ok in r71))
    case(g61, 'v6.1, inside the gated repository, grades ENCODES at T8 and I5: %s' % ', '.join(':%d %s' % (n, 'AS READ' if ok else 'NOT AS READ') for n, ok in r61))
    planted = list(TL)
    planted[1910] = planted[1910].replace('| ENCODES-CONCLUSION |', '| ENCODES |')
    case(planted[1910] != TL[1910] and not rows_ok(planted, ROWS_V71)[0], 'PLANTED: v7.1 with :1911 graded ENCODES refused')
    case('named; ENCODES-CONCLUSION, the conclusion' in TL[DEF_LN - 1] and 'named; ENCODES, the conclusion' in SL[DEF_LN - 1],
         'the head of the Correspondence (:%d): v7.1 defines ENCODES-CONCLUSION where v7.0 defined ENCODES' % DEF_LN)
    xc = LG.cells(TL[EXTRA_LN - 1])
    case(len(xc) > 5 and xc[0] == 'T8' and 'Voice7Witness.hadamard_does_not_enforce_online' in xc[2] and 'Kernel/Voice7Witness.lean' in xc[4]
         and ':136' in xc[4] and xc[5] == 'DERIVES of a model statement', 'v7.1 :%d, the row taken under T8: Voice7Witness.hadamard_does_not_enforce_online, '
         'Kernel/Voice7Witness.lean :136, DERIVES of a model statement' % EXTRA_LN)
    case((PTR % 1) in TL[PTR_LN - 1] and (PTR % 5) in SL[PTR_LN - 1] and (PTR % 5) not in ins and (PTR % 1) not in TL[PTR_LN - 1].replace(PTR % 1, '', 1),
         'section 20.1`s pointer (:%d): section 1 in v7.1, section 5 in v7.0, no pointer to section 5 in v6.1' % PTR_LN)
    plain71 = [i for i, l in enumerate(TL, 1) if PLAIN.search(l)]
    er_line = ('**Dated line (%s, b781, `(R391)`(5)(f)) — A PLACE TO STAND v7.1: THE GRADE WORD OF THE SEVENTH CLASS AND OF THE PAIRING OF CLASSES, '
               'AND THE POINTER OF SECTION 20.1.** A Place to Stand v7.1 (`%s`, the papers\' %s) is written by part 2\'s keys of `(R391)`. It '
               'grades the seventh class and the pairing of classes ENCODES-CONCLUSION, the word its Correspondence defines at its head (`%s:%d`), '
               'in rows T8 (`%s:%d`, `:%d`) and I5 (`:%d`, `:%d`), by the author\'s word of 5 December, and takes one row more under T8 (`:%d`); '
               'v7.0 graded them ENCODES (`%s:%d`, `:%d`, `:%d`, `:%d`), as does v6.1, the edition inside the gated repository (`%s:%d`, `:%d`, '
               '`:%d`, `:%d`). Its section 20.1 points to section 1 of *The Epstein Control Object at Discriminant −23* (`%s:%d`), where the '
               'passage stands; v7.0 pointed to section 5 (`%s:%d`), and v6.1 holds no such pointer. %s No entry is filed by this line.' % (
                   DATE, NEW, pp8, NEW, DEF_LN, NEW, ROWS_V71[0][0], ROWS_V71[1][0], ROWS_V71[2][0], ROWS_V71[3][0], EXTRA_LN,
                   SRC, ROWS_V70[0][0], ROWS_V70[1][0], ROWS_V70[2][0], ROWS_V70[3][0],
                   INSIDE, ROWS_V61[0][0], ROWS_V61[1][0], ROWS_V61[2][0], ROWS_V61[3][0], NEW, PTR_LN, SRC, PTR_LN, GATE))
    er_new = head['ERRATA.md'] + NL + er_line + NL

    # ### the ledgers: prefix, identifiers, backticks, possessives, row IDs, host forms, screens
    new = {'REGISTRY.md': reg_new, 'ERRATA.md': er_new}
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
    named = set(re.findall(r'`((?:day1|phase1\.5|phase2)/[^`\s:]+\.md)', NL.join(new[f][len(head[f]):] for f in LEDGERS)))
    case(NEW in named and named <= {NEW, SRC, INSIDE, BARE}, 'the paper files the added lines name: %s' % ', '.join(sorted(named)))
    case(I and len(I) >= 4, 'the identifiers read: %d (never printed)' % len(I))

    good = sum(1 for ok, _w in ctl if ok)
    W = ['b781 -- (R391)(5)(f): THE LEDGERS` LINES FOR THE ONE EDITION WRITTEN, A PLACE TO STAND v7.1, by tools/b781_ledgers.py %s '
         '(%s); the papers` HEAD %s' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), pp8), '',
         '### No paragraph of a paper printed; cells and short phrases named by line. Each ledger appended at its end, its HEAD bytes a prefix',
         '### of its new bytes. v7.1 goes to the gate of (6) at this act; v6.1 inside. The fact items go to OPEN_TRAILS at Component 5.', '',
         '## REGISTRY: ONE BLOCK, ROW %s (:%d), THE COPY OF RECORD %s (%s)' % (RID, ln, NEW, ver), '',
         '## ERRATA: ONE LINE, THE GRADE WORD (T8 AND I5) AND THE POINTER OF SECTION 20.1',
         '  v7.1 %s ; v7.0 %s ; v6.1 %s ; the definition :%d ; the row taken :%d ; the pointer :%d' % (
             ', '.join(':%d' % n for n, _ok in r71), ', '.join(':%d' % n for n, _ok in r70), ', '.join(':%d' % n for n, _ok in r61), DEF_LN, EXTRA_LN, PTR_LN),
         '  THE SEAT`S READ, NO CONTROL: the grade word ENCODES alone (not followed by a hyphen) stands in v7.1 at %d line(s)%s' % (
             len(plain71), (': ' + ', '.join(':%d' % i for i in plain71[:40])) if plain71 else '')]
    W += ['', '## THE LINES ADDED: REGISTRY 1 BLOCK ; ERRATA 1']
    W += ['', '## THE CONTROLS'] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    verdict = ('### ### **LEDGERS: REGISTRY BLOCK 1, NAMING v7.1 THE COPY OF RECORD ; ERRATA 1, THE GRADE WORD AND THE POINTER ; EACH LEDGER A PREFIX ; '
               'CONTROLS %d OF %d AS WANTED ; %s.**' % (good, len(ctl), 'WRITTEN' if mode == 'write' else 'DRY'))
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
             errata=dict(rows_v71=[n for n, _ok in r71], rows_v70=[n for n, _ok in r70], rows_v61=[n for n, _ok in r61], definition=DEF_LN,
                         row_taken=EXTRA_LN, pointer=PTR_LN, plain_encodes_v71=plain71),
             controls=[dict(ok=ok, words=w) for ok, w in ctl], verdict=verdict)
    with open(BANK_TXT, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(out + NL)
    with open(BANK_JSON, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(json.dumps(J, ensure_ascii=False, indent=1) + NL)
    print('written REGISTRY.md and ERRATA.md in the papers` working copy ; data/b781_ledgers.txt ; data/b781_ledgers.json')
    return 0


def main(argv):
    if argv[:1] == ['dry']:
        return run('dry')
    if argv[:1] == ['write']:
        return run('write')
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
