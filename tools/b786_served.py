# -*- coding: utf-8 -*-
"""tools/b786_served.py -- b786, (R396)(3)(d): "A served item takes one closing line appended to OPEN_TRAILS." The waiting-items bank
(data/b786_waiting.json, tools/b786_waiting.py at relay 041938b5) lists nine lines of OPEN_TRAILS.md served by a key of part 2; each paper's
next edition is written by that key (data/b786_editions.json, the key's row APPLIED) and entered in the gated repository on the author's word
(data/b786_safe.json, data/b786_author_answers.json). Each takes one closing line at OPEN_TRAILS' end, a blank line before it, in the form of
this act's own closing line at :20782 (tools/b786_ledgers.py). The served line itself is not touched ((13): no dated line rewritten).

Written by the Write tool at Component 4 (the record close) and committed before any run. No line of the record names a closing word for a
fact item before this act (the seat's Grep of OPEN_TRAILS.md, 17:3xZ): the head "FACT ITEM AT :<line> SERVED" is this tool's, the line number
the item's own at the papers' HEAD.

  served dry|write   write: OPEN_TRAILS.md in the papers' repository; data/b786_served.txt and .json.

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
import b786_worklist as K   # noqa: E402

ACT, NL, PP = 'b786', '\n', K.PP
OT = 'OPEN_TRAILS.md'
PP_HEAD = '813ebd0e'    # ### the papers' HEAD at the close, pushed at 17:32:18Z (data/b786_events.txt (43))
BANK, BJSON = os.path.join(D, 'b786_served.txt'), os.path.join(D, 'b786_served.json')
PAPER = dict(criterion='OPP', epstein='EPS', barriers='INV', balance='BAL', which='WSC', simplicity='SIMP', residue='RES', third='TIE',
             paths='PATHS', instructions='SMC', exhaustive='EE', surround='US', place='APTS')
WANT = 9   # ### data/b786_waiting.txt: SERVED BY A KEY 9 (data/b786_stepzero.txt :32)
HEAD_RX = r'^A FACT ITEM FOR THE NEXT EDITION OF (\S+?)(?:,| ITS SECTION)'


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


def ids():
    import b786_address_scan as SC
    import project_set as PS
    return [x for x in (SC.author_name(), SC.author_orcid(), SC.previous_address(), SC.previous_username(), PS.owner()) if x]


def answer_times():
    # ### put n -> the key its header names; the answers bank's calls in put order, each with its result time
    calls = jl('b786_author_answers.json')['calls']
    out = {}
    for n, c in enumerate(calls, 1):
        p = jl('b786_put_%d.json' % n)
        h = p['questions'][0]['header']
        keys = ['OPP', 'BAL', 'US'] if h == 'No-item eds' else [h.split()[0]]
        for k in keys:
            out[k] = (n, c['result_ts'][:19] + 'Z')
    return out


def check(items, ED, SAFE, ANS, OL):
    # ### each item: (paper key, line, served key) -> (ok, why, the edition, the gated commit)
    out = []
    for k, ln, key in items:
        why = []
        ed = ED.get(k)
        if ed is None:
            why.append('no edition for %s' % k)
        else:
            row = [r for r in ed['rows'] if r['id'] == key]
            if len(row) != 1 or row[0]['verdict'] != 'APPLIED':
                why.append('the key %s not one row APPLIED in %s' % (key, ed['edition']))
        if not (0 < ln <= len(OL)):
            why.append('the line :%d past the file`s end (%d lines)' % (ln, len(OL)))
        else:
            m = re.match(HEAD_RX, OL[ln - 1])
            if not m:
                why.append('the line :%d is not a fact item for a next edition' % ln)
            elif ed is not None and stem(m.group(1)) != stem(ed['edition']):
                why.append('the line :%d names %s, not the paper of %s' % (ln, m.group(1), ed['edition']))
        e = SAFE.get(k)
        if not (e and e['readback'].get('as_wanted') and e['stage']['name'] == (ed or {}).get('edition', '').split('/')[-1]):
            why.append('no gated entry read back for %s' % k)
        if k not in ANS:
            why.append('no answer for %s' % k)
        out.append((not why, '; '.join(why) or 'AS WANTED', ed, e))
    return out


def served(mode):
    import card as C
    import hostmask as HM
    import orders as O
    W = jl('b786_waiting.json')
    EJ = jl('b786_editions.json')
    SAFE = jl('b786_safe.json')['entries']
    ANS = answer_times()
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
            m = re.match(r'^SERVED BY KEY (\S+)', it.get('disposition') or '')
            if m:
                if it['file'] != OT:
                    die('A SERVED ITEM OUTSIDE OPEN_TRAILS (%s :%s)' % (it['file'], it['line']))
                items.append((PAPER[slug], int(it['line']), m.group(1)))
    order = ('OPP', 'EPS', 'INV', 'BAL', 'WSC', 'SIMP', 'RES', 'TIE', 'PATHS', 'SMC', 'EE', 'US', 'APTS')
    items.sort(key=lambda x: (order.index(x[0]), x[1]))
    R = check(items, ED, SAFE, ANS, OL)
    texts = []
    for (k, ln, key), (ok, _why, ed, e) in zip(items, R):
        if not ok:
            continue
        n, at = ANS[k]
        wl = [i for i, l in enumerate(io.open(os.path.join(D, 'b786_waiting.txt'), encoding='utf-8').read().split(NL), 1)
              if l.startswith('  %s :%d |' % (OT, ln))]
        # ### the file the item names (an earlier edition than this act's source where the item was carried): the dry of 17:41:33Z named
        # ### this act's source in its place, mended before the write
        named_f = re.match(HEAD_RX, OL[ln - 1]).group(1).split('/')[-1]
        # ### the possessives by the typographic apostrophe, as :20782 writes them: the write of 17:42:45Z held on the backtick parity
        # ### control (each line odd), the backtick possessives of the dry having summed even by chance
        texts.append((k, ln, key, 'FACT ITEM AT :%d SERVED at b786 under `(R396)`(3)(d): the item names %s; the paper’s edition of this act, %s '
                      '(from %s), is written by part 2’s key `%s` (PLACE-papers 8106ec79, the edition’s blob sha256 `%s`) and entered in the gated '
                      'repository at %s on the author’s word of %s (relay `data/b786_put_%d.json`). The item’s line stands as written. (relay '
                      '`data/b786_waiting.txt :%s`)' % (ln, named_f, ed['edition'], ed['source'].split('/')[-1], key, ed['comp_sha'][:16],
                                                        e['commit']['sha'][:8], at, n, wl[0] if len(wl) == 1 else '?')))
    new_o = base_o + ''.join(NL + t + NL for _k, _l, _y, t in texts)
    NO = new_o.split(NL)
    app_all = NL.join(t for _k, _l, _y, t in texts)
    ob, oa = dict(O.read(OL)), dict(O.read(NO))
    moved = sorted(n for n in set(ob) | set(oa) if (ob.get(n) or {}).get('status') != (oa.get(n) or {}).get('status'))
    named = sorted(set(re.findall(r'W-ORD-[A-Z0-9]+(?:-[A-Z0-9]+)*', app_all)))
    I = ids()
    low = (app_all + NL).lower()
    idn = sum(low.count(x.lower()) for x in I) + low.count('github.com/')
    sc = C.screens()
    scr = sum(len(v) for v in C.screen_lines(app_all.split(NL), sc).values())
    ticks = [i + 1 for i, l in enumerate(app_all.split(NL)) if l.count('`') % 2]
    poss = [i + 1 for i, l in enumerate(app_all.split(NL)) if re.search(r'`s\b', l)]
    p_poss = bool(re.search(r'`s\b', 'the paper`s edition'))
    once = all(base_o.count(t) == 0 and new_o.count(t) == 1 for _k, _l, _y, t in texts)
    # ### planted: a key no edition applies, a line past the end, a line that is no fact item, each refused
    p1 = check([('OPP', items[0][1] if items else 1, 'W-OPP-99')], ED, SAFE, ANS, OL)[0][0]
    p2 = check([('OPP', len(OL) + 5, 'W-OPP-01')], ED, SAFE, ANS, OL)[0][0]
    p3 = check([('OPP', 1, 'W-OPP-01')], ED, SAFE, ANS, OL)[0][0]
    ctl = [('the waiting bank`s served items: %d (wanted %d, data/b786_waiting.txt)' % (len(items), WANT), len(items) == WANT),
           ('each served item`s key one row APPLIED in its paper`s edition, its line a fact item naming that paper, its entry read back, its answer'
            ' read: %d of %d' % (sum(1 for x in R if x[0]), len(R)), all(x[0] for x in R)),
           ('PLANTED: a key no edition applies (W-OPP-99) refused', p1 is False),
           ('PLANTED: a line past the file`s end refused', p2 is False),
           ('PLANTED: a line that is no fact item (:1) refused', p3 is False),
           ('the papers on main at %s, HEAD %s ; OPEN_TRAILS` working file its bytes at HEAD, no carriage return, a final line end' % (head[:8], PP_HEAD),
            branch == 'main' and head.startswith(PP_HEAD) and work_o == base_o.encode('utf-8') and b'\r' not in work_o and base_o.endswith(NL)),
           ('the texts name no order (named: %s)' % (', '.join(named) or 'none'), not named),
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
    P = ['%s -- (R396)(3)(d): THE SERVED ITEMS, EACH ONE CLOSING LINE APPENDED TO OPEN_TRAILS, READ %s by tools/b786_served.py %s; the papers` '
         'repository at HEAD %s' % (ACT, utc(), mode, head[:8]),
         '### each line the waiting bank reads SERVED BY KEY, its key`s row APPLIED in the paper`s edition, the edition entered in the gated repository',
         '### on the author`s word; one closing line each at OPEN_TRAILS` end, a blank line before it; the served line itself untouched.', '',
         '## THE CONTROLS']
    P += ['  %-160s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    P += ['', '## THE ITEMS: paper | OPEN_TRAILS line | key | reading']
    P += ['  %-5s :%d %-11s %s' % (k, ln, key, x[1]) for (k, ln, key), x in zip(items, R)]
    P += ['', '### ### **(3)(d): SERVED ITEMS %d ; CLOSING LINES %d ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
        len(items), len(texts), sum(1 for _w, o in ctl if o), len(ctl), ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD')]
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
    led = [dict(paper=k, item=ln, key=key, file=OT, line=NO.index(t, len(OL) - 1) + 1, sha256=sha(t)) for k, ln, key, t in texts]
    LP = P + ['', '## THE LINES WRITTEN: paper | the item`s line | key | OPEN_TRAILS line | sha256 of the text']
    LP += ['  %-5s :%d %-11s :%d %s' % (r['paper'], r['item'], r['key'], r['line'], r['sha256'][:16]) for r in led]
    LP += ['', '### ### **WRITTEN: OPEN_TRAILS %d TO %d LINES, sha256 %s ; TEXTS %d OF %d.**' % (len(OL) - 1, len(NO) - 1, sha(new_o)[:16],
                                                                                         len(led), len(items))]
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
    print('written OPEN_TRAILS.md in the papers` repository; data/b786_served.txt and .json')
    return 0


def main(argv):
    if len(argv) == 2 and argv[0] == 'served' and argv[1] in ('dry', 'write'):
        return served(argv[1])
    sys.exit('usage: tools/b786_served.py served dry|write')


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
