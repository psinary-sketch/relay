# -*- coding: utf-8 -*-
"""tools/b781_gate.py -- b781, (R391)(6)(b) AND b775's PART 2 (S)(3): THE GATE, LINES (a) TO (e), FOR A PLACE TO STAND v7.1
(day1/A_Place_to_Stand_v7_1.md, written under (R391)(5)), AGAINST THE ELEVEN PAPERS INSIDE THE GATED REPOSITORY OTHER THAN ITS OWN EARLIER
EDITION (A_Place_to_Stand_v6_1.md, set apart by its file name). b780's gate (tools/b780_gate.py) carried for this edition: its readers taken
from b775's and b779's tools by import and unchanged; its parts set to (R391)(6)(b) as the clause words them. Committed before any run.

  python -X utf8 -I -u tools/b781_gate.py check [--bank]    the lines printed; --bank writes data/b781_gate_APTS.txt and
                                                            data/b781_sweep_APTS.txt (mode x)

(a) to (c): b775's gate tool's own readers (tools/b775_gate.py line_a, line_b, line_c and report) through b776's two readings, each yield
    printed, as b779's and b780's gates ran them. BESIDE (a): every line of v7.1 naming an edition of the monograph (v6.1, v7.0, v7.1), for
    the seat's read of whether the edition names itself as it is.
(b) BESIDE IT ((6)(b), "Its line (b) is the builder's"): the builder in its check mode before any question (relay
    data/b781_builder_check.txt, its foot); the report's lines naming the two declarations whose rows part 2's keys write (family_theorem,
    row K3 by its full name; Voice7Witness.hadamard_does_not_enforce_online, the row taken under T8), for the seat's read.
(c) BESIDE IT ((6)(b), (7)): tools/refcompare.py is not run. The reference lines are v7.0's but for the Mathlib line: a control sets v7.1's
    reference lines beside v7.0's, one line differing, the Mathlib line; that line's revisions are set beside the table of pins in v7.1 and
    the manifest revisions of data/b780_pins.txt. Block [MAP] of (R390) (data/b780_texts.txt :17-:18) stands as b780 read it, each entry
    beside v7.1's lines naming its work and the row it names, the entry "Hilbert" printed WITHDRAWN by corrigendum line (bj).
(d) THE FRAME ((6)(b)): FP-3 as data/b780_texts.txt :20 gives it, b776's second read (relay data/b776_fp3_read_2.txt :92), its four struck
    pointers staying struck; each chapter or section it points to set beside v7.1's heading of that number and its span, for the seat's read.
(e) MUTUAL LIGHT: b775's sweep (tools/b775_sweep.py report) of the edition against each paper inside the gated repository's clone (the
    worklist's GATED_DIR, clean and at its remote's main) other than v6.1; banked; it decides nothing. BESIDE IT ((6)(b)): for the pairs
    b780's gate read listed under its ITEM 4 (relay data/b780_gate_read_APTS.txt :108-:117), the grade word of each side, v7.1's rows and
    the rows of the five papers inside, each read at its line.
(f) THE AUTHOR'S WORD: one question, enter or not, whatever the gate prints ((6)(d)); the word of 3 December 16:48 is not used. The tool
    enters nothing and decides nothing. No identifier stands in a bank: the needles of b775's gate (live) and the keys tool's identifiers are
    read before it is written, and the host mask counts none.
"""
import io
import json
import os
import re
import sys

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b775_gate as G             # noqa: E402
import b775_sweep as SW           # noqa: E402
import b775_safe_leanmap as LM    # noqa: E402
import b775_safe_papermap as PM   # noqa: E402
import b781_worklist as K         # noqa: E402
import b779_gate as BG            # noqa: E402
import hostmask as HM             # noqa: E402

NL = '\n'
ROOT = 'D:/'
KEY, TITLE, B775_KEY = 'APTS', 'A Place to Stand', 'P3'
EDITION, SOURCE, EARLIER = 'day1/A_Place_to_Stand_v7_1.md', 'day1/A_Place_to_Stand_v7_0.md', 'A_Place_to_Stand_v6_1.md'
N_INSIDE = 11                                                        # ### twelve inside by b779's closing, b780 entering none, v6.1 set apart
MAP_BANK, MAP_AT = 'data/b780_texts.txt', (17, 18)
MAP_LEADS = ('  A PLACE TO STAND v7.0: ', '  THE EPIGRAPHS: ')
WITHDRAWN = {('EPIGRAPH', 'Hilbert'): 'WITHDRAWN BY CORRIGENDUM LINE (bj) (relay data/b781_corrigendum.txt)'}
FINDBANK = 'data/b780_sources_find.txt'
FP_TEXT, FP_TEXT_AT = 'data/b780_texts.txt', 20
FP_BANK, FP_AT = 'data/b776_fp3_read_2.txt', 92
FP_HEAD = '## FP-3 AFTER THE READ, for the gate`s line (d): "'
POINTERS = (('POINTER 1', '(Chapters 8, 10 and 15, and §28.5)', [8, 10, 15], ['28.5']),
            ('POINTER 2', '(Chapters 1, 2, 4 to 6, 15 and 16)', [1, 2, 4, 5, 6, 15, 16], []),
            ('POINTER 3', '(Chapters 9, 10 and 18)', [9, 10, 18], []),
            ('POINTER 4', '(Chapters 16 and 21 to 23)', [16, 21, 22, 23], []),
            ('POINTER 5', 'in Chapter 19 and §27.3', [19], ['27.3']),
            ('POINTER 6', 'in Chapter 17', [17], []))
NEW_DECLS = ('family_theorem', 'hadamard_does_not_enforce_online')
BUILDER_BANK = 'data/b781_builder_check.txt'
PINS_BANK = 'data/b780_pins.txt'
# ### ITEM 4 of b780's gate read: the monograph's rows in v7.1 and the five papers' rows inside, (file, line, row label)
ITEM4_MONO = ((1905, 'T8'), (1911, 'T8'), (1912, 'T8'), (1927, 'I5'), (1928, 'I5'))
ITEM4_IN = (('Exhaustive_Enumeration_v3_1.md', 128, 'M5'), ('Seven_Mechanism_Classes_v5_0.md', 231, 'C4'),
            ('Seven_Mechanism_Classes_v5_0.md', 234, 'C7'), ('Silence_of_Foundations_v3_1.md', 172, 'S10'),
            ('Which_Structure_Confines_v3_1_0.md', 171, 'E12'), ('THE_UNCONDITIONAL_SURROUND_v1_3.md', 168, 'F6'))
VER71, VER70 = '*v7.1, 2026-12-05*', '*v7.0, 2026-12-05*'
GRADE_RX = re.compile(r'ENCODES(?:-CONCLUSION)?|DERIVES|INTERFACES|SHELL')
SELF_RX = re.compile(r'(?<![\w.])v(?:6\.1|7\.0|7\.1)(?![\w]|\.\d)')
SWEEP_HEAD = BG.SWEEP_HEAD
GATE_HEAD, D_MARK, E_MARK, F_MARK, V_MARK = BG.GATE_HEAD, BG.D_MARK, BG.E_MARK, BG.F_MARK, BG.V_MARK
die, utc, sha, rel, git = BG.die, BG.utc, BG.sha, BG.rel, BG.git


def clone_state():
    gd = K.GATED_DIR
    _r, st = git(gd, 'status', '--porcelain', '--untracked-files=all')
    _r, h = git(gd, 'rev-parse', 'HEAD')
    _r, om = git(gd, 'rev-parse', 'origin/main')
    return gd, st.decode().strip(), h.decode().strip(), om.decode().strip()


def map_entries():
    """[(group, name, row)] from (R390)'s [MAP] lines, as b780 read them"""
    P = io.open(rel(MAP_BANK), encoding='utf-8').read().split(NL)
    out = []
    for n, lead in zip(MAP_AT, MAP_LEADS):
        l = P[n - 1]
        if not l.startswith(lead):
            die('%s :%d DOES NOT OPEN %r' % (MAP_BANK, n, lead.strip()))
        for e in l[len(lead):].rstrip('.').split(' ; '):
            nm, _eq, row = e.partition(' = ')
            out.append(('REFERENCE' if n == MAP_AT[0] else 'EPIGRAPH', nm.strip(), row.strip()))
    return out


def references(text):
    """the reference lines: each non-blank paragraph line after the heading '## References'"""
    L = text.split(NL)
    at = [i for i, l in enumerate(L) if l.strip() == '## References']
    if len(at) != 1:
        die('THE EDITION HOLDS %d HEADINGS "## References"' % len(at))
    return [(i + 1, L[i]) for i in range(at[0] + 1, len(L)) if L[i].strip() and not L[i].startswith('#')]


def row_state(row, find_text):
    """each row a [MAP] entry names, read where it stands"""
    out = []
    for part in re.split(r',\s*| and ', row):
        part = part.strip()
        m = re.fullmatch(r'V(\d+)', part)
        if m:
            lab = 'SRC-V%s' % m.group(1)
            hit = [l for l in find_text.split(NL) if l.startswith('  %s ' % lab) and '| FOUND |' in l]
            out.append('%s %s' % (lab, 'FOUND (b780`s finder`s bank)' if len(hit) == 1 else 'NOT FOUND IN b780`s FINDER`S BANK'))
            continue
        m = re.fullmatch(r'(b77\d):(SRC-[A-Z]*\d+)', part)
        if m:
            bank = 'data/%s_sources.txt' % m.group(1)
            _r, b = git(RELAY, 'show', 'HEAD:%s' % bank)
            ks = [i for i, l in enumerate(b.decode('utf-8', 'replace').split(NL), 1) if re.match(r'^  %s\s' % re.escape(m.group(2)), l)]
            out.append('%s %s' % (part, ('ROW AT %s :%s' % (bank, ', :'.join(str(k) for k in ks))) if ks else 'NOT IN %s AT HEAD' % bank))
            continue
        m = re.fullmatch(r'(data/\S+\.txt)', part)
        if m:
            r_, b = git(RELAY, 'show', 'HEAD:%s' % m.group(1))
            out.append('%s %s' % (part, ('AT HEAD, %d lines' % b.decode('utf-8', 'replace').count(NL)) if r_ == 0 else 'NOT AT HEAD'))
            continue
        out.append('%s (as part 3 of (R390) words it; for the seat`s read)' % part)
    return out


def chapter_spans(text):
    L = text.split(NL)
    hs = [(i + 1, l) for i, l in enumerate(L) if l.startswith('# ')]
    out = {}
    for j, (i, l) in enumerate(hs):
        m = re.match(r'^# Chapter (\d+): (.*)$', l)
        if m:
            end = hs[j + 1][0] - 1 if j + 1 < len(hs) else len(L)
            out[int(m.group(1))] = (i, end, m.group(2).strip())
    return out


def section_at(text, sec):
    L = text.split(NL)
    return [(i + 1, l.strip()) for i, l in enumerate(L) if re.match(r'^#{2,4} %s(?:[.:\s]|$)' % re.escape(sec), l)]


def cells(line):
    c = [x.strip() for x in line.split('|')]
    return c[1:-1] if len(c) >= 3 else []


def grades(line):
    """the grade words of a row, cell by cell: [(cell index, the cell's grade words)]"""
    return [(j, GRADE_RX.findall(c)) for j, c in enumerate(cells(line)) if GRADE_RX.search(c) and j >= 2]


def pin_table(text):
    """{kernel: the Mathlib cell} from the table headed '| Kernel | Tag and commit | Toolchain | Mathlib |'"""
    L = text.split(NL)
    at = [i for i, l in enumerate(L) if l.startswith('| Kernel | Tag and commit | Toolchain | Mathlib |')]
    if len(at) != 1:
        die('THE EDITION HOLDS %d TABLES OF PINS' % len(at))
    out, i = {}, at[0] + 2
    while i < len(L) and L[i].startswith('| '):
        c = cells(L[i])
        out[c[0]] = (i + 1, c[3])
        i += 1
    return out


def check(bank):
    eds = json.load(io.open(rel('data/b781_editions.json'), encoding='utf-8'))['papers']
    if len(eds) != 1 or eds[0]['edition'] != EDITION or eds[0]['verdict'] != 'EQUAL':
        die('THE EDITIONS BANK DOES NOT NAME %s, EQUAL, ALONE' % EDITION)
    pb = eds[0]
    rc, blob = git(K.PP, 'show', 'HEAD:%s' % EDITION)
    if rc != 0:
        die('%s NOT AT THE PAPERS` HEAD' % EDITION)
    work = open(os.path.join(K.PP, *EDITION.split('/')), 'rb').read()
    if work != blob or sha(blob) != pb['comp_sha']:
        die('%s: THE WORKING FILE, THE BLOB AT HEAD AND THE EDITIONS BANK DO NOT AGREE' % EDITION)
    text = blob.decode('utf-8')
    src = git(K.PP, 'show', 'HEAD:%s' % SOURCE)[1].decode('utf-8')
    ctl = []
    gd, st, h, om = clone_state()
    if st or h != om:
        die('THE GATED CLONE NOT CLEAN AT ITS REMOTE`S MAIN (status %s ; HEAD %s ; origin/main %s)' % (bool(st), h[:8], om[:8]))
    inside = PM.papers_in(gd)
    et = PM.title_of(text) or TITLE
    same = [p for p in inside if PM.fold(p[1]) == PM.fold(et) or p[0] == EARLIER]
    if [p[0] for p in same] != [EARLIER]:
        die('THE PAPERS SET APART ARE %s, NOT [%s]' % ([p[0] for p in same], EARLIER))
    inside = [p for p in inside if p not in same]
    ctl.append(('the papers inside the clone at %s other than v6.1: %d, wanted %d' % (h[:8], len(inside), N_INSIDE), len(inside) == N_INSIDE))
    TL = text.split(NL)
    # ### beside (a): the editions the text names
    selfl = [(i, l) for i, l in enumerate(TL, 1) if SELF_RX.search(l)]
    abes = ['## (a) BESIDE IT: EVERY LINE OF v7.1 NAMING AN EDITION OF THE MONOGRAPH (v6.1, v7.0, v7.1), for the seat`s read of whether the edition '
            'names itself as it is: %d line(s)' % len(selfl)]
    for i, l in selfl:
        hits = sorted(set(SELF_RX.findall(l)))
        m = SELF_RX.search(l)
        a = max(0, m.start() - 120)
        abes.append('    v7.1 :%d [%s] ...%s...' % (i, ', '.join(hits), l[a:m.end() + 160].strip()))
    # ### (e) the sweep
    srep = SW.report(KEY, et, text, inside, LM.Kernels(ROOT), SW.read_claims(), same)
    SL = srep.rstrip(NL).split(NL)
    if not SL[0].startswith(SWEEP_HEAD):
        die('THE SWEEP REPORT`S HEAD NOT FOUND')
    SL[0] = ('b781 -- (S)(5) THE SWEEP FOR MUTUAL LIGHT, FOR %s v7.1 (%s) AGAINST THE %d PAPERS INSIDE THE GATED REPOSITORY`S CLONE AT %s OTHER '
             'THAN ITS OWN EARLIER EDITION (%s, set apart), at %s, by tools/b781_gate.py through tools/b775_sweep.py`s report (the claims of '
             '(S)(5)(iv): relay data/b775_claims.txt). It prints; it decides nothing.' % (TITLE, EDITION, len(inside), h[:8], EARLIER, utc()))
    srep = NL.join(SL) + NL
    sverdict = SL[-1].strip('#* ').rstrip('.')
    # ### (e) beside it: ITEM 4's pairs, each side's grade word
    sweep_lines = ['## (e) MUTUAL LIGHT: banked for the read, relay data/b781_sweep_APTS.txt; the papers inside at the clone`s %s, its own earlier '
                   'edition (%s) set apart: %s ; its verdict: %s' % (h[:8], EARLIER, ' ; '.join('*%s*' % p[1] for p in inside), sverdict),
                   '  BESIDE IT ((R391)(6)(b)): THE PAIRS b780`S GATE READ LISTED UNDER ITS ITEM 4 (relay data/b780_gate_read_APTS.txt :108-:117), THE '
                   'GRADE WORD OF EACH SIDE, each row read at its line, for the seat`s read:', '    THE MONOGRAPH, v7.1:']
    n4 = 0
    for n, lab in ITEM4_MONO:
        c = cells(TL[n - 1])
        ok = bool(c) and c[0] == lab
        n4 += ok
        sweep_lines.append('      :%d %s %s -- %s' % (n, lab, (c[1][:90] if len(c) > 1 else ''), ' ; '.join('cell %d: %s' % (j, ', '.join(w)) for j, w in grades(TL[n - 1]))
                                                       if ok else 'NOT THE ROW NAMED'))
    sweep_lines.append('    THE FIVE PAPERS INSIDE, at the clone`s %s:' % h[:8])
    for f, n, lab in ITEM4_IN:
        rc_, b = git(gd, 'show', 'HEAD:%s' % f)
        PL = b.decode('utf-8', 'replace').split(NL) if rc_ == 0 else []
        c = cells(PL[n - 1]) if 0 < n <= len(PL) else []
        ok = bool(c) and c[0] == lab
        n4 += ok
        sweep_lines.append('      %s :%d %s -- %s' % (f, n, lab, ' ; '.join('cell %d: %s' % (j, ', '.join(w)) for j, w in grades(PL[n - 1]))
                                                     if ok else 'NOT THE ROW NAMED (rows %s at %s)' % (lab, ', '.join(':%d' % (k + 1) for k, l in enumerate(PL) if cells(l)[:1] == [lab]) or 'none')))
    ctl.append(('ITEM 4`s rows, each its label at the line named: %d of %d' % (n4, len(ITEM4_MONO) + len(ITEM4_IN)), n4 == len(ITEM4_MONO) + len(ITEM4_IN)))
    # ### (d) the frame
    fpt = io.open(rel(FP_TEXT), encoding='utf-8').read().split(NL)[FP_TEXT_AT - 1]
    ctl.append(('%s :%d is [FP] and names %s :%d' % (FP_TEXT, FP_TEXT_AT, FP_BANK, FP_AT), fpt.startswith('---- [FP] ') and ('%s :%d' % (FP_BANK, FP_AT)) in fpt))
    fl = io.open(rel(FP_BANK), encoding='utf-8').read().split(NL)[FP_AT - 1]
    if not fl.startswith(FP_HEAD) or not fl.endswith('"'):
        die('%s :%d IS NOT FP-3 AFTER THE READ' % (FP_BANK, FP_AT))
    para = fl[len(FP_HEAD):-1]
    found = [p for p in POINTERS if para.count(p[1]) == 1]
    ctl.append(('FP-3`s six pointers, each found once in the paragraph as b776`s second read left it: %d of 6' % len(found), len(found) == 6))
    CS = chapter_spans(text)
    CS0 = chapter_spans(src)
    frame = ['## (d) THE FRAME: FP-3 as data/b780_texts.txt :%d gives it, relay %s :%d, b776`s second read, its four struck pointers (Chapters 3, 13, '
             '14 and 24) staying struck; banked here with the entry and printed in no paper' % (FP_TEXT_AT, FP_BANK, FP_AT), '  ' + para,
             '  EACH PLACE IT POINTS TO, BESIDE v7.1`S HEADING OF THAT NUMBER AND ITS SPAN, for the seat`s read by that bank`s reading (1); a pointer the '
             'text does not bear out is struck by the seat and printed. CHAPTERS IN v7.1 %d ; THE SAME HEADINGS AS v7.0 %s' % (
                 len(CS), {k: v[2] for k, v in CS.items()} == {k: v[2] for k, v in CS0.items()})]
    nplaces = 0
    for lab, words, chs, secs in POINTERS:
        frame.append('    %s %s' % (lab, words))
        for c in chs:
            nplaces += 1
            s = CS.get(c)
            frame.append('      Chapter %d: %s' % (c, (':%d-:%d %s' % s) if s else 'NO HEADING OF THAT NUMBER IN v7.1'))
        for sc in secs:
            nplaces += 1
            hs = section_at(text, sc)
            frame.append('      §%s: %s' % (sc, ' ; '.join(':%d %s' % x for x in hs) or 'NO HEADING OF THAT NUMBER IN v7.1'))
    ctl.append(('FP-3`s places: %d, wanted 21 (b776`s 25 less its 4 struck)' % nplaces, nplaces == 21))
    # ### (c) beside it: the reference lines against v7.0's, the Mathlib line against the pins, [MAP] as b780 read it
    R, R0 = references(text), references(src)
    diff = [(a, b) for a, b in zip(R, R0) if a[1] != b[1]]
    # ### the lines after the heading run to the file's end, the edition's version line among them (key B71-V2): repair of 15:39Z, before any bank
    dm = [d for d in diff if d[0][1].startswith('Mathlib Community')]
    dv = [d for d in diff if VER71 in d[0][1] and d[1][1] == d[0][1].replace(VER71, VER70)]
    ref_ok = len(R) == len(R0) and len(diff) == 2 and len(dm) == 1 and len(dv) == 1
    ctl.append(('the lines after the heading References in v7.1 those of v7.0 but for the Mathlib line and the edition`s version line (key B71-V2): '
                '%d against %d, differing %d (the Mathlib line %s ; the version line %s)' % (
                    len(R), len(R0), len(diff), ':%d' % dm[0][0][0] if dm else 'NONE', ':%d' % dv[0][0][0] if dv else 'NONE'), ref_ok))
    planted0 = [(R0[0][0], R0[0][1] + 'x')] + R0[1:]
    pd = [1 for a, b in zip(R, planted0) if a[1] != b[1]]
    ctl.append(('PLANTED: v7.0 with one more reference line changed refused (differing %d)' % len(pd), len(pd) != 2))
    ml = dm[0][0] if dm else (None, '')
    revs = set(re.findall(r'\b([0-9a-f]{8})\b', ml[1]))
    PT = pin_table(text)
    trev = {k: re.findall(r'`([0-9a-f]{8,})`', v[1]) for k, v in PT.items()}
    tset = {r[:8] for v in trev.values() for r in v}
    ctl.append(('the Mathlib line`s revisions %s ; the table of pins` Mathlib revisions %s ; %s' % (
        ', '.join(sorted(revs)), ', '.join(sorted(tset)), 'THE SAME' if revs == tset else 'NOT THE SAME'), revs == tset and bool(revs)))
    pins = io.open(rel(PINS_BANK), encoding='utf-8').read()
    man = dict(re.findall(r'^## (SIDE-[\w-]+) \(keys[^\n]*\n(?:(?!## )[^\n]*\n)*?\s+lean-toolchain at \w+: [^\n]*; lake-manifest\.json at \w+: \d+ packages, mathlib rev ([0-9a-f]{40})', pins, re.M))
    ctl.append(('PLANTED: the manifest reader over a section with no manifest followed by one with a manifest names only the second', dict(re.findall(
        r'^## (SIDE-[\w-]+) \(keys[^\n]*\n(?:(?!## )[^\n]*\n)*?\s+lean-toolchain at \w+: [^\n]*; lake-manifest\.json at \w+: \d+ packages, mathlib rev ([0-9a-f]{40})',
        '## SIDE-a (keys x)\n  lean-toolchain at 1: t ; lake-manifest.json at 1: NO FILE\n## SIDE-b (keys y)\n  lean-toolchain at 2: t ; '
        'lake-manifest.json at 2: 9 packages, mathlib rev ' + 'a' * 40 + '\n', re.M)) == {'SIDE-b': 'a' * 40}))
    pin_ok = all(k in man and any(man[k].startswith(r) for r in trev.get(k, [])) for k in ('SIDE-trivium', 'SIDE-cosmo'))
    ctl.append(('data/b780_pins.txt`s manifest revisions for SIDE-trivium and SIDE-cosmo, each the table`s: %s' % (
        ' ; '.join('%s %s' % (k, man.get(k, 'NONE')[:10]) for k in ('SIDE-trivium', 'SIDE-cosmo'))), pin_ok))
    ME = map_entries()
    ft = io.open(rel(FINDBANK), encoding='utf-8').read()
    cbes = ['## (c) BESIDE IT ((R391)(6)(b), (7)): tools/refcompare.py NOT RUN; THE REFERENCE LINES v7.0`S BUT FOR THE MATHLIB LINE, THE EDITION`S '
            'VERSION LINE BENEATH THEM SET APART (THE CONTROL ABOVE); '
            'THE MATHLIB LINE BESIDE THE TABLE OF PINS AND data/b780_pins.txt; BLOCK [MAP] OF (R390) (data/b780_texts.txt :%d-:%d) AS b780 READ IT, EACH '
            'ENTRY BESIDE v7.1`S LINES NAMING ITS WORK AND THE ROW IT NAMES, for the seat`s hand read: ENTRIES %d (REFERENCE %d, EPIGRAPH %d, '
            'WITHDRAWN %d) ; REFERENCE LINES IN v7.1 %d' % (MAP_AT[0], MAP_AT[1], len(ME), sum(1 for e in ME if e[0] == 'REFERENCE'),
                                                            sum(1 for e in ME if e[0] == 'EPIGRAPH'), sum(1 for e in ME if (e[0], e[1]) in WITHDRAWN), len(R)),
            '  THE MATHLIB LINE: v7.1 :%s %s' % (ml[0], ml[1].strip()[:420]),
            '  THE TABLE OF PINS: ' + ' ; '.join(':%d %s %s' % (v[0], k, v[1]) for k, v in PT.items()),
            '  data/b780_pins.txt, THE MANIFESTS: ' + ' ; '.join('%s mathlib rev %s' % kv for kv in sorted(man.items()))]
    for grp, nm, row in ME:
        first = nm.split(' (')[0].split(' and ')[0].strip()
        if grp == 'REFERENCE':
            hits = [(i, l) for i, l in R if re.match(r'^\W*%s\b' % re.escape(first), l)]
        else:
            hits = [(i + 1, l) for i, l in enumerate(TL) if l.startswith('>') and re.search(r'\b%s\b' % re.escape(first), l)]
        wd = WITHDRAWN.get((grp, nm))
        cbes.append('    [%s] %s = %s%s' % (grp, nm, row, (' -- ' + wd) if wd else ''))
        cbes.append('      THE ROW: %s' % ' ; '.join(row_state(row, ft)))
        cbes += ['      v7.1 :%d %s' % (i, l.strip()[:420]) for i, l in hits] or ['      v7.1: NO LINE OPENING WITH %r' % first]
    # ### (a) to (c) by b775's readers
    reach = G.jload(G.REACH)
    lb = G.line_b(KEY, text, G.Kern(ROOT), reach)
    y1, y2 = BG.reach_by_name(lb, BG.reach_index(reach))
    c1, c2 = BG.line_c_both(text, G.pp_bibliography())
    rep = G.report(KEY, EDITION, G.line_a(text), lb, c2, sweep='<<E>>')
    RL = rep.rstrip(NL).split(NL)
    bfoot = io.open(rel(BUILDER_BANK), encoding='utf-8').read().rstrip(NL).split(NL)[-1]
    bdec = ['## (b) BESIDE IT ((R391)(6)(a), (b)): THE BUILDER IN ITS CHECK MODE BEFORE ANY QUESTION (relay %s): %s' % (BUILDER_BANK, bfoot.strip('#* ')),
            '  THE REPORT`S LINES NAMING THE TWO DECLARATIONS WHOSE ROWS PART 2`S KEYS WRITE, for the seat`s read (a declaration at a line its row does '
            'not state is an item under (6)(c))']
    nd = 0
    for d in NEW_DECLS:
        got = [l for l in RL if re.search(r'(?<![\w.])(?:[\w.]+\.)?%s(?![\w])' % re.escape(d), l)]
        nd += bool(got)
        bdec.append('    %s: %d line(s) of the report' % (d, len(got)))
        bdec += ['      | ' + l.strip()[:400] for l in got]
    ctl.append(('the builder`s check bank read: %s' % ('REFUSED 0' if 'v7.1 REFUSED 0' in bfoot else 'NOT REFUSED 0'), 'v7.1 REFUSED 0' in bfoot))
    ctl.append(('the two declarations, each named by a line of the report: %d of 2' % nd, nd == 2))
    if not RL[0].startswith(GATE_HEAD):
        die('THE GATE REPORT`S HEAD NOT FOUND')
    RL[0] = 'b781 -- (S)(3) THE GATE, LINES (a) TO (e), FOR %s (%s v7.1, %s) at %s, by tools/b781_gate.py through tools/b775_gate.py`s readers' % (
        KEY, TITLE, EDITION, utc())
    for mk in (D_MARK, E_MARK, F_MARK):
        if RL.count(mk) != 1:
            die('THE MARKER %r FOUND %d TIMES' % (mk[:30], RL.count(mk)))
    i = RL.index(D_MARK)
    if RL[i + 1] != E_MARK or RL[i + 2] != F_MARK:
        die('THE MARKERS (d), (e), (f) NOT IN ONE RUN')
    fw = ['## (f) THE AUTHOR`S WORD: one question, enter or not, whatever the gate prints ((R391)(6)(d)); the word of 2026-12-03 16:48 is not '
          'used; this tool enters nothing and decides nothing']
    RL[i:i + 3] = abes + cbes + bdec + frame + sweep_lines + fw
    if not RL[-1].endswith(V_MARK) or RL[-1].count(V_MARK) != 1:
        die('THE GATE REPORT`S VERDICT NOT IN ITS FORM')
    ok = all(c for _w, c in ctl)
    RL[-1] = RL[-1][:-len(V_MARK)] + (
        ' ; (a) BESIDE IT: %d LINE(S) NAMING AN EDITION, FOR THE SEAT`S READ ; (b) BESIDE IT: THE BUILDER REFUSED 0, THE TWO DECLARATIONS %d OF 2 '
        'NAMED BY THE REPORT ; (c) BESIDE IT: THE REFERENCE LINES v7.0`S BUT FOR THE MATHLIB LINE, ITS REVISIONS THE TABLE`S, [MAP] ENTRIES %d '
        '(1 WITHDRAWN), FOR THE SEAT`S HAND READ, refcompare.py NOT RUN ; (d) FP-3 BANKED HERE, POINTERS 6, PLACES %d, FOR THE SEAT`S READ ; (e) THE '
        'SWEEP AGAINST %d PAPERS INSIDE BANKED, v6.1 SET APART, %s ; ITEM 4`S ROWS %d, EACH SIDE`S GRADE WORD PRINTED ; THE TOOL`S CONTROLS %d OF %d '
        'AS WANTED ; (f) ONE QUESTION TO THE AUTHOR, ENTER OR NOT.**' % (len(selfl), nd, len(ME), nplaces, len(inside),
                                                                         sverdict.split(':')[-1].strip()[:120], n4,
                                                                         sum(1 for _w, c in ctl if c), len(ctl)))
    RL[-1] = RL[-1].replace('THE GATE FOR TEXT %s:' % KEY, 'THE GATE FOR %s v7.1 (%s):' % (TITLE, KEY), 1)
    out = NL.join(RL) + NL
    hdr = ('### the edition: %s, %d bytes, sha256 %s, at the papers` HEAD %s, equal to its working file and to the editions bank`s composition'
           % (EDITION, len(blob), sha(blob)[:16], git(K.PP, 'rev-parse', '--short=8', 'HEAD')[1].decode().strip()))
    rl = ('### line (b)`s reach column, two readings, each yield printed: b775`s %s ; b776`s, by the declaration`s kernel, tag and full name in '
          'b775`s reach bank (relay data/b775_reach.json), %s ; b775`s text of this paper %s' % (
              ', '.join('%s %d' % kv for kv in sorted(y1.items())) or 'none', ', '.join('%s %d' % kv for kv in sorted(y2.items())) or 'none', B775_KEY))
    ctls = ['### THE TOOL`S CONTROLS: ' + ' ; '.join('%s -- %s' % (w, 'AS WANTED' if c else 'NOT AS WANTED') for w, c in ctl)]
    out = out.split(NL, 1)[0] + NL + hdr + NL + BG.lineage(c1, c2) + NL + rl + NL + ctls[0] + NL + out.split(NL, 1)[1]
    for s in (out, srep):
        if BG.ids_hit(s):
            die('A REPORT CARRIES AN IDENTIFIER (%d kind(s))' % len(BG.ids_hit(s)))
        if HM.count(s):
            die('A REPORT CARRIES A HOST FORM')
    print(out, end='')
    print('### the sweep, its verdict: %s' % sverdict)
    if not ok:
        die('A CONTROL OF THE TOOL NOT AS WANTED')
    if bank:
        for nm, s in (('data/b781_gate_APTS.txt', out), ('data/b781_sweep_APTS.txt', srep)):
            with open(rel(nm), 'x', encoding='utf-8', newline='\n') as f:
                f.write(s)
            print('written %s (%d bytes, sha256 %s)' % (nm, len(s.encode('utf-8')), sha(s)[:16]))
    return 0


def main(argv):
    if argv and argv[0] == 'check' and argv[1:] in ([], ['--bank']):
        return check(argv[1:] == ['--bank'])
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
