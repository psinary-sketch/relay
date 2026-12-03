# -*- coding: utf-8 -*-
"""tools/b776_gate.py -- b776, (R386)(6)(b) AND b775's PART 2 (S)(3): THE GATE, LINES (a) TO (e), FOR THE CRITERION PAPER, THE CONTROL
PAPER AND A PLACE TO STAND, IN THAT ORDER, EACH IN THE EDITION WRITTEN UNDER (R386)(4). Written by the Write tool and committed before any
run of it.

  python -X utf8 -I -u tools/b776_gate.py controls                  the planted controls, each naming what it plants
  python -X utf8 -I -u tools/b776_gate.py check <CRIT|CTRL|APTS> [--bank]
                                                                     the lines printed; --bank writes data/b776_gate_<key>.txt and
                                                                     data/b776_sweep_<key>.txt (mode x), refused where an earlier
                                                                     paper of (6)(b)'s order has no gate bank
  python -X utf8 -I -u tools/b776_gate.py reach <CRIT|CTRL|APTS> [--bank]
                                                                     line (b)'s reach column by this act's reading (kernel, tag, full
                                                                     name); --bank writes data/b776_gate_reach_<key>.txt (mode x)

(a) to (c): b775's gate tool's own readers (tools/b775_gate.py line_a, line_b, line_c and report), its lines unchanged; the report's head
    and its lines (d) to (f) replaced, each marker found once or nothing is printed.
(d) THE FRAME: the paper's paragraph of part 4's block [FP] (data/b776_sources_frame.txt :73-:75) as written; FP-3 after the read :76
    orders, each chapter pointer read at its chapter in the edition (A Place to Stand is refused here until that read is banked).
(e) MUTUAL LIGHT: b775's sweep (tools/b775_sweep.py report) of the edition against each paper then inside the gated repository's clone
    (the worklist's GATED_DIR, clean and at its remote's main), banked for the navigator's read; it decides nothing.
BESIDE THE GATE, by data/b776_misses.txt (11): the order W-ORD-STANDING-IN-ONE-PLACE (OPEN_TRAILS :19781), its condition quoted from the
    ledger at HEAD, and the paper's own list by the order's bank's matcher (tools/b773_standing.py A_LIT and B_LIT, the WORD reading
    beside), listed and not classed; the criterion paper, One Page itself, is not the order's object and its count alone is printed.
(f) THE AUTHOR'S WORD: awaited after (a) to (e) are printed; the tool enters nothing.
No identifier stands in a bank: the needles of b775's gate (live) and this act's address scan are read before it is written.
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
import b776_worklist as K         # noqa: E402
import b776_keys as KT            # noqa: E402
import orders as O                # noqa: E402

NL = '\n'
ROOT = 'D:/'
ORDER = ('CRIT', 'CTRL', 'APTS')                                  # ### (R386)(6)(b)
IDX = {'APTS': 0, 'CRIT': 1, 'CTRL': 2}                            # ### data/b776_editions.json papers, (4)'s order
FP = {'CRIT': 'FP-1', 'CTRL': 'FP-2', 'APTS': 'FP-3'}
TITLES = {'CRIT': 'Weil Positivity Is Equivalent to the Riemann Hypothesis', 'CTRL': 'The Epstein Control Object at Discriminant −23',
          'APTS': 'A Place to Stand'}                                # ### (R386)'s head, ferry :5
PART4, FP_LINES, FP3_ORDER_LINE = 'data/b776_sources_frame.txt', (73, 74, 75), 76
FP_RX = re.compile(r'^\s*(FP-\d), (.+?): "(.*)"\s*$')
FP3_READ, FP3_JSON = 'data/b776_fp3_read.txt', 'data/b776_fp3_read.json'
# ### line (b)'s reach column, two readings (the Edit tool, after A Place to Stand's first dry, 17:45:17Z, before its bank): b775's line_b
# ### (tools/b775_gate.py :180, :194) reads b775's reach bank by b775's text key (P1 to P18) and the row's line in b775's edition, so with this
# ### act's keys every row read NOT IN THE REACH BANK, for the criterion paper (29) and the control paper (77) as for this one (82); this act's
# ### reading takes each placed declaration's outcome by its kernel, its tag and its full name from any text's entry, the outcome being the
# ### declaration's at its tag; b775's tool not edited, both yields printed. B775_KEY names b775's texts of these papers (data/b775_gate_P1.txt
# ### to _P3.txt :1), printed beside and not read by either reading.
REACH_NONE = 'NOT IN THE REACH BANK'
B775_KEY = {'CRIT': 'P1', 'CTRL': 'P2', 'APTS': 'P3'}
AMEND1 = 'data/b776_amend1.json'   # ### amendment 1 to (R386) (iii): the control paper's v1.1 composed again, its size and digest
# ### amendment 2 to (R386), the author's word on question 5 (data/b776_author_words_preseal.txt :38-:52): the book's v6.1 composed again with
# ### A2.1 and A2.2, its size and digest in its own bank (tools/b776_keys.py amend2); "the gate's lines (a) to (e) and the sweep are run again
# ### on the composition". The second run banks beside the first, each first bank standing as written: data/b776_gate_APTS_2.txt,
# ### data/b776_sweep_APTS_2.txt, and FP-3's read made again on the composition, data/b776_fp3_read_2.txt and .json (tools/b776_fp3.py).
AMEND2 = 'data/b776_amend2.json'
ORDER_NAME, ORDER_LINE = 'W-ORD-STANDING-IN-ONE-PLACE', 19781
COND_RX = re.compile(r'its condition: (.*)$')
GATE_HEAD = 'b775 -- (S)(3) THE GATE, LINES (a) TO (c), FOR TEXT '
SWEEP_HEAD = 'b775 -- (S)(5) THE SWEEP FOR MUTUAL LIGHT, FOR THE ENTERING TEXT '
D_MARK = '## (d) THE FRAME: owed, one paragraph banked with the entry and not printed in the paper'
E_MARK = '## (e) MUTUAL LIGHT: <<E>>'
F_MARK = '## (f) THE AUTHOR`S WORD: owed, after (a) to (e) are printed'
V_MARK = ' ; (d) TO (f) OWED.**'
# ### line (c)'s matcher, two versions (the Edit tool, after the control paper's first dry, 17:05:31Z, before its bank): b775's PART_RX
# ### (tools/b775_gate.py :59) names no table, so "Read at its abstract, Table 4 and references" (the control paper's Watkins line, :531)
# ### read DOES NOT PASS, where the standard's own words (tools/b775_gate.py :20) print as not passing "an entry whose only read is at an
# ### abstract"; this act's version adds a numbered table as a part named beside the abstract, and no other word. Each version's yield is
# ### printed in the gate bank; b775's tool is not edited.
PART_RX_B775 = G.PART_RX
PART_RX_B776 = re.compile(PART_RX_B775.pattern + r'|\btables?\s+\d+', re.I)
NOPASS = 'READ AT AN ABSTRACT: DOES NOT PASS'


def line_c_both(text, bib=None):
    """line (c) under b775's matcher and under this act's; G.PART_RX left at this act's"""
    G.PART_RX = PART_RX_B775
    try:
        c1 = G.line_c(text, bib)
    finally:
        G.PART_RX = PART_RX_B776
    return c1, G.line_c(text, bib)


def lineage(c1, c2):
    moved = [(a['line'], a['kind'], b['kind']) for a, b in zip(c1['entries'], c2['entries']) if a['kind'] != b['kind']]
    return ('### line (c)`s matcher, two versions, each yield printed: b775`s PART_RX (tools/b775_gate.py :59), %s %d ; this act`s, a numbered '
            'table added as a part named beside an abstract (the standard`s words, tools/b775_gate.py :20: "an entry whose only read is at an '
            'abstract"), %s %d ; entries %d and %d ; entries whose kind moves %d%s' % (
                NOPASS, c1['kinds'].get(NOPASS, 0), NOPASS, c2['kinds'].get(NOPASS, 0), len(c1['entries']), len(c2['entries']), len(moved),
                ''.join(' ; :%d from %s to %s' % m for m in moved)))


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


def splice(rep, key, title, frame, sweep_line, order_lines, tail):
    L = rep.rstrip(NL).split(NL)
    if not L[0].startswith(GATE_HEAD):
        die('THE GATE REPORT`S HEAD NOT FOUND')
    L[0] = 'b776 -- (S)(3) THE GATE, LINES (a) TO (e), FOR %s (%s, %s) at %s, by tools/b776_gate.py through tools/b775_gate.py`s readers' % (
        key, title, L[0][len(GATE_HEAD):].split(' (', 1)[1].split(') at ')[0] if ' (' in L[0] else '', utc())
    for mk in (D_MARK, E_MARK, F_MARK):
        if L.count(mk) != 1:
            die('THE MARKER %r FOUND %d TIMES' % (mk[:30], L.count(mk)))
    i = L.index(D_MARK)
    L[i:i + 3] = frame + [sweep_line] + order_lines + ['## (f) THE AUTHOR`S WORD: awaited, after (a) to (e) are printed ((R386)(6)(c)); this tool enters nothing']
    if not L[-1].endswith(V_MARK) or L[-1].count(V_MARK) != 1:
        die('THE GATE REPORT`S VERDICT NOT IN ITS FORM')
    L[-1] = L[-1][:-len(V_MARK)] + tail
    L[-1] = L[-1].replace('THE GATE FOR TEXT %s:' % key, 'THE GATE FOR %s (%s):' % (title, key), 1)
    return NL.join(L) + NL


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
    """this act's reading of line (b)'s reach column, set in place on line_b's rows; returns the two yields, b775's as line_b read it and
    this act's, each by its first word."""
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
            '(tools/b775_gate.py :180, :194), %s ; this act`s, by the declaration`s kernel, tag and full name in b775`s reach bank (relay '
            'data/b775_reach.json, any text`s entry), %s ; b775`s text of this paper %s' % (f(y1), f(y2), B775_KEY[key]))


def reach_route(key, bank):
    """line (b)'s reach column by this act's reading, for a paper whose gate bank stands (the criterion and control papers were banked with
    b775's reading alone): printed, and with --bank written to data/b776_gate_reach_<key>.txt (mode x); the gate bank is not touched."""
    if key not in ORDER:
        die('THE KEY %s IS NOT ONE OF %s' % (key, ', '.join(ORDER)))
    eds = json.load(io.open(rel('data/b776_editions.json'), encoding='utf-8'))['papers']
    path = eds[IDX[key]]['edition']
    rc, blob = git(K.PP, 'show', 'HEAD:%s' % path)
    if rc != 0:
        die('%s NOT AT THE PAPERS` HEAD' % path)
    reach = G.jload(G.REACH)
    b = G.line_b(key, blob.decode('utf-8'), G.Kern(ROOT), reach)
    y1, y2 = reach_by_name(b, reach_index(reach))
    out = ['b776 -- LINE (b)`S REACH COLUMN BY THIS ACT`S READING, FOR %s (%s, %s), at %s, by tools/b776_gate.py reach; its gate bank, relay '
           'data/b776_gate_%s.txt, printed b775`s reading alone and is not touched' % (key, TITLES[key], path, utc(), key),
           '### the edition: %s, %d bytes, sha256 %s' % (path, len(blob), sha(blob)[:16]), reach_lineage(key, y1, y2), '']
    for r in b['rows']:
        for p in r['placed']:
            out.append('  :%d %s | `%s` at %s %s | %s' % (r['line'], r['label'], p['full'], p['kernel'], p['ref'], p['reach']))
    out.append('### ### **THE REACH COLUMN FOR %s BY THIS ACT`S READING: DECLARATIONS PLACED %d ; %s.**' % (
        key, sum(y2.values()), ' ; '.join('%s %d' % (k, v) for k, v in sorted(y2.items()))))
    s = NL.join(out) + NL
    if ids_hit(s):
        die('THE REACH REPORT CARRIES AN IDENTIFIER')
    print(s, end='')
    if bank:
        nm = 'data/b776_gate_reach_%s.txt' % key
        with open(rel(nm), 'x', encoding='utf-8', newline='\n') as f:
            f.write(s)
        print('written %s' % nm)
    return 0


def book_amend2(path, am=None):
    """amendment 2's bank for the book, or None before it is written; a bank that does not read v6.1 written at its expected composition
    refuses. `am` given (a control), read in place of the file."""
    if am is None:
        if not os.path.exists(rel(AMEND2)):
            return None
        am = json.load(io.open(rel(AMEND2), encoding='utf-8'))
    if not (am.get('written') is True and am.get('equal') is True and am.get('edition') == path and am.get('comp_sha')):
        die('THE AMENDMENT`S BANK %s DOES NOT READ v6.1 WRITTEN AT ITS EXPECTED COMPOSITION' % AMEND2)
    return am


def sfx(key):
    """'_2' for the book once amendment 2's bank stands (the second run of its gate, FP-3's read and its sweep), else ''."""
    return '_2' if key == 'APTS' and os.path.exists(rel(AMEND2)) else ''


def fp3_paths(key):
    s = sfx(key)
    return FP3_READ.replace('.txt', s + '.txt'), FP3_JSON.replace('.json', s + '.json')


def fp3_frame(fj, para, path, blob, rd=FP3_READ, jp=FP3_JSON):
    """FP-3 after its chapter read: the read must be of this paragraph as part 4 writes it and of this edition by its digest, its controls all
    holding and its quotes all at their lines; the line (d) head names each pointer struck."""
    c = fj.get('controls') or {}
    if not (fj.get('fp3') == para and fj.get('edition') == path and fj.get('sha256') == sha(blob) and c.get('of') and c.get('as_wanted') == c.get('of')
            and fj.get('fp3_after') and all(q['ok'] for p in fj.get('pointers', []) for pl in p['places'] for q in pl['quotes'])):
        die('THE FP-3 READ (%s) IS NOT OF THIS PARAGRAPH AND THIS EDITION, OR ITS CONTROLS OR QUOTES DID NOT ALL HOLD' % jp)
    struck = ' ; '.join('Chapter %s from pointer %d' % (s['place'], s['pointer']) for s in fj.get('struck', [])) or 'none'
    return ('## (d) THE FRAME: FP-3 after its chapter read (part 4 :%d ; relay %s), struck: %s ; banked here with the entry and printed in no paper'
            % (FP3_ORDER_LINE, rd, struck)), fj['fp3_after']


def check(key, bank):
    if key not in ORDER:
        die('THE KEY %s IS NOT ONE OF %s' % (key, ', '.join(ORDER)))
    earlier = [k for k in ORDER[:ORDER.index(key)] if not os.path.exists(rel('data/b776_gate_%s.txt' % k))]
    if bank and earlier:
        die('(R386)(6)(b)`S ORDER: %s PUT TO THE GATE BEFORE %s' % (', '.join(earlier), key))
    eds = json.load(io.open(rel('data/b776_editions.json'), encoding='utf-8'))['papers']
    pb = eds[IDX[key]]
    if key == 'CTRL' and os.path.exists(rel(AMEND1)):
        # ### amendment 1 (iii), by the author's word on question 3: v1.1 composed again with S13.2 in S13.1's place, its digest in its own bank
        am = json.load(io.open(rel(AMEND1), encoding='utf-8'))
        if not (am.get('written') and am.get('equal') and am.get('edition') == pb['edition']):
            die('THE AMENDMENT`S BANK %s DOES NOT READ v1.1 WRITTEN AT ITS EXPECTED COMPOSITION' % AMEND1)
        pb = dict(pb, comp_sha=am['comp_sha'])
    am2 = book_amend2(pb['edition']) if key == 'APTS' else None
    if am2:
        pb = dict(pb, comp_sha=am2['comp_sha'])
    path = pb['edition']
    rc, blob = git(K.PP, 'show', 'HEAD:%s' % path)
    if rc != 0:
        die('%s NOT AT THE PAPERS` HEAD' % path)
    work = open(os.path.join(K.PP, *path.split('/')), 'rb').read()
    if work != blob or not sha(blob).startswith(pb['comp_sha'][:16]):
        die('%s: THE WORKING FILE, THE BLOB AT HEAD AND THE EDITIONS BANK DO NOT AGREE' % path)
    text = blob.decode('utf-8')
    P4 = io.open(rel(PART4), encoding='utf-8').read().split(NL)
    fps = frame_paragraphs(P4)
    n, ftitle, para = fps[FP[key]]
    if ftitle != TITLES[key]:
        die('PART 4 :%d NAMES %r, NOT %r' % (n, ftitle, TITLES[key]))
    frame_head = '## (d) THE FRAME: %s, part 4 :%d (relay %s), banked here with the entry and printed in no paper' % (FP[key], n, PART4)
    if key == 'APTS':
        # ### part 4 :76: FP-3 after its chapter read, banked by tools/b776_fp3.py (committed before its run), each pointer struck printed
        rd, jp = fp3_paths(key)
        if not (os.path.exists(rel(rd)) and os.path.exists(rel(jp))):
            die('FP-3`S CHAPTER READ OWED (part 4 :%d): %s NOT BANKED' % (FP3_ORDER_LINE, rd))
        frame_head, para = fp3_frame(json.load(io.open(rel(jp), encoding='utf-8')), para, path, blob, rd, jp)
    frame = [frame_head, '  ' + para]
    # ### (e)
    gd, st, h, om = clone_state()
    if st or h != om:
        die('THE GATED CLONE NOT CLEAN AT ITS REMOTE`S MAIN (status %s ; HEAD %s ; origin/main %s)' % (bool(st), h[:8], om[:8]))
    inside = PM.papers_in(gd)
    et = PM.title_of(text) or key
    same = [p for p in inside if PM.fold(p[1]) == PM.fold(et)]
    inside = [p for p in inside if p not in same]
    srep = SW.report(key, et, text, inside, LM.Kernels(ROOT), SW.read_claims(), same)
    SL = srep.rstrip(NL).split(NL)
    if not SL[0].startswith(SWEEP_HEAD):
        die('THE SWEEP REPORT`S HEAD NOT FOUND')
    SL[0] = 'b776 -- (S)(5) THE SWEEP FOR MUTUAL LIGHT, FOR %s (%s) AGAINST THE %d PAPER(S) INSIDE THE GATED REPOSITORY`S CLONE AT %s, at %s, by ' \
            'tools/b776_gate.py through tools/b775_sweep.py`s report (the claims of (S)(5)(iv): relay data/b775_claims.txt). It prints; it decides nothing.' % (
                key, et, len(inside), h[:8], utc())
    srep = NL.join(SL) + NL
    sverdict = SL[-1].strip('#* ').rstrip('.')
    sweep_line = '## (e) MUTUAL LIGHT: banked for the navigator`s read, relay data/b776_sweep_%s%s.txt; the papers inside at the clone`s %s: %s ; its verdict: %s' % (
        key, sfx(key), h[:8], ' ; '.join('*%s*' % p[1] for p in inside) or 'NONE', sverdict)
    # ### beside the gate: the order and the paper's own list
    OT = O.trail('HEAD')
    ol = OT[ORDER_LINE - 1]
    m = COND_RX.search(ol)
    ro = dict(O.read(OT)).get(ORDER_NAME)
    if not (ol.startswith('`%s`' % ORDER_NAME) and m and ro and ro['entry'] == ORDER_LINE):
        die('THE ORDER %s NOT READ AT OPEN_TRAILS :%d' % (ORDER_NAME, ORDER_LINE))
    sl = standing_list(text)
    order_lines = ['## BESIDE THE GATE (relay data/b776_misses.txt (11)): THE ORDER %s (OPEN_TRAILS :%d, %s), its condition as the ledger writes it: "%s"' % (
        ORDER_NAME, ORDER_LINE, ro['status'], m.group(1))]
    if key == 'CRIT':
        order_lines.append('  the criterion paper is One Page itself, the place the order names and not its object: its lines by the order`s matcher %d '
                           '(WORD %d), not listed' % (len(sl), sum(1 for x in sl if x[3])))
    else:
        order_lines.append('  the paper`s own list by the order`s bank`s matcher (tools/b773_standing.py, LITERAL; WORD beside), listed and not classed: '
                           'LINES %d, WORD %d' % (len(sl), sum(1 for x in sl if x[3])))
        order_lines += ['    :%d | %s | %s | %s | %s' % (i, ' + '.join(a), ' + '.join(b), 'WORD' if w else 'LITERAL ONLY', l.strip()[:320]) for i, a, b, w, l in sl]
    tail = (' ; (d) THE FRAME %s BANKED HERE ; (e) THE SWEEP AGAINST %d PAPER(S) INSIDE BANKED FOR THE NAVIGATOR`S READ%s ; THE ORDER %s: %s ; '
            '(f) THE AUTHOR`S WORD AWAITED.**' % (FP[key], len(inside), ', (i) TO (iii) VACUOUS' if not inside else '', ORDER_NAME,
                                                   ('NOT ITS OBJECT, %d LINES BY ITS MATCHER' % len(sl)) if key == 'CRIT' else ('LINES LISTED %d, NOT CLASSED' % len(sl))))
    c1, c2 = line_c_both(text, G.pp_bibliography())
    reach = G.jload(G.REACH)
    lb = G.line_b(key, text, G.Kern(ROOT), reach)
    y1, y2 = reach_by_name(lb, reach_index(reach))
    rep = G.report(key, path, G.line_a(text), lb, c2, sweep='<<E>>')
    out = splice(rep, key, TITLES[key], frame, sweep_line, order_lines, tail)
    hdr = ('### the edition: %s, %d bytes, sha256 %s, at the papers` HEAD %s, equal to its working file and to the editions bank`s composition'
           % (path, len(blob), sha(blob)[:16], git(K.PP, 'rev-parse', '--short=8', 'HEAD')[1].decode().strip()))
    if am2:
        hdr += ('\n### the gate run again under amendment 2 to (R386), its 4. (relay data/b776_author_words_preseal.txt :38-:52): the edition composed '
                'again with A2.1 and A2.2 (relay data/b776_amend2.txt), %d bytes, sha256 %s, beside the first composition`s %s ; the first run`s '
                'banks, relay data/b776_gate_APTS.txt and data/b776_sweep_APTS.txt, stand as written' % (am2['comp_bytes'], am2['comp_sha'][:16],
                                                                                                         am2['previous_sha'][:16]))
    out = out.split(NL, 1)[0] + NL + hdr + NL + lineage(c1, c2) + NL + reach_lineage(key, y1, y2) + NL + out.split(NL, 1)[1]
    for s in (out, srep):
        if ids_hit(s):
            die('A REPORT CARRIES AN IDENTIFIER (%d kind(s))' % len(ids_hit(s)))
    print(out, end='')
    print('### the sweep, its verdict: %s' % sverdict)
    if bank:
        for nm, s in (('data/b776_gate_%s%s.txt' % (key, sfx(key)), out), ('data/b776_sweep_%s%s.txt' % (key, sfx(key)), srep)):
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
    P4 = io.open(rel(PART4), encoding='utf-8').read().split(NL)
    fps = frame_paragraphs(P4)
    case('part 4`s three frame paragraphs read, each titled as (R386)`s head names its paper',
         lambda: sorted(fps) == ['FP-1', 'FP-2', 'FP-3'] and all(fps[FP[k]][1] == TITLES[k] for k in ORDER))
    case('part 4 :76 is FP-3`s ordered read', lambda: P4[FP3_ORDER_LINE - 1].strip().startswith('For FP-3, each chapter pointer is read at its chapter'))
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
    sp = splice(rep, 'PX', 'A Paper', ['## (d) THE FRAME: planted'], '## (e) MUTUAL LIGHT: planted', ['## BESIDE THE GATE: planted'], ' ; PLANTED TAIL.**')
    case('the gate report`s head and its lines (d) to (f) spliced, each marker once, the verdict`s tail replaced',
         lambda: sp.split(NL)[0].startswith('b776 -- (S)(3) THE GATE, LINES (a) TO (e), FOR PX (A Paper') and '## (d) THE FRAME: planted' in sp
         and '## (e) MUTUAL LIGHT: planted' in sp and 'owed' not in sp.split('## (d)')[1] and sp.rstrip().endswith('; PLANTED TAIL.**')
         and 'THE GATE FOR A Paper (PX):' in sp)
    case('PLANTED: a report missing its (e) marker refused', lambda: _refused(lambda: splice(rep.replace(E_MARK, '## (e) x'), 'PX', 'A', [], '', [], ' .**')))
    srep = SW.report('PX', 'A Paper', paper, [], LM.Kernels(ROOT), SW.read_claims(), [])
    case('the sweep with no paper inside: (i) to (iii) vacuous, its head in b775`s form',
         lambda: srep.startswith(SWEEP_HEAD) and 'PAPERS INSIDE 0, SO (i) TO (iii) ARE VACUOUS' in srep)
    case('PLANTED: a report carrying a planted identifier of the live needles refused',
         lambda: G.needles_in('by Planted Author Name', dict(name='Planted Author Name')) == ['name'])
    case('the order of (6)(b): CRIT first, then CTRL, then APTS', lambda: ORDER == ('CRIT', 'CTRL', 'APTS'))
    case('the order`s line at OPEN_TRAILS :19781 read, its condition found, OPEN at its entry',
         lambda: COND_RX.search(O.trail('HEAD')[ORDER_LINE - 1]) and dict(O.read(O.trail('HEAD')))[ORDER_NAME]['entry'] == ORDER_LINE)
    gd, st, h, om = clone_state()
    case('the gated clone clean and at its remote`s main', lambda: st == '' and h == om and len(h) == 40)
    eds = json.load(io.open(rel('data/b776_editions.json'), encoding='utf-8'))['papers']
    case('the editions bank`s papers for CRIT, CTRL and APTS', lambda: [eds[IDX[k]]['edition'] for k in ORDER] == [
        'day1/ONE_PAGE_PROOF_v3_1.md', 'phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_v1_1.md', 'day1/A_Place_to_Stand_v6_1.md'])
    pt = paper.replace('- B. Third. A work. 1990. Read at content.\n',
                       '- A. Watkins. A planted title. 2004. Read at its abstract, Table 4 and references.\n'
                       '- C. Other. A planted title. 2000. Read at its abstract.\n- D. Fourth. A planted title. 1999. Read at its abstract and its tables.\n')
    t1, t2 = line_c_both(pt)
    case('(c) PLANTED: an abstract with a numbered table beside it -- b775`s matcher not passing, this act`s for the read; an abstract alone, '
         'and an abstract with tables unnumbered, not passing under both',
         lambda: [e['kind'] for e in t1['entries']] == [NOPASS] * 3 and [e['kind'] for e in t2['entries']] == [
             'READ AT AN ABSTRACT AND A PART NAMED BESIDE IT: FOR THE READ', NOPASS, NOPASS])
    crit = git(K.PP, 'show', 'HEAD:%s' % eds[IDX['CRIT']]['edition'])[1].decode('utf-8')
    k1, k2 = line_c_both(crit, G.pp_bibliography())
    case('(c) the criterion paper`s edition, entered under b775`s matcher: its kinds equal under both, no entry moved',
         lambda: k1['kinds'] == k2['kinds'] and len(k1['entries']) == len(k2['entries']) > 0 and 'entries whose kind moves 0' in lineage(k1, k2))
    fpj = dict(fp3=fps['FP-3'][2], edition='x.md', sha256=sha(b'planted'), controls=dict(as_wanted=12, of=12), fp3_after='after',
               struck=[dict(pointer=2, place='3')], pointers=[dict(places=[dict(quotes=[dict(ok=True)])])])
    case('(d) FP-3 after its read: a read of this paragraph and this edition gives the struck paragraph, its head naming each pointer struck',
         lambda: fp3_frame(fpj, fps['FP-3'][2], 'x.md', b'planted') == (
             '## (d) THE FRAME: FP-3 after its chapter read (part 4 :76 ; relay data/b776_fp3_read.txt), struck: Chapter 3 from pointer 2 ; '
             'banked here with the entry and printed in no paper', 'after'))
    case('(d) PLANTED: a read of another paragraph, of another edition`s digest, with a control not holding, or with a quote not at its line, refused',
         lambda: _refused(lambda: fp3_frame(dict(fpj, fp3='other'), fps['FP-3'][2], 'x.md', b'planted'))
         and _refused(lambda: fp3_frame(fpj, fps['FP-3'][2], 'x.md', b'another'))
         and _refused(lambda: fp3_frame(dict(fpj, controls=dict(as_wanted=11, of=12)), fps['FP-3'][2], 'x.md', b'planted'))
         and _refused(lambda: fp3_frame(dict(fpj, pointers=[dict(places=[dict(quotes=[dict(ok=False)])])]), fps['FP-3'][2], 'x.md', b'planted')))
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
    good = dict(written=True, equal=True, edition='day1/A_Place_to_Stand_v6_1.md', comp_sha='7f6773f3' + '0' * 56, comp_bytes=274613,
                previous_sha='95784a6a' + '0' * 56)

    def refused(am):
        try:
            book_amend2('day1/A_Place_to_Stand_v6_1.md', am)
        except SystemExit:
            return True
        return False
    case('(18) PLANTED: amendment 2`s bank read for the book -- one at its expected composition taken ; one not equal, one not written, '
         'one of another edition refused ; the second run`s banks named _2 for the book alone, once the bank stands',
         lambda: book_amend2('day1/A_Place_to_Stand_v6_1.md', good) is good and refused(dict(good, equal=False))
         and refused(dict(good, written=False)) and refused(dict(good, edition='day1/A_Place_to_Stand_v6_0.md'))
         and sfx('CRIT') == '' and sfx('CTRL') == '' and sfx('APTS') == ('_2' if os.path.exists(rel(AMEND2)) else '')
         and fp3_paths('APTS') == ((FP3_READ.replace('.txt', '_2.txt'), FP3_JSON.replace('.json', '_2.json')) if os.path.exists(rel(AMEND2))
                                   else (FP3_READ, FP3_JSON)))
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
    if argv[:1] == ['reach'] and len(argv) >= 2:
        return reach_route(argv[1], '--bank' in argv)
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
