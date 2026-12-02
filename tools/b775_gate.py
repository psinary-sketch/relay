# -*- coding: utf-8 -*-
"""tools/b775_gate.py -- b775, (R385)(5) and part 2's (S)(3): THE GATE OF THE GATED REPOSITORY, LINES (a) TO (c), PRINTED FOR EACH EDITION
AND BANKED BESIDE ITS ENTRY. Written by the Write tool and committed before any run of it (N2).

  python -X utf8 -I -u tools/b775_gate.py controls                                  the planted controls, each naming what it plants
  python -X utf8 -I -u tools/b775_gate.py check <key> (--file <path> | --pp) [--bank]   the three lines printed; --bank writes data/b775_gate_<key>.txt

  --file reads an edition at a path never printed (a dry edition in scratch); --pp reads the written edition at the papers' tree by the
  new file data/b775_editions.json names, that relative path alone printed.

(a) STANDARD, by the scan and for the read of the head and the back matter: the back matter's headings in the order of canon XXIV
    (Correspondence, the errata for readers of the deposited edition, Glossary, References), an appendix before the Correspondence and a
    Placement after it, the contribution statement the last line; each table whose header names a Declaration in the seven fixed columns;
    the banned stems (gap, blind) outside the references, the Clay mass gap apart; the title and each heading with a numeral or a number
    word, and the head, printed for the read.
(b) STATEMENTS, by the map of Lean's own readers (tools/b775_safe_leanmap.py read_row): each row's declarations at its tag, a row whose
    declaration is absent refused; each tag a tag (a commit without one printed so) and on its kernel's main; the statement printed whole
    beside the row's claim, grade and status; the tag's build record and axiom print named from data/b775_reach.json.
(c) SOURCES, for the read: each reference entry, the lines of the edition that say where its source was read (read at, not read, cited
    through, abstract), the entry by the programme's own author apart; an entry whose only read is at an abstract printed as not passing.
(d) to (f) are named as owed: the frame paragraph, the sweep of tools/b775_sweep.py, the author's word.
No identifier stands in the bank: the needles of the act's committed scan are read before it is written, and any one refuses the write.
"""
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
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b775_safe_leanmap as LM   # noqa: E402
import b775_safe_papermap as PM  # noqa: E402

NL = '\n'
ROOT = 'D:/'
REACH, EJSON = 'data/b775_reach.json', 'data/b775_editions.json'
STEM_RX = re.compile(r'\b(gap|blind)\w*', re.I)
STEM_EXEMPT = re.compile(r'\bmass gap', re.I)
NUM_RX = re.compile(r'\b(\d+|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|first|second|third|fourth|fifth|sixth|'
                    r'seventh|eighth|ninth|tenth|single|double|triple)\b', re.I)
BACK = (('CORRESPONDENCE', re.compile(r'^(?:the\s+|lean\s+)?correspondence\b', re.I)),
        ('ERRATA', re.compile(r'^(?:for readers of\b|errata\b)', re.I)),
        ('GLOSSARY', re.compile(r'^(?:glossary|symbols)\b', re.I)),
        ('REFERENCES', re.compile(r'^(?:references|bibliography)\b', re.I)))
CANON_WORDS = dict(CORRESPONDENCE='correspondence', ERRATA='for readers of the deposited edition', GLOSSARY='glossary', REFERENCES='references')
BACKMATTER_RX = re.compile(r'^back matter\b', re.I)
CONTRIB_RX = re.compile(r'Computational workflow assisted by', re.I)
READ_RX = re.compile(r'read at|not read|cited through|read by|read for|\babstract\b|own fetch|read on \d|read in full', re.I)
SURNAME_RX = re.compile(r"^(?:[A-Z]\.(?:\s*-?\s*[A-Z]\.)*\s*)*((?:(?:von|van|der|den|de|la|le|du|di|da)\s+)*"
                        r"[A-Z][^\s,.;:()]*[a-z\u00e0-\u00ff][^\s,.;:()]*)")
RULE_RX = re.compile(r'^\s*(?:-{3,}|\*{3,}|_{3,})\s*$')
YEAR_RX = re.compile(r'\b(1[5-9]\d\d|20\d\d)\b')
PART_RX = re.compile(r'introduction|theorem|lemma|proposition|corollary|\u00a7|section|pages?\b|chapter|equation|read at content|'
                     r'read at (?:its|the) text|read in full', re.I)


def last_name(sur):
    """the last word of a surname with its particles, a hyphened name's last part: the needle for the text and the bibliography."""
    return re.split(r'[\s\-]+', sur)[-1] if sur else None


def rel(p):
    return os.path.join(RELAY, *p.split('/'))


def jload(p):
    return json.load(io.open(rel(p), encoding='utf-8'))


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def htext(l):
    return re.sub(r'^(?:[0-9IVX]+|[A-Z])\.\s+', '', l.lstrip('#').strip())


def headings(L):
    return [(i, PM.level(l), htext(l)) for i, l in enumerate(L, 1) if PM.HEAD_RX.match(l)]


def ref_lines(L):
    """the line numbers inside a section of references, its deeper headings within it, a horizontal rule ending it."""
    out, at = set(), 0
    for i, l in enumerate(L, 1):
        if at and RULE_RX.match(l):
            at = 0
            continue
        if PM.HEAD_RX.match(l):
            if PM.REF_RX.match(l):
                at = PM.level(l)
            elif at and PM.level(l) <= at:
                at = 0
            continue
        if at:
            out.add(i)
    return out


# ================================================================================ (a) STANDARD
def line_a(text):
    L = text.split(NL)
    H = headings(L)
    first, words = {}, {}
    for i, lv, h in H:
        for name, rx in BACK:
            if rx.match(h) and name not in first:
                first[name], words[name] = i, h
    present = [(n, first[n]) for n, _rx in BACK if n in first]
    absent = [n for n, _rx in BACK if n not in first]
    order = all(present[k][1] < present[k + 1][1] for k in range(len(present) - 1))
    other_words = [(first[n], words[n]) for n, _p in present if words[n].strip().lower() != CANON_WORDS[n]]
    corr = first.get('CORRESPONDENCE')
    bstart = min([i for i, lv, h in H if BACKMATTER_RX.match(h)] + ([corr] if corr else []) or [0])
    apps = [i for i, lv, h in H if h.lower().startswith('appendix')]
    places = [i for i, lv, h in H if h.lower().startswith('placement')]
    app_ok = corr is None or all(i < corr for i in apps)
    place_ok = corr is None or all(i > corr for i in places)
    nb = [i for i, l in enumerate(L, 1) if l.strip()]
    contrib = [i for i, l in enumerate(L, 1) if CONTRIB_RX.search(l)]
    contrib_v = 'ABSENT' if not contrib else ('LAST' if contrib[-1] == nb[-1] else 'NOT LAST (at :%d, the last line :%d)' % (contrib[-1], nb[-1]))
    good = len(LM.tables(text))
    bad = []
    for i in range(len(L) - 1):
        if L[i].lstrip().startswith('|') and re.match(r'^\s*\|?\s*:?-{3,}', L[i + 1]):
            c = LM.cells(L[i])
            if any(x.strip().lower() == 'declaration' for x in c) and c != LM.HEADER:
                bad.append((i + 1, len(c)))
    refs = ref_lines(L)
    stems = []
    for i, l in enumerate(L, 1):
        if i in refs:
            continue
        for m in STEM_RX.finditer(l):
            if STEM_EXEMPT.search(l[max(0, m.start() - 5):m.end()]):
                continue
            stems.append((i, m.group(0), l[max(0, m.start() - 50):m.end() + 50]))
    title = PM.title_of(text) or ''
    nums = [(i, h) for i, lv, h in H if NUM_RX.search(h)]
    head_end = next((i for i, lv, h in H if lv >= 2), len(L))
    head = [(i, L[i - 1]) for i in range(1, min(head_end, 40)) if L[i - 1].strip()]
    ok = order and not absent and app_ok and place_ok and contrib_v == 'LAST' and not bad and not stems and good > 0
    return dict(present=present, absent=absent, other_words=other_words, order=order, apps=apps, app_ok=app_ok, places=places,
                place_ok=place_ok, contrib=contrib_v, tables=good, bad_tables=bad, stems=stems, title=title, nums=nums, head=head,
                back=[(i, h) for i, lv, h in H if bstart and i >= bstart], holds=ok)


# ================================================================================ (b) STATEMENTS
class Kern(LM.Kernels):
    def on_main(self, k, ref):
        c = self.commit(k, ref)
        if c is None:
            return None
        for m in ('main', 'master'):
            if self._git(k, 'rev-parse', '--verify', '-q', m) is not None:
                r = subprocess.run(['git', '-C', os.path.join(self.root, k), 'merge-base', '--is-ancestor', c, m], capture_output=True)
                return r.returncode == 0
        return None


def print_record(facts, k):
    f = facts.get(k)
    if not f:
        return 'NO PRINT RECORD FOR THIS KERNEL IN data/b775_reach.json'
    if f.get('run'):
        return 'the build and axiom print at %s (%s), run %s, its print banked at sha256 %s' % (f['tag'], f['commit'], f['run'], f['sha256'][:16])
    if f.get('bank'):
        return 'the axiom print at %s, relay %s %s, tied to %s (%s) by %s' % (f.get('printed_at'), f['bank'], f.get('lines'), f['tag'], f['commit'], f.get('tie'))
    return 'NO PRINT RECORD AT THE TAG'


def line_b(key, text, K, reach):
    facts = reach.get('facts', {})
    names = [x for x in reach.get('names', []) if x['key'] == key]
    rows_out, n_rows, refused, notmain, notag = [], 0, 0, 0, 0
    for _h, trs, prefix in LM.tables(text):
        for ln, c in trs:
            n_rows += 1
            placed, why, notes = LM.read_row(K, c, prefix)
            r = dict(line=ln, label=c[0], claim=c[1], grade=c[5], status=c[6], why=why, notes=notes, placed=[])
            if why:
                refused += 1
            for p in placed:
                tag = not re.match(r'^[0-9a-f]{7,40}$', p['ref'])
                om = K.on_main(p['kernel'], p['ref'])
                notmain += om is False
                notag += not tag
                rc = [x for x in names if x['line'] == ln and (x.get('written') == p['name'] or x.get('full') == p['full'])]
                r['placed'].append(dict(p, tag=tag, on_main=om, statement=LM.statement(K.lines(p['kernel'], p['ref'], p['path']) or [], p['line']),
                                        record=print_record(facts, p['kernel']),
                                        reach=('%s %s' % (rc[0]['outcome'], ', '.join(rc[0].get('profile') or [])) if rc else 'NOT IN THE REACH BANK')))
            rows_out.append(r)
    return dict(rows=rows_out, n=n_rows, refused=refused, notmain=notmain, notag=notag, holds=refused == 0 and notmain == 0 and n_rows > 0)


# ================================================================================ (c) SOURCES
def sentences_with(L, word, year, skip):
    """the sentences outside the references naming the word whole and saying how a source was read; a sentence naming a year and not
    the entry's year is another work's."""
    rx = re.compile(r'(?<!\w)' + re.escape(word) + r'(?!\w)')
    out = []
    for i, l in enumerate(L, 1):
        if i in skip or not rx.search(l):
            continue
        for s in re.split(r'(?<=[.;])\s+|\s\|\s', l):
            ys = YEAR_RX.findall(s)
            if rx.search(s) and READ_RX.search(s) and (not year or not ys or year in ys):
                out.append((i, s.strip()))
    return out


def bib_standing(bib, sur, year):
    """the rows of the programme's BIBLIOGRAPHY.md naming the surname and the year, and the standing they give: (kind, rows)."""
    if not bib or not sur or not year:
        return None, []
    rows = [l for l in bib.split(NL) if l.lstrip().startswith('|') and sur in l and year in l]
    w = ' '.join(rows)
    if not rows:
        return None, []
    if re.search(r'\babstract\b', w, re.I) and not re.search(r'read.at.content', w, re.I):
        k = 'READ AT AN ABSTRACT, BY THE BIBLIOGRAPHY: DOES NOT PASS'
    elif re.search(r'NOT READ AT CONTENT|not read', w, re.I):
        k = 'NOT READ AT CONTENT, BY THE BIBLIOGRAPHY'
    elif re.search(r'TRANSLATION.AT.CONTENT', w, re.I):
        k = 'READ AT CONTENT IN A TRANSLATION, BY THE BIBLIOGRAPHY'
    elif re.search(r'read.at.content', w, re.I):
        k = 'READ AT CONTENT, BY THE BIBLIOGRAPHY'
    elif re.search(r'STANDARD-AT-TEXT', w):
        k = 'STANDARD AT TEXT, BY THE BIBLIOGRAPHY'
    else:
        k = 'IN THE BIBLIOGRAPHY, ITS STANDING OTHERWISE'
    return k, rows[:2]


def line_c(text, bib=None):
    L = text.split(NL)
    refs = ref_lines(L)
    entries = []
    for i in sorted(refs):
        l = L[i - 1]
        if not PM.is_entry(l):
            continue
        e = l.strip()[2:].strip() if l.strip().startswith(('- ', '+ ')) else l.strip()
        if '\u2039AUTHOR\u203a' in e:
            entries.append(dict(line=i, entry=e, kind='THE PROGRAMME`S OWN', lines=[]))
            continue
        m = SURNAME_RX.match(e)
        sur = m.group(1) if m else None
        ym = YEAR_RX.search(e)
        year = ym.group(1) if ym else None
        lines = ([(i, s) for s in re.split(r'(?<=[.;])\s+', e) if READ_RX.search(s)] +
                 (sentences_with(L, last_name(sur), year, refs) if sur else []))
        words = ' '.join(s for _i, s in lines)
        if not sur:
            kind = 'TITLES IN ITALICS, NO AUTHOR NAMED' if e.startswith('*') else 'NO AUTHOR READ IN THE ENTRY'
        elif re.search(r'\babstract\b', words, re.I) and not PART_RX.search(words):
            kind = 'READ AT AN ABSTRACT: DOES NOT PASS'
        elif re.search(r'\babstract\b', words, re.I):
            kind = 'READ AT AN ABSTRACT AND A PART NAMED BESIDE IT: FOR THE READ'
        elif re.search(r'cited through|through [A-Z]', words):
            kind = 'CITED THROUGH A PAPER READ'
        elif re.search(r'not read', words, re.I):
            kind = 'NOT READ'
        elif lines:
            kind = 'A LINE SAYS WHERE IT WAS READ'
        else:
            kind = 'NO LINE SAYS WHERE IT WAS READ'
        bk, brows = (None, [])
        if kind == 'NO LINE SAYS WHERE IT WAS READ' and bib is not None:
            bk, brows = bib_standing(bib, last_name(sur), year)
            kind = bk or 'NO LINE SAYS WHERE IT WAS READ, IN THE PAPER OR THE BIBLIOGRAPHY'
        entries.append(dict(line=i, entry=e, surname=sur, kind=kind, lines=lines[:4], bib=brows))
    kinds = {}
    for e in entries:
        kinds[e['kind']] = kinds.get(e['kind'], 0) + 1
    return dict(entries=entries, kinds=kinds)


# ================================================================================ THE REPORT AND THE BANK
def report(key, label, a, b, c, sweep=None):
    W = ['b775 -- (S)(3) THE GATE, LINES (a) TO (c), FOR TEXT %s (%s) at %s, by tools/b775_gate.py' % (key, label, utc()), '']
    W += ['## (a) STANDARD', '  the title: %s' % a['title'], '  the head, for the read:']
    W += ['    :%d %s' % (i, l[:220]) for i, l in a['head']]
    W += ['  the back matter`s headings: %s' % ' ; '.join(':%d %s' % x for x in a['back']),
          '  canon XXIV`s order: %s ; present %s ; absent %s' % ('HOLDS' if a['order'] else 'DOES NOT HOLD',
                                                               ', '.join('%s :%d' % x for x in a['present']) or 'none', ', '.join(a['absent']) or 'none'),
          '  the back matter`s sections in other words than the canon`s, for the read: %s' % (' ; '.join(':%d %s' % x for x in a['other_words']) or 'none'),
          '  appendices %s (%s) ; Placement %s (%s) ; the contribution statement %s' % (
              a['apps'] or 'none', 'before the Correspondence' if a['app_ok'] else 'NOT BEFORE IT', a['places'] or 'none',
              'in the back matter' if a['place_ok'] else 'NOT IN THE BACK MATTER', a['contrib']),
          '  tables in the seven fixed columns %d ; tables naming a Declaration in another form %d %s' % (
              a['tables'], len(a['bad_tables']), ['%d cells at :%d' % (n, i) for i, n in a['bad_tables']]),
          '  banned stems outside the references %d' % len(a['stems'])]
    W += ['    :%d %s | ...%s...' % (i, w, ctx) for i, w, ctx in a['stems']]
    W += ['  headings with a numeral or a number word, for the read: %d' % len(a['nums'])]
    W += ['    :%d %s' % x for x in a['nums']]
    W += ['', '## (b) STATEMENTS']
    for r in b['rows']:
        W.append('  :%d %s | claim: %s | grade: %s | status: %s' % (r['line'], r['label'], r['claim'], r['grade'], r['status']))
        for w in r['why']:
            W.append('    REFUSED: %s' % w)
        for n in r['notes']:
            W.append('    NOTE: %s' % n)
        for p in r['placed']:
            W.append('    %s `%s` at %s %s (%s), %s, %s ; %s :%d ; the reach: %s' % (
                p['role'], p['full'], p['kernel'], p['ref'], (p['commit'] or '')[:8], 'A TAG' if p['tag'] else 'A COMMIT WITH NO TAG',
                {True: 'ON MAIN', False: 'NOT ON MAIN', None: 'MAIN NOT READ'}[p['on_main']], p['path'], p['line'], p['reach']))
            W.append('      the record: %s' % p['record'])
            W += ['      | %s' % s for s in p['statement']]
    W += ['', '## (c) SOURCES, for the read']
    for e in c['entries']:
        W.append('  :%d %s | %s' % (e['line'], e['kind'], e['entry'][:240]))
        W += ['      :%d %s' % (i, s[:260]) for i, s in e['lines']]
        W += ['      BIBLIOGRAPHY.md: %s' % r.strip()[:300] for r in e.get('bib') or []]
    vb = 'ROWS %d, REFUSED %d, NOT ON MAIN %d, A COMMIT WITH NO TAG %d' % (b['n'], b['refused'], b['notmain'], b['notag'])
    vc = ', '.join('%s %d' % kv for kv in sorted(c['kinds'].items())) or 'NO ENTRY'
    W += ['', '## (d) THE FRAME: owed, one paragraph banked with the entry and not printed in the paper',
          '## (e) MUTUAL LIGHT: %s' % (sweep or 'owed, the sweep of tools/b775_sweep.py read by the navigator'),
          '## (f) THE AUTHOR`S WORD: owed, after (a) to (e) are printed', '',
          '### ### **THE GATE FOR TEXT %s: (a) %s -- ORDER %s, ABSENT %s, IN OTHER WORDS %d, SEVEN COLUMNS %d, OTHER FORMS %d, STEMS %d, '
          'CONTRIBUTION %s ; (b) %s -- %s ; (c) FOR THE READ -- %s ; (d) TO (f) OWED.**' % (
              key, 'HOLDS BY THE SCAN' if a['holds'] else 'DOES NOT HOLD BY THE SCAN', 'HOLDS' if a['order'] else 'DOES NOT HOLD',
              ', '.join(a['absent']) or 'NONE', len(a['other_words']), a['tables'], len(a['bad_tables']), len(a['stems']), a['contrib'].split(' (')[0], 'HOLDS' if b['holds'] else 'DOES NOT HOLD', vb, vc)]
    return NL.join(W) + NL


def needles_in(s, ids):
    low = s.lower()
    return [k for k, v in ids.items() if v and v.lower() in low]


def live_ids():
    import b775_address_scan as AS
    return dict(name=AS.author_name(), orcid=AS.author_orcid(), address=AS.previous_address(), previous=AS.previous_username())


def pp_bibliography():
    import b775_worklist as W
    r = subprocess.run(['git', '-C', W.PP, 'show', 'HEAD:BIBLIOGRAPHY.md'], capture_output=True)
    return r.stdout.decode('utf-8', 'replace').replace('\r', '') if r.returncode == 0 else None


def check(key, path, shown, bank):
    text = io.open(path, encoding='utf-8').read()
    K = Kern(ROOT)
    reach = jload(REACH)
    bib = pp_bibliography()
    if bib is None:
        print('### THE PROGRAMME`S BIBLIOGRAPHY NOT READ AT THE PAPERS` HEAD: (c) READS THE PAPER ALONE')
    out = report(key, shown, line_a(text), line_b(key, text, K, reach), line_c(text, bib))
    hit = needles_in(out, live_ids())
    if hit:
        print('### THE GATE`S REPORT CARRIES AN IDENTIFIER (%d kind(s)): NOTHING PRINTED AND NOTHING BANKED' % len(hit))
        return 1
    print(out, end='')
    if bank:
        p = rel('data/b775_gate_%s.txt' % key)
        with open(p + '.tmp', 'wb') as f:
            f.write(out.encode('utf-8'))
        os.replace(p + '.tmp', p)
        print('written data/b775_gate_%s.txt' % key)
    return 0


# ================================================================================ THE PLANTED CONTROLS
def controls():
    cases = []

    def case(w, f):
        try:
            v = bool(f())
        except Exception as e:      # noqa: BLE001 -- a control that raises reads NOT AS WANTED with its reason
            v, w = False, w + ' [raised %s]' % type(e).__name__
        cases.append((w, v))
    head = '| Label | Claim | Declaration | Kernel and tag | File and line | Grade | Status |\n|---|---|---|---|---|---|---|\n'
    good = '| C1 | the class | `B321.classK` | SIDE-explicit-formula v0.47 | `SIDEExplicitFormula/H2Sign.lean` :24 | definition | definition |\n'
    absent = '| C9 | planted | `B321.noSuchDeclarationPlanted` | SIDE-explicit-formula v0.47 | `SIDEExplicitFormula/H2Sign.lean` :24 | DERIVES | derived |\n'
    contrib = '*Computational workflow assisted by various LLM instances. Mathematical content, strategies of argument, and editorial decisions are the author\'s.*\n'
    paper = ('# A Paper\n\nThe head line.\n\n## 1. The Result\n\nBody text. As Third (1990) states, cited through Lee, who states it.\n\n'
             '## Appendix A. A Table\n\nx\n\n## Correspondence\n\n' + head + good +
             '\n## For readers of the deposited edition\n\nnone.\n\n## Glossary\n\nterm.\n\n## References\n\n- E. Bombieri, J. C. Lagarias. Complements. *J. Number Theory* 77 (1999). Read at content.\n'
             '- H. Davenport, H. Heilbronn. On the zeros. *J. London Math. Soc.* 11 (1936).\n'
             '- A. Other. A gap in a title. 2000. Read at its abstract.\n- \u2039AUTHOR\u203a. A companion paper. 2026.\n'
             '- B. Third. A work. 1990.\n\n' + contrib)
    a = line_a(paper)
    case('a paper in canon XXIV`s order holds (a) by the scan', lambda: a['holds'] and a['order'] and a['contrib'] == 'LAST' and a['tables'] == 1)
    bm = (paper.replace('## Correspondence', '## Back matter\n\n### Lean correspondence').replace('## For readers of the deposited edition',
          '### Errata').replace('## Glossary', '### Symbols').replace('## References', '### References'))
    abm = line_a(bm)
    case('(a) the back matter under its own heading, three sections in other words: each present, in order, the three listed, (a) holds',
         lambda: abm['absent'] == [] and abm['order'] and len(abm['other_words']) == 3 and abm['holds'] and abm['back'][0][1] == 'Back matter')
    noerr = line_a(paper.replace('## For readers of the deposited edition\n\nnone.\n\n', ''))
    case('(a) the errata planted absent: named absent, (a) does not hold though the order holds',
         lambda: noerr['absent'] == ['ERRATA'] and noerr['order'] and not noerr['holds'])
    swapped = paper.replace('## Glossary\n\nterm.\n\n', '').replace('## Correspondence', '## Glossary\n\nterm.\n\n## Correspondence')
    case('the Glossary planted before the Correspondence: the order does not hold', lambda: not line_a(swapped)['order'])
    case('the contribution statement planted before the references: NOT LAST', lambda: line_a(paper.replace(contrib, '') + '\n' + contrib + 'tail\n')['contrib'].startswith('NOT LAST'))
    case('an appendix planted after the Correspondence refused', lambda: not line_a(paper.replace('## Glossary', '## Appendix B. Late\n\ny\n\n## Glossary'))['app_ok'])
    case('a banned stem in the body counted; in the references and the Clay mass gap not',
         lambda: [w for _i, w, _c in line_a(paper.replace('Body text.', 'Body text with a gap. The mass gap.'))['stems']] == ['gap'])
    case('a table naming a Declaration in six columns counted in another form',
         lambda: line_a(paper.replace(head, '| Label | Claim | Declaration | Kernel | File | Grade |\n|---|---|---|---|---|---|\n'))['bad_tables'] != [])
    case('a heading with a number word listed for the read', lambda: [h for _i, h in line_a(paper.replace('## 1. The Result', '## Five Tests'))['nums']] == ['Five Tests'])
    K = Kern(ROOT)
    reach = dict(facts=dict(jload(REACH)['facts']), names=[])
    b = line_b('PX', paper, K, reach)
    case('(b) a true row: placed at its tag, a tag, on main, its statement whole from its declaration line, its record named',
         lambda: b['refused'] == 0 and b['n'] == 1 and b['rows'][0]['placed'][0]['tag'] and b['rows'][0]['placed'][0]['on_main'] is True
         and 'classK' in b['rows'][0]['placed'][0]['statement'][0] and 'run 46696087455' in b['rows'][0]['placed'][0]['record'])
    b2 = line_b('PX', paper.replace(good, absent), K, reach)
    case('(b) a planted row naming an absent declaration refused, and (b) does not hold', lambda: b2['refused'] == 1 and not b2['holds'] and
         'absent at the tag' in ' '.join(b2['rows'][0]['why']))
    c = line_c(paper)
    kinds = [e['kind'] for e in c['entries']]
    case('(c) the five entries read: a read line, none, an abstract, the programme`s own, cited through',
         lambda: kinds == ['A LINE SAYS WHERE IT WAS READ', 'NO LINE SAYS WHERE IT WAS READ', 'READ AT AN ABSTRACT: DOES NOT PASS',
                           'THE PROGRAMME`S OWN', 'CITED THROUGH A PAPER READ'])
    case('(c) the surname read past the initials', lambda: [e.get('surname') for e in c['entries']][:2] == ['Bombieri', 'Davenport'])
    bib = ('| `DavenportHeilbronn1936` | the classical theorems | `STANDARD-AT-TEXT` |\n'
           '| `Third1990` | B. Third, A work (1990) | NOT READ AT CONTENT HERE |\n')
    cb = line_c(paper, bib)
    case('(c) an entry the paper leaves silent takes the bibliography`s standing, with its row',
         lambda: cb['entries'][1]['kind'] == 'STANDARD AT TEXT, BY THE BIBLIOGRAPHY' and len(cb['entries'][1]['bib']) == 1)
    case('(c) the paper`s own line governs over the bibliography`s', lambda: cb['entries'][4]['kind'] == 'CITED THROUGH A PAPER READ')
    case('(c) a bibliography row read at content in a translation printed as that',
         lambda: bib_standing('| `Weil1952` | A. Weil (1952) | `TRANSLATION-AT-CONTENT`, transcribed |', 'Weil', '1952')[0] ==
         'READ AT CONTENT IN A TRANSLATION, BY THE BIBLIOGRAPHY')
    case('(c) the bibliography not read: a silent entry printed as silent in the paper alone',
         lambda: line_c(paper)['entries'][1]['kind'] == 'NO LINE SAYS WHERE IT WAS READ')
    case('(c) silent in both: printed as silent in both',
         lambda: line_c(paper.replace('H. Davenport, H. Heilbronn', 'H. Nobody'), bib)['entries'][1]['kind'].endswith('THE PAPER OR THE BIBLIOGRAPHY'))
    more = paper.replace('- B. Third. A work. 1990.\n',
                         '- B. Third. A work. 1990.\n- von Neumann, J. and Wigner, E. P. (1929). A title.\n'
                         '- C.-J. de la Vallée Poussin, *Recherches*, Ann. 20 (1896).\n- X.-J. Li. The positivity. 1997.\n'
                         '- T. D. Lee and C. N. Yang. Statistical theory. 1952.\n- *A Paper*; *Another Paper*: the papers of this repository.\n'
                         '\n---\n\nORCID: none\n').replace(
        'Body text. ', 'Body text. Conrey and Li 2000, read at its abstract. Lee and Yang 1952, read at its pages: the abstract and Theorem 3. ')
    cm = line_c(more)
    case('(c) a horizontal rule ends the references: the line after it no entry', lambda: len(cm['entries']) == 10)
    case('(c) a surname read with its particles', lambda: [e.get('surname') for e in cm['entries'][5:9]] == ['von Neumann', 'de la Vallée', 'Li', 'Lee'])
    case('(c) a sentence naming the surname at another year is another work`s (Li at 2000; Lee at 1990)',
         lambda: cm['entries'][7]['kind'] == 'NO LINE SAYS WHERE IT WAS READ' and len(cm['entries'][8]['lines']) == 1)
    case('(c) an abstract read with a part named beside it printed for the read, not as not passing',
         lambda: cm['entries'][8]['kind'] == 'READ AT AN ABSTRACT AND A PART NAMED BESIDE IT: FOR THE READ')
    case('(c) a list of titles with no author printed as that', lambda: cm['entries'][9]['kind'] == 'TITLES IN ITALICS, NO AUTHOR NAMED')
    ids = dict(name='Planted Author Name', orcid='0000-0002-1825-0097', address='planted.address@example.invalid', previous='Planted Previous Name')
    case('a report carrying a planted name refused by the needles', lambda: needles_in(report('PX', 'x', a, b, c) + 'by Planted Author Name', ids) == ['name'])
    case('the report on the synthetic paper carries none', lambda: needles_in(report('PX', 'x', a, b, c), ids) == [])
    ok = 0
    for i, (w, v) in enumerate(cases, 1):
        ok += v
        print('  (%d) %-110s %s' % (i, w, 'AS WANTED' if v else 'NOT AS WANTED'))
    print('### ### **THE GATE TOOL`S CONTROLS: %d OF %d AS WANTED.**' % (ok, len(cases)))
    return 0 if ok == len(cases) else 1


def main(argv):
    def opt(n):
        return argv[argv.index(n) + 1] if n in argv and argv.index(n) + 1 < len(argv) else None
    if argv[:1] == ['controls']:
        return controls()
    if argv[:1] == ['check'] and len(argv) >= 2:
        key = argv[1]
        if opt('--file'):
            return check(key, opt('--file'), 'a file in scratch', '--bank' in argv)
        if '--pp' in argv:
            import b775_worklist as K
            row = jload(EJSON)['rows'].get(key) or {}
            if row.get('verdict') != 'WRITTEN':
                sys.exit('### TEXT %s HAS NO WRITTEN EDITION IN %s' % (key, EJSON))
            return check(key, os.path.join(K.PP, *row['new_path'].split('/')), row['new_path'], '--bank' in argv)
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
