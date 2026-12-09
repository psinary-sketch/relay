# -*- coding: utf-8 -*-
"""tools/b788_registry.py -- b788, (R398)(5)(f) AND (i): ONE REGISTRY BLOCK FOR EACH EDITION WRITTEN, AS b786 WROTE THEM, AND THE TWO TITLES.

tools/b786_registry.py under this act's name for the seven editions ((R398)(2)(o)), written from b786's copy at the relay's HEAD by scratch
mk_reg788.py: the helpers read from tools/b779_ledgers.py as committed (cells, update_rows, title_of, version_line, version_of, the possessive
screen). (R398)(5)(f) names no ERRATA line, so none is composed.

  dry     every control; the blocks composed and not written (--lines prints the added text)
  write   the same, then append to the papers' working REGISTRY.md (the HEAD text with the seven blocks and the titles' block appended in (5)'s
          order, its old bytes a prefix of its new), read it back, and bank data/b788_registry.txt and .json (mode x)

WHAT IS COMPOSED: for each edition data/b788_editions.json names as written, one block in b786's form, its row found by the row-update
reader at the papers' HEAD (the row whose last update names the source, b786's edition), the edition's title and version line read from its
own head. (5)(i): the blocks of The Epstein Control Object and Which Structure Confines the Zeros? carry the title at the edition's head, the
control paper's with its former title beside it (the edition's own *Formerly* line, and the source's head); and one block more, appended
after the seven, takes a row for each of the two in the form of the rows of RATIFIED PUBLIC TITLES (REGISTRY :638, its table :648), each
resting on [W7] (relay data/b788_author_words.txt :9). Each block says the edition goes to the gate of (6) at this act, its source the copy
inside the gated repository since b786.

The blocks are dated 2026-12-09, the date of part 2's version lines and the act's. No git write; nothing fetched; no paper's file edited; no
line of REGISTRY above its end changed.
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
import b788_worklist as K          # noqa: E402
import b788_keys as KT             # noqa: E402
import b779_ledgers as LG          # noqa: E402
import rowid as RI                 # noqa: E402
import hostmask as HM              # noqa: E402

NL = '\n'
ACT, DATE = 'b788', '2026-12-09'
PARTS = (('data/b788_keys.txt', '9d58f3e70168b581'), ('data/b788_texts.txt', '1ad8821b10208cc4'))
REG = 'REGISTRY.md'
BANK_TXT, BANK_JSON = os.path.join(D, 'b788_registry.txt'), os.path.join(D, 'b788_registry.json')
# ### (5)'s order: (source, edition, the row's ID as REGISTRY's row-update reader names it at the papers' HEAD; a control reads each again)
EDS = (('phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_v1_3.md', 'phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_v1_4.md', '1.5c-24'),
       ('day1/Which_Structure_Confines_v3_1_2.md', 'day1/Which_Structure_Confines_v3_1_3.md', 'd1-3'),
       ('phase1.5/proofs/THE_RESIDUE_OF_RH_v2_6.md', 'phase1.5/proofs/THE_RESIDUE_OF_RH_v2_7.md', '1.5a-8'),
       ('phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_6.md', 'phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_7.md', '1.5a-5'),
       ('day1/Seven_Mechanism_Classes_v5_1.md', 'day1/Seven_Mechanism_Classes_v5_2.md', 'd1-5'),
       ('day1/Exhaustive_Enumeration_v3_2.md', 'day1/Exhaustive_Enumeration_v3_3.md', 'd1-2'),
       ('day1/A_Place_to_Stand_v7_2.md', 'day1/A_Place_to_Stand_v7_3.md', 'd1-1'))
VERS = ('v1.4', 'v3.1.3', 'v2.7', 'v1.7', 'v5.2', 'v3.3', 'v7.3')
# ### (5)(f): the six files with no version in their names beside the sources (The Epstein Control Object has none); the keys tool's KEEP
KEEP = KT.KEEP
N_KEYS = (4, 13, 6, 6, 15, 6, 56)
GATE = ('The edition goes to the gate of `(R398)`(6) at this act; its source is the copy inside the gated repository since b786, and the edition '
        'enters there in its place by that clause alone, on the author\'s word.')
TITLED = (1, 2)   # ### (5)(i): the blocks of the control paper and of Which Structure Confines the Zeros?
TTAG = '<!-- b788 (R398)(5)(i) TITLES, %s -->' % DATE
TFOOT = '*Appended by b788 under (R398)(5)(i). No row above is edited.*'


def reg_block(n, src, new, rid, row_ln, row_cells, text, ekeys, tline=''):
    ver = LG.version_of(new)
    tag = '<!-- b788 (R398)(5)(f) ROW UPDATE, %s, EDITION [%d] -->' % (DATE, n)
    L = [tag, '', '## Row update — %s (%s; b788, under the author\'s ruling `(R398)`(5)(f): the edition written beside its file, the copy of '
         'record; fold into its table at next hand edit)' % (DATE, rid), '',
         'Appended; **no row above is edited.** The edition is a new file beside its source; neither the source nor the file the row\'s File '
         'cell names is edited; the new cells are read from the edition\'s own head. **The copy of record from this block:** `%s` (%s). Bank: '
         'relay `data/b788_editions.json`. %s' % (new, ver, GATE), '',
         '| row | ID | File and Version cells as they stand | the source the edition is written from | the edition: version and file '
         '| the edition\'s title | the edition\'s version line |', '|:--|:--|:--|:--|:--|:--|:--|',
         '| `REGISTRY.md:%d` | %s | %s, %s | `%s` | %s (`%s`) | %s | `%s:%d` |' % (
             row_ln, rid, row_cells[2], row_cells[3], src, ver, new, LG.title_of(text).replace('|', '\\|'), new, LG.version_line(text, ver)),
         '', ekeys] + (['', tline] if tline else []) + ['', tag, '', '*Appended by b788. No row above is edited. Nothing deposits.*']
    return NL.join(L)


def title_line(n, new, text, stext):
    """(5)(i): the title at the edition's head; the control paper's with its former title beside it"""
    tn, ts = LG.title_of(text), LG.title_of(stext)
    TL = text.split(NL)
    fm = [i for i, l in enumerate(TL[:8], 1) if l.startswith('*Formerly* ')]
    if n == 1:
        return ('**The title by `(R398)`(5)(i), on the author\'s word [W7] (relay `data/b788_author_words.txt` :9), key T-EPS-01:** at the edition\'s '
                'head (`%s:1`), %s; the former title beside it, as the edition\'s own line gives it (`%s:%d`), %s; the source\'s head (`%s:1`) read %s. '
                'The file keeps the name part 2 gives.' % (new, tn, new, fm[0] if fm else 0, TL[fm[0] - 1][len('*Formerly* '):].rstrip('.') if fm else '-',
                                                           EDS[0][0], ts)), tn, ts, bool(fm)
    return ('**The title by `(R398)`(5)(i), on the author\'s word [W7] (relay `data/b788_author_words.txt` :9), key T-WSC-01:** at the edition\'s '
            'head (`%s:1`), %s; the subtitle set, the source\'s head (`%s:1`) reading %s.' % (new, tn, EDS[1][0], ts)), tn, ts, True


def titles_block(rows):
    """(5)(i): one row for each of the two titles in the form of the rows of RATIFIED PUBLIC TITLES (REGISTRY :638, its table :648)"""
    L = [TTAG, '', '## Ratified public titles — %s (b788, under the author\'s ruling `(R398)`(5)(i), on the author\'s word [W7]: the layer of '
         'RATIFIED PUBLIC TITLES, its rows taking two, appended here in the form of its table; fold into it at next hand edit)' % DATE, '',
         'Appended; **no row above is edited.** Each row rests on [W7] (relay `data/b788_author_words.txt` :9, typed 9 December 01:05Z, the passages '
         'quoted). The role of each is not ruled at this act, and the cell says so.', '',
         '| Internal file | ID | Ratified public title | Role |', '|:--|:--|:--|:--|']
    for new, rid, tn, extra in rows:
        L.append('| `%s` | %s | %s%s | — (not ruled at `(R398)`) |' % (new, rid, tn.replace('|', '\\|'), extra))
    L += ['', TTAG, '', TFOOT]
    return NL.join(L)


def screened(text):
    import card as C
    sc = C.screens()
    fl = C.screen_lines(text.split(NL), sc)
    return sum(len(v) for v in fl.values()), sc['word_read']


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
    reg = LG.at_head(REG)
    if reg is None or not reg.endswith(NL) or '\r' in reg:
        LG.die('%s NOT READ AT HEAD, OR NOT ENDING WITH A NEWLINE, OR WITH A CARRIAGE RETURN' % REG)
    case(open(os.path.join(K.PP, REG), 'rb').read() == reg.encode('utf-8'), 'REGISTRY.md: its working file its blob at the papers` HEAD %s' % pp8)
    RL = reg.split(NL)
    case(RL[-2].strip() != '', 'REGISTRY.md: its last line :%d not blank, so the blocks appended stand at the end' % (len(RL) - 1))

    eds = json.load(open(os.path.join(D, 'b788_editions.json'), encoding='utf-8'))
    byp = {p['source']: p for p in eds['papers']}
    case([p['source'] for p in eds['papers']] == [s for s, _n, _r in EDS], 'the editions bank names the seven sources in (5)`s order')
    rows = LG.update_rows(reg)
    case(all(n not in rows for _s, n, _r in EDS), 'PLANTED: REGISTRY at HEAD, without the blocks: the reader names none of the seven editions')
    blocks, recs, named_ok, rowfiles, trows = [], [], True, set(), []
    for i, ((src, new, rid), ver, nk) in enumerate(zip(EDS, VERS, N_KEYS), 1):
        pb = byp.get(src) or {}
        text, stext = LG.at_head(new), LG.at_head(src)
        eq = text is not None and pb.get('edition') == new and LG.sha(text) == pb.get('comp_sha') and len(text.encode('utf-8')) == pb.get('comp_bytes')
        case(eq, '[%d] %s at the papers` HEAD equal to the editions bank`s edition (%s bytes, sha256 %s)' % (
            i, new.split('/')[-1], pb.get('comp_bytes'), (pb.get('comp_sha') or '-')[:16]))
        case(stext is not None and LG.sha(stext) == pb.get('src_sha'), '[%d] its source at HEAD unchanged (sha256 %s)' % (i, (pb.get('src_sha') or '-')[:16]))
        na = sum(1 for r in pb.get('rows', []) if r.get('verdict') == 'APPLIED')
        case(na == pb.get('keys') == nk and not pb.get('returned'), '[%d] the keys: %d of %s APPLIED, none returned (part 2 names %d)' % (i, na, pb.get('keys'), nk))
        if src not in rows:
            LG.die('NO ROW UPDATE NAMES %s' % src)
        ln, rid0 = rows[src]
        rc_ = LG.cells(RL[ln - 1])
        # ### b784: the file its row names is read from the row's own File and Version cells (b782 took it as KEEP; the Epstein row names
        # ### its v0_2 file and it has no file with no version in its name; the held dry of 05:37:04Z, 27 named against 26 allowed)
        rowfiles |= set(re.findall(r'`((?:day1|phase1\.5|phase2)/[^`\s:]+\.md)', (rc_[2] + ' ' + rc_[3]) if rc_ else ''))
        case(rc_ and rc_[0] == rid0 == rid, '[%d] the row-update reader names the source at REGISTRY :%d, row %s' % (i, ln, rid0))
        case(LG.version_of(new) == ver and text and LG.version_line(text, ver) and LG.title_of(text),
             '[%d] the edition`s title and version line read from its own head (%s at :%s)' % (i, LG.version_of(new), LG.version_line(text, ver) if text else '-'))
        kk = [r for r in pb.get('rows', [])]
        nv, ns = sum(1 for r in kk if str(r.get('id', '')).startswith('V-')),sum(1 for r in kk if str(r.get('id', '')).startswith('S-'))
        case(nv == pb.get('version_keys') and pb.get('version_ok') is True and pb.get('want_sha') == pb.get('comp_sha'),
             '[%d] its version keys %d read OK, and the edition at part 2`s digest' % (i, nv))
        ek = ('**Keys of part 2 applied:** %d of %d, %s; the edition at part 2\'s sha256, opening %s. **Status cells by `(R398)`(5)(d):** '
              '%s; no tool of this act rewrote a Status cell (relay `data/b788_keys.txt`, `data/b788_editions.txt`).' % (
                  na, pb.get('keys') or 0, ('its two version keys among them, at its head and at its foot' if nv == 2 else 'its version key among them'),
                  (pb.get('comp_sha') or '-')[:16], ('%d keys whose ids open S- write them from `data/b785_cells.txt`' % ns) if ns else
                  'no key of this paper opens S-, and no cell is changed'))
        tl = ''
        if i in TITLED:
            tl, tn, ts, fm_ok = title_line(i, new, text or '', stext or '')
            case(tn and ts and tn != ts and fm_ok, '[%d] (5)(i): the title at the edition`s head differs from the source`s, its former title read%s' % (
                i, ' from the edition`s *Formerly* line' if i == 1 else ''))
            # ### b788: the row's former title is the edition's own *Formerly* line (part 2's key T-EPS-01), not the source's head, which
            # ### reads it in lower case; the dry of 03:11:38Z printed the source's form, mended before the write
            fl = [l for l in (text or '').split(NL)[:8] if l.startswith('*Formerly* ')]
            trows.append((new, rid, tn, (' (formerly: %s)' % fl[0][len('*Formerly* '):].rstrip('.')) if i == 1 and fl else ''))
        blocks.append(reg_block(i, src, new, rid, ln, rc_, text or '', ek, tl))
        recs.append(dict(n=i, source=src, edition=new, id=rid, row=ln, version=ver, keys=na))
    case(all(LG.at_head(f, 'HEAD~1') == LG.at_head(f) and LG.at_head(f) is not None for f in KEEP),
         'the six files with no version in their names the same at HEAD as before the editions` commit')
    case(len(trows) == 2, '(5)(i): the two titles read, one row each for the layer of ratified titles: %d' % len(trows))
    reg_new = reg + NL + (NL + NL).join(blocks + [titles_block(trows)]) + NL
    ur = LG.update_rows(reg_new)
    case(all(ur.get(r['edition']) == (r['row'], r['id']) for r in recs), 'the row-update reader on the composed REGISTRY names each edition at its '
         'row: %s' % ' ; '.join('%s :%s' % (r['id'], (ur.get(r['edition']) or ('ABSENT',))[0]) for r in recs))

    I = KT.ids()
    add = reg_new[len(reg):]
    case(reg_new.encode('utf-8').startswith(reg.encode('utf-8')), 'REGISTRY.md: its HEAD bytes a prefix of the composed bytes (%d -> %d)' % (
        len(reg.encode('utf-8')), len(reg_new.encode('utf-8'))))
    case(KT.idvec(reg, I) == KT.idvec(reg_new, I), 'REGISTRY.md: identifiers not risen')
    odd = [i for i, l in enumerate(add.split(NL), 1) if l.count('`') % 2]
    case(not odd, 'REGISTRY.md: every added line carries its backticks in pairs%s' % ((' ; ODD ' + str(odd)) if odd else ''))
    pz = LG.POSSESSIVE.findall(add)
    case(not pz, 'REGISTRY.md: no backtick possessive in the added lines%s' % ((' ; ' + str(pz[:6])) if pz else ''))
    rf = RI.refusals(reg, reg_new)
    case(not rf, 'REGISTRY.md: no ledger row whose ID the file already holds%s' % ((' ; ' + str(rf)) if rf else ''))
    case(HM.count(add) == 0, 'REGISTRY.md: host forms in the added lines %d' % HM.count(add))
    sn, wr = screened(add)
    case(sn == 0 and wr == 'READ', 'REGISTRY.md: the card`s screens over the added lines %d ; the [Q] word %s' % (sn, wr))
    # ### carried from b782, its defect (b): the first form of this control counted the form's own repeats (each block's tag opening and closing it, the foot
    # ### line in every block), 18 lines, and refused the dry run of 18:11:19Z; b781's control read only "already at HEAD". The form's lines
    # ### are now read by their own counts, every other added line once, and a planted copy of a line into another block is refused.
    tags = ['<!-- b788 (R398)(5)(f) ROW UPDATE, %s, EDITION [%d] -->' % (DATE, r['n']) for r in recs]
    foot = '*Appended by b788. No row above is edited. Nothing deposits.*'
    AL = add.split(NL)
    case(AL.count(TTAG) == 2 and AL.count(TFOOT) == 1 and sum(1 for l in AL if l.startswith('| `') and l.endswith('| — (not ruled at `(R398)`) |')) == 2,
         'REGISTRY.md: the titles` block: its tag twice, its foot once, two rows in the form of the layer`s table')
    case(all(AL.count(t) == 2 for t in tags) and AL.count(foot) == len(recs), 'REGISTRY.md: the form`s own lines by their counts: each block`s '
         'tag twice (%s), the foot line once in each block (%d of %d)' % (', '.join(str(AL.count(t)) for t in tags), AL.count(foot), len(recs)))

    def dup(lines):
        return [i for i, l in enumerate(lines, 1) if len(l) > 60 and not l.startswith('| row | ID |') and l not in tags and l != foot and l != TTAG
                and (reg.count(l) or lines.count(l) != 1)]
    twice = dup(AL)
    case(not twice, 'REGISTRY.md: no other added line already at HEAD or added twice%s' % ((' ; lines ' + str(twice[:12])) if twice else ''))
    kl = [i for i, l in enumerate(AL) if l.startswith('**Keys of part 2 applied:**')]
    pl = list(AL)
    pl.insert(kl[2] + 1, AL[kl[1]]) if len(kl) > 2 else None
    case(len(kl) == len(recs) and len(dup(pl)) == 2, 'PLANTED: block [2]`s keys line copied into block [3] is refused (lines %s)' % dup(pl))
    named = set(re.findall(r'`((?:day1|phase1\.5|phase2)/[^`\s:]+\.md)', add))
    allowed = set(s for s, _n, _r in EDS) | set(n for _s, n, _r in EDS) | rowfiles
    case(set(n for _s, n, _r in EDS) <= named <= allowed, 'the paper files the added lines name: %d, each an edition, its source or the file its '
         'row names (%d read from the rows` own cells, %d of them outside the six files with no version)%s' % (
             len(named), len(rowfiles), len(rowfiles - set(KEEP)), (' ; OUTSIDE ' + str(sorted(named - allowed))) if named - allowed else ''))
    case(set(KEEP) <= rowfiles and len(rowfiles - set(KEEP)) == 1, 'the six files with no version among the files the rows name, and one beside '
         'them (the Epstein row`s)')
    case(I and len(I) >= 4, 'the identifiers read: %d (never printed)' % len(I))

    good = sum(1 for ok, _w in ctl if ok)
    W = ['b788 -- (R398)(5)(f) AND (i): ONE REGISTRY BLOCK FOR EACH EDITION WRITTEN, AS b786 WROTE THEM, AND THE TWO TITLES, by tools/b788_registry.py %s (%s); the '
         'papers` HEAD %s' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), pp8), '',
         '### No paragraph of a paper printed; cells named by line. REGISTRY appended at its end, its HEAD bytes a prefix of its new bytes.',
         '### Each edition goes to the gate of (6) at this act, its source the copy inside since b786. No ERRATA line: (5)(f) names none.',
         '### (5)(i): the titles of The Epstein Control Object and Which Structure Confines the Zeros? in their blocks, and two rows for the layer of',
         '### RATIFIED PUBLIC TITLES (REGISTRY :638) in one block after the seven, each resting on [W7].', '',
         '## THE BLOCKS: n | row ID | REGISTRY row | the copy of record | version | keys']
    W += ['  [%d] | %s | :%d | %s | %s | %d' % (r['n'], r['id'], r['row'], r['edition'], r['version'], r['keys']) for r in recs]
    W += ['', '## THE TITLES ((5)(i)): edition | ID | the title at its head']
    W += ['  %s | %s | %s%s' % (t[0], t[1], t[2], t[3]) for t in trows]
    W += ['', '## THE CONTROLS'] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    verdict = ('### ### **LEDGERS: REGISTRY BLOCKS %d, EACH NAMING ITS EDITION THE COPY OF RECORD ; THE TITLES 2 IN THEIR BLOCKS, ROWS FOR THE LAYER %d ; '
               'ERRATA NONE ; REGISTRY A PREFIX ; CONTROLS %d OF %d AS WANTED ; %s.**' % (len(blocks), len(trows), good, len(ctl), 'WRITTEN' if mode == 'write' else 'DRY'))
    W += ['', verdict]
    out = NL.join(W)
    print(out)
    if mode == 'dry' and '--lines' in sys.argv:
        print('\n## THE ADDED TEXT OF REGISTRY.md')
        print(add)
    if good != len(ctl):
        LG.die('A CONTROL NOT AS WANTED')
    if mode != 'write':
        return 0
    if HM.count(out) or sum(out.lower().count(x.lower()) for x in I):
        LG.die('A HOST FORM OR AN IDENTIFIER IN THE BANK')
    for p in (BANK_TXT, BANK_JSON):
        if os.path.exists(p):
            LG.die('%s STANDS' % os.path.basename(p))
    if open(os.path.join(K.PP, REG), 'rb').read() != reg.encode('utf-8'):
        LG.die('THE WORKING FILE %s IS NOT ITS HEAD BLOB' % REG)
    with open(os.path.join(K.PP, REG), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(reg_new)
    back = open(os.path.join(K.PP, REG), 'rb').read() == reg_new.encode('utf-8')
    print('READ BACK: REGISTRY.md %s' % ('EQUAL' if back else 'DIFFERS'))
    if not back:
        sys.exit('### THE LEDGER READ BACK DIFFERS')
    J = dict(act=ACT, at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), pp_head=LG.git('rev-parse', 'HEAD')[1].decode().strip(),
             ledgers={REG: dict(old_bytes=len(reg.encode('utf-8')), new_bytes=len(reg_new.encode('utf-8')), sha=LG.sha(reg_new))},
             blocks=recs, titles=[dict(edition=t[0], id=t[1], title=t[2]) for t in trows], controls=[dict(ok=ok, words=w) for ok, w in ctl], verdict=verdict)
    with open(BANK_TXT, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(out + NL)
    with open(BANK_JSON, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(json.dumps(J, ensure_ascii=False, indent=1) + NL)
    print('written REGISTRY.md in the papers` working copy ; data/b788_registry.txt ; data/b788_registry.json')
    return 0


def main(argv):
    if argv[:1] == ['dry']:
        return run('dry')
    if argv[:1] == ['write']:
        return run('write')
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
