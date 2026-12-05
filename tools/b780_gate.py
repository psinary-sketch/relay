# -*- coding: utf-8 -*-
"""tools/b780_gate.py -- b780, (R390)(6) AND b775's PART 2 (S)(3): THE GATE, LINES (a) TO (e), FOR A PLACE TO STAND v7.0
(day1/A_Place_to_Stand_v7_0.md, written under (R390)(4)), AGAINST THE PAPERS INSIDE THE GATED REPOSITORY OTHER THAN ITS OWN EARLIER EDITION
(A_Place_to_Stand_v6_1.md, set apart by its file name). b779's gate (tools/b779_gate.py) carried for one paper: its readers taken from it
by import and unchanged, its parts of (R389)(7)(e) to (g) and its reference tool's bank left out ((R390)(6) and (7)). Committed before
any run.

  python -X utf8 -I -u tools/b780_gate.py check [--bank]    the lines printed; --bank writes data/b780_gate_APTS.txt and
                                                            data/b780_sweep_APTS.txt (mode x)

(a) to (c): b775's gate tool's own readers (tools/b775_gate.py line_a, line_b, line_c and report) through b776's two readings, each yield
    printed, as b779's gate ran them. (b) BESIDE IT ((6)(a)): the report's lines naming each of the six declarations the edition adds rows
    for (productLemma_holds, family_theorem; trivium_theorem, identity_formation_bijection, knill_laflamme_t1, SIDESystem), for the seat's
    read; a row the builder refuses, or a declaration at a line its row does not state, is an item under (6)(c).
(c) BESIDE IT ((6)(a), (7)): tools/refcompare.py is not run. Each entry of part 3's block [MAP] (data/b780_texts.txt :17-:18) is set beside
    the edition's reference lines or epigraph lines naming its work and beside the row it names (a row of [SRC] by the finder's bank; a row
    of an earlier bank, or a bank named by path, at HEAD), and every other reference line of the edition saying it was read is listed, each
    for the seat's hand read (AGREES, DIFFERS, or read and no row).
(d) THE FRAME ((6)(a)): FP-3 as b776's second read left it (relay data/b776_fp3_read_2.txt :92), its four struck pointers staying struck;
    each chapter or section it points to set beside v7.0's heading of that number and its span, for the seat's read by that bank's reading
    (1); a pointer the text does not bear out is struck by the seat and printed.
(e) MUTUAL LIGHT: b775's sweep (tools/b775_sweep.py report) of the edition against each paper inside the gated repository's clone (the
    worklist's GATED_DIR, clean and at its remote's main) other than v6.1; banked; it decides nothing. BESIDE IT: the six lines of part 3's
    block [L] (data/b780_texts.txt :31-:36), listed for the seat's read of the place in v7.0 that answers each line b779's closing lists.
(f) THE AUTHOR'S WORD: one question, enter or not, whatever the gate prints ((6)(c)); the word of 3 December 16:48 is not used. The tool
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
import b780_worklist as K         # noqa: E402
import b779_gate as BG            # noqa: E402
import hostmask as HM             # noqa: E402

NL = '\n'
ROOT = 'D:/'
KEY, TITLE, B775_KEY = 'APTS', 'A Place to Stand', 'P3'
EDITION, EARLIER = 'day1/A_Place_to_Stand_v7_0.md', 'A_Place_to_Stand_v6_1.md'
N_INSIDE = 11                                                        # ### twelve inside by b779's closing, v6.1 set apart
PART3, MAP_AT, L_AT = 'data/b780_texts.txt', (17, 18), (31, 32, 33, 34, 35, 36)
FINDBANK = 'data/b780_sources_find.txt'
FP_BANK, FP_AT = 'data/b776_fp3_read_2.txt', 92
FP_HEAD = '## FP-3 AFTER THE READ, for the gate`s line (d): "'
# ### FP-3's pointers as b776's second read left them (its :8-:90): each with the words that carry it in the paragraph
POINTERS = (('POINTER 1', '(Chapters 8, 10 and 15, and §28.5)', [8, 10, 15], ['28.5']),
            ('POINTER 2', '(Chapters 1, 2, 4 to 6, 15 and 16)', [1, 2, 4, 5, 6, 15, 16], []),
            ('POINTER 3', '(Chapters 9, 10 and 18)', [9, 10, 18], []),
            ('POINTER 4', '(Chapters 16 and 21 to 23)', [16, 21, 22, 23], []),
            ('POINTER 5', 'in Chapter 19 and §27.3', [19], ['27.3']),
            ('POINTER 6', 'in Chapter 17', [17], []))
NEW_DECLS = ('productLemma_holds', 'family_theorem', 'trivium_theorem', 'identity_formation_bijection', 'knill_laflamme_t1', 'SIDESystem')
SWEEP_HEAD = BG.SWEEP_HEAD
GATE_HEAD, D_MARK, E_MARK, F_MARK, V_MARK = BG.GATE_HEAD, BG.D_MARK, BG.E_MARK, BG.F_MARK, BG.V_MARK
die, utc, sha, rel, git = BG.die, BG.utc, BG.sha, BG.rel, BG.git


def clone_state():
    gd = K.GATED_DIR
    _r, st = git(gd, 'status', '--porcelain', '--untracked-files=all')
    _r, h = git(gd, 'rev-parse', 'HEAD')
    _r, om = git(gd, 'rev-parse', 'origin/main')
    return gd, st.decode().strip(), h.decode().strip(), om.decode().strip()


def part3():
    return io.open(rel(PART3), encoding='utf-8').read().split(NL)


def map_entries():
    """[(group, name, row)] from part 3's [MAP] lines"""
    P = part3()
    out = []
    for n, lead in zip(MAP_AT, ('  A PLACE TO STAND v7.0: ', '  THE EPIGRAPHS: ')):
        l = P[n - 1]
        if not l.startswith(lead):
            die('PART 3 :%d DOES NOT OPEN %r' % (n, lead.strip()))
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
            out.append('%s %s' % (lab, 'FOUND (the finder`s bank)' if len(hit) == 1 else 'NOT FOUND IN THE FINDER`S BANK'))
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
        out.append('%s (as part 3 words it; for the seat`s read)' % part)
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


def check(bank):
    eds = json.load(io.open(rel('data/b780_editions.json'), encoding='utf-8'))['papers']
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
    # ### (e) the sweep
    srep = SW.report(KEY, et, text, inside, LM.Kernels(ROOT), SW.read_claims(), same)
    SL = srep.rstrip(NL).split(NL)
    if not SL[0].startswith(SWEEP_HEAD):
        die('THE SWEEP REPORT`S HEAD NOT FOUND')
    SL[0] = ('b780 -- (S)(5) THE SWEEP FOR MUTUAL LIGHT, FOR %s v7.0 (%s) AGAINST THE %d PAPERS INSIDE THE GATED REPOSITORY`S CLONE AT %s OTHER '
             'THAN ITS OWN EARLIER EDITION (%s, set apart), at %s, by tools/b780_gate.py through tools/b775_sweep.py`s report (the claims of '
             '(S)(5)(iv): relay data/b775_claims.txt). It prints; it decides nothing.' % (TITLE, EDITION, len(inside), h[:8], EARLIER, utc()))
    srep = NL.join(SL) + NL
    sverdict = SL[-1].strip('#* ').rstrip('.')
    P = part3()
    Ls = [P[n - 1] for n in L_AT]
    if not P[L_AT[0] - 2].startswith('---- [L] ') or not all(l.startswith('  ') for l in Ls) or not P[L_AT[-1]].strip() == '':
        die('PART 3`S [L] NOT AT :%d-:%d' % (L_AT[0], L_AT[-1]))
    ctl.append(('part 3`s [L]: %d lines at :%d-:%d' % (len(Ls), L_AT[0], L_AT[-1]), len(Ls) == 6))
    sweep_lines = ['## (e) MUTUAL LIGHT: banked for the read, relay data/b780_sweep_APTS.txt; the papers inside at the clone`s %s, its own earlier '
                   'edition (%s) set apart: %s ; its verdict: %s' % (h[:8], EARLIER, ' ; '.join('*%s*' % p[1] for p in inside), sverdict),
                   '  BESIDE IT, PART 3`S [L] (data/b780_texts.txt :%d-:%d): the lines b779`s closing lists for the monograph, each for the seat`s '
                   'read of the place in v7.0 that answers it (relay data/b780_gate_read_APTS.txt):' % (L_AT[0], L_AT[-1])]
    sweep_lines += ['    [L%d] :%d %s' % (k, n, l.strip()) for k, (n, l) in enumerate(zip(L_AT, Ls), 1)]
    # ### (d) the frame
    fl = io.open(rel(FP_BANK), encoding='utf-8').read().split(NL)[FP_AT - 1]
    if not fl.startswith(FP_HEAD) or not fl.endswith('"'):
        die('%s :%d IS NOT FP-3 AFTER THE READ' % (FP_BANK, FP_AT))
    para = fl[len(FP_HEAD):-1]
    found = [p for p in POINTERS if para.count(p[1]) == 1]
    ctl.append(('FP-3`s six pointers, each found once in the paragraph as b776`s second read left it: %d of 6' % len(found), len(found) == 6))
    CS = chapter_spans(text)
    frame = ['## (d) THE FRAME: FP-3, relay %s :%d, as b776`s second read left it, its four struck pointers (Chapters 3, 13, 14 and 24) staying '
             'struck; banked here with the entry and printed in no paper' % (FP_BANK, FP_AT), '  ' + para,
             '  EACH PLACE IT POINTS TO, BESIDE v7.0`S HEADING OF THAT NUMBER AND ITS SPAN, for the seat`s read by that bank`s reading (1) (relay '
             'data/b780_gate_read_APTS.txt); a pointer the text does not bear out is struck by the seat and printed. CHAPTERS IN v7.0 %d' % len(CS)]
    nplaces = 0
    for lab, words, chs, secs in POINTERS:
        frame.append('    %s %s' % (lab, words))
        for c in chs:
            nplaces += 1
            s = CS.get(c)
            frame.append('      Chapter %d: %s' % (c, (':%d-:%d %s' % s) if s else 'NO HEADING OF THAT NUMBER IN v7.0'))
        for sc in secs:
            nplaces += 1
            hs = section_at(text, sc)
            frame.append('      §%s: %s' % (sc, ' ; '.join(':%d %s' % x for x in hs) or 'NO HEADING OF THAT NUMBER IN v7.0'))
    ctl.append(('FP-3`s places: %d, wanted 21 (b776`s 25 less its 4 struck)' % nplaces, nplaces == 21))
    # ### (c) beside it: [MAP]
    ME = map_entries()
    R = references(text)
    ft = io.open(rel(FINDBANK), encoding='utf-8').read()
    cbes = ['## (c) BESIDE IT ((R390)(6)(a), (7)): tools/refcompare.py NOT RUN; EACH ENTRY OF PART 3`S [MAP] (data/b780_texts.txt :%d-:%d) BESIDE '
            'THE EDITION`S LINES NAMING ITS WORK AND THE ROW IT NAMES, for the seat`s hand read (relay data/b780_gate_read_APTS.txt): ENTRIES %d '
            '(REFERENCE %d, EPIGRAPH %d) ; REFERENCE LINES IN v7.0 %d' % (MAP_AT[0], MAP_AT[1], len(ME), sum(1 for e in ME if e[0] == 'REFERENCE'),
                                                                     sum(1 for e in ME if e[0] == 'EPIGRAPH'), len(R))]
    named = set()
    TL = text.split(NL)
    for grp, nm, row in ME:
        first = nm.split(' (')[0].split(' and ')[0].strip()
        if grp == 'REFERENCE':
            hits = [(i, l) for i, l in R if re.match(r'^\W*%s\b' % re.escape(first), l)]
        else:
            hits = [(i + 1, l) for i, l in enumerate(TL) if l.startswith('>') and re.search(r'\b%s\b' % re.escape(first), l)]
        named.update(i for i, _l in hits)
        cbes.append('    [%s] %s = %s' % (grp, nm, row))
        cbes.append('      THE ROW: %s' % ' ; '.join(row_state(row, ft)))
        cbes += ['      v7.0 :%d %s' % (i, l.strip()[:420]) for i, l in hits] or ['      v7.0: NO LINE OPENING WITH %r' % first]
    other = [(i, l) for i, l in R if i not in named and re.search(r'\bRead\b|\bread (?:whole|at|from|on)\b', l)]
    cbes.append('  THE EDITION`S OTHER REFERENCE LINES SAYING THEY WERE READ, each for the seat`s read beside the row the earlier banks give its '
                'work, or "read, no row": %d' % len(other))
    cbes += ['    v7.0 :%d %s' % (i, l.strip()[:300]) for i, l in other]
    # ### (a) to (c) by b775's readers
    reach = G.jload(G.REACH)
    lb = G.line_b(KEY, text, G.Kern(ROOT), reach)
    y1, y2 = BG.reach_by_name(lb, BG.reach_index(reach))
    c1, c2 = BG.line_c_both(text, G.pp_bibliography())
    rep = G.report(KEY, EDITION, G.line_a(text), lb, c2, sweep='<<E>>')
    RL = rep.rstrip(NL).split(NL)
    bdec = ['## (b) BESIDE IT ((R390)(6)(a)): THE REPORT`S LINES NAMING EACH OF THE SIX DECLARATIONS THE EDITION ADDS ROWS FOR, for the seat`s read '
            '(a row the builder refuses, or a declaration at a line its row does not state, is an item under (6)(c))']
    nd = 0
    for d in NEW_DECLS:
        got = [l for l in RL if re.search(r'(?<![\w.])(?:[\w.]+\.)?%s(?![\w])' % re.escape(d), l)]
        nd += bool(got)
        bdec.append('    %s: %d line(s) of the report' % (d, len(got)))
        bdec += ['      | ' + l.strip()[:400] for l in got]
    ctl.append(('the six declarations, each named by a line of the report: %d of 6' % nd, nd == 6))
    if not RL[0].startswith(GATE_HEAD):
        die('THE GATE REPORT`S HEAD NOT FOUND')
    RL[0] = 'b780 -- (S)(3) THE GATE, LINES (a) TO (e), FOR %s (%s v7.0, %s) at %s, by tools/b780_gate.py through tools/b775_gate.py`s readers' % (
        KEY, TITLE, EDITION, utc())
    for mk in (D_MARK, E_MARK, F_MARK):
        if RL.count(mk) != 1:
            die('THE MARKER %r FOUND %d TIMES' % (mk[:30], RL.count(mk)))
    i = RL.index(D_MARK)
    if RL[i + 1] != E_MARK or RL[i + 2] != F_MARK:
        die('THE MARKERS (d), (e), (f) NOT IN ONE RUN')
    fw = ['## (f) THE AUTHOR`S WORD: one question, enter or not, whatever the gate prints ((R390)(6)(c)); the word of 2026-12-03 16:48 is not '
          'used; this tool enters nothing and decides nothing']
    RL[i:i + 3] = cbes + bdec + frame + sweep_lines + fw
    if not RL[-1].endswith(V_MARK) or RL[-1].count(V_MARK) != 1:
        die('THE GATE REPORT`S VERDICT NOT IN ITS FORM')
    ok = all(c for _w, c in ctl)
    RL[-1] = RL[-1][:-len(V_MARK)] + (
        ' ; (b) BESIDE IT: THE SIX DECLARATIONS %d OF 6 NAMED BY THE REPORT, FOR THE SEAT`S READ ; (c) BESIDE IT: [MAP] ENTRIES %d, OTHER LINES SAYING '
        'READ %d, FOR THE SEAT`S HAND READ, refcompare.py NOT RUN ; (d) FP-3 BANKED HERE, POINTERS 6, PLACES %d, FOR THE SEAT`S READ ; (e) THE SWEEP '
        'AGAINST %d PAPERS INSIDE BANKED, v6.1 SET APART, %s ; [L] LINES 6 FOR THE SEAT`S READ ; THE TOOL`S CONTROLS %d OF %d AS WANTED ; (f) ONE '
        'QUESTION TO THE AUTHOR, ENTER OR NOT.**' % (nd, len(ME), len(other), nplaces, len(inside), sverdict.split(':')[-1].strip()[:120],
                                                    sum(1 for _w, c in ctl if c), len(ctl)))
    RL[-1] = RL[-1].replace('THE GATE FOR TEXT %s:' % KEY, 'THE GATE FOR %s v7.0 (%s):' % (TITLE, KEY), 1)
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
        for nm, s in (('data/b780_gate_APTS.txt', out), ('data/b780_sweep_APTS.txt', srep)):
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
