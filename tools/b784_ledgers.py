# -*- coding: utf-8 -*-
"""tools/b784_ledgers.py -- b784, (R394)(4) [S], [P] and [F]: THE LEDGER LINES. [S18-A] and [S18-B] beneath Seed 18 in
EMERGING_RESEARCH_PROGRAMMES.md, found by the seed's own heading; the ten items of [P] and [K4] to [K7] of [F], each one line at OPEN_TRAILS'
end; no dated line rewritten.

tools/b783_ledgers.py's form under this act's name, written by the Write tool and committed before its run: each text from the banked part 3
(data/b784_texts.txt at its delivered sha256) between its block's markers, entered as written; an item of [P] that part 3 writes over
several lines is joined into one line, its lines each stripped and joined by one space ((4)(b): "each one line of OPEN_TRAILS"); the four
orders [P] enters read absent from OPEN_TRAILS at HEAD and entered OPEN by tools/standing/orders.py's rule, no other order moved.

[S]: the heading "## Seed 18 " found in one tracked file of the papers at HEAD and once in it ((4)(a): in more than one or in none, nothing
of [S] is written); the two lines set beneath the seed's last line, each after a blank line, the lines above them unmoved: HEAD's bytes
through the seed's last line a prefix of the new bytes and HEAD's bytes after it a suffix, nothing between but the two lines and their
blank lines. [P] and [F]: OPEN_TRAILS' bytes at HEAD a prefix of the new bytes, a blank line before each text.

  ledgers dry|write    write: OPEN_TRAILS.md and EMERGING_RESEARCH_PROGRAMMES.md in the papers' repository; data/b784_ledgers.txt and .json,
                       each text by its file, its line and its sha256.

No PLACE-papers line is printed but the texts appended; the identifiers and the account are counted, never printed; no git write; nothing
fetched. A control not as wanted holds the whole write.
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
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b784_worklist as K   # noqa: E402

ACT, NL, PP = 'b784', '\n', K.PP
TEXTS, TEXTS_SHA = os.path.join(D, 'b784_texts.txt'), '6b79372aa8b2d90b'
PP_PIN = '4d9ef1d4'     # ### the papers' head the ruling read; no papers commit at this act before this one
OT, ERP = 'OPEN_TRAILS.md', 'EMERGING_RESEARCH_PROGRAMMES.md'
SEED_HEAD = '## Seed 18 '
LBANK, LJSON = os.path.join(D, 'b784_ledgers.txt'), os.path.join(D, 'b784_ledgers.json')
S_LABELS = ('S18-A', 'S18-B')
P_LABELS = ('F-A', 'F-B', 'F-C', 'F-D', 'F-E', 'W-1', 'W-2', 'W-3', 'W-4', 'S-1')
F_LABELS = ('K4', 'K5', 'K6', 'K7')
NEW_ORDERS = ('W-ORD-FLATNESS-SPLIT-REGISTRATION', 'W-ORD-BARYON-FRACTION-FORCED-OR-PERMITTED', 'W-ORD-MATTER-CLUSTER-CONTROL',
              'W-ORD-THEORY-SPACE-SECOND-RATING')


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def die(msg):
    sys.exit('### %s -- NOTHING WRITTEN' % msg)


def g(repo, *a):
    r = subprocess.run(['git', '-C', repo, *a], capture_output=True)
    return r.stdout.decode('utf-8', 'replace'), r.returncode


def at_head(rel):
    t, rc = g(PP, 'show', 'HEAD:%s' % rel)
    if rc != 0:
        die('%s ABSENT AT THE PAPERS` HEAD' % rel)
    return t


def block(L, k):
    i = [n for n, l in enumerate(L) if l.startswith('---- [%s] ' % k)]
    j = [n for n, l in enumerate(L) if l == '---- end [%s]' % k]
    if len(i) != 1 or len(j) != 1 or j[0] < i[0]:
        die('PART 3`S BLOCK [%s] IS NOT ONE PAIR OF MARKERS' % k)
    return L[i[0] + 1:j[0]]


def texts():
    """{label: one line} from part 3's [S], [P] and [F]; and {label: the number of part 3's lines it took}."""
    with open(TEXTS, 'rb') as f:
        b = f.read()
    if sha(b)[:16] != TEXTS_SHA or b'\r' in b:
        die('PART 3 IS NOT ITS DELIVERED BYTES (sha256 %s)' % sha(b)[:16])
    L = b.decode('utf-8').split(NL)
    out, took = {}, {}
    S = block(L, 'S')
    for lab in S_LABELS:
        k = [n for n, l in enumerate(S) if l.startswith('---- [%s] ' % lab)]
        if len(k) != 1 or k[0] + 1 >= len(S) or not S[k[0] + 1].strip():
            die('[S]: THE TEXT [%s] IS NOT ONE MARKER WITH ONE LINE BENEATH IT' % lab)
        nxt = S[k[0] + 2] if k[0] + 2 < len(S) else ''
        if nxt.strip():
            die('[S]: THE TEXT [%s] TAKES MORE THAN ONE LINE' % lab)
        out[lab], took[lab] = S[k[0] + 1], 1
    for blk, labels in (('P', P_LABELS), ('F', F_LABELS)):
        B = block(L, blk)
        starts = [(n, re.match(r'^\[([A-Z0-9-]+)\] ', l).group(1)) for n, l in enumerate(B) if re.match(r'^\[([A-Z0-9-]+)\] ', l)]
        if tuple(s for _n, s in starts) != labels:
            die('THE BLOCK [%s] GIVES %s, NOT %s' % (blk, [s for _n, s in starts], list(labels)))
        for m, (n, lab) in enumerate(starts):
            end = starts[m + 1][0] if m + 1 < len(starts) else len(B)
            part = [l.strip() for l in B[n:end] if l.strip()]
            out[lab], took[lab] = ' '.join(part), len(part)
    return out, took


def ids():
    import b779_address_scan as SC
    import project_set as PS
    return [x for x in (SC.author_name(), SC.author_orcid(), SC.previous_address(), SC.previous_username(), PS.owner()) if x]


def seed_place(text):
    """(heading line, last line of the seed's entry, count of the heading) by 1-based line numbers, or None where not once."""
    L = text.split(NL)
    hs = [n for n, l in enumerate(L, 1) if l.startswith(SEED_HEAD)]
    if len(hs) != 1:
        return None, None, len(hs)
    h = hs[0]
    nxt = next((n for n in range(h + 1, len(L) + 1) if L[n - 1].startswith('## ')), len(L) + 1)
    e = nxt - 1
    while e > h and not L[e - 1].strip():
        e -= 1
    return h, e, 1


def ledgers(mode):
    import card as C
    import hostmask as HM
    import orders as O
    X, took = texts()
    pp_head = g(PP, 'rev-parse', 'HEAD')[0].strip()
    origin = g(PP, 'rev-parse', 'origin/main')[0].strip()
    branch = g(PP, 'rev-parse', '--abbrev-ref', 'HEAD')[0].strip()
    base_o, base_e = at_head(OT), at_head(ERP)
    work_o = open(os.path.join(PP, OT), 'rb').read()
    work_e = open(os.path.join(PP, ERP), 'rb').read()
    files_with = [p[len('HEAD:'):] if p.startswith('HEAD:') else p for p in g(PP, 'grep', '-l', '-F', SEED_HEAD, 'HEAD', '--')[0].split(NL) if p.strip()]
    h, e, nheads = seed_place(base_e)
    EL = base_e.split(NL)
    if h is None:
        die('[S]: THE HEADING "%s" FOUND %d TIMES IN %s' % (SEED_HEAD.strip(), nheads, ERP))
    ins = ['', X['S18-A'], '', X['S18-B']]
    new_e = NL.join(EL[:e] + ins + EL[e:])
    pre_e, suf_e = NL.join(EL[:e]) + NL, NL + NL.join(EL[e:])
    OL = base_o.split(NL)
    absent = dict((n, sum(1 for l in OL if n in l)) for n in NEW_ORDERS)
    o_keys = P_LABELS + F_LABELS
    new_o = base_o + ''.join(NL + X[k] + NL for k in o_keys)
    app = NL.join(X[k] for k in S_LABELS + o_keys)
    # ### the planted controls: a seeds file with the heading twice is refused; an order no line names counts 0
    p_heads = seed_place(base_e.replace(EL[h - 1], EL[h - 1] + NL + NL + EL[h - 1], 1))[2]
    p_ord = sum(1 for l in OL if 'W-ORD-NO-SUCH-ORDER-PLANTED' in l)
    ob, oa = dict(O.read(base_o.split(NL))), dict(O.read(new_o.split(NL)))
    moved = sorted(n for n in set(ob) | set(oa) if (ob.get(n) or {}).get('status') != (oa.get(n) or {}).get('status'))
    # ### the orders the OPEN_TRAILS texts name, and those the seeds file's texts name (a name there is no entry in OPEN_TRAILS: each must
    # ### already stand in OPEN_TRAILS at HEAD, its status printed); mended at b784 after its first dry, which read the seeds file's texts as
    # ### OPEN_TRAILS' and held on W-ORD-DEDEKIND-INSTANCE, cited by [S18-B] as the order its declaration was entered under
    named = sorted(set(re.findall(r'W-ORD-[A-Z0-9]+(?:-[A-Z0-9]+)*', NL.join(X[k] for k in o_keys))))
    s_named = sorted(set(re.findall(r'W-ORD-[A-Z0-9]+(?:-[A-Z0-9]+)*', NL.join(X[k] for k in S_LABELS))))
    I = ids()
    low = (app + NL).lower()
    idn = sum(low.count(x.lower()) for x in I) + low.count('github.com/')
    sc = C.screens()
    scr = sum(len(v) for v in C.screen_lines(app.split(NL), sc).values())
    ticks = [k for k in X if X[k].count('`') % 2]
    once = dict((k, (base_o + base_e).count(X[k]) == 0 and (new_o + new_e).count(X[k]) == 1) for k in X)
    ctl = [('part 3 at its delivered bytes (sha256 %s): [S] giving S18-A and S18-B, one line each; [P] giving its ten items and [F] K4 to K7, in '
            'order (part 3`s lines taken: %s)' % (TEXTS_SHA, ' '.join('%s %d' % (k, took[k]) for k in S_LABELS + o_keys)),
            sorted(X) == sorted(S_LABELS + o_keys)),
           ('the papers on main at %s, origin/main %s, the ruling`s %s (no papers commit before this one)' % (pp_head[:8], origin[:8], PP_PIN),
            branch == 'main' and pp_head.startswith(PP_PIN) and origin.startswith(PP_PIN)),
           ('OPEN_TRAILS` and the seeds file`s working files their bytes at HEAD, no carriage return, a final line end',
            work_o == base_o.encode('utf-8') and work_e == base_e.encode('utf-8') and b'\r' not in work_o + work_e
            and base_o.endswith(NL) and base_e.endswith(NL)),
           ('[S]: the heading "%s" in one tracked file at HEAD (%s) and once there, at :%d ; the seed`s last line :%d' % (
               SEED_HEAD.strip(), ', '.join(files_with) or 'none', h, e), files_with == [ERP] and nheads == 1 and e > h),
           ('PLANTED: the seeds file with the heading set twice reads %d headings, refused' % p_heads, p_heads == 2),
           ('[S]: HEAD`s bytes through :%d a prefix of the new and HEAD`s bytes after it a suffix, nothing between but the two lines and two blank '
            'lines (%d lines to %d)' % (e, len(EL) - 1, len(new_e.split(NL)) - 1),
            new_e.startswith(pre_e) and new_e.endswith(suf_e) and new_e[len(pre_e):len(new_e) - len(suf_e)] == NL.join(ins)
            and len(new_e.split(NL)) == len(EL) + 4),
           ('the four orders [P] enters absent from OPEN_TRAILS at HEAD (%s)' % ', '.join('%s %d lines' % kv for kv in absent.items()),
            not any(absent.values())),
           ('the orders the OPEN_TRAILS texts name: %s ; wanted the four [P] enters and no other' % (', '.join(named) or 'none'),
            named == sorted(NEW_ORDERS)),
           ('the orders the seeds file`s texts name: %s ; wanted each already in OPEN_TRAILS at HEAD, none of the four' % (
               ', '.join('%s (entered :%s, %s)' % (n, (ob.get(n) or {}).get('entry'), (ob.get(n) or {}).get('status')) for n in s_named) or 'none'),
            all(n in ob for n in s_named) and not set(s_named) & set(NEW_ORDERS)),
           ('PLANTED: an order no line names counts 0 in OPEN_TRAILS (%d)' % p_ord, p_ord == 0),
           ('each text entered one time, absent at HEAD: %s' % ' '.join('%s %s' % kv for kv in sorted(once.items())), all(once.values())),
           ('each text one line, its backticks paired (odd: %s)' % (ticks or 'none'), not ticks and all(NL not in v for v in X.values())),
           ('OPEN_TRAILS` bytes at HEAD a prefix of the new bytes (no line moves), %d lines to %d' % (len(OL) - 1, len(new_o.split(NL)) - 1),
            new_o.startswith(base_o)),
           ('the orders by tools/standing/orders.py`s rule: at HEAD %d, OPEN %d ; after the write %d, OPEN %d ; moved %s ; wanted the four [P] '
            'enters, each OPEN, and no other' % (len(ob), sum(1 for o in ob.values() if o['status'] == 'OPEN'), len(oa),
                                                  sum(1 for o in oa.values() if o['status'] == 'OPEN'), moved or 'none'),
            moved == sorted(NEW_ORDERS) and set(oa) == set(ob) | set(NEW_ORDERS)
            and all((oa.get(n) or {}).get('status') == 'OPEN' for n in NEW_ORDERS)),
           ('the author`s identifiers, the account and a host`s address in the appended text: %d (%d read, never printed)' % (idn, len(I)),
            idn == 0 and len(I) >= 4),
           ('the card`s screens over the appended text: %d ; the [Q] word %s' % (scr, sc['word_read']), scr == 0 and sc['word_read'] == 'READ'),
           ('the host forms in the appended text: %d' % HM.count(app), HM.count(app) == 0)]
    ok = all(o for _w, o in ctl)
    P = ['%s -- (R394)(4) [S], [P] AND [F]: THE LEDGER LINES, READ %s by tools/b784_ledgers.py %s; the papers` repository at HEAD %s; each text '
         'from data/b784_texts.txt (sha256 %s)' % (ACT, utc(), mode, pp_head[:8], TEXTS_SHA),
         '### [S] beneath Seed 18 in %s, found by its heading; [P] and [F] at OPEN_TRAILS` end, a blank line before each; an item of [P] over' % ERP,
         '### several lines of part 3 joined into one, each line stripped and joined by one space; the four orders [P] enters read absent at HEAD.', '',
         '## THE CONTROLS']
    P += ['  %-160s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    P += ['', '## THE PLACES: [S18-A] and [S18-B] beneath Seed 18 (%s :%d, its last line :%d), each after a blank line; the ten items of [P] then '
          '[K4] to [K7] at OPEN_TRAILS` end (its last line :%d)' % (ERP, h, e, len(OL) - 1)]
    P += ['', '### ### **(4) [S], [P], [F]: [S] LINES 2 OF 2 ; [P] LINES %d OF 10 ; [F] LINES %d OF 4 ; ORDERS ENTERED %d OF 4 ; CONTROLS %d OF %d AS '
          'WANTED ; %s.**' % (sum(1 for k in P_LABELS if once[k]), sum(1 for k in F_LABELS if once[k]), len([n for n in moved if n in NEW_ORDERS]),
                             sum(1 for _w, o in ctl if o), len(ctl), ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD')]
    print(NL.join(P))
    print('')
    print('## THE TEXT TO BE SET (the seeds file, then OPEN_TRAILS)')
    for k in S_LABELS + o_keys:
        print('    [%s] %s' % (k, X[k]))
    if mode == 'dry':
        return 0 if ok else 1
    if not ok:
        die('A CONTROL NOT AS WANTED')
    for p in (LBANK, LJSON):
        if os.path.exists(p):
            die('%s STANDS ALREADY' % os.path.basename(p))
    for rel, new in ((OT, new_o), (ERP, new_e)):
        p = os.path.join(PP, *rel.split('/'))
        data = new.encode('utf-8')
        with open(p + '.tmp', 'wb') as f:
            f.write(data)
        os.replace(p + '.tmp', p)
        if open(p, 'rb').read() != data:
            die('%s: THE WRITTEN FILE IS NOT THE COMPOSED BYTES (THE PAPERS` FILES WRITTEN; READ THEM)' % rel)
    led = []
    NE, NO = new_e.split(NL), new_o.split(NL)
    for k in S_LABELS:
        led.append(dict(key=k, file=ERP, line=NE.index(X[k]) + 1, sha256=sha(X[k]), part3_lines=took[k]))
    for k in o_keys:
        led.append(dict(key=k, file=OT, line=NO.index(X[k], len(OL) - 1) + 1, sha256=sha(X[k]), part3_lines=took[k]))
    LP = P + ['', '## THE LINES WRITTEN: key | file | line | sha256 of the text | part 3`s lines joined']
    LP += ['  [%s] | %s | :%d | %s | %d' % (r['key'], r['file'], r['line'], r['sha256'][:16], r['part3_lines']) for r in led]
    LP += ['', '### ### **WRITTEN: OPEN_TRAILS %d TO %d LINES, sha256 %s ; THE SEEDS FILE %d TO %d LINES, sha256 %s ; TEXTS 16 OF 16.**' % (
        len(OL) - 1, len(NO) - 1, sha(new_o)[:16], len(EL) - 1, len(NE) - 1, sha(new_e)[:16])]
    out = NL.join(LP) + NL
    low = out.lower()
    if sum(low.count(x.lower()) for x in I) or HM.count(out) or sum(len(v) for v in C.screen_lines(out.split(NL), sc).values()):
        die('AN IDENTIFIER, A HOST FORM OR A SCREENED LINE IN THE BANK (THE PAPERS` FILES WRITTEN; READ THEM)')
    with open(LBANK, 'x', encoding='utf-8', newline='\n') as f:
        f.write(out)
    with open(LJSON, 'x', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(dict(act=ACT, at=utc(), pp_head=pp_head, lines=led, trail_sha256=sha(new_o), seeds_sha256=sha(new_e),
                                orders_entered=list(NEW_ORDERS), controls=[[w, o] for w, o in ctl]), ensure_ascii=False, indent=1) + NL)
    print('')
    print(NL.join(LP[len(P):]))
    print('written OPEN_TRAILS.md and EMERGING_RESEARCH_PROGRAMMES.md in the papers` repository; data/b784_ledgers.txt and .json')
    return 0


def main(argv):
    if len(argv) == 2 and argv[0] == 'ledgers' and argv[1] in ('dry', 'write'):
        return ledgers(argv[1])
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
