# -*- coding: utf-8 -*-
"""tools/b779_keys.py -- b779, (R389)(5)(a) to (e): PART 2'S 161 KEYS APPLIED TO THE EIGHT SOURCES, EACH EDITION A NEW FILE BESIDE ITS SOURCE.

tools/b777_keys.py under this act's name ((R389)(5)(a)), its composer unchanged. Taken from b778's copy (tools/b778_keys.py, b777's under
that act's name, its composer unchanged: the two read line by line at b779, their differences b778's figures, its declarations control and
its version keys read by their label "version"), its figures set for this act. Part 2 of (R389) takes part 2 of (R386)'s rule whole
(data/b779_keys.txt :3) and uses two kinds alone (REPLACE-PART, REPLACE-LINE). b776's words follow.

Committed before its run. Part 2 (data/b779_keys.txt, 110,507 bytes, sha256 da59ee6e38914976) is read as
its head (:3) defines it: keys applied in the file's order, paper by paper, each to the text as the keys before it left it; REPLACE-PART's
anchor a run of characters that may span lines; every other kind's anchor the opening of a line, and where no line opens with it, a run
inside one line; found once, applied; found not at all or more than once, returned with its id and count, and that paper takes no edition.
The kinds as b776's part 2 words them: REPLACE-PART the anchor replaced by NEW; REPLACE-LINE the line replaced by NEW (NEW's lines);
APPEND-TO-LINE a space and NEW at the line's end; REMOVE-LINE the line removed, with the blank line after it where the line stands between
two blank lines; INSERT-AFTER NEW as a new line after the line, after a blank line where the anchor line is a paragraph line (not a table
row, list item or heading) followed by a blank line (reading 2, the lineage at READING); INSERT-BEFORE NEW as a new line before the line;
PARAGRAPH-AFTER a blank line and NEW after the line. Part 2 of (R389) uses REPLACE-PART and REPLACE-LINE alone; the others are kept and
tested on the seat's own texts (SYNTHETIC).

  dry      the eight compositions in (5)'s order (part 2's order), each source read at the papers' HEAD by its blob and confirmed
           by part 2's size and sha256; each key's count; each composition's size and sha256 beside part 2's; the controls; nothing written
  write    the same; then, every control as wanted, each edition written as a new file at the name part 2 gives (mode x), read back, the
           source unchanged; data/b779_editions.txt and .json

(5)(d) at this act: every row of part 3's block [SRC] reads FOUND (data/b779_sources_find.txt, FOUND 18 ; NOT ENTERED 0), so no key is
returned on that ground (data/b779_misses.txt (4)); a control reads the finder's foot. (5)(e): key T40-18 read against
riemannXi_deriv_re_eq_zero at SIDE-explicit-formula v0.47, and keys P14-03 and R24-04 against residue_irreducible at SIDE-lv-conservation
v0.15.0, before this tool runs (data/b779_declarations.txt), each found as the key gives it, so none returned on that ground; a control
reads that bank's foot. (5)(b): a key found not once is returned with its id and count, and that paper takes no edition. (5)(c): the
version keys are those part 2 labels "version", one in each paper, dated 2026-12-04; the new version is the edition's name's and the
anchor's the source's, each read in any number of parts (Which Structure Confines goes from v3.0.0 to v3.1.0), the new above the old: part 2
moves two papers by a major version (The Third Identity Element v3.0 to v4.0, the retitled paper v4.0 to v5.0), where b778's control read
the next minor in two parts alone. The changed reading is tried on keys of the seat's own (PLANTED VERSION): two shapes it must pass and
four it must refuse.

No line of a paper is printed or banked: keys by id, kind, count and line number; texts by size and sha256. The author's identifiers, the
account and a host's address counted in each source and composition, never printed; the bank refused while a host form stands in it (N5).
No git write; nothing fetched; no kernel read.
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
import b779_worklist as K   # noqa: E402
import b773_errata as E     # noqa: E402

ACT, NL, PP = 'b779', '\n', K.PP
PART2, PART2_SHA, PART2_BYTES = os.path.join(D, 'b779_keys.txt'), 'da59ee6e38914976', 110507
FIND = os.path.join(D, 'b779_sources_find.txt')
DECL = os.path.join(D, 'b779_declarations.txt')
N_PAPERS, N_KEYS = 8, 161
EBANK, EJSON = os.path.join(D, 'b779_editions.txt'), os.path.join(D, 'b779_editions.json')
DATE = '2026-12-04'
KINDS = ('REPLACE-PART', 'REPLACE-LINE', 'APPEND-TO-LINE', 'REMOVE-LINE', 'INSERT-AFTER', 'INSERT-BEFORE', 'PARAGRAPH-AFTER')
# ### (5)'s order: part 2's ((R389)(5) "by part 2, in its order"; the gate's order is (7)'s, apart: Paths, the Residue, the Instructions,
# ### Spectral, Which, Exhaustive, Silence, the Third Identity Element)
ORDER = ('phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_3.md', 'phase1.5/proofs/THE_RESIDUE_OF_RH_v2_3.md',
         'day1/Third_Identity_Element_v3_0.md', 'day1/Seven_Mechanism_Classes_v4_0.md', 'day1/Spectral_Inertness_v3_0.md',
         'day1/Which_Structure_Confines_v3_0_0.md', 'day1/Exhaustive_Enumeration_v3_0.md', 'day1/Silence_of_Foundations_v3_0.md')
RESIDUE = ORDER[1]
RETURNED = {}   # ### (5)(d): no row of [SRC] NOT ENTERED ; (5)(e): T40-18, P14-03 and R24-04 found as the keys give them (data/b779_declarations.txt)
HEAD_RX = re.compile(r'^  (\S+\.md) : (\d+) bytes, sha256 ([0-9a-f]{64}) -> (\S+\.md) : (\d+) bytes, sha256 ([0-9a-f]{64}) ; keys (\d+)$',
                     re.M)
SEC_RX = re.compile(r'^==== (\S+) ====$', re.M)
KEY_RX = re.compile(r'^KEY (?P<id>[^|\n]+?) \| (?P<kind>[A-Z-]+) \| (?P<item>[^|\n]*?) \| (?P<ref>[^\n]*)\nANCHOR>>(?P<anchor>.*?)<<ANCHOR'
                    r'(?:\nNEW>>(?P<new>.*?)<<NEW)?', re.S | re.M)
VER_RX = re.compile(r'v(\d+(?:\.\d+)+), (\d{4}-\d\d-\d\d)')   # ### b779: a version in any number of parts (v3.1.0)
PATH_VER = re.compile(r'_v(\d+(?:_\d+)+)\.md$')


def vtuple(s, sep):
    return tuple(int(x) for x in s.split(sep))


def version_ok(vk, enew, src):
    """(5)(c) at b779: each version key's NEW the edition's name's version dated DATE, its anchor the source's name's, the new above the old"""
    pv, sv = PATH_VER.search(enew), PATH_VER.search(src)
    vok = bool(vk) and bool(pv) and bool(sv)
    for k in vk:
        mn, ma = VER_RX.search(k['new'] or ''), VER_RX.search(k['anchor'])
        vok = vok and bool(mn) and bool(ma) and vtuple(mn.group(1), '.') == vtuple(pv.group(1), '_') and mn.group(2) == DATE \
            and vtuple(ma.group(1), '.') == vtuple(sv.group(1), '_') and vtuple(pv.group(1), '_') > vtuple(sv.group(1), '_')
    return vok


def version_planted():
    """the version reading on keys of the seat's own: (words, got, wanted)"""
    s, n = 'day1/X_v3_0_0.md', 'day1/X_v3_1_0.md'
    def k(anchor, new):
        return [dict(anchor=anchor, new=new)]
    return [('three parts, the new above the old, dated %s, read OK' % DATE, version_ok(k('v3.0.0, 2026-12-02', 'v3.1.0, %s' % DATE), n, s), True),
            ('a major step in two parts (v3.0 to v4.0) read OK', version_ok(k('v3.0, 2026-12-02', 'v4.0, %s' % DATE), 'a/Y_v4_0.md', 'a/Y_v3_0.md'), True),
            ('a NEW dated the day before read NOT OK', version_ok(k('v3.0.0, 2026-12-02', 'v3.1.0, 2026-12-03'), n, s), False),
            ('a new version not above the old read NOT OK', version_ok(k('v3.1.0, 2026-12-02', 'v3.1.0, %s' % DATE), 'day1/X_v3_1_0.md', 'day1/X_v3_1_0.md'), False),
            ('a NEW not the edition`s name read NOT OK', version_ok(k('v3.0.0, 2026-12-02', 'v3.2.0, %s' % DATE), n, s), False),
            ('no version key read NOT OK', version_ok([], n, s), False)]


def ids():
    import b779_address_scan as SC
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
            rows.append(dict(id=k['id'], kind=k['kind'], at=k['at'], count=None, line=None, how='-', ctx='', verdict='RETURNED UNDER (5)(d)'))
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
        r['returned_d'] = [x['id'] for x in rows if x['verdict'] == 'RETURNED UNDER (5)(d)']
        r['returned_b'] = [x['id'] for x in rows if x['verdict'].startswith('RETURNED (FOUND')]
        iv_s, iv_c = idvec(st_, I), idvec(comp, I)
        r['ids_src'], r['ids_comp'] = sum(iv_s), sum(iv_c)
        r['ids_risen'] = sum(1 for a, b in zip(iv_s, iv_c) if b > a)
        r['screens_src'], r['screens_comp'] = E.screened(st_)[0], E.screened(comp)[0]
        vk = [k for k in ks if k['item'] == 'version']   # ### (5)(c): part 2 of (R389) labels its version keys "version" (b777's ids opened V-)
        r['version_ok'] = version_ok(vk, e['new'], src)
        r['version_keys'] = len(vk)
        if r['returned_b']:
            r['verdict'] = 'NO EDITION: KEYS RETURNED UNDER (5)(b)'
        elif skip:
            r['verdict'] = 'COMPOSED UNDER (5)(d)' if r['full_equal'] and r['returned_only'] else 'DIFFERS'
        else:
            r['verdict'] = 'EQUAL' if r['comp_sha'] == e['new_sha'] and r['comp_bytes'] == e['new_bytes'] else 'DIFFERS'
        papers.append((r, cb, st_))
    # ### the planted controls on part 2's own data
    res = [p[0] for p in papers if p[1] is not None]
    resid = [p for p in papers if p[0]['source'] == RESIDUE and p[1] is not None]
    p_byte = None
    if resid:
        ks = [dict(k) for k in keys if k['paper'] == RESIDUE]
        ks[0]['new'] = (ks[0]['new'] or '') + 'x'
        p_byte = E.sha(compose(resid[0][2], ks)[0]) != byp[RESIDUE]['new_sha']
    p_abs = None
    if resid:
        ks = [dict(k) for k in keys if k['paper'] == RESIDUE]
        ks[1]['anchor'] = ks[1]['anchor'] + ' b779 planted'
        p_abs = [x for x in compose(resid[0][2], ks)[1] if x['id'] == ks[1]['id']][0]['count'] == 0
    syn = synthetic()
    ft = open(FIND, encoding='utf-8').read()
    fm = re.search(r'FOUND (\d+) ; NOT ENTERED (\d+) ;', ft)
    find_ok = bool(fm) and fm.group(1) == '18' and fm.group(2) == '0'
    dt = open(DECL, encoding='utf-8').read() if os.path.exists(DECL) else ''
    decl_ok = 'RETURNED UNDER (5)(e) NONE ; THE CONTROL AS WANTED' in dt and dt.count('VERDICT: FOUND AS THE KEY GIVES IT') == 1 \
        and dt.count('VERDICT: FOUND AS THE KEYS GIVE IT') == 1 and 'NOTHING WRITTEN TO A KERNEL' in dt
    per = dict((s, sum(1 for k in keys if k['paper'] == s)) for s in ORDER)
    ctl = [('part 2 at its delivered bytes (%d bytes, sha256 %s; wanted %d, %s)' % (len(pb), E.sha(pb)[:16], PART2_BYTES, PART2_SHA),
            len(pb) == PART2_BYTES and E.sha(pb)[:16] == PART2_SHA),
           ('part 2 parsed: %d edition lines, %d heads, %d keys, %d kinds, ids unique %s, text outside the keys and heads %d characters' % (
               len(eds), len(heads), len(keys), len(set(k['kind'] for k in keys)), len(set(k['id'] for k in keys)) == len(keys),
               len(left or '')), len(eds) == N_PAPERS and len(heads) == N_PAPERS and len(keys) == N_KEYS and left == '' and
            all(k['kind'] in KINDS for k in keys) and len(set(k['id'] for k in keys)) == len(keys)),
           ('the papers in (5)`s order (part 2`s): the edition lines %s, the heads %s' % (
               'IN ORDER' if [e['src'] for e in eds] == list(ORDER) else 'NOT IN ORDER', 'IN ORDER' if heads == list(ORDER) else 'NOT IN ORDER'),
            [e['src'] for e in eds] == list(ORDER) and heads == list(ORDER)),
           ('each paper`s keys as its edition line counts them (%s)' % ', '.join('%d/%d' % (per[s], byp[s]['nkeys']) for s in ORDER if s in byp),
            all(s in byp and per[s] == byp[s]['nkeys'] for s in ORDER)),
           ('each source at the papers` HEAD %s at part 2`s size and sha256, no CR, clean in the tree: %d of 8' % (
               pp_head[:8], sum(1 for p in papers if p[0]['src_confirmed'] and p[0]['src_clean'])),
            all(p[0]['src_confirmed'] and p[0]['src_clean'] for p in papers)),
           ('each edition`s name absent at HEAD and in the tree: %d of 8' % sum(1 for p in papers if p[0]['edition_absent']),
            all(p[0]['edition_absent'] for p in papers)),
           ('each key found once but those returned under (5)(d): returned under (5)(b) %s' % (
               ', '.join('%s (%s)' % (i, r['source'].split('/')[-1]) for r in res for i in r['returned_b']) or 'none'),
            all(not r['returned_b'] for r in res) and len(res) == N_PAPERS),
           ('THE COMPOSITIONS WITH EVERY KEY at part 2`s size and sha256: %d of 8' % sum(1 for r in res if r['full_equal']),
            sum(1 for r in res if r['full_equal']) == N_PAPERS),
           ('(5)(d): the finder`s foot reads FOUND 18 ; NOT ENTERED 0 (data/b779_sources_find.txt), so no key returned on that ground: %s' % (
               fm.group(0) if fm else 'NOT READ'), find_ok and not RETURNED),
           ('(5)(e): the declarations bank reads T40-18, P14-03 and R24-04 found as the keys give them, none returned, its control as wanted '
            '(data/b779_declarations.txt): %s' % ('READ SO' if decl_ok else 'NOT READ SO'), decl_ok and not RETURNED),
           ('the version keys: dated %s, the new as each edition`s name and above the source`s, the old as the source`s name (%s)' % (
               DATE, ', '.join('%s %d' % ('OK' if r['version_ok'] else 'NOT OK', r['version_keys']) for r in res)),
            all(r['version_ok'] for r in res) and len(res) == N_PAPERS),
           ('the author`s identifiers, the account and a host`s address: no count risen from source to edition (%d read, never printed; risen %d)' % (
               len(I), sum(r['ids_risen'] for r in res)), len(I) >= 4 and all(r['ids_risen'] == 0 for r in res)),
           ('the card`s screens: no edition flags more lines than its source (%s)' % ', '.join(
               '%d/%d' % (r['screens_comp'], r['screens_src']) for r in res), all(r['screens_comp'] <= r['screens_src'] for r in res)),
           ('PLANTED: one character added to a NEW of the Residue`s first key moves the composition off part 2`s digest (%s)' % p_byte,
            p_byte is True),
           ('PLANTED: the Residue`s second key with its anchor lengthened is returned with count 0 (%s)' % p_abs, p_abs is True)]
    ctl += [('SYNTHETIC: %s' % w, ok) for w, ok in syn]
    ctl += [('PLANTED VERSION: %s (%s)' % (w, got), got is want) for w, got, want in version_planted()]
    ok = all(c for _w, c in ctl)
    W = ['%s -- (R389)(5)(a) TO (e): PART 2`S KEYS APPLIED, READ %s by tools/b779_keys.py %s; the papers` repository at HEAD %s' % (
        ACT, t0, mode, pp_head[:8]), '',
        '### each paper in (5)`s order: the source at HEAD by its blob, its size and sha256; the composition`s beside part 2`s expected; the',
        '### keys returned; no line of a paper printed. (N1): each edition`s digest equal to part 2`s, or differing by a key returned under',
        '### (5)(d) or (5)(e) alone, each printed.',
        '### THE READING: b776`s reading %d carried (its lineage at tools/b776_keys.py); part 2 of (R389) uses no INSERT-AFTER, so it is not' % READING,
        '### tested here. (5)(d): no key returned on that ground, every row of [SRC] FOUND. (5)(e): none returned, the three keys found',
        '### as they give the declarations (data/b779_declarations.txt). (5)(c): a version in any number of parts, the new above the old.', '']
    for r, _cb, _s in papers:
        W.append('## %s -> %s' % (r['source'], r['edition']))
        W.append('  the source: %s bytes, sha256 %s, %s lines ; confirmed %s, clean %s ; the edition`s name absent %s' % (
            r['src_bytes'], (r['src_sha'] or '-')[:16], r.get('src_lines', '-'), r['src_confirmed'], r['src_clean'], r['edition_absent']))
        if 'comp_sha' in r:
            W.append('  keys %d (part 2 names %d) ; applied %d ; returned under (5)(b) %s ; returned under (5)(d) %s' % (
                r['keys'], r['named_keys'], sum(1 for x in r['rows'] if x['verdict'] == 'APPLIED'), ', '.join(r['returned_b']) or 'none',
                ', '.join(r['returned_d']) or 'none'))
            W.append('  THE COMPOSITION WITH EVERY KEY: %d bytes, sha256 %s ; part 2`s %d bytes, %s ; %s' % (
                r['full_bytes'], r['full_sha'][:16], r['want_bytes'], r['want_sha'][:16], 'EQUAL' if r['full_equal'] else 'DIFFERS'))
            if r['returned_d']:
                W.append('  THE EDITION, KEYS RETURNED UNDER (5)(d): %d bytes, %d lines, sha256 %s ; beside part 2`s %s ; it differs from the composition '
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
    n_d = sum(1 for p in papers if p[0].get('verdict') == 'COMPOSED UNDER (5)(d)')
    W += ['', '### ### **KEYS 161 IN 8 PAPERS ; APPLIED %d ; RETURNED UNDER (5)(b) %d ; RETURNED UNDER (5)(d) %d ; EDITIONS EQUAL TO PART 2 %d, '
          'COMPOSED UNDER (5)(d) %d ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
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
    import hostmask as HM
    if E.idcount(sect, I) or E.screened(sect)[0] or HM.count(sect):
        E.die('AN IDENTIFIER, THE ACCOUNT, A HOST FORM OR A SCREENED LINE IN THE BANK')
    wrote = []
    for r, cb, _s in papers:
        if r['verdict'] not in ('EQUAL', 'COMPOSED UNDER (5)(d)'):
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
    print('written the editions in the papers` repository; data/b779_editions.txt and .json')
    return 0 if all(r['read_back'] and r['source_unchanged'] for r in wrote) else 1


def main(argv):
    if len(argv) == 1 and argv[0] in ('dry', 'write'):
        return run(argv[0])
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
