# -*- coding: utf-8 -*-
"""tools/b786_registry.py -- b786, (R396)(5)(f): ONE REGISTRY BLOCK FOR EACH EDITION WRITTEN, AS b784 WROTE THEM.

tools/b784_registry.py under this act's name for the thirteen editions, written from b784's copy at the relay's HEAD by scratch mk_reg786.py:
the helpers read from tools/b779_ledgers.py as committed (cells, update_rows, title_of, version_line, version_of, the possessive screen), its
REGISTRY block in the form b784 wrote, its controls (the form's own lines by their counts, the planted copy refused, the files the added
lines name). (R396)(5)(f) names no ERRATA line, so none is composed.

  dry     compose every block in memory from the papers' HEAD, run the controls, print; nothing written ('--lines' prints the added text)
  write   the same, then append to the papers' working REGISTRY.md (the HEAD text with the thirteen blocks appended in (5)'s order, its old
          bytes a prefix of its new), read it back, and bank data/b786_registry.txt and .json (mode x)

WHAT IS COMPOSED: for each edition data/b786_editions.json names as written, one block in b784's form, its row found by the row-update
reader from the source's file, its cells read from the row as it stands and from the edition's own head, naming the new file as the copy
of record in the papers' repository, and a line beneath naming its keys by count, its version keys, its keys whose ids open S- (the Status
cells of (5)(d), which are in the keys: no tool of this act rewrites a Status cell), and the edition's digest, which is part 2's; each
block says the edition goes to the gate of (6) at this act, none of the thirteen inside the gated repository.

The blocks are dated 2026-12-08, the date of part 2's version lines and the act's. No git write; nothing fetched; no paper's file edited; no
line of a ledger above its end changed. Committed before its run.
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
import b786_worklist as K          # noqa: E402
import b786_keys as KT             # noqa: E402
import b779_ledgers as LG          # noqa: E402
import rowid as RI                 # noqa: E402
import hostmask as HM              # noqa: E402

NL = '\n'
ACT, DATE = 'b786', '2026-12-08'
PARTS = (('data/b786_keys.txt', 'c7b09b564a7f60aa'), ('data/b786_texts.txt', '5f933a1f8ad5292a'))
REG = 'REGISTRY.md'
BANK_TXT, BANK_JSON = os.path.join(D, 'b786_registry.txt'), os.path.join(D, 'b786_registry.json')
# ### (5)'s order: (source, edition, the row's ID as REGISTRY's row-update reader names it at the papers' HEAD; a control reads each again)
EDS = (('day1/ONE_PAGE_PROOF_v3_2.md', 'day1/ONE_PAGE_PROOF_v3_3.md', 'd1-8'),
       ('phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_v1_2.md', 'phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_v1_3.md', '1.5c-24'),
       ('phase1.5/method/INVARIANCE_BARRIERS_v2_3.md', 'phase1.5/method/INVARIANCE_BARRIERS_v2_4.md', '1.5h-8'),
       ('phase1.5/spectral/BALANCE_AND_POSITIVITY_v1_0_2.md', 'phase1.5/spectral/BALANCE_AND_POSITIVITY_v1_0_3.md', '1.5c-16'),
       ('day1/Which_Structure_Confines_v3_1_1.md', 'day1/Which_Structure_Confines_v3_1_2.md', 'd1-3'),
       ('phase1.5/simplicity/SIMPLICITY_OF_RIEMANN_ZEROS_v2_0_2.md', 'phase1.5/simplicity/SIMPLICITY_OF_RIEMANN_ZEROS_v2_0_3.md', '1.5b-6'),
       ('phase1.5/proofs/THE_RESIDUE_OF_RH_v2_5.md', 'phase1.5/proofs/THE_RESIDUE_OF_RH_v2_6.md', '1.5a-8'),
       ('day1/Third_Identity_Element_v4_1.md', 'day1/Third_Identity_Element_v4_2.md', 'd1-6'),
       ('phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_5.md', 'phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_6.md', '1.5a-5'),
       ('day1/Seven_Mechanism_Classes_v5_0.md', 'day1/Seven_Mechanism_Classes_v5_1.md', 'd1-5'),
       ('day1/Exhaustive_Enumeration_v3_1.md', 'day1/Exhaustive_Enumeration_v3_2.md', 'd1-2'),
       ('phase1.5/proofs/THE_UNCONDITIONAL_SURROUND_v1_3.md', 'phase1.5/proofs/THE_UNCONDITIONAL_SURROUND_v1_4.md', '1.5a-6'),
       ('day1/A_Place_to_Stand_v7_1.md', 'day1/A_Place_to_Stand_v7_2.md', 'd1-1'))
VERS = ('v3.3', 'v1.3', 'v2.4', 'v1.0.3', 'v3.1.2', 'v2.0.3', 'v2.6', 'v4.2', 'v1.6', 'v5.1', 'v3.2', 'v1.4', 'v7.2')
# ### (5)(f): the twelve files with no version in their names beside the sources (The Epstein Control Object has none); the keys tool's KEEP
KEEP = KT.KEEP
N_KEYS = (3, 8, 16, 7, 10, 4, 11, 6, 17, 26, 4, 4, 37)
GATE = ('The edition goes to the gate of `(R396)`(6) at this act; none of the thirteen editions of `(R396)` is inside the gated repository, and '
        'it enters it by that clause alone.')


def reg_block(n, src, new, rid, row_ln, row_cells, text, ekeys):
    ver = LG.version_of(new)
    tag = '<!-- b786 (R396)(5)(f) ROW UPDATE, %s, EDITION [%d] -->' % (DATE, n)
    L = [tag, '', '## Row update — %s (%s; b786, under the author\'s ruling `(R396)`(5)(f): the edition written beside its file, the copy of '
         'record; fold into its table at next hand edit)' % (DATE, rid), '',
         'Appended; **no row above is edited.** The edition is a new file beside its source; neither the source nor the file the row\'s File '
         'cell names is edited; the new cells are read from the edition\'s own head. **The copy of record from this block:** `%s` (%s). Bank: '
         'relay `data/b786_editions.json`. %s' % (new, ver, GATE), '',
         '| row | ID | File and Version cells as they stand | the source the edition is written from | the edition: version and file '
         '| the edition\'s title | the edition\'s version line |', '|:--|:--|:--|:--|:--|:--|:--|',
         '| `REGISTRY.md:%d` | %s | %s, %s | `%s` | %s (`%s`) | %s | `%s:%d` |' % (
             row_ln, rid, row_cells[2], row_cells[3], src, ver, new, LG.title_of(text).replace('|', '\\|'), new, LG.version_line(text, ver)),
         '', ekeys, '', tag, '', '*Appended by b786. No row above is edited. Nothing deposits.*']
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

    eds = json.load(open(os.path.join(D, 'b786_editions.json'), encoding='utf-8'))
    byp = {p['source']: p for p in eds['papers']}
    case([p['source'] for p in eds['papers']] == [s for s, _n, _r in EDS], 'the editions bank names the thirteen sources in (5)`s order')
    rows = LG.update_rows(reg)
    case(all(n not in rows for _s, n, _r in EDS), 'PLANTED: REGISTRY at HEAD, without the blocks: the reader names none of the thirteen editions')
    blocks, recs, named_ok, rowfiles = [], [], True, set()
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
        ek = ('**Keys of part 2 applied:** %d of %d, %s; the edition at part 2\'s sha256, opening %s. **Status cells by `(R396)`(5)(d):** '
              '%s; no tool of this act rewrote a Status cell (relay `data/b786_keys.txt`, `data/b786_editions.txt`).' % (
                  na, pb.get('keys') or 0, ('its two version keys among them, at its head and at its foot' if nv == 2 else 'its version key among them'),
                  (pb.get('comp_sha') or '-')[:16], ('%d keys whose ids open S- write them from `data/b785_cells.txt`' % ns) if ns else
                  'no key of this paper opens S-, and no cell is changed'))
        blocks.append(reg_block(i, src, new, rid, ln, rc_, text or '', ek))
        recs.append(dict(n=i, source=src, edition=new, id=rid, row=ln, version=ver, keys=na))
    case(all(LG.at_head(f, 'HEAD~1') == LG.at_head(f) and LG.at_head(f) is not None for f in KEEP),
         'the twelve files with no version in their names the same at HEAD as before the editions` commit')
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
    tags = ['<!-- b786 (R396)(5)(f) ROW UPDATE, %s, EDITION [%d] -->' % (DATE, r['n']) for r in recs]
    foot = '*Appended by b786. No row above is edited. Nothing deposits.*'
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
    pl.insert(kl[2] + 1, AL[kl[1]]) if len(kl) > 2 else None
    case(len(kl) == len(recs) and len(dup(pl)) == 2, 'PLANTED: block [2]`s keys line copied into block [3] is refused (lines %s)' % dup(pl))
    named = set(re.findall(r'`((?:day1|phase1\.5|phase2)/[^`\s:]+\.md)', add))
    allowed = set(s for s, _n, _r in EDS) | set(n for _s, n, _r in EDS) | rowfiles
    case(set(n for _s, n, _r in EDS) <= named <= allowed, 'the paper files the added lines name: %d, each an edition, its source or the file its '
         'row names (%d read from the rows` own cells, %d of them outside the twelve files with no version)%s' % (
             len(named), len(rowfiles), len(rowfiles - set(KEEP)), (' ; OUTSIDE ' + str(sorted(named - allowed))) if named - allowed else ''))
    case(set(KEEP) <= rowfiles and len(rowfiles - set(KEEP)) == 1, 'the twelve files with no version among the files the rows name, and one beside '
         'them (the Epstein row`s)')
    case(I and len(I) >= 4, 'the identifiers read: %d (never printed)' % len(I))

    good = sum(1 for ok, _w in ctl if ok)
    W = ['b786 -- (R396)(5)(f): ONE REGISTRY BLOCK FOR EACH EDITION WRITTEN, AS b784 WROTE THEM, by tools/b786_registry.py %s (%s); the '
         'papers` HEAD %s' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), pp8), '',
         '### No paragraph of a paper printed; cells named by line. REGISTRY appended at its end, its HEAD bytes a prefix of its new bytes.',
         '### Each edition goes to the gate of (6) at this act; none of the thirteen is inside. No ERRATA line: (5)(f) names none.', '',
         '## THE BLOCKS: n | row ID | REGISTRY row | the copy of record | version | keys']
    W += ['  [%d] | %s | :%d | %s | %s | %d' % (r['n'], r['id'], r['row'], r['edition'], r['version'], r['keys']) for r in recs]
    W += ['', '## THE CONTROLS'] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    verdict = ('### ### **LEDGERS: REGISTRY BLOCKS %d, EACH NAMING ITS EDITION THE COPY OF RECORD ; ERRATA NONE ; REGISTRY A PREFIX ; CONTROLS %d OF '
               '%d AS WANTED ; %s.**' % (len(blocks), good, len(ctl), 'WRITTEN' if mode == 'write' else 'DRY'))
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
    print('written REGISTRY.md in the papers` working copy ; data/b786_registry.txt ; data/b786_registry.json')
    return 0


def main(argv):
    if argv[:1] == ['dry']:
        return run('dry')
    if argv[:1] == ['write']:
        return run('write')
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
