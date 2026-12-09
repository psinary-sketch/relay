# -*- coding: utf-8 -*-
"""tools/b788_served.py -- b788, (R398)(3)(d): "A served item takes one closing line appended to OPEN_TRAILS"; and (6)(d): "where the edition
enters, the order's condition is met at that edition and takes one closing line for that paper", as the author's answers at gate 7 and to
the joint question set it. b786's served tool (tools/b786_served.py) under this act's name, written by the Write tool at Component 4 (the
record close) and committed before any run.

THE SERVED LINES. The waiting-items bank (data/b788_waiting.json) lists seven lines of OPEN_TRAILS.md served by a key of part 2; each paper's
next edition is written by that key (data/b788_editions.json, the key's row APPLIED) and entered in the gated repository on the author's word
(data/b788_safe.json; the word as tools/b788_safe.py's WORDS reads it). The items stand in three forms: b776's and b780's "A FACT ITEM FOR THE
NEXT EDITION OF <file>", b787's "FACT ITEM, <what>, FOR <title> AT ITS NEXT EDITION", and one order line at b776's editions (:20359, the order
W-ORD-ONEPAGE-POINTERS at A Place to Stand). Each takes one closing line at OPEN_TRAILS' end, a blank line before it, in b786's form.

THE ORDER LINES. The four papers of (6)(d) entered: The Control at Discriminant -23 v1.4, its list at [O]'s classes, the condition met; The
Residue v2.7, Paths v1.7 and A Place to Stand v7.3, each with lines the order's reading returns and [O]'s list leaves out, unclassed, the
condition not declared met at the edition and those lines to the navigator's seat by line number -- for A Place to Stand in the author's own
words at gate 7 (04:30:33Z), for the other two as the joint question's options gave it and the author's typed word took (04:52:02Z). No
capital status word stands in an order's clause: the order stays as tools/standing/orders.py reads it.

  served dry|write   write: OPEN_TRAILS.md in the papers' repository; data/b788_served.txt and .json.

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
import b788_worklist as K   # noqa: E402

ACT, NL, PP = 'b788', '\n', K.PP
OT = 'OPEN_TRAILS.md'
PP_HEAD = 'c6d97cdc'    # ### the papers' HEAD at the close, pushed at Component 1 (data/b788_events.txt (26))
PP_EDITIONS = 'b701b0a1'   # ### the seven editions' commit (data/b788_events.txt (19))
BANK, BJSON = os.path.join(D, 'b788_served.txt'), os.path.join(D, 'b788_served.json')
PAPER = dict(epstein='EPS', which='WSC', residue='RES', paths='PATHS', instructions='SMC', exhaustive='EE', place='APTS')
ORDER = ('EPS', 'WSC', 'RES', 'PATHS', 'SMC', 'EE', 'APTS')
WANT = 7   # ### data/b788_waiting.txt: SERVED 7 (data/b788_stepzero.txt :33)
TITLE_NOW = {'EPS': 'The Control at Discriminant −23', 'WSC': 'Which Structure Confines the Zeros?', 'RES': 'The Residue of the Riemann Hypothesis',
             'PATHS': 'Paths to the Critical Line', 'SMC': 'The Instructions in the Specification of ξ(s), Stage by Stage',
             'EE': 'Exhaustive Enumeration', 'APTS': 'A Place to Stand'}
# ### the author's word for each entry: the composer question that carries it, the time printed, and where the word stands
ANS = {'WSC': (3, '2026-12-09T04:03:35Z', 'relay `data/b788_put_3.json`'),
       'APTS': (4, '2026-12-09T04:30:33Z', 'relay `data/b788_put_4.json`'),
       'EPS': (5, '2026-12-09T04:52:02Z', 'typed after the menu of relay `data/b788_put_5.json` returned none, relay `data/b788_author_words.txt :11-:20`'),
       'RES': (5, '2026-12-09T04:52:02Z', 'typed after the menu of relay `data/b788_put_5.json` returned none, relay `data/b788_author_words.txt :11-:20`'),
       'PATHS': (5, '2026-12-09T04:52:02Z', 'typed after the menu of relay `data/b788_put_5.json` returned none, relay `data/b788_author_words.txt :11-:20`'),
       'SMC': (5, '2026-12-09T04:52:02Z', 'typed after the menu of relay `data/b788_put_5.json` returned none, relay `data/b788_author_words.txt :11-:20`'),
       'EE': (5, '2026-12-09T04:52:02Z', 'typed after the menu of relay `data/b788_put_5.json` returned none, relay `data/b788_author_words.txt :11-:20`')}
FILE_RX = r'^A FACT ITEM FOR THE NEXT EDITION OF (\S+?)(?:,| ITS SECTION)'
B787_RX = r'^FACT ITEM, [^:]*?, FOR (.+?) AT ITS NEXT EDITION:'
ORDER_RX = r'^THE ORDER `(W-ORD-[A-Z0-9]+(?:-[A-Z0-9]+)*)`'
SERVED_ORDERS = {'APTS': 'W-ORD-ONEPAGE-POINTERS'}
STANDING = 'W-ORD-STANDING-IN-ONE-PLACE'
# ### (6)(d): each order paper's list as its bank prints it (data/b788_order_list_<KEY>.txt): the list's length, those at [O]'s classes, the
# ### lines changed in place or new by a key, and the lines the order's reading returns that [O]'s list leaves out (unclassed)
ORDLIST = {'EPS': (11, 11, [], []),
           'RES': (11, 6, [], [150, 223, 229, 326, 327]),
           'PATHS': (27, 25, [341], [379, 401]),
           'APTS': (70, 56, [117, 478, 1037, 1538, 1555, 1740, 2043, 1512], [41, 1405, 1460, 2069, 2278, 2292])}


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


def stem(path):
    return re.sub(r'_v\d+(?:_\d+)*\.md$', '', path.split('/')[-1])


def ver(path):
    m = re.search(r'_v(\d+(?:_\d+)*)\.md$', path)
    return 'v' + m.group(1).replace('_', '.') if m else '?'


def ids():
    import b788_address_scan as SC
    import project_set as PS
    return [x for x in (SC.author_name(), SC.author_orcid(), SC.previous_address(), SC.previous_username(), PS.owner()) if x]


def named(k, line, ed):
    """(the words naming what the item names, or None where the line is no item of the paper's): the three forms"""
    m = re.match(FILE_RX, line)
    if m:
        return ('the item names %s' % m.group(1).split('/')[-1]) if ed is not None and stem(m.group(1)) == stem(ed['source']) else None
    m = re.match(B787_RX, line)
    if m:
        return ('the item names %s at its next edition' % TITLE_NOW[k]) if m.group(1).upper() == TITLE_NOW[k].upper() else None
    m = re.match(ORDER_RX, line)
    if m:
        return ('the item is the order `%s` at this paper’s next edition' % m.group(1)) if SERVED_ORDERS.get(k) == m.group(1) else None
    return None


def check(items, ED, SAFE, OL, words_ok):
    # ### each item: (paper key, line, served keys) -> (ok, why, the edition, the gated commit, the naming words)
    out = []
    for k, ln, keys in items:
        why = []
        ed = ED.get(k)
        if ed is None:
            why.append('no edition for %s' % k)
        else:
            for key in keys:
                row = [r for r in ed['rows'] if r['id'] == key]
                if len(row) != 1 or row[0]['verdict'] != 'APPLIED':
                    why.append('the key %s not one row APPLIED in %s' % (key, ed['edition']))
        nm = None
        if not (0 < ln <= len(OL)):
            why.append('the line :%d past the file`s end (%d lines)' % (ln, len(OL)))
        else:
            nm = named(k, OL[ln - 1], ed)
            if nm is None:
                why.append('the line :%d is no item of the paper of %s in the three forms' % (ln, (ed or {}).get('edition')))
        e = SAFE.get(k)
        if not (e and e['readback'].get('as_wanted') and e['stage']['name'] == (ed or {}).get('edition', '').split('/')[-1]):
            why.append('no gated entry read back for %s' % k)
        if not words_ok.get(k):
            why.append('no word read for %s' % k)
        out.append((not why, '; '.join(why) or 'AS WANTED', ed, e, nm))
    return out


def order_texts(ED, SAFE, words_ok):
    """(6)(d)'s four closing lines, each checked against its list's bank: (key, text, ok, why)"""
    out = []
    for k in ('EPS', 'RES', 'PATHS', 'APTS'):
        n, at_o, chg, left = ORDLIST[k]
        why = []
        bp = os.path.join(D, 'b788_order_list_%s.txt' % k)
        bt = io.open(bp, encoding='utf-8').read() if os.path.isfile(bp) else ''
        m = re.search(r'THE EDITION`S LIST (\d+) LINES .*?NEW AGAINST \[O\] (\d+)', bt)
        if not (m and int(m.group(1)) == n and int(m.group(2)) == len(chg) + len(left)):
            why.append('the list`s bank does not print %d lines and %d new' % (n, len(chg) + len(left)))
        for x in left + chg:
            if bt.count('  :%d | NOT IN [O]`S LIST' % x) != 1:
                why.append(':%d not one line NOT IN [O] in the bank' % x)
        if n != at_o + len(chg) + len(left) - (len(chg) if k == 'PATHS' else 0):
            why.append('the parts do not sum to the list')
        ed, e = ED.get(k), SAFE.get(k)
        if not (ed and e and e['readback'].get('as_wanted') and words_ok.get(k)):
            why.append('no entry read back or no word for %s' % k)
        if why:
            out.append((k, '', False, '; '.join(why)))
            continue
        num, at, src = ANS[k]
        head = ('THE ORDER `%s` (its entry :19781) READ AT b788 under `(R398)`(6)(d) FOR %s %s (%s), its edition of this act, entered in the gated '
                'repository at %s on the author’s word of %s (%s): ' % (STANDING, TITLE_NOW[k], ver(ed['edition']), ed['edition'],
                                                                         e['commit']['sha'][:8], at, src))
        lines = lambda xs: ', '.join(':%d' % x for x in xs)
        if k == 'EPS':
            body = ('the edition’s list by the order’s own pattern, the reading WORD that part 3’s block [O] names, holds %d lines, each at [O]’s '
                    'class for the paper, none new against [O] and none of [O]’s no longer held; the order’s condition is met at this edition.' % n)
        elif k == 'APTS':
            body = ('the edition’s list by the order’s own pattern, the reading WORD that part 3’s block [O] names, holds %d lines: %d at [O]’s classes, '
                    '8 changed or new by keys (%s changed in place, :1512 new by key `F-B-21`), and %d returned by the order’s reading and left out of '
                    '[O]’s list, unclassed (%s). On the author’s word at the gate the order’s condition is not declared met at this edition, and those '
                    '%d lines go to the navigator’s seat by line number.' % (n, at_o, lines(chg[:7]), len(left), lines(left), len(left)))
        else:
            mid = (', %s among them changed in place by a title key,' % lines(chg)) if chg else ''
            body = ('the edition’s list by the order’s own pattern, the reading WORD that part 3’s block [O] names, holds %d lines: %d at [O]’s classes%s '
                    'and %d returned by the order’s reading and left out of [O]’s list, unclassed (%s). As the question the author answered gave it, '
                    'the order’s condition is not declared met at this edition, and those %d lines go to the navigator’s seat by line number.'
                    % (n, at_o, mid, len(left), lines(left), len(left)))
        tail = ' (relay `data/b788_order_list_%s.txt`, `data/b788_gate_read_%s.txt`)' % (k, k)
        out.append((k, head + body + tail, True, 'AS WANTED'))
    return out


def served(mode):
    import card as C
    import hostmask as HM
    import orders as O
    import b788_safe as SF
    W = jl('b788_waiting.json')
    EJ = jl('b788_editions.json')
    SAFE = jl('b788_safe.json')['entries']
    calls = jl('b788_author_answers.json')['calls']
    words_ok = {k: SF.word_ok(k) for k in ORDER}
    times_ok = (len(calls) >= 4 and calls[2]['result_ts'][:19] + 'Z' == ANS['WSC'][1] and calls[3]['result_ts'][:19] + 'Z' == ANS['APTS'][1])
    head = g(PP, 'rev-parse', 'HEAD')[0].strip()
    branch = g(PP, 'rev-parse', '--abbrev-ref', 'HEAD')[0].strip()
    base_o, rc = g(PP, 'show', 'HEAD:%s' % OT)
    if rc:
        die('OPEN_TRAILS.md ABSENT AT HEAD')
    work_o = open(os.path.join(PP, OT), 'rb').read()
    OL = base_o.split(NL)
    ED = {}
    for p in EJ['papers']:
        for slug, k in PAPER.items():
            if stem(p['edition']) == stem(W['papers'][slug]['source']):
                ED[k] = p
    items = []
    for slug, P in W['papers'].items():
        for it in P['items']:
            m = re.match(r'^SERVED BY KEY (.+)$', it.get('disposition') or '')
            if m:
                if it['file'] != OT:
                    die('A SERVED ITEM OUTSIDE OPEN_TRAILS (%s :%s)' % (it['file'], it['line']))
                items.append((PAPER[slug], int(it['line']), [x.strip() for x in m.group(1).split(',')]))
    items.sort(key=lambda x: (ORDER.index(x[0]), x[1]))
    R = check(items, ED, SAFE, OL, words_ok)
    wlines = io.open(os.path.join(D, 'b788_waiting.txt'), encoding='utf-8').read().split(NL)
    texts = []
    for (k, ln, keys), (ok, _why, ed, e, nm) in zip(items, R):
        if not ok:
            continue
        num, at, src = ANS[k]
        wl = [i for i, l in enumerate(wlines, 1) if l.startswith('  %s :%d |' % (OT, ln))]
        kw = ', '.join('`%s`' % x for x in keys)
        lead = 'ORDER LINE' if re.match(ORDER_RX, OL[ln - 1]) else 'FACT ITEM'
        texts.append((k, ln, ','.join(keys), '%s AT :%d SERVED at b788 under `(R398)`(3)(d): %s; the paper’s edition of this act, %s (from %s), is written '
                      'by part 2’s key%s %s (PLACE-papers %s, the edition’s blob sha256 `%s`) and entered in the gated repository at %s on the author’s word '
                      'of %s (%s). The item’s line stands as written. (relay `data/b788_waiting.txt :%s`)' % (
                          lead, ln, nm, ed['edition'], ed['source'].split('/')[-1], 's' if len(keys) > 1 else '', kw, PP_EDITIONS, ed['comp_sha'][:16],
                          e['commit']['sha'][:8], at, src, wl[0] if len(wl) == 1 else '?')))
    OTX = order_texts(ED, SAFE, words_ok)
    for k, t, ok, _w in OTX:
        if ok:
            texts.append((k, 19781, 'ORDER', t))
    new_o = base_o + ''.join(NL + t + NL for _k, _l, _y, t in texts)
    NO = new_o.split(NL)
    app_all = NL.join(t for _k, _l, _y, t in texts)
    ob, oa = dict(O.read(OL)), dict(O.read(NO))
    moved = sorted(n for n in set(ob) | set(oa) if (ob.get(n) or {}).get('status') != (oa.get(n) or {}).get('status'))
    nameset = sorted(set(re.findall(r'W-ORD-[A-Z0-9]+(?:-[A-Z0-9]+)*', app_all)))
    caps = [t[:40] for _k, _l, _y, t in texts if re.search(r'\b(DISCHARGED|CLOSED|RETIRED|SUPERSEDED|RE-ENTERED|ENTERED|OPENED|CARRIED)\b', t)]
    I = ids()
    low = (app_all + NL).lower()
    idn = sum(low.count(x.lower()) for x in I) + low.count('github.com/')
    sc = C.screens()
    scr = sum(len(v) for v in C.screen_lines(app_all.split(NL), sc).values())
    ticks = [i + 1 for i, l in enumerate(app_all.split(NL)) if l.count('`') % 2]
    poss = [i + 1 for i, l in enumerate(app_all.split(NL)) if re.search(r'`s\b', l)]
    p_poss = bool(re.search(r'`s\b', 'the paper`s edition'))
    once = all(base_o.count(t) == 0 and new_o.count(t) == 1 for _k, _l, _y, t in texts)
    # ### planted: a key no edition applies, a line past the end, a line that is no item, an order not the paper's, each refused
    p1 = check([('RES', 20808, ['F-RES-99'])], ED, SAFE, OL, words_ok)[0][0]
    p2 = check([('RES', len(OL) + 5, ['F-RES-02'])], ED, SAFE, OL, words_ok)[0][0]
    p3 = check([('RES', 1, ['F-RES-02'])], ED, SAFE, OL, words_ok)[0][0]
    p4 = check([('EPS', 20359, ['V-1.4-1'])], ED, SAFE, OL, words_ok)[0][0]
    p5 = named('RES', 'FACT ITEM, X, FOR PATHS TO THE CRITICAL LINE AT ITS NEXT EDITION: y', ED.get('RES')) is None
    ctl = [('the waiting bank`s served items: %d (wanted %d, data/b788_waiting.txt)' % (len(items), WANT), len(items) == WANT),
           ('each served item`s keys each one row APPLIED in its paper`s edition, its line an item of that paper in one of the three forms, its entry '
            'read back, its word read: %d of %d' % (sum(1 for x in R if x[0]), len(R)), all(x[0] for x in R)),
           ('the four order lines of (6)(d), each list`s bank printing its count and each line named, each entry read back and its word read: %d of 4 (%s)'
            % (sum(1 for x in OTX if x[2]), '; '.join('%s %s' % (x[0], x[3]) for x in OTX)), len(OTX) == 4 and all(x[2] for x in OTX)),
           ('each entry`s word read by tools/b788_safe.py`s word_ok (%s) ; the answers bank`s times for puts 3 and 4 equal to those printed' % (
               ', '.join('%s %s' % (k, 'yes' if words_ok[k] else 'NO') for k in ORDER)), all(words_ok.values()) and times_ok),
           ('PLANTED: a key no edition applies (F-RES-99) refused', p1 is False),
           ('PLANTED: a line past the file`s end refused', p2 is False),
           ('PLANTED: a line that is no item (:1) refused', p3 is False),
           ('PLANTED: the order line :20359 read as the control paper`s refused', p4 is False),
           ('PLANTED: a b787 fact item naming another paper refused', p5),
           ('the papers on main at %s, HEAD %s ; OPEN_TRAILS` working file its bytes at HEAD, no carriage return, a final line end' % (head[:8], PP_HEAD),
            branch == 'main' and head.startswith(PP_HEAD) and work_o == base_o.encode('utf-8') and b'\r' not in work_o and base_o.endswith(NL)),
           ('the texts name the two orders the items and (6)(d) name and no other (named: %s)' % (', '.join(nameset) or 'none'),
            nameset == sorted({'W-ORD-ONEPAGE-POINTERS', STANDING})),
           ('no status word in capitals in an appended line (found: %s)' % (caps or 'none'), not caps),
           ('the orders by tools/standing/orders.py`s rule: at HEAD %d, OPEN %d ; after %d, OPEN %d ; moved %s ; wanted none moved' % (
               len(ob), sum(1 for o in ob.values() if o['status'] == 'OPEN'), len(oa), sum(1 for o in oa.values() if o['status'] == 'OPEN'),
               moved or 'none'), not moved and set(oa) == set(ob)),
           ('each appended line`s backticks paired (odd: %s)' % (ticks or 'none'), not ticks),
           ('no backtick possessive in an appended line (found: %s)' % (poss or 'none'), not poss),
           ('PLANTED: a backtick possessive found by the possessive arm', p_poss),
           ('each text entered one time, absent at HEAD', once),
           ('OPEN_TRAILS` bytes a prefix (%d to %d lines)' % (len(OL) - 1, len(NO) - 1), new_o.startswith(base_o)),
           ('the author`s identifiers, the account and a host`s address in the appended text: %d (%d read, never printed)' % (idn, len(I)),
            idn == 0 and len(I) >= 4),
           ('the card`s screens over the appended text: %d ; the [Q] word %s' % (scr, sc['word_read']), scr == 0 and sc['word_read'] == 'READ'),
           ('the host forms in the appended text: %d' % HM.count(app_all), HM.count(app_all) == 0)]
    ok = all(o for _w, o in ctl)
    P = ['%s -- (R398)(3)(d) AND (6)(d): THE SERVED ITEMS AND THE ORDER`S FOUR PAPERS, EACH ONE CLOSING LINE APPENDED TO OPEN_TRAILS, READ %s by '
         'tools/b788_served.py %s; the papers` repository at HEAD %s' % (ACT, utc(), mode, head[:8]),
         '### each line the waiting bank reads SERVED BY KEY, its keys` rows APPLIED in the paper`s edition, the edition entered in the gated repository',
         '### on the author`s word; and each paper of (6)(d) entered, its list`s figures from its bank; one closing line each at OPEN_TRAILS` end, a blank',
         '### line before it; the served line itself untouched; no order`s status moved.', '',
         '## THE CONTROLS']
    P += ['  %-160s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    P += ['', '## THE ITEMS: paper | OPEN_TRAILS line | keys | reading']
    P += ['  %-5s :%d %-26s %s' % (k, ln, ','.join(keys), x[1]) for (k, ln, keys), x in zip(items, R)]
    P += ['', '## THE ORDER LINES OF (6)(d): paper | reading']
    P += ['  %-5s %s' % (k, w) for k, _t, _o, w in OTX]
    P += ['', '### ### **(3)(d) AND (6)(d): SERVED ITEMS %d ; ORDER LINES %d ; CLOSING LINES %d ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
        len(items), sum(1 for x in OTX if x[2]), len(texts), sum(1 for _w, o in ctl if o), len(ctl),
        ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD')]
    print(NL.join(P))
    print('')
    print('## THE TEXT TO BE SET (OPEN_TRAILS.md)')
    for _k, _l, _y, t in texts:
        print('    ' + t)
    if mode == 'dry':
        return 0 if ok else 1
    if not ok:
        die('A CONTROL NOT AS WANTED')
    for p in (BANK, BJSON):
        if os.path.exists(p):
            die('%s STANDS ALREADY' % os.path.basename(p))
    p = os.path.join(PP, OT)
    data = new_o.encode('utf-8')
    with open(p + '.tmp', 'wb') as f:
        f.write(data)
    os.replace(p + '.tmp', p)
    if open(p, 'rb').read() != data:
        die('OPEN_TRAILS.md: THE WRITTEN FILE IS NOT THE COMPOSED BYTES (THE PAPERS` FILE WRITTEN; READ IT)')
    led = [dict(paper=k, item=ln, keys=key, file=OT, line=NO.index(t, len(OL) - 1) + 1, sha256=sha(t)) for k, ln, key, t in texts]
    LP = P + ['', '## THE LINES WRITTEN: paper | the item`s line | keys | OPEN_TRAILS line | sha256 of the text']
    LP += ['  %-5s :%d %-26s :%d %s' % (r['paper'], r['item'], r['keys'], r['line'], r['sha256'][:16]) for r in led]
    LP += ['', '### ### **WRITTEN: OPEN_TRAILS %d TO %d LINES, sha256 %s ; TEXTS %d OF %d.**' % (len(OL) - 1, len(NO) - 1, sha(new_o)[:16],
                                                                                         len(led), len(items) + 4)]
    out = NL.join(LP) + NL
    if sum(out.lower().count(x.lower()) for x in I) or HM.count(out) or sum(len(v) for v in C.screen_lines(out.split(NL), sc).values()):
        die('AN IDENTIFIER, A HOST FORM OR A SCREENED LINE IN THE BANK (THE PAPERS` FILE WRITTEN; READ IT)')
    with open(BANK, 'x', encoding='utf-8', newline='\n') as f:
        f.write(out)
    with open(BJSON, 'x', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(dict(act=ACT, at=utc(), pp_head=head, lines=led, trail_sha256=sha(new_o), controls=[[w, o] for w, o in ctl]),
                           ensure_ascii=False, indent=1) + NL)
    print('')
    print(NL.join(LP[len(P):]))
    print('written OPEN_TRAILS.md in the papers` repository; data/b788_served.txt and .json')
    return 0


def main(argv):
    if len(argv) == 2 and argv[0] == 'served' and argv[1] in ('dry', 'write'):
        return served(argv[1])
    sys.exit('usage: tools/b788_served.py served dry|write')


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
