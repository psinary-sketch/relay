# -*- coding: utf-8 -*-
"""tools/b786_waiting.py -- b786 step zero, (R396)(3)(d): EACH PAPER'S WAITING ITEMS, before any edition is written. b784's tool
(tools/b784_waiting.py) under this act's name, committed before its run.

(3)(d): "before an edition is written the waiting-items tool of b784, under this act's name and committed before its run, lists for each of
the thirteen papers every line of OPEN_TRAILS and of ERRATA that names the paper at its next edition and carries no closing word, each with
its line; beside each the id of the key of part 2 that serves it, or the word part 3's block [D] gives that line, or CARRIED. A key of part
2 whose id opens W- names its line in its item. The closing prints the count by paper."

THE READING, each rule printed in the bank so that a reader can test it:
  (i)   THE FILES: OPEN_TRAILS.md and ERRATA.md at the papers' HEAD (git show HEAD:<file>; the place from tools/b786_worklist.py PP, never
        printed), HEAD's commit printed; part 2 was keyed against PLACE-papers 6b77fa51, whose line numbers its W- keys cite.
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
        (data/b786_keys.txt, its sha256 checked) in that paper's section whose header names the item's file and line ("OPEN_TRAILS :20597",
        "ERRATA :1425"). Every key so naming its line is listed; the W- keys are the keys (3)(d) names, and a key of another id naming the
        line is listed beside them as found.
  (v)   [D]'S WORD (new at b786): part 3's block [D] (data/b786_texts.txt, its sha256 checked), read by paper (its paragraph opening with the
        paper's title in capitals) and by line ("O :n" for OPEN_TRAILS, "ERRATA :n"), the word the entry gives that line (its capital words,
        a key id after KEYED, or its words up to the first colon, comma, stop or bracket). Each paragraph's own count "(n)" is checked against
        the line numbers read from it. [D] covers the nine papers of b784; the four papers new to the gate at this act have no paragraph.
  (vi)  THE DISPOSITION: SERVED BY KEY <id> where a key serves it; else [D]'s word where [D] gives the line; else CARRIED. [D]'s word is
        printed beside a served item as well. The lines [D] gives a paper that are not read as that paper's items are listed apart for the
        seat's hand read. No line's text of OPEN_TRAILS or ERRATA is printed or banked; [D]'s word is part 3's.
THE CONTROL (`control`, and first in `write`, which refuses where it is not AS WANTED): a planted paper with a planted OPEN_TRAILS text of
five lines -- one item in each form OF and NAMES, one line in form OF carrying a closing word, one line naming the paper with no next
edition, one EACH line -- a planted key naming the first item's line, and a planted [D] paragraph giving the second item's line BORNE OUT
and a line no item holds: wanted three items listed (OF served by the planted key, NAMES with [D]'s word, EACH CARRIED), one line set apart
on its closing word, the line with no next edition not listed, and [D]'s other line listed apart.

Usage: python -X utf8 -u tools/b786_waiting.py control
       python -X utf8 -u tools/b786_waiting.py write     -- data/b786_waiting.txt and data/b786_waiting.json, each once, refused where either stands"""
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
OUT_T, OUT_J = 'data/b786_waiting.txt', 'data/b786_waiting.json'
KEYS = 'data/b786_keys.txt'
KEYS_SHA = 'c7b09b564a7f60aa83ffdae5891a1ee5a6d48143f2d103e4df6acbf372b144df'
TEXTS = 'data/b786_texts.txt'
TEXTS_SHA = '5f933a1f8ad5292a6b413af93a7dc2bbf286b28cfab0fab8c43392a99fbd3cc1'
KEYED_AT = '6b77fa51'
# ### the thirteen papers in (6)'s order: (short name, title, its source in part 2, its names, the opening of its [D] paragraph or None)
PAPERS = [
    ('criterion', 'Weil Positivity Is Equivalent to the Riemann Hypothesis', 'day1/ONE_PAGE_PROOF_v3_2.md',
     [r'Weil Positivity Is Equivalent', r'ONE_PAGE_PROOF', r'criterion paper', r'One[- ]Page Proof', r'\bOne Page\b'], 'WEIL POSITIVITY IS EQUIVALENT TO THE RIEMANN HYPOTHESIS'),
    ('epstein', 'The Epstein Control Object at Discriminant -23', 'phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_v1_2.md',
     [r'Epstein Control Object', r'EPSTEIN_CONTROL_OBJECT'], 'THE EPSTEIN CONTROL OBJECT AT DISCRIMINANT'),
    ('barriers', 'Invariance Barriers in Analytic Number Theory', 'phase1.5/method/INVARIANCE_BARRIERS_v2_3.md',
     [r'Invariance Barriers', r'INVARIANCE_BARRIERS'], 'INVARIANCE BARRIERS IN ANALYTIC NUMBER THEORY'),
    ('balance', 'Balance and Positivity', 'phase1.5/spectral/BALANCE_AND_POSITIVITY_v1_0_2.md',
     [r'Balance and Positivity', r'BALANCE_AND_POSITIVITY'], 'BALANCE AND POSITIVITY'),
    ('which', 'Which Structure Confines the Zeros?', 'day1/Which_Structure_Confines_v3_1_1.md',
     [r'Which Structure Confines', r'Which_Structure_Confines'], 'WHICH STRUCTURE CONFINES THE ZEROS?'),
    ('simplicity', 'Simplicity of Riemann Zeros', 'phase1.5/simplicity/SIMPLICITY_OF_RIEMANN_ZEROS_v2_0_2.md',
     [r'Simplicity of Riemann Zeros', r'SIMPLICITY_OF_RIEMANN_ZEROS'], 'SIMPLICITY OF RIEMANN ZEROS'),
    ('residue', 'The Residue of the Riemann Hypothesis', 'phase1.5/proofs/THE_RESIDUE_OF_RH_v2_5.md',
     [r'Residue of the Riemann Hypothesis', r'THE_RESIDUE_OF_RH', r'Residue of RH'], 'THE RESIDUE OF THE RIEMANN HYPOTHESIS'),
    ('third', 'The Third Identity Element of Arithmetic', 'day1/Third_Identity_Element_v4_1.md',
     [r'Third Identity Element', r'Third_Identity_Element'], 'THE THIRD IDENTITY ELEMENT OF ARITHMETIC'),
    ('paths', 'Paths to the Critical Line', 'phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_5.md',
     [r'Paths to the Critical Line', r'PATHS_TO_THE_CRITICAL_LINE'], 'PATHS TO THE CRITICAL LINE'),
    ('instructions', 'The Instructions in the Specification of xi(s), Stage by Stage', 'day1/Seven_Mechanism_Classes_v5_0.md',
     [r'Instructions in the Specification', r'Seven_Mechanism_Classes', r'Seven Mechanism Classes'], None),
    ('exhaustive', 'Exhaustive Enumeration', 'day1/Exhaustive_Enumeration_v3_1.md',
     [r'Exhaustive Enumeration', r'Exhaustive_Enumeration'], None),
    ('surround', 'The Unconditional Surround', 'phase1.5/proofs/THE_UNCONDITIONAL_SURROUND_v1_3.md',
     [r'Unconditional Surround', r'UNCONDITIONAL_SURROUND'], None),
    ('place', 'A Place to Stand', 'day1/A_Place_to_Stand_v7_1.md',
     [r'\bA Place to Stand\b', r'A_Place_to_Stand'], None),
]
CLOSING = ('CLOSED', 'SERVED', 'DISCHARGED', 'RETIRED', 'STRUCK', 'WITHDRAWN', 'SUPERSEDED', 'ABSORBED', 'RESOLVED')
CLOSE_RE = re.compile(r'(?i)\b(' + '|'.join(CLOSING) + r')\b')
NEXT_RE = re.compile(r'(?i)next editions?')
OF_RE = re.compile(r'(?i)NEXT EDITIONS? OF (.*?)(, entered|;|$)')
NAMES_TAIL = r'.{0,200}?at (its next edition|their next editions?|each paper.s next edition|each such paper.s next edition|each named paper.s next edition)'
EACH_HEAD = 'AN ITEM NAMING EACH PAPER AT ITS NEXT EDITION'
LINE_REF = re.compile(r'\b(OPEN_TRAILS|ERRATA)(?:\.md)? :(\d+)')
D_ENTRY = re.compile(r'\b(O|ERRATA) (:\d+(?:, :\d+)*) ')
D_FILE = {'O': 'OPEN_TRAILS.md', 'ERRATA': 'ERRATA.md'}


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
            refs = sorted(set(('%s.md' % a, int(b)) for a, b in LINE_REF.findall(hdr)))
            out[cur].append((f[0], refs))
    return out


def d_word(rest):
    """[D]'s word for an entry from the text after its line numbers."""
    m = re.match(r'KEYED[,:]? (?:in the file of the gate items)?\s*([A-Z]+-[A-Z]+-\d+)?', rest)
    if m:
        return ('KEYED ' + (m.group(1) or '')).strip() if m.group(1) else ('KEYED in the file of the gate items' if 'gate items' in rest[:40] else 'KEYED')
    m = re.match(r'((?:[A-Z]{2,})(?: [A-Z]{2,})*)', rest)
    if m:
        return m.group(1)
    return re.split(r'[:,.(]', rest, 1)[0].strip()


def d_block(text, papers):
    """part 3's block [D]: {paper: dict(count the paragraph states, entries [(file, line, word)])}, and the paragraphs read."""
    L = text.split('\n')
    out = {}
    for k, _t, _s, _p, dh in papers:
        if not dh:
            continue
        para = [l for l in L if l.startswith(dh)]
        if len(para) != 1:
            out[k] = dict(count=None, entries=[], found=len(para))
            continue
        p = para[0]
        m = re.match(re.escape(dh) + r'.*? \((\d+)\)\. ', p)
        n = int(m.group(1)) if m else None
        ms = list(D_ENTRY.finditer(p))
        ents = []
        for i, e in enumerate(ms):
            rest = p[e.end(): ms[i + 1].start() if i + 1 < len(ms) else len(p)]
            w = d_word(rest)
            for ln in re.findall(r':(\d+)', e.group(2)):
                ents.append((D_FILE[e.group(1)], int(ln), w))
        out[k] = dict(count=n, entries=ents, found=1)
    return out


def scan(files, papers, keys, dblk):
    """files: [(name, lines)]. Returns {paper: dict(items, closed, residue, d_apart)}."""
    res = {}
    for k, title, src, pats, _dh in papers:
        items, closed, residue = [], [], []
        dmap = {(f, n): w for f, n, w in (dblk.get(k) or {}).get('entries', [])}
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
                disp = ('SERVED BY KEY %s' % ', '.join(serve)) if serve else (('[D] %s' % dw) if dw else 'CARRIED')
                items.append(dict(file=fname, line=i, form=fm, version=stem_version(l, src), keys=serve, d=dw, disposition=disp,
                                  w_keys=[x for x in serve if x.startswith('W-')]))
        got = set((x['file'], x['line']) for x in items + closed)
        apart = [dict(file=f, line=n, d=w) for (f, n), w in sorted(dmap.items(), key=lambda kv: (kv[0][0], kv[0][1])) if (f, n) not in got]
        res[k] = dict(title=title, source=src, items=items, closed=closed, residue=residue, d_apart=apart)
    return res


AN_EACH_LINE = EACH_HEAD + ', entered at b786 with the editions planted/PLANTED_PAPER_v1_0.md and another: the item [Q95].'


def control():
    P = compiled([('planted', 'The Planted Paper', 'planted/PLANTED_PAPER_v1_0.md', [r'Planted Paper', r'PLANTED_PAPER'], 'THE PLANTED PAPER')])
    T = ['A FACT ITEM FOR THE NEXT EDITION OF planted/PLANTED_PAPER_v1_0.md, entered at b786: the item [Q91].',
         'AN ITEM NAMING A PAPER AT ITS NEXT EDITION, entered at b786: the item [Q92]. It names The Planted Paper at its next edition.',
         'A FACT ITEM FOR THE NEXT EDITION OF planted/PLANTED_PAPER_v1_0.md, entered at b786: the item [Q93], CLOSED at b786.',
         'A LINE NAMING The Planted Paper and no edition of it, the item [Q94].',
         AN_EACH_LINE]
    keys = key_lines('==== planted/PLANTED_PAPER_v1_0.md ====\nKEY W-PLA-01 | REPLACE-PART | the fact item of OPEN_TRAILS :1: planted | navigator')
    dblk = d_block('THE PLANTED PAPER v1.0 (2). O :2 BORNE OUT (planted). O :9 PAST (planted).', P)
    r = scan([('OPEN_TRAILS.md', T)], P, keys, dblk)['planted']
    got = ([(x['line'], x['form'], x['disposition']) for x in r['items']], [(x['line'], x['closing']) for x in r['closed']],
           [x['line'] for x in r['residue']], [(x['line'], x['d']) for x in r['d_apart']], dblk['planted']['count'])
    want = ([(1, 'OF', 'SERVED BY KEY W-PLA-01'), (2, 'NAMES', '[D] BORNE OUT'), (5, 'EACH', 'CARRIED')], [(3, ['CLOSED'])], [], [(9, 'PAST')], 2)
    return got == want, got, want


def head_of(pp):
    return subprocess.run(['git', '-C', pp, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()


def main(argv):
    if argv[1:] not in (['control'], ['write']):
        sys.exit('### usage: python -X utf8 -u tools/b786_waiting.py control|write')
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
    import b786_worklist as K
    pp = K.PP
    head = head_of(pp)
    files = []
    for f in ('OPEN_TRAILS.md', 'ERRATA.md'):
        b = subprocess.run(['git', '-C', pp, 'show', 'HEAD:' + f], capture_output=True).stdout
        files.append((f, b.decode('utf-8', 'replace').split('\n')))
    res = scan(files, PC, keys, dblk)
    nkeys = sum(len(v) for v in keys.values())
    nref = sum(1 for v in keys.values() for x in v if x[1])
    dcount = [(k, (dblk.get(k) or {}).get('count'), len((dblk.get(k) or {}).get('entries', []))) for k, *_r in PAPERS if k in dblk]
    d_ok = all(c == n for _k, c, n in dcount)
    T = ['b786 -- STEP ZERO, (R396)(3)(d): EACH PAPER`S WAITING ITEMS, BEFORE ANY EDITION IS WRITTEN', '',
         '### written by tools/b786_waiting.py, committed before its run; OPEN_TRAILS.md (%d lines) and ERRATA.md (%d lines) read at the papers` HEAD %s%s;' % (
             len(files[0][1]), len(files[1][1]), head[:8], '' if head.startswith(KEYED_AT) else (' -- NOT %s, WHERE PART 2 WAS KEYED' % KEYED_AT)),
         '### part 2 read at its sha256 %s (%d keys in %d sections, %d naming a line of OPEN_TRAILS or ERRATA); part 3 at %s, its block [D]' % (
             KEYS_SHA[:16], nkeys, len(keys), nref, TEXTS_SHA[:16]),
         '### read by paper: %s ; THE COUNTS %s.' % (', '.join('%s %s=%d' % (k, c, n) for k, c, n in dcount), 'EACH AS ITS PARAGRAPH STATES' if d_ok else 'NOT EACH AS STATED'),
         '### No line`s text printed: each line by its number; [D]`s word is part 3`s.',
         '### THE READING (the tool`s head (ii) to (vi)): a line names a paper at its next edition in form OF (the name in the span after "NEXT EDITION(S) OF"',
         '### up to ", entered", ";" or the end), NAMES (the name within 200 characters before "at its/their/each paper`s/each such paper`s/each named',
         '### paper`s next edition") or EACH (the line opening "%s", the name anywhere); a closing word is one of %s, as a whole word,' % (EACH_HEAD, ', '.join(CLOSING)),
         '### case not read; a key serves an item where its header names the item`s file and line (the W- keys of (3)(d)); else [D]`s word for the line;',
         '### else CARRIED. A line holding a name and "next edition" in no form is THE RESIDUE, printed by number for the seat`s hand read and listed as no',
         '### item; the lines [D] gives a paper and the reading does not hold as its items are listed apart, for the same hand read.',
         '', cl, '']
    tot = dict(items=0, served=0, d=0, carried=0, apart=0, closed=0, residue=0)
    by_paper = []
    for k, title, src, _p, _d in PAPERS:
        r = res[k]
        s = [x for x in r['items'] if x['keys']]
        dw = [x for x in r['items'] if not x['keys'] and x['d']]
        c = [x for x in r['items'] if not x['keys'] and not x['d']]
        for nm, v in (('items', r['items']), ('served', s), ('d', dw), ('carried', c), ('apart', r['d_apart']), ('closed', r['closed']), ('residue', r['residue'])):
            tot[nm] += len(v)
        by_paper.append(dict(paper=k, title=title, items=len(r['items']), served=len(s), d=len(dw), carried=len(c)))
        T.append('## %s (%s): ITEMS %d -- SERVED %d, [D]`S WORD %d, CARRIED %d ; SET APART ON A CLOSING WORD %d ; THE RESIDUE %d ; [D] LINES NOT ITEMS %d' % (
            title, src, len(r['items']), len(s), len(dw), len(c), len(r['closed']), len(r['residue']), len(r['d_apart'])))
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
    T.append('## THE COUNT BY PAPER (for the closing, (3)(d)): ' + ' ; '.join('%s %d (served %d, [D] %d, carried %d)' % (
        b['paper'], b['items'], b['served'], b['d'], b['carried']) for b in by_paper))
    T.append('')
    T.append('### ### **THE WAITING ITEMS: THIRTEEN PAPERS ; ITEMS %d -- SERVED %d, [D]`S WORD %d, CARRIED %d ; SET APART %d ; RESIDUE %d ; [D] LINES NOT ITEMS %d ; [D]`S COUNTS %s ; THE CONTROL %s ; THE PAPERS AT %s**' % (
        tot['items'], tot['served'], tot['d'], tot['carried'], tot['closed'], tot['residue'], tot['apart'], 'AS STATED' if d_ok else 'NOT AS STATED',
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
