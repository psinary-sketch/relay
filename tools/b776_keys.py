# -*- coding: utf-8 -*-
"""tools/b776_keys.py -- b776, (R386)(4)(a) to (d): PART 2'S 163 KEYS APPLIED TO THE EIGHT SOURCES, EACH EDITION A NEW FILE BESIDE ITS SOURCE.

Written by the Write tool and committed before its run (N2). Part 2 (data/b776_keys.txt, 53,502 bytes, sha256 f6b0302aa9103b14) is read as
its head (:3) defines it: keys applied in the file's order, paper by paper, each to the text as the keys before it left it; REPLACE-PART's
anchor a run of characters that may span lines; every other kind's anchor the opening of a line, and where no line opens with it, a run
inside one line; found once, applied; found not at all or more than once, returned with its id and count, and that paper takes no edition.
The kinds as :3 words them: REPLACE-PART the anchor replaced by NEW; REPLACE-LINE the line replaced by NEW (NEW's lines); APPEND-TO-LINE a
space and NEW at the line's end; REMOVE-LINE the line removed, with the blank line after it where the line stands between two blank lines;
INSERT-AFTER NEW as a new line after the line, after a blank line where the anchor line is a paragraph line (not a table row, list item or
heading) followed by a blank line (reading 2, the lineage at READING); INSERT-BEFORE NEW as a
new line before the line; PARAGRAPH-AFTER a blank line and NEW after the line. The seat's reading of INSERT-BEFORE (the blank-line clause
read as INSERT-AFTER's) is printed with every key of that kind and its context.

  dry      the eight compositions in (4)'s order (ferry :5, part 2's order), each source read at the papers' HEAD by its blob and confirmed
           by part 2's size and sha256; each key's count; each composition's size and sha256 beside part 2's; the controls; nothing written
  write    the same; then, every control as wanted, each edition written as a new file at the name part 2 gives (mode x), read back, the
           source unchanged; data/b776_editions.txt and .json
  amend1 dry|write   amendment 1 to (R386): the control paper's v1.1 composed again with S13.2 in S13.1's place; data/b776_amend1.txt, .json
  amend2 dry|write   amendment 2 to (R386): the book's v6.1 composed again with A2.1 and A2.2; data/b776_amend2.txt, .json

(4)(d) and the author's word on question 2 (data/b776_author_words_preseal.txt :12): S13.1 is returned; the control paper's edition is
written without it, its line standing as v1.0 has it. A control: the composition with every key equals part 2's digest, and the edition
differs from it at S13.1's line alone.

No line of a paper is printed or banked: keys by id, kind, count and line number; texts by size and sha256. The author's identifiers, the
account and a host's address counted in each source and composition, never printed. No git write; nothing fetched; no kernel read.
"""
import json
import os
import re
import subprocess
import sys

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b776_worklist as K   # noqa: E402
import b773_errata as E     # noqa: E402

ACT, NL, PP = 'b776', '\n', K.PP
PART2, PART2_SHA, PART2_BYTES = os.path.join(D, 'b776_keys.txt'), 'f6b0302aa9103b14', 53502
EBANK, EJSON = os.path.join(D, 'b776_editions.txt'), os.path.join(D, 'b776_editions.json')
DATE = '2026-12-03'
KINDS = ('REPLACE-PART', 'REPLACE-LINE', 'APPEND-TO-LINE', 'REMOVE-LINE', 'INSERT-AFTER', 'INSERT-BEFORE', 'PARAGRAPH-AFTER')
# ### (4)'s order, the ferry's :5 in its order
ORDER = ('day1/A_Place_to_Stand_v6_0.md', 'day1/ONE_PAGE_PROOF_v3_0.md', 'phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_v1_0.md',
         'phase1.5/proofs/THE_RESIDUE_OF_RH_v2_0.md', 'phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_0.md',
         'phase1.5/proofs/THE_UNCONDITIONAL_SURROUND_v1_0.md', 'phase1.5/proofs/INDEX_ARITY_AT_THE_CRITICAL_LINE_v1_0.md',
         'phase1.5/method/INVARIANCE_BARRIERS_v2_0.md')
CONTROL = ORDER[2]
RETURNED = {'S13.1': (CONTROL, '(R386)(5)(b) and (4)(d), by the author`s word on question 2 (data/b776_author_words_preseal.txt :12, '
                               '"S1.1 stands, S13.1 returned")')}
HEAD_RX = re.compile(r'^  (\S+\.md) : (\d+) bytes, sha256 ([0-9a-f]{64}) -> (\S+\.md) : (\d+) bytes, sha256 ([0-9a-f]{64}) ; keys (\d+)$',
                     re.M)
SEC_RX = re.compile(r'^==== (\S+) ====$', re.M)
KEY_RX = re.compile(r'^KEY (?P<id>[^|\n]+?) \| (?P<kind>[A-Z-]+) \| (?P<item>[^|\n]*?) \| (?P<ref>[^\n]*)\nANCHOR>>(?P<anchor>.*?)<<ANCHOR'
                    r'(?:\nNEW>>(?P<new>.*?)<<NEW)?', re.S | re.M)
VER_RX = re.compile(r'v(\d+)\.(\d+), (\d{4}-\d\d-\d\d)')
PATH_VER = re.compile(r'_v(\d+)_(\d+)\.md$')


def ids():
    import b776_address_scan as SC
    import project_set as PS
    return [x for x in (SC.author_name(), SC.author_orcid(), SC.previous_address(), SC.previous_username(), PS.owner()) if x]


def idvec(text, I):
    low = text.lower()
    return [low.count(x.lower()) for x in I] + [low.count('github.com/')]


def blob(path, rev='HEAD'):
    r = subprocess.run(['git', '-C', PP, 'show', '%s:%s' % (rev, path)], capture_output=True)
    return r.stdout if r.returncode == 0 else None


def parse(t):
    eds = [dict(src=m.group(1), src_bytes=int(m.group(2)), src_sha=m.group(3), new=m.group(4), new_bytes=int(m.group(5)),
                new_sha=m.group(6), nkeys=int(m.group(7))) for m in HEAD_RX.finditer(t)]
    heads = [(m.start(), m.end(), m.group(1)) for m in SEC_RX.finditer(t)]
    keys = []
    for m in KEY_RX.finditer(t):
        sec = [h for a, _z, h in heads if a < m.start()]
        keys.append(dict(id=m.group('id').strip(), kind=m.group('kind'), item=m.group('item').strip(), ref=m.group('ref').strip(),
                         anchor=m.group('anchor'), new=m.group('new'), paper=sec[-1] if sec else None,
                         at=t.count(NL, 0, m.start()) + 1, span=(m.start(), m.end())))
    left = None
    if heads:
        mask = bytearray(len(t))
        for k in keys:
            mask[k['span'][0]:k['span'][1]] = b'\x01' * (k['span'][1] - k['span'][0])
        for a, z, _h in heads:
            mask[a:z] = b'\x01' * (z - a)
        left = ''.join(c for i, c in enumerate(t[heads[0][0]:], heads[0][0]) if not mask[i] and not c.isspace())
    return eds, [h for _a, _z, h in heads], keys, left


def occurrences(hay, needle):
    pos, i = [], hay.find(needle)
    while i >= 0 and needle:
        pos.append(i)
        i = hay.find(needle, i + 1)
    return pos


def blank(L, j):
    return 0 <= j < len(L) and L[j].strip() == ''


# ### THE READING'S LINEAGE (feedback: print every matcher version's yield). Reading 1 (relay 347a2309, dry 15:54Z): INSERT-AFTER went after
# ### a blank line wherever the anchor line was followed by one: compositions at part 2's digest 6 of 8, A Place to Stand and the control
# ### paper one byte over, each at an INSERT-AFTER on a table row ending its table (BOOK-F10.7, S21.1). Reading 2: part 2 :3's "a paragraph
# ### line followed by a blank line" read as its words say, a table row not a paragraph line; a list item and a heading taken with the table
# ### row, a reading no key of part 2 tests (no INSERT-AFTER anchors a list item or a heading followed by a blank line).
READING = 2
NOT_PARAGRAPH = ('|', '- ', '* ', '+ ', '#')


def paragraph(L, j):
    return 0 <= j < len(L) and L[j].strip() != '' and not L[j].lstrip().startswith(NOT_PARAGRAPH)


def apply_key(text, k):
    """(the text after the key or None, the count, the line found (1-based) or None, how found, the context flags)"""
    a = k['anchor']
    new = k['new'] if k['new'] is not None else ''
    if k['kind'] == 'REPLACE-PART':
        pos = occurrences(text, a)
        if len(pos) != 1:
            return None, len(pos), None, 'run', ''
        return text[:pos[0]] + new + text[pos[0] + len(a):], 1, text.count(NL, 0, pos[0]) + 1, 'run', ''
    closing = text.endswith(NL)
    L = text.split(NL)
    if closing:
        L = L[:-1]
    opens = [i for i, l in enumerate(L) if l.startswith(a)]
    if opens:
        hits, how = opens, 'opens a line'
    else:
        hits, how = [i for i, l in enumerate(L) for _p in occurrences(l, a)], 'inside a line'
    if len(hits) != 1:
        return None, len(hits), None, how, ''
    i = hits[0]
    NEWL = new.split(NL)
    ctx = 'before %s, after %s' % ('blank' if blank(L, i - 1) else 'text', 'blank' if blank(L, i + 1) else 'text')
    kd = k['kind']
    if kd == 'REPLACE-LINE':
        L[i:i + 1] = NEWL
    elif kd == 'APPEND-TO-LINE':
        L[i] = L[i] + ' ' + new
    elif kd == 'REMOVE-LINE':
        if blank(L, i - 1) and blank(L, i + 1):
            del L[i:i + 2]
            ctx += '; the blank after removed'
        else:
            del L[i]
    elif kd == 'INSERT-AFTER':
        after_blank = blank(L, i + 1)
        if after_blank and paragraph(L, i):
            L[i + 1:i + 1] = [''] + NEWL
            ctx += '; a paragraph line: after a blank line'
        else:
            L[i + 1:i + 1] = NEWL
            ctx += '; %s: straight after' % ('a table row, list item or heading' if after_blank else 'a line run on')
    elif kd == 'INSERT-BEFORE':
        L[i:i] = NEWL
        ctx += '; directly before (the seat`s reading)'
    elif kd == 'PARAGRAPH-AFTER':
        L[i + 1:i + 1] = [''] + NEWL
    else:
        return None, -1, None, 'kind not known', ''
    return NL.join(L) + (NL if closing else ''), 1, i + 1, how, ctx


def compose(text, keys, skip=()):
    rows = []
    for k in keys:
        if k['id'] in skip:
            rows.append(dict(id=k['id'], kind=k['kind'], at=k['at'], count=None, line=None, how='-', ctx='', verdict='RETURNED UNDER (4)(d)'))
            continue
        nt, n, ln, how, ctx = apply_key(text, k)
        rows.append(dict(id=k['id'], kind=k['kind'], at=k['at'], count=n, line=ln, how=how, ctx=ctx,
                         verdict='APPLIED' if n == 1 else 'RETURNED (FOUND %d TIMES)' % n))
        if n == 1:
            text = nt
    return text, rows


def synthetic():
    """the kinds on texts of the seat's own: each (words, got, wanted)"""
    def k(kind, anchor, new):
        return dict(id='SYN', kind=kind, anchor=anchor, new=new, at=0)
    T1 = 'para a\n\npara b\n\npara c\n'
    T2 = '| 1 | x |\n| 2 | y |\n\nafter\n'
    out = []
    for words, text, key, want in (
            ('REMOVE-LINE between two blank lines takes the blank after it', T1, k('REMOVE-LINE', 'para b', ''), 'para a\n\npara c\n'),
            ('REMOVE-LINE in a run of lines takes its line alone', T2, k('REMOVE-LINE', '| 1 |', ''), '| 2 | y |\n\nafter\n'),
            ('INSERT-AFTER a line followed by a blank line goes after a blank line', T1, k('INSERT-AFTER', 'para a', 'new'),
             'para a\n\nnew\n\npara b\n\npara c\n'),
            ('INSERT-AFTER a table row goes straight after it', T2, k('INSERT-AFTER', '| 1 |', '| 1b | z |'),
             '| 1 | x |\n| 1b | z |\n| 2 | y |\n\nafter\n'),
            ('INSERT-AFTER the last row of a table, a blank line after it, goes straight after it', T2,
             k('INSERT-AFTER', '| 2 |', '| 3 | z |'), '| 1 | x |\n| 2 | y |\n| 3 | z |\n\nafter\n'),
            ('INSERT-BEFORE goes straight before', T2, k('INSERT-BEFORE', '| 2 |', '| 1b | z |'), '| 1 | x |\n| 1b | z |\n| 2 | y |\n\nafter\n'),
            ('PARAGRAPH-AFTER adds a blank line and NEW', T1, k('PARAGRAPH-AFTER', 'para c', 'new'), 'para a\n\npara b\n\npara c\n\nnew\n'),
            ('APPEND-TO-LINE adds a space and NEW', T1, k('APPEND-TO-LINE', 'para a', 'more'), 'para a more\n\npara b\n\npara c\n'),
            ('REPLACE-LINE with two lines of NEW', T1, k('REPLACE-LINE', 'para b', 'b1\nb2'), 'para a\n\nb1\nb2\n\npara c\n'),
            ('a line kind falls back to a run inside one line', T1, k('APPEND-TO-LINE', 'ra b', 'x'), 'para a\n\npara b x\n\npara c\n'),
            ('REPLACE-PART across lines', T1, k('REPLACE-PART', 'a\n\npara b', 'A'), 'para A\n\npara c\n')):
        got = apply_key(text, key)[0]
        out.append((words, got == want))
    for words, text, key, n in (('an anchor not in the text is returned with count 0', T1, k('REPLACE-PART', 'absent', 'x'), 0),
                                ('an anchor found more than once is returned with its count', T1, k('REPLACE-PART', 'para ', 'x'), 3),
                                ('a line kind opening two lines is returned', T1, k('APPEND-TO-LINE', 'para', 'x'), 3)):
        r = apply_key(text, key)
        out.append(('%s (count %d, wanted %d)' % (words, r[1], n), r[0] is None and r[1] == n))
    return out


def run(mode):
    t0 = E.utc()
    pb = open(PART2, 'rb').read()
    pt = pb.decode('utf-8')
    eds, heads, keys, left = parse(pt)
    I = ids()
    pp_head = E.git(PP, 'rev-parse', 'HEAD').strip()
    byp = dict((e['src'], e) for e in eds)
    papers = []
    for src in ORDER:
        e = byp.get(src)
        ks = [k for k in keys if k['paper'] == src]
        sb = blob(src)
        r = dict(source=src, edition=e['new'] if e else None, keys=len(ks), named_keys=e['nkeys'] if e else None)
        r['src_bytes'], r['src_sha'] = (len(sb), E.sha(sb)) if sb is not None else (None, None)
        r['src_confirmed'] = bool(e) and sb is not None and len(sb) == e['src_bytes'] and E.sha(sb) == e['src_sha'] and b'\r' not in sb
        st = E.git(PP, 'status', '--porcelain', '--', src).strip()
        r['src_clean'] = st == ''
        r['edition_absent'] = bool(e) and blob(e['new']) is None and not os.path.exists(os.path.join(PP, *e['new'].split('/')))
        r['want_bytes'], r['want_sha'] = (e['new_bytes'], e['new_sha']) if e else (None, None)
        if not r['src_confirmed']:
            r['verdict'] = 'THE SOURCE DOES NOT CONFIRM'
            papers.append((r, None, None))
            continue
        st_ = sb.decode('utf-8')
        skip = tuple(i for i, (p, _w) in RETURNED.items() if p == src)
        full, frows = compose(st_, ks)
        r['full_bytes'], r['full_sha'] = len(full.encode('utf-8')), E.sha(full)
        r['full_returned'] = [x['id'] for x in frows if x['verdict'] != 'APPLIED']
        r['full_equal'] = r['full_sha'] == e['new_sha'] and r['full_bytes'] == e['new_bytes'] and not r['full_returned']
        if skip:
            comp, rows = compose(st_, ks, skip)
            k13 = [k for k in ks if k['id'] in skip]
            # ### the edition differs from the full composition at the returned keys' lines alone
            back = full
            for k in k13:
                nl_ = k['new']
                src_line = [l for l in st_.split(NL) if l.startswith(k['anchor'])]
                if back.count(nl_) == 1 and len(src_line) == 1:
                    back = back.replace(nl_, src_line[0], 1)
                else:
                    back = None
                    break
            r['returned_only'] = back is not None and back == comp
        else:
            comp, rows = full, frows
            r['returned_only'] = None
        cb = comp.encode('utf-8')
        r['comp_bytes'], r['comp_sha'] = len(cb), E.sha(cb)
        r['comp_lines'] = comp.count(NL)
        r['src_lines'] = st_.count(NL)
        r['rows'] = rows
        r['returned'] = [x['id'] for x in rows if x['verdict'] != 'APPLIED']
        r['returned_d'] = [x['id'] for x in rows if x['verdict'] == 'RETURNED UNDER (4)(d)']
        r['returned_b'] = [x['id'] for x in rows if x['verdict'].startswith('RETURNED (FOUND')]
        iv_s, iv_c = idvec(st_, I), idvec(comp, I)
        r['ids_src'], r['ids_comp'] = sum(iv_s), sum(iv_c)
        r['ids_risen'] = sum(1 for a, b in zip(iv_s, iv_c) if b > a)
        r['screens_src'], r['screens_comp'] = E.screened(st_)[0], E.screened(comp)[0]
        vk = [k for k in ks if k['id'].startswith('V-')]
        pv, sv = PATH_VER.search(e['new']), PATH_VER.search(src)
        vok = bool(vk) and bool(pv) and bool(sv)
        for k in vk:
            mn, ma = VER_RX.search(k['new'] or ''), VER_RX.search(k['anchor'])
            vok = vok and bool(mn) and bool(ma) and (mn.group(1), mn.group(2)) == pv.groups() and mn.group(3) == DATE \
                and (ma.group(1), ma.group(2)) == sv.groups() and int(pv.group(2)) == int(sv.group(2)) + 1 and pv.group(1) == sv.group(1)
        r['version_ok'] = vok
        r['version_keys'] = len(vk)
        if r['returned_b']:
            r['verdict'] = 'NO EDITION: KEYS RETURNED UNDER (4)(b)'
        elif skip:
            r['verdict'] = 'COMPOSED UNDER (4)(d)' if r['full_equal'] and r['returned_only'] else 'DIFFERS'
        else:
            r['verdict'] = 'EQUAL' if r['comp_sha'] == e['new_sha'] and r['comp_bytes'] == e['new_bytes'] else 'DIFFERS'
        papers.append((r, cb, st_))
    # ### the planted controls on part 2's own data
    res = [p[0] for p in papers if p[1] is not None]
    resid = [p for p in papers if p[0]['source'] == ORDER[3] and p[1] is not None]
    p_byte = None
    if resid:
        ks = [dict(k) for k in keys if k['paper'] == ORDER[3]]
        ks[0]['new'] = (ks[0]['new'] or '') + 'x'
        p_byte = E.sha(compose(resid[0][2], ks)[0]) != byp[ORDER[3]]['new_sha']
    p_abs = None
    if resid:
        ks = [dict(k) for k in keys if k['paper'] == ORDER[3]]
        ks[1]['anchor'] = ks[1]['anchor'] + ' b776 planted'
        p_abs = [x for x in compose(resid[0][2], ks)[1] if x['id'] == ks[1]['id']][0]['count'] == 0
    syn = synthetic()
    per = dict((s, sum(1 for k in keys if k['paper'] == s)) for s in ORDER)
    ctl = [('part 2 at its delivered bytes (%d bytes, sha256 %s; wanted %d, %s)' % (len(pb), E.sha(pb)[:16], PART2_BYTES, PART2_SHA),
            len(pb) == PART2_BYTES and E.sha(pb)[:16] == PART2_SHA),
           ('part 2 parsed: %d edition lines, %d heads, %d keys, %d kinds, ids unique %s, text outside the keys and heads %d characters' % (
               len(eds), len(heads), len(keys), len(set(k['kind'] for k in keys)), len(set(k['id'] for k in keys)) == len(keys),
               len(left or '')), len(eds) == 8 and len(heads) == 8 and len(keys) == 163 and left == '' and
            all(k['kind'] in KINDS for k in keys) and len(set(k['id'] for k in keys)) == len(keys)),
           ('the papers in (4)`s order (the ferry`s :5): the edition lines %s, the heads %s' % (
               'IN ORDER' if [e['src'] for e in eds] == list(ORDER) else 'NOT IN ORDER', 'IN ORDER' if heads == list(ORDER) else 'NOT IN ORDER'),
            [e['src'] for e in eds] == list(ORDER) and heads == list(ORDER)),
           ('each paper`s keys as its edition line counts them (%s)' % ', '.join('%d/%d' % (per[s], byp[s]['nkeys']) for s in ORDER if s in byp),
            all(s in byp and per[s] == byp[s]['nkeys'] for s in ORDER)),
           ('each source at the papers` HEAD %s at part 2`s size and sha256, no CR, clean in the tree: %d of 8' % (
               pp_head[:8], sum(1 for p in papers if p[0]['src_confirmed'] and p[0]['src_clean'])),
            all(p[0]['src_confirmed'] and p[0]['src_clean'] for p in papers)),
           ('each edition`s name absent at HEAD and in the tree: %d of 8' % sum(1 for p in papers if p[0]['edition_absent']),
            all(p[0]['edition_absent'] for p in papers)),
           ('each key found once but those returned under (4)(d): returned under (4)(b) %s' % (
               ', '.join('%s (%s)' % (i, r['source'].split('/')[-1]) for r in res for i in r['returned_b']) or 'none'),
            all(not r['returned_b'] for r in res) and len(res) == 8),
           ('THE COMPOSITIONS WITH EVERY KEY at part 2`s size and sha256: %d of 8' % sum(1 for r in res if r['full_equal']),
            sum(1 for r in res if r['full_equal']) == 8),
           ('(4)(d): the control paper`s edition differs from the composition with every key at S13.1`s line alone: %s' % (
               [r['returned_only'] for r in res if r['source'] == CONTROL] or ['NOT COMPOSED'])[0],
            any(r['source'] == CONTROL and r['returned_only'] is True for r in res)),
           ('the version keys: next minor, dated %s, as each edition`s name (%s)' % (
               DATE, ', '.join('%s %d' % ('OK' if r['version_ok'] else 'NOT OK', r['version_keys']) for r in res)),
            all(r['version_ok'] for r in res) and len(res) == 8),
           ('the author`s identifiers, the account and a host`s address: no count risen from source to edition (%d read, never printed; risen %d)' % (
               len(I), sum(r['ids_risen'] for r in res)), len(I) >= 4 and all(r['ids_risen'] == 0 for r in res)),
           ('the card`s screens: no edition flags more lines than its source (%s)' % ', '.join(
               '%d/%d' % (r['screens_comp'], r['screens_src']) for r in res), all(r['screens_comp'] <= r['screens_src'] for r in res)),
           ('PLANTED: one character added to a NEW of the Residue`s first key moves the composition off part 2`s digest (%s)' % p_byte,
            p_byte is True),
           ('PLANTED: the Residue`s second key with its anchor lengthened is returned with count 0 (%s)' % p_abs, p_abs is True)]
    ctl += [('SYNTHETIC: %s' % w, ok) for w, ok in syn]
    ok = all(c for _w, c in ctl)
    W = ['%s -- (R386)(4)(a) TO (d): PART 2`S KEYS APPLIED, READ %s by tools/b776_keys.py %s; the papers` repository at HEAD %s' % (
        ACT, t0, mode, pp_head[:8]), '',
        '### each paper in (4)`s order: the source at HEAD by its blob, its size and sha256; the composition`s beside part 2`s expected; the',
        '### keys returned; no line of a paper printed. (N1): each edition`s digest equal to part 2`s, or differing by keys returned under',
        '### (4)(d) alone, each printed.',
        '### THE READING`S LINEAGE: reading 1 (relay 347a2309, the dry of 15:54Z) put INSERT-AFTER after a blank line wherever its anchor line',
        '### was followed by one, 6 of 8 compositions at part 2`s digest, two one byte over at a table row ending its table; reading %d (this' % READING,
        '### run) takes part 2 :3`s "paragraph line" as its words say, a table row not one.', '']
    for r, _cb, _s in papers:
        W.append('## %s -> %s' % (r['source'], r['edition']))
        W.append('  the source: %s bytes, sha256 %s, %s lines ; confirmed %s, clean %s ; the edition`s name absent %s' % (
            r['src_bytes'], (r['src_sha'] or '-')[:16], r.get('src_lines', '-'), r['src_confirmed'], r['src_clean'], r['edition_absent']))
        if 'comp_sha' in r:
            W.append('  keys %d (part 2 names %d) ; applied %d ; returned under (4)(b) %s ; returned under (4)(d) %s' % (
                r['keys'], r['named_keys'], sum(1 for x in r['rows'] if x['verdict'] == 'APPLIED'), ', '.join(r['returned_b']) or 'none',
                ', '.join(r['returned_d']) or 'none'))
            W.append('  THE COMPOSITION WITH EVERY KEY: %d bytes, sha256 %s ; part 2`s %d bytes, %s ; %s' % (
                r['full_bytes'], r['full_sha'][:16], r['want_bytes'], r['want_sha'][:16], 'EQUAL' if r['full_equal'] else 'DIFFERS'))
            if r['returned_d']:
                W.append('  THE EDITION, S13.1 RETURNED: %d bytes, %d lines, sha256 %s ; beside part 2`s %s ; it differs from the composition '
                         'with every key at the returned line alone: %s' % (r['comp_bytes'], r['comp_lines'], r['comp_sha'][:16],
                                                                             r['want_sha'][:16], r['returned_only']))
            else:
                W.append('  THE EDITION: %d bytes, %d lines, sha256 %s' % (r['comp_bytes'], r['comp_lines'], r['comp_sha'][:16]))
            W.append('  identifiers %d in the source, %d in the edition, risen %d ; screens %d/%d ; version keys %d %s' % (
                r['ids_src'], r['ids_comp'], r['ids_risen'], r['screens_comp'], r['screens_src'], r['version_keys'],
                'OK' if r['version_ok'] else 'NOT OK'))
            for x in r['rows']:
                if x['kind'] in ('REMOVE-LINE', 'INSERT-AFTER', 'INSERT-BEFORE', 'PARAGRAPH-AFTER') or x['verdict'] != 'APPLIED' \
                        or x['how'] == 'inside a line':
                    W.append('    %-20s %-15s part 2 :%-4d count %s ; line %s ; %s ; %s ; %s' % (
                        x['id'], x['kind'], x['at'], x['count'], x['line'], x['how'], x['ctx'] or '-', x['verdict']))
        W.append('  VERDICT: %s' % r['verdict'])
        W.append('')
    W += ['## THE CONTROLS']
    W += ['  %-160s %s' % (w, 'AS WANTED' if c else 'NOT AS WANTED') for w, c in ctl]
    n_eq = sum(1 for p in papers if p[0].get('verdict') == 'EQUAL')
    n_d = sum(1 for p in papers if p[0].get('verdict') == 'COMPOSED UNDER (4)(d)')
    W += ['', '### ### **KEYS 163 IN 8 PAPERS ; APPLIED %d ; RETURNED UNDER (4)(b) %d ; RETURNED UNDER (4)(d) %d ; EDITIONS EQUAL TO PART 2 %d, '
          'COMPOSED UNDER (4)(d) %d ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
              sum(1 for r in res for x in r['rows'] if x['verdict'] == 'APPLIED'), sum(len(r['returned_b']) for r in res),
              sum(len(r['returned_d']) for r in res), n_eq, n_d, sum(1 for _w, c in ctl if c), len(ctl),
              ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD')]
    print(NL.join(W))
    if mode == 'dry':
        return 0 if ok else 1
    if not ok:
        E.die('A CONTROL NOT AS WANTED')
    for p in (EBANK, EJSON):
        if os.path.exists(p):
            E.die('%s STANDS ALREADY' % os.path.basename(p))
    sect = NL.join(W)
    if E.idcount(sect, I) or E.screened(sect)[0]:
        E.die('AN IDENTIFIER, THE ACCOUNT OR A SCREENED LINE IN THE BANK')
    wrote = []
    for r, cb, _s in papers:
        if r['verdict'] not in ('EQUAL', 'COMPOSED UNDER (4)(d)'):
            continue
        dst = os.path.join(PP, *r['edition'].split('/'))
        with open(dst, 'xb') as f:
            f.write(cb)
        back = open(dst, 'rb').read()
        r['read_back'] = E.sha(back) == r['comp_sha'] and len(back) == r['comp_bytes']
        r['source_unchanged'] = E.git(PP, 'status', '--porcelain', '--', r['source']).strip() == '' and E.sha(blob(r['source'])) == r['src_sha']
        r['written_at'] = E.utc()
        wrote.append(r)
    W += ['', '## THE WRITE: edition | bytes | sha256 | read back | the source unchanged | at']
    W += ['  %s | %d | %s | %s | %s | %s' % (r['edition'], r['comp_bytes'], r['comp_sha'][:16], 'EQUAL' if r['read_back'] else 'DIFFERS',
                                          r['source_unchanged'], r['written_at']) for r in wrote]
    W += ['', '### ### **EDITIONS WRITTEN %d OF 8, EACH A NEW FILE BESIDE ITS SOURCE ; READ BACK EQUAL %d ; SOURCES UNCHANGED %d.**' % (
        len(wrote), sum(1 for r in wrote if r['read_back']), sum(1 for r in wrote if r['source_unchanged']))]
    with open(EBANK, 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(W) + NL)
    J = dict(act=ACT, at=E.utc(), pp_head=pp_head, part2_sha256=E.sha(pb), controls=[[w, c] for w, c in ctl],
             papers=[dict((k, v) for k, v in r.items()) for r, _cb, _s in papers])
    with open(EJSON, 'x', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(J, ensure_ascii=False, indent=1) + NL)
    print('')
    print(NL.join(W[-(len(wrote) + 3):]))
    print('written the editions in the papers` repository; data/b776_editions.txt and .json')
    return 0 if all(r['read_back'] and r['source_unchanged'] for r in wrote) else 1


# ================================================================================ AMENDMENT 1 TO (R386): KEY S13.2 IN S13.1'S PLACE
# ### Written by the Edit tool after the author's word on question 3 (data/b776_author_words_preseal.txt :15-:28) and committed before its
# ### run. (ii): the key S13.2, read from the words bank in part 2's own key form (KEY_RX), taken at S13.1's place in part 2's order for the
# ### control paper. (iii): the control paper composed again from v1.0 at the papers' HEAD (part 2's size and sha256), every other key of
# ### part 2 standing, and set beside the amendment's expected composition, 66,923 bytes, sha256 1813eba5...; the v1.1 that (4) wrote read
# ### at HEAD first, equal to the composition with S13.1 returned. Equal, with SRC-51 FOUND by the third form of the finder (amendment 1 (i),
# ### data/b776_sources_find_3.txt): v1.1 written in its place (`write`, the one file the route writes in the papers), read back, v1.0 unchanged;
# ### data/b776_amend1.txt and .json. SRC-51 not FOUND: nothing written ((i): "(ii) does not apply"). No line of a paper printed or banked.
AWORDS = os.path.join(D, 'b776_author_words_preseal.txt')
AMEND_HEAD = 'AMENDMENT 1 TO (R386), the author\'s word of 2026-12-03'
A_ID, A_FOR = 'S13.2', 'S13.1'
A_BYTES, A_SHA = 66923, '1813eba54bcc13940336c7b24d33ec87fe8c69eea38b0cb0f55c093f22856ade'
ABANK, AJSON = os.path.join(D, 'b776_amend1.txt'), os.path.join(D, 'b776_amend1.json')
FIND3 = os.path.join(D, 'b776_sources_find_3.txt')
FIND3_RX = re.compile(r'^  SRC-51 \| file 1 \| 892,352 bytes \| 94378db3bba5d58f \| FOUND \| (94378db3bba5d58f[0-9a-f]{48}) \|', re.M)
OLD_V11 = 'ff5ac830d8a69d1f'   # ### data/b776_editions.txt: the control paper's v1.1 as (4) wrote it, S13.1 returned


def amend_key(words=None):
    w = open(AWORDS, encoding='utf-8').read() if words is None else words
    if w.count(AMEND_HEAD) != 1:
        return None, 'the amendment`s head read %d times in the words bank' % w.count(AMEND_HEAD)
    ms = list(KEY_RX.finditer(w[w.find(AMEND_HEAD):]))
    if len(ms) != 1:
        return None, '%d keys read in the amendment' % len(ms)
    m = ms[0]
    return dict(id=m.group('id').strip(), kind=m.group('kind'), item=m.group('item').strip(), ref=m.group('ref').strip(),
                anchor=m.group('anchor'), new=m.group('new'), paper=CONTROL, at=None, span=None), None


def amend1(mode):
    t0 = E.utc()
    pb = open(PART2, 'rb').read()
    eds, _heads, keys, _left = parse(pb.decode('utf-8'))
    e = [x for x in eds if x['src'] == CONTROL][0]
    ks = [k for k in keys if k['paper'] == CONTROL]
    ak, why = amend_key()
    pos = [i for i, k in enumerate(ks) if k['id'] == A_FOR]
    sb = blob(CONTROL)
    st_ = sb.decode('utf-8')
    full, _r0 = compose(st_, ks)
    old, _r1 = compose(st_, ks, (A_FOR,))
    ks2 = list(ks)
    if ak and len(pos) == 1:
        ks2[pos[0]] = ak
    comp, rows = compose(st_, ks2)
    cb = comp.encode('utf-8')
    cur = blob(e['new'])
    wp = os.path.join(PP, *e['new'].split('/'))
    work = open(wp, 'rb').read() if os.path.isfile(wp) else None
    OL, CL = old.split(NL), comp.split(NL)
    diff = [i for i in range(max(len(OL), len(CL))) if i >= len(OL) or i >= len(CL) or OL[i] != CL[i]]
    f3 = open(FIND3, encoding='utf-8').read() if os.path.isfile(FIND3) else ''
    m3 = FIND3_RX.search(f3)
    c3 = re.search(r'CONTROLS (\d+) OF (\d+) AS WANTED', f3)
    I = ids()
    iv_o, iv_c = idvec(old, I), idvec(comp, I)
    s13 = [k for k in ks if k['id'] == A_FOR]
    ctl = [('part 2 at its delivered bytes (%d, sha256 %s)' % (len(pb), E.sha(pb)[:16]), len(pb) == PART2_BYTES and E.sha(pb)[:16] == PART2_SHA),
           ('the amendment`s key read once from the words bank: %s, %s, %s' % ((ak or {}).get('id'), (ak or {}).get('kind'), (ak or {}).get('item')) if ak else
            'the amendment`s key: %s' % why, bool(ak) and ak['id'] == A_ID and ak['kind'] == 'REPLACE-LINE' and ak['item'] == '[S13]' and ak['new']),
           ('S13.1 read once among part 2`s %d keys for the control paper, at place %s ; S13.2`s anchor S13.1`s, or the opening of it' % (
               len(ks), pos[0] + 1 if pos else '-'), len(pos) == 1 and bool(ak) and s13[0]['anchor'].startswith(ak['anchor'])),
           ('v1.0 at the papers` HEAD at part 2`s size and sha256, no CR, clean in the tree',
            len(sb) == e['src_bytes'] and E.sha(sb) == e['src_sha'] and b'\r' not in sb and E.git(PP, 'status', '--porcelain', '--', CONTROL).strip() == ''),
           ('the composition with every key of part 2 at part 2`s size and sha256 (%s)' % e['new_sha'][:16],
            len(full.encode('utf-8')) == e['new_bytes'] and E.sha(full) == e['new_sha']),
           ('v1.1 as (4) wrote it: its blob at HEAD, its working file and the composition with S13.1 returned, equal, opening %s' % OLD_V11,
            cur is not None and cur == work and cur == old.encode('utf-8') and E.sha(cur).startswith(OLD_V11)),
           ('every key applied in the composition with S13.2: %d of %d' % (sum(1 for r in rows if r['verdict'] == 'APPLIED'), len(rows)),
            all(r['verdict'] == 'APPLIED' for r in rows) and len(rows) == len(ks)),
           ('the composition differs from v1.1 at one line, S13`s, alone (lines %s)' % ([i + 1 for i in diff][:4]),
            len(diff) == 1 and len(OL) == len(CL) and bool(ak) and OL[diff[0]].startswith(ak['anchor']) and CL[diff[0]] == ak['new']),
           ('the author`s identifiers, the account and a host`s address not risen (v1.1 %d, the composition %d)' % (sum(iv_o), sum(iv_c)),
            all(b <= a for a, b in zip(iv_o, iv_c))),
           ('SRC-51 FOUND by the third form, its controls %s' % ('%s of %s' % c3.groups() if c3 else '-'), bool(m3) and bool(c3) and c3.group(1) == c3.group(2) == '5')]
    ok = all(v for _w, v in ctl)
    equal = len(cb) == A_BYTES and E.sha(cb) == A_SHA
    out = ['b776 -- AMENDMENT 1 TO (R386), (ii) AND (iii): KEY S13.2 IN S13.1`S PLACE; THE CONTROL PAPER`S v1.1 COMPOSED AGAIN FROM v1.0 BY PART 2 (%s)' % t0,
           '### written by tools/b776_keys.py amend1, committed before its run, after the author`s word on question 3 (data/b776_author_words_preseal.txt :15-:28).',
           '### No line of a paper printed: keys by id and kind, texts by size and sha256.', '', '## THE CONTROLS']
    out += ['  %-150s %s' % (w, 'AS WANTED' if v else 'NOT AS WANTED') for w, v in ctl]
    out += ['', '## THE COMPOSITION',
            '  %s from %s (%d bytes, %s) by part 2`s %d keys for the control paper, S13.2 at S13.1`s place %d: %d bytes, sha256 %s' % (
                e['new'], CONTROL, len(sb), E.sha(sb)[:16], len(ks), pos[0] + 1 if pos else 0, len(cb), E.sha(cb)),
            '  the amendment`s expected composition: %d bytes, sha256 %s -- %s' % (A_BYTES, A_SHA, 'EQUAL' if equal else '### DIFFERS'),
            '  beside: part 2`s composition with S13.1, %d bytes, %s ; v1.1 as (4) wrote it, S13.1 returned, %d bytes, %s' % (
                e['new_bytes'], e['new_sha'][:16], len(cur or b''), E.sha(cur or b'')[:16]),
            '  no other key of the control paper returned under (4)(d): the closing prints no second digest beside this one']
    v = '### ### **AMENDMENT 1 (ii) AND (iii): KEY S13.2 APPLIED IN S13.1`S PLACE ; THE COMPOSITION %d BYTES, sha256 %s, %s THE AMENDMENT`S ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
        len(cb), E.sha(cb)[:16], 'EQUAL TO' if equal else 'DIFFERS FROM', sum(1 for _w, x in ctl if x), len(ctl),
        ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok and equal else 'HELD, NOTHING WRITTEN')
    out += ['', v]
    print(NL.join(out))
    if mode == 'dry' or not (ok and equal):
        return 0 if ok and equal else 1
    if os.path.exists(ABANK) or os.path.exists(AJSON):
        sys.exit('### data/b776_amend1.txt OR .json STANDS -- NOTHING WRITTEN')
    with open(wp, 'wb') as fh:
        fh.write(cb)
    back = open(wp, 'rb').read()
    src_same = blob(CONTROL) == sb and open(os.path.join(PP, *CONTROL.split('/')), 'rb').read() == sb
    tail = '  written %s in its place: %d bytes, read back %s ; v1.0 unchanged at HEAD and in the tree %s' % (
        e['new'], len(back), 'EQUAL' if back == cb else 'DIFFERS', src_same)
    with open(ABANK, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(NL.join(out + [tail]) + NL)
    J = dict(act=ACT, at=t0, edition=e['new'], source=CONTROL, key=dict((k, v) for k, v in ak.items() if k not in ('span',)), at_place=pos[0] + 1,
             comp_bytes=len(cb), comp_sha=E.sha(cb), expected_bytes=A_BYTES, expected_sha=A_SHA, equal=equal, written=back == cb,
             previous_sha=E.sha(cur), part2_sha=e['new_sha'], source_unchanged=src_same, controls=[dict(what=w, ok=x) for w, x in ctl])
    with open(AJSON, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(json.dumps(J, ensure_ascii=False, indent=1) + NL)
    print(tail)
    print('written data/b776_amend1.txt and .json')
    return 0 if back == cb and src_same else 1


# ================================================================================ AMENDMENT 2 TO (R386): KEYS A2.1 AND A2.2 ON THE BOOK'S v6.1
# ### Written by the Edit tool after the author's word on question 5 (data/b776_author_words_preseal.txt :38-:52) and committed before its
# ### run. Its 2.: two keys in part 2's own key form (KEY_RX), read from the word's own block of the words bank, "against the composition of
# ### v6.1 (274544 bytes, sha256 95784a6aae3ccfd5), each anchor found once". Its 3.: "composed again as amendment 1 composed the control
# ### paper": v6.1 composed from v6.0 at the papers' HEAD by part 2's keys for the book (the composition at part 2's size and sha256, equal to
# ### v6.1 at HEAD and its working file), then A2.1 and A2.2 applied in the word's order, each at the line the word names (:284, :155), and set
# ### beside the expected composition, 274,613 bytes, sha256 7f6773f3...; "a composition at another digest is not committed and is reported".
# ### Equal: v6.1 written in its place (`write`, the one file the route writes in the papers), read back, v6.0 unchanged; data/b776_amend2.txt
# ### and .json. No line of a paper printed or banked.
A2_HEAD = 'This is amendment 2 to (R386), and my word for question 5.'
A2_IDS = ('A2.1', 'A2.2')
A2_LINES = {'A2.1': 284, 'A2.2': 155}
A2_BYTES, A2_SHA = 274613, '7f6773f395fdf2c48a3e02b54bbc699d999730f4cecf9f5cc8797258502dbad6'
A2_BASE = '95784a6aae3ccfd5'
A2BANK, A2JSON = os.path.join(D, 'b776_amend2.txt'), os.path.join(D, 'b776_amend2.json')
BOOK = ORDER[0]


def amend2_keys(words=None):
    w = open(AWORDS, encoding='utf-8').read() if words is None else words
    if w.count(A2_HEAD) != 1:
        return None, 'the amendment`s head read %d times in the words bank' % w.count(A2_HEAD)
    blk = w[w.find(A2_HEAD):]
    j = blk.find(NL + '## APPENDED BY')
    blk = blk if j < 0 else blk[:j]
    ks = [dict(id=m.group('id').strip(), kind=m.group('kind'), item=m.group('item').strip(), ref=m.group('ref').strip(),
               anchor=m.group('anchor'), new=m.group('new'), paper=BOOK, at=None, span=None) for m in KEY_RX.finditer(blk)]
    if [k['id'] for k in ks] != list(A2_IDS):
        return None, 'the keys read in the amendment`s block: %s' % [k['id'] for k in ks]
    return ks, None


def amend2(mode):
    t0 = E.utc()
    pb = open(PART2, 'rb').read()
    eds, _heads, keys, _left = parse(pb.decode('utf-8'))
    e = [x for x in eds if x['src'] == BOOK][0]
    ks = [k for k in keys if k['paper'] == BOOK]
    aks, why = amend2_keys()
    sb = blob(BOOK)
    base, rows0 = compose(sb.decode('utf-8'), ks)
    cur = blob(e['new'])
    wp = os.path.join(PP, *e['new'].split('/'))
    work = open(wp, 'rb').read() if os.path.isfile(wp) else None
    comp, arows = base, []
    for k in (aks or []):
        nt, n, ln, how, _ctx = apply_key(comp, k)
        arows.append(dict(id=k['id'], kind=k['kind'], item=k['item'], count=n, line=ln, how=how))
        if n == 1:
            comp = nt
    cb = comp.encode('utf-8')
    BL, CL = base.split(NL), comp.split(NL)
    diff = [i + 1 for i in range(max(len(BL), len(CL))) if i >= len(BL) or i >= len(CL) or BL[i] != CL[i]]
    I = ids()
    iv_b, iv_c = idvec(base, I), idvec(comp, I)
    pt, pn, _pl, _ph, _pc = apply_key('the anchor and the anchor', dict(kind='REPLACE-PART', anchor='the anchor', new='x'))
    ctl = [('part 2 at its delivered bytes (%d, sha256 %s)' % (len(pb), E.sha(pb)[:16]), len(pb) == PART2_BYTES and E.sha(pb)[:16] == PART2_SHA),
           ('the amendment`s keys read once each from its own block of the words bank: %s' % (', '.join('%s %s %s' % (k['id'], k['kind'], k['item'])
            for k in aks) if aks else why), bool(aks) and all(k['kind'] == 'REPLACE-PART' and k['new'] for k in aks)),
           ('v6.0 at the papers` HEAD at part 2`s size and sha256, no CR, clean in the tree',
            sb is not None and len(sb) == e['src_bytes'] and E.sha(sb) == e['src_sha'] and b'\r' not in sb
            and E.git(PP, 'status', '--porcelain', '--', BOOK).strip() == ''),
           ('the composition by part 2`s %d keys for the book at part 2`s size and sha256 (%s), every key applied' % (len(ks), e['new_sha'][:16]),
            len(base.encode('utf-8')) == e['new_bytes'] and E.sha(base) == e['new_sha'] and e['new_sha'].startswith(A2_BASE)
            and all(r['verdict'] == 'APPLIED' for r in rows0)),
           ('v6.1 as (4) wrote it: its blob at HEAD, its working file and that composition, equal, opening %s' % A2_BASE,
            cur is not None and cur == work and cur == base.encode('utf-8')),
           ('each of the amendment`s anchors found once in that composition, at the line the word names (%s)' % ', '.join(
               '%s :%s' % (r['id'], r['line']) for r in arows), len(arows) == 2 and all(r['count'] == 1 and r['line'] == A2_LINES[r['id']] for r in arows)),
           ('the composition differs from v6.1 at the two lines alone (%s), the line count unchanged' % diff,
            diff == sorted(A2_LINES.values()) and len(BL) == len(CL)
            and all(k['new'] in CL[A2_LINES[k['id']] - 1] and k['anchor'] not in CL[A2_LINES[k['id']] - 1] for k in (aks or []))),
           ('the author`s identifiers, the account and a host`s address not risen (v6.1 %d, the composition %d)' % (sum(iv_b), sum(iv_c)),
            all(b <= a for a, b in zip(iv_b, iv_c))),
           ('PLANTED: an anchor found twice is not applied (a REPLACE-PART on a text of the seat`s own)', pt is None and pn == 2)]
    ok = all(v for _w, v in ctl)
    equal = len(cb) == A2_BYTES and E.sha(cb) == A2_SHA
    out = ['b776 -- AMENDMENT 2 TO (R386), 2. AND 3.: KEYS A2.1 AND A2.2 ON THE BOOK`S v6.1; A PLACE TO STAND v6.1 COMPOSED AGAIN FROM v6.0 BY PART 2 '
           'AND THE TWO KEYS (%s)' % t0,
           '### written by tools/b776_keys.py amend2, committed before its run, after the author`s word on question 5 (data/b776_author_words_preseal.txt :38-:52).',
           '### No line of a paper printed: keys by id and kind, texts by size and sha256.', '', '## THE CONTROLS']
    out += ['  %-150s %s' % (w, 'AS WANTED' if v else 'NOT AS WANTED') for w, v in ctl]
    out += ['', '## THE COMPOSITION',
            '  %s from %s (%d bytes, %s) by part 2`s %d keys for the book (%d bytes, %s), then %s: %d bytes, sha256 %s' % (
                e['new'], BOOK, len(sb or b''), E.sha(sb or b'')[:16], len(ks), e['new_bytes'], e['new_sha'][:16],
                ' and '.join('%s at :%s' % (r['id'], r['line']) for r in arows) or 'no key of the amendment', len(cb), E.sha(cb)),
            '  the amendment`s expected composition: %d bytes, sha256 %s -- %s' % (A2_BYTES, A2_SHA, 'EQUAL' if equal else '### DIFFERS'),
            '  no key of the book returned under (4)(d): the closing prints part 2`s digest beside this one, the two keys of the amendment between them']
    v = '### ### **AMENDMENT 2, 2. AND 3.: KEYS A2.1 AND A2.2 APPLIED ON v6.1 ; THE COMPOSITION %d BYTES, sha256 %s, %s THE AMENDMENT`S ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
        len(cb), E.sha(cb)[:16], 'EQUAL TO' if equal else 'DIFFERS FROM', sum(1 for _w, x in ctl if x), len(ctl),
        ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok and equal else 'HELD, NOTHING WRITTEN')
    out += ['', v]
    print(NL.join(out))
    if mode == 'dry' or not (ok and equal):
        return 0 if ok and equal else 1
    if os.path.exists(A2BANK) or os.path.exists(A2JSON):
        sys.exit('### data/b776_amend2.txt OR .json STANDS -- NOTHING WRITTEN')
    with open(wp, 'wb') as fh:
        fh.write(cb)
    back = open(wp, 'rb').read()
    src_same = blob(BOOK) == sb and open(os.path.join(PP, *BOOK.split('/')), 'rb').read() == sb
    tail = '  written %s in its place: %d bytes, read back %s ; v6.0 unchanged at HEAD and in the tree %s' % (
        e['new'], len(back), 'EQUAL' if back == cb else 'DIFFERS', src_same)
    with open(A2BANK, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(NL.join(out + [tail]) + NL)
    J = dict(act=ACT, at=t0, edition=e['new'], source=BOOK, keys=[dict((k, v) for k, v in x.items() if k not in ('span',)) for x in aks],
             applied=arows, comp_bytes=len(cb), comp_sha=E.sha(cb), expected_bytes=A2_BYTES, expected_sha=A2_SHA, equal=equal,
             written=back == cb, previous_sha=E.sha(cur), part2_sha=e['new_sha'], part2_keys=len(ks), source_unchanged=src_same,
             controls=[dict(what=w, ok=x) for w, x in ctl])
    with open(A2JSON, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(json.dumps(J, ensure_ascii=False, indent=1) + NL)
    print(tail)
    print('written data/b776_amend2.txt and .json')
    return 0 if back == cb and src_same else 1


def main(argv):
    if len(argv) == 1 and argv[0] in ('dry', 'write'):
        return run(argv[0])
    if len(argv) == 2 and argv[0] == 'amend1' and argv[1] in ('dry', 'write'):
        return amend1(argv[1])
    if len(argv) == 2 and argv[0] == 'amend2' and argv[1] in ('dry', 'write'):
        return amend2(argv[1])
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
