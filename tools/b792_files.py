# -*- coding: utf-8 -*-
"""tools/b792_files.py -- b792, (R402)(6): TWO PAPERS ENTER AS FILES, BY (2)(ad) AND PART 3'S BLOCK [E]; WITH THEIR REGISTRY ROWS AND NOTES.

(6)(a) The Exclusion Argument for xi(s), Step by Step, v1.0, written as phase1.5/proofs/THE_EXCLUSION_ARGUMENT_FOR_XI_STEP_BY_STEP_v1_0.md,
the next edition of row 1.5a-9, by a row update in b790's form that names the pair outright (the source THE_FOUR_PRESENTATIONS_OF_THE_
MECHANISM_EXCLUSION_v0_2.md, the edition under the new name), with one dated note at the row of The Four Presentations' earlier edition
(1.5a-9's own) and one at each of rows 1.5a-1 and 1.5a-2 ([W8]: kept as history, the row marked superseded). It enters on the author's
word at step zero ((3)(e), "Yes, it enters"). (6)(b) The Alpoge Archive Beside Weil's Criterion and Its Control at Discriminant -23, v1.0,
written as phase1.5/proofs/THE_ALPOGE_ARCHIVE_BESIDE_WEILS_CRITERION_v1_0.md under a new row 1.5a-12, the next free identifier after
1.5a-11, its two figures under phase1.5/proofs/figures/ at the names its two image lines hold, read against the files before the write.
Each REGISTRY text appended at the file's end, no row above edited. (6)(c), THE EDITION FINDER, read before the write: the row-update reader
(tools/b779_ledgers.py update_rows, the reader every keys and registry tool of these acts uses) takes an edition's path from the fifth cell
of a row-update table row and its row from the first, by no stem; so the new name under 1.5a-9 needs the row update and nothing more, and a
control reads the composed REGISTRY to name the new file at row 1.5a-9.

Each file is found by its size and the opening of its sha256 below the folder given as the argument (the intake place; never printed or
written), written byte for byte (mode x), and read back. The seat composes nothing in a paper and edits no line of it ((2)(ad)).

  python -X utf8 -u tools/b792_files.py dry|write <intake folder>   write: the four files and REGISTRY.md in the papers' repository;
                                                                    data/b792_files.txt and .json (mode x)

No line of a paper is printed but its title and version line and its two image lines; no git write; nothing fetched."""
import hashlib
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
import b792_worklist as K          # noqa: E402
import b792_keys as KT             # noqa: E402
import b779_ledgers as LG          # noqa: E402
import rowid as RI                 # noqa: E402
import hostmask as HM              # noqa: E402

NL = '\n'
ACT, DATE = 'b792', '2026-12-10'
REG = 'REGISTRY.md'
BANK_TXT, BANK_JSON = os.path.join(D, 'b792_files.txt'), os.path.join(D, 'b792_files.json')
EXC = 'phase1.5/proofs/THE_EXCLUSION_ARGUMENT_FOR_XI_STEP_BY_STEP_v1_0.md'
ALP = 'phase1.5/proofs/THE_ALPOGE_ARCHIVE_BESIDE_WEILS_CRITERION_v1_0.md'
FIG1 = 'phase1.5/proofs/figures/FIGURE_1_THE_ROUTES_LAST_STEP_AT_ZETA_AT_THE_FIELD_AND_AT_THE_CONTROL.svg'
FIG2 = 'phase1.5/proofs/figures/FIGURE_2_ONE_INDEX_AND_TWO_AT_ZETA_IN_THE_ARCHIVE_AND_AT_THE_CONTROL.svg'
# ### (R402) PATHS: each by its size and the opening of its sha256
FILES = ((EXC, 29120, 'ecbea24ca0d93503'), (ALP, 88560, '21e6b71c78f0241e'), (FIG1, 16252, '2e9b0a5c47caa146'), (FIG2, 12340, 'c7099659c7a96bad'))
SRC_9 = 'phase1.5/proofs/THE_FOUR_PRESENTATIONS_OF_THE_MECHANISM_EXCLUSION_v0_2.md'
ROWS = {'1.5a-1': 142, '1.5a-2': 143, '1.5a-9': 1010, '1.5a-11': 1567}
NEW_ID = '1.5a-12'


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def find(root, size, want):
    hits = []
    for d, _ds, fs in os.walk(root):
        for f in fs:
            p = os.path.join(d, f)
            try:
                if os.path.getsize(p) != size:
                    continue
            except OSError:
                continue
            b = open(p, 'rb').read()
            if sha(b).startswith(want):
                hits.append(b)
    return hits


def run(mode, root):
    ctl = []

    def case(ok, words):
        ctl.append((bool(ok), words))

    pp8 = LG.git('rev-parse', '--short=8', 'HEAD')[1].decode().strip()
    reg = LG.at_head(REG)
    if reg is None or not reg.endswith(NL) or '\r' in reg:
        LG.die('%s NOT READ AT HEAD' % REG)
    RL = reg.split(NL)
    case(open(os.path.join(K.PP, REG), 'rb').read() == reg.encode('utf-8'), 'REGISTRY.md: its working file its blob at the papers` HEAD %s' % pp8)
    case(RL[-2].strip() != '', 'REGISTRY.md: its last line :%d not blank, so the blocks appended stand at the end' % (len(RL) - 1))
    cells = {rid: LG.cells(RL[ln - 1]) for rid, ln in ROWS.items()}
    case(all(c and c[0] == rid for rid, c in cells.items()), 'the rows at their lines: %s' % ' ; '.join('%s :%d' % (r, l) for r, l in ROWS.items()))
    case(NEW_ID not in reg and not re.search(r'\| 1\.5a-1[2-9] \|', reg), 'the identifier %s absent at HEAD, none above it in the prefix' % NEW_ID)
    case(LG.at_head(SRC_9) is not None, 'the source of the row update at HEAD (%s)' % SRC_9.split('/')[-1])
    found = {}
    for path, size, want in FILES:
        h = find(root, size, want)
        hs = set(sha(b) for b in h)
        case(len(hs) == 1, 'FOUND %s by %d bytes and sha256 opening %s: %d candidate(s), %d digest(s)' % (path.split('/')[-1], size, want, len(h), len(hs)))
        if len(hs) == 1:
            found[path] = h[0]
        case(LG.at_head(path) is None and not os.path.exists(os.path.join(K.PP, path)), '%s absent at HEAD and in the tree' % path.split('/')[-1])
    if len(found) != len(FILES):
        LG.die('A FILE NOT FOUND ONCE')
    texts = {p: found[p].decode('utf-8') for p in (EXC, ALP)}
    case(all(b'\r' not in found[p] and not found[p].startswith(b'\xef\xbb\xbf') for p in found), 'each file: no carriage return, no byte-order mark')
    vl = {p: LG.version_line(texts[p], 'v1.0') for p in (EXC, ALP)}
    heads = {p: texts[p].split(NL)[vl[p] - 1] if vl[p] else '' for p in (EXC, ALP)}
    today = time.strftime('%Y-%m-%d', time.gmtime())
    case(today == DATE and all(h.strip() == 'v1.0, %s' % DATE for h in heads.values()), '(5)(c): the act`s date by this tool %s ; the head lines %s' % (
        today, ' ; '.join('%s :%s %r' % (p.split('/')[-1][:24], vl[p], heads[p]) for p in (EXC, ALP))))
    titles = {p: LG.title_of(texts[p]) for p in (EXC, ALP)}
    case(all(titles.values()), 'each paper`s title read from its own head')
    imgs = re.findall(r'^!\[[^\]]*\]\(([^)]+)\)$', texts[ALP], re.M)
    want_imgs = ['figures/' + FIG1.split('/')[-1], 'figures/' + FIG2.split('/')[-1]]
    case(imgs == want_imgs, '(6)(b): the keystone`s image lines name the two figures as written: %s' % imgs)
    case(not re.findall(r'^!\[', texts[EXC], re.M), 'The Exclusion Argument has no image line')
    case(all(found[f].lstrip().startswith(b'<svg') or found[f].lstrip().startswith(b'<?xml') for f in (FIG1, FIG2)), 'each figure opens as an SVG')

    c9 = cells['1.5a-9']
    words = len(re.findall(r'\S+', texts[ALP]))
    tA = '<!-- b792 (R402)(6)(a) ROW UPDATE, %s, ROW 1.5a-9 -->' % DATE
    tB = '<!-- b792 (R402)(6)(a) DATED NOTES, %s, ROWS 1.5a-1 AND 1.5a-2 -->' % DATE
    tC = '<!-- b792 (R402)(6)(b) ROW ENTERED, %s, ROW %s -->' % (DATE, NEW_ID)
    foot = '*Appended by b792. No row above is edited. Nothing deposits.*'
    A = [tA, '', '## Row update — %s (1.5a-9; b792, under the author\'s ruling `(R402)`(6)(a): the next edition of the row written under a new name, '
         'the copy of record; fold into its table at next hand edit)' % DATE, '',
         'Appended; **no row above is edited.** The edition is a new file under the row, written byte for byte as the author delivered it '
         '(`(R402)`(2)(ad)); no earlier file of the row is edited. **The copy of record from this block:** `%s` (v1.0). **The pair, named '
         'outright:** the source `%s`, the edition `%s`; the new name on the author\'s word of 9 December 2026 (part 3 of `(R402)`, block [E], '
         '[P1]). It enters on the author\'s word at step zero (`(R402)`(3)(e)). Bank: relay `data/b792_files.json`. The paper goes to the gate '
         'of `(R402)`(8) at this act as a new entry: no edition of it is inside the gated repository.' % (EXC, SRC_9, EXC), '',
         '| row | ID | File and Version cells as they stand | the source the edition is written from | the edition: version and file '
         '| the edition\'s title | the edition\'s version line |', '|:--|:--|:--|:--|:--|:--|:--|',
         '| `REGISTRY.md:%d` | 1.5a-9 | %s, %s | `%s` | v1.0 (`%s`) | %s | `%s:%d` |' % (ROWS['1.5a-9'], c9[2], c9[3], SRC_9, EXC,
                                                                             titles[EXC].replace('|', '\\|'), EXC, vl[EXC]), '',
         '**Dated note, %s, b792, `(R402)`(6)(a) and [W8], at the row of The Four Presentations\' earlier edition:** the results of The Four '
         'Presentations of the Mechanism Exclusion that stand are carried by row 1.5a-9 at v1.0 (`%s`); its files stay as history of the research '
         'and are no copy of record for any claim; superseded.' % (DATE, EXC), '', tA, '', foot]
    B = [tB, '', '## Dated notes — %s (1.5a-1, 1.5a-2; b792, under the author\'s ruling `(R402)`(6)(a) and [W8])' % DATE, '',
         'Appended; **no row above is edited.** One note at each row whose paper The Exclusion Argument takes in.', '']
    for rid in ('1.5a-1', '1.5a-2'):
        c = cells[rid]
        B.append('- **%s** (`REGISTRY.md:%d`, %s, %s): the results that stand are carried by row 1.5a-9 at v1.0 (`%s`); the file stays as history of '
                 'the research and is no copy of record for any claim; the row is superseded.' % (rid, ROWS[rid], c[1], c[2], EXC))
    B += ['', tB, '', foot]
    C = [tC, '', '## Row entered — %s (%s; b792, under the author\'s ruling `(R402)`(6)(b): a new row among the Phase 1.5 papers, the next free '
         'identifier after 1.5a-11; fold into its table at next hand edit)' % (DATE, NEW_ID), '',
         '| ID | Title | File | Version | Conf | Status | Words | Provenance |', '|:---|:------|:-----|:--------|:-----|:-------|:------|:-----------|',
         '| %s | %s | `%s` | v1.0 | — | UNGRADED | %s | Entered %s (b792) under `(R402)`(6)(b), written byte for byte as the author delivered it '
         '(`(R402)`(2)(ad)), with its two figures `%s` and `%s` in the same commit, the names its two image lines hold; the paper goes to the gate of '
         '`(R402)`(8) at this act as a new entry. Bank: relay `data/b792_files.json` |' % (NEW_ID, titles[ALP].replace('|', '\\|'), ALP, format(words, ','),
                                                                                            DATE, FIG1, FIG2), '', tC, '', foot]
    add_blocks = [NL.join(A), NL.join(B), NL.join(C)]
    reg_new = reg + NL + (NL + NL).join(add_blocks) + NL
    add = reg_new[len(reg):]
    ur = LG.update_rows(reg_new)
    case(ur.get(EXC) == (ROWS['1.5a-9'], '1.5a-9'), '(6)(c): the edition finder on the composed REGISTRY names %s at row 1.5a-9 :%d (%s)' % (
        EXC.split('/')[-1], ROWS['1.5a-9'], ur.get(EXC)))
    case(EXC not in LG.update_rows(reg), 'PLANTED: the edition finder on REGISTRY at HEAD names no row for the new file')
    case(reg_new.encode('utf-8').startswith(reg.encode('utf-8')), 'REGISTRY.md: its HEAD bytes a prefix of the composed bytes (%d -> %d)' % (
        len(reg.encode('utf-8')), len(reg_new.encode('utf-8'))))
    I = KT.ids()
    case(KT.idvec(reg, I) == KT.idvec(reg_new, I) and len(I) >= 4, 'REGISTRY.md: identifiers not risen (%d read, never printed)' % len(I))
    case(all(KT.idvec(found[p].decode('utf-8', 'replace'), I) == [0] * (len(I) + 1) for p in found), 'the four files: no identifier and no account')
    odd = [i for i, l in enumerate(add.split(NL), 1) if l.count('`') % 2]
    case(not odd, 'REGISTRY.md: every added line carries its backticks in pairs%s' % ((' ; ODD ' + str(odd)) if odd else ''))
    pz = LG.POSSESSIVE.findall(add)
    case(not pz, 'REGISTRY.md: no backtick possessive in the added lines%s' % ((' ; ' + str(pz[:6])) if pz else ''))
    rf = RI.refusals(reg, reg_new)
    case(not rf, 'REGISTRY.md: no ledger row whose ID the file already holds%s' % ((' ; ' + str(rf)) if rf else ''))
    case(HM.count(add) == 0 and all(HM.count(found[p].decode('utf-8', 'replace')) == 0 for p in found), 'host forms in the added lines and in the four files: 0')
    import card as CD
    sc = CD.screens()
    sn = sum(len(v) for v in CD.screen_lines(add.split(NL), sc).values())
    case(sn == 0 and sc['word_read'] == 'READ', 'REGISTRY.md: the card`s screens over the added lines %d ; the [Q] word %s' % (sn, sc['word_read']))

    good = sum(1 for ok, _w in ctl if ok)
    W = ['b792 -- (R402)(6): TWO PAPERS ENTER AS FILES WITH THEIR REGISTRY ROWS AND NOTES, by tools/b792_files.py %s (%s); the papers` HEAD %s' % (
        mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), pp8), '',
         '### each file found by its size and sha256 below the intake place (never printed), written byte for byte; REGISTRY appended at its end.',
         '### (6)(c), THE EDITION FINDER: tools/b779_ledgers.py update_rows reads the edition`s path from a row-update table`s fifth cell and its row',
         '### from the first, by no stem: the new name under row 1.5a-9 needs the row update alone, and no tool is mended.', '',
         '## THE FILES: path | bytes | sha256']
    W += ['  %s | %d | %s' % (p, len(found[p]), sha(found[p])) for p, _z, _w in FILES]
    W += ['', '## THE TITLES AND VERSION LINES (each from the paper`s own head)']
    W += ['  %s :1 %s ; :%s %s' % (p.split('/')[-1], titles[p], vl[p], heads[p]) for p in (EXC, ALP)]
    W += ['', '## THE REGISTRY TEXTS: 1.5a-9 row update with its dated note ; dated notes at 1.5a-1 and 1.5a-2 ; row %s entered (words %s)' % (NEW_ID, format(words, ','))]
    W += ['', '## THE CONTROLS'] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    verdict = '### ### **(6): FILES %d OF 4 ; REGISTRY TEXTS 3 ; CONTROLS %d OF %d AS WANTED ; %s.**' % (len(found), good, len(ctl), 'WRITTEN' if mode == 'write' else 'DRY')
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
    back = {}
    for p, _z, _w in FILES:
        q = os.path.join(K.PP, p)
        os.makedirs(os.path.dirname(q), exist_ok=True)
        with open(q, 'xb') as fh:
            fh.write(found[p])
        back[p] = open(q, 'rb').read() == found[p]
    with open(os.path.join(K.PP, REG), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(reg_new)
    back[REG] = open(os.path.join(K.PP, REG), 'rb').read() == reg_new.encode('utf-8')
    rb = '## READ BACK: ' + ' ; '.join('%s %s' % (p.split('/')[-1], 'EQUAL' if ok else 'DIFFERS') for p, ok in back.items())
    print(rb)
    if not all(back.values()):
        sys.exit('### A READ BACK DIFFERS')
    J = dict(act=ACT, at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), pp_head=LG.git('rev-parse', 'HEAD')[1].decode().strip(),
             files=[dict(path=p, bytes=len(found[p]), sha256=sha(found[p])) for p, _z, _w in FILES], new_id=NEW_ID, words=words,
             registry=dict(old_bytes=len(reg.encode('utf-8')), new_bytes=len(reg_new.encode('utf-8')), sha=sha(reg_new)),
             controls=[dict(ok=ok, words=w) for ok, w in ctl], verdict=verdict)
    with open(BANK_TXT, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(out + NL + rb + NL)
    with open(BANK_JSON, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(json.dumps(J, ensure_ascii=False, indent=1) + NL)
    print('written the four files and REGISTRY.md in the papers` working copy ; data/b792_files.txt ; data/b792_files.json')
    return 0


def main(argv):
    if len(argv) >= 2 and argv[0] in ('dry', 'write') and os.path.isdir(argv[1]):
        return run(argv[0], argv[1])
    sys.exit('usage: tools/b792_files.py dry|write <intake folder>')


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
