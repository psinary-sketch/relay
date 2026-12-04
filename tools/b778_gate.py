# -*- coding: utf-8 -*-
"""tools/b778_gate.py -- b778, (R388)(6) AND b775's PART 2 (S)(3): THE GATE, LINES (a) TO (e), FOR PATHS TO THE CRITICAL LINE, THE
RESIDUE OF THE RIEMANN HYPOTHESIS AND THE UNCONDITIONAL SURROUND OF xi, IN THAT ORDER, EACH IN THE EDITION WRITTEN UNDER (R388)(4), AGAINST
THE PAPERS THEN INSIDE OTHER THAN ITS OWN EARLIER EDITION. tools/b777_gate.py carried under this act's name by scratch mk778gate.py, its
readers unchanged, and committed before any run.

  python -X utf8 -I -u tools/b778_gate.py controls                  the planted controls, each naming what it plants
  python -X utf8 -I -u tools/b778_gate.py check <PATHS|RES|SURR> [--bank]
                                                                     the lines printed; --bank writes data/b778_gate_<key>.txt and
                                                                     data/b778_sweep_<key>.txt (mode x), refused where an earlier
                                                                     paper of (6)'s order has no gate bank

(a) to (c): b775's gate tool's own readers (tools/b775_gate.py line_a, line_b, line_c and report), its lines unchanged, through b776's two
    readings (line (c)'s matcher with a numbered table as a part beside an abstract, line (b)'s reach by kernel, tag and full name), each
    yield printed; the report's head and its lines (d) to (f) replaced, each marker found once or nothing is printed.
(c) BESIDE IT, by (6)(a): the paper's section of (7)'s bank, data/b778_refcompare.txt (the kept tool's print within it), quoted whole with
    the bank's size and digest; its DIFFERS, its lines not in the map, its reading both ways and its body works with no reference line
    counted in the verdict.
(d) THE FRAME: the paper's paragraph as part 3 of (R387) gives it (data/b777_texts.txt :47, :49, :51), standing by part 3 of (R388)'s block
    [FP] (data/b778_texts.txt :21), banked again here.
(e) MUTUAL LIGHT: b775's sweep (tools/b775_sweep.py report) of the edition against each paper then inside the gated repository's clone
    (the worklist's GATED_DIR, clean and at its remote's main) other than its own earlier edition, which is set apart by its file name and
    must be the one paper set apart; banked; it decides nothing. By (6)(a), its section against A Place to Stand, v6.1, is quoted in the
    gate bank for the read of each line setting a sentence of the paper beside one of the monograph's.
BESIDE THE GATE, by (6)(e): the order W-ORD-STANDING-IN-ONE-PLACE (OPEN_TRAILS :19781), its condition quoted from the ledger at HEAD, and the
    paper's own list by the order's bank's matcher (tools/b773_standing.py A_LIT and B_LIT, the WORD reading beside), listed for the seat's
    read; a line stating a standing apart from the criterion paper's is an item under (6)(c).
(6)(f): every heading and every bold lead-in of the edition carrying a count word (a cardinal word or a numeral, a section's own number
    set aside), listed for the seat's read of whether the count names its subject; one that names nothing is an item under (6)(c).
(f) THE AUTHOR'S WORD: the word of 2026-12-03 16:48 for a clean gate ((6)(b)), any other item put to the author ((6)(c)); the tool enters
    nothing and decides nothing.
No identifier stands in a bank: the needles of b775's gate (live) and this act's keys tool's identifiers are read before it is written.
"""
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import time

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
import b773_standing as STD       # noqa: E402
import b778_worklist as K         # noqa: E402
import b778_keys as KT            # noqa: E402
import orders as O                # noqa: E402

NL = '\n'
ROOT = 'D:/'
ORDER = ('PATHS', 'RES', 'SURR')                                   # ### (R388)(6): Paths, the Residue, the Surround
IDX = {'PATHS': 0, 'RES': 1, 'SURR': 2}                            # ### data/b778_editions.json papers, (4)'s order (part 2's)
FP = {'PATHS': 'FP-10', 'SURR': 'FP-11', 'RES': 'FP-13'}
TITLES = {'PATHS': 'Paths to the Critical Line', 'SURR': 'The Unconditional Surround of ξ',
          'RES': 'The Residue of the Riemann Hypothesis'}           # ### (R388)'s head, ferry :5
EDITIONS = {'PATHS': 'phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_3.md', 'RES': 'phase1.5/proofs/THE_RESIDUE_OF_RH_v2_3.md',
            'SURR': 'phase1.5/proofs/THE_UNCONDITIONAL_SURROUND_v1_3.md'}
# ### (R388)(6)(a): each edition is put to the gate against the papers inside other than its own earlier edition, entered at b777 under
# ### its file's name (the gated clone at 42383bc1)
EARLIER = {'PATHS': 'PATHS_TO_THE_CRITICAL_LINE_v1_2.md', 'RES': 'THE_RESIDUE_OF_RH_v2_2.md', 'SURR': 'THE_UNCONDITIONAL_SURROUND_v1_2.md'}
PART3, FP_LINES = 'data/b777_texts.txt', (47, 49, 51)              # ### part 3 of (R387): the frame paragraphs stand as it gives them
PART3_OWN, FP_OWN_LINE = 'data/b778_texts.txt', 21                  # ### part 3 of (R388), its block [FP]
COUNT_WORDS = ('one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen',
               'fifteen', 'twenty', 'hundred')
COUNT_RX = re.compile(r'(?i)(?<![\w-])(%s)(?![\w-])|(?<![\w.,/-])(?!(?:1[5-9]|20)\d\d(?!\d))(\d+)(?![\w,/-]|\.\d)' % '|'.join(COUNT_WORDS))   # ### a year read as no count
SECNO_RX = re.compile(r'^(?:\d+(?:\.\d+)*\.?|[A-Z]\.|[A-Z]\d+(?:\.\d+)*\.?|Annex [A-Z]\.?|Appendix [A-Z]\.?)\s+')
LEADIN_RX = re.compile(r'^\s*(?:[-*]\s+)?\*\*([^*]+?)\*\*')
FP_RX = re.compile(r'^\s*(FP-\d+), (.+?): "(.*)"\s*$')
REFBANK = 'data/b778_refcompare.txt'
REF_CODE = {'PATHS': 'PATHS', 'RES': 'RESIDUE', 'SURR': 'SURROUND'}
REF_HEAD = re.compile(r'^## (PATHS|RESIDUE|SURROUND) v[\d.]+ \((\S+), .*\): ROWS (\d+) ; AGREES (\d+) ; DIFFERS (\d+) ; NOT IN THE MAP (\d+)$')
REF_WORKS = re.compile(r'^  THE WORKS THE BODY NAMES \((\d+); with no reference line (\d+)\)')
REF_BESIDE = re.compile(r'^      BESIDE: .* WITH THE CARRIER READ BOTH WAYS: DIFFERS$')
APTS_FILE = 'A_Place_to_Stand_v6_1.md'                              # ### (6)(a): A Place to Stand, v6.1, inside the gated repository
REACH_NONE = 'NOT IN THE REACH BANK'
B775_KEY = {'PATHS': 'P10', 'SURR': 'P11', 'RES': 'P13'}            # ### b775's texts [10], [11] and [13] (data/b775_ferry.txt :8)
ORDER_NAME, ORDER_LINE = 'W-ORD-STANDING-IN-ONE-PLACE', 19781
COND_RX = re.compile(r'its condition: (.*)$')
GATE_HEAD = 'b775 -- (S)(3) THE GATE, LINES (a) TO (c), FOR TEXT '
SWEEP_HEAD = 'b775 -- (S)(5) THE SWEEP FOR MUTUAL LIGHT, FOR THE ENTERING TEXT '
D_MARK = '## (d) THE FRAME: owed, one paragraph banked with the entry and not printed in the paper'
E_MARK = '## (e) MUTUAL LIGHT: <<E>>'
F_MARK = '## (f) THE AUTHOR`S WORD: owed, after (a) to (e) are printed'
V_MARK = ' ; (d) TO (f) OWED.**'
PART_RX_B775 = G.PART_RX
PART_RX_B776 = re.compile(PART_RX_B775.pattern + r'|\btables?\s+\d+', re.I)
NOPASS = 'READ AT AN ABSTRACT: DOES NOT PASS'
# ### line (c)'s kinds that say where an entry was read or name the paper read (b775's line_c, tools/b775_gate.py :261-:277, and its
# ### bibliography reading); every other kind is printed against the paper as an item for the read
PASSING = ('A LINE SAYS WHERE IT WAS READ', 'CITED THROUGH A PAPER READ', 'READ AT AN ABSTRACT AND A PART NAMED BESIDE IT: FOR THE READ')


def line_c_both(text, bib=None):
    """line (c) under b775's matcher and under b776's; G.PART_RX left at b776's"""
    G.PART_RX = PART_RX_B775
    try:
        c1 = G.line_c(text, bib)
    finally:
        G.PART_RX = PART_RX_B776
    return c1, G.line_c(text, bib)


def lineage(c1, c2):
    moved = [(a['line'], a['kind'], b['kind']) for a, b in zip(c1['entries'], c2['entries']) if a['kind'] != b['kind']]
    return ('### line (c)`s matcher, two versions, each yield printed: b775`s PART_RX (tools/b775_gate.py :59), %s %d ; b776`s, a numbered '
            'table added as a part named beside an abstract, %s %d ; entries %d and %d ; entries whose kind moves %d%s' % (
                NOPASS, c1['kinds'].get(NOPASS, 0), NOPASS, c2['kinds'].get(NOPASS, 0), len(c1['entries']), len(c2['entries']), len(moved),
                ''.join(' ; :%d from %s to %s' % m for m in moved)))


def passing(kind):
    return kind in PASSING or (kind.startswith('READ AT CONTENT') and kind.endswith('BY THE BIBLIOGRAPHY'))


def die(m):
    sys.exit('### ' + m + ' -- NOTHING PRINTED AND NOTHING BANKED')


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def rel(p):
    return os.path.join(RELAY, *p.split('/'))


def git(repo, *a):
    r = subprocess.run(['git', '-C', repo] + list(a), capture_output=True)
    return r.returncode, r.stdout


def frame_paragraphs(lines):
    out = {}
    for n in FP_LINES:
        m = FP_RX.match(lines[n - 1])
        if m:
            out[m.group(1)] = (n, m.group(2), m.group(3))
    return out


def standing_list(text):
    """the order's bank's matcher, b773's own: a line listed by the LITERAL reading, tagged WORD where the word reading also holds"""
    out = []
    for i, l in enumerate(text.split(NL), 1):
        a, b = STD.terms(l, STD.A_LIT, STD.B_LIT)
        if a and b:
            aw, bw = STD.terms(l, STD.A_WORD, STD.B_WORD)
            out.append((i, a, b, bool(aw and bw), l))
    return out


def ref_section(key, text=None, path=None):
    """the paper's section of (7)'s bank, whole, with its counts: rows, agrees, differs, not in the map, body works with no line, beside"""
    raw = open(rel(REFBANK), 'rb').read() if text is None else text.encode('utf-8')
    L = raw.decode('utf-8').split(NL)
    heads = [i for i, l in enumerate(L) if REF_HEAD.match(l)]
    mine = [i for i in heads if REF_HEAD.match(L[i]).group(1) == REF_CODE[key]]
    if len(mine) != 1:
        die('(7)`S BANK HOLDS %d SECTIONS FOR %s' % (len(mine), REF_CODE[key]))
    i0 = mine[0]
    i1 = next((i for i in range(i0 + 1, len(L)) if L[i].startswith('## ')), len(L))
    sec = [l for l in L[i0:i1] if l.strip()]
    m = REF_HEAD.match(L[i0])
    if path is not None and m.group(2) != path:
        die('(7)`S SECTION FOR %s NAMES %s, NOT %s' % (REF_CODE[key], m.group(2), path))
    wk = [REF_WORKS.match(l) for l in sec if REF_WORKS.match(l)]
    if len(wk) != 1:
        die('(7)`S SECTION FOR %s HOLDS %d LINES OF BODY WORKS' % (REF_CODE[key], len(wk)))
    return dict(lines=sec, rows=int(m.group(3)), agrees=int(m.group(4)), differs=int(m.group(5)), notmap=int(m.group(6)),
                works=int(wk[0].group(1)), works_none=int(wk[0].group(2)), beside=sum(1 for l in sec if REF_BESIDE.match(l)),
                bytes=len(raw), sha=sha(raw)[:16])


def apts_section(srep, inside):
    """(6)(a): the sweep's section against A Place to Stand, v6.1, whole, or None where the monograph is not inside"""
    t = [p[1] for p in inside if p[0] == APTS_FILE]
    if not t:
        return None
    L = srep.split(NL)
    hd = '## AGAINST *%s*' % t[0]
    at = [i for i, l in enumerate(L) if l == hd]
    if len(at) != 1:
        die('THE SWEEP`S SECTION AGAINST A PLACE TO STAND FOUND %d TIMES' % len(at))
    i1 = next((i for i in range(at[0] + 1, len(L)) if L[i].startswith('## ') or L[i].startswith('### ### ')), len(L))
    return L[at[0]:i1]


def splice(rep, key, title, frame, sweep_lines, order_lines, tail):
    L = rep.rstrip(NL).split(NL)
    if not L[0].startswith(GATE_HEAD):
        die('THE GATE REPORT`S HEAD NOT FOUND')
    L[0] = 'b778 -- (S)(3) THE GATE, LINES (a) TO (e), FOR %s (%s, %s) at %s, by tools/b778_gate.py through tools/b775_gate.py`s readers' % (
        key, title, L[0][len(GATE_HEAD):].split(' (', 1)[1].split(') at ')[0] if ' (' in L[0] else '', utc())
    for mk in (D_MARK, E_MARK, F_MARK):
        if L.count(mk) != 1:
            die('THE MARKER %r FOUND %d TIMES' % (mk[:30], L.count(mk)))
    i = L.index(D_MARK)
    L[i:i + 3] = frame + sweep_lines + order_lines + [
        '## (f) THE AUTHOR`S WORD: the word of 2026-12-03 16:48 for a clean gate ((R388)(6)(b)), any other item put to the author ((6)(c)); '
        'this tool enters nothing and decides nothing']
    if not L[-1].endswith(V_MARK) or L[-1].count(V_MARK) != 1:
        die('THE GATE REPORT`S VERDICT NOT IN ITS FORM')
    L[-1] = L[-1][:-len(V_MARK)] + tail
    L[-1] = L[-1].replace('THE GATE FOR TEXT %s:' % key, 'THE GATE FOR %s (%s):' % (title, key), 1)
    return NL.join(L) + NL


def count_lines(text):
    """(R388)(6)(f): every heading and every bold lead-in of the text, and those carrying a count word (a cardinal word or a numeral),
    a heading's own section number set aside: [(line, 'HEADING' or 'LEAD-IN', the words read, [count words])]"""
    out = []
    for i, l in enumerate(text.split(NL), 1):
        m = re.match(r'^(#{1,6})\s+(.*)$', l)
        if m:
            kind, words = 'HEADING', SECNO_RX.sub('', m.group(2).strip(), count=1)
        else:
            m2 = LEADIN_RX.match(l)
            if not m2:
                continue
            kind, words = 'LEAD-IN', m2.group(1).strip()
        cw = [a or b for a, b in COUNT_RX.findall(words)]
        out.append((i, kind, words, cw))
    return out


def ids_hit(s):
    hit = G.needles_in(s, G.live_ids())
    low = s.lower()
    return hit + [('id%d' % n) for n, x in enumerate(KT.ids()) if x and x.lower() in low]


def clone_state():
    gd = K.GATED_DIR
    _r, st = git(gd, 'status', '--porcelain', '--untracked-files=all')
    _r, h = git(gd, 'rev-parse', 'HEAD')
    _r, om = git(gd, 'rev-parse', 'origin/main')
    return gd, st.decode().strip(), h.decode().strip(), om.decode().strip()


def reach_index(reach):
    idx = {}
    for x in reach.get('names', []):
        idx.setdefault((x['kernel'], x['tag'], x['full']), set()).add('%s %s' % (x['outcome'], ', '.join(x.get('profile') or [])))
    return idx


def reach_by_name(b, idx):
    """b776's reading of line (b)'s reach column, set in place on line_b's rows; returns the two yields, b775's as line_b read it and
    b776's, each by its first word."""
    y1, y2 = {}, {}
    for r in b['rows']:
        for p in r['placed']:
            w1 = REACH_NONE if p['reach'] == REACH_NONE else p['reach'].split()[0]
            y1[w1] = y1.get(w1, 0) + 1
            vs = idx.get((p['kernel'], p['ref'], p['full']))
            if vs and len(vs) == 1:
                p['reach'] = next(iter(vs))
            elif vs:
                p['reach'] = 'IN THE REACH BANK, ITS READINGS DIFFER (%d)' % len(vs)
            w2 = REACH_NONE if p['reach'] == REACH_NONE else ('DIFFER' if p['reach'].startswith('IN THE REACH BANK, ITS READINGS DIFFER') else p['reach'].split()[0])
            y2[w2] = y2.get(w2, 0) + 1
    return y1, y2


def reach_lineage(key, y1, y2):
    f = lambda y: ', '.join('%s %d' % (k, v) for k, v in sorted(y.items())) or 'none'   # noqa: E731
    return ('### line (b)`s reach column, two readings, each yield printed: b775`s, by its text`s key and the row`s line in its edition '
            '(tools/b775_gate.py :180, :194), %s ; b776`s, by the declaration`s kernel, tag and full name in b775`s reach bank (relay '
            'data/b775_reach.json, any text`s entry), %s ; b775`s text of this paper %s' % (f(y1), f(y2), B775_KEY[key]))


def check(key, bank):
    if key not in ORDER:
        die('THE KEY %s IS NOT ONE OF %s' % (key, ', '.join(ORDER)))
    earlier = [k for k in ORDER[:ORDER.index(key)] if not os.path.exists(rel('data/b778_gate_%s.txt' % k))]
    if bank and earlier:
        die('(R388)(6)`S ORDER: %s PUT TO THE GATE BEFORE %s' % (', '.join(earlier), key))
    eds = json.load(io.open(rel('data/b778_editions.json'), encoding='utf-8'))['papers']
    pb = eds[IDX[key]]
    path = pb['edition']
    if path != EDITIONS[key]:
        die('THE EDITIONS BANK NAMES %s FOR %s, NOT %s' % (path, key, EDITIONS[key]))
    rc, blob = git(K.PP, 'show', 'HEAD:%s' % path)
    if rc != 0:
        die('%s NOT AT THE PAPERS` HEAD' % path)
    work = open(os.path.join(K.PP, *path.split('/')), 'rb').read()
    if work != blob or not sha(blob).startswith(pb['comp_sha'][:16]):
        die('%s: THE WORKING FILE, THE BLOB AT HEAD AND THE EDITIONS BANK DO NOT AGREE' % path)
    text = blob.decode('utf-8')
    P3 = io.open(rel(PART3), encoding='utf-8').read().split(NL)
    fps = frame_paragraphs(P3)
    if FP[key] not in fps:
        die('PART 3 HOLDS NO %s AT :%s' % (FP[key], ', :'.join(str(n) for n in FP_LINES)))
    n, ftitle, para = fps[FP[key]]
    if ftitle != TITLES[key]:
        die('PART 3 :%d NAMES %r, NOT %r' % (n, ftitle, TITLES[key]))
    own = io.open(rel(PART3_OWN), encoding='utf-8').read().split(NL)[FP_OWN_LINE - 1]
    if not own.startswith('---- [FP]') or FP[key] not in own:
        die('PART 3 OF (R388) HOLDS NO [FP] LINE NAMING %s AT :%d' % (FP[key], FP_OWN_LINE))
    frame = ['## (d) THE FRAME: %s, part 3 of (R387) :%d (relay %s), standing by part 3 of (R388)`s block [FP] (relay %s :%d), banked here with '
             'the entry and printed in no paper' % (FP[key], n, PART3, PART3_OWN, FP_OWN_LINE), '  ' + para]
    # ### (c) beside it: (7)'s bank
    rs = ref_section(key, path=path)
    # ### (e)
    gd, st, h, om = clone_state()
    if st or h != om:
        die('THE GATED CLONE NOT CLEAN AT ITS REMOTE`S MAIN (status %s ; HEAD %s ; origin/main %s)' % (bool(st), h[:8], om[:8]))
    inside = PM.papers_in(gd)
    et = PM.title_of(text) or key
    same = [p for p in inside if PM.fold(p[1]) == PM.fold(et) or p[0] == EARLIER[key]]
    if [p[0] for p in same] != [EARLIER[key]]:
        die('THE PAPERS SET APART ARE %s, NOT THE EARLIER EDITION %s ALONE' % ([p[0] for p in same], EARLIER[key]))
    inside = [p for p in inside if p not in same]
    srep = SW.report(key, et, text, inside, LM.Kernels(ROOT), SW.read_claims(), same)
    SL = srep.rstrip(NL).split(NL)
    if not SL[0].startswith(SWEEP_HEAD):
        die('THE SWEEP REPORT`S HEAD NOT FOUND')
    SL[0] = 'b778 -- (S)(5) THE SWEEP FOR MUTUAL LIGHT, FOR %s (%s) AGAINST THE %d PAPER(S) INSIDE THE GATED REPOSITORY`S CLONE AT %s OTHER THAN ITS ' \
            'OWN EARLIER EDITION (%s, set apart), at %s, by tools/b778_gate.py through tools/b775_sweep.py`s report (the claims of (S)(5)(iv): relay ' \
            'data/b775_claims.txt). It prints; it decides nothing.' % (key, et, len(inside), h[:8], EARLIER[key], utc())
    srep = NL.join(SL) + NL
    sverdict = SL[-1].strip('#* ').rstrip('.')
    ap = apts_section(srep, inside)
    sweep_lines = ['## (e) MUTUAL LIGHT: banked for the read, relay data/b778_sweep_%s.txt; the papers inside at the clone`s %s, its own earlier edition '
                   '(%s) set apart: %s ; its verdict: %s' % (key, h[:8], EARLIER[key], ' ; '.join('*%s*' % p[1] for p in inside) or 'NONE', sverdict)]
    if ap is None:
        sweep_lines.append('  (6)(a): A Place to Stand, v6.1 (%s), NOT INSIDE THE CLONE: no line of the sweep against it' % APTS_FILE)
    else:
        sweep_lines.append('  (6)(a): THE SWEEP`S SECTION AGAINST A PLACE TO STAND, v6.1 (%s), whole, %d lines, for the read of each line that sets a '
                           'sentence of this paper beside one of the monograph`s: where the two differ and this paper`s sentence is the one a compiled '
                           'statement or a read source carries, the line does not hold the paper back and is listed by the closing for v7.0'
                           % (APTS_FILE, len(ap)))
        sweep_lines += ['  | ' + l for l in ap]
    # ### beside the gate: the order and the paper's own list
    OT = O.trail('HEAD')
    ol = OT[ORDER_LINE - 1]
    m = COND_RX.search(ol)
    ro = dict(O.read(OT)).get(ORDER_NAME)
    if not (ol.startswith('`%s`' % ORDER_NAME) and m and ro and ro['entry'] == ORDER_LINE):
        die('THE ORDER %s NOT READ AT OPEN_TRAILS :%d' % (ORDER_NAME, ORDER_LINE))
    sl = standing_list(text)
    order_lines = ['## BESIDE THE GATE ((R388)(6)(e)): THE ORDER %s (OPEN_TRAILS :%d, %s), its condition as the ledger writes it: "%s"' % (
        ORDER_NAME, ORDER_LINE, ro['status'], m.group(1)),
        '  the paper`s own list by the order`s bank`s matcher (tools/b773_standing.py, LITERAL; WORD beside), listed for the seat`s read, a line '
        'stating a standing apart from the criterion paper`s being an item under (6)(c): LINES %d, WORD %d' % (len(sl), sum(1 for x in sl if x[3]))]
    order_lines += ['    :%d | %s | %s | %s | %s' % (i, ' + '.join(a), ' + '.join(b), 'WORD' if w else 'LITERAL ONLY', l.strip()[:320]) for i, a, b, w, l in sl]
    cl = count_lines(text)
    cc = [x for x in cl if x[3]]
    order_lines += ['## (6)(f) THE HEADINGS AND BOLD LEAD-INS, EACH READ FOR A COUNT THAT NAMES NOTHING ((R388)(6)(f)): HEADINGS %d, BOLD LEAD-INS %d ; '
                    'WITH A COUNT WORD %d, listed for the seat`s read; one whose count names nothing is an item under (6)(c)' % (
                        sum(1 for x in cl if x[1] == 'HEADING'), sum(1 for x in cl if x[1] == 'LEAD-IN'), len(cc))]
    order_lines += ['    :%d | %s | %s | %s' % (i, kd, ', '.join(cw), w[:200]) for i, kd, w, cw in cc]
    c1, c2 = line_c_both(text, G.pp_bibliography())
    notpass = [e for e in c2['entries'] if not passing(e['kind'])]
    cbes = ['## (c) BESIDE IT ((R388)(6)(a)): THE PAPER`S SECTION OF (7)`S BANK, relay %s (%d bytes, sha256 %s), whole' % (REFBANK, rs['bytes'], rs['sha'])]
    cbes += ['  | ' + l for l in rs['lines']]
    cbes.append('  line (c)`s entries of a kind that says neither where it was read nor the paper read, for the read: %d%s' % (
        len(notpass), ''.join(' ; :%d %s' % (e['line'], e['kind']) for e in notpass)))
    tail = (' ; (c) BESIDE IT, (7)`S BANK: ROWS %d, AGREES %d, DIFFERS %d, NOT IN THE MAP %d, READ BOTH WAYS BESIDE %d, BODY WORKS %d WITH NO '
            'REFERENCE LINE %d ; LINE (c)`S ENTRIES OF ANOTHER KIND %d ; (d) THE FRAME %s BANKED HERE ; (e) THE SWEEP AGAINST %d PAPER(S) INSIDE '
            'BANKED, ITS OWN EARLIER EDITION SET APART, %s ; THE ORDER %s: LINES LISTED %d FOR THE SEAT`S READ ; (6)(f) HEADINGS AND BOLD LEAD-INS '
            'WITH A COUNT WORD %d FOR THE SEAT`S READ ; (f) THE WORD OF 16:48 FOR A CLEAN GATE, ANY OTHER ITEM PUT TO THE AUTHOR.**' % (
                rs['rows'], rs['agrees'], rs['differs'], rs['notmap'], rs['beside'], rs['works'], rs['works_none'], len(notpass), FP[key],
                len(inside), ('ITS SECTION AGAINST A PLACE TO STAND QUOTED, %d LINES' % len(ap)) if ap else 'A PLACE TO STAND NOT INSIDE',
                ORDER_NAME, len(sl), len(cc)))
    reach = G.jload(G.REACH)
    lb = G.line_b(key, text, G.Kern(ROOT), reach)
    y1, y2 = reach_by_name(lb, reach_index(reach))
    rep = G.report(key, path, G.line_a(text), lb, c2, sweep='<<E>>')
    out = splice(rep, key, TITLES[key], frame, sweep_lines, order_lines, tail)
    L = out.split(NL)
    di = L.index(frame[0])
    out = NL.join(L[:di] + cbes + L[di:])
    hdr = ('### the edition: %s, %d bytes, sha256 %s, at the papers` HEAD %s, equal to its working file and to the editions bank`s composition'
           % (path, len(blob), sha(blob)[:16], git(K.PP, 'rev-parse', '--short=8', 'HEAD')[1].decode().strip()))
    out = out.split(NL, 1)[0] + NL + hdr + NL + lineage(c1, c2) + NL + reach_lineage(key, y1, y2) + NL + out.split(NL, 1)[1]
    for s in (out, srep):
        if ids_hit(s):
            die('A REPORT CARRIES AN IDENTIFIER (%d kind(s))' % len(ids_hit(s)))
    print(out, end='')
    print('### the sweep, its verdict: %s' % sverdict)
    if bank:
        for nm, s in (('data/b778_gate_%s.txt' % key, out), ('data/b778_sweep_%s.txt' % key, srep)):
            with open(rel(nm), 'x', encoding='utf-8', newline='\n') as f:
                f.write(s)
            print('written %s' % nm)
    return 0


# ================================================================================ THE PLANTED CONTROLS
def controls():
    cases = []

    def case(w, f):
        try:
            v = bool(f())
        except SystemExit as e:
            v, w = False, w + ' [exit %s]' % str(e)[:80]
        except Exception as e:      # noqa: BLE001 -- a control that raises reads NOT AS WANTED with its reason
            v, w = False, w + ' [raised %s]' % type(e).__name__
        cases.append((w, v))
    P3 = io.open(rel(PART3), encoding='utf-8').read().split(NL)
    fps = frame_paragraphs(P3)
    case('part 3`s three frame paragraphs read at :47, :49 and :51, each titled as (R387)`s head names its paper',
         lambda: sorted(fps) == ['FP-10', 'FP-11', 'FP-13'] and all(fps[FP[k]][1] == TITLES[k] for k in ORDER))
    case('the order`s matcher lists b773`s positive control and leaves its plain sentence',
         lambda: [x[0] for x in standing_list('The Riemann Hypothesis is equivalent to h2_sign\nThe Riemann Hypothesis.\nWeil positivity holds on classK.')] == [1, 3])
    case('the order`s matcher tags WORD where the word reading holds, LITERAL ONLY where a term stands inside a word',
         lambda: [x[3] for x in standing_list('The RH is proved.\nOVERHEAD theorem')] == [True, False])
    head = '| Label | Claim | Declaration | Kernel and tag | File and line | Grade | Status |\n|---|---|---|---|---|---|---|\n'
    good = '| C1 | the class | `B321.classK` | SIDE-explicit-formula v0.47 | `SIDEExplicitFormula/H2Sign.lean` :24 | definition | definition |\n'
    contrib = '*Computational workflow assisted by various LLM instances. Mathematical content, strategies of argument, and editorial decisions are the author\'s.*\n'
    paper = ('# A Paper\n\nThe head line.\n\n## 1. The Result\n\nBody text.\n\n## Correspondence\n\n' + head + good +
             '\n## For readers of the deposited edition\n\nnone.\n\n## Glossary\n\nterm.\n\n## References\n\n- B. Third. A work. 1990. Read at content.\n\n' + contrib)
    a, c = G.line_a(paper), G.line_c(paper)
    b = G.line_b('PX', paper, G.Kern(ROOT), dict(facts=dict(G.jload(G.REACH)['facts']), names=[]))
    rep = G.report('PX', 'x.md', a, b, c, sweep='<<E>>')
    sp = splice(rep, 'PX', 'A Paper', ['## (d) THE FRAME: planted'], ['## (e) MUTUAL LIGHT: planted'], ['## BESIDE THE GATE: planted'], ' ; PLANTED TAIL.**')
    case('the gate report`s head and its lines (d) to (f) spliced, each marker once, the verdict`s tail replaced',
         lambda: sp.split(NL)[0].startswith('b778 -- (S)(3) THE GATE, LINES (a) TO (e), FOR PX (A Paper') and '## (d) THE FRAME: planted' in sp
         and '## (e) MUTUAL LIGHT: planted' in sp and 'owed' not in sp.split('## (d)')[1] and sp.rstrip().endswith('; PLANTED TAIL.**')
         and 'THE GATE FOR A Paper (PX):' in sp)
    case('PLANTED: a report missing its (e) marker refused', lambda: _refused(lambda: splice(rep.replace(E_MARK, '## (e) x'), 'PX', 'A', [], [], [], ' .**')))
    srep = SW.report('PX', 'A Paper', paper, [], LM.Kernels(ROOT), SW.read_claims(), [])
    case('the sweep with no paper inside: (i) to (iii) vacuous, its head in b775`s form',
         lambda: srep.startswith(SWEEP_HEAD) and 'PAPERS INSIDE 0, SO (i) TO (iii) ARE VACUOUS' in srep)
    case('PLANTED: a report carrying a planted identifier of the live needles refused',
         lambda: G.needles_in('by Planted Author Name', dict(name='Planted Author Name')) == ['name'])
    case('the order of (6): Paths first, then the Residue, then the Surround', lambda: ORDER == ('PATHS', 'RES', 'SURR'))
    pc = count_lines('# The Paper\n\n## 4. The two channels\n\n**The three facts.** text\n\n## 5. Notation\n\n**Over a field.** x\n\n## 2.1 One addition\n'
                     '- **Step 3.** y\n## Annex B. Four tables\n**In 1896** Hadamard.')
    case('(6)(f) PLANTED: headings and bold lead-ins read, a section`s own number set aside, each count word listed: the two channels, '
         'the three facts, one addition, step 3, four tables ; notation, over a field and the year 1896 carry none',
         lambda: [(x[0], x[1], x[3]) for x in pc if x[3]] == [(3, 'HEADING', ['two']), (5, 'LEAD-IN', ['three']), (11, 'HEADING', ['One']),
                                                              (12, 'LEAD-IN', ['3']), (13, 'HEADING', ['Four'])]
         and len(pc) == 9)
    case('(R388)(6)(a): each paper`s earlier edition in the gated clone under its file name, set apart from its sweep',
         lambda: all(EARLIER[k] in [p[0] for p in PM.papers_in(K.GATED_DIR)] for k in ORDER))
    own = io.open(rel(PART3_OWN), encoding='utf-8').read().split(NL)[FP_OWN_LINE - 1]
    case('part 3 of (R388)`s [FP] line at :21 names FP-10, FP-11 and FP-13 standing as part 3 of (R387) gives them',
         lambda: own.startswith('---- [FP]') and all(FP[k] in own for k in ORDER) and 'data/b777_texts.txt :47, :49, :51' in own)
    case('the order`s line at OPEN_TRAILS :19781 read, its condition found, OPEN at its entry',
         lambda: COND_RX.search(O.trail('HEAD')[ORDER_LINE - 1]) and dict(O.read(O.trail('HEAD')))[ORDER_NAME]['entry'] == ORDER_LINE)
    gd, st, h, om = clone_state()
    case('the gated clone clean and at its remote`s main', lambda: st == '' and h == om and len(h) == 40)
    eds = json.load(io.open(rel('data/b778_editions.json'), encoding='utf-8'))['papers']
    case('the editions bank`s papers for PATHS, SURR and RES', lambda: [eds[IDX[k]]['edition'] for k in ORDER] == [EDITIONS[k] for k in ORDER])
    case('A Place to Stand, v6.1, inside the gated clone, its section found in a planted sweep with another paper`s beside it',
         lambda: APTS_FILE in [p[0] for p in PM.papers_in(gd)] and apts_section(
             'x\n\n## AGAINST *Other*\n  o\n## AGAINST *The Book*\n### (i) one\n  b\n\n## (iv) THE CORRECTED CLAIMS\n  c',
             [('O.md', 'Other', ''), (APTS_FILE, 'The Book', '')]) == ['## AGAINST *The Book*', '### (i) one', '  b', ''])
    case('(6)(a) PLANTED: the monograph not inside reads None and no section', lambda: apts_section('## AGAINST *X*', [('O.md', 'X', '')]) is None)
    secs = [ref_section(k, path=EDITIONS[k]) for k in ORDER]
    case('(7)`s bank: one section for each paper, naming its edition, its rows each AGREES or DIFFERS, its body works read',
         lambda: all(s['rows'] == s['agrees'] + s['differs'] and s['rows'] > 0 and s['works'] >= s['works_none'] for s in secs))
    pt_bank = ('x\n## PATHS v1.2 (p/a.md, its References from :1, the body to :2): ROWS 2 ; AGREES 1 ; DIFFERS 1 ; NOT IN THE MAP 0\n'
               '  :1 a | AGREES\n      BESIDE: THE LINE NAMES A CARRIER (:2 b), THE MAP NAMES NONE ; WITH THE CARRIER READ BOTH WAYS: DIFFERS\n'
               '  THE WORKS THE BODY NAMES (3; with no reference line 2) ; yield:\n## RESIDUE v2.2 (p/b.md, x): ROWS 1 ; AGREES 1 ; DIFFERS 0 ; NOT IN THE MAP 0\n')
    case('(7)`s bank PLANTED: a section with a DIFFERS, a reading both ways and two body works with no line read with each count',
         lambda: (lambda s: (s['rows'], s['differs'], s['beside'], s['works'], s['works_none'], len(s['lines'])) == (2, 1, 1, 3, 2, 4))(
             ref_section('PATHS', pt_bank, 'p/a.md')))
    case('(7)`s bank PLANTED: a section naming another edition refused ; a paper with no section refused',
         lambda: _refused(lambda: ref_section('PATHS', pt_bank, 'p/z.md')) and _refused(lambda: ref_section('SURR', pt_bank)))
    pt = paper.replace('- B. Third. A work. 1990. Read at content.\n',
                       '- A. Watkins. A planted title. 2004. Read at its abstract, Table 4 and references.\n'
                       '- C. Other. A planted title. 2000. Read at its abstract.\n- D. Fourth. A planted title. 1999. Read at its abstract and its tables.\n')
    t1, t2 = line_c_both(pt)
    case('(c) PLANTED: an abstract with a numbered table beside it -- b775`s matcher not passing, b776`s for the read; an abstract alone, '
         'and an abstract with tables unnumbered, not passing under both ; the kinds read as passing or not',
         lambda: [e['kind'] for e in t1['entries']] == [NOPASS] * 3 and [e['kind'] for e in t2['entries']] == [
             'READ AT AN ABSTRACT AND A PART NAMED BESIDE IT: FOR THE READ', NOPASS, NOPASS]
         and [passing(e['kind']) for e in t2['entries']] == [True, False, False] and passing('READ AT CONTENT IN A TRANSLATION, BY THE BIBLIOGRAPHY')
         and not passing('NOT READ') and not passing('NO LINE SAYS WHERE IT WAS READ, IN THE PAPER OR THE BIBLIOGRAPHY'))
    pr = dict(names=[dict(key='P9', line=99, kernel='K', tag='v1', full='A.b', written='b', outcome='FOUND', profile=['propext']),
                     dict(key='P8', line=7, kernel='K', tag='v1', full='A.c', written='c', outcome='FOUND', profile=None),
                     dict(key='P7', line=8, kernel='K', tag='v1', full='A.c', written='c', outcome='UNREACHED', profile=None)])
    pb = dict(rows=[dict(line=1, placed=[dict(kernel='K', ref='v1', full='A.b', name='b', reach=REACH_NONE),
                                         dict(kernel='K', ref='v2', full='A.b', name='b', reach=REACH_NONE),
                                         dict(kernel='K', ref='v1', full='A.c', name='c', reach=REACH_NONE)])])
    py = reach_by_name(pb, reach_index(pr))
    case('(b) PLANTED: the reach by kernel, tag and full name -- a name at its tag read FOUND with its profile though its text`s key and line '
         'differ ; the same name at another tag NOT IN THE REACH BANK ; a name read two ways printed as differing ; both yields counted',
         lambda: [p['reach'] for p in pb['rows'][0]['placed']] == ['FOUND propext', REACH_NONE, 'IN THE REACH BANK, ITS READINGS DIFFER (2)']
         and py == ({REACH_NONE: 3}, {'FOUND': 1, REACH_NONE: 1, 'DIFFER': 1}))
    ok = 0
    for i, (w, v) in enumerate(cases, 1):
        ok += v
        print('  (%d) %-120s %s' % (i, w, 'AS WANTED' if v else 'NOT AS WANTED'))
    print('### ### **THE GATE TOOL`S CONTROLS: %d OF %d AS WANTED.**' % (ok, len(cases)))
    return 0 if ok == len(cases) else 1


def _refused(f):
    try:
        f()
    except SystemExit:
        return True
    return False


def main(argv):
    if argv[:1] == ['controls']:
        return controls()
    if argv[:1] == ['check'] and len(argv) >= 2:
        return check(argv[1], '--bank' in argv)
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
