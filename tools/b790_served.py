# -*- coding: utf-8 -*-
"""tools/b790_served.py -- b790, (R400)(3)(d): "A served item takes one closing line appended to OPEN_TRAILS"; (3)(e): the eight items of
part 3's block [D], each "SERVED AT b786 BY ITS KEY, and each takes its one closing line at OPEN_TRAILS naming the key and the edition";
and (6)(d): "Where the list holds no line beyond those and the edition enters, the order's condition is met at that edition and takes one
closing line for that paper", with "For Paths to the Critical Line ... the order takes its closing line at v1.7 by part 3's [O](1) on the
author's word [W6]". b788's served tool (tools/b788_served.py) under this act's name by (R400)(2)(u), its counts set to this act's: written by
the Write tool at Component 4 (the record close) and committed before any run.

THE SERVED LINE. The waiting bank (data/b790_waiting.json) lists one line of OPEN_TRAILS.md served by keys of part 2, :20838, the fact item
FI-CONTROL-651, by C-EPS-01 to C-EPS-04; the control paper's edition is written by those keys (data/b790_editions.json, each row APPLIED) and
entered in the gated repository on the author's word (data/b790_safe.json; the word as tools/b790_safe.py's word_ok reads it).

THE EIGHT OF [D]. Each line of data/b790_waiting.txt :162-:169, its key a row of data/b786_editions.json in the edition b786 wrote, that
edition entered in the gated repository at b786 (data/b786_safe.json, read back as wanted).

THE ORDER LINES. Invariance Barriers v2.5 and The Unconditional Surround v1.5, each list's one line beyond [O]'s classed OTHER by the author
at its gate (data/b790_put_2.json, answered 15:20:10Z), each edition entered: the condition met. Paths to the Critical Line v1.7: [W6]
(data/b790_author_words.txt :14), :341 at OTHER, with :379 and :401 classed at (R399)'s [O] (OPEN_TRAILS :20834 and b789's reading).

  served dry|write   write: OPEN_TRAILS.md in the papers' repository; data/b790_served.txt and .json.

No git write; nothing fetched; the identifiers and the account counted, never printed. A control not as wanted holds the whole write.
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
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b790_worklist as K   # noqa: E402

ACT, NL, PP = 'b790', '\n', K.PP
OT = 'OPEN_TRAILS.md'
PP_HEAD = 'ab7fd8d3'    # ### the papers' HEAD at the close, pushed at Component 2 (data/b790_events.txt (26))
PP_EDITIONS = '54b0573f'   # ### the eleven editions' commit (data/b790_events.txt (25))
BANK, BJSON = os.path.join(D, 'b790_served.txt'), os.path.join(D, 'b790_served.json')
STANDING = 'W-ORD-STANDING-IN-ONE-PLACE'
FACT_LINE, FACT_KEYS = 20838, ['C-EPS-01', 'C-EPS-02', 'C-EPS-03', 'C-EPS-04']
FACT_HEAD = 'FACT ITEM, THE ROOT NEAR HEIGHT 651 CERTIFIED, FOR THE CONTROL AT DISCRIMINANT −23 AT ITS NEXT EDITION:'
PUT2_AT, PUT3_AT = '2026-12-09T15:20:10Z', '2026-12-09T15:22:40Z'
# ### the eight of [D]: (the OPEN_TRAILS line, b786's key, b786's paper key in data/b786_safe.json, the line of data/b790_waiting.txt)
EIGHT = [(20407, 'W-EPS-01', 'EPS', 162), (20333, 'W-EPS-02', 'EPS', 163), (20335, 'W-WSC-01', 'WSC', 164), (20605, 'W-WSC-02', 'WSC', 165),
         (20327, 'W-RES-01', 'RES', 166), (20563, 'W-RES-02', 'RES', 167), (20329, 'W-PATHS-01', 'PATHS', 168), (20569, 'G-WSC-02b', 'WSC', 169)]
# ### (6)(d): each read paper's list as its bank prints it: (the list's length, the line beyond [O]'s, the class the author gave it)
ORDREAD = {'INV': (3, 28, 'OTHER'), 'US': (8, 268, 'OTHER')}
TITLE = {'EPS': 'The Control at Discriminant −23', 'INV': 'Invariance Barriers in Analytic Number Theory', 'US': 'The Unconditional Surround of ξ'}


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def die(msg):
    sys.exit('### %s -- NOTHING WRITTEN' % msg)


def g(repo, *a):
    r = subprocess.run(['git', '-C', repo, *a], capture_output=True)
    return r.stdout.decode('utf-8', 'replace'), r.returncode


def jl(name):
    return json.load(io.open(os.path.join(D, name), encoding='utf-8'))


def ver(path):
    m = re.search(r'_v(\d+(?:_\d+)*)\.md$', path)
    return 'v' + m.group(1).replace('_', '.') if m else '?'


def ids():
    import b790_address_scan as SC
    import project_set as PS
    return [x for x in (SC.author_name(), SC.author_orcid(), SC.previous_address(), SC.previous_username(), PS.owner()) if x]


def ed_of(EJ, name):
    r = [p for p in EJ['papers'] if p['edition'].split('/')[-1] == name]
    return r[0] if len(r) == 1 else None


def fact_check(OL, ED, SAFE, word, key='EPS', line=FACT_LINE, keys=FACT_KEYS):
    why = []
    ed = ED.get(key)
    if ed is None:
        why.append('no edition for %s' % key)
    else:
        for k in keys:
            row = [r for r in ed['rows'] if r['id'] == k]
            if len(row) != 1 or row[0]['verdict'] != 'APPLIED':
                why.append('the key %s not one row APPLIED in %s' % (k, ed['edition']))
    if not (0 < line <= len(OL)) or not OL[line - 1].startswith(FACT_HEAD):
        why.append('the line :%d is not the fact item FI-CONTROL-651' % line)
    e = SAFE.get(key)
    if not (e and e['readback'].get('as_wanted') and ed and e['stage']['name'] == ed['edition'].split('/')[-1]):
        why.append('no gated entry read back for %s' % key)
    if not word:
        why.append('no word read for %s' % key)
    return why


def eight_check(OL, EJ6, SAFE6, wlines, item):
    ln, key, pk, wl = item
    why = []
    e = SAFE6.get(pk)
    ed = ed_of(EJ6, e['stage']['name']) if e else None
    if not (e and e['readback'].get('as_wanted') and ed):
        why.append('no b786 entry read back for %s' % pk)
    elif len([r for r in ed['rows'] if r['id'] == key]) != 1:
        why.append('the key %s not one row of %s' % (key, ed['edition']))
    if not (0 < ln <= len(OL)) or not OL[ln - 1].strip():
        why.append('the line :%d empty or past the end' % ln)
    w = wlines[wl - 1] if 0 < wl <= len(wlines) else ''
    if not (w.startswith('  %s :%d |' % (OT, ln)) and w.endswith("[D]`s word: SERVED AT b786 BY ITS KEY %s" % key)):
        why.append('the waiting bank`s :%d is not the line of %s' % (wl, key))
    return why, ed, e


def order_check(k, ED, SAFE, word):
    n, beyond, cls = ORDREAD[k]
    why = []
    bt = io.open(os.path.join(D, 'b790_order_list_%s.txt' % k), encoding='utf-8').read()
    if ('THE EDITION`S LIST %d LINES' % n) not in bt or 'BEYOND 1 ;' not in bt:
        why.append('the list`s bank does not print %d lines with one beyond' % n)
    if bt.count('  :%d | BEYOND THE LIST BESIDE' % beyond) != 1:
        why.append(':%d not one line beyond in the bank' % beyond)
    ed, e = ED.get(k), SAFE.get(k)
    if not (ed and e and e['readback'].get('as_wanted') and word):
        why.append('no entry read back or no word for %s' % k)
    return why


def served(mode):
    import card as C
    import hostmask as HM
    import orders as O
    import b790_safe as SF
    EJ, EJ6 = jl('b790_editions.json'), jl('b786_editions.json')
    SAFE, SAFE6 = jl('b790_safe.json')['entries'], jl('b786_safe.json')['entries']
    calls = jl('b790_author_answers.json')['calls']
    words = {k: SF.word_ok(k) for k in ('EPS', 'INV', 'US')}
    times_ok = (len(calls) >= 3 and calls[1]['result_ts'][:19] + 'Z' == PUT2_AT and calls[2]['result_ts'][:19] + 'Z' == PUT3_AT)
    W6 = io.open(os.path.join(D, 'b790_author_words.txt'), encoding='utf-8').read().split(NL)
    w6_ok = len(W6) > 14 and W6[13].startswith('[W6] On [O](1): the delivery of this ruling unstruck')
    head = g(PP, 'rev-parse', 'HEAD')[0].strip()
    branch = g(PP, 'rev-parse', '--abbrev-ref', 'HEAD')[0].strip()
    base_o, rc = g(PP, 'show', 'HEAD:%s' % OT)
    if rc:
        die('OPEN_TRAILS.md ABSENT AT HEAD')
    work_o = open(os.path.join(PP, OT), 'rb').read()
    OL = base_o.split(NL)
    ED = {}
    for k in ('EPS', 'INV', 'US'):
        ED[k] = ed_of(EJ, SAFE[k]['stage']['name']) if k in SAFE else None
    wlines = io.open(os.path.join(D, 'b790_waiting.txt'), encoding='utf-8').read().split(NL)
    W = jl('b790_waiting.json')
    served_n = sum(1 for P in W['papers'].values() for it in P['items'] if re.match(r'^SERVED BY KEY ', it.get('disposition') or ''))
    texts = []
    rows = []
    # ### the served fact item
    fw = fact_check(OL, ED, SAFE, words['EPS'])
    rows.append(('EPS', FACT_LINE, ','.join(FACT_KEYS), '; '.join(fw) or 'AS WANTED'))
    if not fw:
        ed, e = ED['EPS'], SAFE['EPS']
        texts.append('FACT ITEM AT :%d SERVED at b790 under `(R400)`(3)(d): the item names %s at its next edition; the paper’s edition of this act, '
                     '%s (from %s), is written by part 2’s keys %s (PLACE-papers %s, the edition’s blob sha256 `%s`) and entered in the gated repository '
                     'at %s on the author’s word of %s (relay `data/b790_put_2.json`, its first question). The located zero’s figures past (13)’s '
                     'unit at eight lines of the edition, unchanged from v1.4, are carried to its next edition on the same word. The item’s line stands '
                     'as written. (relay `data/b790_waiting.txt :32`)' % (
                         FACT_LINE, TITLE['EPS'], ed['edition'], ed['source'].split('/')[-1], ', '.join('`%s`' % x for x in FACT_KEYS),
                         PP_EDITIONS, ed['comp_sha'][:16], e['commit']['sha'][:8], PUT2_AT))
    # ### the eight of [D]
    for it in EIGHT:
        why, ed6, e6 = eight_check(OL, EJ6, SAFE6, wlines, it)
        rows.append((it[2], it[0], it[1], '; '.join(why) or 'AS WANTED'))
        pc = g(PP, 'log', '--diff-filter=A', '--format=%H', '--', ed6['edition'])[0].split() if not why else []
        if not why and (len(pc) != 1 or not OL[it[0] - 1].startswith('A FACT ITEM FOR THE NEXT EDITION OF ')):
            why.append('the edition`s adding commit not one, or the line not a fact item')
            rows[-1] = (it[2], it[0], it[1], '; '.join(why))
        if not why:
            texts.append('FACT ITEM AT :%d SERVED at b786 BY ITS KEY `%s`, the word of part 3’s block [D] of `(R400)` under its clause (3)(e): the '
                         'edition b786 wrote, %s (from %s), applies the key (PLACE-papers %s, the edition’s blob sha256 `%s`) and was entered in the '
                         'gated repository at %s at b786. The item’s line stands as written. (relay `data/b790_waiting.txt :%d`)' % (
                             it[0], it[1], ed6['edition'], ed6['source'].split('/')[-1], pc[0][:8], ed6['comp_sha'][:16], e6['commit']['sha'][:8],
                             it[3]))
    # ### the order at INV and US, and at Paths on [W6]
    for k in ('INV', 'US'):
        why = order_check(k, ED, SAFE, words[k])
        n, beyond, cls = ORDREAD[k]
        rows.append((k, 19781, 'ORDER', '; '.join(why) or 'AS WANTED'))
        bt = io.open(os.path.join(D, 'b790_order_list_%s.txt' % k), encoding='utf-8').read()
        kept = re.findall(r'^## THE LINES KEPT BY \[O\]\(2\) \((\d+)\): (.*)$', bt, re.M)
        gone = re.findall(r'^## THE LIST BESIDE`S LINES THIS EDITION`S LIST NO LONGER HOLDS \((\d+)\): (.*)$', bt, re.M)
        if len(kept) != 1 or len(gone) != 1:
            why.append('the bank`s kept or no-longer-held line not found once')
            rows[-1] = (k, 19781, 'ORDER', '; '.join(why))
        if not why:
            ed, e = ED[k], SAFE[k]
            kc = ('' if kept[0][0] == '0' else ', %s of them kept at its class by part 3’s rule [O](2) since a title key alone changed it (%s)'
                  % (kept[0][0], kept[0][1].split(' (')[0]))
            gc = ('' if gone[0][0] == '0' else '; the list beside holds %s line%s the edition’s list no longer holds (%s)'
                  % (gone[0][0], '' if gone[0][0] == '1' else 's', gone[0][1]))
            texts.append('THE ORDER `%s` (its entry :19781) READ AT b790 under `(R400)`(6)(d) FOR %s %s (%s), its edition of this act, entered in the '
                         'gated repository at %s on the author’s word of %s (relay `data/b790_put_2.json`): the edition’s list by the reading b788 '
                         'banked holds %d lines: %d at the class (R398)’s block [O] gave its source line%s, and one beyond [O]’s list, :%d, which the '
                         'author classed %s at the gate%s; no line is APART FROM THE CRITERION PAPER, and the order’s condition is met at this edition. '
                         'The seat classes no line. (relay `data/b790_order_list_%s.txt`, `data/b790_gate_read_%s.txt`)' % (
                             STANDING, TITLE[k], ver(ed['edition']), ed['edition'], e['commit']['sha'][:8], PUT2_AT, n, n - 1, kc, beyond, cls, gc,
                             k, k))
    pw = [] if w6_ok else ['[W6] not read at data/b790_author_words.txt :14']
    if OL[20833].find('FOR Paths to the Critical Line v1.7') < 0:
        pw.append('OPEN_TRAILS :20834 is not b788`s line on Paths v1.7')
    rows.append(('PATHS', 19781, 'ORDER [W6]', '; '.join(pw) or 'AS WANTED'))
    if not pw:
        texts.append('THE ORDER `%s` (its entry :19781) FOR Paths to the Critical Line v1.7 (phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_7.md, inside '
                     'the gated repository since b788), b788’s line on it at :20834, by part 3’s [O](1) of `(R400)` on the author’s word [W6], the '
                     'delivery of `(R400)` unstruck: the line :341, the Placement naming the companions each by its subject, stands at the class '
                     'OTHER that (R398)’s block [O] gave it at v1.6, a title key alone having changed it; with :379 and :401 classed at (R399)’s '
                     'block [O], each of the 27 lines of the edition’s list has its class, none APART FROM THE CRITERION PAPER, and the order’s '
                     'condition is met at this edition. The seat classes no line. (relay `data/b790_texts.txt :10`, `data/b790_author_words.txt :14`)'
                     % STANDING)
    new_o = base_o + ''.join(NL + t + NL for t in texts)
    NO = new_o.split(NL)
    app_all = NL.join(texts)
    ob, oa = dict(O.read(OL)), dict(O.read(NO))
    moved = sorted(n for n in set(ob) | set(oa) if (ob.get(n) or {}).get('status') != (oa.get(n) or {}).get('status'))
    nameset = sorted(set(re.findall(r'W-ORD-[A-Z0-9]+(?:-[A-Z0-9]+)*', app_all)))
    caps = [t[:40] for t in texts if re.search(r'\b(DISCHARGED|CLOSED|RETIRED|SUPERSEDED|RE-ENTERED|ENTERED|OPENED|CARRIED)\b', t)]
    I = ids()
    low = (app_all + NL).lower()
    idn = sum(low.count(x.lower()) for x in I) + low.count('github.com/')
    sc = C.screens()
    scr = sum(len(v) for v in C.screen_lines(app_all.split(NL), sc).values())
    ticks = [i + 1 for i, l in enumerate(app_all.split(NL)) if l.count('`') % 2]
    poss = [i + 1 for i, l in enumerate(app_all.split(NL)) if re.search(r'`s\b', l)]
    p_poss = bool(re.search(r'`s\b', 'the paper`s edition'))
    zero_fig = re.findall(r'16\.\d|0\.95\d\d\d', app_all)
    once = all(base_o.count(t) == 0 and new_o.count(t) == 1 for t in texts)
    # ### planted: a key the edition does not apply, a line that is not the fact item, a key not one of b786's edition, an order bank's line
    p1 = fact_check(OL, ED, SAFE, True, keys=['C-EPS-99']) != []
    p2 = fact_check(OL, ED, SAFE, True, line=FACT_LINE - 2) != []
    p3 = eight_check(OL, EJ6, SAFE6, wlines, (20407, 'W-EPS-99', 'EPS', 162))[0] != []
    p4 = eight_check(OL, EJ6, SAFE6, wlines, (20407, 'W-EPS-01', 'EPS', 163))[0] != []
    p5 = fact_check(OL, ED, SAFE, False) != []
    ctl = [('the waiting bank`s served items: %d (wanted 1, data/b790_waiting.txt :32)' % served_n, served_n == 1),
           ('the fact item FI-CONTROL-651 at :%d, its four keys APPLIED in the control paper`s edition, its entry read back, its word read: %s'
            % (FACT_LINE, rows[0][3]), rows[0][3] == 'AS WANTED'),
           ('the eight of [D], each key one row of b786`s edition, entered and read back at b786, the waiting bank`s line its own: %d of 8'
            % sum(1 for r in rows[1:9] if r[3] == 'AS WANTED'), all(r[3] == 'AS WANTED' for r in rows[1:9])),
           ('the order at INV and US, each list`s bank printing its count and its one line beyond, each entry read back and its word read: %s'
            % '; '.join('%s %s' % (r[0], r[3]) for r in rows[9:11]), all(r[3] == 'AS WANTED' for r in rows[9:11])),
           ('the order at Paths v1.7 on [W6], the word read and b788`s line at :20834: %s' % rows[11][3], rows[11][3] == 'AS WANTED'),
           ('each word read by tools/b790_safe.py`s word_ok (%s) ; the answers bank`s times for puts 2 and 3 equal to those printed' % (
               ', '.join('%s %s' % (k, 'yes' if words[k] else 'NO') for k in words)), all(words.values()) and times_ok),
           ('PLANTED: a key the edition does not apply (C-EPS-99) refused', p1),
           ('PLANTED: a line that is not the fact item refused', p2),
           ('PLANTED: a key not of b786`s edition (W-EPS-99) refused', p3),
           ('PLANTED: an item read beside another`s waiting line refused', p4),
           ('PLANTED: an entry with no word refused', p5),
           ('the papers on main at %s, HEAD %s ; OPEN_TRAILS` working file its bytes at HEAD, no carriage return, a final line end' % (head[:8], PP_HEAD),
            branch == 'main' and head.startswith(PP_HEAD) and work_o == base_o.encode('utf-8') and b'\r' not in work_o and base_o.endswith(NL)),
           ('the texts name the one order (6)(d) names and no other (named: %s)' % (', '.join(nameset) or 'none'), nameset == [STANDING]),
           ('no status word in capitals in an appended line (found: %s)' % (caps or 'none'), not caps),
           ('no figure of the located zero past (13)`s unit in an appended line (found: %d)' % len(zero_fig), not zero_fig),
           ('the orders by tools/standing/orders.py`s rule: at HEAD %d, OPEN %d ; after %d, OPEN %d ; moved %s ; wanted none moved' % (
               len(ob), sum(1 for o in ob.values() if o['status'] == 'OPEN'), len(oa), sum(1 for o in oa.values() if o['status'] == 'OPEN'),
               moved or 'none'), not moved and set(oa) == set(ob)),
           ('each appended line`s backticks paired (odd: %s)' % (ticks or 'none'), not ticks),
           ('no backtick possessive in an appended line (found: %s)' % (poss or 'none'), not poss),
           ('PLANTED: a backtick possessive found by the possessive arm', p_poss),
           ('the closing lines: %d (wanted 12: the fact item, the eight of [D], INV, US and Paths)' % len(texts), len(texts) == 12),
           ('each text entered one time, absent at HEAD', once),
           ('OPEN_TRAILS` bytes a prefix (%d to %d lines)' % (len(OL) - 1, len(NO) - 1), new_o.startswith(base_o)),
           ('the author`s identifiers, the account and a host`s address in the appended text: %d (%d read, never printed)' % (idn, len(I)),
            idn == 0 and len(I) >= 4),
           ('the card`s screens over the appended text: %d ; the [Q] word %s' % (scr, sc['word_read']), scr == 0 and sc['word_read'] == 'READ'),
           ('the host forms in the appended text: %d' % HM.count(app_all), HM.count(app_all) == 0)]
    ok = all(o for _w, o in ctl)
    P = ['%s -- (R400)(3)(d), (3)(e) AND (6)(d): THE SERVED ITEM, THE EIGHT OF [D] AND THE ORDER`S THREE PAPERS, EACH ONE CLOSING LINE APPENDED TO '
         'OPEN_TRAILS, READ %s by tools/b790_served.py %s; the papers` repository at HEAD %s' % (ACT, utc(), mode, head[:8]),
         '### the line the waiting bank reads SERVED BY KEY, its keys` rows APPLIED in the paper`s edition, the edition entered on the author`s word;',
         '### the eight of [D] by b786`s keys and entries; the order met at INV and US on the author`s classes at the gates and at Paths on [W6];',
         '### one closing line each at OPEN_TRAILS` end, a blank line before it; each item`s own line untouched; no order`s status moved.', '',
         '## THE CONTROLS']
    P += ['  %-160s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    P += ['', '## THE ITEMS: paper | OPEN_TRAILS line | keys | reading']
    P += ['  %-5s :%d %-30s %s' % r for r in rows]
    P += ['', '### ### **(3)(d), (3)(e) AND (6)(d): SERVED 1 ; THE EIGHT OF [D] %d ; ORDER LINES %d ; CLOSING LINES %d ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
        sum(1 for r in rows[1:9] if r[3] == 'AS WANTED'), sum(1 for r in rows[9:] if r[3] == 'AS WANTED'), len(texts),
        sum(1 for _w, o in ctl if o), len(ctl), ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD')]
    print(NL.join(P))
    print('')
    print('## THE TEXT TO BE SET (OPEN_TRAILS.md)')
    for t in texts:
        print('    ' + t)
    if mode != 'write' or not ok:
        return 0 if ok else 1
    io.open(os.path.join(PP, OT), 'w', encoding='utf-8', newline='\n').write(new_o)
    back = open(os.path.join(PP, OT), 'rb').read()
    if back != new_o.encode('utf-8'):
        die('OPEN_TRAILS READ BACK UNEQUAL')
    io.open(BANK, 'w', encoding='utf-8', newline='\n').write(NL.join(P) + NL + NL + '## THE TEXT SET (OPEN_TRAILS.md)' + NL
                                                             + ''.join('    ' + t + NL for t in texts))
    json.dump(dict(act=ACT, at=utc(), pp_head=head, ot_before=sha(base_o), ot_after=sha(new_o), lines_before=len(OL) - 1, lines_after=len(NO) - 1,
                   rows=rows, texts=texts, controls=[[w, o] for w, o in ctl]),
              io.open(BJSON, 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
    print('written %s (%d to %d lines, sha256 %s) ; data/b790_served.txt and .json' % (OT, len(OL) - 1, len(NO) - 1, sha(new_o)[:16]))
    return 0


if __name__ == '__main__':
    if len(sys.argv) != 3 or sys.argv[1] != 'served' or sys.argv[2] not in ('dry', 'write'):
        sys.exit('usage: b790_served.py served dry|write')
    sys.exit(served(sys.argv[2]))
