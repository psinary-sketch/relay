# -*- coding: utf-8 -*-
"""tools/b809_registry.py -- b809, (R419)(4)(e), (9)(c): ONE REGISTRY BLOCK FOR EACH EDITION WRITTEN, AS b803 WROTE THEM.

tools/b806_registry.py under this act's name for the three editions ((R419)(2)(bq)), written from b806's copy at the relay's HEAD by scratch
mk_c1_809.py: the helpers read from tools/b779_ledgers.py as committed. No ERRATA line is composed. CHANGED FOR THIS ACT'S PART: three
editions in part 2's order, each row read by the row-update reader; the gate sentence of (R419)(6) in one form (each edition in the place of
its source inside the gated repository); the keys sentence of (4)(c), with each paper's keys by group (F, R, C, V); A Place to Stand's two version keys (BK-V1 at its head,
BK-V2 at its foot) read as two; no file name changes, so no dated note.

  dry     every control; the blocks composed and not written (--lines prints the added text)
  write   the same, then append to the papers' working REGISTRY.md (the HEAD text with the three blocks appended in (4)'s order, its old
          bytes a prefix of its new), read it back, and bank data/b809_registry.txt and .json (mode x)

The blocks are dated 2026-12-14, the date of part 2's version lines and the act's. No git write; nothing fetched; no paper's file edited; no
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
import b809_worklist as K          # noqa: E402
import b809_keys as KT             # noqa: E402
import b779_ledgers as LG          # noqa: E402
import rowid as RI                 # noqa: E402
import hostmask as HM              # noqa: E402

NL = '\n'
ACT, DATE = 'b809', '2026-12-14'
PARTS = (('data/b809_keys.txt', 'b5af7f377feeb464'), ('data/b809_texts.txt', '5f868ab4'))
REG = 'REGISTRY.md'
BANK_TXT, BANK_JSON = os.path.join(D, 'b809_registry.txt'), os.path.join(D, 'b809_registry.json')
# ### (5)'s order: (source, edition, the row's ID as REGISTRY's row-update reader names it at the papers' HEAD 0528671c, read by scratch
# ### rows790.py; a control reads each again)
_EJ = json.load(open(os.path.join(D, 'b809_editions.json'), encoding='utf-8'))['papers']
# ### (4)'s order, part 2's: (source, edition, the row's ID as REGISTRY's row-update reader names it at the papers' HEAD f8de9315, read by
# ### scratch rows806.py; a control reads each again)
RIDS = ('1.5c-24', 'd1-1', '1.5a-5')
# ### part 2 labels two keys of A Place to Stand `version` (BK-V1 at its head, BK-V2 at its foot) and one of each other paper
NV = {'day1/A_Place_to_Stand_v7_8.md': 2}
EDS = tuple((p['source'], p['edition'], r) for p, r in zip(_EJ, RIDS))
VERS = tuple(LG.version_of(p['edition']) for p in _EJ)
# ### (4)(e): the files with no version in their names beside the sources; the keys tool's KEEP
KEEP = KT.KEEP
N_KEYS = tuple(p['keys'] for p in _EJ)
GATE = ('The edition goes to the gate of `(R419)`(6) at this act; its source is the edition the gated repository holds, and the edition '
        'enters there in its place by that clause alone: on the ruling\'s delivery where its gate prints no item ((6)(d)), else on the '
        'author\'s answer ((6)(e)).')
GATE_CTRL = GATE_NEW = GATE
NEW_ENTRY = ()   # ### b809: no new entry; each edition in its source's place inside
CTRL_ENTRY = ()
FIVE = tuple(i for i, (s, n, _r) in enumerate(EDS, 1) if re.sub(r'_v\d+(?:_\d+)*\.md$', '', s) != re.sub(r'_v\d+(?:_\d+)*\.md$', '', n))


def kinds(rows):
    c = dict(F=0, R=0, C=0, V=0)
    for r in rows:
        m = re.search(r'-(F|R|C|V)\d', r['id'])
        if m and r.get('verdict') == 'APPLIED':
            c[m.group(1)] += 1
    return c




def reg_block(n, src, new, rid, row_ln, row_cells, text, ekeys, tline=''):
    ver = LG.version_of(new)
    tag = '<!-- b809 (R419)(4)(e) ROW UPDATE, %s, EDITION [%d] -->' % (DATE, n)
    L = [tag, '', '## Row update — %s (%s; b809, under the author\'s ruling `(R419)`(4)(e): the edition written beside its file, the copy of '
         'record; fold into its table at next hand edit)' % (DATE, rid), '',
         'Appended; **no row above is edited.** The edition is a new file beside its source; neither the source nor the file the row\'s File '
         'cell names is edited; the new cells are read from the edition\'s own head. **The copy of record from this block:** `%s` (%s). Bank: '
         'relay `data/b809_editions.json`. %s' % (new, ver, GATE_NEW if n in NEW_ENTRY else GATE_CTRL if n in CTRL_ENTRY else GATE), '',
         '| row | ID | File and Version cells as they stand | the source the edition is written from | the edition: version and file '
         '| the edition\'s title | the edition\'s version line |', '|:--|:--|:--|:--|:--|:--|:--|',
         '| `REGISTRY.md:%d` | %s | %s, %s | `%s` | %s (`%s`) | %s | `%s:%d` |' % (
             row_ln, rid, row_cells[2], row_cells[3], src, ver, new, LG.title_of(text).replace('|', '\\|'), new, LG.version_line(text, ver)),
         '', ekeys] + (['', tline] if tline else []) + ['', tag, '', '*Appended by b809. No row above is edited. Nothing deposits.*']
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

    eds = json.load(open(os.path.join(D, 'b809_editions.json'), encoding='utf-8'))
    byp = {p['source']: p for p in eds['papers']}
    case([p['source'] for p in eds['papers']] == [s for s, _n, _r in EDS], 'the editions bank names the three sources in (4)`s order')
    rows = LG.update_rows(reg)
    case(all(n not in rows for _s, n, _r in EDS), 'PLANTED: REGISTRY at HEAD, without the blocks: the reader names none of the three editions')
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
            fb = [(j, LG.cells(l)[0]) for j, l in enumerate(RL, 1) if l.startswith('| ') and len(LG.cells(l)) >= 4 and ('`%s`' % src) in LG.cells(l)[2]]
            if len(fb) != 1:
                LG.die('NO ROW UPDATE AND NOT ONE ROW NAMES %s (%d)' % (src, len(fb)))
            rows[src] = fb[0]
            case(True, '[%d] no row update names its source; the row whose File cell names it, REGISTRY :%d, row %s' % (i, fb[0][0], fb[0][1]))
        ln, rid0 = rows[src]
        rc_ = LG.cells(RL[ln - 1])
        # ### b784: the file its row names is read from the row's own File and Version cells (b782 took it as KEEP; the Epstein row names
        # ### its v0_2 file and it has no file with no version in its name; the held dry of 05:37:04Z, 27 named against 26 allowed)
        rowfiles |= set(re.findall(r'`((?:day1|phase1\.5|phase2)/[^`\s:]+\.md)', (rc_[2] + ' ' + rc_[3]) if rc_ else ''))
        case(rc_ and rc_[0] == rid0 == rid, '[%d] the row read for the source at REGISTRY :%d, row %s' % (i, ln, rid0))
        case(LG.version_of(new) == ver and text and LG.version_line(text, ver) and LG.title_of(text),
             '[%d] the edition`s title and version line read from its own head (%s at :%s)' % (i, LG.version_of(new), LG.version_line(text, ver) if text else '-'))
        kk = [r for r in pb.get('rows', [])]
        nv, ns = pb.get('version_keys'), 0   # ### the keys tool's own count of its version keys (part 2 labels them `version`)
        case(nv == NV.get(src, 1) and pb.get('version_ok') is True and pb.get('want_sha') == pb.get('comp_sha'),
             '[%d] its version keys %d read OK, and the edition at part 2`s digest' % (i, nv))
        kc = kinds(pb.get('rows', []))
        ek = ('**Keys of part 2 applied:** %d of %d (group F %d ; group R %d ; group C %d ; version %d); '
              'the edition at part 2\'s sha256, opening %s. **By `(R419)`(4)(c):** group F the statement for every positive definite binary '
              'form a theorem in the control paper, what the proof asks of a form, the form of Z1 as a member, nine Correspondence rows added, '
              'the reach row, one row changed and one removed among the statements with no Lean statement; group R the pin of the kernel as one '
              'row at v0.60, each row citing v0.58 moved to v0.60 with no change of file or line, and the three cells naming the build whose '
              'print holds a definition\'s axioms; group C the count the conjunction holds said as the size of a type defined with seven '
              'constructors, in the words of Exhaustive Enumeration\'s row M5, on the author\'s word of 12 December 2026, 18:01Z; no key '
              'touches an image line and none writes a value of a zero (relay `data/b809_keys.txt`, `data/b809_editions.txt`).' % (
                  na, pb.get('keys') or 0, kc['F'], kc['R'], kc['C'], kc['V'], (pb.get('comp_sha') or '-')[:16]))
        tl = ('**Dated note (2026-12-10, b794, `(R404)`(4)(e), block [E]):** the file name before, `%s`; the file name now, `%s`. The earlier '
              'file is the same paper at its earlier edition and stays unedited as history; the name says the paper\'s title of the day '
              '([W3]), the navigator\'s proposal and the author\'s to strike.' % (src, new)) if i in FIVE else ''
        blocks.append(reg_block(i, src, new, rid, ln, rc_, text or '', ek, tl))
        recs.append(dict(n=i, source=src, edition=new, id=rid, row=ln, version=ver, keys=na))
    case(all(LG.at_head(f, 'HEAD~1') == LG.at_head(f) and LG.at_head(f) is not None for f in KEEP),
         'the %d files with no version in their names the same at HEAD as before the editions` commit' % len(KEEP))
    reg_new = reg + NL + (NL + NL).join(blocks) + NL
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
    tags = ['<!-- b809 (R419)(4)(e) ROW UPDATE, %s, EDITION [%d] -->' % (DATE, r['n']) for r in recs]
    foot = '*Appended by b809. No row above is edited. Nothing deposits.*'
    AL = add.split(NL)
    case(all(AL.count(t) == 2 for t in tags) and AL.count(foot) == len(recs), 'REGISTRY.md: the form`s own lines by their counts: each block`s '
         'tag twice (%s), the foot line once in each block (%d of %d)' % (', '.join(str(AL.count(t)) for t in tags), AL.count(foot), len(recs)))

    def dup(lines):
        return [i for i, l in enumerate(lines, 1) if len(l) > 60 and not l.startswith('| row | ID |') and l not in tags and l != foot
                and (reg.count(l) or lines.count(l) != 1)]
    twice = dup(AL)
    case(not twice, 'REGISTRY.md: no other added line already at HEAD or added twice%s' % ((' ; lines ' + str(twice[:12])) if twice else ''))
    kl = [i for i, l in enumerate(AL) if l.startswith('**Keys of part 2 applied:**')]
    pl = list(AL)
    pl.insert(kl[1] + 1, AL[kl[0]]) if len(kl) > 1 else None
    case(len(kl) == len(recs) and len(dup(pl)) == 2, 'PLANTED: block [1]`s keys line copied into block [2] is refused (lines %s)' % dup(pl))
    named = set(re.findall(r'`((?:day1|phase1\.5|phase2)/[^`\s:]+\.md)', add))
    allowed = set(s for s, _n, _r in EDS) | set(n for _s, n, _r in EDS) | rowfiles
    case(set(n for _s, n, _r in EDS) <= named <= allowed, 'the paper files the added lines name: %d, each an edition, its source or the file its '
         'row names (%d read from the rows` own cells, %d of them outside the one file with no version)%s' % (
             len(named), len(rowfiles), len(rowfiles - set(KEEP)), (' ; OUTSIDE ' + str(sorted(named - allowed))) if named - allowed else ''))
    # ### b803, (2)(ay) "the control is set with it in the same commit": the keys tool's KEEP holds 11 files with no version, one of them
    # ### day1/Silence_of_Foundations_CORRESPONDENCE.md, kept beside its source for (4)(e) and named by no row; the control paper has no file with
    # ### no version, its row naming phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_v0_2.md. b796's form (set(KEEP) <= rowfiles) read every KEEP
    # ### file as a row's file; the control reads KEEP less the files no row names, and that the one so set apart is named by no row.
    # ### b809, (2)(bq): KEEP holds two files, A Place to Stand's and Paths', each its row's file; none set apart
    UNROWED = set()
    case(set(KEEP) - UNROWED <= rowfiles and not (UNROWED & rowfiles) and UNROWED <= set(KEEP),
         'the %d files with no version among the files the rows name (%d kept for (4)(e) and named by no row: %s), and %d beside them' % (
             len(set(KEEP) - UNROWED), len(UNROWED), ', '.join(sorted(UNROWED)), len(rowfiles - set(KEEP))))
    case(I and len(I) >= 4, 'the identifiers read: %d (never printed)' % len(I))

    good = sum(1 for ok, _w in ctl if ok)
    W = ['b809 -- (R419)(4)(e), (9)(c): ONE REGISTRY BLOCK FOR EACH EDITION WRITTEN, AS b803 WROTE THEM, by tools/b809_registry.py %s (%s); the '
         'papers` HEAD %s' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), pp8), '',
         '### No paragraph of a paper printed; cells named by line. REGISTRY appended at its end, its HEAD bytes a prefix of its new bytes.',
         '### Each edition goes to the gate of (6) at this act, in the place of its source inside. No file name changes and no dated note.',
         '### No ERRATA line.', '',
         '## THE BLOCKS: n | row ID | REGISTRY row | the copy of record | version | keys']
    W += ['  [%d] | %s | :%d | %s | %s | %d' % (r['n'], r['id'], r['row'], r['edition'], r['version'], r['keys']) for r in recs]
    W += ['', '## THE CONTROLS'] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    verdict = ('### ### **LEDGERS: REGISTRY BLOCKS %d, EACH NAMING ITS EDITION THE COPY OF RECORD ; '
               'ERRATA NONE ; REGISTRY A PREFIX ; CONTROLS %d OF %d AS WANTED ; %s.**' % (len(blocks), good, len(ctl), 'WRITTEN' if mode == 'write' else 'DRY'))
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
             blocks=recs, controls=[dict(ok=ok, words=w) for ok, w in ctl], verdict=verdict)
    with open(BANK_TXT, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(out + NL)
    with open(BANK_JSON, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(json.dumps(J, ensure_ascii=False, indent=1) + NL)
    print('written REGISTRY.md in the papers` working copy ; data/b809_registry.txt ; data/b809_registry.json')
    return 0


def main(argv):
    if argv[:1] == ['dry']:
        return run('dry')
    if argv[:1] == ['write']:
        return run('write')
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
