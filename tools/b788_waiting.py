# -*- coding: utf-8 -*-
"""tools/b788_waiting.py -- b788 step zero, (R398)(3)(d): EACH PAPER'S WAITING ITEMS, before any edition is written. b786's tool
(tools/b786_waiting.py) under this act's name ((R398)(2)(o)), committed before its run, its count set to seven papers.

(R398)(3)(d): "before an edition is written the waiting-items tool lists for each of the seven papers every line of OPEN_TRAILS and of ERRATA
that names the paper at its next edition and carries no closing word, each with its line; beside each the id of the key of part 2 that serves
it, or the word part 3's block [D] gives that line, or the word of (R396)'s block [D] where b786 printed one, or CARRIED."

CHANGED FROM b786's, each for this act's parts: (a) part 2 and part 3 pinned by this act's sha256; the papers keyed at 183cfdc2. (b) THE KEY'S
LINES: a header naming "OPEN_TRAILS :20808 and :20810" names both lines (LINE_REF then each ", :n" or " and :n" after it). (c) PART 3's [D] IN
ITS OWN FORM: a paragraph opens with the paper's title in capitals and its version ("THE INSTRUCTIONS v5.1, five."), its count a word; an entry
is "O :n" (OPEN_TRAILS) or "E :n" (ERRATA); its word is the capital words right after it, else the word of the group head before it in the
paragraph ("BORNE OUT, nineteen:", "KEYED, two more:", "PAST, three:", "ACT, three:", "KEYED on the author's word [W5], one:"). (d) (R396)'s
[D] WORD: data/b786_waiting.json, the word b786 printed for the same paper at the same file and line (its item's field d), used where neither a
key nor part 3's [D] gives one, printed "(R396)[D] <word>".

THE READING (b786's, its changes at (a) to (d) above), each rule printed in the bank so that a reader can test it:
  (i)   THE FILES: OPEN_TRAILS.md and ERRATA.md at the papers' HEAD (git show HEAD:<file>; the place from tools/b788_worklist.py PP, never
        printed), HEAD's commit printed; part 2 was keyed against PLACE-papers 183cfdc2, whose line numbers its keys cite.
  (ii)  A LINE NAMES A PAPER AT ITS NEXT EDITION in one of three forms, each read on the line alone, as b784 read them:
        OF    -- the paper's name stands in the span after "NEXT EDITION OF" or "NEXT EDITIONS OF" up to ", entered", ";" or the line's end;
        NAMES -- the paper's name stands within 200 characters before "at its next edition", "at their next editions", "at each paper's next
                 edition", "at each such paper's next edition" or "at each named paper's next edition";
        EACH  -- the line opens with "AN ITEM NAMING EACH PAPER AT ITS NEXT EDITION" and names the paper anywhere on it.
        A paper's names: its title and its file stem, case not read (PAPERS below). A line holding a name and "next edition" in no form of
        the three is THE RESIDUE: printed by number for the seat's hand read and listed as no item.
  (iii) A CLOSING WORD: one of CLOSING below, case not read, as a whole word. A line naming the paper in a form of (ii) and carrying a closing
        word is listed apart by number with its words, and is not a waiting item.
  (iv)  THE KEY THAT SERVES IT (changed from b784's: (3)(d) "A key of part 2 whose id opens W- names its line in its item"): a key of part 2
        (data/b788_keys.txt, its sha256 checked) in that paper's section whose header names the item's file and line ("OPEN_TRAILS :20808
        and :20810", "ERRATA :1425"). Every key so naming its line is listed.
  (v)   [D]'S WORD: part 3's block [D] (data/b788_texts.txt, its sha256 checked) in its own form, (c) above. Each paragraph's own count (a
        word) is checked against the entries read from it. [D] covers The Instructions, Exhaustive Enumeration and A Place to Stand.
  (vi)  THE DISPOSITION: SERVED BY KEY <id> where a key serves it; else [D]'s word where [D] gives the line; else (R396)'s [D] word where
        b786 printed one ((d) above); else CARRIED. [D]'s word is
        printed beside a served item as well. The lines [D] gives a paper that are not read as that paper's items are listed apart for the
        seat's hand read. No line's text of OPEN_TRAILS or ERRATA is printed or banked; [D]'s word is part 3's.
THE CONTROL (`control`, and first in `write`, which refuses where it is not AS WANTED): a planted paper with a planted OPEN_TRAILS text of
five lines -- one item in each form OF and NAMES, one line in form OF carrying a closing word, one line naming the paper with no next
edition, one EACH line -- a planted key naming the first item's line, and a planted [D] paragraph giving the second item's line BORNE OUT
and a line no item holds: wanted three items listed (OF served by the planted key, NAMES with [D]'s word, EACH CARRIED), one line set apart
on its closing word, the line with no next edition not listed, and [D]'s other line listed apart.

Usage: python -X utf8 -u tools/b788_waiting.py control
       python -X utf8 -u tools/b788_waiting.py write     -- data/b788_waiting.txt and data/b788_waiting.json, each once, refused where either stands"""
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
OUT_T, OUT_J = 'data/b788_waiting.txt', 'data/b788_waiting.json'
KEYS = 'data/b788_keys.txt'
KEYS_SHA = '9d58f3e70168b5813e26ebed59d74efdcfcfb530f2d04cb259fa1e487a42ba05'
TEXTS = 'data/b788_texts.txt'
TEXTS_SHA = '1ad8821b10208cc48523f7ba4794bd73cf12690372c65d4be5dd88d86e8b717b'
KEYED_AT = '183cfdc2'
PREV_WAITING = 'data/b786_waiting.json'   # ### (d): (R396)'s [D] word as b786 printed it
# ### the seven papers in (6)'s order: (short name, title, its source in part 2, its names, the opening of its [D] paragraph or None)
PAPERS = [
    ('epstein', 'The Epstein Control Object at Discriminant -23', 'phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_v1_3.md',
     [r'Epstein Control Object', r'EPSTEIN_CONTROL_OBJECT'], None),
    ('which', 'Which Structure Confines the Zeros?', 'day1/Which_Structure_Confines_v3_1_2.md',
     [r'Which Structure Confines', r'Which_Structure_Confines'], None),
    ('residue', 'The Residue of the Riemann Hypothesis', 'phase1.5/proofs/THE_RESIDUE_OF_RH_v2_6.md',
     [r'Residue of the Riemann Hypothesis', r'THE_RESIDUE_OF_RH', r'Residue of RH'], None),
    ('paths', 'Paths to the Critical Line', 'phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_6.md',
     [r'Paths to the Critical Line', r'PATHS_TO_THE_CRITICAL_LINE'], None),
    ('instructions', 'The Instructions in the Specification of xi(s), Stage by Stage', 'day1/Seven_Mechanism_Classes_v5_1.md',
     [r'Instructions in the Specification', r'Seven_Mechanism_Classes', r'Seven Mechanism Classes'], 'THE INSTRUCTIONS v5.1'),
    ('exhaustive', 'Exhaustive Enumeration', 'day1/Exhaustive_Enumeration_v3_2.md',
     [r'Exhaustive Enumeration', r'Exhaustive_Enumeration'], 'EXHAUSTIVE ENUMERATION v3.2'),
    ('place', 'A Place to Stand', 'day1/A_Place_to_Stand_v7_2.md',
     [r'\bA Place to Stand\b', r'A_Place_to_Stand'], 'A PLACE TO STAND v7.2'),
]
NUMWORD = {'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9, 'ten': 10, 'thirty': 30,
           'nineteen': 19, 'twenty': 20}
CLOSING = ('CLOSED', 'SERVED', 'DISCHARGED', 'RETIRED', 'STRUCK', 'WITHDRAWN', 'SUPERSEDED', 'ABSORBED', 'RESOLVED')
CLOSE_RE = re.compile(r'(?i)\b(' + '|'.join(CLOSING) + r')\b')
NEXT_RE = re.compile(r'(?i)next editions?')
OF_RE = re.compile(r'(?i)NEXT EDITIONS? OF (.*?)(, entered|;|$)')
NAMES_TAIL = r'.{0,200}?at (its next edition|their next editions?|each paper.s next edition|each such paper.s next edition|each named paper.s next edition)'
EACH_HEAD = 'AN ITEM NAMING EACH PAPER AT ITS NEXT EDITION'
LINE_REF = re.compile(r'\b(OPEN_TRAILS|ERRATA)(?:\.md)? :(\d+)((?:(?:,| and) :\d+)*)')
D_ENTRY = re.compile(r'\b(O|E) :(\d+)')
D_FILE = {'O': 'OPEN_TRAILS.md', 'E': 'ERRATA.md'}
D_WORDS = ('BORNE OUT', 'PAST', 'KEYED', 'ACT', 'OPEN')
D_GROUP = re.compile(r'\b(BORNE OUT|PAST|KEYED|ACT|OPEN)\b[^:()]*?(?:, ([a-z]+)(?: more)?)?:\s')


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
    return [(k, t, s, [re.compile('(?i)' + p) for p in ps], d) for k, t, s, ps, d in papers]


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
    """each key of part 2 by paper section: {source: [(key id, [(file, line)] its header names)]}"""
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


def d_word(rest, group):
    """[D]'s word for an entry: the capital word right after its line number, else the group head's word before it."""
    r = rest.lstrip()
    for w in D_WORDS:
        if r.startswith(w):
            return w
    return group or ''


def d_block(text, papers):
    """part 3's block [D] in its own form: {paper: dict(count the paragraph states, entries [(file, line, word)])}."""
    L = text.split('\n')
    out = {}
    for k, _t, _s, _p, dh in papers:
        if not dh:
            continue
        para = [l for l in L if l.startswith(dh + ',')]
        if len(para) != 1:
            out[k] = dict(count=None, entries=[], found=len(para))
            continue
        p = para[0]
        m = re.match(re.escape(dh) + r', ([a-z]+)\. ', p)
        n = NUMWORD.get(m.group(1)) if m else None
        marks = sorted([(g.start(), 'G', g.group(1)) for g in D_GROUP.finditer(p)] + [(e.start(), 'E', e) for e in D_ENTRY.finditer(p)],
                       key=lambda x: x[0])
        ents, group = [], None
        for pos, kind, obj in marks:
            if kind == 'G':
                group = obj
                continue
            ents.append((D_FILE[obj.group(1)], int(obj.group(2)), d_word(p[obj.end():], group)))
        out[k] = dict(count=n, entries=ents, found=1)
    return out


def prev_words(path, papers):
    """(d): {paper: {(file, line): word}} from b786's waiting bank, the word b786 printed for an item (its field d)."""
    if not os.path.exists(path):
        return {}
    J = json.load(io.open(path, encoding='utf-8'))
    out = {}
    for k, *_r in papers:
        out[k] = {(x['file'], x['line']): x['d'] for x in (J.get('papers', {}).get(k) or {}).get('items', []) if x.get('d')}
    return out


def scan(files, papers, keys, dblk, prev=None):
    """files: [(name, lines)]. Returns {paper: dict(items, closed, residue, d_apart)}."""
    res = {}
    prev = prev or {}
    for k, title, src, pats, _dh in papers:
        items, closed, residue = [], [], []
        dmap = {(f, n): w for f, n, w in (dblk.get(k) or {}).get('entries', [])}
        pmap = prev.get(k) or {}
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
                dw = dmap.get((fname, i), '')
                pw = pmap.get((fname, i), '')
                disp = ('SERVED BY KEY %s' % ', '.join(serve)) if serve else (('[D] %s' % dw) if dw else (('(R396)[D] %s' % pw) if pw else 'CARRIED'))
                items.append(dict(file=fname, line=i, form=fm, version=stem_version(l, src), keys=serve, d=dw, prev_d=pw, disposition=disp,
                                  w_keys=[x for x in serve if x.startswith('W-')]))
        got = set((x['file'], x['line']) for x in items + closed)
        apart = [dict(file=f, line=n, d=w) for (f, n), w in sorted(dmap.items(), key=lambda kv: (kv[0][0], kv[0][1])) if (f, n) not in got]
        res[k] = dict(title=title, source=src, items=items, closed=closed, residue=residue, d_apart=apart)
    return res


AN_EACH_LINE = EACH_HEAD + ', entered at b788 with the editions planted/PLANTED_PAPER_v1_0.md and another: the item [Q95].'


def control():
    """b786's control in this act's forms: a key naming two lines ("OPEN_TRAILS :1 and :7"), part 3's [D] form (an entry's own word, a group
    head's word, an ERRATA entry "E :n", the count as a word), and (R396)'s [D] word for an item neither a key nor part 3 gives."""
    P = compiled([('planted', 'The Planted Paper', 'planted/PLANTED_PAPER_v1_0.md', [r'Planted Paper', r'PLANTED_PAPER'], 'THE PLANTED PAPER v1.0')])
    T = ['A FACT ITEM FOR THE NEXT EDITION OF planted/PLANTED_PAPER_v1_0.md, entered at b788: the item [Q91].',
         'AN ITEM NAMING A PAPER AT ITS NEXT EDITION, entered at b788: the item [Q92]. It names The Planted Paper at its next edition.',
         'A FACT ITEM FOR THE NEXT EDITION OF planted/PLANTED_PAPER_v1_0.md, entered at b788: the item [Q93], CLOSED at b788.',
         'A LINE NAMING The Planted Paper and no edition of it, the item [Q94].',
         AN_EACH_LINE,
         'A FACT ITEM FOR THE NEXT EDITION OF planted/PLANTED_PAPER_v1_0.md, entered at b788: the item [Q96].',
         'A FACT ITEM FOR THE NEXT EDITION OF planted/PLANTED_PAPER_v1_0.md, entered at b788: the item [Q97].',
         'A FACT ITEM FOR THE NEXT EDITION OF planted/PLANTED_PAPER_v1_0.md, entered at b788: the item [Q98].']
    E = ['A FACT ITEM FOR THE NEXT EDITION OF planted/PLANTED_PAPER_v1_0.md, an erratum, entered at b788: the item [Q99].']
    keys = key_lines('==== planted/PLANTED_PAPER_v1_0.md ====\nKEY W-PLA-01 | REPLACE-PART | the fact items at OPEN_TRAILS :1 and :7: planted | navigator')
    dblk = d_block('THE PLANTED PAPER v1.0, four. O :2 BORNE OUT (planted). PAST, two: O :9 and E :1 (planted). O :6 KEYED in part: planted.', P)
    prev = {'planted': {('OPEN_TRAILS.md', 8): 'ACT', ('OPEN_TRAILS.md', 2): 'PAST'}}
    r = scan([('OPEN_TRAILS.md', T), ('ERRATA.md', E)], P, keys, dblk, prev)['planted']
    got = ([(x['file'][:1], x['line'], x['form'], x['disposition']) for x in r['items']], [(x['line'], x['closing']) for x in r['closed']],
           [x['line'] for x in r['residue']], [(x['line'], x['d']) for x in r['d_apart']], dblk['planted']['count'])
    want = ([('O', 1, 'OF', 'SERVED BY KEY W-PLA-01'), ('O', 2, 'NAMES', '[D] BORNE OUT'), ('O', 5, 'EACH', 'CARRIED'),
             ('O', 6, 'OF', '[D] KEYED'), ('O', 7, 'OF', 'SERVED BY KEY W-PLA-01'), ('O', 8, 'OF', '(R396)[D] ACT'), ('E', 1, 'OF', '[D] PAST')],
            [(3, ['CLOSED'])], [], [(9, 'PAST')], 4)
    return got == want, got, want


def head_of(pp):
    return subprocess.run(['git', '-C', pp, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()


def main(argv):
    if argv[1:] not in (['control'], ['write']):
        sys.exit('### usage: python -X utf8 -u tools/b788_waiting.py control|write')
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
    PC = compiled(PAPERS)
    dblk = d_block(rawt.decode('utf-8'), PC)
    prev = prev_words(os.path.join(ROOT, PREV_WAITING), PAPERS)
    import b788_worklist as K
    pp = K.PP
    head = head_of(pp)
    files = []
    for f in ('OPEN_TRAILS.md', 'ERRATA.md'):
        b = subprocess.run(['git', '-C', pp, 'show', 'HEAD:' + f], capture_output=True).stdout
        files.append((f, b.decode('utf-8', 'replace').split('\n')))
    res = scan(files, PC, keys, dblk, prev)
    nkeys = sum(len(v) for v in keys.values())
    nref = sum(1 for v in keys.values() for x in v if x[1])
    dcount = [(k, (dblk.get(k) or {}).get('count'), len((dblk.get(k) or {}).get('entries', []))) for k, *_r in PAPERS if k in dblk]
    d_ok = all(c == n for _k, c, n in dcount)
    T = ['b788 -- STEP ZERO, (R398)(3)(d): EACH PAPER`S WAITING ITEMS, BEFORE ANY EDITION IS WRITTEN', '',
         '### written by tools/b788_waiting.py, committed before its run; OPEN_TRAILS.md (%d lines) and ERRATA.md (%d lines) read at the papers` HEAD %s%s;' % (
             len(files[0][1]), len(files[1][1]), head[:8], '' if head.startswith(KEYED_AT) else (' -- NOT %s, WHERE PART 2 WAS KEYED' % KEYED_AT)),
         '### part 2 read at its sha256 %s (%d keys in %d sections, %d naming a line of OPEN_TRAILS or ERRATA); part 3 at %s, its block [D]' % (
             KEYS_SHA[:16], nkeys, len(keys), nref, TEXTS_SHA[:16]),
         '### read by paper: %s ; THE COUNTS %s.' % (', '.join('%s %s=%d' % (k, c, n) for k, c, n in dcount), 'EACH AS ITS PARAGRAPH STATES' if d_ok else 'NOT EACH AS STATED'),
         '### No line`s text printed: each line by its number; [D]`s word is part 3`s.',
         '### THE READING (the tool`s head (ii) to (vi)): a line names a paper at its next edition in form OF (the name in the span after "NEXT EDITION(S) OF"',
         '### up to ", entered", ";" or the end), NAMES (the name within 200 characters before "at its/their/each paper`s/each such paper`s/each named',
         '### paper`s next edition") or EACH (the line opening "%s", the name anywhere); a closing word is one of %s, as a whole word,' % (EACH_HEAD, ', '.join(CLOSING)),
         '### case not read; a key serves an item where its header names the item`s file and line ("OPEN_TRAILS :a and :b" naming both); else part 3`s',
         '### [D] word for the line; else (R396)`s [D] word where b786 printed one (%s, %d words for these papers); else CARRIED.' % (
             PREV_WAITING, sum(len(v) for v in prev.values())),
         '### A line holding a name and "next edition" in no form is THE RESIDUE, printed by number for the seat`s hand read and listed as no',
         '### item; the lines [D] gives a paper and the reading does not hold as its items are listed apart, for the same hand read.',
         '', cl, '']
    tot = dict(items=0, served=0, d=0, prev=0, carried=0, apart=0, closed=0, residue=0)
    by_paper = []
    for k, title, src, _p, _d in PAPERS:
        r = res[k]
        s = [x for x in r['items'] if x['keys']]
        dw = [x for x in r['items'] if not x['keys'] and x['d']]
        pv = [x for x in r['items'] if not x['keys'] and not x['d'] and x['prev_d']]
        c = [x for x in r['items'] if not x['keys'] and not x['d'] and not x['prev_d']]
        for nm, v in (('items', r['items']), ('served', s), ('d', dw), ('prev', pv), ('carried', c), ('apart', r['d_apart']), ('closed', r['closed']), ('residue', r['residue'])):
            tot[nm] += len(v)
        by_paper.append(dict(paper=k, title=title, items=len(r['items']), served=len(s), d=len(dw), prev=len(pv), carried=len(c)))
        T.append('## %s (%s): ITEMS %d -- SERVED %d, [D]`S WORD %d, (R396)[D]`S WORD %d, CARRIED %d ; SET APART ON A CLOSING WORD %d ; THE RESIDUE %d ; [D] LINES NOT ITEMS %d' % (
            title, src, len(r['items']), len(s), len(dw), len(pv), len(c), len(r['closed']), len(r['residue']), len(r['d_apart'])))
        for x in r['items']:
            T.append('  %s :%d | %s | version named %s | %s%s' % (x['file'], x['line'], x['form'], x['version'] or '-', x['disposition'],
                                                              (' ; [D] %s' % x['d']) if x['keys'] and x['d'] else ''))
        for x in r['closed']:
            T.append('  set apart: %s :%d | %s | closing word %s' % (x['file'], x['line'], x['form'], ', '.join(x['closing'])))
        if r['residue']:
            T.append('  the residue: %s' % ', '.join('%s :%d' % (x['file'][:1], x['line']) for x in r['residue']))
        if r['d_apart']:
            T.append('  [D]`s lines not read as items: %s' % ', '.join('%s :%d %s' % (x['file'][:1], x['line'], x['d']) for x in r['d_apart']))
        T.append('')
    T.append('## THE COUNT BY PAPER (for the closing, (3)(d)): ' + ' ; '.join('%s %d (served %d, [D] %d, (R396)[D] %d, carried %d)' % (
        b['paper'], b['items'], b['served'], b['d'], b['prev'], b['carried']) for b in by_paper))
    T.append('')
    T.append('### ### **THE WAITING ITEMS: SEVEN PAPERS ; ITEMS %d -- SERVED %d, [D]`S WORD %d, (R396)[D]`S WORD %d, CARRIED %d ; SET APART %d ; RESIDUE %d ; [D] LINES NOT ITEMS %d ; [D]`S COUNTS %s ; THE CONTROL %s ; THE PAPERS AT %s**' % (
        tot['items'], tot['served'], tot['d'], tot['prev'], tot['carried'], tot['closed'], tot['residue'], tot['apart'], 'AS STATED' if d_ok else 'NOT AS STATED',
        'AS WANTED' if ok else 'NOT AS WANTED', head[:8]))
    text = '\n'.join(T) + '\n'
    J = dict(papers_head=head, keys_sha256=KEYS_SHA, texts_sha256=TEXTS_SHA, control=dict(ok=ok, got=got, want=want), closing=list(CLOSING),
             d_counts=dcount, papers={k: res[k] for k, *_r in PAPERS}, by_paper=by_paper, totals=tot)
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
