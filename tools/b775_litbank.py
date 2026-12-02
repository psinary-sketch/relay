# -*- coding: utf-8 -*-
"""tools/b775_litbank.py -- b775, (R385)(4)(f) and the author's word on question 12 ("Bank, then marks", data/b775_author_words_preseal.txt
:63-:69): THE LITERATURE BANK FOR THE THREE WRITTEN EDITIONS WHOSE TEXTS ORDER IT, texts [10], [11] and [13]. Written by the Write tool and
committed before any run of it (N2).

  python -X utf8 -I -u tools/b775_litbank.py controls          the planted controls, each naming what it plants and the outcome it wants
  python -X utf8 -I -u tools/b775_litbank.py bank [--write]    each edition read at the papers' HEAD by its bank's path and digest, each
                                                               reference entry read against the record; --write banks
                                                               data/b775_litbank.txt and .json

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
SKIP = ('data/b774_dispatch_rows.json', 'data/terminal_table.md', 'tools/b775_worklist.py', 'tools/acts/b775.py')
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


def second_method(ents):
    ids = sorted(set(i for e in ents for i in e['ids']))
    surs = sorted(set(s for e in ents for s in e['last'] if s and s != 'Mathlib'))
    hid, rc1 = grep(sum((['-e', i] for i in ids), ['-F']) + ['--', 'data', 'reports', 'tools']) if ids else ([], 0)
    hsur, rc2 = grep(['-w', '-E', '-e', '|'.join(re.escape(s) for s in surs), '--and', '-e', 'sha256', '--', 'data', 'reports'])
    per = []
    for e in ents:
        a = {}
        for i in e['ids']:
            a[i] = ['%s :%d' % (f, n) for f, n, s in hid if i in s]
        rx = [re.compile(r'\b%s\b' % re.escape(s)) for s in e['last'] if s]
        b = ['%s :%d' % (f, n) for f, n, s in hsur if any(x.search(s) for x in rx) and (not e['year'] or e['year'] in s)]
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
            ents.append(dict(line=i, entry=e, names=p['names'], last=p['last'], year=p['year'], ids=p['ids'], outcome=oc, works=works,
                             details=dets, edition_says=s.get('kind'), edition_lines=[(a, b) for a, b in s.get('lines', [])][:3],
                             mark_wanted=(oc == 'NOT READ')))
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
    n = len(res)
    print('### ### **THE LITERATURE BANK`S CONTROLS: %d OF %d AS WANTED.**' % (sum(res), n))
    return 0 if all(res) else 1


def main(a):
    if a[:1] == ['controls']:
        return controls()
    if a[:1] == ['bank']:
        return bank('--write' in a)
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
