# -*- coding: utf-8 -*-
"""tools/b794_keys.py -- b794, (R404)(4)(a) to (f): PART 2'S 576 KEYS APPLIED TO THE TWENTY SOURCES, EACH EDITION A NEW FILE BESIDE ITS SOURCE.

tools/b792_keys.py under this act's name ((R404)(2)(u)), its composer unchanged (apply_key, compose, b776's reading 2 of INSERT-AFTER, the
synthetic and planted controls, the reading of version keys in any number of parts), written from b792's copy at the relay's HEAD by scratch
mk_keys794.py, its figures set for this act: twenty papers, 576 keys, part 2 of (R404) in its dating of 2026-12-10 (data/b794_keys.txt,
228,459 bytes, sha256 d41f84721314c5aa), which takes part 2 of (R389)'s rule whole (data/b779_keys.txt :3) and uses REPLACE-PART alone; the
version lines dated 2026-12-10. (4)(c): keys of kind M move tags and set Status cells from b793's print bank; H and T by hand; V the version
lines. (4)(e): five editions take a file name that says the paper's title (block [E]); the tool writes each at the name part 2 gives.
(4)(f): the files with no version in their names beside the sources are not edited (KEEP, read from the papers' tree by scratch
mk_keys794.py); each edition a new file at the name part 2 gives (mode x). The counts b792's module fixed at two (its controls' "of 2",
its foot) set to twenty in the same commit ((2)(u)). Committed before its run.

  dry      the twenty compositions in (4)'s order (part 2's order), each source read at the papers' HEAD by its blob and confirmed by part 2's
           size and sha256; each key's count; each composition's size and sha256 beside part 2's; the controls; nothing written
  write    the same; then, every control as wanted, each edition written as a new file at the name part 2 gives (mode x), read back, the
           source unchanged; data/b794_editions.txt and .json

(4)(a): a composition whose digest differs from part 2's is not written, both digests printed. (4)(b): a key found not once is returned with
its id and count, and its paper takes no edition. The act's date by this tool (the host clock's UTC date) is part 2's 2026-12-10, or a
control reads NOT AS WANTED and no edition is written. The version keys are those part 2 labels "version", one in each paper, each read by
b779's reading (PLANTED VERSION); BK-V2, the version line at A Place to Stand's foot, is a key of its own and not read as a version key.
Keys in the order of part 2, each to the text as the keys before it leave it.

No line of a paper is printed or banked: keys by id, kind, count and line number; texts by size and sha256. The author's identifiers, the
account and a host's address counted in each source and composition, never printed; the bank refused while a host form stands in it (N6).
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
import b794_worklist as K   # noqa: E402
import b773_errata as E     # noqa: E402

ACT, NL, PP = 'b794', '\n', K.PP
PART2, PART2_SHA, PART2_BYTES = os.path.join(D, 'b794_keys.txt'), 'd41f84721314c5aa', 228459
N_PAPERS, N_KEYS = 20, 576
EBANK, EJSON = os.path.join(D, 'b794_editions.txt'), os.path.join(D, 'b794_editions.json')
DATE = '2026-12-10'
KINDS = ('REPLACE-PART', 'REPLACE-LINE', 'APPEND-TO-LINE', 'REMOVE-LINE', 'INSERT-AFTER', 'INSERT-BEFORE', 'PARAGRAPH-AFTER')
# ### (R404)(4): part 2's order (its edition lines and its heads)
ORDER = ('day1/A_Place_to_Stand_v7_4.md',
         'phase1.5/spectral/BALANCE_AND_POSITIVITY_v1_0_4.md',
         'day1/Exhaustive_Enumeration_v3_3.md',
         'phase1.5/proofs/INDEX_ARITY_AT_THE_CRITICAL_LINE_v1_4.md',
         'phase1.5/method/INVARIANCE_BARRIERS_v2_5.md',
         'day1/ONE_PAGE_PROOF_v3_4.md',
         'phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_7.md',
         'phase1.5/rcurve/R_CURVE_CRITERION_v1_0_2.md',
         'phase1.5/simplicity/SIMPLICITY_OF_RIEMANN_ZEROS_v2_0_4.md',
         'day1/Seven_Mechanism_Classes_v5_2.md',
         'day1/Silence_of_Foundations_v3_1.md',
         'day1/Spectral_Inertness_v3_2.md',
         'phase1.5/proofs/THE_RESIDUE_OF_RH_v2_7.md',
         'phase1.5/deep-structure/THE_TWO_THREE_SUBSTRATE_AND_THE_TRIVIUM_v1_2.md',
         'phase1.5/proofs/THE_UNCONDITIONAL_SURROUND_v1_5.md',
         'day1/Third_Identity_Element_v4_2.md',
         'day1/Which_Structure_Confines_v3_1_3.md',
         'phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_v1_6.md',
         'phase1.5/proofs/THE_EXCLUSION_ARGUMENT_FOR_XI_STEP_BY_STEP_v1_0.md',
         'phase1.5/proofs/THE_ALPOGE_ARCHIVE_BESIDE_WEILS_CRITERION_v1_0.md')
RESIDUE = ORDER[0]   # ### b782's: the planted controls read on the first paper's keys (the name kept)
RETURNED = {}   # ### b794: no key is returned but under (4)(b)
# ### (4)(f): the files with no version in their names beside the sources (read from the papers' tree by scratch mk_keys794.py), none edited
KEEP = ('day1/A_Place_to_Stand.md', 'phase1.5/spectral/BALANCE_AND_POSITIVITY.md', 'day1/Exhaustive_Enumeration.md', 'phase1.5/proofs/INDEX_ARITY_AT_THE_CRITICAL_LINE.md', 'phase1.5/method/INVARIANCE_BARRIERS.md', 'day1/ONE_PAGE_PROOF.md', 'phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE.md', 'phase1.5/rcurve/R_CURVE_CRITERION.md', 'phase1.5/simplicity/SIMPLICITY_OF_RIEMANN_ZEROS.md', 'day1/Seven_Mechanism_Classes.md', 'day1/Silence_of_Foundations.md', 'day1/Spectral_Inertness.md', 'phase1.5/proofs/THE_RESIDUE_OF_RH.md', 'phase1.5/deep-structure/THE_TWO_THREE_SUBSTRATE_AND_THE_TRIVIUM.md', 'phase1.5/proofs/THE_UNCONDITIONAL_SURROUND.md', 'day1/Third_Identity_Element.md', 'day1/Which_Structure_Confines.md',)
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
    """(4)(c) at b779: each version key's NEW the edition's name's version dated DATE, its anchor the source's name's, the new above the old"""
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
    import b794_address_scan as SC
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
        vk = [k for k in ks if k['item'] == 'version']   # ### (4)(c): part 2 of (R389) labels its version keys "version" (b777's ids opened V-)
        r['version_ok'] = version_ok(vk, e['new'], src)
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
    resid = [p for p in papers if p[0]['source'] == RESIDUE and p[1] is not None]
    p_byte = None
    if resid:
        ks = [dict(k) for k in keys if k['paper'] == RESIDUE]
        ks[0]['new'] = (ks[0]['new'] or '') + 'x'
        p_byte = E.sha(compose(resid[0][2], ks)[0]) != byp[RESIDUE]['new_sha']
    p_abs = None
    if resid:
        ks = [dict(k) for k in keys if k['paper'] == RESIDUE]
        ks[1]['anchor'] = ks[1]['anchor'] + ' b794 planted'
        p_abs = [x for x in compose(resid[0][2], ks)[1] if x['id'] == ks[1]['id']][0]['count'] == 0
    syn = synthetic()
    UNV0 = 'CLEAN' if all(blob(f) is not None and E.git(PP, 'status', '--porcelain', '--', f).strip() == '' for f in KEEP) else 'NOT CLEAN'
    TODAY = E.utc()[:10]
    per = dict((s, sum(1 for k in keys if k['paper'] == s)) for s in ORDER)
    ctl = [('part 2 at its delivered bytes (%d bytes, sha256 %s; wanted %d, %s)' % (len(pb), E.sha(pb)[:16], PART2_BYTES, PART2_SHA),
            len(pb) == PART2_BYTES and E.sha(pb)[:16] == PART2_SHA),
           ('part 2 parsed: %d edition lines, %d heads, %d keys, %d kinds, ids unique within each paper %s (an id standing in two papers: %s), '
            'text outside the keys and heads %d characters' % (
               len(eds), len(heads), len(keys), len(set(k['kind'] for k in keys)), len(set((k['paper'], k['id']) for k in keys)) == len(keys),
               ', '.join(sorted(set(k['id'] for k in keys if sum(1 for j in keys if j['id'] == k['id']) > 1))) or 'none',
               len(left or '')), len(eds) == N_PAPERS and len(heads) == N_PAPERS and len(keys) == N_KEYS and left == '' and
            all(k['kind'] in KINDS for k in keys) and len(set((k['paper'], k['id']) for k in keys)) == len(keys)),
           ('PLANTED: the first paper`s second key given the first key`s id reads NOT unique within its paper (%s)' % (
               len(set((k['paper'], k['id'] if n != 1 else keys[0]['id']) for n, k in enumerate(keys))) < len(keys)),
            len(set((k['paper'], k['id'] if n != 1 else keys[0]['id']) for n, k in enumerate(keys))) < len(keys) and keys[0]['paper'] == keys[1]['paper']),
           ('the papers in (4)`s order (part 2`s): the edition lines %s, the heads %s' % (
               'IN ORDER' if [e['src'] for e in eds] == list(ORDER) else 'NOT IN ORDER', 'IN ORDER' if heads == list(ORDER) else 'NOT IN ORDER'),
            [e['src'] for e in eds] == list(ORDER) and heads == list(ORDER)),
           ('each paper`s keys as its edition line counts them (%s)' % ', '.join('%d/%d' % (per[s], byp[s]['nkeys']) for s in ORDER if s in byp),
            all(s in byp and per[s] == byp[s]['nkeys'] for s in ORDER)),
           ('each source at the papers` HEAD %s at part 2`s size and sha256, no CR, clean in the tree: %d of 20' % (
               pp_head[:8], sum(1 for p in papers if p[0]['src_confirmed'] and p[0]['src_clean'])),
            all(p[0]['src_confirmed'] and p[0]['src_clean'] for p in papers)),
           ('each edition`s name absent at HEAD and in the tree: %d of 20' % sum(1 for p in papers if p[0]['edition_absent']),
            all(p[0]['edition_absent'] for p in papers)),
           ('each key found once but those returned under (4)(d): returned under (4)(b) %s' % (
               ', '.join('%s (%s)' % (i, r['source'].split('/')[-1]) for r in res for i in r['returned_b']) or 'none'),
            all(not r['returned_b'] for r in res) and len(res) == N_PAPERS),
           ('THE COMPOSITIONS WITH EVERY KEY at part 2`s size and sha256: %d of 20' % sum(1 for r in res if r['full_equal']),
            sum(1 for r in res if r['full_equal']) == N_PAPERS),
           ('the files with no version in their names beside the sources (%d), each at the papers` HEAD and clean in the tree, not edited ((4)(f)): %s' % (
               len(KEEP), UNV0), UNV0 == 'CLEAN'),
           ('(4)(c): the act`s date by this tool %s, part 2`s version lines %s' % (TODAY, DATE), TODAY == DATE),
           ('the version keys: dated %s, the new as each edition`s name and above the source`s, the old as the source`s name (%s)' % (
               DATE, ', '.join('%s %d' % ('OK' if r['version_ok'] else 'NOT OK', r['version_keys']) for r in res)),
            all(r['version_ok'] for r in res) and len(res) == N_PAPERS),
           ('the author`s identifiers, the account and a host`s address: no count risen from source to edition (%d read, never printed; risen %d)' % (
               len(I), sum(r['ids_risen'] for r in res)), len(I) >= 4 and all(r['ids_risen'] == 0 for r in res)),
           ('the card`s screens: no edition flags more lines than its source (%s)' % ', '.join(
               '%d/%d' % (r['screens_comp'], r['screens_src']) for r in res), all(r['screens_comp'] <= r['screens_src'] for r in res)),
           ('PLANTED: one character added to a NEW of the first paper`s first key moves the composition off part 2`s digest (%s)' % p_byte,
            p_byte is True),
           ('PLANTED: the first paper`s second key with its anchor lengthened is returned with count 0 (%s)' % p_abs, p_abs is True)]
    ctl += [('SYNTHETIC: %s' % w, ok) for w, ok in syn]
    ctl += [('PLANTED VERSION: %s (%s)' % (w, got), got is want) for w, got, want in version_planted()]
    ok = all(c for _w, c in ctl)
    W = ['%s -- (R404)(4)(a) TO (f): PART 2`S KEYS APPLIED, READ %s by tools/b794_keys.py %s; the papers` repository at HEAD %s' % (
        ACT, t0, mode, pp_head[:8]), '',
        '### each paper in (4)`s order: the source at HEAD by its blob, its size and sha256; the composition`s beside part 2`s expected; the',
        '### keys returned; no line of a paper printed. (N1): each composition`s digest equal to part 2`s with no key returned.',
        '### THE READING: b776`s reading %d carried (its lineage at tools/b776_keys.py); part 2 of (R404) uses no INSERT-AFTER, so it is not' % READING,
        '### tested here. A version in any number of parts, dated 2026-12-10, the new above the old. (4)(c): no key changes a file, a line or a grade of a row.', '']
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
                W.append('  THE EDITION, KEYS RETURNED UNDER (4)(d): %d bytes, %d lines, sha256 %s ; beside part 2`s %s ; it differs from the composition '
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
    W += ['', '### ### **KEYS 576 IN 20 PAPERS ; APPLIED %d ; RETURNED UNDER (4)(b) %d ; RETURNED UNDER (4)(d) %d ; EDITIONS EQUAL TO PART 2 %d, '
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
    import hostmask as HM
    if E.idcount(sect, I) or E.screened(sect)[0] or HM.count(sect):
        E.die('AN IDENTIFIER, THE ACCOUNT, A HOST FORM OR A SCREENED LINE IN THE BANK')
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
    W += ['', '### ### **EDITIONS WRITTEN %d OF 20, EACH A NEW FILE BESIDE ITS SOURCE ; READ BACK EQUAL %d ; SOURCES UNCHANGED %d.**' % (
        len(wrote), sum(1 for r in wrote if r['read_back']), sum(1 for r in wrote if r['source_unchanged']))]
    with open(EBANK, 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(W) + NL)
    J = dict(act=ACT, at=E.utc(), pp_head=pp_head, part2_sha256=E.sha(pb), controls=[[w, c] for w, c in ctl],
             papers=[dict((k, v) for k, v in r.items()) for r, _cb, _s in papers])
    with open(EJSON, 'x', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(J, ensure_ascii=False, indent=1) + NL)
    print('')
    print(NL.join(W[-(len(wrote) + 3):]))
    print('written the editions in the papers` repository; data/b794_editions.txt and .json')
    return 0 if all(r['read_back'] and r['source_unchanged'] for r in wrote) else 1


def main(argv):
    if len(argv) == 1 and argv[0] in ('dry', 'write'):
        return run(argv[0])
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
