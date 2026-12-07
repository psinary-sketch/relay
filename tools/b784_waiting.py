# -*- coding: utf-8 -*-
"""tools/b784_waiting.py -- b784 step zero, (R394)(3)(d): EACH PAPER'S WAITING ITEMS, before any edition is written. Committed before its run.

(3)(d): "before an edition is written a tool of the act, committed before its run, lists for each of the nine papers every line of
OPEN_TRAILS and of ERRATA that names the paper at its next edition and carries no closing word, each with its line; beside each the id of
the key of part 2 that serves it, or CARRIED. Its control: a paper with an item planted is listed with it."

THE READING, each rule printed in the bank so that a reader can test it:
  (i)   THE FILES: OPEN_TRAILS.md and ERRATA.md at the papers' HEAD (git show HEAD:<file>; the place from tools/b784_worklist.py PP, never
        printed), HEAD's commit printed.
  (ii)  A LINE NAMES A PAPER AT ITS NEXT EDITION in one of three forms, each read on the line alone:
        OF    -- the paper's name stands in the span after "NEXT EDITION OF" or "NEXT EDITIONS OF" up to ", entered", ";" or the line's end;
        NAMES -- the paper's name stands within 200 characters before "at its next edition", "at their next editions", "at each paper's next
                 edition", "at each such paper's next edition" or "at each named paper's next edition";
        EACH  -- the line opens with "AN ITEM NAMING EACH PAPER AT ITS NEXT EDITION" and names the paper anywhere on it.
        A paper's names: its title and its file stem, case not read (NAMES below). A line holding a name and "next edition" in no form of
        the three is THE RESIDUE: printed by number for the seat's hand read and listed as no item.
  (iii) A CLOSING WORD: one of CLOSING below, case not read, as a whole word. A line naming the paper in a form of (ii) and carrying a closing
        word is listed apart by number with its words, and is not a waiting item.
  (iv)  THE KEY THAT SERVES IT: a key of part 2 (data/b784_keys.txt, its sha256 checked) in that paper's section whose header field names an
        id the item's line names in brackets, the item's line naming the ruling the key cites beside the id ((R393) for every key of part 2
        that names an id); "[L1] to [L4]" read as [L1], [L2], [L3], [L4]. No such key: CARRIED.
  (v)   Each item printed with its file, its line, its form, the version its file stem names where it names one, the ids it names in
        brackets, and the key or CARRIED. No line's text is printed or banked.
THE CONTROL (`control`, and first in `write`, which refuses where it is not AS WANTED): a planted paper with a planted OPEN_TRAILS text of
five lines -- one item in each form OF and NAMES, one line in form OF carrying a closing word, one line naming the paper with no next
edition, one EACH line -- and a planted key naming one item's id beside (R393): wanted three items listed (OF, NAMES, EACH), the one served by
the planted key and the others CARRIED, one line set apart on its closing word, and the line with no next edition not listed.

Usage: python -X utf8 -u tools/b784_waiting.py control
       python -X utf8 -u tools/b784_waiting.py write     -- data/b784_waiting.txt and data/b784_waiting.json, each once, refused where either stands"""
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
OUT_T, OUT_J = 'data/b784_waiting.txt', 'data/b784_waiting.json'
KEYS = 'data/b784_keys.txt'
KEYS_SHA = 'd6580cd661b5044184bf1131cab69d10f17abb61b8b89f6e5aa0191a1923ee4d'
# ### the nine papers in (7)'s order: (short name, title, its source in part 2, its names)
PAPERS = [
    ('criterion', 'Weil Positivity Is Equivalent to the Riemann Hypothesis', 'day1/ONE_PAGE_PROOF_v3_1.md',
     [r'Weil Positivity Is Equivalent', r'ONE_PAGE_PROOF', r'criterion paper', r'One[- ]Page Proof', r'\bOne Page\b']),
    ('epstein', 'The Epstein Control Object at Discriminant -23', 'phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_v1_1.md',
     [r'Epstein Control Object', r'EPSTEIN_CONTROL_OBJECT']),
    ('barriers', 'Invariance Barriers in Analytic Number Theory', 'phase1.5/method/INVARIANCE_BARRIERS_v2_2.md',
     [r'Invariance Barriers', r'INVARIANCE_BARRIERS']),
    ('balance', 'Balance and Positivity', 'phase1.5/spectral/BALANCE_AND_POSITIVITY_v1_0_1.md',
     [r'Balance and Positivity', r'BALANCE_AND_POSITIVITY']),
    ('which', 'Which Structure Confines the Zeros?', 'day1/Which_Structure_Confines_v3_1_0.md',
     [r'Which Structure Confines', r'Which_Structure_Confines']),
    ('simplicity', 'Simplicity of Riemann Zeros', 'phase1.5/simplicity/SIMPLICITY_OF_RIEMANN_ZEROS_v2_0_1.md',
     [r'Simplicity of Riemann Zeros', r'SIMPLICITY_OF_RIEMANN_ZEROS']),
    ('residue', 'The Residue of the Riemann Hypothesis', 'phase1.5/proofs/THE_RESIDUE_OF_RH_v2_4.md',
     [r'Residue of the Riemann Hypothesis', r'THE_RESIDUE_OF_RH', r'Residue of RH']),
    ('third', 'The Third Identity Element of Arithmetic', 'day1/Third_Identity_Element_v4_0.md',
     [r'Third Identity Element', r'Third_Identity_Element']),
    ('paths', 'Paths to the Critical Line', 'phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_4.md',
     [r'Paths to the Critical Line', r'PATHS_TO_THE_CRITICAL_LINE']),
]
CLOSING = ('CLOSED', 'SERVED', 'DISCHARGED', 'RETIRED', 'STRUCK', 'WITHDRAWN', 'SUPERSEDED', 'ABSORBED', 'RESOLVED')
CLOSE_RE = re.compile(r'(?i)\b(' + '|'.join(CLOSING) + r')\b')
NEXT_RE = re.compile(r'(?i)next editions?')
OF_RE = re.compile(r'(?i)NEXT EDITIONS? OF (.*?)(, entered|;|$)')
NAMES_TAIL = r'.{0,200}?at (its next edition|their next editions?|each paper.s next edition|each such paper.s next edition|each named paper.s next edition)'
EACH_HEAD = 'AN ITEM NAMING EACH PAPER AT ITS NEXT EDITION'
ID_RE = re.compile(r'\[([A-Z]{1,3}\d{1,3}[a-z]?)\]')
RANGE_RE = re.compile(r'\[([A-Z]{1,3})(\d{1,3})\] to \[\1(\d{1,3})\]')
RULING_RE = re.compile(r'\(R\d{3}\)')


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


def key_ids(text):
    """each key of part 2 by paper section: {source: [(key id, the ids its header names, the rulings its header names)]}"""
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
            ids = set(ID_RE.findall(hdr))
            for p_, a, b in RANGE_RE.findall(hdr):
                ids |= {'%s%d' % (p_, n) for n in range(int(a), int(b) + 1)}
            out[cur].append((f[0], sorted(ids), sorted(set(RULING_RE.findall(hdr))) or (['(R393)'] if ids else [])))
    return out


def scan(files, papers, keys):
    """files: [(name, lines)]. Returns {paper: dict(items, closed, residue)}."""
    res = {}
    for k, title, src, pats in papers:
        items, closed, residue = [], [], []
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
                ids = sorted(set(ID_RE.findall(l)))
                rul = set(RULING_RE.findall(l))
                serve = [kid for kid, kids, krul in keys.get(src, []) if set(kids) & set(ids) and set(krul) & rul]
                items.append(dict(file=fname, line=i, form=fm, version=stem_version(l, src), ids=ids, key=serve[0] if serve else 'CARRIED',
                                  keys=serve))
        res[k] = dict(title=title, source=src, items=items, closed=closed, residue=residue)
    return res


def control():
    P = compiled([('planted', 'The Planted Paper', 'planted/PLANTED_PAPER_v1_0.md', [r'Planted Paper', r'PLANTED_PAPER'])])
    T = ['A FACT ITEM FOR THE NEXT EDITION OF planted/PLANTED_PAPER_v1_0.md, entered at b784 under `(R393)`(8a): the item [Q91].',
         'AN ITEM NAMING A PAPER AT ITS NEXT EDITION, entered at b784: the item [Q92]. It names The Planted Paper at its next edition.',
         'A FACT ITEM FOR THE NEXT EDITION OF planted/PLANTED_PAPER_v1_0.md, entered at b784: the item [Q93], CLOSED at b784.',
         'A LINE NAMING The Planted Paper and no edition of it, the item [Q94].',
         AN_EACH_LINE]
    keys = {'planted/PLANTED_PAPER_v1_0.md': [('Q-K1', ['Q91'], ['(R393)'])]}
    r = scan([('OPEN_TRAILS.md', T)], P, keys)['planted']
    got = ([(x['line'], x['form'], x['key']) for x in r['items']], [(x['line'], x['closing']) for x in r['closed']], [x['line'] for x in r['residue']])
    want = ([(1, 'OF', 'Q-K1'), (2, 'NAMES', 'CARRIED'), (5, 'EACH', 'CARRIED')], [(3, ['CLOSED'])], [])
    return got == want, got, want


AN_EACH_LINE = EACH_HEAD + ', entered at b784 with the editions planted/PLANTED_PAPER_v1_0.md and another: the item [Q95].'


def head_of(pp):
    return subprocess.run(['git', '-C', pp, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()


def main(argv):
    if argv[1:] not in (['control'], ['write']):
        sys.exit('### usage: python -X utf8 -u tools/b784_waiting.py control|write')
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
    keys = key_ids(raw.decode('utf-8'))
    import b784_worklist as K
    pp = K.PP
    head = head_of(pp)
    files = []
    for f in ('OPEN_TRAILS.md', 'ERRATA.md'):
        b = subprocess.run(['git', '-C', pp, 'show', 'HEAD:' + f], capture_output=True).stdout
        files.append((f, b.decode('utf-8', 'replace').split('\n')))
    res = scan(files, compiled(PAPERS), keys)
    nkeys = sum(len(v) for v in keys.values())
    T = ['b784 -- STEP ZERO, (R394)(3)(d): EACH PAPER`S WAITING ITEMS, BEFORE ANY EDITION IS WRITTEN', '',
         '### written by tools/b784_waiting.py, committed before its run; OPEN_TRAILS.md (%d lines) and ERRATA.md (%d lines) read at the papers` HEAD %s;' % (
             len(files[0][1]), len(files[1][1]), head[:8]),
         '### part 2 read at its sha256 %s (%d keys in %d sections, %d naming an id). No line`s text printed: each line by its number.' % (
             KEYS_SHA[:16], nkeys, len(keys), sum(1 for v in keys.values() for x in v if x[1])),
         '### THE READING (the tool`s head (ii) to (iv)): a line names a paper at its next edition in form OF (the name in the span after "NEXT EDITION(S) OF"',
         '### up to ", entered", ";" or the end), NAMES (the name within 200 characters before "at its/their/each paper`s/each such paper`s/each named',
         '### paper`s next edition") or EACH (the line opening "%s", the name anywhere); a closing word is one of %s, as a whole word,' % (EACH_HEAD, ', '.join(CLOSING)),
         '### case not read; a key serves an item where its header names an id the item names in brackets and the item names the ruling the key cites.',
         '### A line holding a name and "next edition" in no form is THE RESIDUE, printed by number for the seat`s hand read and listed as no item.',
         '', cl, '']
    tot_s = tot_c = 0
    for k, title, src, _p in PAPERS:
        r = res[k]
        s = [x for x in r['items'] if x['key'] != 'CARRIED']
        c = [x for x in r['items'] if x['key'] == 'CARRIED']
        tot_s += len(s)
        tot_c += len(c)
        T.append('## %s (%s): ITEMS %d -- SERVED %d, CARRIED %d ; SET APART ON A CLOSING WORD %d ; THE RESIDUE %d' % (
            title, src, len(r['items']), len(s), len(c), len(r['closed']), len(r['residue'])))
        for x in r['items']:
            T.append('  %s :%d | %s | version named %s | ids %s | %s' % (x['file'], x['line'], x['form'], x['version'] or '-', ' '.join(x['ids']) or '-',
                                                                       ('SERVED BY KEY %s' % ', '.join(x['keys'])) if x['keys'] else 'CARRIED'))
        for x in r['closed']:
            T.append('  set apart: %s :%d | %s | closing word %s' % (x['file'], x['line'], x['form'], ', '.join(x['closing'])))
        if r['residue']:
            T.append('  the residue: %s' % ', '.join('%s :%d' % (x['file'][:1], x['line']) for x in r['residue']))
        T.append('')
    T.append('### ### **THE WAITING ITEMS: NINE PAPERS ; ITEMS %d -- SERVED %d, CARRIED %d ; SET APART %d ; RESIDUE %d ; THE CONTROL %s ; THE PAPERS AT %s**' % (
        tot_s + tot_c, tot_s, tot_c, sum(len(res[k]['closed']) for k, *_ in PAPERS), sum(len(res[k]['residue']) for k, *_ in PAPERS),
        'AS WANTED' if ok else 'NOT AS WANTED', head[:8]))
    text = '\n'.join(T) + '\n'
    J = dict(papers_head=head, keys_sha256=KEYS_SHA, control=dict(ok=ok, got=got, want=want), closing=list(CLOSING),
             papers={k: res[k] for k, *_ in PAPERS}, served=tot_s, carried=tot_c)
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
