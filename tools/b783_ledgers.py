# -*- coding: utf-8 -*-
"""tools/b783_ledgers.py -- b783, (R393)(10) [X], [O] and [F]: THE LEDGER LINES. [O1] and [O2], then [M1] and [M2], at OPEN_TRAILS' end;
[X1] at THE_METHOD_CANON's end, beneath the lines b773 appended; each a text of the ruling's blocks, appended, no dated line rewritten.

tools/b773_ledgers.py's form under this act's name, written by the Write tool and committed before its run: each text from the banked ferry
(data/b783_ferry.txt at its delivered sha256) between its block's markers, its label and the outer quotation marks taken off and \\" read as
", entered as written; each line a text names read first at its file and revision by a phrase of the line as the seat read it (scratch
named783.py, read only, 01:39Z-01:41Z); the two orders [O] enters read absent from OPEN_TRAILS at HEAD; each file's working bytes equal to its
bytes at HEAD, the old bytes a prefix of the new, the orders after the write by tools/standing/orders.py's rule, the identifiers, the
card's screens and the host forms over what is appended. A row not agreeing or a control not as wanted holds the write.

  ledgers dry|write    write: OPEN_TRAILS.md and phase1.5/method/THE_METHOD_CANON.md in the papers' repository, each at its end, a blank
                       line before each text; data/b783_ledgers.txt and .json, each text by its file, its lines and its sha256.

No file of phase1.5/method is opened beyond THE_METHOD_CANON.md ((R393)(15)). No PLACE-papers line is printed but the texts appended; the
identifiers and the account are counted, never printed; no git write; nothing fetched.
"""
import hashlib
import json
import os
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
import b783_worklist as K   # noqa: E402

ACT, NL, PP = 'b783', '\n', K.PP
FERRY, FERRY_SHA = os.path.join(D, 'b783_ferry.txt'), 'db5fdcc66dda6ef0'
PP_PIN = '5570925e'     # ### the papers' head the ruling read and the [O] block's search names; no papers commit at this act before this one
OT, CANON = 'OPEN_TRAILS.md', 'phase1.5/method/THE_METHOD_CANON.md'
AP, GRH, RES = 'day1/A_Place_to_Stand_v7_1.md', 'phase1.5/spectral/GRH_CASCADE.md', 'phase1.5/proofs/THE_RESIDUE_OF_RH_v2_4.md'
LBANK, LJSON = os.path.join(D, 'b783_ledgers.txt'), os.path.join(D, 'b783_ledgers.json')
BLOCKS = (('X', ['X1']), ('O', ['O1', 'O2']), ('F', ['M1', 'M2']))
NEW_ORDERS = ('W-ORD-OUTPUT-STAGE-TWO', 'W-ORD-TRANSFORMATION-STAGE-THREE')
SK = 'D:/SIDE-kernel'
# ### THE ROWS: (text, repo, revision, path, line, a phrase of the line as the seat read it)
ROWS = [
    ('X1', 'pp', 'HEAD', CANON, 395, "## XXV. A statement's position"),
    ('O1', 'sk', 'v1.9', 'Bridge/CartanBBridge.lean', 45, 'inductive OutputStageClass'),
    ('O1', 'sk', 'v1.9', 'Bridge/CartanBBridge.lean', 51, 'theorem output_stage_card : Fintype.card OutputStageClass = 2'),
    ('O1', 'sk', 'v1.9', 'Bridge/CartanBBridge.lean', 54, 'no declaration here states that these force the bipartition'),
    ('O1', 'sk', 'v1.9', 'Bridge/CartanBBridge.lean', 92, 'T3 (Cartan B / Cousin-I) -- OPEN, SET ASIDE'),
    ('O1', 'sk', 'v1.9', 'Bridge/CartanBBridge.lean', 111, 'Research lead (TECHNE, 2026-06-16): Mathlib DOES carry Nevanlinna'),
    ('O1', 'sk', 'v1.9', 'Bridge/CartanBBridge.lean', 132, 'the certificate does not state that the output-stage catalog'),
    ('O1', 'pp', 'HEAD', 'FINDINGS.md', 939, 'n₃ = 2 certified by Cartan B Domain Ostrowski'),
    ('O1', 'pp', 'HEAD', AP, 97, 'two from the local–global bipar'),
    ('O2', 'pp', 'HEAD', AP, 726, 'the three types of places of ℚ in the Tate integral'),
    ('O2', 'pp', 'HEAD', AP, 727, 'Archimedean → functional equation'),
    ('O2', 'pp', 'HEAD', AP, 728, 'Global → PSL₂ symmetry'),
    ('O2', 'pp', 'HEAD', AP, 729, 'Multiplicative → spectral structure'),
    ('O2', 'pp', 'HEAD', AP, 97, "three from Ostrowski's classification of the places of ℚ"),
    ('M1', 'pp', 'HEAD', OT, 19519, 'A FACT ITEM FOR THE NEXT EDITION OF phase1.5/spectral/GRH_CASCADE.md'),
    ('M1', 'pp', 'HEAD', 'ERRATA.md', 1205, '## E-2026-11-25-4 --'),
    ('M1', 'pp', 'HEAD', GRH, 183, 'character values'),
    ('M1', 'pp', 'HEAD', GRH, 353, 'Artin, E. (1927). Über eine neue Art von L-Reihen.'),
    ('M2', 'pp', 'HEAD', RES, 245, 'The scripts are not in the repositories; a reproduction is ordered'),
    ('M2', 'relay', None, 'data/b549_residue_reads.txt', 5, '§4 at THE_RESIDUE_OF_RH.md:51'),
]
PLANT = ('O1', 'sk', 'v1.9', 'Bridge/CartanBBridge.lean', 51, 'Fintype.card OutputStageClass = 3')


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


def lines_of(repo, rev, path):
    if repo == 'relay':
        p = os.path.join(RELAY, *path.split('/'))
        return open(p, encoding='utf-8').read().split(NL) if os.path.isfile(p) else None
    t, rc = g(PP if repo == 'pp' else SK, 'show', '%s:%s' % (rev, path))
    return t.split(NL) if rc == 0 else None


def read_row(row):
    _t, repo, rev, path, ln, phrase = row
    L = lines_of(repo, rev, path)
    if L is None or ln > len(L):
        return 'NOT FOUND', 'the file or the line absent'
    return ('AGREES', 'the phrase in the line') if phrase in L[ln - 1] else ('NOT AS NAMED', 'the phrase not in the line')


def texts():
    """{label: text} from the banked ferry's blocks [X], [O] and [F]: each line opening with its label and a quotation mark."""
    with open(FERRY, 'rb') as f:
        b = f.read()
    if sha(b)[:16] != FERRY_SHA or b'\r' in b:
        die('THE FERRY IS NOT ITS DELIVERED BYTES (sha256 %s)' % sha(b)[:16])
    L = b.decode('utf-8').split(NL)
    out = {}
    for blk, labels in BLOCKS:
        i = [k for k, l in enumerate(L) if l.startswith('---- [%s] ' % blk)]
        j = [k for k, l in enumerate(L) if l == '---- end [%s]' % blk]
        if len(i) != 1 or len(j) != 1:
            die('THE FERRY`S BLOCK [%s] IS NOT ONE PAIR OF MARKERS' % blk)
        got = []
        for l in L[i[0] + 1:j[0]]:
            for lab in labels:
                pre = '[%s] "' % lab
                if l.startswith(pre):
                    if not l.endswith('"'):
                        die('THE TEXT [%s] DOES NOT CLOSE ITS QUOTATION' % lab)
                    out[lab] = l[len(pre):-1].replace('\\"', '"')
                    got.append(lab)
        if got != labels:
            die('THE BLOCK [%s] GIVES %s, NOT %s' % (blk, got, labels))
    return out


def ids():
    import b779_address_scan as SC
    import project_set as PS
    return [x for x in (SC.author_name(), SC.author_orcid(), SC.previous_address(), SC.previous_username(), PS.owner()) if x]


def ledgers(mode):
    import card as C
    import hostmask as HM
    import orders as O
    X = texts()
    pp_head = g(PP, 'rev-parse', 'HEAD')[0].strip()
    origin = g(PP, 'rev-parse', 'origin/main')[0].strip()
    branch = g(PP, 'rev-parse', '--abbrev-ref', 'HEAD')[0].strip()
    base_o, base_c = at_head(OT), at_head(CANON)
    work_o = open(os.path.join(PP, OT), 'rb').read()
    work_c = open(os.path.join(PP, *CANON.split('/')), 'rb').read()
    rows = []
    for r in ROWS:
        v, how = read_row(r)
        rows.append(dict(text=r[0], repo=r[1], rev=r[2], path=r[3], line=r[4], phrase=r[5], verdict=v, how=how))
    OL = base_o.split(NL)
    absent = dict((n, sum(1 for l in OL if n in l)) for n in NEW_ORDERS)
    new_o = base_o + NL + X['O1'] + NL + NL + X['O2'] + NL + NL + X['M1'] + NL + NL + X['M2'] + NL
    new_c = base_c + NL + X['X1'] + NL
    app = NL.join(X[k] for k in ('O1', 'O2', 'M1', 'M2', 'X1'))
    p_row = read_row(PLANT)[0]
    p_ord = sum(1 for l in OL if 'W-ORD-NO-SUCH-ORDER-PLANTED' in l)
    ob, oa = dict(O.read(base_o.split(NL))), dict(O.read(new_o.split(NL)))
    moved = sorted(n for n in set(ob) | set(oa) if (ob.get(n) or {}).get('status') != (oa.get(n) or {}).get('status'))
    I = ids()
    low = (app + NL).lower()
    idn = sum(low.count(x.lower()) for x in I) + low.count('github.com/')
    sc = C.screens()
    scr = sum(len(v) for v in C.screen_lines(app.split(NL), sc).values())
    ticks = [k for k in X if X[k].count('`') % 2]
    once = dict((k, (base_o + base_c).count(X[k]) == 0 and (new_o + new_c).count(X[k]) == 1) for k in X)
    ctl = [('the ferry at its delivered bytes (sha256 %s), its blocks [X], [O] and [F] giving X1, O1 and O2, M1 and M2, each one quoted line' % FERRY_SHA,
            sorted(X) == ['M1', 'M2', 'O1', 'O2', 'X1']),
           ('the papers on main at %s, origin/main %s, the ruling`s %s (no papers commit before this one)' % (pp_head[:8], origin[:8], PP_PIN),
            branch == 'main' and pp_head.startswith(PP_PIN) and origin.startswith(PP_PIN)),
           ('OPEN_TRAILS` and the canon`s working files their bytes at HEAD, no carriage return, a final line end',
            work_o == base_o.encode('utf-8') and work_c == base_c.encode('utf-8') and b'\r' not in work_o + work_c
            and base_o.endswith(NL) and base_c.endswith(NL)),
           ('the two orders [O] enters absent from OPEN_TRAILS at HEAD (%s)' % ', '.join('%s %d lines' % kv for kv in absent.items()),
            not any(absent.values())),
           ('PLANTED: CartanBBridge :51 at v1.9 read for a card of 3 reads NOT AS NAMED (%s)' % p_row, p_row == 'NOT AS NAMED'),
           ('PLANTED: an order no line names counts 0 in OPEN_TRAILS (%d)' % p_ord, p_ord == 0),
           ('each text entered one time, absent at HEAD: %s' % ' '.join('%s %s' % kv for kv in sorted(once.items())), all(once.values())),
           ('each text one line, its backticks paired (odd: %s)' % (ticks or 'none'), not ticks and all(NL not in v for v in X.values())),
           ('OPEN_TRAILS` and the canon`s bytes at HEAD each a prefix of the new bytes (no line moves)',
            new_o.startswith(base_o) and new_c.startswith(base_c)),
           ('the orders by tools/standing/orders.py`s rule: at HEAD %d, OPEN %d ; after the write %d, OPEN %d ; moved %s ; wanted the two [O] '
            'enters, each OPEN, and no other' % (len(ob), sum(1 for o in ob.values() if o['status'] == 'OPEN'), len(oa),
                                                  sum(1 for o in oa.values() if o['status'] == 'OPEN'), moved or 'none'),
            moved == sorted(NEW_ORDERS) and set(oa) == set(ob) | set(NEW_ORDERS)
            and all((oa.get(n) or {}).get('status') == 'OPEN' for n in NEW_ORDERS)),
           ('the author`s identifiers, the account and a host`s address in the appended text: %d (%d read, never printed)' % (idn, len(I)),
            idn == 0 and len(I) >= 4),
           ('the card`s screens over the appended text: %d ; the [Q] word %s' % (scr, sc['word_read']), scr == 0 and sc['word_read'] == 'READ'),
           ('the host forms in the appended text: %d' % HM.count(app), HM.count(app) == 0)]
    bad = [r for r in rows if r['verdict'] != 'AGREES']
    ok = all(o for _w, o in ctl) and not bad
    P = ['%s -- (R393)(10) [X], [O] AND [F]: THE LEDGER LINES, READ %s by tools/b783_ledgers.py %s; the papers` repository at HEAD %s; each text '
         'from data/b783_ferry.txt (sha256 %s)' % (ACT, utc(), mode, pp_head[:8], FERRY_SHA),
         '### each line a text names read at its file and revision by a phrase of the line as the seat read it (scratch named783.py, read only);',
         '### the two orders [O] enters read absent at HEAD; the texts entered as written, each one line, a blank line before each.', '',
         '## THE CONTROLS']
    P += ['  %-160s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    P += ['', '## THE ROWS: text | repository, revision | file | line | the phrase | verdict']
    for r in rows:
        P.append('  [%s] | %s %s | %s | :%d | "%s" | %s' % (r['text'], r['repo'], r['rev'] or 'working tree', r['path'], r['line'], r['phrase'],
                                                         r['verdict']))
    P += ['', '## THE PLACES: [O1], [O2], [M1] and [M2] at OPEN_TRAILS` end (its last line :%d), in the order of the ruling`s blocks; [X1] at the '
          'canon`s end (:%d), beneath the two lines b773 appended (:405, :407)' % (len(base_o.split(NL)) - 1, len(base_c.split(NL)) - 1)]
    nag = sum(1 for r in rows if r['verdict'] == 'AGREES')
    P += ['', '### ### **(10) [X], [O], [F]: THE NAMED LINES READ %d ; AGREE %d ; NOT AS NAMED %d ; NOT FOUND %d ; TEXTS ENTERED 5 ([O1], [O2], [M1], '
          '[M2], [X1]) OF 5 ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
              len(rows), nag, sum(1 for r in rows if r['verdict'] == 'NOT AS NAMED'), sum(1 for r in rows if r['verdict'] == 'NOT FOUND'),
              sum(1 for _w, o in ctl if o), len(ctl), ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD')]
    print(NL.join(P))
    print('')
    print('## THE APPENDED TEXT (OPEN_TRAILS, then the canon)')
    for k in ('O1', 'O2', 'M1', 'M2', 'X1'):
        print('    [%s] %s' % (k, X[k]))
    if mode == 'dry':
        return 0 if ok else 1
    if not ok:
        die('A CONTROL NOT AS WANTED OR A ROW NOT AGREEING')
    for p in (LBANK, LJSON):
        if os.path.exists(p):
            die('%s STANDS ALREADY' % os.path.basename(p))
    for rel, new in ((OT, new_o), (CANON, new_c)):
        p = os.path.join(PP, *rel.split('/'))
        data = new.encode('utf-8')
        with open(p + '.tmp', 'wb') as f:
            f.write(data)
        os.replace(p + '.tmp', p)
        if open(p, 'rb').read() != data:
            die('%s: THE WRITTEN FILE IS NOT THE COMPOSED BYTES (THE PAPERS` FILES WRITTEN; READ THEM)' % rel)
    led = []
    for key, rel, base, new in (('O1', OT, base_o, new_o), ('O2', OT, base_o, new_o), ('M1', OT, base_o, new_o), ('M2', OT, base_o, new_o),
                                ('X1', CANON, base_c, new_c)):
        L = new.split(NL)
        first = L.index(X[key], len(base.split(NL)) - 1) + 1
        led.append(dict(key=key, file=rel, line=first, sha256=sha(X[key])))
    LP = P + ['', '## THE LINES WRITTEN: key | file | line | sha256 of the text']
    LP += ['  [%s] | %s | :%d | %s' % (r['key'], r['file'], r['line'], r['sha256'][:16]) for r in led]
    LP += ['', '### ### **WRITTEN: OPEN_TRAILS %d TO %d LINES, sha256 %s ; THE CANON %d TO %d LINES, sha256 %s ; TEXTS 5 OF 5.**' % (
        len(base_o.split(NL)) - 1, len(new_o.split(NL)) - 1, sha(new_o)[:16], len(base_c.split(NL)) - 1, len(new_c.split(NL)) - 1, sha(new_c)[:16])]
    out = NL.join(LP) + NL
    low = out.lower()
    if sum(low.count(x.lower()) for x in I) or HM.count(out) or sum(len(v) for v in C.screen_lines(out.split(NL), sc).values()):
        die('AN IDENTIFIER, A HOST FORM OR A SCREENED LINE IN THE BANK (THE PAPERS` FILES WRITTEN; READ THEM)')
    with open(LBANK, 'x', encoding='utf-8', newline='\n') as f:
        f.write(out)
    with open(LJSON, 'x', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(dict(act=ACT, at=utc(), pp_head=pp_head, rows=rows, lines=led, trail_sha256=sha(new_o), canon_sha256=sha(new_c),
                                controls=[[w, o] for w, o in ctl]), ensure_ascii=False, indent=1) + NL)
    print('')
    print(NL.join(LP[len(P):]))
    print('written OPEN_TRAILS.md and phase1.5/method/THE_METHOD_CANON.md in the papers` repository; data/b783_ledgers.txt and .json')
    return 0


def main(argv):
    if len(argv) == 2 and argv[0] == 'ledgers' and argv[1] in ('dry', 'write'):
        return ledgers(argv[1])
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
