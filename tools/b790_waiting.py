# -*- coding: utf-8 -*-
"""tools/b790_waiting.py -- b790 step zero, (R400)(3)(d) and (3)(e): EACH PAPER'S WAITING ITEMS, before any edition is written, and THE
EIGHT ITEMS OF PART 3's BLOCK [D]. b788's tool (tools/b788_waiting.py) under this act's name ((R400)(2)(u)), committed before its run, its
count set to eleven papers.

(R400)(3)(d): "before an edition is written the waiting-items tool lists for each of the eleven papers every line of OPEN_TRAILS and of ERRATA
that names the paper at its next edition and carries no closing word, each with its line; beside each the id of the key of part 2 that serves
it, or the word (R396)'s or (R398)'s block [D] gave that line where an act printed one, or CARRIED."
(R400)(3)(e): "THE EIGHT ITEMS OF PART 3'S BLOCK [D], carried by b788 and b789 with a word that names a key of b786: each takes the word and
the closing line [D] gives it."

CHANGED FROM b788's, each for this act's parts: (a) part 2 and part 3 pinned by this act's sha256; the papers keyed at 4f41c3f3; the eleven
papers of (6) in its order. (b) THE EARLIER WORDS: (R398)'s [D] word is the word b788 printed for the same paper at the same file and line
(data/b788_waiting.json, field d), (R396)'s the word b786 printed (data/b786_waiting.json, field d; b788's field prev_d is the same word);
(R398)'s is read first, being the later. (c) PART 3's [D] IS NO LIST BY PAPER: it names eight items by the keys of b786's part 2 that serve
them (seven W- keys by id, and the eighth, b788's "KEYED in the file of the gate items", by the key of data/b786_keys.txt whose header names
its line). Each of the eight is read from data/b786_keys.txt (the key's header names its line) and from data/b788_waiting.json (the line whose
(R396)[D] word reads KEYED); the two readings must agree, eight of eight. Its word: SERVED AT b786 BY ITS KEY <id>. Where such a line is an
item of one of the eleven papers, [D]'s word stands as its disposition unless a key of part 2 serves it.

THE READING (b788's, its changes at (a) to (c) above), each rule printed in the bank so that a reader can test it:
  (i)   THE FILES: OPEN_TRAILS.md and ERRATA.md at the papers' HEAD (git show HEAD:<file>; the place from tools/b790_worklist.py PP, never
        printed), HEAD's commit printed; part 2 was keyed against PLACE-papers 4f41c3f3, whose line numbers its keys cite.
  (ii)  A LINE NAMES A PAPER AT ITS NEXT EDITION in one of three forms, each read on the line alone, as b784 read them:
        OF    -- the paper's name stands in the span after "NEXT EDITION OF" or "NEXT EDITIONS OF" up to ", entered", ";" or the line's end;
        NAMES -- the paper's name stands within 200 characters before "at its next edition", "at their next editions", "at each paper's next
                 edition", "at each such paper's next edition" or "at each named paper's next edition";
        EACH  -- the line opens with "AN ITEM NAMING EACH PAPER AT ITS NEXT EDITION" and names the paper anywhere on it.
        A paper's names: its title, its earlier titles and its file stem, case not read (PAPERS below). A line holding a name and "next
        edition" in no form of the three is THE RESIDUE: printed by number for the seat's hand read and listed as no item.
  (iii) A CLOSING WORD: one of CLOSING below, case not read, as a whole word. A line naming the paper in a form of (ii) and carrying a closing
        word is listed apart by number with its words, and is not a waiting item.
  (iv)  THE KEY THAT SERVES IT: a key of part 2 (data/b790_keys.txt, its sha256 checked) in that paper's section whose header names the
        item's file and line ("OPEN_TRAILS :20838", "ERRATA :1425"; "OPEN_TRAILS :a and :b" naming both; "OPEN_TRAILS :a to :b" naming :a
        alone). Every key so naming its line is listed.
  (v)   THE DISPOSITION: SERVED BY KEY <id> where a key serves it; else part 3's [D] word where [D] gives the line; else (R398)'s [D] word where
        b788 printed one; else (R396)'s [D] word where b786 printed one; else CARRIED. The lines part 3's [D] gives that are not items of the
        eleven are listed in (3)(e)'s section and nowhere else. No line's text of OPEN_TRAILS or ERRATA is printed or banked.
THE CONTROL (`control`, and first in `write`, which refuses where it is not AS WANTED): a planted paper with a planted OPEN_TRAILS text of
eight lines and an ERRATA line -- items in each form OF, NAMES and EACH, one line in form OF carrying a closing word, one line naming the paper
with no next edition -- a planted key naming two of its lines, part 3's [D] giving one line, (R398)'s word for one line and (R396)'s for two
(one of them also given (R398)'s): wanted each disposition by its precedence; and the finder of (3)(e)'s eighth over a planted keys text, a
W- key and a G- key each naming a line: wanted the G- key alone for the G- key's line.

Usage: python -X utf8 -u tools/b790_waiting.py control
       python -X utf8 -u tools/b790_waiting.py write     -- data/b790_waiting.txt and data/b790_waiting.json, each once, refused where either stands"""
import hashlib
import io
import json
import os
import re
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
OUT_T, OUT_J = 'data/b790_waiting.txt', 'data/b790_waiting.json'
KEYS = 'data/b790_keys.txt'
KEYS_SHA = '497b181c43c93c0fe4ad0878dad42ce6493e4291ad15267425eb6f826ade7d5d'
TEXTS = 'data/b790_texts.txt'
TEXTS_SHA = '93bb704e91fc3110241b9fdd9fa3d505669d7da7690920efb7043f7a6ab28d02'
KEYED_AT = '4f41c3f3'
W398 = 'data/b788_waiting.json'    # ### (b): (R398)'s [D] word as b788 printed it (field d)
W396 = 'data/b786_waiting.json'    # ### (b): (R396)'s [D] word as b786 printed it (field d)
B786_KEYS = 'data/b786_keys.txt'   # ### (c): the keys of b786's part 2 that [D]'s eight name
# ### the eleven papers in (6)'s order: (short name, title, its source in part 2, its names)
PAPERS = [
    ('arity', 'Index Arity at the Critical Line', 'phase1.5/proofs/INDEX_ARITY_AT_THE_CRITICAL_LINE_v1_2.md',
     [r'Index Arity', r'INDEX_ARITY_AT_THE_CRITICAL_LINE']),
    ('epstein', 'The Control at Discriminant −23', 'phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_v1_4.md',
     [r'Epstein Control Object', r'EPSTEIN_CONTROL_OBJECT', r'Control at Discriminant']),
    ('place', 'A Place to Stand', 'day1/A_Place_to_Stand_v7_3.md',
     [r'\bA Place to Stand\b', r'A_Place_to_Stand']),
    ('pair', 'The Pair {2, 3} and the Seven Quadratic Fields of Conductor Dividing 24', 'phase1.5/deep-structure/THE_TWO_THREE_SUBSTRATE_AND_THE_TRIVIUM_v1_1.md',
     [r'The Pair \{2, ?3\}', r'TWO_THREE_SUBSTRATE', r'Two[- ]Three Substrate']),
    ('barriers', 'Invariance Barriers in Analytic Number Theory', 'phase1.5/method/INVARIANCE_BARRIERS_v2_4.md',
     [r'Invariance Barriers', r'INVARIANCE_BARRIERS']),
    ('surround', 'The Unconditional Surround of ξ', 'phase1.5/proofs/THE_UNCONDITIONAL_SURROUND_v1_4.md',
     [r'Unconditional Surround', r'UNCONDITIONAL_SURROUND']),
    ('criterion', 'Weil Positivity Is Equivalent to the Riemann Hypothesis', 'day1/ONE_PAGE_PROOF_v3_3.md',
     [r'Weil Positivity Is Equivalent', r'ONE_PAGE_PROOF', r'criterion paper', r'One[- ]Page Proof', r'\bOne Page\b']),
    ('balance', 'Balance and Positivity', 'phase1.5/spectral/BALANCE_AND_POSITIVITY_v1_0_3.md',
     [r'Balance and Positivity', r'BALANCE_AND_POSITIVITY']),
    ('rcurve', 'The Level Curves of the Real Part of ξ', 'phase1.5/rcurve/R_CURVE_CRITERION_v1_0_1.md',
     [r'Level Curves of the Real Part', r'R_CURVE_CRITERION', r'R[- ]curve criterion']),
    ('simplicity', 'Simplicity of Riemann Zeros', 'phase1.5/simplicity/SIMPLICITY_OF_RIEMANN_ZEROS_v2_0_3.md',
     [r'Simplicity of Riemann Zeros', r'SIMPLICITY_OF_RIEMANN_ZEROS']),
    ('inertness', 'Spectral Inertness of the Product Formula', 'day1/Spectral_Inertness_v3_1.md',
     [r'Spectral Inertness', r'Spectral_Inertness']),
]
assert len(PAPERS) == 11
CLOSING = ('CLOSED', 'SERVED', 'DISCHARGED', 'RETIRED', 'STRUCK', 'WITHDRAWN', 'SUPERSEDED', 'ABSORBED', 'RESOLVED')
CLOSE_RE = re.compile(r'(?i)\b(' + '|'.join(CLOSING) + r')\b')
NEXT_RE = re.compile(r'(?i)next editions?')
OF_RE = re.compile(r'(?i)NEXT EDITIONS? OF (.*?)(, entered|;|$)')
NAMES_TAIL = r'.{0,200}?at (its next edition|their next editions?|each paper.s next edition|each such paper.s next edition|each named paper.s next edition)'
EACH_HEAD = 'AN ITEM NAMING EACH PAPER AT ITS NEXT EDITION'
LINE_REF = re.compile(r'\b(OPEN_TRAILS|ERRATA)(?:\.md)? :(\d+)((?:(?:,| and) :\d+)*)')
GATE_ITEMS_WORD = 'KEYED in the file of the gate items'


def line_refs(hdr):
    """each (file, line) a key's header names: "OPEN_TRAILS :20808 and :20810" names both."""
    out = set()
    for m in LINE_REF.finditer(hdr):
        f = '%s.md' % m.group(1)
        out.add((f, int(m.group(2))))
        for n in re.findall(r':(\d+)', m.group(3) or ''):
            out.add((f, int(n)))
    return sorted(out)


def compiled(papers):
    return [(k, t, s, [re.compile('(?i)' + p) for p in ps]) for k, t, s, ps in papers]


def form_of(line, pats):
    """the form in which the line names the paper at its next edition, 'RESIDUE', or None where it names no next edition or not the paper."""
    if not any(p.search(line) for p in pats) or not NEXT_RE.search(line):
        return None
    m = OF_RE.search(line)
    if m and any(p.search(m.group(1)) for p in pats):
        return 'OF'
    if any(re.search(p.pattern + NAMES_TAIL, line) for p in pats):
        return 'NAMES'
    if line.startswith(EACH_HEAD):
        return 'EACH'
    return 'RESIDUE'


def stem_version(line, src):
    stem = src.rsplit('_v', 1)[0].split('/')[-1]
    m = re.search(re.escape(stem) + r'_v([0-9_]+)\.md', line)
    return m.group(1) if m else ''


def key_lines(text):
    """each key of a part 2 by paper section: {source: [(key id, [(file, line)] its header names)]}"""
    out, cur = {}, None
    for l in text.split('\n'):
        m = re.match(r'^==== (\S+) ====$', l)
        if m:
            cur = m.group(1)
            out[cur] = []
            continue
        if l.startswith('KEY ') and cur:
            f = [x.strip() for x in l[4:].split('|')]
            hdr = ' | '.join(f[2:])
            out[cur].append((f[0], line_refs(hdr)))
    return out


def keys_naming(keys, fl, exclude_prefix=None):
    """(c): each (section, key id) of a part 2 whose header names (file, line), keys opening exclude_prefix left out."""
    return [(sec, kid) for sec, ks in keys.items() for kid, refs in ks if fl in refs and not (exclude_prefix and kid.startswith(exclude_prefix))]


def prev_words(path, papers):
    """(b): {paper: {(file, line): word}} from an earlier act's waiting bank, the word it printed for an item (its field d)."""
    if not os.path.exists(path):
        return {}
    J = json.load(io.open(path, encoding='utf-8'))
    out = {}
    for k, *_r in papers:
        out[k] = {(x['file'], x['line']): x['d'] for x in (J.get('papers', {}).get(k) or {}).get('items', []) if x.get('d')}
    return out


def scan(files, papers, keys, dnew, p398=None, p396=None):
    """files: [(name, lines)]; dnew: {(file, line): part 3's [D] word}. Returns {paper: dict(items, closed, residue)}."""
    res = {}
    p398, p396 = p398 or {}, p396 or {}
    for k, title, src, pats in papers:
        items, closed, residue = [], [], []
        m398, m396 = p398.get(k) or {}, p396.get(k) or {}
        for fname, L in files:
            for i, l in enumerate(L, 1):
                fm = form_of(l, pats)
                if fm is None:
                    continue
                if fm == 'RESIDUE':
                    residue.append(dict(file=fname, line=i))
                    continue
                cw = sorted(set(x.upper() for x in CLOSE_RE.findall(l)))
                if cw:
                    closed.append(dict(file=fname, line=i, form=fm, closing=cw))
                    continue
                serve = [kid for kid, refs in keys.get(src, []) if (fname, i) in refs]
                dw = dnew.get((fname, i), '')
                w8 = m398.get((fname, i), '')
                w6 = m396.get((fname, i), '')
                if serve:
                    disp = 'SERVED BY KEY %s' % ', '.join(serve)
                elif dw:
                    disp = '[D] %s' % dw
                elif w8:
                    disp = '(R398)[D] %s' % w8
                elif w6:
                    disp = '(R396)[D] %s' % w6
                else:
                    disp = 'CARRIED'
                items.append(dict(file=fname, line=i, form=fm, version=stem_version(l, src), keys=serve, d=dw, d398=w8, d396=w6, disposition=disp))
        res[k] = dict(title=title, source=src, items=items, closed=closed, residue=residue)
    return res


AN_EACH_LINE = EACH_HEAD + ', entered at b790 with the editions planted/PLANTED_PAPER_v1_0.md and another: the item [Q95].'


def control():
    """b788's control in this act's forms: a key naming two lines ("OPEN_TRAILS :1 and :7"), part 3's [D] word for one line, (R398)'s word
    for one line and (R396)'s for two, the precedence key > part 3's [D] > (R398) > (R396) > CARRIED; and the finder of the eighth."""
    P = compiled([('planted', 'The Planted Paper', 'planted/PLANTED_PAPER_v1_0.md', [r'Planted Paper', r'PLANTED_PAPER'])])
    T = ['A FACT ITEM FOR THE NEXT EDITION OF planted/PLANTED_PAPER_v1_0.md, entered at b790: the item [Q91].',
         'AN ITEM NAMING A PAPER AT ITS NEXT EDITION, entered at b790: the item [Q92]. It names The Planted Paper at its next edition.',
         'A FACT ITEM FOR THE NEXT EDITION OF planted/PLANTED_PAPER_v1_0.md, entered at b790: the item [Q93], CLOSED at b790.',
         'A LINE NAMING The Planted Paper and no edition of it, the item [Q94].',
         AN_EACH_LINE,
         'A FACT ITEM FOR THE NEXT EDITION OF planted/PLANTED_PAPER_v1_0.md, entered at b790: the item [Q96].',
         'A FACT ITEM FOR THE NEXT EDITION OF planted/PLANTED_PAPER_v1_0.md, entered at b790: the item [Q97].',
         'A FACT ITEM FOR THE NEXT EDITION OF planted/PLANTED_PAPER_v1_0.md, entered at b790: the item [Q98].']
    E = ['A FACT ITEM FOR THE NEXT EDITION OF planted/PLANTED_PAPER_v1_0.md, an erratum, entered at b790: the item [Q99].']
    keys = key_lines('==== planted/PLANTED_PAPER_v1_0.md ====\nKEY C-PLA-01 | REPLACE-PART | the fact items at OPEN_TRAILS :1 and :7: planted | navigator')
    dnew = {('OPEN_TRAILS.md', 2): 'SERVED AT b786 BY ITS KEY W-PLA-01'}
    p398 = {'planted': {('OPEN_TRAILS.md', 6): 'KEYED', ('OPEN_TRAILS.md', 2): 'PAST'}}
    p396 = {'planted': {('OPEN_TRAILS.md', 8): 'ACT', ('OPEN_TRAILS.md', 6): 'BORNE OUT', ('ERRATA.md', 1): 'PAST'}}
    r = scan([('OPEN_TRAILS.md', T), ('ERRATA.md', E)], P, keys, dnew, p398, p396)['planted']
    k8 = key_lines('==== planted/PLANTED_v1_0.md ====\nKEY W-PLA-02 | REPLACE-PART | the fact item of OPEN_TRAILS :20 | navigator\n'
                   'KEY G-PLA-03 | REPLACE-PART | the gate ITEM 2, with the fact item [H9] of OPEN_TRAILS :21 | navigator')
    got = ([(x['file'][:1], x['line'], x['form'], x['disposition']) for x in r['items']], [(x['line'], x['closing']) for x in r['closed']],
           [x['line'] for x in r['residue']], keys_naming(k8, ('OPEN_TRAILS.md', 21), 'W-'), keys_naming(k8, ('OPEN_TRAILS.md', 20), 'W-'))
    want = ([('O', 1, 'OF', 'SERVED BY KEY C-PLA-01'), ('O', 2, 'NAMES', '[D] SERVED AT b786 BY ITS KEY W-PLA-01'), ('O', 5, 'EACH', 'CARRIED'),
             ('O', 6, 'OF', '(R398)[D] KEYED'), ('O', 7, 'OF', 'SERVED BY KEY C-PLA-01'), ('O', 8, 'OF', '(R396)[D] ACT'), ('E', 1, 'OF', '(R396)[D] PAST')],
            [(3, ['CLOSED'])], [], [('planted/PLANTED_v1_0.md', 'G-PLA-03')], [])
    return got == want, got, want


def eight(texts, k786, w788, files):
    """(3)(e): the eight items of part 3's [D], read two ways that must agree: by the keys [D] names in data/b786_keys.txt (the seven W- by
    id, the eighth by the key whose header names its line) and by data/b788_waiting.json (each item whose (R396)[D] word reads KEYED)."""
    L = texts.split('\n')
    para = [l for l in L if l.startswith('---- [D] ')]
    body = para[0] if len(para) == 1 else ''   # ### part 3's [D] stands on one line, its head and its body together (data/b790_texts.txt :16)
    wids = re.findall(r'\bW-[A-Z]+-\d\d\b', body.split('The word for each of the seven')[0])
    J = json.load(io.open(w788, encoding='utf-8'))
    keyed = []
    for pk, v in J['papers'].items():
        for x in v.get('items', []):
            if (x.get('prev_d') or '').startswith('KEYED'):
                keyed.append((pk, x['file'], x['line'], x['prev_d']))
    out = []
    for wid in wids:
        hit = [(sec, refs) for sec, ks in k786.items() for kid, refs in ks if kid == wid]
        refs = hit[0][1] if len(hit) == 1 else []
        out.append(dict(key=wid, section=hit[0][0] if len(hit) == 1 else '', found=len(hit), lines=refs))
    gate = [x for x in keyed if x[3] == GATE_ITEMS_WORD]
    for pk, f, n, _w in gate:
        ks = keys_naming(k786, (f, n), 'W-')
        out.append(dict(key=', '.join(k for _s, k in ks) if ks else 'CARRIED', section=ks[0][0] if len(ks) == 1 else '', found=len(ks), lines=[(f, n)],
                        eighth=True))
    by_key = sorted((f, n) for x in out for (f, n) in x['lines'])
    by_bank = sorted((f, n) for _pk, f, n, _w in keyed)
    rows = []
    fm = dict(files)
    for x in out:
        for (f, n) in x['lines']:
            l = fm[f][n - 1] if n <= len(fm[f]) else ''
            paper = [pk for pk, ff, nn, _w in keyed if (ff, nn) == (f, n)]
            rows.append(dict(key=x['key'], section=x['section'], found=x['found'], file=f, line=n, paper=paper[0] if paper else '',
                             closing=sorted(set(c.upper() for c in CLOSE_RE.findall(l))), next_edition=bool(NEXT_RE.search(l)),
                             word=('SERVED AT b786 BY ITS KEY %s' % x['key']) if x['found'] == 1 else 'CARRIED', eighth=bool(x.get('eighth'))))
    return dict(w_ids=wids, keyed_in_b788=len(keyed), agree=by_key == by_bank, rows=rows)


def head_of(pp):
    return subprocess.run(['git', '-C', pp, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()


def main(argv):
    if argv[1:] not in (['control'], ['write']):
        sys.exit('### usage: python -X utf8 -u tools/b790_waiting.py control|write')
    ok, got, want = control()
    cl = 'THE CONTROL: %s -- got %s ; wanted %s' % ('AS WANTED' if ok else 'NOT AS WANTED', got, want)
    print(cl)
    if argv[1] == 'control':
        return 0 if ok else 1
    if not ok:
        sys.exit('### THE CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    for p_ in (OUT_T, OUT_J):
        if os.path.exists(os.path.join(ROOT, p_)):
            sys.exit('### %s STANDS -- NOTHING WRITTEN' % p_)
    raw = open(os.path.join(ROOT, KEYS), 'rb').read()
    if hashlib.sha256(raw).hexdigest() != KEYS_SHA:
        sys.exit('### %s IS NOT PART 2 BY ITS SHA256 -- NOTHING WRITTEN' % KEYS)
    rawt = open(os.path.join(ROOT, TEXTS), 'rb').read()
    if hashlib.sha256(rawt).hexdigest() != TEXTS_SHA:
        sys.exit('### %s IS NOT PART 3 BY ITS SHA256 -- NOTHING WRITTEN' % TEXTS)
    keys = key_lines(raw.decode('utf-8'))
    k786 = key_lines(io.open(os.path.join(ROOT, B786_KEYS), encoding='utf-8').read())
    PC = compiled(PAPERS)
    p398 = prev_words(os.path.join(ROOT, W398), PAPERS)
    p396 = prev_words(os.path.join(ROOT, W396), PAPERS)
    import b790_worklist as K
    pp = K.PP
    head = head_of(pp)
    files = []
    for f in ('OPEN_TRAILS.md', 'ERRATA.md'):
        b = subprocess.run(['git', '-C', pp, 'show', 'HEAD:' + f], capture_output=True).stdout
        files.append((f, b.decode('utf-8', 'replace').split('\n')))
    E8 = eight(rawt.decode('utf-8'), k786, os.path.join(ROOT, W398), files)
    dnew = {(x['file'], x['line']): x['word'] for x in E8['rows']}
    res = scan(files, PC, keys, dnew, p398, p396)
    nkeys = sum(len(v) for v in keys.values())
    nref = sum(1 for v in keys.values() for x in v if x[1])
    T = ['b790 -- STEP ZERO, (R400)(3)(d), (e): EACH PAPER`S WAITING ITEMS, BEFORE ANY EDITION IS WRITTEN, AND THE EIGHT ITEMS OF PART 3`S [D]', '',
         '### written by tools/b790_waiting.py, committed before its run; OPEN_TRAILS.md (%d lines) and ERRATA.md (%d lines) read at the papers` HEAD %s%s;' % (
             len(files[0][1]), len(files[1][1]), head[:8], '' if head.startswith(KEYED_AT) else (' -- NOT %s, WHERE PART 2 WAS KEYED' % KEYED_AT)),
         '### part 2 read at its sha256 %s (%d keys in %d sections, %d naming a line of OPEN_TRAILS or ERRATA); part 3 at %s.' % (
             KEYS_SHA[:16], nkeys, len(keys), nref, TEXTS_SHA[:16]),
         '### No line`s text printed: each line by its number; [D]`s word is part 3`s.',
         '### THE READING (the tool`s head (ii) to (v)): a line names a paper at its next edition in form OF (the name in the span after "NEXT EDITION(S) OF"',
         '### up to ", entered", ";" or the end), NAMES (the name within 200 characters before "at its/their/each paper`s/each such paper`s/each named',
         '### paper`s next edition") or EACH (the line opening "%s", the name anywhere); a closing word is one of %s, as a whole word,' % (EACH_HEAD, ', '.join(CLOSING)),
         '### case not read; a key serves an item where its header names the item`s file and line; else part 3`s [D] word for the line; else (R398)`s',
         '### [D] word where b788 printed one (%s, %d words for these papers); else (R396)`s where b786 printed one (%s, %d words); else CARRIED.' % (
             W398, sum(len(v) for v in p398.values()), W396, sum(len(v) for v in p396.values())),
         '### A line holding a name and "next edition" in no form is THE RESIDUE, printed by number for the seat`s hand read and listed as no item.',
         '', cl, '']
    tot = dict(items=0, served=0, d=0, d398=0, d396=0, carried=0, closed=0, residue=0)
    by_paper = []
    for k, title, src, _p in PAPERS:
        r = res[k]
        s = [x for x in r['items'] if x['keys']]
        dw = [x for x in r['items'] if not x['keys'] and x['d']]
        w8 = [x for x in r['items'] if not x['keys'] and not x['d'] and x['d398']]
        w6 = [x for x in r['items'] if not x['keys'] and not x['d'] and not x['d398'] and x['d396']]
        c = [x for x in r['items'] if x['disposition'] == 'CARRIED']
        for nm, v in (('items', r['items']), ('served', s), ('d', dw), ('d398', w8), ('d396', w6), ('carried', c), ('closed', r['closed']), ('residue', r['residue'])):
            tot[nm] += len(v)
        by_paper.append(dict(paper=k, title=title, items=len(r['items']), served=len(s), d=len(dw), d398=len(w8), d396=len(w6), carried=len(c)))
        T.append('## %s (%s): ITEMS %d -- SERVED %d, PART 3`S [D] %d, (R398)[D] %d, (R396)[D] %d, CARRIED %d ; SET APART ON A CLOSING WORD %d ; THE RESIDUE %d' % (
            title, src, len(r['items']), len(s), len(dw), len(w8), len(w6), len(c), len(r['closed']), len(r['residue'])))
        for x in r['items']:
            T.append('  %s :%d | %s | version named %s | %s' % (x['file'], x['line'], x['form'], x['version'] or '-', x['disposition']))
        for x in r['closed']:
            T.append('  set apart: %s :%d | %s | closing word %s' % (x['file'], x['line'], x['form'], ', '.join(x['closing'])))
        if r['residue']:
            T.append('  the residue: %s' % ', '.join('%s :%d' % (x['file'][:1], x['line']) for x in r['residue']))
        T.append('')
    T.append('## THE COUNT BY PAPER (for the closing, (3)(d)): ' + ' ; '.join('%s %d (served %d, [D] %d, (R398)[D] %d, (R396)[D] %d, carried %d)' % (
        b['paper'], b['items'], b['served'], b['d'], b['d398'], b['d396'], b['carried']) for b in by_paper))
    T.append('')
    e_ok = len(E8['rows']) == 8 and E8['agree'] and all(x['found'] == 1 for x in E8['rows'])
    T.append('## (3)(e): THE EIGHT ITEMS OF PART 3`S [D] -- the W- ids [D] names %d (%s) ; the items b788 printed KEYED %d ; the two readings %s' % (
        len(E8['w_ids']), ', '.join(E8['w_ids']), E8['keyed_in_b788'], 'AGREE' if E8['agree'] else 'DO NOT AGREE'))
    for x in E8['rows']:
        T.append('  %s :%d | paper %s | key %s of data/b786_keys.txt (section %s, found %d)%s | closing word on the line %s | [D]`s word: %s' % (
            x['file'], x['line'], x['paper'], x['key'], x['section'], x['found'], ' -- THE EIGHTH, found by its line' if x['eighth'] else '',
            ', '.join(x['closing']) or 'NONE', x['word']))
    T.append('')
    T.append('### ### **THE WAITING ITEMS: ELEVEN PAPERS ; ITEMS %d -- SERVED %d, PART 3`S [D] %d, (R398)[D] %d, (R396)[D] %d, CARRIED %d ; SET APART %d ; RESIDUE %d ; THE EIGHT OF [D] %d, %s ; THE CONTROL %s ; THE PAPERS AT %s**' % (
        tot['items'], tot['served'], tot['d'], tot['d398'], tot['d396'], tot['carried'], tot['closed'], tot['residue'], len(E8['rows']),
        'EACH FOUND ONCE AND THE READINGS AGREE' if e_ok else 'NOT EACH FOUND ONCE OR THE READINGS DISAGREE', 'AS WANTED' if ok else 'NOT AS WANTED', head[:8]))
    text = '\n'.join(T) + '\n'
    J = dict(papers_head=head, keys_sha256=KEYS_SHA, texts_sha256=TEXTS_SHA, control=dict(ok=ok, got=got, want=want), closing=list(CLOSING),
             papers={k: res[k] for k, *_r in PAPERS}, by_paper=by_paper, totals=tot, eight=E8)
    jt = json.dumps(J, indent=1, ensure_ascii=False) + '\n'
    json.loads(jt)
    print(text)
    for p_, s_ in ((OUT_J, jt), (OUT_T, text)):
        tmp = os.path.join(ROOT, p_ + '.tmp')
        with open(tmp, 'wb') as fh:
            fh.write(s_.encode('utf-8'))
        os.replace(tmp, os.path.join(ROOT, p_))
        back = open(os.path.join(ROOT, p_), 'rb').read()
        print('WRITTEN %s (%d bytes, read back %s)' % (p_, len(back), 'EQUAL' if back == s_.encode('utf-8') else 'DIFFERS'))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
