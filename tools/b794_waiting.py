# -*- coding: utf-8 -*-
"""tools/b794_waiting.py -- b794, (R404)(3)(e): EACH PAPER'S WAITING ITEMS. b792's tool (tools/b792_waiting.py) under this act's name
((R404)(2)(u)), committed before its run, its count set to the twenty papers of (6). RUN AT THE CLOSE, NOT AT STEP ZERO: step zero went from
the price table to the editions without this list (data/b794_defects.txt); the list reads OPEN_TRAILS and ERRATA at the papers' 57be4415,
the act's start, where step zero would have read them, so that no line this act appended stands among the items.

(R404)(3)(e): "EACH PAPER'S WAITING ITEMS: the waiting-items tool lists them by paper as at b792; an item no key of part 2 serves is carried
by one line of the closing and is not composed by the seat."

b792's head follows as it stood, read for b794's (twenty papers, all editions by keys, the files at 57be4415):

CHANGED FROM b790's, each for this act's parts and clause: (a) part 2 and part 3 pinned by this act's sha256; the papers keyed at 6d765113;
the four papers of (8) in its order, the two that enter as files with no section of part 2 (each item of theirs CARRIED: (2)(ad), the seat
writes no key for a file). (b) THE DISPOSITION is (3)(d)'s own: SERVED BY KEY <id> where a key of part 2 serves the item, else CARRIED. The
earlier acts' words that b790 ranked ((R400)'s part 3 [D], (R398)'s, (R396)'s) are no rule of (R402); b790's printed disposition for the same
paper, file and line (data/b790_waiting.json) is shown BESIDE each item as a reader's aid and decides nothing. (c) Part 3's [D] at (R402) is
the ledger lines [L1] to [L3], not a list of words; b790's section on (R400)(3)(e)'s eight items has no counterpart and is removed.
(d) THE EXCLUSION ARGUMENT is the next edition of row 1.5a-9 ((6)(a)): its names are its own title and file stem and row 1.5a-9's title and
file stem (REGISTRY :1010 at 6d765113). The three papers whose place it takes are not the paper and are not read as its names.

THE READING (b790's, its changes above), each rule printed in the bank so that a reader can test it:
  (i)   THE FILES: OPEN_TRAILS.md and ERRATA.md at the papers' HEAD (git show HEAD:<file>; the place from tools/b792_worklist.py PP, never
        printed), HEAD's commit printed; part 2 was keyed against PLACE-papers 6d765113.
  (ii)  A LINE NAMES A PAPER AT ITS NEXT EDITION in one of three forms, each read on the line alone:
        OF    -- the paper's name stands in the span after "NEXT EDITION OF" or "NEXT EDITIONS OF" up to ", entered", ";" or the line's end;
        NAMES -- the paper's name stands within 200 characters before "at its next edition", "at their next editions", "at each paper's next
                 edition", "at each such paper's next edition" or "at each named paper's next edition";
        EACH  -- the line opens with "AN ITEM NAMING EACH PAPER AT ITS NEXT EDITION" and names the paper anywhere on it.
        A paper's names: PAPERS below, case not read. A line holding a name and "next edition" in no form of the three is THE RESIDUE: printed
        by number for the seat's hand read and listed as no item.
  (iii) A CLOSING WORD: one of CLOSING below, case not read, as a whole word. A line naming the paper in a form of (ii) and carrying a closing
        word is listed apart by number with its words, and is not a waiting item.
  (iv)  THE KEY THAT SERVES IT: a key of part 2 (data/b792_keys.txt, its sha256 checked) in that paper's section whose header names the
        item's file and line ("OPEN_TRAILS :20838", "ERRATA :1425"; "OPEN_TRAILS :a and :b" naming both). Every key so naming it is listed.
  (v)   THE DISPOSITION: SERVED BY KEY <id> where a key serves it; else CARRIED, by one line of the closing. b790's word beside, deciding nothing.
        No line's text of OPEN_TRAILS or ERRATA is printed or banked.
THE CONTROL (`control`, and first in `write`, which refuses where it is not AS WANTED): a planted paper with a planted OPEN_TRAILS text of
eight lines and an ERRATA line -- items in each form OF, NAMES and EACH, one line in form OF carrying a closing word, one line naming the paper
with no next edition -- a planted key naming two of its lines, and a planted earlier word for two lines: wanted SERVED for the key's two
lines, CARRIED for every other item whatever its earlier word, the earlier word shown beside, the closed line set apart.

Usage: python -X utf8 -u tools/b792_waiting.py control
       python -X utf8 -u tools/b792_waiting.py write     -- data/b792_waiting.txt and data/b792_waiting.json, each once, refused where either stands"""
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
OUT_T, OUT_J = 'data/b794_waiting.txt', 'data/b794_waiting.json'
KEYS = 'data/b794_keys.txt'
KEYS_SHA = 'd41f84721314c5aa81237ec83d4bb31cf6938afbef57cadfe51d5b9f6288bd8d'
TEXTS = 'data/b794_texts.txt'
TEXTS_SHA = '862f9e409ee0c362161a52d998e4a4012ffac3c7209b8f8e0ca25d66955900ef'
KEYED_AT = '57be4415'
W790 = 'data/b792_waiting.json'    # ### (b): b792's printed disposition, shown beside, deciding nothing (the name W790 kept from b790's tool)
# ### the twenty papers in (6)'s order: (short name, title, its source in part 2, how it comes, its names)
PAPERS = [
    ('epstein', 'The Control at Discriminant −23', 'phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_v1_6.md', 'KEYS',
     [r'Epstein Control Object', r'EPSTEIN_CONTROL_OBJECT', r'Control at Discriminant', r'CONTROL_AT_DISCRIMINANT']),
    ('exclusion', 'The Exclusion Argument for ξ(s), Step by Step', 'phase1.5/proofs/THE_EXCLUSION_ARGUMENT_FOR_XI_STEP_BY_STEP_v1_0.md', 'KEYS',
     [r'Exclusion Argument', r'EXCLUSION_ARGUMENT']),
    ('alpoge', 'The Alpöge Archive Beside Weil`s Criterion and Its Control at Discriminant −23', 'phase1.5/proofs/THE_ALPOGE_ARCHIVE_BESIDE_WEILS_CRITERION_v1_0.md', 'KEYS',
     [r'Alp[oö]ge Archive Beside', r'ALPOGE_ARCHIVE', r'Alp[oö]ge keystone']),
    ('place', 'A Place to Stand', 'day1/A_Place_to_Stand_v7_4.md', 'KEYS',
     [r'\bA Place to Stand\b', r'A_Place_to_Stand']),
    ('balance', 'Balance and Positivity', 'phase1.5/spectral/BALANCE_AND_POSITIVITY_v1_0_4.md', 'KEYS',
     [r'Balance and Positivity', r'BALANCE_AND_POSITIVITY']),
    ('exhaustive', 'Exhaustive Enumeration', 'day1/Exhaustive_Enumeration_v3_3.md', 'KEYS',
     [r'Exhaustive Enumeration', r'Exhaustive_Enumeration']),
    ('arity', 'Index Arity at the Critical Line', 'phase1.5/proofs/INDEX_ARITY_AT_THE_CRITICAL_LINE_v1_4.md', 'KEYS',
     [r'Index Arity', r'INDEX_ARITY_AT_THE_CRITICAL_LINE']),
    ('barriers', 'Invariance Barriers in Analytic Number Theory', 'phase1.5/method/INVARIANCE_BARRIERS_v2_5.md', 'KEYS',
     [r'Invariance Barriers', r'INVARIANCE_BARRIERS']),
    ('criterion', 'Weil Positivity Is Equivalent to the Riemann Hypothesis', 'day1/ONE_PAGE_PROOF_v3_4.md', 'KEYS',
     [r'Weil Positivity Is Equivalent', r'WEIL_POSITIVITY_IS_EQUIVALENT', r'ONE_PAGE_PROOF', r'criterion paper', r'One[- ]Page Proof', r'\bOne Page\b']),
    ('paths', 'Paths to the Critical Line', 'phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_7.md', 'KEYS',
     [r'Paths to the Critical Line', r'PATHS_TO_THE_CRITICAL_LINE']),
    ('rcurve', 'The Level Curves of the Real Part of ξ', 'phase1.5/rcurve/R_CURVE_CRITERION_v1_0_2.md', 'KEYS',
     [r'Level Curves of the Real Part', r'LEVEL_CURVES_OF_THE_REAL_PART', r'R_CURVE_CRITERION', r'R[- ]curve criterion']),
    ('simplicity', 'Simplicity of Riemann Zeros', 'phase1.5/simplicity/SIMPLICITY_OF_RIEMANN_ZEROS_v2_0_4.md', 'KEYS',
     [r'Simplicity of Riemann Zeros', r'SIMPLICITY_OF_RIEMANN_ZEROS']),
    ('instructions', 'The Instructions in the Specification of ξ(s)', 'day1/Seven_Mechanism_Classes_v5_2.md', 'KEYS',
     [r'Seven Mechanism Classes', r'Seven_Mechanism_Classes', r'Instructions in the Specification', r'INSTRUCTIONS_IN_THE_SPECIFICATION']),
    ('silence', 'The Silence of Foundations', 'day1/Silence_of_Foundations_v3_1.md', 'KEYS',
     [r'Silence of Foundations', r'Silence_of_Foundations']),
    ('inertness', 'Spectral Inertness of the Product Formula', 'day1/Spectral_Inertness_v3_2.md', 'KEYS',
     [r'Spectral Inertness', r'Spectral_Inertness']),
    ('residue', 'The Residue of the Riemann Hypothesis', 'phase1.5/proofs/THE_RESIDUE_OF_RH_v2_7.md', 'KEYS',
     [r'Residue of the Riemann Hypothesis', r'THE_RESIDUE_OF_RH', r'Residue of RH']),
    ('pair', 'The Pair {2, 3} and the Seven Quadratic Fields of Conductor Dividing 24', 'phase1.5/deep-structure/THE_TWO_THREE_SUBSTRATE_AND_THE_TRIVIUM_v1_2.md', 'KEYS',
     [r'The Pair \{2, ?3\}', r'TWO_THREE_SUBSTRATE', r'Two[- ]Three Substrate', r'THE_PAIR_TWO_THREE']),
    ('surround', 'The Unconditional Surround of ξ', 'phase1.5/proofs/THE_UNCONDITIONAL_SURROUND_v1_5.md', 'KEYS',
     [r'Unconditional Surround', r'UNCONDITIONAL_SURROUND']),
    ('third', 'The Third Identity Element of Arithmetic', 'day1/Third_Identity_Element_v4_2.md', 'KEYS',
     [r'Third Identity Element', r'Third_Identity_Element']),
    ('confines', 'Which Structure Confines the Zeros?', 'day1/Which_Structure_Confines_v3_1_3.md', 'KEYS',
     [r'Which Structure Confines', r'Which_Structure_Confines']),
]
assert len(PAPERS) == 20
CLOSING = ('CLOSED', 'SERVED', 'DISCHARGED', 'RETIRED', 'STRUCK', 'WITHDRAWN', 'SUPERSEDED', 'ABSORBED', 'RESOLVED')
CLOSE_RE = re.compile(r'(?i)\b(' + '|'.join(CLOSING) + r')\b')
NEXT_RE = re.compile(r'(?i)next editions?')
OF_RE = re.compile(r'(?i)NEXT EDITIONS? OF (.*?)(, entered|;|$)')
NAMES_TAIL = r'.{0,200}?at (its next edition|their next editions?|each paper.s next edition|each such paper.s next edition|each named paper.s next edition)'
EACH_HEAD = 'AN ITEM NAMING EACH PAPER AT ITS NEXT EDITION'
LINE_REF = re.compile(r'\b(OPEN_TRAILS|ERRATA)(?:\.md)? :(\d+)((?:(?:,| and) :\d+)*)')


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
    return [(k, t, s, how, [re.compile('(?i)' + p) for p in ps]) for k, t, s, how, ps in papers]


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


def prev_words(path, papers):
    """(b): {paper: {(file, line): disposition}} from b790's waiting bank, shown beside and deciding nothing."""
    if not os.path.exists(path):
        return {}
    J = json.load(io.open(path, encoding='utf-8'))
    out = {}
    for k, *_r in papers:
        out[k] = {(x['file'], x['line']): x['disposition'] for x in (J.get('papers', {}).get(k) or {}).get('items', []) if x.get('disposition')}
    return out


def scan(files, papers, keys, p790=None):
    """files: [(name, lines)]. Returns {paper: dict(items, closed, residue)}."""
    res = {}
    p790 = p790 or {}
    for k, title, src, how, pats in papers:
        items, closed, residue = [], [], []
        m790 = p790.get(k) or {}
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
                disp = ('SERVED BY KEY %s' % ', '.join(serve)) if serve else 'CARRIED'
                items.append(dict(file=fname, line=i, form=fm, version=stem_version(l, src), keys=serve, b790=m790.get((fname, i), ''), disposition=disp))
        res[k] = dict(title=title, source=src, how=how, items=items, closed=closed, residue=residue)
    return res


AN_EACH_LINE = EACH_HEAD + ', entered at b792 with the editions planted/PLANTED_PAPER_v1_0.md and another: the item [Q95].'


def control():
    """b790's control in this act's forms: a key naming two lines ("OPEN_TRAILS :1 and :7"), an earlier word for two lines (one of them a
    line the key serves): wanted SERVED for the key's lines, CARRIED for every other item, the earlier word beside, the closed line apart."""
    P = compiled([('planted', 'The Planted Paper', 'planted/PLANTED_PAPER_v1_0.md', 'KEYS', [r'Planted Paper', r'PLANTED_PAPER'])])
    T = ['A FACT ITEM FOR THE NEXT EDITION OF planted/PLANTED_PAPER_v1_0.md, entered at b792: the item [Q91].',
         'AN ITEM NAMING A PAPER AT ITS NEXT EDITION, entered at b792: the item [Q92]. It names The Planted Paper at its next edition.',
         'A FACT ITEM FOR THE NEXT EDITION OF planted/PLANTED_PAPER_v1_0.md, entered at b792: the item [Q93], CLOSED at b792.',
         'A LINE NAMING The Planted Paper and no edition of it, the item [Q94].',
         AN_EACH_LINE,
         'A FACT ITEM FOR THE NEXT EDITION OF planted/PLANTED_PAPER_v1_0.md, entered at b792: the item [Q96].',
         'A FACT ITEM FOR THE NEXT EDITION OF planted/PLANTED_PAPER_v1_0.md, entered at b792: the item [Q97].',
         'A FACT ITEM FOR THE NEXT EDITION OF planted/PLANTED_PAPER_v1_0.md, entered at b792: the item [Q98].']
    E = ['A FACT ITEM FOR THE NEXT EDITION OF planted/PLANTED_PAPER_v1_0.md, an erratum, entered at b792: the item [Q99].']
    keys = key_lines('==== planted/PLANTED_PAPER_v1_0.md ====\nKEY C-PLA-01 | REPLACE-PART | the fact items at OPEN_TRAILS :1 and :7: planted | navigator')
    p790 = {'planted': {('OPEN_TRAILS.md', 6): '(R398)[D] KEYED', ('OPEN_TRAILS.md', 7): 'CARRIED'}}
    r = scan([('OPEN_TRAILS.md', T), ('ERRATA.md', E)], P, keys, p790)['planted']
    got = ([(x['file'][:1], x['line'], x['form'], x['disposition'], x['b790']) for x in r['items']], [(x['line'], x['closing']) for x in r['closed']],
           [x['line'] for x in r['residue']])
    want = ([('O', 1, 'OF', 'SERVED BY KEY C-PLA-01', ''), ('O', 2, 'NAMES', 'CARRIED', ''), ('O', 5, 'EACH', 'CARRIED', ''),
             ('O', 6, 'OF', 'CARRIED', '(R398)[D] KEYED'), ('O', 7, 'OF', 'SERVED BY KEY C-PLA-01', 'CARRIED'), ('O', 8, 'OF', 'CARRIED', ''),
             ('E', 1, 'OF', 'CARRIED', '')],
            [(3, ['CLOSED'])], [])
    return got == want, got, want


def head_of(pp):
    return subprocess.run(['git', '-C', pp, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()


def main(argv):
    if argv[1:] not in (['control'], ['write']):
        sys.exit('### usage: python -X utf8 -u tools/b794_waiting.py control|write')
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
    p790 = prev_words(os.path.join(ROOT, W790), PAPERS)
    import b794_worklist as K
    pp = K.PP
    head = subprocess.run(['git', '-C', pp, 'rev-parse', KEYED_AT], capture_output=True, text=True).stdout.strip()
    files = []
    for f in ('OPEN_TRAILS.md', 'ERRATA.md'):
        b = subprocess.run(['git', '-C', pp, 'show', KEYED_AT + ':' + f], capture_output=True).stdout
        files.append((f, b.decode('utf-8', 'replace').split('\n')))
    res = scan(files, PC, keys, p790)
    nkeys = sum(len(v) for v in keys.values())
    nref = sum(1 for v in keys.values() for x in v if x[1])
    T = ['b794 -- (R404)(3)(e): EACH PAPER`S WAITING ITEMS, MADE AT THE CLOSE OVER THE LEDGERS AT THE ACT`S START (step zero did not make it: data/b794_defects.txt)', '',
         '### written by tools/b792_waiting.py, committed before its run; OPEN_TRAILS.md (%d lines) and ERRATA.md (%d lines) read at the papers` %s%s, the act`s start;' % (
             len(files[0][1]), len(files[1][1]), head[:8], '' if head.startswith(KEYED_AT) else (' -- NOT %s, WHERE PART 2 WAS KEYED' % KEYED_AT)),
         '### part 2 read at its sha256 %s (%d keys in %d sections, %d naming a line of OPEN_TRAILS or ERRATA); part 3 at %s.' % (
             KEYS_SHA[:16], nkeys, len(keys), nref, TEXTS_SHA[:16]),
         '### No line`s text printed: each line by its number.',
         '### THE READING (the tool`s head (ii) to (v)): a line names a paper at its next edition in form OF (the name in the span after "NEXT EDITION(S) OF"',
         '### up to ", entered", ";" or the end), NAMES (the name within 200 characters before "at its/their/each paper`s/each such paper`s/each named',
         '### paper`s next edition") or EACH (the line opening "%s", the name anywhere); a closing word is one of %s, as a whole word,' % (EACH_HEAD, ', '.join(CLOSING)),
         '### case not read; a key serves an item where its header names the item`s file and line; else CARRIED by one line of the closing ((3)(d)).',
         '### b792`s printed disposition for the same paper, file and line (%s, %d for these papers) is shown beside each item and decides nothing.' % (
             W790, sum(len(v) for v in p790.values())),
         '### Each of the twenty is an edition by keys of part 2 ((4)); an item no key serves is CARRIED by one line of the closing ((3)(e)).',
         '### A line holding a name and "next edition" in no form is THE RESIDUE, printed by number for the seat`s hand read and listed as no item.',
         '', cl, '']
    tot = dict(items=0, served=0, carried=0, closed=0, residue=0)
    by_paper = []
    for k, title, src, how, _p in PAPERS:
        r = res[k]
        s = [x for x in r['items'] if x['keys']]
        c = [x for x in r['items'] if x['disposition'] == 'CARRIED']
        for nm, v in (('items', r['items']), ('served', s), ('carried', c), ('closed', r['closed']), ('residue', r['residue'])):
            tot[nm] += len(v)
        by_paper.append(dict(paper=k, title=title, how=how, items=len(r['items']), served=len(s), carried=len(c)))
        T.append('## %s (%s, %s; part 2 section %s): ITEMS %d -- SERVED %d, CARRIED %d ; SET APART ON A CLOSING WORD %d ; THE RESIDUE %d' % (
            title, src, 'an edition by keys' if how == 'KEYS' else 'entered as a file', 'PRESENT' if src in keys else 'NONE',
            len(r['items']), len(s), len(c), len(r['closed']), len(r['residue'])))
        for x in r['items']:
            T.append('  %s :%d | %s | version named %s | %s | b790 beside: %s' % (x['file'], x['line'], x['form'], x['version'] or '-', x['disposition'], x['b790'] or '-'))
        for x in r['closed']:
            T.append('  set apart: %s :%d | %s | closing word %s' % (x['file'], x['line'], x['form'], ', '.join(x['closing'])))
        if r['residue']:
            T.append('  the residue: %s' % ', '.join('%s :%d' % (x['file'][:1], x['line']) for x in r['residue']))
        T.append('')
    T.append('## THE COUNT BY PAPER (for the closing, (3)(e) and (10)): ' + ' ; '.join('%s %d (served %d, carried %d)' % (
        b['paper'], b['items'], b['served'], b['carried']) for b in by_paper))
    T.append('')
    T.append('### ### **THE WAITING ITEMS: TWENTY PAPERS ; ITEMS %d -- SERVED %d, CARRIED %d ; SET APART %d ; RESIDUE %d ; THE CONTROL %s ; THE PAPERS AT %s**' % (
        tot['items'], tot['served'], tot['carried'], tot['closed'], tot['residue'], 'AS WANTED' if ok else 'NOT AS WANTED', head[:8]))
    text = '\n'.join(T) + '\n'
    J = dict(papers_head=head, keys_sha256=KEYS_SHA, texts_sha256=TEXTS_SHA, control=dict(ok=ok, got=got, want=want), closing=list(CLOSING),
             papers={k: res[k] for k, *_r in PAPERS}, by_paper=by_paper, totals=tot)
    jt = json.dumps(J, indent=1, ensure_ascii=False) + '\n'
    json.loads(jt)
    print(text)
    for p_, s_ in ((OUT_J, jt), (OUT_T, text)):
        with open(os.path.join(ROOT, p_), 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(s_)
        back = open(os.path.join(ROOT, p_), 'rb').read()
        print('WRITTEN %s (%d bytes, read back %s)' % (p_, len(back), 'EQUAL' if back == s_.encode('utf-8') else 'DIFFERS'))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
