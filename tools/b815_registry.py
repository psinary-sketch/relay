# -*- coding: utf-8 -*-
"""tools/b815_registry.py -- b815, (R425)(4)(f), (9)(d): ONE REGISTRY BLOCK FOR EACH EDITION WRITTEN, AS b803 WROTE THEM.

b815 ((R425)(2)(ci)): carried from tools/b814_registry.py by tools/standing/fold.py carry, then set by hand for the seven editions: the parts'
digests, the seven rows' IDs, A Place to Stand's two version keys at v7_10, the keys sentence by groups I, B, G, R, E and V, KEEP the keys
tool's four with none set apart, b814's [W9] branch unrouted. The text below is b814's where it names twenty editions.

tools/b812_registry.py under this act's name for the twenty editions ((R425)(2)(cf)), written from b812's copy at the relay's HEAD by scratch
mk_c1_814.py: the helpers read from tools/b779_ledgers.py as committed. No ERRATA line is composed. CHANGED FOR THIS ACT'S PART: twenty
editions in part 2's order, each row read by the row-update reader (scratch regrows814.py at the papers' HEAD ac4ea525); the gate sentence
of (R425)(6) in one form (each edition in the place of its source inside the gated repository); the keys sentence of (4)(c), with each
paper's keys by group (F, R, S, V); one version key in each paper and two in A Place to Stand (PS-V1 at its head, PS-V2 at its foot); no
file name changes, so no dated note.

  dry     every control; the blocks composed and not written (--lines prints the added text)
  write   the same, then append to the papers' working REGISTRY.md (the HEAD text with the twenty blocks appended in (4)'s order, its old
          bytes a prefix of its new), read it back, and bank data/b815_registry.txt and .json (mode x)

The blocks are dated 2026-12-15, the date of part 2's version lines and the act's. No git write; nothing fetched; no paper's file edited; no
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
import b815_worklist as K          # noqa: E402
import b815_keys as KT             # noqa: E402
import b779_ledgers as LG          # noqa: E402
import rowid as RI                 # noqa: E402
import hostmask as HM              # noqa: E402

NL = '\n'
ACT, DATE = 'b815', '2026-12-15'
PARTS = (('data/b815_keys.txt', '4fa06fe4750090ff'), ('data/b815_texts.txt', 'e5f58ba7'))
REG = 'REGISTRY.md'
BANK_TXT, BANK_JSON = os.path.join(D, 'b815_registry.txt'), os.path.join(D, 'b815_registry.json')
# ### (5)'s order: (source, edition, the row's ID as REGISTRY's row-update reader names it at the papers' HEAD 0528671c, read by scratch
# ### rows790.py; a control reads each again)
# ### b815 mend, (R425)(4)(a) and (9)(c) "the registry rows of the editions written": the editions bank's papers whose verdict is EQUAL,
# ### each with its row ID by its source; a paper not written (DIFFERS by (4)(a)) takes no block
_EJ_ALL = json.load(open(os.path.join(D, 'b815_editions.json'), encoding='utf-8'))['papers']
_EJ = [p for p in _EJ_ALL if p.get('verdict') == 'EQUAL']
# ### (4)'s order, part 2's: (source, edition, the row's ID as REGISTRY's row-update reader names it at the papers' HEAD ac4ea525, the twenty
# ### rows read by scratch regrows814.py; a control reads each again)
# ### b815: the seven rows' IDs taken from b814's map for the same papers (A Place to Stand d1-1, Paths 1.5a-5, The Instructions d1-5,
# ### the control 1.5c-24, the exclusion paper 1.5a-9, Index Arity 1.5a-7, Invariance Barriers 1.5h-8); a control reads each again at HEAD
RIDS = ('d1-1', '1.5a-5', 'd1-5', '1.5c-24', '1.5a-9', '1.5a-7', '1.5h-8')
RIDMAP = dict(zip(KT.ORDER, RIDS))
# ### part 2 labels one key of each paper `version`, and two of A Place to Stand's (PS-V1 at its head, PS-V2 at its foot)
NV = {'day1/A_Place_to_Stand_v7_10.md': 2}
EDS = tuple((p['source'], p['edition'], RIDMAP[p['source']]) for p in _EJ)
VERS = tuple(LG.version_of(p['edition']) for p in _EJ)
# ### (4)(e): the files with no version in their names beside the sources; the keys tool's KEEP
KEEP = KT.KEEP
N_KEYS = tuple(p['keys'] for p in _EJ)
GATE = ('The edition goes to the gate of `(R425)`(6) at this act; its source is the edition the gated repository holds, and the edition '
        'enters there in its place by that clause alone: on the ruling\'s delivery where its gate prints no item ((6)(d)), else on the '
        'author\'s answer ((6)(e)).')
GATE_CTRL = GATE_NEW = GATE
NEW_ENTRY = ()   # ### b815: no new entry; each edition in its source's place inside
CTRL_ENTRY = ()
FIVE = tuple(i for i, (s, n, _r) in enumerate(EDS, 1) if re.sub(r'_v\d+(?:_\d+)*\.md$', '', s) != re.sub(r'_v\d+(?:_\d+)*\.md$', '', n))
# ### b815 mend, THE AUTHOR'S WORD [W9] (15:55:20Z): The Control at Discriminant -23 v1.11, its composition accepted in the place of part 2's
# ### digest, written by tools/b815_keys.py accept-write (data/b815_editions_accepted.json); its one block appended after the nineteen as
# ### block [20], banked apart (accept-dry, accept-write). Set by main() before run().
ACCEPTED = False
AJSON = os.path.join(D, 'b815_editions_accepted.json')
START = 1


def kinds(rows):
    c = dict(I=0, B=0, G=0, R=0, E=0, V=0)   # ### b815: part 2's groups
    for r in rows:
        m = re.search(r'-(I|B|G|R|E|V)\d', r['id'])
        if m and r.get('verdict') == 'APPLIED':
            c[m.group(1)] += 1
    return c




def reg_block(n, src, new, rid, row_ln, row_cells, text, ekeys, tline=''):
    ver = LG.version_of(new)
    tag = '<!-- b815 (R425)(4)(e) ROW UPDATE, %s, EDITION [%d] -->' % (DATE, n)
    L = [tag, '', '## Row update — %s (%s; b815, under the author\'s ruling `(R425)`(4)(e): the edition written beside its file, the copy of '
         'record; fold into its table at next hand edit)' % (DATE, rid), '',
         'Appended; **no row above is edited.** The edition is a new file beside its source; neither the source nor the file the row\'s File '
         'cell names is edited; the new cells are read from the edition\'s own head. **The copy of record from this block:** `%s` (%s). Bank: '
         'relay `data/b815_editions.json`. %s' % (new, ver, GATE_NEW if n in NEW_ENTRY else GATE_CTRL if n in CTRL_ENTRY else GATE), '',
         '| row | ID | File and Version cells as they stand | the source the edition is written from | the edition: version and file '
         '| the edition\'s title | the edition\'s version line |', '|:--|:--|:--|:--|:--|:--|:--|',
         '| `REGISTRY.md:%d` | %s | %s, %s | `%s` | %s (`%s`) | %s | `%s:%d` |' % (
             row_ln, rid, row_cells[2], row_cells[3], src, ver, new, LG.title_of(text).replace('|', '\\|'), new, LG.version_line(text, ver)),
         '', ekeys] + (['', tline] if tline else []) + ['', tag, '', '*Appended by b815. No row above is edited. Nothing deposits.*']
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

    eds = json.load(open(os.path.join(D, 'b815_editions.json'), encoding='utf-8'))
    byp = {p['source']: p for p in eds['papers']}
    if ACCEPTED:
        acc = json.load(open(AJSON, encoding='utf-8'))['papers']
        byp.update({p['source']: p for p in acc})
        case([p['source'] for p in acc] == [s for s, _n, _r in EDS] and all(p.get('verdict') == 'ACCEPTED BY THE AUTHOR`S WORD [W9]' and p.get('read_back')
                                                                             for p in acc),
             '[W9]: the accepted editions bank names the control paper alone, ACCEPTED BY THE AUTHOR`S WORD [W9], read back EQUAL at its write')
    case([p['source'] for p in eds['papers']] == list(KT.ORDER) and (ACCEPTED or [p['source'] for p in eds['papers'] if p.get('verdict') == 'EQUAL'] == [s for s, _n, _r in EDS]),
         'the editions bank names the twenty sources in (4)`s order, %d of them written here, each taking a block' % len(EDS))
    rows = LG.update_rows(reg)
    case(all(n not in rows for _s, n, _r in EDS), 'PLANTED: REGISTRY at HEAD, without the blocks: the reader names none of the twenty editions')
    blocks, recs, named_ok, rowfiles, trows = [], [], True, set(), []
    for i, ((src, new, rid), ver, nk) in enumerate(zip(EDS, VERS, N_KEYS), START):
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
        if ACCEPTED:
            nv = sum(1 for r in pb.get('rows', []) if any(k['id'] == r['id'] and k['item'].split(',')[0] == 'version'
                                                          for k in KT.parse(open(KT.PART2, encoding='utf-8').read())[2] if k['paper'] == src))
            case(nv == 1 and pb.get('comp_sha', '').startswith('c84aa36a00909796') and pb.get('comp_bytes') == 95724,
                 '[%d] its version key %d, and the edition at the digest [W9] accepts (95724 bytes, c84aa36a00909796)' % (i, nv))
        else:
            case(nv == NV.get(src, 1) and pb.get('version_ok') is True and pb.get('want_sha') == pb.get('comp_sha'),
                 '[%d] its version keys %d read OK, and the edition at part 2`s digest' % (i, nv))
        kc = kinds(pb.get('rows', []))
        ek = ('**Keys of part 2 applied:** %d of %d (group I %d ; group B %d ; group G %d ; group R %d ; group E %d ; version %d); '
              'the edition at part 2\'s sha256, opening %s. **By `(R425)`(4)(c):** group I the word "independent", the classes and the lines '
              'of work called separate and Independence kept for the condition on the two structures of the object; group B four sentences '
              'of the monograph\'s Parts II and IV; group G the wordings the gate reads of b814 printed for its closing; group R the Riemann–Roch '
              'side of Tate\'s theory with its line of the References, on the read of the thesis at its text; group E one row in the note for '
              'readers of the deposited edition; no key touches an image line and none writes a value of a zero (relay `data/b815_keys.txt`, '
              '`data/b815_editions.txt`, `data/b815_tate_read.txt`).' % (
                  na, pb.get('keys') or 0, kc['I'], kc['B'], kc['G'], kc['R'], kc['E'], kc['V'], (pb.get('comp_sha') or '-')[:16]))
        if ACCEPTED:
            ek = ek.replace("the edition at part 2's sha256, opening %s." % (pb.get('comp_sha') or '-')[:16],
                            "the edition at its composition's sha256, opening %s, accepted by the author's word [W9] (2026-12-15) in the place "
                            "of part 2's, opening %s, from which it differs by one blank line before Theorem 6." % (
                                (pb.get('comp_sha') or '-')[:16], (pb.get('want_sha') or '-')[:16]), 1).replace(
                '`data/b815_editions.txt`)', '`data/b815_editions.txt`, `data/b815_editions_accepted.txt`)', 1)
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
    tags = ['<!-- b815 (R425)(4)(e) ROW UPDATE, %s, EDITION [%d] -->' % (DATE, r['n']) for r in recs]
    foot = '*Appended by b815. No row above is edited. Nothing deposits.*'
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
    pl.insert((kl[1] if len(kl) > 1 else kl[0]) + 1, AL[kl[0]]) if kl else None   # ### b815 [W9]: one block, its keys line planted within it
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
    # ### b815, (2)(cf): KEEP holds fourteen files (scratch keep814.py); thirteen are their rows' files, and
    # ### day1/Silence_of_Foundations_CORRESPONDENCE.md, kept beside its source for (4)(e), is named by no row (scratch regrows814.py), as at b803
    UNROWED = set()   # ### b815: the four files with no version beside the seven sources are each a row's file (read by the control below)
    if ACCEPTED:   # ### b815 [W9]: the control paper's row names its v0_2 file and no file with no version (b803's note above)
        case(not (set(KEEP) & rowfiles), 'the control paper`s row names none of the %d files with no version (%s)' % (len(KEEP), ', '.join(sorted(rowfiles))))
    else:
        case(set(KEEP) - UNROWED <= rowfiles and not (UNROWED & rowfiles) and UNROWED <= set(KEEP),
         'the %d files with no version among the files the rows name (%d kept for (4)(e) and named by no row: %s), and %d beside them' % (
             len(set(KEEP) - UNROWED), len(UNROWED), ', '.join(sorted(UNROWED)), len(rowfiles - set(KEEP))))
    case(I and len(I) >= 4, 'the identifiers read: %d (never printed)' % len(I))

    good = sum(1 for ok, _w in ctl if ok)
    W = ['b815 -- (R425)(4)(e), (9)(c): ONE REGISTRY BLOCK FOR EACH EDITION WRITTEN, AS b803 WROTE THEM, by tools/b815_registry.py %s (%s); the '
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
    print('written REGISTRY.md in the papers` working copy ; data/b815_registry.txt ; data/b815_registry.json')
    return 0


def main(argv):
    global ACCEPTED, EDS, VERS, N_KEYS, BANK_TXT, BANK_JSON, START
    if argv[:1] in (['accept-dry'], ['accept-write']) and False:   # ### b815: b814's [W9] branch, carried and unrouted
        acc = json.load(open(AJSON, encoding='utf-8'))['papers']
        ACCEPTED, START = True, 20
        EDS = tuple((p['source'], p['edition'], RIDMAP[p['source']]) for p in acc)
        VERS = tuple(LG.version_of(p['edition']) for p in acc)
        N_KEYS = tuple(p['keys'] for p in acc)
        BANK_TXT, BANK_JSON = os.path.join(D, 'b815_registry_accepted.txt'), os.path.join(D, 'b815_registry_accepted.json')
        return run(argv[0][len('accept-'):])
    if argv[:1] == ['dry']:
        return run('dry')
    if argv[:1] == ['write']:
        return run('write')
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
