# -*- coding: utf-8 -*-
"""tools/b775_ledgers.py -- b775, (R385)(1)(i) and (j): THE TWO LEDGER LINES OF THE CORRIGENDUM, each at the end of its file in the
papers' repository, each named line read first; no paper sentence; no line above either file's end moved (N3).

Written by the Write tool and committed before its run (N2); its reads and file handling from tools/b773_errata.py and tools/b773_orders.py
(committed at b773), imported and not copied, as tools/b774_ledgers.py took them: a row read at its file and line with its anchor (exact,
normalised, or across the line's hard wrap; else NOT AS NAMED; a file or a line absent NOT FOUND), a file's working bytes equal to its
bytes at HEAD, the identifiers and the card's screens over what is appended.

  c1 dry|write   THE READ: FINDINGS.md :4225 (W-6-EXT-A, UNTOUCHED); the ceiling witness's three declarations at SIDE-explicit-formula
                 v0.47 (CeilingWitness.lean :31, :41, :46); b774's line discharging W-ORD-CEILING-WITNESS-COMPILED-MEMBERS and its
                 dated line on W-ORD-STATEMENT-FILE at OPEN_TRAILS, each found by the line and the sha256 data/b774_ledgers.json banks
                 for it, never typed; the order's entry :18889 and its carry :18987; the three rows of Bridge/OnePageStatement.lean at
                 SIDE-kernel v1.9 and the file SIDEExplicitFormula/OnePageStatement.lean at SIDE-explicit-formula v0.42; the tags v0.47,
                 v1.9 and v0.42 at their commits. Any row not agreeing holds the write.
                 THE LINES: (i) one dated line at the end of FINDINGS.md, naming the row by its line, that its witness stands built at
                 SIDE-explicit-formula v0.47; (j) one line at the end of OPEN_TRAILS.md closing W-ORD-STATEMENT-FILE, its object built
                 in both kernels, at SIDE-kernel v1.9 and at SIDE-explicit-formula v0.42.
                 THE ROSTER: tools/standing/orders.py's read before and after: W-ORD-STATEMENT-FILE OPEN before and CLOSED after, no
                 other status moved.
                 THE WRITE: FINDINGS.md and OPEN_TRAILS.md, each its line at its end with a blank line before it; data/b775_ledgers.txt
                 and .json, the read, the controls and each line by its number and sha256. The controls before the write, printed, five
                 of them planted to fire.

No PLACE-papers line is printed but the two lines this tool appends and a row NOT AS NAMED through the screens; the identifiers and the
account are counted, never printed; no git write; nothing fetched; no kernel written (each kernel read by git show and rev-parse alone).
"""
import json
import os
import sys

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b775_worklist as K   # noqa: E402
import b773_errata as E     # noqa: E402
import b773_orders as O3    # noqa: E402

ACT, NL, PP = 'b775', '\n', K.PP
OT, FIND = 'OPEN_TRAILS.md', 'FINDINGS.md'
L774 = 'data/b774_ledgers.json'
LBANK, LJSON = os.path.join(D, 'b775_ledgers.txt'), os.path.join(D, 'b775_ledgers.json')
EF, KN = 'SIDE-explicit-formula', 'SIDE-kernel'
CW = 'SIDEExplicitFormula/Schema/ZQ/CeilingWitness.lean'
SFK, SFE = 'Bridge/OnePageStatement.lean', 'SIDEExplicitFormula/OnePageStatement.lean'
ORDER, CWORD = 'W-ORD-STATEMENT-FILE', 'W-ORD-CEILING-WITNESS-COMPILED-MEMBERS'
ROW = 4225
# ### the tags (each read at its commit by rev-parse in the clone; no fetch)
TAGS = ((EF, 'v0.47', 'f1bb361f'), (KN, 'v1.9', '4705c562'), (EF, 'v0.42', '4964e957'))

# ### THE ROWS: (item, where, path, line, anchor, kind); where pp, k (path a (kernel, ref, file) triple) or relay
ROWS = [
    ('i', 'pp', FIND, ROW, 'W-6-EXT-A', 's'),
    ('i', 'pp', FIND, ROW, 'constructive Lean formalization of a DH/Epstein off-line zero', 's'),
    ('i', 'pp', FIND, ROW, 'UNTOUCHED', 's'),
    ('i', 'k', (EF, 'v0.47', CW), 31, 'AllOnLine', 's'),
    ('i', 'k', (EF, 'v0.47', CW), 41, 'allOnLine_separates', 's'),
    ('i', 'k', (EF, 'v0.47', CW), 46, 'ceiling_of_related', 's'),
    ('j', 'pp', OT, 18889, '`W-ORD-STATEMENT-FILE` ENTERED at b762', 's'),
    ('j', 'pp', OT, 18987, 'its nineteen rows of SIDE-explicit-formula closed by', 's'),
    ('j', 'pp', OT, 18987, 'SIDEExplicitFormula/OnePageStatement.lean', 's'),
    ('j', 'pp', OT, 18987, 'SIDE-explicit-formula v0.42 = 4964e957', 's'),
    ('j', 'k', (KN, 'v1.9', SFK), 25, 'seven_classes', 's'),
    ('j', 'k', (KN, 'v1.9', SFK), 29, 'produces_offline_def', 's'),
    ('j', 'k', (KN, 'v1.9', SFK), 41, 'none_produce', 's'),
    ('j', 'k', (EF, 'v0.42', SFE), None, None, 'f'),
] + [('tag', 'k', (k_, t_, None), None, c_, 'r') for k_, t_, c_ in TAGS]


def relay_bytes(rel):
    with open(os.path.join(RELAY, *rel.split('/')), 'rb') as f:
        return f.read()


def committed(rel):
    """the relay bank's working bytes equal to its bytes at the relay's HEAD (a bank this tool reads is committed before it runs)."""
    return E.git(RELAY, 'show', 'HEAD:' + rel, raw=True) == relay_bytes(rel)


def ids():
    import b775_address_scan as SC
    import project_set as PS
    return [x for x in (SC.author_name(), SC.author_orcid(), SC.previous_address(), SC.previous_username(), PS.owner()) if x]


def banked(led, key):
    """(line, sha256) of b774's ledger line `key`, from data/b774_ledgers.json, one entry wanted."""
    hits = [r for r in led if r.get('key') == key]
    return (hits[0]['line'], hits[0]['sha256']) if len(hits) == 1 else (None, None)


def compose(day, cw_ln, sf_ln):
    fl = ('''**Dated addition (%s, b775, `(R385)`(1)(i)) — THE WITNESS OF THE ROW AT :%d STANDS BUILT AT SIDE-explicit-formula v0.47.** '''
          '''The row of this file at :%d (W-6-EXT-A, a constructive Lean formalization of a DH/Epstein off-line zero) is not edited and '''
          '''reads as it stood; its witness stands built at SIDE-explicit-formula v0.47 (f1bb361f), in %s: AllOnLine (:31) separates '''
          '''pcConfig from zqZeroConfig (allOnLine_separates, :41), and ceiling_of_related (:46) holds over a relation given as a '''
          '''hypothesis; the order on it, %s, discharged at OPEN_TRAILS.md :%d (b774, `(R384)`(L)(n)).''' % (day, ROW, ROW, CW, CWORD, cw_ln))
    ol = ('''`%s` (its entry :18889; carried at :18987; b774's dated line at :%d) CLOSED at b775 under `(R385)`(1)(j): its object '''
          '''stands built in both kernels, at SIDE-kernel v1.9 (4705c562) as Bridge/OnePageStatement.lean, its three rows each a '''
          '''declaration closed by the name that proves it (OnePage.seven_classes :25, OnePage.produces_offline_def :29, '''
          '''OnePage.none_produce :41), and at SIDE-explicit-formula v0.42 (4964e957) as SIDEExplicitFormula/OnePageStatement.lean, its '''
          '''nineteen rows; the status b774 left waiting on the author's word (relay data/b774_misses.txt (15)) given by the ruling.''' % (
              ORDER, sf_ln))
    return fl, ol


def c1(mode):
    from standing import orders as O
    day = E.today()
    pp_head = E.git(PP, 'rev-parse', 'HEAD').strip()
    origin = E.git(PP, 'rev-parse', 'origin/main').strip()
    base_o, base_f = E.at_head(OT), E.at_head(FIND)
    OL = base_o.split(NL)
    led = json.loads(relay_bytes(L774).decode('utf-8')).get('ledger') or []
    cw_ln, cw_sha = banked(led, 'cw')
    sf_ln, sf_sha = banked(led, 'sf')
    if cw_ln is None or sf_ln is None:
        E.die('data/b774_ledgers.json DOES NOT BANK ONE LINE EACH FOR cw AND sf')
    src = E.source()
    rows_in = ROWS + [('i', 'pp', OT, cw_ln, '`%s` (its entry :19749)' % CWORD, 's'),
                      ('i', 'pp', OT, cw_ln, 'DISCHARGED at b774', 's'),
                      ('i', 'pp', OT, cw_ln, 'AllOnLine separates pcConfig from zqZeroConfig', 's'),
                      ('i', 'pp', OT, cw_ln, 'ceiling_of_related holds over a relation given as a hypothesis', 's'),
                      ('j', 'pp', OT, sf_ln, '`%s` (its entry :18889; carried at :18987)' % ORDER, 's'),
                      ('j', 'pp', OT, sf_ln, 'its status waits for the author', 's')]
    rows = []
    for item, where, path, ln, anchor, kind in rows_in:
        v, how, line = O3.read_one(src, item, where, path, ln, anchor, kind)
        p = ('%s@%s:%s' % path if path[2] else '%s@%s' % path[:2]) if where == 'k' else ('relay ' + path if where == 'relay' else path)
        rows.append(dict(item=item, where=where, path=p, line=ln, anchor=anchor, kind=kind, verdict=v, how=how, line_text=line))
    fl, ol = compose(day, cw_ln, sf_ln)
    new_f = base_f + NL + fl + NL
    new_o = base_o + NL + ol + NL
    # ### the roster
    ob = dict(O.read(OL))
    oa = dict(O.read(new_o.split(NL)))
    moved = sorted(n for n in set(ob) | set(oa) if (ob.get(n) or {}).get('status') != (oa.get(n) or {}).get('status'))
    own = O._status(O.mask(ol), ORDER)
    # ### the planted controls
    p_row = O3.read_one(src, 'P', 'pp', FIND, ROW, 'BUILT AT v0.47', 's')[0]
    p_tag = O3.read_one(src, 'P', 'k', (EF, 'v0.47', None), None, '4705c562', 'r')[0]
    p_v18 = O3.read_one(src, 'P', 'k', (KN, 'v1.8', SFK), None, None, 'f')[0]
    p_ol = ol.replace(' CLOSED at b775 ', ' dated at b775 ')
    p_o = dict(O.read((base_o + NL + p_ol + NL).split(NL)))
    p_sha = E.sha(OL[cw_ln - 3]) if cw_ln >= 3 else None
    I = ids()
    text = fl + NL + ol
    idn = E.idcount(text, I)
    scr, wr = E.screened(text)
    ticks = [k for k, l in (('FINDINGS', fl), ('OPEN_TRAILS', ol)) if l.count('`') % 2]
    once = base_f.count(fl) == 0 and new_f.count(fl) == 1 and base_o.count(ol) == 0 and new_o.count(ol) == 1
    ctl = [('the bank read at its bytes committed at the relay`s HEAD: %s %s' % (L774, 'EQUAL' if committed(L774) else 'DIFFERS'), committed(L774)),
           ('b774`s line on %s at OPEN_TRAILS :%d by the sha256 banked for it (%s): %s' % (
               CWORD, cw_ln, cw_sha[:16], 'EQUAL' if E.sha(OL[cw_ln - 1]) == cw_sha else 'DIFFERS'), E.sha(OL[cw_ln - 1]) == cw_sha),
           ('b774`s dated line on %s at OPEN_TRAILS :%d by the sha256 banked for it (%s): %s' % (
               ORDER, sf_ln, sf_sha[:16], 'EQUAL' if E.sha(OL[sf_ln - 1]) == sf_sha else 'DIFFERS'), E.sha(OL[sf_ln - 1]) == sf_sha),
           ('the papers` path the worklist`s and b773_errata`s alike', E.PP == K.PP),
           ('the papers` HEAD %s and origin/main %s at the act`s base %s, the worklist`s PP_CHAIN empty: this the act`s first write there '
            '(N3)' % (pp_head[:8], origin[:8], K.PRE_PP[:8]), pp_head == K.PRE_PP and origin == K.PRE_PP and not K.PP_CHAIN),
           ('PLANTED: FINDINGS :%d read for "BUILT AT v0.47", the row not edited, reads NOT AS NAMED (%s)' % (ROW, p_row), p_row == 'NOT AS NAMED'),
           ('PLANTED: the tag v0.47 read at SIDE-kernel`s 4705c562 reads NOT AS NAMED (%s)' % p_tag, p_tag == 'NOT AS NAMED'),
           ('PLANTED: %s read at SIDE-kernel v1.8, before b774 built it, reads NOT AS NAMED (%s)' % (SFK, p_v18), p_v18 == 'NOT AS NAMED'),
           ('PLANTED: the line with its closing word taken out leaves %s OPEN (%s)' % (ORDER, (p_o.get(ORDER) or {}).get('status')),
            (p_o.get(ORDER) or {}).get('status') == 'OPEN'),
           ('PLANTED: the sha256 banked for b774`s line on %s read against OPEN_TRAILS :%d, two lines above it: %s' % (
               CWORD, cw_ln - 2, 'DIFFERS' if p_sha != cw_sha else 'EQUAL'), p_sha is not None and p_sha != cw_sha),
           ('the line`s own status by tools/standing/orders.py as composed: %s' % (own,), own is not None and own[0] == 'CLOSED'),
           ('each appended line entered one time, absent at HEAD', once),
           ('no field left in the appended text (%s)' % (sorted(set(E.FIELD.findall(text))) or 'none'), not E.FIELD.findall(text)),
           ('each appended line`s backticks paired (lines odd: %s)' % (ticks or 'none'), not ticks),
           ('OPEN_TRAILS` and FINDINGS` bytes at HEAD each a prefix of its new bytes (no line moves)',
            new_o.startswith(base_o) and new_f.startswith(base_f)),
           ('the orders by tools/standing/orders.py`s rule: at HEAD %d, OPEN %d ; after the write %d, OPEN %d ; moved %d (%s) ; wanted: %s '
            'OPEN before and CLOSED after, no other moved' % (
                len(ob), sum(1 for o in ob.values() if o['status'] == 'OPEN'), len(oa), sum(1 for o in oa.values() if o['status'] == 'OPEN'),
                len(moved), ', '.join(moved), ORDER),
            moved == [ORDER] and set(oa) == set(ob) and (ob.get(ORDER) or {}).get('status') == 'OPEN'
            and (oa.get(ORDER) or {}).get('status') == 'CLOSED'),
           ('the author`s identifiers, the account and a host`s address in the appended text: %d (%d read, never printed)' % (idn, len(I)),
            idn == 0 and len(I) >= 4),
           ('the card`s screens over the appended text: %d ; the [Q] word %s' % (scr, wr), scr == 0 and wr == 'READ')]
    bad = [r for r in rows if r['verdict'] != 'AGREES']
    ok = all(o for _w, o in ctl) and not bad
    W = ['%s -- (R385)(1)(i) AND (j): THE TWO LEDGER LINES OF THE CORRIGENDUM, READ %s by tools/b775_ledgers.py c1 %s; the papers` '
         'repository at HEAD %s' % (ACT, E.utc(), mode, pp_head[:8]), '',
         '### kinds: s a phrase of the line; f a file present at its ref; r a ref at its commit (tools/b773_orders.py read_one); b774`s '
         'two lines found by the line and sha256 relay data/b774_ledgers.json banks for them', '', '## THE CONTROLS']
    W += ['  %-160s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    W += ['', '## THE ROWS: item | file | line | kind | the anchor | verdict, how']
    for r in rows:
        W.append('  [%s] | %s | %s | %s | "%s" | %s, %s' % (r['item'], r['path'], ':%d' % r['line'] if r['line'] else '-', r['kind'],
                                                         r['anchor'] if r['anchor'] is not None else '-', r['verdict'], r['how']))
        if r['line_text'] is not None:
            n, _w = E.screened(r['line_text'])
            W.append('     THE LINE AS IT STANDS: %s' % ('<withheld: the screens flag it>' if n else r['line_text'][:300]))
    nag = sum(1 for r in rows if r['verdict'] == 'AGREES')
    W += ['', '### ### **THE NAMED LINES: READ %d ; AGREE %d ; NOT AS NAMED %d ; NOT FOUND %d ; LINES 2 ; THE ORDERS %d, OPEN %d, TO %d, '
          'OPEN %d, MOVED %s ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
              len(rows), nag, sum(1 for r in rows if r['verdict'] == 'NOT AS NAMED'), sum(1 for r in rows if r['verdict'] == 'NOT FOUND'),
              len(ob), sum(1 for o in ob.values() if o['status'] == 'OPEN'), len(oa), sum(1 for o in oa.values() if o['status'] == 'OPEN'),
              ', '.join(moved) or 'none', sum(1 for _w, o in ctl if o), len(ctl),
              ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD')]
    print(NL.join(W))
    print('')
    print('## THE APPENDED LINES')
    print('    FINDINGS.md: ' + fl)
    print('    OPEN_TRAILS.md: ' + ol)
    if mode == 'dry':
        return 0 if ok else 1
    if not ok:
        E.die('A CONTROL NOT AS WANTED OR A ROW NOT AGREEING')
    for p in (LBANK, LJSON):
        if os.path.exists(p):
            E.die('%s STANDS ALREADY' % os.path.basename(p))
    sect = NL.join(W) + NL
    if E.idcount(sect, I) or E.screened(sect)[0]:
        E.die('AN IDENTIFIER, THE ACCOUNT OR A SCREENED LINE IN THE BANK')
    for rel, new in ((FIND, new_f), (OT, new_o)):
        E.put(os.path.join(PP, rel), new)
        with open(os.path.join(PP, rel), 'rb') as f:
            if f.read().decode('utf-8') != new:
                E.die('%s: THE WRITTEN FILE IS NOT THE COMPOSED BYTES (THE PAPERS` FILE WRITTEN; READ IT)' % rel)
    nf, no = len(base_f.split(NL)) - 1, len(base_o.split(NL)) - 1
    at_f = new_f.split(NL).index(fl, nf) + 1
    at_o = new_o.split(NL).index(ol, no) + 1
    ledger = [dict(key='i', file=FIND, line=at_f, sha256=E.sha(fl), order=None),
              dict(key='j', file=OT, line=at_o, sha256=E.sha(ol), order=ORDER)]
    W += ['', '## THE LEDGER: key | file | line | order | sha256']
    W += ['  [%s] | %s | :%d | %s | %s' % (r['key'], r['file'], r['line'], r['order'] or '-', r['sha256'][:16]) for r in ledger]
    W += ['', '### ### **THE LEDGER: FINDINGS %d TO %d LINES ; OPEN_TRAILS %d TO %d LINES ; LINES ENTERED 2 ; THE ORDERS %d, OPEN %d, TO %d, '
          'OPEN %d ; sha256 %s AND %s.**' % (nf, len(new_f.split(NL)) - 1, no, len(new_o.split(NL)) - 1, len(ob),
                                             sum(1 for o in ob.values() if o['status'] == 'OPEN'), len(oa),
                                             sum(1 for o in oa.values() if o['status'] == 'OPEN'), E.sha(new_f)[:16], E.sha(new_o)[:16])]
    E.put(LBANK, NL.join(W) + NL)
    E.put(LJSON, json.dumps(dict(act=ACT, at=E.utc(), pp_head=pp_head, rows=rows, controls=[[w, o] for w, o in ctl], ledger=ledger,
                                 orders_before=[len(ob), sum(1 for o in ob.values() if o['status'] == 'OPEN')],
                                 orders_after=[len(oa), sum(1 for o in oa.values() if o['status'] == 'OPEN')], moved=moved,
                                 findings_sha256=E.sha(new_f), trail_sha256=E.sha(new_o)), ensure_ascii=False, indent=1) + NL)
    print('')
    print(NL.join(W[-6:]))
    print('written FINDINGS.md and OPEN_TRAILS.md in the papers` repository; data/b775_ledgers.txt and .json')
    return 0


def main(argv):
    if len(argv) == 2 and argv[0] == 'c1' and argv[1] in ('dry', 'write'):
        return c1(argv[1])
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
