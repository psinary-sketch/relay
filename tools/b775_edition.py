# -*- coding: utf-8 -*-
"""tools/b775_edition.py -- b775, (R385)(4)(a): THE EIGHTEEN EDITIONS COMPOSED FROM THEIR TEXTS IN THE MARKER FORM, EACH COMPARED BY ITS
DIGEST WITH THE EXPECTED COMPOSITION ITS TEXT NAMES (N1). The form of tools/b760_edition.py the seat's read of the eighteen texts finds
current (2026-12-02, 11:56Z-11:58Z): the kinds as the book's text defines them (its :5-:12), the book's assembly, rules and sections (its
:14-:23, BLOCK R, BLOCK S). Written by the Write tool and committed before any run of it (N2).

  python -X utf8 -I -u tools/b775_edition.py find --in <dir>              each text found by its size and digest, counts only
  python -X utf8 -I -u tools/b775_edition.py compose <key|all> --in <dir> [--bank] [--keep <dir>]   compose and compare; --bank
                     writes data/b775_compositions.txt and .json (digests, counts, no text); --keep writes each composition, fields
                     unfilled, as <dir>/<key>.md in a folder outside the relay and the papers (the seat's scratch), for a diff
  python -X utf8 -I -u tools/b775_edition.py controls                       the planted controls over a synthetic source and text

THE TEXTS: each found under --in (two levels) by the size and the opening sixteen of its sha256 that data/b775_ferry.txt :8 gives (text [3]
by data/b775_amendments.json row 2, the revised book; the earlier book's figures read nowhere); a file's name is never printed. Each is read
as data: no line of it is executed or imported.
THE SOURCE: the file THE SOURCE line names, read at the papers' HEAD by git show, its sha256 equal to the one the line gives, its lines
counted against the line's count ("N lines and a closing newline").
THE KINDS (the book's text :6-:12): WHOLE :n (the line's sha256, 16 hex) gives way to NEW (one line); PART :n, OLD (an 'OLD: ' line or
an OLD>> block of one line) standing exactly once in the line when the key is reached gives way to NEW, several PART keys of a line in the
order given, an empty NEW removing the words;
REMOVE :a-:b (the sha256 of the range, its lines joined by newlines), the lines leave, and line b+1 too where the source's lines a-1 and b+1
are both blank; REPLACE :a-:b, confirmed as REMOVE, gives way to the NEW block; PARA-AFTER :n (the line's sha256), a blank line and NEW added
after line n, several at a line in the order given; BREAK-AFTER :a-:b, a blank line after each line of the range. A WHOLE key applies before
any PART key of its line; keys of different lines do not meet (a key inside another key's range is HELD). Every source line no key names is
carried as it stands. A key that does not confirm is HELD and the composition is not compared as an edition.
THE BOOK'S ASSEMBLY (its text :14-:23, the paragraph's sha256 asserted): (1) :1-:1942; (2) :1963-:1971, :1996-:2027, :2090-:2102,
:2222-:2243; the RULES of BLOCK R applied to (1) and (2) together in order, each a literal replacement of one line's OLD (␣ one space) whose
count is confirmed; a blank line if (2) does not end in one; (3) the SECTION blocks in the order CORRESPONDENCE, NO-LEAN, PINS, READERS,
GLOSSARY, each followed by a blank line, each block's lines confirmed by its sha256; (4) :2103-:2177, trailing blank lines dropped, then a
blank line; (5) :2180-:2186 then :2212-:2219, trailing blank lines dropped, then a blank line; (6) :2178; then a closing newline.
BLOCK F (text [2]): keys on the composition applied with the fields in one outcome of the field ‹BANK›, not part of the composition; read
and counted, not applied here.

No line of a source or a text is printed: a HELD key prints its id, kind, line number and the digest found; the identifiers are counted,
never printed. Nothing is written but the compositions bank under --bank; no git write; no edition written (the write and its fields are
a later route, after the author's word on the versions).
"""
import hashlib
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
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b775_worklist as K   # noqa: E402

NL = '\n'
FERRY, AMEND = 'data/b775_ferry.txt', 'data/b775_amendments.json'
CBANK, CJSON = os.path.join(D, 'b775_compositions.txt'), os.path.join(D, 'b775_compositions.json')
KEYS = ['P%d' % i for i in range(1, 19)]
SRC_RX = re.compile(r'THE SOURCE\. (\S+\.md) at \S+ ([0-9a-f]{7,40})[^:\n]*: (\d+) lines and a closing newline(?:, (\d+) bytes)?, sha256 ([0-9a-f]{64})')
EXP_RX = re.compile(r'THE EXPECTED COMPOSITION, with the fields unfilled: (\d+) lines and a closing newline, (\d+) bytes, sha256 ([0-9a-f]{64})')
SPEC_RX = re.compile(r'^:(\d+)(?:-:(\d+))?$')
KINDS = ('WHOLE', 'PART', 'REMOVE', 'REPLACE', 'PARA-AFTER', 'BREAK-AFTER')
MARKERS = ('NEW>>', '<<NEW', 'OLD>>', '<<OLD')
SECTION_ORDER = ('CORRESPONDENCE', 'NO-LEAN', 'PINS', 'READERS', 'GLOSSARY')
FIELD_RX = re.compile('‹([^›\n]{1,40})›')
# ### the book's assembly as its text gives it (:14-:23). The pieces below were read from those lines by the seat (2026-12-02T12:04:26Z,
# ### scratch tread775.py); the paragraph's sha256 (its ten lines joined by newlines, read by scratch conv775.py at 12:05:13Z) is asserted
# ### at each run, so a text whose assembly reads otherwise composes nothing
BOOK = 'P3'
ASSEMBLY_AT, ASSEMBLY_SHA16 = (14, 23), '0d6201cc9df80087'
ASSEMBLY = dict(p1=[(1, 1942)], p2=[(1963, 1971), (1996, 2027), (2090, 2102), (2222, 2243)], p4=[(2103, 2177)],
                p5=[(2180, 2186), (2212, 2219)], p6=[(2178, 2178)])
# ### the book's identifier lines (its text :27): carried as they stand, touched by no key, printed by no tool
BOOK_ID_LINES = (17, 18, 2184, 2185)


def die(w):
    sys.exit('### %s -- NOTHING WRITTEN' % w)


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def relay_text(rel):
    with open(os.path.join(RELAY, *rel.split('/')), 'rb') as f:
        return f.read().decode('utf-8')


# ================================================================================ THE TEXTS, FOUND BY SIZE AND DIGEST
def wanted():
    """{P<n>: (size, sha16, title)} from the ferry's :8 and, for P3, the amending word's row 2 (the revised book)."""
    f = relay_text(FERRY).split(NL)
    line = next((l for l in f if l.startswith('PATHS, for the seat')), None)
    if line is None:
        die('THE FERRY`S PATHS LINE NOT FOUND')
    rows = re.findall(r'\[(\d+)\] ([^\[]+?): (\d+) bytes, ([0-9a-f]{16})[;.]', line)
    w = dict(('P%d' % int(n), (int(sz), h, t.strip())) for n, t, sz, h in rows)
    am = json.loads(relay_text(AMEND))['rows']
    rev = [r for r in am if 'revised text of' in r.get('words', '')]
    if len(rev) != 1:
        die('THE AMENDING WORD ON TEXT [3] NOT READ ONCE')
    m = re.search(r'replaced by a revised text of (\d+) bytes, sha256 opening ([0-9a-f]{16})', rev[0]['words'])
    if not m:
        die('THE REVISED BOOK`S SIZE AND DIGEST NOT READ')
    w['P3'] = (int(m.group(1)), m.group(2), w['P3'][2] if 'P3' in w else 'A Place to Stand')
    return w


def find(indir, want):
    """{key: bytes} for each text found under indir (two levels) by size and the opening of its sha256; names never printed."""
    by_size = {}
    for k, (sz, h, _t) in want.items():
        by_size.setdefault(sz, []).append((k, h))
    out, seen = {}, {}
    for root, dirs, files in os.walk(indir):
        if root[len(indir):].count(os.sep) >= 2:
            dirs[:] = []
        for fn in files:
            p = os.path.join(root, fn)
            try:
                sz = os.path.getsize(p)
            except OSError:
                continue
            if sz not in by_size:
                continue
            b = open(p, 'rb').read()
            h = sha(b)
            for k, hh in by_size[sz]:
                if h.startswith(hh):
                    seen[k] = seen.get(k, 0) + 1
                    out.setdefault(k, b)
    return out, seen


# ================================================================================ THE PARSE
def parse(b):
    """the text's head figures and its items: {'source': (...), 'expected': (...), 'items': [...], 'anomalies': [...]}."""
    t = b.decode('utf-8').replace('\r', '')
    L = t.split(NL)
    ms, me = SRC_RX.search(t), EXP_RX.search(t)
    out = dict(source=None, expected=None, items=[], anomalies=[], lines=L)
    if ms:
        out['source'] = dict(path=ms.group(1), rev=ms.group(2), nlines=int(ms.group(3)), nbytes=int(ms.group(4)) if ms.group(4) else None,
                             sha256=ms.group(5))
    if me:
        out['expected'] = dict(nlines=int(me.group(1)), nbytes=int(me.group(2)), sha256=me.group(3))
    block, cur, i = None, None, 0
    while i < len(L):
        l = L[i]
        if l.startswith('TEXT END'):
            break
        if l.startswith('@@ '):
            body = l[3:].strip()
            if body.startswith('BLOCK '):
                block = body.split()[1]
                cur = None
            else:
                parts = [p.strip() for p in body.split('|')]
                cur = dict(block=block, at=i + 1, head=parts, old=None, new=None)
                out['items'].append(cur)
            i += 1
            continue
        s = l.rstrip()
        if s in ('NEW>>', 'OLD>>'):
            j = i + 1
            end = '<<NEW' if s == 'NEW>>' else '<<OLD'
            while j < len(L) and L[j].rstrip() != end:
                j += 1
            if j >= len(L):
                out['anomalies'].append('%s at :%d not closed' % (s, i + 1))
                break
            if cur is None:
                out['anomalies'].append('%s at :%d outside an item' % (s, i + 1))
            else:
                cur['new' if s == 'NEW>>' else 'old'] = L[i + 1:j]
            i = j + 1
            continue
        if l.startswith('OLD:') and cur is not None and block is not None:
            # ### the one-line form of a PART key's OLD (the book's and text [6]'s keys): 'OLD: ' and the words, one space after the colon
            if not l.startswith('OLD: ') or cur['old'] is not None:
                out['anomalies'].append('an OLD line at :%d not of the form or a second OLD for its key' % (i + 1))
            else:
                cur['old'] = [l[5:]]
            i += 1
            continue
        if any(s.startswith(m) for m in MARKERS) and s not in MARKERS:
            out['anomalies'].append('a line at :%d opening a marker and not one' % (i + 1))
        i += 1
    return out


def keys_of(P):
    """the line keys (BLOCK K), rules (R), sections (S) and composition keys (F), each normalised; a malformed head an anomaly."""
    K_, R_, S_, F_, bad = [], [], [], [], []
    for it in P['items']:
        h, blk = it['head'], it['block']
        if blk == 'K':
            if len(h) < 3 or not SPEC_RX.match(h[1]) or h[2] not in KINDS:
                bad.append('a key at :%d of no kind read' % it['at'])
                continue
            m = SPEC_RX.match(h[1])
            a = int(m.group(1))
            z = int(m.group(2)) if m.group(2) else a
            hx = None
            if len(h) >= 4:
                mm = re.match(r'^sha256 ([0-9a-f]{16})$', h[3])
                hx = mm.group(1) if mm else None
            K_.append(dict(id=h[0], a=a, z=z, kind=h[2], sha16=hx, old=it['old'], new=it['new'], at=it['at']))
        elif blk == 'R':
            mm = re.match(r'^count (\d+)$', h[2]) if len(h) >= 3 and h[1] == 'RULE' else None
            if not mm or it['old'] is None or it['new'] is None or len(it['old']) != 1 or len(it['new']) > 1:
                bad.append('a rule at :%d not of one OLD line, one NEW line or none, and a count' % it['at'])
                continue
            R_.append(dict(id=h[0], count=int(mm.group(1)), old=it['old'][0].replace('␣', ' '),
                           new=(it['new'][0] if it['new'] else '').replace('␣', ' '), at=it['at']))
        elif blk == 'S':
            mm = re.match(r'^SECTION (\S+)$', h[0])
            hx = re.match(r'^sha256 ([0-9a-f]{16})$', h[1]) if len(h) >= 2 else None
            if not mm or not hx or it['new'] is None:
                bad.append('a section at :%d not read' % it['at'])
                continue
            S_.append(dict(name=mm.group(1), sha16=hx.group(1), new=it['new'], at=it['at']))
        elif blk == 'F':
            F_.append(dict(id=h[0], at=it['at']))
        else:
            bad.append('an item at :%d in no block read (%s)' % (it['at'], blk))
    return K_, R_, S_, F_, bad


# ================================================================================ THE COMPOSITION
def h16(lines):
    return sha(NL.join(lines))[:16]


def apply_keys(src, keys, protected=()):
    """(frag {line: [output lines]}, held [(id, kind, line, why, the digest found)]) -- the kinds as the book's text defines them.
    REMOVE and REPLACE own their lines whole: a second range over them, or a line key (WHOLE, PART, PARA-AFTER) inside them, is HELD,
    keys of different lines not meeting. A BREAK-AFTER range adds blank lines and leaves its lines to their own keys; it may not cross a
    REMOVE, a REPLACE or another BREAK-AFTER. A key touching a protected line (the book's identifier lines) is HELD."""
    N = len(src)
    held = []
    frag = dict((i, [src[i - 1]]) for i in range(1, N + 1))
    owner, broken = {}, {}
    for k in keys:
        if not (1 <= k['a'] <= k['z'] <= N):
            held.append((k['id'], k['kind'], k['a'], 'beyond the source (%d lines)' % N, None))
            k['held'] = True
        elif any(k['a'] <= p <= k['z'] for p in protected):
            held.append((k['id'], k['kind'], k['a'], 'touches an identifier line its text protects', None))
            k['held'] = True
    for k in keys:
        if k.get('held') or k['kind'] not in ('REMOVE', 'REPLACE'):
            continue
        clash = [i for i in range(k['a'], k['z'] + 1) if i in owner]
        if clash:
            held.append((k['id'], k['kind'], clash[0], 'meets key %s' % owner[clash[0]], None))
            k['held'] = True
            continue
        for i in range(k['a'], k['z'] + 1):
            owner[i] = k['id']
    for k in keys:
        if k.get('held') or k['kind'] != 'BREAK-AFTER':
            continue
        clash = [i for i in range(k['a'], k['z'] + 1) if i in owner or i in broken]
        if clash:
            held.append((k['id'], k['kind'], clash[0], 'meets key %s' % (owner.get(clash[0]) or broken.get(clash[0])), None))
            k['held'] = True
            continue
        for i in range(k['a'], k['z'] + 1):
            broken[i] = k['id']
    for k in keys:
        if k.get('held') or k['kind'] in ('REMOVE', 'REPLACE', 'BREAK-AFTER'):
            continue
        if k['a'] in owner:
            held.append((k['id'], k['kind'], k['a'], 'inside the range of key %s' % owner[k['a']], None))
            k['held'] = True
    # ### confirmations against the source as it stands
    for k in keys:
        if k.get('held'):
            continue
        if k['kind'] in ('WHOLE', 'PARA-AFTER'):
            got = sha(src[k['a'] - 1])[:16]
        elif k['kind'] in ('REMOVE', 'REPLACE', 'BREAK-AFTER'):
            got = h16(src[k['a'] - 1:k['z']])
        else:
            got = None
        if k['kind'] != 'PART' and (k['sha16'] is None or got != k['sha16']):
            held.append((k['id'], k['kind'], k['a'], 'the digest differs', got))
            k['held'] = True
        if k['kind'] in ('WHOLE', 'REPLACE', 'PARA-AFTER') and k['new'] is None:
            held.append((k['id'], k['kind'], k['a'], 'no NEW block', None))
            k['held'] = True
        if k['kind'] == 'WHOLE' and k['new'] is not None and len(k['new']) != 1:
            held.append((k['id'], k['kind'], k['a'], 'NEW not one line (%d)' % len(k['new']), None))
            k['held'] = True
        if k['kind'] == 'PART' and (k['old'] is None or len(k['old']) != 1 or k['new'] is None or len(k['new']) > 1):
            held.append((k['id'], k['kind'], k['a'], 'OLD not one line or NEW more than one', None))
            k['held'] = True
    live = [k for k in keys if not k.get('held')]
    # ### lines: WHOLE, then PART in order
    for k in live:
        if k['kind'] == 'WHOLE':
            frag[k['a']] = [k['new'][0]]
    for k in live:
        if k['kind'] == 'PART':
            cur = frag[k['a']][0]
            n = cur.count(k['old'][0])
            if n != 1:
                held.append((k['id'], k['kind'], k['a'], 'OLD stands %d times' % n, sha(cur)[:16]))
                k['held'] = True
                continue
            frag[k['a']] = [cur.replace(k['old'][0], k['new'][0] if k['new'] else '', 1)]
    for k in live:
        if k['kind'] == 'PARA-AFTER' and not k.get('held'):
            frag[k['a']] = frag[k['a']] + [''] + list(k['new'])
        elif k['kind'] == 'BREAK-AFTER':
            for i in range(k['a'], k['z'] + 1):
                frag[i] = frag[i] + ['']
        elif k['kind'] == 'REPLACE':
            frag[k['a']] = list(k['new'])
            for i in range(k['a'] + 1, k['z'] + 1):
                frag[i] = []
        elif k['kind'] == 'REMOVE':
            for i in range(k['a'], k['z'] + 1):
                frag[i] = []
            a, z = k['a'], k['z']
            if a - 1 >= 1 and z + 1 <= N and not src[a - 2].strip() and not src[z].strip():
                frag[z + 1] = []
    return frag, held


def span(frag, pairs):
    out = []
    for a, z in pairs:
        for i in range(a, z + 1):
            out += frag[i]
    return out


def drop_trailing_blank(lines):
    while lines and not lines[-1].strip():
        lines = lines[:-1]
    return lines


def assemble_book(frag, rules, sections, held):
    p12 = span(frag, ASSEMBLY['p1'])
    n1 = len(p12)
    p12 += span(frag, ASSEMBLY['p2'])
    for r in rules:
        n = sum(l.count(r['old']) for l in p12)
        if n != r['count']:
            held.append((r['id'], 'RULE', r['at'], 'count %d where %d given' % (n, r['count']), None))
            continue
        p12 = [l.replace(r['old'], r['new']) for l in p12]
    p1, p2 = p12[:n1], p12[n1:]
    if not p2 or p2[-1].strip():
        p2 = p2 + ['']
    by = dict((s['name'], s) for s in sections)
    p3 = []
    for nm in SECTION_ORDER:
        s = by.get(nm)
        if s is None:
            held.append((nm, 'SECTION', 0, 'absent', None))
            continue
        if h16(s['new']) != s['sha16']:
            held.append((nm, 'SECTION', s['at'], 'the block`s digest differs', h16(s['new'])))
            continue
        p3 += list(s['new']) + ['']
    p4 = drop_trailing_blank(span(frag, ASSEMBLY['p4'])) + ['']
    p5 = drop_trailing_blank(span(frag, ASSEMBLY['p5'])) + ['']
    p6 = span(frag, ASSEMBLY['p6'])
    return p1 + p2 + p3 + p4 + p5 + p6


def compose_one(key, b, pp_show):
    """dict of the composition's figures for one text (no line of it), and the composed bytes."""
    P = parse(b)
    r = dict(key=key, text_bytes=len(b), text_sha256=sha(b), anomalies=list(P['anomalies']), held=[], source=None, expected=P['expected'])
    keys, rules, sections, fkeys, bad = keys_of(P)
    r['anomalies'] += bad
    r['counts'] = dict(keys=len(keys), rules=len(rules), sections=len(sections), composition_keys=len(fkeys),
                       kinds=dict((kd, sum(1 for k in keys if k['kind'] == kd)) for kd in KINDS if any(k['kind'] == kd for k in keys)))
    s = P['source']
    if s is None or P['expected'] is None:
        r['verdict'] = 'NOT READ (the SOURCE or THE EXPECTED COMPOSITION line absent)'
        return r, None
    sb = pp_show(s['path'])
    got = sha(sb) if sb is not None else None
    sl = sb.decode('utf-8').split(NL) if sb is not None else []
    closing = bool(sl) and sl[-1] == ''
    src = sl[:-1] if closing else sl
    r['source'] = dict(path=s['path'], rev=s['rev'], named_sha256=s['sha256'][:16], at_head_sha256=(got or 'ABSENT')[:16],
                       lines=len(src), named_lines=s['nlines'], closing_newline=closing, bytes=len(sb) if sb is not None else None,
                       named_bytes=s['nbytes'],
                       confirmed=got == s['sha256'] and len(src) == s['nlines'] and closing and b'\r' not in sb and
                       (s['nbytes'] is None or len(sb) == s['nbytes']))
    if not r['source']['confirmed']:
        r['verdict'] = 'THE SOURCE DOES NOT CONFIRM'
        return r, None
    if key == BOOK:
        a, z = ASSEMBLY_AT
        para = h16(P['lines'][a - 1:z])
        r['assembly_paragraph'] = para
        if para != ASSEMBLY_SHA16:
            r['anomalies'].append('the book`s assembly paragraph :%d-:%d reads %s, the tool written against %s' % (a, z, para, ASSEMBLY_SHA16))
            r['verdict'] = 'NOT COMPOSED'
            return r, None
        frag, held = apply_keys(src, keys, BOOK_ID_LINES)
        out = assemble_book(frag, rules, sections, held)
    else:
        if rules or sections:
            r['anomalies'].append('rules or sections in a text with no assembly')
        frag, held = apply_keys(src, keys)
        out = span(frag, [(1, len(src))])
    r['held'] = [dict(id=h[0], kind=h[1], line=h[2], why=h[3], found=h[4]) for h in held]
    cb = (NL.join(out) + NL).encode('utf-8')
    e = P['expected']
    r['composition'] = dict(lines=len(out), bytes=len(cb), sha256=sha(cb))
    r['fields'] = dict((f, cb.decode('utf-8').count('‹%s›' % f)) for f in sorted(set(FIELD_RX.findall(cb.decode('utf-8')))))
    eq = sha(cb) == e['sha256'] and len(out) == e['nlines'] and len(cb) == e['nbytes']
    if held or r['anomalies']:
        r['verdict'] = 'HELD (%d keys or rules)' % len(held) if held else 'ANOMALIES'
    else:
        r['verdict'] = 'EQUAL' if eq else 'DIFFERS'
    return r, cb


def pp_show_head():
    cache = {}

    def show(path):
        if path not in cache:
            p = subprocess.run(['git', '-C', K.PP, 'show', 'HEAD:' + path], capture_output=True)
            cache[path] = p.stdout if p.returncode == 0 else None
        return cache[path]
    return show


def line_of(r):
    s, c, e = r.get('source') or {}, r.get('composition') or {}, r.get('expected') or {}
    return ('%-4s %s ; source %s at HEAD %s (named %s, %s lines) %s ; keys %s rules %d sections %d F %d ; held %d ; composition %s lines, %s B, '
            '%s ; expected %s lines, %s B, %s ; %s' % (
                r['key'], r['text_sha256'][:16], s.get('path', '-'), s.get('at_head_sha256', '-'), s.get('named_sha256', '-'), s.get('lines', '-'),
                'CONFIRMED' if s.get('confirmed') else 'NOT CONFIRMED', r['counts']['kinds'], r['counts']['rules'], r['counts']['sections'],
                r['counts']['composition_keys'], len(r['held']), c.get('lines', '-'), c.get('bytes', '-'), (c.get('sha256') or '-')[:16],
                e.get('nlines', '-'), e.get('nbytes', '-'), (e.get('sha256') or '-')[:16], r['verdict']))


# ================================================================================ THE ROUTES
def route_find(indir):
    want = wanted()
    got, seen = find(indir, want)
    for k in KEYS:
        sz, h, t = want[k]
        print('%-4s %7d B %s : %s' % (k, sz, h, 'FOUND (%d copies)' % seen[k] if k in got else 'NOT FOUND'))
    print('### ### **TEXTS FOUND %d OF %d BY SIZE AND DIGEST ; NAMES PRINTED 0.**' % (len(got), len(KEYS)))
    return 0 if len(got) == len(KEYS) else 1


def route_compose(which, indir, bank, keep=None):
    if keep is not None:
        kp = os.path.normcase(os.path.abspath(keep))
        for no in (RELAY, K.PP):
            nn = os.path.normcase(os.path.abspath(no))
            if kp == nn or kp.startswith(nn + os.sep):
                die('--keep INSIDE A REPOSITORY')
        if not os.path.isdir(kp):
            die('--keep NOT A FOLDER')
    want = wanted()
    got, _seen = find(indir, want)
    show = pp_show_head()
    pp_head = subprocess.run(['git', '-C', K.PP, 'rev-parse', 'HEAD'], capture_output=True).stdout.decode().strip()
    rows = []
    for k in (KEYS if which == 'all' else [which]):
        if k not in got:
            rows.append(dict(key=k, verdict='NOT FOUND', text_bytes=want[k][0], text_sha256=want[k][1], counts=dict(kinds={}, rules=0,
                             sections=0, composition_keys=0), held=[], anomalies=[]))
            print('%-4s NOT FOUND by size %d and digest %s' % (k, want[k][0], want[k][1]))
            continue
        r, cb = compose_one(k, got[k], show)
        if keep is not None and cb is not None:
            with open(os.path.join(keep, k + '.md'), 'wb') as f:
                f.write(cb)
        rows.append(r)
        print(line_of(r))
        for h in r['held'][:12]:
            print('      HELD %s %s at :%s: %s%s' % (h['id'], h['kind'], h['line'], h['why'], ' (found %s)' % h['found'] if h['found'] else ''))
        for a in r['anomalies'][:6]:
            print('      ANOMALY %s' % a)
    n = dict((v, sum(1 for r in rows if r['verdict'] == v)) for v in sorted(set(r['verdict'] for r in rows)))
    foot = ('### ### **THE COMPOSITIONS AT THE PAPERS` HEAD %s: %s ; TEXTS %d.**' % (pp_head[:8], ' ; '.join('%s %d' % kv for kv in n.items()),
                                                                                   len(rows)))
    print(foot)
    if bank:
        if which != 'all':
            die('--bank WITH all ALONE')
        W = ['b775 -- (R385)(4)(a): THE EIGHTEEN COMPOSITIONS, EACH COMPARED WITH ITS TEXT`S EXPECTED COMPOSITION, by tools/b775_edition.py '
             'compose all (%s); no line of a source or a text in this bank' % utc(), '',
             '### rows: key | the text`s sha256 | the source at the papers` HEAD | the keys by kind, rules, sections, BLOCK F | held | the '
             'composition | the expected | verdict', '']
        W += ['  ' + line_of(r) for r in rows]
        W += ['', foot]
        with open(CBANK + '.tmp', 'wb') as f:
            f.write((NL.join(W) + NL).encode('utf-8'))
        os.replace(CBANK + '.tmp', CBANK)
        with open(CJSON + '.tmp', 'wb') as f:
            f.write((json.dumps(dict(act='b775', at=utc(), pp_head=pp_head, rows=rows), ensure_ascii=False, indent=1) + NL).encode('utf-8'))
        os.replace(CJSON + '.tmp', CJSON)
        print('written data/b775_compositions.txt and .json')
    return 0


# ================================================================================ THE PLANTED CONTROLS
def synthetic():
    src = ['# Title', '', 'line three', 'a b a', '', 'drop one', 'drop two', '', 'keep', 'old block one', 'old block two', 'last']
    def k(i, a, z, kind, new=None, old=None, s16=True):
        return dict(id=i, a=a, z=z, kind=kind, new=new, old=old, at=0,
                    sha16=(sha(src[a - 1])[:16] if kind in ('WHOLE', 'PARA-AFTER') else h16(src[a - 1:z])) if s16 and kind != 'PART' else None)
    keys = [k('W', 1, 1, 'WHOLE', ['# New title']), k('P1', 3, 3, 'PART', new=['3'], old=['three']),
            k('P2', 3, 3, 'PART', new=[''], old=['line ']),
            k('A1', 3, 3, 'PARA-AFTER', ['para one']), k('A2', 3, 3, 'PARA-AFTER', ['para two']), k('R', 6, 7, 'REMOVE'),
            k('B', 9, 9, 'BREAK-AFTER'), k('X', 10, 11, 'REPLACE', ['new block'])]
    want = ['# New title', '', '3', '', 'para one', '', 'para two', 'a b a', '', 'keep', '', 'new block', 'last']
    return src, keys, want


def route_controls():
    out = []
    src, keys, want = synthetic()
    frag, held = apply_keys(src, [dict(x) for x in keys])
    got = span(frag, [(1, len(src))])
    out.append(('a synthetic source with a key of each kind composes to the hand-computed lines (REMOVE taking line 8 by the blank rule) '
                '(held %d)' % len(held), got == want and not held))
    for name, mut in (('a WHOLE key`s digest mutated', lambda ks: ks[0].update(sha16='0' * 16)),
                      ('a REMOVE key`s digest mutated', lambda ks: ks[5].update(sha16='0' * 16)),
                      ('a PART key whose OLD stands twice (a)', lambda ks: ks.append(dict(id='P3', a=4, z=4, kind='PART', old=['a'], new=['c'],
                                                                                           sha16=None, at=0))),
                      ('a key inside another key`s range', lambda ks: ks.append(dict(id='W2', a=10, z=10, kind='WHOLE', new=['x'],
                                                                                        sha16=sha(src[9])[:16], at=0))),
                      ('a key beyond the source', lambda ks: ks.append(dict(id='W3', a=40, z=40, kind='WHOLE', new=['x'], sha16='0' * 16,
                                                                               at=0)))):
        ks = [dict(x) for x in keys]
        mut(ks)
        _f, h = apply_keys(src, ks)
        out.append(('PLANTED: %s is HELD (%d held)' % (name, len(h)), len(h) == 1))
    # ### a rule's count and a section's digest, through the book's assembly on a synthetic frag
    frag = dict((i, ['x%d' % i]) for i in range(1, 2244))
    frag[5] = ['one locus here', 'locus again']
    h1 = []
    assemble_book(frag, [dict(id='N', count=2, old='locus', new='place', at=0)], [], h1)
    h2 = []
    assemble_book(frag, [dict(id='N', count=3, old='locus', new='place', at=0)], [], h2)
    out.append(('a rule of count 2 over two occurrences applies (held: %s)' % [x[0] for x in h1 if x[1] == 'RULE'],
                not [x for x in h1 if x[1] == 'RULE']))
    out.append(('PLANTED: the same rule given count 3 is HELD', any(x[1] == 'RULE' for x in h2)))
    sec = [dict(name=nm, sha16=h16(['## ' + nm]), new=['## ' + nm], at=0) for nm in SECTION_ORDER]
    h3 = []
    assemble_book(frag, [], sec, h3)
    sec[2] = dict(sec[2], sha16='0' * 16)
    h4 = []
    assemble_book(frag, [], sec, h4)
    out.append(('the five sections, each by its digest, enter whole', not [x for x in h3 if x[1] == 'SECTION']))
    out.append(('PLANTED: a section`s digest mutated is HELD', any(x[1] == 'SECTION' for x in h4)))
    # ### the parse: a marker opening a line that is not one; a NEW block not closed
    P = parse(('TEXT BEGIN\n@@ BLOCK K -- x\n@@ X-1 | :1 | WHOLE | sha256 %s\nNEW>> stray\nNEW>>\nok\n<<NEW\nTEXT END\n' % ('0' * 16)).encode())
    out.append(('PLANTED: a line opening NEW>> and not the marker is an anomaly', any('opening a marker' in a for a in P['anomalies'])))
    P2 = parse(b'@@ BLOCK K\n@@ X-1 | :1 | WHOLE | sha256 0000000000000000\nNEW>>\nnever closed\n')
    out.append(('PLANTED: a NEW block not closed is an anomaly', any('not closed' in a for a in P2['anomalies'])))
    # ### the one-line OLD form, read; its malformed shape an anomaly; a key through the parse composing as by hand
    P3 = parse('TEXT BEGIN\n@@ BLOCK K -- x\n@@ Y-1 | :1 | PART\nSTATUS: s\nOLD: old words\nNEW>>\nnew words\n<<NEW\nTEXT END\n'.encode())
    ks3, _r, _s, _f, bad3 = keys_of(P3)
    fr3, h3p = apply_keys(['the old words here'], ks3)
    out.append(('an OLD line of the one-line form read and applied through the parse: %r' % span(fr3, [(1, 1)]),
                not bad3 and not P3['anomalies'] and not h3p and span(fr3, [(1, 1)]) == ['the new words here']))
    P4 = parse(b'TEXT BEGIN\n@@ BLOCK K -- x\n@@ Y-1 | :1 | PART\nOLD:no space\nNEW>>\nx\n<<NEW\nTEXT END\n')
    out.append(('PLANTED: an OLD line with no space after its colon is an anomaly', any('OLD line' in a for a in P4['anomalies'])))
    # ### a key on a protected line, and a range crossing one, HELD; the same keys with nothing protected applied
    src5 = ['a', 'id line', 'b', 'c']
    k5 = [dict(id='W5', a=2, z=2, kind='WHOLE', new=['x'], old=None, sha16=sha('id line')[:16], at=0),
          dict(id='R5', a=1, z=3, kind='REMOVE', new=None, old=None, sha16=h16(src5[0:3]), at=0)]
    _f5, h5 = apply_keys(src5, [dict(x) for x in k5], protected=(2,))
    _f6, h6 = apply_keys(src5, [dict(k5[0])], protected=())
    out.append(('PLANTED: a WHOLE key and a REMOVE range on a protected line both HELD (%d held)' % len(h5),
                len([x for x in h5 if 'identifier' in x[3]]) == 2))
    out.append(('the same WHOLE key with nothing protected applies', not h6))
    # ### a BREAK-AFTER range leaves its lines to their own keys; crossing a REMOVE it is HELD
    src7 = ['l1', 'l2', 'l3', 'l4']
    k7 = [dict(id='B7', a=1, z=2, kind='BREAK-AFTER', new=None, old=None, sha16=h16(src7[0:2]), at=0),
          dict(id='P7', a=2, z=2, kind='PART', new=['L'], old=['l'], sha16=None, at=0)]
    f7, h7 = apply_keys(src7, [dict(x) for x in k7])
    out.append(('a PART key inside a BREAK-AFTER range applies with it: %r' % span(f7, [(1, 4)]),
                not h7 and span(f7, [(1, 4)]) == ['l1', '', 'L2', '', 'l3', 'l4']))
    k8 = k7[:1] + [dict(id='R8', a=2, z=3, kind='REMOVE', new=None, old=None, sha16=h16(src7[1:3]), at=0)]
    _f8, h8 = apply_keys(src7, [dict(x) for x in k8])
    out.append(('PLANTED: a BREAK-AFTER range crossing a REMOVE is HELD', any(x[0] == 'B7' for x in h8)))
    # ### the finder: the wanted figures read from the banks, eighteen, the book's the revised text's
    w = wanted()
    out.append(('the wanted figures from the banks: %d texts ; P3 %d B %s' % (len(w), w['P3'][0], w['P3'][1]),
                len(w) == 18 and w['P3'][0] == 283801 and w['P3'][1] == '8d38609f8ee85c3c'))
    for w_, o in out:
        print('  %-150s %s' % (w_, 'AS WANTED' if o else 'NOT AS WANTED'))
    print('### ### **THE COMPOSER`S CONTROLS: %d OF %d AS WANTED.**' % (sum(1 for _w, o in out if o), len(out)))
    return 0 if all(o for _w, o in out) else 1


def main(argv):
    def opt(name):
        return argv[argv.index(name) + 1] if name in argv and argv.index(name) + 1 < len(argv) else None
    if argv[:1] == ['find'] and opt('--in'):
        return route_find(os.path.abspath(opt('--in')))
    if argv[:1] == ['compose'] and len(argv) >= 2 and (argv[1] in KEYS or argv[1] == 'all') and opt('--in'):
        return route_compose(argv[1], os.path.abspath(opt('--in')), '--bank' in argv, opt('--keep'))
    if argv[:1] == ['controls']:
        return route_controls()
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
