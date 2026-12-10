# -*- coding: utf-8 -*-
"""tools/b792_gate.py -- b792, (R402)(8)(a) AND (b) AND b775's PART 2 (S)(3): THE GATE, LINES (a) TO (e), FOR THE FOUR PAPERS OF (8), IN
ITS ORDER (Index Arity at the Critical Line v1.4; The Control at Discriminant -23 v1.6; The Exclusion Argument for xi(s), Step by Step v1.0;
The Alpoge Archive Beside Weil's Criterion and Its Control at Discriminant -23 v1.0), EACH AGAINST THE PAPERS THEN INSIDE OTHER THAN ITS OWN
EARLIER EDITION, WHICH IS SET APART. tools/b790_gate.py carried under this act's name ((R402)(2)(u)) by scratch mk_gate792.py (exact
replacements, each found as many times as stated): its readers taken by import and unchanged; its parts as b790 ran them, its counts set to
four papers. The two editions by keys (data/b792_editions.json) each enter in their predecessor's place inside (Index Arity v1.3 and the
control v1.5, the clone at d14b7b09). The two papers entered as files by (6) (data/b792_files.json) have no predecessor inside; each is put
whole as a new entry, as (R400)(2)(v) has it (b790's companion form: nothing set apart, and a paper inside bearing its title refused).
papers_bank() reads both banks as one list in (8)'s order. Committed before any run.

  python -X utf8 -I -u tools/b792_gate.py controls              the planted controls, each naming what it plants
  python -X utf8 -I -u tools/b792_gate.py check <KEY> [--bank]   KEY one of ARITY EPS EXCL ALP; --bank writes data/b792_gate_<KEY>.txt and
                                                                 data/b792_sweep_<KEY>.txt (mode x), refused where an earlier paper of
                                                                 (8)'s order is neither gated nor refused by the builder, or where this
                                                                 paper's builder bank does not read REFUSED 0

(a) to (c): b775's gate tool's own readers (tools/b775_gate.py line_a, line_b, line_c and report), through b776's two readings, each yield
    printed, as b779's to b790's gates ran them (tools/b779_gate.py line_c_both, lineage, reach_index, reach_by_name).
(b) BESIDE IT ((8)(a)): the foot of this paper's builder bank (relay data/b792_builder_check_<KEY>.txt), the Lean map builder in its check
    mode over the gated clone with the paper added, run before any question; the gate is refused where it does not read REFUSED 0.
(c) BESIDE IT ((R402)(2)(u): b790's gate reads, the reference tool among them): the paper's section of tools/b792_refcompare.py's bank
    (relay data/b792_refcompare.txt), quoted whole with the bank's size and digest.
(d) THE SUMMARY (b782's line (d), carried). An edition with no Summary prints its line (d) VACUOUS.
(e) MUTUAL LIGHT: b775's sweep of the paper against each paper then inside the gated repository's clone other than its own earlier
    edition; banked; it decides nothing. Its section against A Place to Stand v7.4 is quoted whole in the gate bank, for the read.
b782's (6)(c), carried: the count words of headings and bold lead-ins, and the sentences naming a reference line's authors, for the read.
(f) THE AUTHOR'S WORD ((8)(c)): each of the two new entries takes a question of its own whatever its gate prints; an edition by keys whose
    gate prints no item enters on the ruling's delivery, one whose gate prints an item is put with the item. The tool enters nothing and
    decides nothing. No identifier stands in a bank.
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
import b779_gate as BG            # noqa: E402
import b792_worklist as K         # noqa: E402
import b792_refcompare as RF      # noqa: E402

NL = '\n'
ROOT = 'D:/'
ACT = 'b792'
ORDER = ('ARITY', 'EPS', 'EXCL', 'ALP')   # ### (R402)(8)'s order
COMPANIONS = ('EXCL', 'ALP')   # ### (R402)(8)(b): the two papers entered as files, each a new entry with no predecessor inside; b790's form for (R400)(2)(v)
IDX = dict((k, i) for i, k in enumerate(ORDER))
TITLES = {'ARITY': 'Index Arity at the Critical Line', 'EPS': 'The Control at Discriminant \u221223',
          'EXCL': 'The Exclusion Argument for \u03be(s), Step by Step', 'ALP': "The Alp\u00f6ge Archive Beside Weil's Criterion and Its Control at Discriminant \u221223"}   # ### (R402)(8), the titles as the ruling gives them
EDITIONS = {'ARITY': 'phase1.5/proofs/INDEX_ARITY_AT_THE_CRITICAL_LINE_v1_4.md', 'EPS': 'phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_v1_6.md',
            'EXCL': 'phase1.5/proofs/THE_EXCLUSION_ARGUMENT_FOR_XI_STEP_BY_STEP_v1_0.md', 'ALP': 'phase1.5/proofs/THE_ALPOGE_ARCHIVE_BESIDE_WEILS_CRITERION_v1_0.md'}   # ### data/b792_editions.json and data/b792_files.json
# ### (8)(b): each edition by keys enters in its predecessor's place, the editions bank's source, inside the gated clone by its file name;
# ### none for a paper entered as a file
EARLIER = {'ARITY': 'INDEX_ARITY_AT_THE_CRITICAL_LINE_v1_3.md', 'EPS': 'THE_EPSTEIN_CONTROL_OBJECT_v1_5.md'}
EARLIER_NONE = 'none inside, a new entry by (R402)(8)(b) as (R400)(2)(v) has it'
B775_KEY = {'ARITY': 'P12', 'EPS': 'P2',
            'EXCL': 'none', 'ALP': 'none'}   # ### data/b775_ferry.txt :8; the two new entries had no text at b775
APTS_FILE = 'A_Place_to_Stand_v7_4.md'                          # ### A Place to Stand v7.4, inside since b790 (the clone at d14b7b09)
REFBANK = 'data/b792_refcompare.txt'
REF_STEM = dict((k, os.path.basename(v).rsplit('_v', 1)[0]) for k, v in EDITIONS.items())
REF_HEAD = re.compile(r'^## (\S+) (v[\d.]+|\?) \((\S+), its References from :(\d+), the body to :(\d+)\): ROWS (\d+) ; AGREES (\d+) ; '
                      r'DIFFERS (\d+) ; NOT IN THE MAP (\d+)$')
REF_WORKS = re.compile(r'^  THE WORKS THE BODY NAMES \((\d+); with no reference line (\d+)\)')
REF_W10 = re.compile(r'^  \[W10\] THE REFERENCE LINES NONE OF WHOSE BODY LINES NAMES ALL THEIR AUTHORS \((\d+)\), each line existing, NOT ITEMS:$')
REF_W11 = re.compile(r'^  \[W11\] THE LINES "Not read; named for the history" \((\d+)\)')
REF_READ = re.compile(r'\| THE LINE: (READ[^|]*?) \| NOT IN THE MAP$')
BUILDER = 'data/b792_builder_check_%s.txt'
BUILDER_OK = 'REFUSED 0, THE GATE GOES ON'
PTR_RX = re.compile(r'§{1,2}\s?(\d+(?:\.\d+)*)(?:\s?[–-]\s?(\d+(?:\.\d+)*))?|\bSections?\s+(\d+(?:\.\d+)*)|\b(Chapters?)\s+(\d+)')
HEADNUM_RX = re.compile(r'^(#{1,6})\s+(\d+(?:\.\d+)*)\.?\s+(.*)$')
GATE_HEAD, SWEEP_HEAD = BG.GATE_HEAD, BG.SWEEP_HEAD
D_MARK, E_MARK, F_MARK, V_MARK = BG.D_MARK, BG.E_MARK, BG.F_MARK, BG.V_MARK
die, utc, sha, rel, git = BG.die, BG.utc, BG.sha, BG.rel, BG.git


def papers_bank():
    """b792: the four papers of (R402)(8) in its order: the two editions of data/b792_editions.json as they stand, and the two papers of
    data/b792_files.json (the .md files; the figures apart) each as a row of the same keys, its source None and its verdict ENTERED AS A FILE"""
    eb = json.load(io.open(rel('data/b792_editions.json'), encoding='utf-8'))['papers']
    fb = json.load(io.open(rel('data/b792_files.json'), encoding='utf-8'))['files']
    return list(eb) + [dict(source=None, edition=f['path'], comp_sha=f['sha256'], verdict='ENTERED AS A FILE', bytes=f['bytes'])
                       for f in fb if f['path'].endswith('.md')]

def clone_state():
    gd = K.GATED_DIR
    _r, st = git(gd, 'status', '--porcelain', '--untracked-files=all')
    _r, h = git(gd, 'rev-parse', 'HEAD')
    _r, om = git(gd, 'rev-parse', 'origin/main')
    return gd, st.decode().strip(), h.decode().strip(), om.decode().strip()


def summary(text):
    """(first line, last line, [lines]) of the paragraph opening '**Summary' to the next heading; None where the edition has none"""
    L = text.split(NL)
    s = [i for i, l in enumerate(L, 1) if l.startswith('**Summary')]
    if len(s) != 1:
        return None
    H = [i for i, l in enumerate(L, 1) if re.match(r'^#{1,6}\s', l)]
    e = next((i for i in H if i > s[0]), len(L) + 1)
    while e - 1 > s[0] and not L[e - 2].strip():
        e -= 1
    return s[0], e - 1, L[s[0] - 1:e - 1]


def numbered_heads(text):
    """{number: (line, level, words, last line of its span)} for each heading opening with a number"""
    L = text.split(NL)
    H = [(i, len(m.group(1)), m.group(2), m.group(3)) for i, l in enumerate(L, 1) for m in [HEADNUM_RX.match(l)] if m]
    allh = [(i, len(re.match(r'^(#{1,6})', l).group(1))) for i, l in enumerate(L, 1) if re.match(r'^#{1,6}\s', l)]
    out = {}
    for i, lv, num, words in H:
        end = next((j for j, lv2 in allh if j > i and lv2 <= lv), len(L) + 1)
        out[num] = (i, lv, words.strip(), end - 1)
    return out


def summary_pointers(text):
    """each pointer of the Summary: (line, the pointer as written, [numbers], 'SECTION' or 'CHAPTER', the sentence, [(number, heading)])"""
    sm = summary(text)
    if sm is None:
        return None
    s0, _s1, SL = sm
    NH = numbered_heads(text)
    out = []
    for k, l in enumerate(SL):
        for sent in re.split(r'(?<=[.;!?])\s+(?=[A-Z*(])', l):
            for m in PTR_RX.finditer(sent):
                if m.group(4):
                    out.append((s0 + k, m.group(0), [m.group(5)], 'CHAPTER', sent.strip(), []))
                    continue
                a, b = (m.group(1), m.group(2)) if m.group(1) else (m.group(3), None)
                nums = [a]
                if b and '.' not in a and '.' not in b and int(b) > int(a):
                    nums = [str(x) for x in range(int(a), int(b) + 1)]
                elif b:
                    nums = [a, b]
                out.append((s0 + k, m.group(0), nums, 'SECTION', sent.strip(), [(n, NH.get(n)) for n in nums]))
    return out


def apts_section(srep, inside):
    """(6)(b): the sweep's section against A Place to Stand v7.4, whole, or None where it is not inside"""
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


def ref_section(key, text=None, path=None):
    """the paper's section of the refcompare bank, whole, with its counts"""
    raw = open(rel(REFBANK), 'rb').read() if text is None else text.encode('utf-8')
    L = raw.decode('utf-8').split(NL)
    mine = [i for i, l in enumerate(L) if REF_HEAD.match(l) and REF_HEAD.match(l).group(1) == REF_STEM[key]]
    if len(mine) != 1:
        die('THE REFCOMPARE BANK HOLDS %d SECTIONS FOR %s' % (len(mine), REF_STEM[key]))
    i0 = mine[0]
    i1 = next((i for i in range(i0 + 1, len(L)) if L[i].startswith('## ')), len(L))
    sec = [l for l in L[i0:i1] if l.strip()]
    m = REF_HEAD.match(L[i0])
    if path is not None and m.group(3) != path:
        die('THE REFCOMPARE SECTION FOR %s NAMES %s, NOT %s' % (REF_STEM[key], m.group(3), path))
    wk = [REF_WORKS.match(l) for l in sec if REF_WORKS.match(l)]
    w10 = [REF_W10.match(l) for l in sec if REF_W10.match(l)]
    w11 = [REF_W11.match(l) for l in sec if REF_W11.match(l)]
    if len(wk) != 1 or len(w10) != 1 or len(w11) != 1:
        die('THE REFCOMPARE SECTION FOR %s DOES NOT HOLD ONE LINE EACH OF BODY WORKS, [W10] AND [W11]' % REF_STEM[key])
    return dict(lines=sec, rows=int(m.group(6)), agrees=int(m.group(7)), differs=int(m.group(8)), notmap=int(m.group(9)),
                works=int(wk[0].group(1)), works_none=int(wk[0].group(2)), w10=int(w10[0].group(1)), w11=int(w11[0].group(1)),
                said_read=sum(1 for l in sec if REF_READ.search(l)), bytes=len(raw), sha=sha(raw)[:16])


def builder_foot(key, text=None):
    p = rel(BUILDER % key)
    if text is None and not os.path.exists(p):
        return None, None
    t = text if text is not None else io.open(p, encoding='utf-8').read()
    ft = [l for l in t.split(NL) if l.startswith('### ### **')]
    return (ft[-1] if ft else None), t


def splice(rep, key, title, frame, sweep_lines, tail):
    L = rep.rstrip(NL).split(NL)
    if not L[0].startswith(GATE_HEAD):
        die('THE GATE REPORT`S HEAD NOT FOUND')
    L[0] = 'b792 -- (S)(3) THE GATE, LINES (a) TO (e), FOR %s (%s, %s) at %s, by tools/b792_gate.py through tools/b775_gate.py`s readers' % (
        key, title, L[0][len(GATE_HEAD):].split(' (', 1)[1].split(') at ')[0] if ' (' in L[0] else '', utc())
    for mk in (D_MARK, E_MARK, F_MARK):
        if L.count(mk) != 1:
            die('THE MARKER %r FOUND %d TIMES' % (mk[:30], L.count(mk)))
    i = L.index(D_MARK)
    if L[i + 1] != E_MARK or L[i + 2] != F_MARK:
        die('THE MARKERS (d) TO (f) NOT ON THREE LINES IN ORDER')
    fl = ('## (f) THE AUTHOR`S WORD: one question to the author ((R402)(8)(c)), the edition entering in its predecessor`s place or staying '
          'out; this tool enters nothing and decides nothing')
    L[i:i + 3] = frame + sweep_lines + [fl]
    if not L[-1].endswith(V_MARK) or L[-1].count(V_MARK) != 1:
        die('THE GATE REPORT`S VERDICT NOT IN ITS FORM')
    L[-1] = L[-1][:-len(V_MARK)] + tail
    L[-1] = L[-1].replace('THE GATE FOR TEXT %s:' % key, 'THE GATE FOR %s (%s):' % (title, key), 1)
    return NL.join(L) + NL


def reach_lineage(key, y1, y2):
    f = lambda y: ', '.join('%s %d' % (k, v) for k, v in sorted(y.items())) or 'none'   # noqa: E731
    return ('### line (b)`s reach column, two readings, each yield printed: b775`s, by its text`s key and the row`s line in its edition '
            '(tools/b775_gate.py :180, :194), %s ; b776`s, by the declaration`s kernel, tag and full name in b775`s reach bank (relay '
            'data/b775_reach.json, any text`s entry), %s ; b775`s text of this paper %s' % (f(y1), f(y2), B775_KEY[key]))


def done_before(key):
    """the papers of (6)'s order before KEY neither gated (a gate bank) nor refused by the builder (a builder bank not reading REFUSED 0)"""
    out = []
    for k in ORDER[:ORDER.index(key)]:
        if os.path.exists(rel('data/b792_gate_%s.txt' % k)):
            continue
        ft, _t = builder_foot(k)
        if ft is not None and BUILDER_OK not in ft:
            continue
        out.append(k)
    return out


def check(key, bank):
    if key not in ORDER:
        die('THE KEY %s IS NOT ONE OF %s' % (key, ', '.join(ORDER)))
    earlier = done_before(key)
    if bank and earlier:
        die('(R402)(8)`S ORDER: %s PUT TO THE GATE BEFORE %s' % (', '.join(earlier), key))
    bft, _bt = builder_foot(key)
    if bank and (bft is None or BUILDER_OK not in bft):
        die('(6)(a): THE BUILDER BANK %s ABSENT OR NOT READING %s: NO GATE' % (BUILDER % key, BUILDER_OK))
    eds = papers_bank()
    mine = [e for e in eds if e['edition'] == EDITIONS[key]]
    if len(mine) != 1:
        die('THE EDITIONS BANK NAMES %s FOR %s %d TIMES' % (EDITIONS[key], key, len(mine)))
    pb = mine[0]
    path = pb['edition']
    rc, blob = git(K.PP, 'show', 'HEAD:%s' % path)
    if rc != 0:
        die('%s NOT AT THE PAPERS` HEAD' % path)
    work = open(os.path.join(K.PP, *path.split('/')), 'rb').read()
    if work != blob or not sha(blob).startswith(pb['comp_sha'][:16]):
        die('%s: THE WORKING FILE, THE BLOB AT HEAD AND THE EDITIONS BANK DO NOT AGREE' % path)
    text = blob.decode('utf-8')
    sm, sp = summary(text), summary_pointers(text)
    if sm is None:
        frame = ['## (d) THE SUMMARY (b782`s line (d), carried): THE EDITION HOLDS NO LINE OPENING "**Summary" -- LINE (d) VACUOUS, NO POINTER TO READ; the '
                 'head`s lines are printed under (a) for the read']
    else:
        frame = ['## (d) THE SUMMARY (b782`s line (d), carried): :%d-:%d, POINTERS %d, each beside the edition`s heading of that number and its span, for the '
                 'seat`s read of whether the text bears each out (a pointer struck is printed by the seat)' % (sm[0], sm[1], len(sp))]
        for ln, w, nums, kind, sent, hs in sp:
            if kind == 'CHAPTER':
                frame.append('    :%d %s | A CHAPTER, NOT A SECTION OF THIS EDITION: for the read of the work it names | %s' % (ln, w, sent[:400]))
                continue
            hh = ' ; '.join(('§%s -> :%d %s (to :%d)' % (n, h[0], h[2][:90], h[3])) if h else ('§%s -> NO HEADING OF THIS NUMBER' % n) for n, h in hs)
            frame.append('    :%d %s | %s | %s' % (ln, w, hh, sent[:400]))
    rs = ref_section(key, path=path)
    gd, st, h, om = clone_state()
    if st or h != om:
        die('THE GATED CLONE NOT CLEAN AT ITS REMOTE`S MAIN (status %s ; HEAD %s ; origin/main %s)' % (bool(st), h[:8], om[:8]))
    inside = PM.papers_in(gd)
    et = PM.title_of(text) or key
    # ### b781's form: the edition's own earlier edition set apart by its file name, and any paper inside bearing its title with it
    # ### b790, (R400)(2)(v): a companion has no edition inside and sets nothing apart, as b782's gate read its six (tools/b782_gate.py :276);
    # ### a paper inside bearing its title is then refused
    want = [] if key in COMPANIONS else [EARLIER[key]]
    same = [p for p in inside if PM.fold(p[1]) == PM.fold(et) or p[0] == EARLIER.get(key)]
    if [p[0] for p in same] != want:
        die('THE PAPERS SET APART ARE %s, NOT %s' % ([p[0] for p in same], want))
    inside = [p for p in inside if p not in same]
    srep = SW.report(key, et, text, inside, LM.Kernels(ROOT), SW.read_claims(), same)
    SL = srep.rstrip(NL).split(NL)
    if not SL[0].startswith(SWEEP_HEAD):
        die('THE SWEEP REPORT`S HEAD NOT FOUND')
    SL[0] = ('b792 -- (S)(5) THE SWEEP FOR MUTUAL LIGHT, FOR %s (%s) AGAINST THE %d PAPER(S) INSIDE THE GATED REPOSITORY`S CLONE AT %s OTHER THAN '
             'ITS OWN EARLIER EDITION (%s, set apart), at %s, by tools/b792_gate.py through tools/b775_sweep.py`s report (the claims of (S)(5)(iv): '
             'relay data/b775_claims.txt). It prints; it decides nothing.' % (key, et, len(inside), h[:8], EARLIER.get(key, EARLIER_NONE), utc()))
    srep = NL.join(SL) + NL
    sverdict = SL[-1].strip('#* ').rstrip('.')
    ap = apts_section(srep, inside)
    sweep_lines = ['## (e) MUTUAL LIGHT: banked for the read, relay data/b792_sweep_%s.txt; the papers inside at the clone`s %s, its own earlier '
                   'edition (%s) set apart: %s ; its verdict: %s' % (key, h[:8], EARLIER.get(key, EARLIER_NONE), ' ; '.join('*%s*' % p[1] for p in inside) or 'NONE',
                                                                     sverdict)]
    if ap is None:
        sweep_lines.append('  b782`s (6)(b), carried: A Place to Stand v7.4 (%s) NOT INSIDE THE CLONE: no line of the sweep against it' % APTS_FILE)
    else:
        sweep_lines.append('  b782`s (6)(b), carried: THE SWEEP`S SECTION AGAINST A PLACE TO STAND v7.4 (%s), whole, %d lines, for the read of each line that sets a '
                           'sentence of this edition beside one of the monograph`s: where the two differ it is printed with both sentences, and it does '
                           'not hold the edition back if the edition`s sentence is the one a compiled statement or a read source carries; the closing '
                           'lists each such line for the monograph`s next edition' % (APTS_FILE, len(ap)))
        sweep_lines += ['  | ' + l for l in ap]
    cl = BG.count_lines(text)
    cc = [x for x in cl if x[3]]
    more = ['## b782`s (6)(c), carried: THE HEADINGS AND BOLD LEAD-INS, EACH READ FOR A COUNT THAT NAMES NOTHING: HEADINGS %d, BOLD LEAD-INS %d ; WITH A COUNT WORD '
            '%d, listed for the seat`s read; one whose count names nothing is an item' % (
                sum(1 for x in cl if x[1] == 'HEADING'), sum(1 for x in cl if x[1] == 'LEAD-IN'), len(cc))]
    more += ['    :%d | %s | %s | %s' % (i, kd, ', '.join(cw), w[:200]) for i, kd, w, cw in cc]
    sd, nref = BG.said_lines(RF.bulleted(text)[0])   # ### b786: A Place to Stand's References are paragraphs, read in their own form (tools/b792_refcompare.py bulleted)
    sv = [x for x in sd if x[4]]
    sn = [x for x in sd if x[5] and x[3] != 'READ WHOLE']
    more += ['## b782`s (6)(c), carried: EACH SENTENCE OF THE BODY NAMING THE AUTHORS OF A REFERENCE LINE, BESIDE WHAT THE LINE SAYS WAS READ, for the seat`s read (a '
             'sentence that says a source lacks something, where the line does not say it was read whole, is an item): REFERENCE LINES %d ; SENTENCES '
             'NAMING A SOURCE %d ; WITH A VERB OF SAYING OR SHOWING %d ; WITH A NEGATION, THE LINE NOT SAYING READ WHOLE %d ; the authors read as '
             'tools/b779_refcompare.py`s (6), a name followed by a noun it names by eponym set aside' % (nref, len(sd), len(sv), len(sn))]
    for i, s, r, kd, vb, ng in sd:
        more.append('    :%d [%s%s] %s || THE LINE :%d %s | %s | %s' % (
            i, 'SAYS' if vb else 'NAMES', ' ; NEGATION, NOT READ WHOLE' if (ng and kd != 'READ WHOLE') else (' ; NEGATION' if ng else ''), s[:400],
            r['ln'], BG.RC.opening(r['line'], 7), kd, (r['stmt'] or '-')[:300]))
    c1, c2 = BG.line_c_both(text, G.pp_bibliography())
    notpass = [e for e in c2['entries'] if not BG.passing(e['kind'])]
    cbes = ['## (c) BESIDE IT ((R402)(2)(u), b792`s gate reads, the reference tool run as b782`s (7) ran it): THE PAPER`S SECTION OF tools/b792_refcompare.py`S '
            'BANK, relay %s (%d bytes, sha256 %s), whole; %s; a line NOT IN THE MAP is read by the seat`s hand against BIBLIOGRAPHY.md and the '
            'source banks; [W10]`s lines are not items; [W11]`s are printed once' % (
                REFBANK, rs['bytes'], rs['sha'], ('no map of (R387), (R388) or (R390) holds a line for this paper, so each line reads NOT IN THE MAP'
                                                  if rs['notmap'] == rs['rows'] else 'a map line pairs with this paper: AGREES %d, DIFFERS %d, '
                                                  'NOT IN THE MAP %d' % (rs['agrees'], rs['differs'], rs['notmap'])))]
    cbes += ['  | ' + l for l in rs['lines']]
    cbes.append('  line (c)`s entries of a kind that says neither where it was read nor the paper read, for the read: %d%s' % (
        len(notpass), ''.join(' ; :%d %s' % (e['line'], e['kind']) for e in notpass)))
    bline = ['## (b) BESIDE IT ((R402)(8)(a)): THE BUILDER IN ITS CHECK MODE BEFORE ANY QUESTION, relay %s, its foot: %s' % (
        BUILDER % key, bft or 'NO BUILDER BANK (A CHECK RUN WITHOUT --bank)')]
    tail = (' ; (b) BESIDE IT, THE BUILDER: %s ; (c) BESIDE IT, THE REFCOMPARE BANK: ROWS %d, NOT IN THE MAP %d (SAYING READ %d), BODY WORKS %d WITH '
            'NO REFERENCE LINE %d, [W10] NOT ITEMS %d, [W11] %d ; LINE (c)`S ENTRIES OF ANOTHER KIND %d ; (d) THE SUMMARY %s ; (e) THE SWEEP AGAINST '
            '%d PAPER(S) INSIDE BANKED, %s ; (6)(c) HEADINGS AND BOLD LEAD-INS WITH A COUNT WORD %d, SENTENCES NAMING A SOURCE %d, SAYING %d, WITH '
            'A NEGATION NOT READ WHOLE %d, FOR THE SEAT`S READ ; (f) ONE QUESTION TO THE AUTHOR, ENTER OR NOT.**' % (
                'REFUSED 0' if (bft and BUILDER_OK in bft) else 'NOT READ', rs['rows'], rs['notmap'], rs['said_read'], rs['works'], rs['works_none'],
                rs['w10'], rs['w11'], len(notpass), ('POINTERS %d FOR THE SEAT`S READ' % len(sp)) if sp is not None else 'VACUOUS, NONE IN THE EDITION',
                len(inside), ('ITS SECTION AGAINST A PLACE TO STAND v7.4 QUOTED, %d LINES' % len(ap)) if ap else 'A PLACE TO STAND v7.4 NOT INSIDE',
                len(cc), len(sd), len(sv), len(sn)))
    reach = G.jload(G.REACH)
    lb = G.line_b(key, text, G.Kern(ROOT), reach)
    y1, y2 = BG.reach_by_name(lb, BG.reach_index(reach))
    rep = G.report(key, path, G.line_a(text), lb, c2, sweep='<<E>>')
    out = splice(rep, key, TITLES[key], frame, sweep_lines + more, tail)
    L = out.split(NL)
    di = L.index(frame[0])
    ci = L.index('## (c) SOURCES, for the read')
    out = NL.join(L[:ci] + bline + L[ci:di] + cbes + L[di:])
    hdr = ('### the edition: %s, %d bytes, sha256 %s, at the papers` HEAD %s, equal to its working file and to the editions bank`s edition after (6)'
           % (path, len(blob), sha(blob)[:16], git(K.PP, 'rev-parse', '--short=8', 'HEAD')[1].decode().strip()))
    out = out.split(NL, 1)[0] + NL + hdr + NL + BG.lineage(c1, c2) + NL + reach_lineage(key, y1, y2) + NL + out.split(NL, 1)[1]
    for s in (out, srep):
        if BG.ids_hit(s):
            die('A REPORT CARRIES AN IDENTIFIER (%d kind(s))' % len(BG.ids_hit(s)))
    print(out, end='')
    print('### the sweep, its verdict: %s' % sverdict)
    if bank:
        for nm, s in (('data/b792_gate_%s.txt' % key, out), ('data/b792_sweep_%s.txt' % key, srep)):
            with open(rel(nm), 'x', encoding='utf-8', newline='\n') as f:
                f.write(s)
            print('written %s (%d bytes, sha256 %s)' % (nm, len(s.encode('utf-8')), sha(s)[:16]))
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
    head = '| Label | Claim | Declaration | Kernel and tag | File and line | Grade | Status |\n|---|---|---|---|---|---|---|\n'
    good = '| C1 | the class | `B321.classK` | SIDE-explicit-formula v0.47 | `SIDEExplicitFormula/H2Sign.lean` :24 | definition | definition |\n'
    contrib = '*Computational workflow assisted by various LLM instances. Mathematical content, strategies of argument, and editorial decisions are the author\'s.*\n'
    paper = ('# A Paper\n\nThe head line.\n\n**Summary.** It states one thing (§1) and stops (§2–3); see Chapter 16.\n\n## 1. The Result\n\nBody text.\n\n'
             '## 2. The Stop\n\nx\n\n## Correspondence\n\n' + head + good + '\n## For readers of the deposited edition\n\nnone.\n\n## Glossary\n\nterm.\n\n'
             '## References\n\n- B. Third. A work. 1990. Read at content.\n\n' + contrib)
    a, c = G.line_a(paper), G.line_c(paper)
    b = G.line_b('PX', paper, G.Kern(ROOT), dict(facts=dict(G.jload(G.REACH)['facts']), names=[]))
    rep = G.report('PX', 'x.md', a, b, c, sweep='<<E>>')
    sp = splice(rep, 'PX', 'A Paper', ['## (d) THE SUMMARY: planted'], ['## (e) MUTUAL LIGHT: planted'], ' ; PLANTED TAIL.**')
    case('the gate report`s head and its lines (d) to (f) spliced, each marker once and in order, the verdict`s tail replaced, line (f) one question',
         lambda: sp.split(NL)[0].startswith('b792 -- (S)(3) THE GATE, LINES (a) TO (e), FOR PX (A Paper') and '## (d) THE SUMMARY: planted' in sp
         and '## (e) MUTUAL LIGHT: planted' in sp and 'owed' not in sp.split('## (d)')[1] and sp.rstrip().endswith('; PLANTED TAIL.**')
         and 'THE GATE FOR A Paper (PX):' in sp and 'one question to the author ((R402)(8)(c))' in sp)
    case('PLANTED: a report missing its (e) marker refused', lambda: BG._refused(lambda: splice(rep.replace(E_MARK, '## (e) x'), 'PX', 'A', [], [], ' .**')))
    spp = summary_pointers(paper)
    case('(d) PLANTED: the Summary read to the next heading; §1 set beside heading 1, §2–3 read as 2 and 3 (3 with no heading), Chapter 16 read '
         'as a chapter',
         lambda: summary(paper)[0] == 5 and [(x[2], x[3], [n for n, hh in x[5] if hh]) for x in spp] == [
             (['1'], 'SECTION', ['1']), (['2', '3'], 'SECTION', ['2']), (['16'], 'CHAPTER', [])])
    case('(d) PLANTED: an edition with no Summary reads None (line (d) VACUOUS)', lambda: summary('# P\n\n*abstract.*\n\n## 1. A\n') is None
         and summary_pointers('# P\n\n## 1. A\n') is None)
    nh = numbered_heads('# P\n## 1. A\nx\n### 1.1 B\ny\n## 2. C\nz\n## Correspondence\n')
    case('(d) PLANTED: a heading`s span runs to the line before the next heading of its level or above', lambda: nh['1'][0] == 2 and nh['1'][3] == 5
         and nh['1.1'][3] == 5 and nh['2'][3] == 7)
    srep = SW.report('PX', 'A Paper', paper, [], LM.Kernels(ROOT), SW.read_claims(), [])
    case('the sweep with no paper inside: (i) to (iii) vacuous, its head in b775`s form',
         lambda: srep.startswith(SWEEP_HEAD) and 'PAPERS INSIDE 0, SO (i) TO (iii) ARE VACUOUS' in srep)
    case('PLANTED: a report carrying a planted identifier of the live needles refused',
         lambda: G.needles_in('by Planted Author Name', dict(name='Planted Author Name')) == ['name'])
    case('the order of (8): Index Arity, the control, The Exclusion Argument, the Alpoge keystone ; the two editions by keys each with an '
         'earlier edition, the two papers entered as files the new entries',
         lambda: ORDER == ('ARITY', 'EPS', 'EXCL', 'ALP') and COMPANIONS == ('EXCL', 'ALP')
         and sorted(EARLIER) == sorted(k for k in ORDER if k not in COMPANIONS))
    gd, st, h, om = clone_state()
    ins = PM.papers_in(gd)
    names_in = [p[0] for p in ins]
    case('(8)(b): each of the two editions` earlier edition inside the gated clone by its file name, each a version below its edition`s ; no '
         'paper`s name inside before its entry ; no file of a new entry`s stem inside ; A Place to Stand v7.4 inside',
         lambda: all(EARLIER[k] in names_in for k in ORDER if k not in COMPANIONS and os.path.basename(EDITIONS[k]) not in names_in)
         and all(EARLIER[k].rsplit('_v', 1)[0] == os.path.basename(EDITIONS[k]).rsplit('_v', 1)[0] for k in ORDER if k not in COMPANIONS)
         and all(EARLIER[k] != os.path.basename(EDITIONS[k]) for k in ORDER if k not in COMPANIONS)
         and all(os.path.basename(EDITIONS[k]).rsplit('_v', 1)[0] not in [n.rsplit('_v', 1)[0] for n in names_in if os.path.basename(EDITIONS[k]) != n]
                 for k in COMPANIONS) and APTS_FILE in names_in)
    case('the gated clone clean and at its remote`s main', lambda: st == '' and h == om and len(h) == 40)
    eds = papers_bank()
    case('papers_bank() holds each of the four keys` papers once, in (8)`s order, found by its path ; each edition`s source the earlier '
         'edition inside and EQUAL ; each paper entered as a file with no source and ENTERED AS A FILE',
         lambda: all(sum(1 for e in eds if e['edition'] == EDITIONS[k]) == 1 for k in ORDER) and len(eds) == 4
         and [e['edition'] for e in eds] == [EDITIONS[k] for k in ORDER]
         and all(os.path.basename(e['source']) == EARLIER[k] and e['verdict'] == 'EQUAL' for k in ORDER if k not in COMPANIONS
                 for e in eds if e['edition'] == EDITIONS[k])
         and all(e['source'] is None and e['verdict'] == 'ENTERED AS A FILE' for k in COMPANIONS for e in eds if e['edition'] == EDITIONS[k]))
    case('A Place to Stand v7.4`s section found in a planted sweep with another paper`s beside it ; not inside reads None',
         lambda: apts_section('x\n\n## AGAINST *Other*\n  o\n## AGAINST *The Book*\n### (i) one\n  b\n\n## (iv) THE CORRECTED CLAIMS\n  c',
                              [('O.md', 'Other', ''), (APTS_FILE, 'The Book', '')]) == ['## AGAINST *The Book*', '### (i) one', '  b', '']
         and apts_section('## AGAINST *X*', [('O.md', 'X', '')]) is None)
    secs = [ref_section(k, path=EDITIONS[k]) for k in ORDER]
    case('the refcompare bank: one section for each of the four papers, naming its edition, its rows each AGREES, DIFFERS or NOT IN THE MAP, its '
         'body works, [W10] and [W11] read ; rows %s' % ', '.join(str(s['rows']) for s in secs),
         lambda: len(secs) == 4 and all(s['rows'] == s['agrees'] + s['differs'] + s['notmap'] and s['rows'] > 0 and s['works'] >= s['works_none']
                                        for s in secs))
    pt_bank = ('x\n## THE_EXCLUSION_ARGUMENT_FOR_XI_STEP_BY_STEP v2.0.1 (p/a.md, its References from :9, the body to :8): ROWS 2 ; AGREES 0 ; DIFFERS 0 ; NOT IN THE MAP 2\n'
               '  :10 A. B | MAP - = - | THE LINE: READ WHOLE | NOT IN THE MAP\n      BESIDE, FOR THE HAND READ: x\n'
               '  :11 C. D | MAP - = - | THE LINE: NO READ STATED | NOT IN THE MAP\n'
               '  THE WORKS THE BODY NAMES (3; with no reference line 1) ; yield:\n'
               '  [W10] THE REFERENCE LINES NONE OF WHOSE BODY LINES NAMES ALL THEIR AUTHORS (1), each line existing, NOT ITEMS:\n    :11 C. D\n'
               '  [W11] THE LINES "Not read; named for the history" (0)\n\n## BALANCE_AND_POSITIVITY v1.0.1 (p/b.md, x): ROWS 1\n')
    case('the refcompare bank PLANTED: a section read with each count ; another edition`s name refused ; a paper with no section refused',
         lambda: (lambda s: (s['rows'], s['notmap'], s['works'], s['works_none'], s['w10'], s['w11'], s['said_read']) == (2, 2, 3, 1, 1, 0, 1))(
             ref_section('EXCL', pt_bank, 'p/a.md')) and BG._refused(lambda: ref_section('EXCL', pt_bank, 'p/z.md'))
         and BG._refused(lambda: ref_section('ALP', pt_bank)))
    case('(6)(a) PLANTED: a builder foot reading REFUSED 0 lets the gate go on ; one reading REFUSED 1 does not',
         lambda: BUILDER_OK in builder_foot('EXCL', '### ### **THE BUILDER: x ; THE EDITION REFUSED 0, THE GATE GOES ON ; y.**\n')[0]
         and BUILDER_OK not in builder_foot('EXCL', '### ### **THE BUILDER: x ; THE EDITION REFUSED 1 ; y.**\n')[0])
    pc = BG.count_lines('# The Paper\n\n## 4. The two channels\n\n**The three facts.** text\n\n## 5. Notation\n')
    case('(6)(c) PLANTED: headings and bold lead-ins read, a section`s own number set aside, each count word listed',
         lambda: [(x[0], x[1], x[3]) for x in pc if x[3]] == [(3, 'HEADING', ['two']), (5, 'LEAD-IN', ['three'])])
    gt = ('# P\n\n## 1. One\n\nSpira shows that the zeros lie off the line. Lee does not treat the case.\n\n## References\n\n'
          '- R. Spira, Some zeros, Math. Comp. 63 (1994). Read whole.\n- Y. Lee, *On the zeros*, arXiv:1204.6297 (2012). Read at text: §2.\n')
    gs, gn = BG.said_lines(gt)
    case('(6)(c) PLANTED: a sentence naming a source by its authors read, a verb of saying marked, a negation where the line is not read whole marked',
         lambda: gn == 2 and [(x[0], x[2]['authors'], x[4], x[5] and x[3] != 'READ WHOLE') for x in gs] == [(5, ['Spira'], True, False), (5, ['Lee'], True, True)])
    case('B775_KEY names the two texts of b775`s ferry :8 for the two editions ([2], [12]) and none for the two new entries',
         lambda: B775_KEY == {'ARITY': 'P12', 'EPS': 'P2', 'EXCL': 'none', 'ALP': 'none'} and sorted(B775_KEY) == sorted(ORDER))
    case('PLANTED: the set-apart reader takes the earlier edition by its file name alone, and refuses a second paper bearing the title',
         lambda: (lambda ins_, et_, k_: [p[0] for p in ins_ if PM.fold(p[1]) == PM.fold(et_) or p[0] == EARLIER[k_]])(
             [('X.md', 'Other', ''), (EARLIER['EPS'], 'Weil Positivity', '')], 'Weil positivity, v3.2', 'EPS') == [EARLIER['EPS']]
         and (lambda ins_, et_, k_: [p[0] for p in ins_ if PM.fold(p[1]) == PM.fold(et_) or p[0] == EARLIER[k_]])(
             [('X.md', 'T', ''), (EARLIER['EPS'], 'T', '')], 'T', 'EPS') != [EARLIER['EPS']])
    ok = 0
    for i, (w, v) in enumerate(cases, 1):
        ok += v
        print('  (%d) %-120s %s' % (i, w, 'AS WANTED' if v else 'NOT AS WANTED'))
    print('### ### **THE GATE TOOL`S CONTROLS: %d OF %d AS WANTED.**' % (ok, len(cases)))
    return 0 if ok == len(cases) else 1


def main(argv):
    if argv[:1] == ['controls']:
        return controls()
    if argv[:1] == ['check'] and len(argv) >= 2:
        return check(argv[1], '--bank' in argv)
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
