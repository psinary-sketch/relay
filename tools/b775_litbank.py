# -*- coding: utf-8 -*-
"""tools/b775_litbank.py -- b775, (R385)(4)(f) and the author's word on question 12 ("Bank, then marks", data/b775_author_words_preseal.txt
:63-:69): THE LITERATURE BANK FOR THE THREE WRITTEN EDITIONS WHOSE TEXTS ORDER IT, texts [10], [11] and [13]. Written by the Write tool and
committed before any run of it (N2).

  python -X utf8 -I -u tools/b775_litbank.py controls          the planted controls, each naming what it plants and the outcome it wants
  python -X utf8 -I -u tools/b775_litbank.py bank [--write]    each edition read at the papers' HEAD by its bank's path and digest, each
                                                               reference entry read against the record; --write banks
                                                               data/b775_litbank.txt and .json
  python -X utf8 -I -u tools/b775_litbank.py marks [--write]   the committed bank's NOT READ entries marked in the three editions as
                                                               (4)(f) and the author's word on question 12 order: the reference's line
                                                               takes MARK_TAIL (text [10]'s line kept), each row of texts [11] and [13]'s
                                                               statements table naming the work one clause; every other byte as written,
                                                               read by line; --write writes the three editions in the papers' working
                                                               tree, reads each back and banks data/b775_litbank_marks.txt and .json,
                                                               each edition's marked digest beside its first

THE RULE, as data/b775_put_12.json's question states it and the author's word takes it: the bank reads each reference against the rows of
BIBLIOGRAPHY.md at the papers' HEAD and the sources the record pins by their digests, and fetches nothing; a reference with neither a read
by a row nor a pin prints NOT READ. The outcomes, weakest first:
  NOT READ                                     no pin and no row grading a read; the bibliography's grade beside it, or NO ROW
  READ IN A TRANSLATION, BY THE BIBLIOGRAPHY   a row grading it TRANSLATION-AT-CONTENT; not at its source, listed for the closing
  READ AT CONTENT, BY THE BIBLIOGRAPHY         a row grading it READ-AT-CONTENT, CONFIRMED-AT-CONTENT or READ AT ITS SOURCE DOCUMENT
  PINNED BY ITS REVISION                       the library the kernels build against, by each act tag's lake-manifest.json
  READ AT ITS SOURCE                           a source the record pins by its digest, the pin read at the relay's HEAD and verified
An entry naming two works takes the weaker outcome. A detail the source gives (pages, volume, version, year) is printed beside the entry,
AGREES or NOT IN THE ENTRY AS THE SOURCE GIVES IT, and is not applied: the author's word keeps every other byte as written. A second count
of the entries (the references section's lines opening with a dash) and a second method (the relay's lines naming each entry's arXiv id;
the lines naming a surname beside the entry's year and a sha256) are printed; a count that differs, an edition whose digest differs from its
bank, or a pin not verified refuses the bank. The edition's own lines on where a source was read (the gate's line (c)) are set beside each
outcome, and an entry the edition says was read and the record pins no read of is listed for the author's read. No identifier stands in
the bank: the needles of the act's committed scan are read first, and any one refuses the write.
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
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b775_gate as G  # noqa: E402

PM = G.PM
NL = '\n'
KEYS = ('P10', 'P11', 'P13')
EJSON = 'data/b775_editions.json'
OUT_TXT, OUT_JSON = 'data/b775_litbank.txt', 'data/b775_litbank.json'
SKIP = ('data/b774_dispatch_rows.json', 'data/terminal_table.md', 'tools/b775_worklist.py', 'tools/acts/b775.py', 'tools/b775_litbank.py',
        'data/b775_litbank.txt', 'data/b775_litbank.json', 'data/b775_litbank_marks.txt', 'data/b775_litbank_marks.json')
MARKS_TXT, MARKS_JSON = 'data/b775_litbank_marks.txt', 'data/b775_litbank_marks.json'
MARK_TAIL = ' Not read at its source for this edition.'
MARK_TAIL2 = ' Not read at their sources for this edition.'
ROWS_MARKED = ('P11', 'P13')
STMT_RX = re.compile(r'^#{1,6}\s+Statements with no Lean statement\b', re.I)
TAGS = (('SIDE-kernel', 'v1.9'), ('SIDE-explicit-formula', 'v0.47'), ('SIDE-lv-conservation', 'v0.15.0'))
ID_RX = re.compile(r'(?:arXiv:)?((?:math|hep-th|math-ph|nlin)/\d{7}|\d{4}\.\d{4,5})(v\d+)?')
TITLE_RX = re.compile(r'\*([^*]+)\*')
INITIAL_RX = re.compile(r'^(?:[A-Z][a-z]?\.)(?:-?[A-Z][a-z]?\.)*$')
GRADE_RX = re.compile(r'(?<!NOT )(?P<pos>READ-AT-CONTENT|CONFIRMED-AT-CONTENT|READ AT ITS SOURCE DOCUMENT)|(?P<trans>TRANSLATION-AT-CONTENT)|'
                      r'(?P<neg>POINTER-ONLY|NAVIGATOR-SUPPLIED|TITLE-UNVERIFIED|SOUGHT, NOT FOUND|STANDARD-AT-TEXT|NOT READ AT CONTENT)')
OUTCOMES = ('NOT READ', 'READ IN A TRANSLATION, BY THE BIBLIOGRAPHY', 'READ AT CONTENT, BY THE BIBLIOGRAPHY', 'PINNED BY ITS REVISION',
            'READ AT ITS SOURCE')

# THE SOURCES THE RECORD PINS BY THEIR DIGESTS, each read at the relay's HEAD before the bank: a json source's sha256 and text file, and the
# lines each check names carrying every needle. Found by the seat's search of the relay (data/b775_events.txt (112)).
PINS = (
    dict(key='Connes and Consani, arXiv:2006.13771', ids=('2006.13771',), names=None, json=(),
         checks=(('data/b705_source_cc_2006_13771.txt', 2, 2, ('b8e0b54ade8535cf3ca633d1ef325bfc5c793b407da577a83d111726935b58e0',
                                                               '1213504 bytes')),
                 ('data/b705_source_cc_2006_13771.txt', 5, 8, ('Weil positivity and Trace formula', 'the archimedean place', 'Connes',
                                                               'Consani', 'June 25, 2020'))),
         locator='arXiv:2006.13771, the PDF of 1,213,504 bytes at sha256 opening b8e0b54ade8535cf, its first page dated June 25, 2020, '
                 'its text banked whole at relay data/b705_source_cc_2006_13771.txt',
         details=()),
    dict(key='Keiper 1992', ids=(), names=(('Keiper',), '1992'),
         json=(('data/b341_locate.json', 'S1', 'c822ec710fe0967e158793579ad352e5ad0f027cd4b335907cf03d67b1284b6a',
                'b341_source_text_keiper1992.txt'),),
         checks=(('data/b341_source_text_keiper1992.txt', 2, 7, ('volume 58', 'april 1992, pages 765-773', 'POWER SERIES EXPANSIONS',
                                                                 'KEIPER')),),
         locator='Math. Comp. 58 (1992), no. 198, 765-773, the publisher`s PDF of 755,216 bytes at sha256 opening c822ec710fe0967e '
                 '(relay data/b341_locate.json S1), its text banked at relay data/b341_source_text_keiper1992.txt',
         details=(('volume', '58'), ('year', '1992'), ('pages', '765-773'))),
    dict(key='Voros, arXiv:math/0506326', ids=('math/0506326',), names=None,
         json=(('data/b358_locate.json', 'S1', 'dd360dab4379590e3597d4ee0be81c0b3b486e62693ee08cf79a37bae5c1c802',
                'b358_source_voros0506326.txt'),
               ('data/b358_locate.json', 'S4', '650f86d490cb0cb11cea18e1cd6fcdeae8b04b3e059e40bfe85f503889bc7297',
                'b358_source_voros_abs0506326.txt')),
         checks=(('data/b358_source_voros0506326.txt', 2, 5, ('arXiv:math/0506326v2', '25 Jan 2006', 'Sharpenings of Li', 'Voros')),
                 ('data/b358_source_voros_abs0506326.txt', 295, 295, ('Math. Phys. Anal. Geom. 9 (2006) 53-63',))),
         locator='arXiv:math/0506326v2 (25 January 2006), the PDF of 178,832 bytes at sha256 opening dd360dab4379590e (relay '
                 'data/b358_locate.json S1), its text banked at relay data/b358_source_voros0506326.txt; the journal reference Math. Phys. '
                 'Anal. Geom. 9 (2006) 53-63 by its abs page (relay data/b358_source_voros_abs0506326.txt :295)',
         details=(('volume', '9'), ('year', '2006'), ('pages', '53-63'))),
    dict(key='Lagarias, arXiv:math/0404394', ids=('math/0404394',), names=None,
         json=(('data/b358_locate.json', 'S2', '86f3d3c49f5a889f121bb1f04f67694cb9066dc8360f6988165788679594a4a7',
                'b358_source_lagarias0404394.txt'),),
         checks=(('data/b358_source_lagarias0404394.txt', 2, 4, ('arXiv:math/0404394v4', '4 May 2005', 'Automorphic L-Functions',
                                                                 'Lagarias')),),
         locator='arXiv:math/0404394v4 (4 May 2005), the PDF of 423,379 bytes at sha256 opening 86f3d3c49f5a889f (relay '
                 'data/b358_locate.json S2), its text banked at relay data/b358_source_lagarias0404394.txt',
         details=(('version', 'May 2005'),)),
    dict(key='Trudgian, arXiv:1208.5846', ids=('1208.5846',), names=None, json=(),
         checks=(('data/b685_search.txt', 70, 71, ('Trudgian', 'An improved upper bound for the argument of the Riemann zeta-function on '
                                                   'the critical line II', 'arXiv:1208.5846v2', '274b3a0a', 'Corollary 1')),),
         locator='arXiv:1208.5846v2, the file at sha256 opening 274b3a0a, its Corollary 1 read at p. 2 (relay data/b685_search.txt :70-:71)',
         details=(('version', 'v2'),)),
    dict(key='Platt and Trudgian 2021', ids=(), names=(('Platt', 'Trudgian'), '2021'), json=(),
         checks=(('data/b687_defects.txt', 29, 31, ('Platt', 'Trudgian 2021', 'arXiv:2004.09765v1', 'Bull. Lond. Math. Soc. 53 (2021)',
                                                    '3362f66a', 'Theorem 1')),),
         locator='arXiv:2004.09765v1, Bull. Lond. Math. Soc. 53 (2021), the file at sha256 opening 3362f66a, its Theorem 1 read (relay '
                 'data/b687_defects.txt :29-:31); the record`s lines state neither its title nor its pages',
         details=(('volume', '53'), ('year', '2021'))),
)


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def relay_show(path):
    r = subprocess.run(['git', '-C', RELAY, 'show', 'HEAD:' + path], capture_output=True)
    return r.stdout.decode('utf-8', 'replace').replace('\r', '') if r.returncode == 0 else None


def fold(s):
    s = s.lower()
    for a, b in (('\u2019', "'"), ('\u2018', "'"), ('\u201c', '"'), ('\u201d', '"'), ('\u00ab', '"'), ('\u00bb', '"')):
        s = s.replace(a, b)
    return re.sub(r'[^a-z0-9\u00e0-\u00ff]+', ' ', s).strip()


def longwords(s):
    return [w for w in fold(s).split() if len(w) > 2]


def norm(s):
    return re.sub(r'\s+', ' ', s.replace('\u2013', '-').replace('\u2014', '-'))


def entry_text(l):
    s = l.strip()
    return s[2:].strip() if s.startswith(('- ', '+ ')) else s


# ================================================================================ READING AN ENTRY
def parse_entry(e):
    """the authors (initials dropped, particles kept), their last names, the year (the first in parentheses once the arXiv ids are struck,
    else the first), the arXiv ids, the titles in italics, the works (one per id where the entry names as many titles as ids)."""
    titles = TITLE_RX.findall(e)
    k = e.find(', *')
    head = e[:k] if k >= 0 else ''
    names = []
    for n in re.split(r',\s*|\s+and\s+', head):
        toks = [t for t in n.split() if not INITIAL_RX.match(t)]
        if toks:
            names.append(' '.join(toks))
    ids = [(m.group(1), m.group(2) or '') for m in ID_RX.finditer(e)]
    bare = ID_RX.sub(' ', e)
    year = None
    for p in re.findall(r'\(([^()]*)\)', bare):
        ym = G.YEAR_RX.search(p)
        if ym:
            year = ym.group(1)
            break
    if not year:
        ym = G.YEAR_RX.search(bare)
        year = ym.group(1) if ym else None
    last = [G.last_name(n) for n in names]
    if len(ids) > 1 and len(titles) == len(ids):
        works = [dict(id=i, ver=v, title=t) for (i, v), t in zip(ids, titles)]
    else:
        works = [dict(id=ids[0][0] if ids else None, ver=ids[0][1] if ids else '', title=titles[0] if titles else None)]
    return dict(names=names, last=last, year=year, ids=[i for i, _v in ids], titles=titles, works=works,
                mathlib=e.startswith('Mathlib'), key=(''.join(last) + year) if (last and year) else None)


def cells(s):
    return [c.strip() for c in s.strip().strip('|').split('|')]


def grade_of(text):
    m = GRADE_RX.search(text or '')
    if not m:
        return None, None
    return ('pos' if m.group('pos') else 'trans' if m.group('trans') else 'neg'), m.group(0)


def tok(k):
    return re.compile(r'(?<![A-Za-z0-9.])' + re.escape(k) + r'(?![A-Za-z0-9])')


def bib_rows(B, ent, work):
    """the bibliography's lines naming the work: its arXiv id in a row's key cell or in a list of keys; the entry's author-year key in a
    row's key cell; three or more of its title's words running with the entry's year in a row. A row's grade is read from its last cell, a
    list's from the nearest of the three lines above it carrying one."""
    out = {}
    for j, l in enumerate(B, 1):
        s = l.strip()
        row = s.startswith('|')
        first = cells(s)[0] if row else s
        why = []
        if work['id'] and (row or s.startswith('`')) and tok(work['id']).search(first):
            why.append('ID')
        if row and ent['key'] and tok(ent['key']).search(first):
            why.append('KEY')
        if row and ent['year'] and work['title']:
            w = longwords(work['title'])[:4]
            if len(w) >= 3 and (' ' + ' '.join(w) + ' ') in (' ' + ' '.join(longwords(s)) + ' ') and ent['year'] in s:
                why.append('TITLE AND YEAR')
        if not why:
            continue
        if row:
            kind, g = grade_of(cells(s)[-1])
        else:
            kind, g = None, None
            for k2 in range(j - 1, max(0, j - 4), -1):
                kind, g = grade_of(B[k2 - 1])
                if g:
                    break
        out[j] = dict(line=j, why=why, kind=kind, grade=g, text=s)
    return [out[k] for k in sorted(out)]


def pin_for(ent, work, pins=PINS):
    for p in pins:
        if work['id'] and work['id'] in p['ids']:
            return p
        if p['names'] and not work['id'] and ent['year'] == p['names'][1] and set(p['names'][0]) <= set(ent['last']):
            return p
    return None


def details_of(pin, e):
    ne = norm(e)
    return [(f, v, 'AGREES' if norm(v) in ne else 'NOT IN THE ENTRY AS THE SOURCE GIVES IT') for f, v in pin['details']]


def verify_pin(pin, show):
    """the reasons a pin does not hold at the relay's HEAD, none where it holds."""
    why = []
    for path, tag, sha, tf in pin['json']:
        txt = show(path)
        src = None
        if txt:
            d = json.loads(txt).get('sources')
            src = d.get(tag) if isinstance(d, dict) else next((x for x in d or [] if x.get('tag') == tag), None)
        if not src:
            why.append('%s: no source %s' % (path, tag))
            continue
        if src.get('sha256') != sha:
            why.append('%s %s: sha256 %s, not %s' % (path, tag, (src.get('sha256') or '')[:16], sha[:16]))
        if src.get('text_file') != tf:
            why.append('%s %s: text file %s, not %s' % (path, tag, src.get('text_file'), tf))
    for path, a, b, needles in pin['checks']:
        txt = show(path)
        if txt is None:
            why.append('%s not at the relay`s HEAD' % path)
            continue
        seg = ' '.join(txt.split(NL)[a - 1:b])
        for n in needles:
            if n not in seg:
                why.append('%s :%d-:%d lacks "%s"' % (path, a, b, n[:60]))
    return why


def manifests(read):
    """Mathlib's revision at each act tag, by read(kernel, tag) returning the manifest's text or None."""
    out = []
    for kern, tag in TAGS:
        txt = read(kern, tag)
        rev = None
        if txt:
            for p in json.loads(txt).get('packages', []):
                if (p.get('name') or '').lower() == 'mathlib':
                    rev = p.get('rev')
        out.append((kern, tag, rev))
    return out


def kernel_manifest(kern, tag):
    r = subprocess.run(['git', '-C', ROOT_KERNELS + kern, 'show', tag + ':lake-manifest.json'], capture_output=True)
    return r.stdout.decode('utf-8', 'replace') if r.returncode == 0 else None


ROOT_KERNELS = 'D:/'


def outcome_of(ent, B, pins_ok, revs):
    """each work's outcome, its pin or rows; the entry's outcome the weakest of its works'."""
    works = []
    for w in ent['works']:
        p = pin_for(ent, w)
        rows = bib_rows(B, ent, w) if not ent['mathlib'] else []
        if ent['mathlib']:
            oc = 'PINNED BY ITS REVISION' if revs and all(r for _k, _t, r in revs) else 'NOT READ'
        elif p and p['key'] in pins_ok:
            oc = 'READ AT ITS SOURCE'
        else:
            kinds = set(r['kind'] for r in rows)
            oc = ('READ AT CONTENT, BY THE BIBLIOGRAPHY' if 'pos' in kinds else
                  'READ IN A TRANSLATION, BY THE BIBLIOGRAPHY' if 'trans' in kinds else 'NOT READ')
        kinds = set(r['kind'] for r in rows if r['kind'])
        works.append(dict(id=w['id'], ver=w['ver'], title=w['title'], outcome=oc, pin=p['key'] if p else None,
                          rows=rows, disagree=bool(kinds & {'pos', 'trans'} and 'neg' in kinds)))
    oc = min((w['outcome'] for w in works), key=OUTCOMES.index)
    return oc, works


def id_year(i):
    """the year an arXiv id carries: YYMM.NNNNN, or math/YYMMNNN, YY from 90 read as 19YY."""
    m = re.match(r'^(?:[a-z\-]+/)?(\d\d)(\d\d)', i or '')
    if not m:
        return None
    return ('19' if int(m.group(1)) >= 90 else '20') + m.group(1)


def said_of(line_no, e, p, lines, all_last):
    """the edition's lines on where a source was read, kept to the entry's own work: a sentence naming a year names the entry's year (its
    id's year where the entry gives none), and a sentence naming a surname of another entry names one the entry carries; the entry's own
    line kept whole. The kind read again from what is kept, in the gate's order."""
    y = p['year'] or next((id_year(i) for i in p['ids'] if id_year(i)), None)
    keep = []
    for i, s in lines:
        if i != line_no:
            ys = G.YEAR_RX.findall(ID_RX.sub(' ', s))
            if ys and (not y or y not in ys):
                continue
            if any(re.search(r'(?<!\w)%s(?!\w)' % re.escape(x), s) and not re.search(r'(?<!\w)%s(?!\w)' % re.escape(x), e)
                   for x in all_last if x):
                continue
        keep.append((i, s))
    words = ' '.join(s for _i, s in keep)
    if not keep:
        kind = 'NO LINE SAYS WHERE IT WAS READ'
    elif re.search(r'\babstract\b', words, re.I) and not G.PART_RX.search(words):
        kind = 'READ AT AN ABSTRACT: DOES NOT PASS'
    elif re.search(r'\babstract\b', words, re.I):
        kind = 'READ AT AN ABSTRACT AND A PART NAMED BESIDE IT: FOR THE READ'
    elif re.search(r'cited through|through [A-Z]', words):
        kind = 'CITED THROUGH A PAPER READ'
    elif re.search(r'not read', words, re.I):
        kind = 'NOT READ'
    else:
        kind = 'A LINE SAYS WHERE IT WAS READ'
    return kind, keep


def two_counts(L):
    refs = G.ref_lines(L)
    first = [i for i in sorted(refs) if PM.is_entry(L[i - 1])]
    second = [i for i in sorted(refs) if L[i - 1].startswith('- ')]
    return first, second


# ================================================================================ THE SECOND METHOD
def grep(args):
    r = subprocess.run(['git', '-C', RELAY, 'grep', '-n', '-I'] + args, capture_output=True)
    out = []
    for l in r.stdout.decode('utf-8', 'replace').split(NL):
        if l.count(':') < 2:
            continue
        f, n, s = l.split(':', 2)
        if f in SKIP:
            continue
        out.append((f, int(n), s))
    return out, r.returncode


PROG_RX = re.compile(r'claude|chatgpt|openai|anthropic|gemini|copilot|gpt', re.I)


def shown(f):
    """a path as the bank prints it: a file whose name carries a program's name ((R385)'s N5, the amendment row 4 (3)) printed by its
    folder alone."""
    d, _s, b = f.rpartition('/')
    return '%s/<a file whose name carries a program`s name>' % d if PROG_RX.search(b) else f


def second_method(ents):
    ids = sorted(set(i for e in ents for i in e['ids']))
    surs = sorted(set(s for e in ents for s in e['last'] if s and s != 'Mathlib'))
    hid, rc1 = grep(sum((['-e', i] for i in ids), ['-F']) + ['--', 'data', 'reports', 'tools']) if ids else ([], 0)
    hsur, rc2 = grep(['-w', '-E', '-e', '|'.join(re.escape(s) for s in surs), '--and', '-e', 'sha256', '--', 'data', 'reports'])
    per = []
    for e in ents:
        a = {}
        for i in e['ids']:
            a[i] = ['%s :%d' % (shown(f), n) for f, n, s in hid if i in s]
        rx = [re.compile(r'\b%s\b' % re.escape(s)) for s in e['last'] if s]
        b = ['%s :%d' % (shown(f), n) for f, n, s in hsur if any(x.search(s) for x in rx) and (not e['year'] or e['year'] in s)]
        per.append(dict(ids=a, pins=b))
    return per, dict(id_lines=len(hid), id_exit=rc1, sur_lines=len(hsur), sur_exit=rc2, ids=len(ids), surnames=len(surs))


# ================================================================================ THE BANK
def edition(key, E):
    import b775_worklist as W
    row = E[key]
    r = subprocess.run(['git', '-C', W.PP, 'show', 'HEAD:' + row['new_path']], capture_output=True)
    raw = r.stdout if r.returncode == 0 else b''
    h = hashlib.sha256(raw).hexdigest()
    return row, raw.decode('utf-8', 'replace'), h, len(raw)


def bank(write):
    E = json.load(io.open(os.path.join(RELAY, *EJSON.split('/')), encoding='utf-8'))['rows']
    bib = G.pp_bibliography()
    if bib is None:
        print('REFUSED: BIBLIOGRAPHY.md not read at the papers` HEAD')
        return 2
    B = bib.split(NL)
    refused = []
    pin_why = {p['key']: verify_pin(p, relay_show) for p in PINS}
    pins_ok = set(k for k, w in pin_why.items() if not w)
    for k, w in pin_why.items():
        refused += ['THE PIN %s: %s' % (k, x) for x in w]
    revs = manifests(kernel_manifest)
    eds, allents = [], []
    for key in KEYS:
        row, text, h, n = edition(key, E)
        L = text.split(NL)
        first, second = two_counts(L)
        if h != row['edition']['sha256']:
            refused.append('%s: the edition at HEAD %s, its bank %s' % (key, h[:16], row['edition']['sha256'][:16]))
        if first != second:
            refused.append('%s: entries %d, by the second count %d, DIFFER' % (key, len(first), len(second)))
        said = {x['line']: x for x in G.line_c(text)['entries']}
        all_last = sorted(set(x for i in first for x in parse_entry(entry_text(L[i - 1]))['last']))
        ents = []
        for i in first:
            e = entry_text(L[i - 1])
            p = parse_entry(e)
            oc, works = outcome_of(p, B, pins_ok, revs)
            dets = []
            for w in works:
                pin = next((x for x in PINS if x['key'] == w['pin']), None)
                if pin and w['outcome'] == 'READ AT ITS SOURCE':
                    dets += details_of(pin, e)
            s = said.get(i, {})
            skind, slines = said_of(i, e, p, s.get('lines', []), all_last)
            ents.append(dict(line=i, entry=e, names=p['names'], last=p['last'], year=p['year'], ids=p['ids'], outcome=oc, works=works,
                             details=dets, edition_says=skind if s else None, edition_lines=slines[:3],
                             gate_says=s.get('kind'), mark_wanted=(oc == 'NOT READ')))
        eds.append(dict(key=key, path=row['new_path'], sha256=h, bytes=n, bank_sha256=row['edition']['sha256'], first=len(first),
                        second=len(second), entries=ents))
        allents += ents
    per, gstat = second_method(allents)
    for e, s in zip(allents, per):
        e['second'] = s
    rep = report(eds, pin_why, revs, gstat, refused)
    print(rep)
    if refused:
        print('REFUSED: nothing written')
        return 1
    if write:
        ids = G.live_ids()
        js = json.dumps(dict(act='b775', at=utc(), rule=__doc__.split('THE RULE, ')[1].split(NL + '"""')[0][:4000], editions=eds,
                             pins=[dict(key=p['key'], locator=p['locator'], verified=not pin_why[p['key']]) for p in PINS],
                             mathlib=[dict(kernel=k, tag=t, rev=r) for k, t, r in revs], second_method=gstat),
                        ensure_ascii=False, indent=1) + NL
        hits = sorted(set(G.needles_in(rep, ids) + G.needles_in(js, ids)))
        if hits:
            print('REFUSED: the needles %s stand in the bank; nothing written' % hits)
            return 1
        for p, s in ((OUT_TXT, rep), (OUT_JSON, js)):
            with io.open(os.path.join(RELAY, *p.split('/')), 'w', encoding='utf-8', newline='\n') as fh:
                fh.write(s)
        print('WRITTEN: %s (%d lines), %s' % (OUT_TXT, rep.count(NL), OUT_JSON))
    return 0


def report(eds, pin_why, revs, gstat, refused):
    W = ['b775 -- (R385)(4)(f) THE LITERATURE BANK FOR TEXTS [10], [11] AND [13], by tools/b775_litbank.py at %s' % utc(),
         '### the rule: data/b775_put_12.json`s question as the author`s word of data/b775_author_words_preseal.txt :63-:69 takes it; '
         'nothing fetched; BIBLIOGRAPHY.md read at the papers` HEAD, the pins at the relay`s HEAD', '',
         '## THE PINS, each read at the relay`s HEAD']
    for p in PINS:
        W.append('  %s: %s ; %s' % (p['key'], 'VERIFIED' if not pin_why[p['key']] else 'NOT VERIFIED: ' + ' ; '.join(pin_why[p['key']]),
                                     p['locator']))
    W.append('  Mathlib: %s' % ' ; '.join('%s %s %s' % (k, t, (r or 'NOT READ')[:8]) for k, t, r in revs))
    counts = {}
    for d in eds:
        W += ['', '## %s %s at the papers` HEAD: %d bytes, %s, %s ; ENTRIES %d, BY THE SECOND COUNT %d, %s' % (
            d['key'], d['path'], d['bytes'], d['sha256'][:16], 'EQUAL TO ITS BANK' if d['sha256'] == d['bank_sha256'] else 'DIFFERS',
            d['first'], d['second'], 'EQUAL' if d['first'] == d['second'] else 'DIFFER')]
        for e in d['entries']:
            counts[e['outcome']] = counts.get(e['outcome'], 0) + 1
            W.append('  :%d %s | %s' % (e['line'], e['outcome'], e['entry'][:200]))
            W.append('      authors %s ; year %s ; ids %s' % (', '.join(e['last']) or 'none', e['year'] or 'none', ', '.join(e['ids']) or 'none'))
            for w in e['works']:
                if len(e['works']) > 1:
                    W.append('      the work %s: %s' % (w['id'], w['outcome']))
                if w['pin']:
                    W.append('      the pin: %s' % w['pin'])
                for r in w['rows']:
                    W.append('      BIBLIOGRAPHY.md :%d by %s: %s | %s' % (r['line'], '+'.join(r['why']), r['grade'] or 'NO GRADE WORD',
                                                                         r['text'][:200]))
                if not w['rows'] and not w['pin'] and e['outcome'] != 'PINNED BY ITS REVISION':
                    W.append('      BIBLIOGRAPHY.md: NO ROW')
                if w['disagree']:
                    W.append('      THE ROWS DISAGREE, for the read')
            for f, v, how in e['details']:
                W.append('      detail %s %s: %s' % (f, v, how))
            W.append('      the edition says: %s%s' % (e['edition_says'] or 'nothing', ''.join(' | :%d %s' % (a, b[:120]) for a, b in e['edition_lines'])))
            s = e.get('second') or {}
            W.append('      the second method: %s ; a surname beside the year and a sha256 in %d lines %s' % (
                ' ; '.join('%s in %d lines %s' % (i, len(v), v[:4]) for i, v in s.get('ids', {}).items()) or 'no id',
                len(s.get('pins', [])), s.get('pins', [])[:4]))
    W += ['', '## FOR THE CLOSING: EACH REFERENCE PRINTED NOT READ, FOR THE AUTHOR`S FETCH']
    nr = 0
    for d in eds:
        for e in d['entries']:
            if e['outcome'] == 'NOT READ':
                nr += 1
                g = sorted(set(r['grade'] or 'NO GRADE WORD' for w in e['works'] for r in w['rows'])) or ['NO ROW']
                W.append('  %s :%d %s [the bibliography: %s]' % (d['key'], e['line'], e['entry'][:170], ', '.join(g)))
    W += ['', '## NOT MARKED, AND LISTED FOR THE CLOSING: READ IN A TRANSLATION OR PINNED BY A REVISION']
    W += ['  %s :%d %s | %s' % (d['key'], e['line'], e['outcome'], e['entry'][:150]) for d in eds for e in d['entries']
          if e['outcome'] in ('READ IN A TRANSLATION, BY THE BIBLIOGRAPHY', 'PINNED BY ITS REVISION')] or ['  none']
    W += ['', '## DETAILS THE SOURCE GIVES AND THE ENTRY DOES NOT, PRINTED AND NOT APPLIED']
    dd = ['  %s :%d %s %s: %s' % (d['key'], e['line'], f, v, how) for d in eds for e in d['entries'] for f, v, how in e['details']
          if how != 'AGREES']
    W += dd or ['  none']
    W += ['', '## THE EDITION SAYS A SOURCE WAS READ AND THE RECORD PINS NO READ OF IT, for the author`s read']
    said = ['  %s :%d %s | %s' % (d['key'], e['line'], e['edition_says'], e['entry'][:150]) for d in eds for e in d['entries']
            if e['outcome'] == 'NOT READ' and e['edition_says'] and e['edition_says'] not in (
                'NO LINE SAYS WHERE IT WAS READ', 'NOT READ', 'NO AUTHOR READ IN THE ENTRY', 'TITLES IN ITALICS, NO AUTHOR NAMED')]
    W += said or ['  none']
    W += ['', '## THE SECOND METHOD FOR THE HAND READ: AN ENTRY PRINTED NOT READ WITH A LINE NAMING ITS SURNAME, ITS YEAR AND A SHA256']
    hr = ['  %s :%d %s' % (d['key'], e['line'], e['second']['pins'][:6]) for d in eds for e in d['entries']
          if e['outcome'] == 'NOT READ' and e['second']['pins']]
    W += hr or ['  none']
    W.append('  the greps: ids %d in %d lines (exit %d) ; surnames %d beside a sha256 in %d lines (exit %d)' % (
        gstat['ids'], gstat['id_lines'], gstat['id_exit'], gstat['surnames'], gstat['sur_lines'], gstat['sur_exit']))
    for x in refused:
        W.append('REFUSED: %s' % x)
    n = sum(len(d['entries']) for d in eds)
    W += ['', '### ### **THE LITERATURE BANK: EDITIONS %d OF 3 EQUAL TO THEIR BANK ; ENTRIES %d (%s), BY THE SECOND COUNT %s ; %s ; PINS '
          'VERIFIED %d OF %d ; MATHLIB %s ; DETAILS NOT IN THE ENTRY %d, NOT APPLIED ; THE EDITION SAYS READ AND THE RECORD PINS NONE %d ; '
          'NOT READ WITH LINES FOR THE HAND READ %d ; %s.**' % (
              sum(1 for d in eds if d['sha256'] == d['bank_sha256']), n, ', '.join('%s %d' % (d['key'], d['first']) for d in eds),
              'EQUAL' if all(d['first'] == d['second'] for d in eds) else 'DIFFER',
              ' ; '.join('%s %d' % (o, counts.get(o, 0)) for o in reversed(OUTCOMES)),
              sum(1 for k in pin_why if not pin_why[k]), len(PINS), 'PINNED AT THE THREE TAGS' if all(r for _k, _t, r in revs) else 'NOT READ',
              len(dd), len(said), len(hr), 'REFUSED' if refused else 'AS READ')]
    return NL.join(W) + NL


# ================================================================================ THE MARKS, (4)(f) AND THE AUTHOR'S WORD ON QUESTION 12
def stmt_rows(L):
    """the rows of each table under a heading 'Statements with no Lean statement', its header row apart."""
    out, at = [], False
    for i, l in enumerate(L, 1):
        if PM.HEAD_RX.match(l):
            at = bool(STMT_RX.match(l))
            continue
        if at and l.startswith('|') and not re.match(r'^\|\s*:?-', l):
            parts = re.split(r'(?<!\\)\|', l)
            if len(parts) == 4 and not (parts[1].strip() == 'Claim' and parts[2].strip() == 'Where it stands'):
                out.append(i)
    return out


def display(p):
    n = p['names']
    s = n[0] if len(n) == 1 else (' and '.join(n) if len(n) == 2 else ', '.join(n[:-1]) + ' and ' + n[-1])
    return s + (' ' + p['year'] if p['year'] else '')


def join_works(ds):
    """works named in one clause: two by 'and' where neither carries an 'and' of its own, else by commas with ', and' before the last."""
    if len(ds) == 1:
        return ds[0]
    if len(ds) == 2 and not any(' and ' in d for d in ds):
        return ds[0] + ' and ' + ds[1]
    return ', '.join(ds[:-1]) + ', and ' + ds[-1]


def row_match(cell, p, uniq):
    """how a row's second cell names an entry's work: BY NAME AND YEAR; BY NAME, THE ONLY ENTRY OF THAT NAME (the cell naming no year);
    AMBIGUOUS (the names, no year, another entry of the name); None."""
    if not p['last'] or not all(re.search(r'(?<!\w)%s(?!\w)' % re.escape(x), cell) for x in p['last']):
        return None
    ys = G.YEAR_RX.findall(ID_RX.sub(' ', cell))
    if p['year'] and p['year'] in ys:
        return 'BY NAME AND YEAR'
    if not ys:
        return 'BY NAME, THE ONLY ENTRY OF THAT NAME' if uniq else 'AMBIGUOUS'
    return None


def plan_marks(L, nr, everyone, rows_on):
    """the changes for one edition: each NOT READ entry's line takes MARK_TAIL; where rows_on, each statements row whose second cell names
    one or more NOT READ works takes one clause naming them, a cell that already says 'not read' standing as it is. nr: (line, parsed) of
    the NOT READ entries; everyone: the parsed entries of the edition, for a name's uniqueness."""
    changes, stands, amb, refused = [], [], [], []
    for i, p in nr:
        old = L[i - 1]
        if old != old.rstrip():
            refused.append(':%d the entry carries trailing whitespace, which the mark would move' % i)
            continue
        if not old.endswith('.'):
            refused.append(':%d the entry does not end with a full stop' % i)
            continue
        tail = MARK_TAIL2 if len(p['works']) > 1 else MARK_TAIL
        changes.append(dict(line=i, kind='REFERENCE', old=old, new=old + tail, insert=tail))
    if rows_on:
        for i in stmt_rows(L):
            parts = re.split(r'(?<!\\)\|', L[i - 1])
            cell = parts[2]
            hits = []
            for _j, p in nr:
                uniq = sum(1 for q in everyone if p['last'] and q['last'] and q['last'][0] == p['last'][0]) == 1
                m = row_match(cell, p, uniq)
                if m == 'AMBIGUOUS':
                    amb.append(dict(line=i, work=display(p), cell=cell.strip()))
                elif m:
                    hits.append((p, m))
            if not hits:
                continue
            if re.search(r'not read', cell, re.I):
                stands.append(dict(line=i, works=[display(p) for p, _m in hits], cell=cell.strip()))
                continue
            names = join_works([display(p) for p, _m in hits])
            ins = '; %s not read at %s for this edition' % (names, 'its source' if len(hits) == 1 else 'their sources')
            new = '|'.join([parts[0], parts[1], parts[2].rstrip() + ins + ' ', parts[3]])
            changes.append(dict(line=i, kind='ROW', old=L[i - 1], new=new, insert=ins, how=[m for _p, m in hits]))
    return changes, stands, amb, refused


def check_only(L, L2, changes):
    """every other byte as written: the same count of lines, each line not changed equal, each changed line its old with its insert and
    nothing else."""
    why = []
    if len(L) != len(L2):
        why.append('lines %d against %d' % (len(L2), len(L)))
        return why
    at = {c['line']: c for c in changes}
    for i, (a, b) in enumerate(zip(L, L2), 1):
        if i in at:
            ins = at[i]['insert']
            k = next((j for j in range(len(a)) if j >= len(b) or a[j] != b[j]), len(a))
            if not (len(b) == len(a) + len(ins) and b[k:k + len(ins)] == ins and b[k + len(ins):] == a[k:]):
                why.append(':%d changed beyond its insert' % i)
        elif a != b:
            why.append(':%d changed and not named' % i)
    return why


def papers_status(PP):
    import b775_lines as LN
    r = subprocess.run(['git', '-C', PP, 'status', '--porcelain', '--untracked-files=all'], capture_output=True)
    dirty = [l for l in r.stdout.decode('utf-8', 'replace').split(NL) if l.strip()]
    standing = [l for l in dirty if l.startswith('?? ') and LN.STANDING_UNTRACKED.get(l[3:].strip()) == LN.standing_sha(l[3:].strip())]
    return [l for l in dirty if l not in standing], len(standing), len(LN.STANDING_UNTRACKED)


def marks(write):
    import b775_worklist as W
    PP = W.PP
    lbj = os.path.join(RELAY, *OUT_JSON.split('/'))
    LB = json.load(io.open(lbj, encoding='utf-8'))
    refused = []
    if relay_show(OUT_JSON) != io.open(lbj, encoding='utf-8').read():
        refused.append('the bank %s is not committed as it stands' % OUT_JSON)
    E = json.load(io.open(os.path.join(RELAY, *EJSON.split('/')), encoding='utf-8'))['rows']
    rest, nst, want = papers_status(PP)
    if nst != want or rest:
        refused.append('the papers` tree: the standing files %d of %d, other entries %d' % (nst, want, len(rest)))
    plans = []
    for d in LB['editions']:
        key, path = d['key'], d['path']
        row = E[key]
        f = os.path.join(PP, *path.split('/'))
        if not os.path.isfile(f):
            refused.append('%s: %s not in the papers` working tree' % (key, path))
            continue
        raw = open(f, 'rb').read()
        h = hashlib.sha256(raw).hexdigest()
        hr = subprocess.run(['git', '-C', PP, 'show', 'HEAD:' + path], capture_output=True).stdout
        if h != row['edition']['sha256'] or h != d['sha256'] or hashlib.sha256(hr).hexdigest() != h:
            refused.append('%s: the working file %s, HEAD %s, its bank %s' % (key, h[:16], hashlib.sha256(hr).hexdigest()[:16],
                                                                              row['edition']['sha256'][:16]))
            continue
        text = raw.decode('utf-8')
        L = text.split(NL)
        if any(l.endswith('\r') for l in L):
            refused.append('%s: carriage returns in the file' % key)
            continue
        everyone = [parse_entry(e['entry']) for e in d['entries']]
        nr = []
        for e in d['entries']:
            if e['outcome'] == 'NOT READ':
                if entry_text(L[e['line'] - 1]) != e['entry']:
                    refused.append('%s :%d the line is not the banked entry' % (key, e['line']))
                    continue
                nr.append((e['line'], parse_entry(e['entry'])))
        changes, stands, amb, ref = plan_marks(L, nr, everyone, key in ROWS_MARKED)
        refused += ['%s %s' % (key, x) for x in ref]
        L2 = list(L)
        for c in changes:
            L2[c['line'] - 1] = c['new']
        why = check_only(L, L2, changes)
        refused += ['%s %s' % (key, x) for x in why]
        text2 = NL.join(L2)
        ids = G.live_ids()
        if sorted(G.needles_in(text2, ids)) != sorted(G.needles_in(text, ids)):
            refused.append('%s: a needle the edition did not carry' % key)
        b2 = text2.encode('utf-8')
        plans.append(dict(key=key, path=path, f=f, first=dict(lines=len(L) - (1 if text.endswith(NL) else 0), bytes=len(raw), sha256=h),
                          marked=dict(lines=len(L2) - (1 if text2.endswith(NL) else 0), bytes=len(b2), sha256=hashlib.sha256(b2).hexdigest()),
                          changes=changes, stands=stands, ambiguous=amb, b2=b2))
    W2 = ['b775 -- (R385)(4)(f) THE MARKS ON TEXTS [10], [11] AND [13] FROM THE LITERATURE BANK, by tools/b775_litbank.py marks at %s' % utc(),
          '### the author`s word on question 12 (data/b775_author_words_preseal.txt :63-:69): each reference printed NOT READ marked so as the '
          'texts order, text [10]`s line kept with its mark, texts [11] and [13] each statements row naming it saying so too; every other '
          'byte as written; the bank read: %s (committed)' % OUT_JSON,
          '### the reference`s mark: "%s" ; a row`s: "; <the work> not read at its source for this edition"' % MARK_TAIL.strip()]
    for p in plans:
        W2 += ['', '## %s %s: the first %d lines, %d bytes, %s ; marked %d lines, %d bytes, %s ; REFERENCES %d, ROWS %d, ROWS STANDING %d, '
               'AMBIGUOUS %d' % (p['key'], p['path'], p['first']['lines'], p['first']['bytes'], p['first']['sha256'][:16],
                                 p['marked']['lines'], p['marked']['bytes'], p['marked']['sha256'][:16],
                                 sum(1 for c in p['changes'] if c['kind'] == 'REFERENCE'), sum(1 for c in p['changes'] if c['kind'] == 'ROW'),
                                 len(p['stands']), len(p['ambiguous']))]
        for c in p['changes']:
            W2.append('  :%d %s%s | %s' % (c['line'], c['kind'], (' ' + ', '.join(c['how'])) if c.get('how') else '', c['new'][-230:]))
        for s in p['stands']:
            W2.append('  :%d ROW STANDS, IT SAYS NOT READ ALREADY: %s | %s' % (s['line'], ', '.join(s['works']), s['cell'][:200]))
        for a in p['ambiguous']:
            W2.append('  :%d AMBIGUOUS, NOT MARKED, FOR THE CLOSING: %s | %s' % (a['line'], a['work'], a['cell'][:200]))
    for x in refused:
        W2.append('REFUSED: %s' % x)
    nref = sum(1 for p in plans for c in p['changes'] if c['kind'] == 'REFERENCE')
    nrow = sum(1 for p in plans for c in p['changes'] if c['kind'] == 'ROW')
    verdict = '### ### **THE MARKS: EDITIONS %d OF 3 ; REFERENCES MARKED %d ; ROWS MARKED %d ; ROWS STANDING %d ; AMBIGUOUS %d ; EVERY OTHER BYTE AS WRITTEN %s ; %s.**' % (
        len(plans), nref, nrow, sum(len(p['stands']) for p in plans), sum(len(p['ambiguous']) for p in plans),
        'HOLDS' if not any('changed' in x for x in refused) else 'DOES NOT HOLD', 'REFUSED' if refused else ('WRITTEN' if write else 'DRY, NOTHING WRITTEN'))
    if refused or not write:
        print(NL.join(W2 + ['', verdict]))
        return 1 if refused else 0
    for p in plans:
        with open(p['f'], 'wb') as fh:
            fh.write(p['b2'])
        back = hashlib.sha256(open(p['f'], 'rb').read()).hexdigest()
        p['read_back'] = back == p['marked']['sha256']
        W2.append('  %s READ BACK %s' % (p['key'], 'EQUAL' if p['read_back'] else 'DIFFERS: ' + back[:16]))
    rest, nst, want = papers_status(PP)
    ok_tree = nst == want and sorted(rest) == sorted(' M ' + p['path'] for p in plans)
    W2.append('  the papers` tree after: the standing files %d of %d ; the three editions modified and nothing else: %s' % (nst, want, ok_tree))
    verdict = verdict.replace('WRITTEN.**', 'WRITTEN, READ BACK %s, THE TREE %s.**' % (
        'EQUAL' if all(p['read_back'] for p in plans) else 'DIFFERS', 'AS WANTED' if ok_tree else 'NOT AS WANTED'))
    rep = NL.join(W2 + ['', verdict]) + NL
    js = json.dumps(dict(act='b775', at=utc(), bank=OUT_JSON, mark=MARK_TAIL.strip(), editions=[
        dict(key=p['key'], path=p['path'], first=p['first'], marked=p['marked'], read_back=p['read_back'],
             changes=[dict(line=c['line'], kind=c['kind'], insert=c['insert'], how=c.get('how')) for c in p['changes']],
             stands=p['stands'], ambiguous=p['ambiguous']) for p in plans], tree_after=ok_tree), ensure_ascii=False, indent=1) + NL
    ids = G.live_ids()
    if G.needles_in(rep, ids) or G.needles_in(js, ids):
        print(rep)
        print('REFUSED: a needle stands in the marks` bank; the editions are written, the bank is not')
        return 1
    for pth, s in ((MARKS_TXT, rep), (MARKS_JSON, js)):
        with io.open(os.path.join(RELAY, *pth.split('/')), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(s)
    print(rep)
    print('WRITTEN: %s, %s' % (MARKS_TXT, MARKS_JSON))
    return 0 if all(p['read_back'] for p in plans) and ok_tree else 1


# ================================================================================ THE CONTROLS
def controls():
    res = []

    def want(name, got, wanted):
        ok = got == wanted
        res.append(ok)
        print('  (%d) %s: %s%s' % (len(res), name, 'AS WANTED' if ok else 'NOT AS WANTED', '' if ok else ' -- got %r, wanted %r' % (got, wanted)))

    p = parse_entry('C.-J. de la Vall\u00e9e Poussin, *Recherches analytiques*, Ann. Soc. Sci. Bruxelles 20 (1896), 183\u2013256.')
    want('authors with particles and hyphened initials; the year in parentheses', (p['names'], p['last'], p['year']),
         (['de la Vall\u00e9e Poussin'], ['Poussin'], '1896'))
    p = parse_entry('S. Omar, R. Ouni and K. Mazhouda, *On the zeros of Dirichlet L-functions*, arXiv:1507.03431.')
    want('three authors by commas and "and"; no year; the id read', (p['last'], p['year'], p['ids']), (['Omar', 'Ouni', 'Mazhouda'], None, ['1507.03431']))
    p = parse_entry('A. Connes and C. Consani, *Weil positivity and trace formula, the archimedean place*, arXiv:2006.13771.')
    want('an arXiv id read as no year (2006 struck with the id)', (p['year'], p['ids']), (None, ['2006.13771']))
    p = parse_entry('J. C. Lagarias, *Li coefficients for automorphic L-functions*, arXiv:math/0404394 (version of May 2005).')
    want('a year inside a parenthesis of words', p['year'], '2005')

    BL = ['| key | work | grade |', '|:--|:--|:--|',
          '| `BombieriLagarias1999` | Bombieri and Lagarias, *Complements to Li\u2019s Criterion for the Riemann Hypothesis*, J. Number Theory **77** '
          '(1999), 274\u2013287 | `NAVIGATOR-SUPPLIED` \u2014 NOT READ AT CONTENT HERE |',
          '| `Weil1952` | A. Weil, *Sur les "formules explicites" de la th\u00e9orie des nombres premiers* | `TRANSLATION-AT-CONTENT`, transcribed |',
          '| `Ostrowski1916` \u00b7 `Tate1950` \u00b7 `DavenportHeilbronn1936` | the classical component theorems | `STANDARD-AT-TEXT`, all named |',
          '| `1204.6297` | Y. Lee, *On the Zeros of Epstein Zeta Functions*, arXiv:1204.6297v1 (2012) | `READ-AT-CONTENT` \u2014 read in full |',
          '', '**`TITLE-UNVERIFIED` \u2014 cited in the corpus, title NOT established at content here.**', '',
          '`0704.2030` \u00b7 `0709.2801` \u00b7 `0906.3146`',
          '| `X2000` | Somebody, *A title of words here*, (2000) | NOT READ AT CONTENT HERE; READ-AT-CONTENT elsewhere |']

    def oc(e, pins_ok=(), revs=None):
        return outcome_of(parse_entry(e), BL, set(pins_ok), revs)

    o, w = oc('J. C. Lagarias, *On a positivity property of the Riemann \u03be-function*, Acta Arith. 89 (1999), 217\u2013234.')
    want('the false pair refused: Lagarias 1999 alone takes no row of Bombieri and Lagarias 1999', (o, [r['line'] for r in w[0]['rows']]), ('NOT READ', []))
    o, w = oc('E. Bombieri and J. C. Lagarias, *Complements to Li\'s criterion for the Riemann hypothesis*, J. Number Theory 77 (1999), 274\u2013287.')
    want('Bombieri and Lagarias 1999 by its key and title: NOT READ, NAVIGATOR-SUPPLIED', (o, [(r['line'], r['grade'], r['why']) for r in w[0]['rows']]),
         ('NOT READ', [(3, 'NAVIGATOR-SUPPLIED', ['KEY', 'TITLE AND YEAR'])]))
    o, w = oc('A. Weil, *Sur les formules explicites de la th\u00e9orie des nombres*, Izv. Akad. Nauk SSSR Ser. Mat. 36 (1972).')
    want('Weil 1972 takes no row of Weil 1952 (title words, another year)', (o, w[0]['rows']), ('NOT READ', []))
    o, w = oc('A. Weil, *Sur les \u201cformules explicites\u201d de la th\u00e9orie des nombres premiers*, Meddelanden (1952), 252\u2013265.')
    want('Weil 1952 read in a translation by its row', (o, [r['line'] for r in w[0]['rows']]), ('READ IN A TRANSLATION, BY THE BIBLIOGRAPHY', [4]))
    o, w = oc('H. Davenport and H. Heilbronn, *On the zeros of certain Dirichlet series*, J. London Math. Soc. 11 (1936), 181\u2013185.')
    want('a key in a cell of several keys: NOT READ, STANDARD-AT-TEXT', (o, [r['grade'] for r in w[0]['rows']]), ('NOT READ', ['STANDARD-AT-TEXT']))
    o, w = oc('Y. Lee, *On the zeros of Epstein zeta functions*, arXiv:1204.6297 (2012).')
    want('a READ-AT-CONTENT row', o, 'READ AT CONTENT, BY THE BIBLIOGRAPHY')
    o, w = oc('J. Borger, *\u039b-rings and the field with one element*, arXiv:0906.3146.')
    want('an id in a list of keys, its grade from the line above', (o, [(r['line'], r['grade']) for r in w[0]['rows']]),
         ('NOT READ', [(10, 'TITLE-UNVERIFIED')]))
    want('NOT READ AT CONTENT is no positive grade', grade_of('NOT READ AT CONTENT HERE; READ-AT-CONTENT elsewhere'), ('neg', 'NOT READ AT CONTENT'))
    PV = (dict(key='V', ids=('math/0506326',), names=None, json=(), checks=(), locator='', details=(('pages', '53-63'),)),
          dict(key='PT', ids=(), names=(('Platt', 'Trudgian'), '2021'), json=(), checks=(), locator='', details=()))
    e1 = parse_entry('A. Voros, *Sharpenings*, Math. Phys. Anal. Geom. 9 (2006), 53; arXiv:math/0506326v2.')
    e2 = parse_entry('A. Voros, *Sharpenings*, arXiv:math/0506327.')
    e3 = parse_entry('D. J. Platt and T. S. Trudgian, *The Riemann hypothesis is true up to 3\u00b710\u00b9\u00b2*, Bull. London Math. Soc. 53 (2021).')
    e4 = parse_entry('T. S. Trudgian, *Another*, Math. 53 (2021).')
    want('a pin by its id with a version; an id one digit off takes none; a pin by both names and the year; one name alone takes none',
         [(pin_for(e, e['works'][0], PV) or {}).get('key') for e in (e1, e2, e3, e4)], ['V', None, 'PT', None])
    want('a detail the entry gives otherwise, and one it gives', [x[2] for x in details_of(PV[0], 'Geom. 9 (2006), 53; x')] +
         [x[2] for x in details_of(PV[0], 'Geom. 9 (2006), 53\u201363; x')], ['NOT IN THE ENTRY AS THE SOURCE GIVES IT', 'AGREES'])
    files = {'a.txt': 'line one\nthe sha256 abcdef01 of 12 bytes\nTitle Words Here', 'b.json': json.dumps(dict(sources=[dict(tag='S1', sha256='ff', text_file='t.txt')]))}
    pin = dict(key='K', json=(('b.json', 'S1', 'ff', 't.txt'),), checks=(('a.txt', 2, 3, ('abcdef01', 'Title Words')),))
    want('a pin that holds', verify_pin(pin, files.get), [])
    pin2 = dict(key='K', json=(('b.json', 'S1', 'fe', 't.txt'),), checks=(('a.txt', 2, 3, ('abcdef02', 'Title Words')),))
    want('a pin with a wrong sha256 and a missing needle refused, each by its own reason', len(verify_pin(pin2, files.get)), 2)
    pin3 = dict(key='K', json=(), checks=(('c.txt', 1, 1, ('x',)),))
    want('a pin whose file is not at HEAD refused', verify_pin(pin3, files.get), ['c.txt not at the relay`s HEAD'])
    man = json.dumps(dict(packages=[dict(name='mathlib', rev='e960b84129b3')]))
    o, _w = oc('Mathlib, the mathematical library of Lean 4.', revs=manifests(lambda k, t: man))
    want('Mathlib pinned by its revision at the three tags', o, 'PINNED BY ITS REVISION')
    o, _w = oc('Mathlib, the mathematical library of Lean 4.', revs=manifests(lambda k, t: man if k != 'SIDE-kernel' else None))
    want('Mathlib with one manifest not read: NOT READ', o, 'NOT READ')
    ent = parse_entry('M. Suzuki, *First*, arXiv:2606.09096 (2026); *Second*, arXiv:2610.32704 (2026).')
    PS = (dict(key='S', ids=('2606.09096',), names=None, json=(), checks=(), locator='', details=()),)
    ws = []
    for wk in ent['works']:
        pp = pin_for(ent, wk, PS)
        ws.append('READ AT ITS SOURCE' if pp else 'NOT READ')
    want('an entry naming two works, one pinned: two works read, the entry the weaker', (len(ent['works']), ws, min(ws, key=OUTCOMES.index)),
         (2, ['READ AT ITS SOURCE', 'NOT READ'], 'NOT READ'))
    L = ['# T', '', '## References', '', '- A. B, *x*, J. 1 (2000).', 'A prose line of the references.', '',
         '*Computational workflow assisted by various LLM instances.*']
    f, s = two_counts(L)
    want('the two counts differ on a prose line in the references (the bank refuses)', (len(f), len(s)), (2, 1))
    L2 = ['# T', '', '## References', '', '- A. B, *x*, J. 1 (2000).', '- C. D, *y*, J. 2 (2001).', '', '*Computational workflow.*']
    f, s = two_counts(L2)
    want('the two counts agree on dash entries, the italic contribution line no entry', (f, s), ([5, 6], [5, 6]))
    ids = dict(name='Planted Name', orcid='0000-0000-0000-0000', address=None, previous=None)
    want('a planted needle in a bank refuses its write', G.needles_in('a line naming Planted Name', ids), ['name'])

    # ---- the edition's own lines kept to the entry's work (the first dry's two readings wrong, data/b775_events.txt (114))
    want('the year an arXiv id carries, old and new forms', [id_year(i) for i in ('math/0204111', '0906.3146', 'math/9812166', 'x')],
         ['2002', '2009', '1998', None])
    pd = parse_entry('C. Deninger, *Some analogies*, Doc. Math., Extra Volume ICM 1998, I, 163–186.')
    pd2 = parse_entry('C. Deninger, *Analogies*, arXiv:0709.2801.')
    lines = [(304, 'Deninger 2007, the Introduction, read at its text'), (305, 'Deninger and Singhof, 4.4, read at its text')]
    lastall = ['Deninger', 'Singhof', 'Weil']
    want('a sentence of another year and one naming another entry`s surname dropped: no line',
         said_of(380, 'C. Deninger, *Some analogies*, Doc. Math. 1998.', pd, lines, lastall), ('NO LINE SAYS WHERE IT WAS READ', []))
    want('the sentence of the id`s year kept, the other entry`s surname dropped', said_of(383, 'C. Deninger, *Analogies*, arXiv:0709.2801.', pd2,
                                                                                         lines, lastall),
         ('A LINE SAYS WHERE IT WAS READ', [lines[0]]))
    want('the entry`s own line kept whole, whatever it names', said_of(305, 'C. Deninger, *Analogies*, arXiv:0709.2801.', pd2, lines, lastall)[1],
         [lines[0], lines[1]])

    # ---- the marks
    TX = ['# Paper', '', '## Correspondence', '', '| Label | Claim | Where it stands |', '|:--|:--|:--|',
          '| A1 | a claim | Selberg 1942; cited |', '',
          '### Statements with no Lean statement', '', '| Claim | Where it stands |', '|:--|:--|',
          '| One | Selberg 1942; cited |',
          '| Two | Lagarias, his introduction, read at its text |',
          '| Three | Gonek 1984; cited and not read for this edition |',
          '| Four | Li 1997; Bombieri and Lagarias 1999; compiled |',
          '| Five | Selberg 1956, Lemma 2 |',
          '| Six: Selberg 1942 | the Riemann–von Mangoldt formula; classical (Titchmarsh, Theorem 9.4) |',
          '| Seven | Tate’s thesis, in a paper |', '',
          '### The reach of each statement', '', '| Claim | Where it stands |', '|:--|:--|', '| Eight | Selberg 1942 |', '',
          '## References', '',
          '- A. Selberg, *On the zeros*, Skr. (1942), 1–59.',
          '- J. C. Lagarias, *Zero spacing*, arXiv:math/0601653 (2006).',
          '- J. C. Lagarias, *Li coefficients*, arXiv:math/0404394 (version of May 2005).',
          '- S. M. Gonek, *Mean values*, Invent. Math. 75 (1984), 123–141.',
          '- E. Bombieri and J. C. Lagarias, *Complements*, J. Number Theory 77 (1999), 274–287.',
          '- X.-J. Li, *The positivity*, J. Number Theory 65 (1997), 325–333.',
          '- E. C. Titchmarsh, *The Theory*, Oxford, 1986.',
          '- J. T. Tate, *Fourier analysis*, thesis, Princeton, 1950.',
          '- M. Suzuki, *First*, arXiv:2606.09096 (2026); *Second*, arXiv:2610.32704 (2026).']
    want('the planted paper`s references at :29-:37', (TX[26], TX[28][:10], TX[36][:10]), ('## References', '- A. Selbe', '- M. Suzuk'))
    ev = [parse_entry(entry_text(l)) for l in TX[28:37]]
    nrl = [(29, ev[0]), (30, ev[1]), (32, ev[3]), (33, ev[4]), (34, ev[5]), (35, ev[6]), (36, ev[7]), (37, ev[8])]
    ch, st, am, rf = plan_marks(TX, nrl, ev, True)
    refs = dict((c['line'], c['insert']) for c in ch if c['kind'] == 'REFERENCE')
    rows = dict((c['line'], (c['insert'], c['how'])) for c in ch if c['kind'] == 'ROW')
    want('each NOT READ reference takes its tail, the entry of two works the plural; the read entry :31 untouched',
         (sorted(refs), refs[29], refs[37], rf), ([29, 30, 32, 33, 34, 35, 36, 37], MARK_TAIL, MARK_TAIL2, []))
    want('rows marked: by name and year, by a name no other entry carries, two works in one clause; the Correspondence, the reach, a claim '
         'cell and a row of another year not marked', sorted(rows), [13, 16, 18, 19])
    want('the row by name and year, its clause', rows[13], ('; Selberg 1942 not read at its source for this edition', ['BY NAME AND YEAR']))
    want('two works in one clause, the first carrying its own "and"', rows[16][0],
         '; Bombieri and Lagarias 1999, and Li 1997 not read at their sources for this edition')
    want('a name no other entry carries, the cell naming no year', (rows[18][1], rows[19][1]),
         (['BY NAME, THE ONLY ENTRY OF THAT NAME'], ['BY NAME, THE ONLY ENTRY OF THAT NAME']))
    want('a cell already saying "not read" stands; a name two entries carry with no year printed AMBIGUOUS and not marked',
         ([s['line'] for s in st], [(a['line'], a['work']) for a in am]), ([15], [(14, 'Lagarias 2006')]))
    TX2 = list(TX)
    for c in ch:
        TX2[c['line'] - 1] = c['new']
    want('every other byte as written, by line', check_only(TX, TX2, ch), [])
    TX3 = list(TX2)
    TX3[1] = ' '
    TX3[12] = TX2[12].replace('cited', 'Cited')
    want('a line changed and not named, and a named line changed beyond its insert, each refused', check_only(TX, TX3, ch),
         [':2 changed and not named', ':13 changed beyond its insert'])
    want('a line one shorter refused', check_only(TX, TX2[:-1], ch), ['lines %d against %d' % (len(TX) - 1, len(TX))])
    TX4 = list(TX)
    TX4[28] = TX[28] + ' '
    TX4[29] = TX[29][:-1]
    _c, _s, _a, rf4 = plan_marks(TX4, nrl[:2], ev, False)
    want('an entry with trailing whitespace and one without a full stop refused, each by its own reason', rf4,
         [':29 the entry carries trailing whitespace, which the mark would move', ':30 the entry does not end with a full stop'])
    want('the statements table read under its heading alone, its header apart', stmt_rows(TX), [13, 14, 15, 16, 17, 18, 19])
    want('a path whose file name carries a program`s name printed by its folder alone; another path whole',
         [shown('data/x_text/Gpt_notes.txt'), shown('data/b358_locate.json')],
         ['data/x_text/<a file whose name carries a program`s name>', 'data/b358_locate.json'])
    n = len(res)
    print('### ### **THE LITERATURE BANK`S CONTROLS: %d OF %d AS WANTED.**' % (sum(res), n))
    return 0 if all(res) else 1


def main(a):
    if a[:1] == ['controls']:
        return controls()
    if a[:1] == ['bank']:
        return bank('--write' in a)
    if a[:1] == ['marks']:
        return marks('--write' in a)
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
