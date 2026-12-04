# -*- coding: utf-8 -*-
"""tools/b777_refcompare.py -- (R387)(7): EACH REFERENCE LINE OF THE ACT'S EDITIONS SET BESIDE THE SOURCE BANK.

  [<act>] dry     read and compare, print; nothing written
  [<act>] write   the same, then bank data/<act>_refcompare.txt (mode x)

The act is the one in this file's name (b777) or the first argument, so that the tool, kept under a name without an act's number,
serves the acts after ((R387)(7)). It writes to no paper and to no ledger; no git write; nothing fetched. Committed before its run.

WHAT IT READS: the editions of data/<act>_editions.json at the papers' HEAD (each at the bank's digest); each edition's References (the
last heading naming References, to the next heading of its level), each line opening "- " a reference line; part 3's block [MAP]
(data/<act>_texts.txt, at the size and digest the ferry's PATHS line gives); data/<act>_sources.json, the [SRC] rows ("R<n>");
data/<bNNN>_sources.json for a row "<bNNN>:SRC-<n>"; a relay bank line ("bank: <file> :<a>-:<b>"); BIBLIOGRAPHY.md at the papers' HEAD
for "BIBLIOGRAPHY <key>".

FOR EACH REFERENCE LINE, one row ((R387)(7)): its opening words; the map's entry for it (the entry whose words all stand in the line's head,
the authors, title and printing before what the line says of itself, each entry given one line, the most specific first); whether the
entry's row stands (an [SRC] row or a row of the named act's bank with its file's size and sha256 and its file read again; a bank line
range within its tracked file and named by the line; a BIBLIOGRAPHY key at a table row; "the library, no row" for a line naming a library
and stating no read); what the line says of itself (READ WHOLE, READ AT TEXT, READ AT CONTENT IN A BANK OF ITS SENTENCES, READ IN A
TRANSLATION, READ IN ANOTHER PRINTING, each perhaps IN PART; NOT READ, with the carrier it names; NO READ STATED); and AGREES or DIFFERS.

THE VERDICT, AS (7) GIVES ITS ITEMS: AGREES when (i) the map holds an entry for the line, (ii) the entry's row stands as above, (iii) the
line's kind is the map's (a row: the line says it was read, in any of the forms above; "none": the line says it was not read and names a
carrier; "the library": no read stated), and (iv) where the map names a carrier, or the line says it was not read, the carrier the map
names and the carrier the line names are the same reference lines. Otherwise DIFFERS, each reason printed. PRINTED BESIDE AND NOT IN THE
VERDICT: a carrier that a line read in part names for what was not read where the map names none, with the verdict that reading the
carrier both ways would give.

ALSO PRINTED ((R387)(7), part 3's [F1] and [F7]): a reference line the map does not hold; a map entry with no line; each work the body
names by author and year (or "<name>'s <work> of <year>") or by an arXiv number, with the reference line it has or NO REFERENCE LINE
(the body: the lines before the first heading of Back matter, Correspondence or References); and each reference line none of whose
body lines names all its authors, marked where it is the carrier of another line.
"""
import hashlib
import importlib
import json
import os
import re
import subprocess
import sys
import time

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import hostmask as HM  # noqa: E402

NL = '\n'
STOP = {'and', 'the', 'a', 'an', 'on', 'of', 'de', 'la'}
H = re.compile(r'^(#{1,6})\s')
BODY_END = re.compile(r'(?i)^#{1,3}\s+(?:back matter|lean correspondence|correspondence|references)\b')
WORD = re.compile(r"[^\W\d_][\w'’\-]*|\d{4}")
STMT = re.compile(r'(?<=\. )(Not read|Read)\b')
NAME = r"[A-ZÀ-Ý][^\W\d_A-Z]+(?:[-'’][A-ZÀ-Ý]?[^\W\d_A-Z]+)*"
YEAR = r'(1[5-9]\d\d|20[0-2]\d)'
# ### THE BODY'S MATCHERS. Version 1 (CITE_V1 and CITE_B): one or two names beside a year, a possessive with "of <year>". Version 2, read
# ### after version 1 missed "Hadamard and de la Vallee Poussin 1896" and "Connes, Consani and Moscovici" (scratch years777.py and
# ### namewin777.py, read by hand): lists of names with particles, each name resolved alone (CITE_A); works by a possessive (CITE_W); lists
# ### of two names or more with no year (CITE_L). Both versions' yields printed.
PARTICLES = {'de', 'la', 'van', 'der', 'von', 'le'}
NM = r"(?:(?:de la|de|van der|van|von|le) )?%s(?: %s)?(?:['’]s)?" % (NAME, NAME)
CITE_V1 = re.compile(r"(?<![\w.])(%s(?: and %s)?)(?:['’]s)?,? \(?%s\b" % (NAME, NAME, YEAR))
CITE_A = re.compile(r"(?<![\w.])(%s(?:(?:, | and )%s)*),? \(?%s\b" % (NM, NM, YEAR))
CITE_B = re.compile(r"(?<![\w.])(%s)['’]s (?:[a-z]+ ){1,3}of %s\b" % (NAME, YEAR))
CITE_W = re.compile(r"(?<![\w.])(%s)['’]s (?:thesis|memoir|paper|note|notes|book|survey|preprint|derivation|letter|lectures|monograph)\b" % NAME)
CITE_L = re.compile(r"(?<![\w.])(%s(?:, %s)*,? and %s)(?![\w'’])" % (NM, NM, NM))
ARXIV = re.compile(r'arXiv:\s?((?:\d{4}\.\d{4,5})|(?:[a-z\-]+/\d{7}))')
NOT_NAMES = {'In', 'On', 'By', 'Of', 'The', 'See', 'From', 'Since', 'Until', 'After', 'Before', 'Up', 'To', 'And', 'For', 'At', 'As', 'Version',
             'January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December', 'Theorem',
             'Lemma', 'Table', 'Figure', 'Section', 'Chapter', 'Appendix', 'Corollary', 'Proposition', 'Definition', 'Remark', 'Example', 'Step',
             'Part', 'Annex', 'Mathlib', 'Lean', 'Edition', 'Volume', 'Here', 'This', 'That', 'Its', 'With', 'Until', 'Hypothesis',
             'Conjecture', 'Formula', 'Criterion', 'Product', 'Function', 'Zeta', 'Programme', 'Paths', 'Residue', 'Surround', 'Place', 'Stand',
             'Page', 'One', 'Both', 'Neither', 'Each', 'Every', 'All', 'Over', 'Under', 'Where', 'When', 'Then', 'Thus', 'So', 'But', 'If',
             'Is', 'Are', 'Was', 'Were', 'Their', 'His', 'These', 'Those', 'Such', 'Not', 'Only', 'Also', 'Unconditional', 'Critical', 'Line',
             'Positivity', 'Equivalent', 'Control', 'Object', 'Tradition', 'Machinery', 'Establishes'}


def name_items(nm):
    """the surnames of a matched list of names, leading words that are not names dropped; None where a word that is not a name stays"""
    out = []
    for it in [x.strip() for x in re.split(r',\s*(?:and\s+)?|\s+and\s+', nm) if x.strip()]:
        tk = [norm(t) for t in it.split() if t not in PARTICLES]
        while tk and tk[0] in NOT_NAMES:
            tk = tk[1:]
        if not tk or any(t in NOT_NAMES for t in tk):
            return None
        out.append(tk[-1])
    return out


def resolve_names(names, yr, R):
    def lines_of(n, need_year):
        return [r['ln'] for r in R if n in r['authors'] and (not need_year or yr in r['head'])]
    joint = [r['ln'] for r in R if set(names) <= set(r['authors']) and (not yr or yr in r['head'])]
    if joint:
        return 'HAS A LINE AT ' + ', '.join(':%d' % x for x in joint), False
    per, missing = [], False
    for n in names:
        h = lines_of(n, bool(yr))
        if h:
            per.append('%s at %s' % (n, ', '.join(':%d' % x for x in h)))
        elif lines_of(n, False):
            per.append('%s HAS A LINE, NOT AT THIS YEAR' % n)
        else:
            per.append('%s NO REFERENCE LINE' % n)
            missing = True
    if len(names) == 1:
        return ('NO REFERENCE LINE' if missing else 'ITS AUTHOR HAS A LINE, NOT AT THIS YEAR'), missing
    return ('NO LINE HOLDS THEM ALL: ' if missing else 'EACH NAME HAS ITS OWN LINE: ') + ' ; '.join(per), missing


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def norm(t):
    return re.sub(r"['’]s$", '', t)


def words(text):
    return set(norm(t) for t in WORD.findall(text))


def toks(key):
    return [t.lower() for t in WORD.findall(key) if t.lower() not in STOP]


def contains(head, t):
    return re.search(r'(?<![\w])%s(?![\w])' % re.escape(t), head, re.I) is not None


def opening(line, n=8):
    return ' '.join(line[2:].split()[:n])


def split_line(l):
    s = l[2:]
    a = s.find('*')
    b = s.find('*', a + 1) if a >= 0 else -1
    m = STMT.search(s, b + 1 if b > 0 else 0)
    return (s[:m.start()], s[m.start():]) if m else (s, '')


def authors(l):
    s = l[2:]
    a = s.find('*')
    if a < 0:
        w = WORD.findall(s)
        return w[:1]
    part = s[:a].strip().rstrip(',').strip()
    if not part:
        b = s.find('*', a + 1)
        w = [x for x in WORD.findall(s[a + 1:b]) if x[:1].isupper()]
        return w[-1:]
    out = []
    for n in [x.strip() for x in re.split(r',|\band\b', part) if x.strip()]:
        t = [x for x in n.split() if not x.endswith('.')]
        if t:
            out.append(t[-1])
    return out


def kind_of(stmt):
    """(kind, the text after the clause naming what was not read, or None)"""
    if not stmt:
        return 'NO READ STATED', None
    if stmt.startswith('Not read'):
        return 'NOT READ', stmt[len('Not read'):]
    rest, printing = None, False
    for m in re.finditer(r'([^.;]*?)\b(?:was|were) not read\b', stmt):
        if re.search(r'(?i)printing|correction', m.group(1)):
            printing = True
        elif rest is None:
            rest = stmt[m.end():]
    if re.search(r'(?i)\btranslation\b', stmt):
        k = 'READ IN A TRANSLATION'
    elif re.match(r'Read at content in the programme', stmt):
        k = 'READ AT CONTENT IN A BANK OF ITS SENTENCES'
    elif re.match(r'Read(?: at text| whole)?,? in (?:the|a|an) ', stmt) or printing:
        k = 'READ IN ANOTHER PRINTING'
    elif stmt.startswith('Read whole'):
        k = 'READ WHOLE'
    elif stmt.startswith('Read at text'):
        k = 'READ AT TEXT'
    else:
        k = 'READ'
    return (k + ', IN PART', rest) if rest is not None else (k, None)


def resolve_text(text, R, self_ln):
    """the reference lines a line's own words name as its carrier"""
    idx = next(k for k, r in enumerate(R) if r['ln'] == self_ln)
    m = re.search(r'the (two|three) entries that follow|the entry that follows', text)
    if m:
        n = {'two': 2, 'three': 3}.get(m.group(1), 1)
        return [R[j]['ln'] for j in range(idx + 1, min(idx + 1 + n, len(R)))]
    W = words(text)
    cand = [(len(set(r['authors'])), r['ln']) for r in R if r['ln'] != self_ln and r['authors'] and set(r['authors']) <= W]
    if not cand:
        return []
    top = max(c[0] for c in cand)
    return sorted(c[1] for c in cand if c[0] == top)


def resolve_map_carrier(carr, plural, keyline):
    items = [x.strip() for x in re.split(r'\s+and\s+', carr)] if plural else [carr.strip()]
    out = []
    for it in items:
        if it in keyline:
            out.append(keyline[it])
        else:
            out += [ln for k, ln in keyline.items() if k.startswith(it + ',')]
    return sorted(set(out))


def parse_target(t):
    d = dict(kind=None, rows=[], carrier=None, plural=False, bank=None, bib=None, text=t)
    tt = t
    m = re.search(r',\s*(carriers?) (.+)$', t)
    if m:
        d['carrier'], d['plural'], tt = m.group(2).strip(), m.group(1) == 'carriers', t[:m.start()].strip()
    if tt == 'none':
        d['kind'] = 'NONE'
    elif tt.startswith('bank:'):
        mm = re.match(r'bank:\s*(\S+)\s*:(\d+)\s*[-–]\s*:(\d+)$', tt)
        d['kind'], d['bank'] = 'BANK', ((mm.group(1), int(mm.group(2)), int(mm.group(3))) if mm else None)
    elif tt.startswith('BIBLIOGRAPHY '):
        d['kind'], d['bib'] = 'BIB', tt.split(None, 1)[1].strip()
    elif re.match(r'^the library\b', tt):
        d['kind'] = 'LIBRARY'
    else:
        d['kind'] = 'ROW'
        for part in re.split(r'\s+and\s+', tt):
            part = part.strip()
            mm = re.match(r'^(b\d+):(SRC-\d+)$', part)
            mr = re.match(r'^R(\d+)$', part)
            d['rows'].append((mm.group(1), mm.group(2)) if mm else ((None, 'SRC-R' + mr.group(1)) if mr else ('?', part)))
    return d


def read_map(texts):
    L = texts.split(NL)
    i0 = next((i for i, l in enumerate(L) if l.startswith('---- [MAP]')), None)
    out = []
    if i0 is None:
        return out
    for j in range(i0 + 1, len(L)):
        l = L[j]
        if not l.strip():
            break
        m = re.match(r'^\s+([A-Z][A-Z ]*?) (v\d+\.\d+): (.*)$', l)
        if not m:
            continue
        ents = []
        for e in m.group(3).rstrip().rstrip('.').split(' ; '):
            k, _s, t = e.partition(' = ')
            ents.append((k.strip(), t.strip()))
        out.append(dict(label=m.group(1).strip(), version=m.group(2), entries=ents, line=j + 1))
    return out


def references(text):
    L = text.split(NL)
    heads = [(i, len(H.match(l).group(1)), l) for i, l in enumerate(L, 1) if H.match(l)]
    rh = [(i, lv) for i, lv, l in heads if re.search(r'(?i)\breferences\b', l)]
    if not rh:
        return None, []
    i0, lv0 = rh[-1]
    end = next((i for i, lv, _l in heads if i > i0 and lv <= lv0), len(L) + 1)
    R = []
    for i in range(i0 + 1, min(end, len(L) + 1)):
        l = L[i - 1]
        if l.startswith('- '):
            head, stmt = split_line(l)
            R.append(dict(ln=i, line=l, head=head, stmt=stmt, authors=authors(l)))
    return i0, R


def body_of(text):
    L = text.split(NL)
    end = next((i for i, l in enumerate(L, 1) if BODY_END.match(l)), len(L) + 1)
    return [(i, L[i - 1]) for i in range(1, end)], end


def assign(keys, R):
    cand = {k: [r['ln'] for r in R if toks(k) and all(contains(r['head'], t) for t in toks(k))] for k in keys}
    asg, how, used = {}, {}, set()
    changed = True
    while changed:
        changed = False
        for k in keys:
            if k in asg:
                continue
            c = [x for x in cand[k] if x not in used]
            if len(c) == 1:
                asg[k], how[k] = c[0], ('ITS ONLY LINE' if len(cand[k]) == 1 else 'ITS ONE LINE LEFT')
                used.add(c[0])
                changed = True
        for r in R:
            if r['ln'] in used:
                continue
            ks = [k for k in keys if k not in asg and r['ln'] in cand[k]]
            if len(ks) == 1:
                asg[ks[0]], how[ks[0]] = r['ln'], 'THE LINE`S ONE ENTRY LEFT'
                used.add(r['ln'])
                changed = True
    amb = [k for k in keys if k not in asg]
    return asg, how, cand, amb


class Banks(object):
    def __init__(self, act, pp):
        self.act, self.pp, self.cache, self.bib = act, pp, {}, None

    def rows(self, act):
        if act not in self.cache:
            p = os.path.join(D, '%s_sources.json' % act)
            out = None
            if os.path.exists(p):
                out = {}
                for r in json.load(open(p, encoding='utf-8')).get('rows', []):
                    out.setdefault(r.get('row'), []).append(r)
            self.cache[act] = out
        return self.cache[act]

    def row(self, act, rid):
        act = act or self.act
        rs = (self.rows(act) or {}).get(rid)
        if not rs:
            return False, '%s NOT IN data/%s_sources.json' % (rid, act)
        ok = all(re.fullmatch(r'[0-9a-f]{64}', str(r.get('sha256') or '')) and r.get('size') and r.get('reread') is True for r in rs)
        if not ok:
            return False, '%s in data/%s_sources.json, ITS FILE NOT READ AGAIN AT ITS DIGEST' % (rid, act)
        return True, '%s FOUND in data/%s_sources.json (%s)' % (rid, act, ', '.join('{:,} bytes, {}'.format(int(r['size']), r['sha256'][:16])
                                                                                  for r in rs))

    def bankline(self, b, line):
        if not b:
            return False, 'THE BANK LINE NOT READ FROM THE MAP'
        f, a, z = b
        r = subprocess.run(['git', '-C', RELAY, 'ls-files', '--error-unmatch', f], capture_output=True)
        p = os.path.join(RELAY, f)
        n = len(open(p, encoding='utf-8').read().split(NL)) - 1 if os.path.exists(p) else -1
        named = re.search(re.escape(f) + r'\s*:%d\s*[-–]\s*:%d' % (a, z), line) is not None
        ok = r.returncode == 0 and n >= z and named
        return ok, 'relay %s :%d-:%d, %s, %d lines, %s' % (f, a, z, 'tracked' if r.returncode == 0 else 'NOT TRACKED', n,
                                                          'the line names it' if named else 'THE LINE DOES NOT NAME IT')

    def bibkey(self, key):
        if self.bib is None:
            r = subprocess.run(['git', '-C', self.pp, 'show', 'HEAD:BIBLIOGRAPHY.md'], capture_output=True)
            self.bib = r.stdout.decode('utf-8').split(NL) if r.returncode == 0 else []
        hit = [i for i, l in enumerate(self.bib, 1) if l.startswith('|') and ('`%s`' % key) in l.split('|')[1]]
        return (True, 'BIBLIOGRAPHY.md key `%s` at :%d (the papers` HEAD)' % (key, hit[0])) if hit else (False, 'BIBLIOGRAPHY.md HOLDS NO KEY `%s`' % key)

    def stands(self, d, line):
        k = d['kind']
        if k == 'ROW':
            rs = [self.row(a, r) if a != '?' else (False, 'THE MAP`S ROW %s READ AS NO ROW' % r) for a, r in d['rows']]
            return all(x[0] for x in rs), ' ; '.join(x[1] for x in rs)
        if k == 'BANK':
            return self.bankline(d['bank'], line)
        if k == 'BIB':
            return self.bibkey(d['bib'])
        if k == 'LIBRARY':
            return True, 'THE LIBRARY, NO ROW (THE MAP`S WORDS)'
        if k == 'NONE':
            return True, 'NO ROW (THE MAP`S WORDS)'
        return False, 'THE MAP`S TARGET NOT READ'


def compare(text, mp, banks):
    """one paper: rows, the lines and entries unmatched, the body's works, the lines the body does not name"""
    i0, R = references(text)
    keys = [k for k, _t in mp['entries']]
    tgt = dict(mp['entries'])
    asg, how, cand, amb = assign(keys, R)
    line_key = {ln: k for k, ln in asg.items()}
    rows, carriers_of = [], {}
    for r in R:
        k = line_key.get(r['ln'])
        kind, rest = kind_of(r['stmt'])
        lc = []
        if kind == 'NOT READ':
            lc = resolve_text(rest or '', R, r['ln'])
        elif rest is not None:
            lc = resolve_text(rest, R, r['ln'])
        for c in lc:
            carriers_of.setdefault(c, []).append(r['ln'])
        row = dict(ln=r['ln'], open=opening(r['line']), key=k, kind=kind, line_carriers=lc, reasons=[], note=None)
        if k is None:
            row.update(verdict='NOT IN THE MAP', target=None, stands=(False, ''), map_carriers=[])
            rows.append(row)
            continue
        d = parse_target(tgt[k])
        st = banks.stands(d, r['line'])
        mc = resolve_map_carrier(d['carrier'], d['plural'], asg) if d['carrier'] else []
        rs = row['reasons']
        if not st[0]:
            rs.append('THE MAP`S ROW DOES NOT STAND: ' + st[1])
        if d['kind'] == 'NONE':
            if kind != 'NOT READ':
                rs.append('THE MAP GIVES NO ROW AND THE LINE SAYS %s' % kind)
        elif d['kind'] == 'LIBRARY':
            if kind != 'NO READ STATED':
                rs.append('THE MAP GIVES THE LIBRARY AND THE LINE SAYS %s' % kind)
        elif not kind.startswith('READ'):
            rs.append('THE MAP GIVES A ROW AND THE LINE SAYS %s' % kind)
        if kind == 'NOT READ' and not lc:
            rs.append('THE LINE IS NOT READ AND NAMES NO CARRIER AMONG THE REFERENCE LINES')
        if d['carrier'] is not None or kind == 'NOT READ':
            if not mc or mc != sorted(lc):
                rs.append('THE CARRIER: THE MAP`S %s (%s), THE LINE`S %s' % (
                    d['carrier'] or 'NONE', ', '.join(':%d' % x for x in mc) or 'no line', ', '.join(':%d' % x for x in lc) or 'no line'))
        if d['carrier'] is None and kind.endswith('IN PART') and lc:
            row['note'] = ('THE LINE NAMES A CARRIER FOR WHAT WAS NOT READ (%s), THE MAP NAMES NONE ; WITH THE CARRIER READ BOTH WAYS: DIFFERS'
                           % ', '.join(':%d %s' % (x, line_key.get(x, '?')) for x in lc))
        row.update(verdict='AGREES' if not rs else 'DIFFERS', target=tgt[k], stands=st, map_carriers=mc, how=how.get(k))
        rows.append(row)
    unused = [k for k in keys if k not in asg]
    body, bend = body_of(text)
    btext = NL.join(l for _i, l in body)
    surn = set(a for r in R for a in r['authors'])
    reftext = NL.join(r['line'] for r in R)
    found, v1 = [], set()
    for i, l in body:
        for rx, kind in ((CITE_A, 'Y'), (CITE_B, 'Y'), (CITE_W, 'W'), (CITE_L, 'L')):
            for m in rx.finditer(l):
                names = name_items(m.group(1))
                if names:
                    found.append((i, tuple(names), m.group(2) if kind == 'Y' else '', kind))
        for rx in (CITE_V1, CITE_B):
            for m in rx.finditer(l):
                names = name_items(m.group(1))
                if names:
                    v1.add((frozenset(names), m.group(2)))
        for m in ARXIV.finditer(l):
            found.append((i, ('arXiv',), m.group(1), 'X'))
            v1.add((frozenset(('arXiv',)), m.group(1)))
    dated = set(frozenset(n) for _i, n, y, k in found if y and k == 'Y')
    works, seen = [], set()
    for i, names, yr, kind in found:
        if kind in ('W', 'L') and frozenset(names) in dated:
            continue
        key = (frozenset(names), yr)
        if key in seen:
            continue
        seen.add(key)
        if kind == 'X':
            works.append((i, 'arXiv', yr, 'HAS A LINE' if yr in reftext else 'NO REFERENCE LINE', yr not in reftext, 'v1'))
            continue
        st, miss = resolve_names(list(names), yr, R)
        works.append((i, ' and '.join(names), yr, st, miss, 'v1' if key in v1 else 'v2'))
    v1miss = 0
    for names, yr in v1:
        if names == frozenset(('arXiv',)):
            v1miss += yr not in reftext
        else:
            v1miss += resolve_names(sorted(names), yr, R)[1]
    yld = ('version 1 (one or two names beside a year, a possessive with a year, an arXiv number) %d, with no reference line %d ; '
           'version 2 (and lists with particles, each name alone, works by a possessive, lists with no year) %d, with no reference line %d'
           % (len(v1), v1miss, len(works), sum(1 for w in works if w[4])))
    unnamed = []
    for r in R:
        hit = [i for i, l in body if r['authors'] and all(re.search(r'(?<![\w])%s(?![\w])' % re.escape(a), l) for a in r['authors'])]
        if not hit:
            unnamed.append((r['ln'], opening(r['line'], 6), carriers_of.get(r['ln'], [])))
    return dict(i0=i0, R=R, rows=rows, unused=unused, amb=amb, cand=cand, works=works, unnamed=unnamed, body_end=bend, yld=yld)


def run(act, mode):
    K = importlib.import_module('%s_worklist' % act)
    pp = K.PP
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))

    def at_head(path):
        r = subprocess.run(['git', '-C', pp, 'show', 'HEAD:' + path], capture_output=True)
        return r.stdout.decode('utf-8') if r.returncode == 0 else None

    ferry = open(os.path.join(D, '%s_ferry.txt' % act), encoding='utf-8').read()
    tb = open(os.path.join(D, '%s_texts.txt' % act), 'rb').read()
    m = re.search(r'part 3, the texts, ([\d,]+) bytes, ([0-9a-f]{16})', ferry)
    case(m and len(tb) == int(m.group(1).replace(',', '')) and sha(tb).startswith(m.group(2)),
         'part 3 (data/%s_texts.txt) at the size and digest the ferry`s PATHS line gives (%s)' % (act, m.group(2) if m else 'NOT NAMED'))
    texts = tb.decode('utf-8')
    maps = read_map(texts)
    eds = json.load(open(os.path.join(D, '%s_editions.json' % act), encoding='utf-8'))['papers']
    banks = Banks(act, pp)
    out, papers = [], []
    for e in eds:
        ver = re.search(r'_v(\d+)_(\d+)\.md$', e['edition'])
        v = 'v%s.%s' % (ver.group(1), ver.group(2)) if ver else '?'
        mp = [x for x in maps if x['label'].lower() in e['edition'].lower() and x['version'] == v]
        t = at_head(e['edition'])
        case(t is not None and e.get('verdict') == 'EQUAL' and sha(t).startswith(e['comp_sha'][:16]),
             '%s at HEAD at the editions bank`s digest, EQUAL to part 2`s' % e['edition'])
        case(len(mp) == 1, 'one line of [MAP] for %s %s: %d' % (e['edition'], v, len(mp)))
        if t is None or len(mp) != 1:
            continue
        res = compare(t, mp[0], banks)
        papers.append((e, v, mp[0], res, t))
        case(len(res['R']) == len(mp[0]['entries']) and not res['unused'] and not res['amb'],
             '%s: reference lines %d, map entries %d, each entry given one line (none left %s, none ambiguous %s)' % (
                 mp[0]['label'], len(res['R']), len(mp[0]['entries']), res['unused'] or 'none', res['amb'] or 'none'))
    # ### planted controls, on the first paper's text and map
    if papers:
        e0, v0, mp0, res0, t0 = papers[0]
        rd = next((r for r in res0['rows'] if r['verdict'] == 'AGREES' and r['kind'].startswith('READ') and 'IN PART' not in r['kind']), None)
        if rd:
            L = t0.split(NL)
            h, s = split_line(L[rd['ln'] - 1])
            L[rd['ln'] - 1] = '- ' + h + 'Not read; cited through nobody.'
            pr = compare(NL.join(L), mp0, banks)
            x = next(r for r in pr['rows'] if r['ln'] == rd['ln'])
            case(x['verdict'] == 'DIFFERS', 'PLANTED: the line at :%d made "Not read" while the map gives a row: %s' % (rd['ln'], x['verdict']))
            mp1 = dict(mp0, entries=[(k, 'R999' if k == rd['key'] else tg) for k, tg in mp0['entries']])
            x = next(r for r in compare(t0, mp1, banks)['rows'] if r['ln'] == rd['ln'])
            case(x['verdict'] == 'DIFFERS', 'PLANTED: the map`s row for :%d made R999, a row no bank holds: %s' % (rd['ln'], x['verdict']))
            L = t0.split(NL)
            L.insert(res0['R'][-1]['ln'], '- Q. Zzyzx, *A planted work*, Planted J. 1 (1901), 1–2. Read whole.')
            pr = compare(NL.join(L), mp0, banks)
            case(any(r['verdict'] == 'NOT IN THE MAP' and 'Zzyzx' in r['open'] for r in pr['rows']),
                 'PLANTED: a reference line the map does not hold is printed NOT IN THE MAP')
            L = t0.split(NL)
            L.insert(2, 'As Zzyzx 1901 showed, a planted work.')
            pr = compare(NL.join(L), mp0, banks)
            case(any(w[1] == 'Zzyzx' and w[4] for w in pr['works']),
                 'PLANTED: a work the body names by author and year with no reference line is printed as such')
            L = t0.split(NL)
            L.insert(2, 'As Qadamard and de la Vallée Poussin (1896) showed, and as Zzyquux, Blorfa and Quuxe note, and Blorfa`s thesis.')
            pr = compare(NL.join(L), mp0, banks)
            wq = [w for w in pr['works'] if 'Qadamard' in w[1]]
            wl = [w for w in pr['works'] if 'Zzyquux' in w[1]]
            wt = [w for w in pr['works'] if w[1] == 'Blorfa' and not w[2]]
            case(wq and wq[0][4] and 'Poussin at' in wq[0][3] and wl and wl[0][4] and wl[0][5] == 'v2',
                 'PLANTED: two names with a particle and a year, one with a line and one without, read name by name (%s) ; a list of three '
                 'names with no year, none with a line (%s)' % (wq[0][3] if wq else 'NOT FOUND', wl[0][3] if wl else 'NOT FOUND'))
            case(not wt, 'PLANTED: a possessive closed by a backtick is no possessive (the apostrophe forms alone are read): %s' % (
                'none read' if not wt else 'READ'))
            other = next((r for r in res0['R'] if r['ln'] != rd['ln'] and len(r['authors']) == 1), None)
            if other:
                L = t0.split(NL)
                L[rd['ln'] - 1] = L[rd['ln'] - 1] + ' The rest was not read; it is as %s gives it.' % other['authors'][0]
                x = next(r for r in compare(NL.join(L), mp0, banks)['rows'] if r['ln'] == rd['ln'])
                case(x['note'] is not None and x['verdict'] == 'AGREES', 'PLANTED: the line at :%d read in part, naming a carrier the map does '
                     'not: printed beside (%s), the verdict %s' % (rd['ln'], 'printed' if x['note'] else 'NOT PRINTED', x['verdict']))
            else:
                case(False, 'PLANTED: a line of one author, to name as a carrier: none in the first paper')
        else:
            case(False, 'PLANTED: a line agreeing, to plant on: none in the first paper')
        nr = next((r for r in res0['rows'] if r['kind'] == 'NOT READ' and r['verdict'] == 'AGREES'), None)
        if nr:
            mp2 = dict(mp0, entries=[(k, (tg.split(',')[0] + ', carrier Nobody') if k == nr['key'] else tg) for k, tg in mp0['entries']])
            x = next(r for r in compare(t0, mp2, banks)['rows'] if r['ln'] == nr['ln'])
            case(x['verdict'] == 'DIFFERS', 'PLANTED: the map`s carrier for :%d made one no line bears: %s' % (nr['ln'], x['verdict']))
        else:
            case(False, 'PLANTED: a line not read with its carrier, to plant a carrier on: none in the first paper')
    ok_row, _w = banks.row(act, 'SRC-R0')
    case(not ok_row, 'PLANTED: a row id no bank holds (SRC-R0) does not stand')
    # ### the record
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    phead = subprocess.run(['git', '-C', pp, 'rev-parse', '--short=8', 'HEAD'], capture_output=True).stdout.decode().strip()
    out += ['%s -- (R387)(7): EACH REFERENCE LINE OF THE EDITIONS SET BESIDE THE SOURCE BANK, by tools/%s %s (%s); the papers` HEAD %s' % (
        act, os.path.basename(__file__), mode, stamp, phead), '',
        '### THE VERDICT, AS (7) GIVES ITS ITEMS: AGREES when (i) the map holds an entry for the line, (ii) the entry`s row stands, (iii) the',
        '### line`s kind is the map`s (a row: read in any form; none: not read, a carrier named; the library: no read stated) and (iv) where the',
        '### map names a carrier, or the line is not read, the two carriers are the same reference lines. A carrier that a line read in part',
        '### names where the map names none is printed beside, with the verdict reading it both ways would give, and is not in the verdict.',
        '### Opening words only of each paper`s lines; no other line of a paper printed.', '']
    tot = dict(rows=0, agrees=0, differs=0, notmap=0, unused=0, works_none=0, unnamed=0, notes=0)
    per = []
    for e, v, mp, res, t in papers:
        ag = sum(1 for r in res['rows'] if r['verdict'] == 'AGREES')
        df = [r for r in res['rows'] if r['verdict'] == 'DIFFERS']
        nm = [r for r in res['rows'] if r['verdict'] == 'NOT IN THE MAP']
        wn = [w for w in res['works'] if w[4]]
        notes = [r for r in res['rows'] if r['note']]
        per.append('%s %d OF %d AGREES' % (mp['label'], ag, len(res['rows'])))
        for k_, n_ in (('rows', len(res['rows'])), ('agrees', ag), ('differs', len(df)), ('notmap', len(nm)), ('unused', len(res['unused'])),
                       ('works_none', len(wn)), ('unnamed', len(res['unnamed'])), ('notes', len(notes))):
            tot[k_] += n_
        out += ['## %s %s (%s, its References from :%d, the body to :%d): ROWS %d ; AGREES %d ; DIFFERS %d ; NOT IN THE MAP %d' % (
            mp['label'], v, e['edition'], res['i0'], res['body_end'] - 1, len(res['rows']), ag, len(df), len(nm))]
        for r in res['rows']:
            car = (' ; ITS CARRIER ' + ', '.join(':%d' % x for x in r['line_carriers'])) if r['line_carriers'] else ''
            out.append('  :%d %s | MAP %s = %s | %s | THE LINE: %s%s | %s%s' % (
                r['ln'], r['open'], r['key'] or '-', r['target'] or '-', r['stands'][1] or '-', r['kind'], car, r['verdict'],
                (' -- ' + ' ; '.join(r['reasons'])) if r['reasons'] else ''))
            if r['note']:
                out.append('      BESIDE: ' + r['note'])
        out.append('  THE MAP`S ENTRIES WITH NO LINE: %s' % (', '.join(res['unused']) or 'none'))
        out.append('  THE WORKS THE BODY NAMES (%d; with no reference line %d) ; THE MATCHERS` YIELD: %s:' % (len(res['works']), len(wn), res['yld']))
        for w in res['works']:
            out.append('    :%d %s %s -- %s [%s]' % (w[0], w[1], w[2] or '(no year)', w[3], w[5]))
        out.append('  THE REFERENCE LINES NONE OF WHOSE BODY LINES NAMES ALL THEIR AUTHORS (%d):' % len(res['unnamed']))
        for ln, op, cof in res['unnamed']:
            out.append('    :%d %s%s' % (ln, op, (' -- THE CARRIER OF ' + ', '.join(':%d' % x for x in cof)) if cof else ''))
        out.append('')
    out += ['## THE CONTROLS'] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    good = sum(1 for ok, _w in ctl if ok)
    verdict = ('### ### **REFCOMPARE: PAPERS %d ; ROWS %d ; AGREES %d ; DIFFERS %d ; NOT IN THE MAP %d ; MAP ENTRIES WITH NO LINE %d ; %s ; '
               'READ BOTH WAYS, BESIDE %d ; BODY WORKS WITH NO REFERENCE LINE %d ; LINES THE BODY DOES NOT NAME %d ; CONTROLS %d OF %d AS WANTED ; %s.**'
               % (len(papers), tot['rows'], tot['agrees'], tot['differs'], tot['notmap'], tot['unused'], ' ; '.join(per), tot['notes'],
                  tot['works_none'], tot['unnamed'], good, len(ctl), 'WRITTEN' if mode == 'write' else 'DRY'))
    out += ['', verdict]
    text = NL.join(out)
    print(HM.mask(text))
    if good != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if mode != 'write':
        return 0
    if HM.count(text):
        sys.exit('### A HOST FORM IN THE BANK -- NOTHING WRITTEN')
    try:
        KT = importlib.import_module('%s_keys' % act)
        I = KT.ids()
    except Exception as x:  # noqa: BLE001
        sys.exit('### THE ACT`S IDENTIFIER READER NOT READ (%s) -- NOTHING WRITTEN' % type(x).__name__)
    if not I or sum(text.lower().count(i.lower()) for i in I):
        sys.exit('### AN IDENTIFIER IN THE BANK, OR NONE READ -- NOTHING WRITTEN')
    p = os.path.join(D, '%s_refcompare.txt' % act)
    with open(p, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(text + NL)
    print('written data/%s_refcompare.txt (%d bytes, sha256 %s) ; identifiers read %d, in the bank 0 ; host forms 0' % (
        act, len((text + NL).encode('utf-8')), sha(text + NL)[:16], len(I)))
    return 0


def main(argv):
    m = re.match(r'^(b\d+)_refcompare\.py$', os.path.basename(__file__))
    a = list(argv)
    act = m.group(1) if m else None
    if a and re.match(r'^b\d+$', a[0]):
        act = a.pop(0)
    if not act or not a or a[0] not in ('dry', 'write'):
        sys.exit(__doc__)
    return run(act, a[0])


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
