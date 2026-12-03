# -*- coding: utf-8 -*-
"""tools/b776_orders.py -- b776, (R386) Component 1, part 4's block [O] (data/b776_sources_frame.txt :78-:82): THE THREE ARCHIVED ORDERS
entered at the end of OPEN_TRAILS.md in the papers' repository, each line as part 4 gives it; no line above the file's end moved.

Written by the Write tool and committed before its run (N2); its reads and file handling from tools/b773_errata.py and tools/b773_orders.py
(committed at b773), imported and not copied, as tools/b775_ledgers.py took them.

  o dry|write    THE READ (part 4 :82): tools/standing/orders.py's rule read for whether it takes a status from the line that enters an
                 order or from a later line -- read(), :218-:234, skips every line at or before the entry (`if i <= o['entry']: continue`),
                 so a status word on the entry line is not read; shown here on a planted order (one line naming it RETIRED reads OPEN; a
                 second line after it reads CLOSED). The four names absent from OPEN_TRAILS at HEAD; each named at the archive of 24 August
                 (archive/2026-08-24-ledger-split/OPEN_TRAILS-archive-2-historical-landings-and-programs.md, its blob at HEAD equal to its
                 blob at the papers' b8a61c56); OPEN_TRAILS :3149 and :4887, which (O1) cites; Invariance Barriers :514, which (O2) cites.
                 THE DRY READS (part 4 :82): the three lines as given, appended to OPEN_TRAILS at HEAD in memory and read by orders.py's
                 read(); the two kept orders must read OPEN and both orders of (O2) CLOSED. If either order of (O2) reads OPEN, (O2) is
                 written as two lines, the entry and then the retirement ((O2)'s line as given), and the dry read run again; if it still
                 reads OPEN, (O2)'s line is not written and the bank names it for the closing.
                 THE WRITE: OPEN_TRAILS.md, the lines at its end, each with a blank line before it; data/b776_block_o.txt and .json (the
                 read, the dry reads, the controls and each line by its number and sha256). The bank's name is not data/b776_orders.txt,
                 the name tools/standing/orders.py --bank writes.

No PLACE-papers line is printed but the lines this tool appends and a row NOT AS NAMED through the screens; the identifiers and the account
are counted, never printed; no git write; nothing fetched; no kernel read.
"""
import json
import os
import re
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
import b773_orders as O3    # noqa: E402

ACT, NL, PP = 'b776', '\n', K.PP
OT = 'OPEN_TRAILS.md'
PART4, PART4_SHA = os.path.join(D, 'b776_sources_frame.txt'), '8ccfc70bfba80bf7'
O_LINES = {'O1': 79, 'O2': 80, 'O3': 81}
OBANK, OJSON = os.path.join(D, 'b776_block_o.txt'), os.path.join(D, 'b776_block_o.json')
ARCH = 'archive/2026-08-24-ledger-split/OPEN_TRAILS-archive-2-historical-landings-and-programs.md'
ARCH_REV = 'b8a61c56'
IB = 'phase1.5/method/INVARIANCE_BARRIERS.md'
FACE, KD, KI, DICH = ('W-ORD-FACE-E-INDISTINGUISHABILITY', 'W-ORD-KAPPA-DISTRIBUTIVE', 'W-ORD-KAPPA-IDENTITY-FORM',
                      'W-ORD-E-DIFFICULTY-DICHOTOMY')
WANT = {FACE: 'OPEN', KD: 'CLOSED', KI: 'CLOSED', DICH: 'OPEN'}
OPENS = {'O1': FACE, 'O2': '%s and %s RETIRED' % (KD, KI), 'O3': '%s OPEN' % DICH}
# ### (O2)'s entry line, written only where the dry read of the line as given leaves an order of (O2) OPEN (part 4 :82): the seat's words,
# ### from part 4 :78's own; no status word in capitals, the entry line's status being read by no rule
O2_ENTRY = ('%s and %s, two of the three archived orders of (T)(7)\'s second item, held at b775 by the author\'s word on question 10 and '
            'read at %s (the papers\' %s, :1987 and :2325), entered here under (R386) block [O]; the next line retires both by the '
            'author\'s mark of 2026-12-02, its closing word read by tools/standing/orders.py from a line after the entry (part 4 of (R386), '
            '[O] :82).' % (KD, KI, ARCH, ARCH_REV))

# ### THE ROWS: (item, where, path, line, anchor, kind)
ROWS = [
    ('O2', 'pp', ARCH, 1987, '`W-ORD-KAPPA-DISTRIBUTIVE`', 's'),
    ('O3', 'pp', ARCH, 1988, '`W-ORD-E-DIFFICULTY-DICHOTOMY`', 's'),
    ('O1', 'pp', ARCH, 1989, '`W-ORD-FACE-E-INDISTINGUISHABILITY`', 's'),
    ('O1', 'pp', ARCH, 2289, 'a workable relativization theory for L-functions', 's'),
    ('O2', 'pp', ARCH, 2325, '`W-ORD-KAPPA-IDENTITY-FORM`', 's'),
    ('O1', 'pp', OT, 3149, 'the abstract relativization / oracle-separation lemma', 's'),
    ('O1', 'pp', OT, 4887, 'the relativized form is written into the barrier keystone as §10', 's'),
    ('O2', 'pp', IB, 514, 'Manuscript-resident structural reading, not a theorem of this paper', 's'),
] + [(k, 'pp', OT, None, n, 'x') for k, n in (('O1', FACE), ('O2', KD), ('O2', KI), ('O3', DICH))]


def ids():
    import b776_address_scan as SC
    import project_set as PS
    return [x for x in (SC.author_name(), SC.author_orcid(), SC.previous_address(), SC.previous_username(), PS.owner()) if x]


def given():
    """the three lines as part 4 gives them, each the text between 'Its line: "' and the line's last '"'."""
    b = open(PART4, 'rb').read()
    L = b.decode('utf-8').split(NL)
    out = {}
    for k, ln in O_LINES.items():
        m = re.match(r'^  \(%s\) .*? Its line: "(.*)"$' % k, L[ln - 1])
        out[k] = m.group(1) if m else None
    return b, out


def compose(base, lines):
    return base + ''.join(NL + l + NL for l in lines)


def statuses(O, text):
    r = dict(O.read(text.split(NL)))
    return {n: (r.get(n) or {}).get('status') for n in WANT}, r


def o(mode):
    from standing import orders as O
    day = E.today()
    pp_head = E.git(PP, 'rev-parse', 'HEAD').strip()
    base = E.at_head(OT)
    BL = base.split(NL)
    p4b, G = given()
    src = E.source()
    rows = []
    for item, where, path, ln, anchor, kind in ROWS:
        v, how, line = O3.read_one(src, item, where, path, ln, anchor, kind)
        rows.append(dict(item=item, path=path, line=ln, anchor=anchor, kind=kind, verdict=v, how=how, line_text=line))
    arch_head = E.git(PP, 'rev-parse', 'HEAD:' + ARCH).strip()
    arch_rev = E.git(PP, 'rev-parse', '%s:%s' % (ARCH_REV, ARCH)).strip()
    # ### the rule, on a planted order
    plant = 'W-ORD-B776-PLANTED-RULE'
    p1 = dict(O.read((base + NL + '%s RETIRED at b776, a planted line.' % plant + NL).split(NL))).get(plant, {}).get('status')
    p2 = dict(O.read((base + NL + '%s named at b776, a planted entry.' % plant + NL + '%s RETIRED at b776, a planted line.' % plant
                      + NL).split(NL))).get(plant, {}).get('status')
    # ### THE DRY READS
    ob = dict(O.read(BL))
    one = [G['O1'], G['O2'], G['O3']]
    s1, r1 = statuses(O, compose(base, one))
    form = 'one'
    lines, s2 = one, None
    if s1[KD] != 'CLOSED' or s1[KI] != 'CLOSED':
        form = 'two'
        lines = [G['O1'], O2_ENTRY, G['O2'], G['O3']]
        s2, _r2 = statuses(O, compose(base, lines))
        if s2[KD] != 'CLOSED' or s2[KI] != 'CLOSED':
            form = 'O2 not written'
            lines = [G['O1'], G['O3']]
    new = compose(base, lines)
    oa = dict(O.read(new.split(NL)))
    sf = {n: (oa.get(n) or {}).get('status') for n in WANT}
    moved = sorted(n for n in set(ob) & set(oa) if ob[n]['status'] != oa[n]['status'])
    added = sorted(set(oa) - set(ob))
    # ### the planted control: the retirement line with its closing word taken out
    p_line = G['O2'].replace(' RETIRED under ', ' named under ') if G['O2'] else ''
    sp, _rp = statuses(O, compose(base, [G['O1'], O2_ENTRY, p_line, G['O3']]))
    p_row = O3.read_one(src, 'P', 'pp', OT, 3149, 'the abstract relativization lemma of b776', 's')[0]
    I = ids()
    text = NL.join(lines)
    idn = E.idcount(text, I)
    scr, wr = E.screened(text)
    ticks = [k + 1 for k, l in enumerate(lines) if l.count('`') % 2]
    once = all(base.count(l) == 0 and new.count(l) == 1 for l in lines)
    nopen = lambda d: sum(1 for x in d.values() if x['status'] == 'OPEN')   # noqa: E731
    ctl = [('part 4 at its delivered bytes (sha256 %s, wanted %s)' % (E.sha(p4b)[:16], PART4_SHA), E.sha(p4b)[:16] == PART4_SHA),
           ('the three lines taken from part 4 :79-:81, each opening as its order (%s)' % ', '.join(
               '%s %s' % (k, 'AS GIVEN' if G[k] and G[k].startswith(OPENS[k]) else 'NOT FOUND') for k in sorted(G)),
            all(G[k] and G[k].startswith(OPENS[k]) for k in G)),
           ('THE RULE READ: a planted order named once, RETIRED on its own entry line, reads %s (wanted OPEN: the entry line`s status is '
            'not read, orders.py :225)' % p1, p1 == 'OPEN'),
           ('THE RULE READ: the same order entered on one line and RETIRED on the next reads %s (wanted CLOSED)' % p2, p2 == 'CLOSED'),
           ('the archive`s blob at HEAD %s equal to its blob at the papers` %s (%s)' % (arch_head[:12], ARCH_REV, arch_rev[:12]),
            bool(arch_head) and arch_head == arch_rev),
           ('the named lines read: %d of %d AGREE (the archive :1987, :1988, :1989, :2289, :2325 ; OPEN_TRAILS :3149, :4887 ; Invariance '
            'Barriers :514 ; the four names absent from OPEN_TRAILS at HEAD)' % (sum(1 for r in rows if r['verdict'] == 'AGREES'), len(rows)),
            all(r['verdict'] == 'AGREES' for r in rows)),
           ('PLANTED: OPEN_TRAILS :3149 read for words it does not carry reads NOT AS NAMED (%s)' % p_row, p_row == 'NOT AS NAMED'),
           ('PLANTED: (O2)`s line with its closing word taken out, after the entry line, leaves %s %s and %s %s (wanted OPEN, OPEN)' % (
               KD, sp[KD], KI, sp[KI]), sp[KD] == 'OPEN' and sp[KI] == 'OPEN'),
           ('THE LINES WRITTEN, IN THE FORM %s: %s' % (form.upper(), '; '.join('%s %s (wanted %s)' % (n, sf[n], WANT[n]) for n in WANT)),
            all(sf[n] == WANT[n] for n in WANT) and form != 'O2 not written'),
           ('the roster: at HEAD %d orders, %d OPEN ; after the write %d, %d OPEN ; added %s ; an earlier order`s status moved: %s' % (
               len(ob), nopen(ob), len(oa), nopen(oa), ', '.join(added) or 'none', ', '.join(moved) or 'none'),
            sorted(added) == sorted(WANT) and not moved),
           ('each appended line entered one time, absent at HEAD', once),
           ('no field left in the appended text (%s)' % (sorted(set(E.FIELD.findall(text))) or 'none'), not E.FIELD.findall(text)),
           ('each appended line`s backticks paired (lines odd: %s)' % (ticks or 'none'), not ticks),
           ('OPEN_TRAILS` bytes at HEAD a prefix of its new bytes (no line moves)', new.startswith(base)),
           ('the author`s identifiers, the account and a host`s address in the appended text: %d (%d read, never printed)' % (idn, len(I)),
            idn == 0 and len(I) >= 4),
           ('the card`s screens over the appended text: %d ; the [Q] word %s' % (scr, wr), scr == 0 and wr == 'READ')]
    ok = all(c for _w, c in ctl)
    W = ['%s -- (R386) PART 4`S BLOCK [O]: THE THREE ARCHIVED ORDERS AT THE END OF OPEN_TRAILS, READ %s by tools/b776_orders.py o %s; the '
         'papers` repository at HEAD %s' % (ACT, E.utc(), mode, pp_head[:8]), '',
         '### THE RULE (part 4 :82), read at tools/standing/orders.py: an order`s entry is the first line naming it, where it is OPEN; read()',
         '### (:218-:234) skips each line at or before the entry (:225), so its status comes from a LATER line, never the entering one.',
         '### kinds: s a phrase of the line; x absent from the file (tools/b773_orders.py read_one), each at HEAD', '',
         '## THE FIRST DRY READ: the three lines as part 4 gives them, after OPEN_TRAILS at HEAD',
         '  ' + ' ; '.join('%s %s' % (n, s1[n]) for n in WANT)]
    if s2 is not None:
        W += ['## THE SECOND DRY READ: (O2) as two lines, the entry and then the retirement (part 4 :82)',
              '  ' + ' ; '.join('%s %s' % (n, s2[n]) for n in WANT)]
    W += ['', '## THE CONTROLS']
    W += ['  %-170s %s' % (w, 'AS WANTED' if c else 'NOT AS WANTED') for w, c in ctl]
    W += ['', '## THE ROWS: item | file | line | kind | the anchor | verdict, how']
    for r in rows:
        W.append('  [%s] | %s | %s | %s | "%s" | %s, %s' % (r['item'], r['path'], ':%d' % r['line'] if r['line'] else '-', r['kind'],
                                                         r['anchor'], r['verdict'], r['how']))
        if r['line_text'] is not None:
            n, _w = E.screened(r['line_text'])
            W.append('     THE LINE AS IT STANDS: %s' % ('<withheld: the screens flag it>' if n else r['line_text'][:300]))
    W += ['', '### ### **[O]: THE FORM %s ; LINES %d ; %s ; THE ORDERS %d, OPEN %d, TO %d, OPEN %d ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
        form.upper(), len(lines), ' ; '.join('%s %s' % (n, sf[n]) for n in WANT), len(ob), nopen(ob), len(oa), nopen(oa),
        sum(1 for _w, c in ctl if c), len(ctl), ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD')]
    print(NL.join(W))
    print('')
    print('## THE APPENDED LINES (OPEN_TRAILS.md)')
    for l in lines:
        print('    ' + l)
    if mode == 'dry':
        return 0 if ok else 1
    if not ok:
        E.die('A CONTROL NOT AS WANTED')
    for p in (OBANK, OJSON):
        if os.path.exists(p):
            E.die('%s STANDS ALREADY' % os.path.basename(p))
    sect = NL.join(W) + NL
    if E.idcount(sect, I) or E.screened(sect)[0]:
        E.die('AN IDENTIFIER, THE ACCOUNT OR A SCREENED LINE IN THE BANK')
    E.put(os.path.join(PP, OT), new)
    with open(os.path.join(PP, OT), 'rb') as f:
        if f.read().decode('utf-8') != new:
            E.die('OPEN_TRAILS.md: THE WRITTEN FILE IS NOT THE COMPOSED BYTES (THE PAPERS` FILE WRITTEN; READ IT)')
    NLs, nb = new.split(NL), len(BL) - 1
    keys = {G['O1']: 'O1', O2_ENTRY: 'O2 entry', G['O2']: 'O2', G['O3']: 'O3'}
    ledger = [dict(key=keys[l], line=NLs.index(l, nb) + 1, sha256=E.sha(l)) for l in lines]
    W += ['', '## THE LEDGER: key | OPEN_TRAILS line | sha256 of the line']
    W += ['  [%s] | :%d | %s' % (r['key'], r['line'], r['sha256'][:16]) for r in ledger]
    W += ['', '### ### **THE LEDGER: OPEN_TRAILS %d TO %d LINES ; LINES ENTERED %d ; THE ORDERS %d, OPEN %d, TO %d, OPEN %d ; sha256 %s.**' % (
        nb, len(NLs) - 1, len(lines), len(ob), nopen(ob), len(oa), nopen(oa), E.sha(new)[:16])]
    E.put(OBANK, NL.join(W) + NL)
    E.put(OJSON, json.dumps(dict(act=ACT, at=E.utc(), pp_head=pp_head, form=form, first=s1, second=s2, after=sf, rows=rows,
                                 controls=[[w, c] for w, c in ctl], ledger=ledger, orders_before=[len(ob), nopen(ob)],
                                 orders_after=[len(oa), nopen(oa)], added=added, moved=moved, trail_sha256=E.sha(new)),
                            ensure_ascii=False, indent=1) + NL)
    print('')
    print(NL.join(W[-(len(ledger) + 3):]))
    print('written OPEN_TRAILS.md in the papers` repository; data/b776_block_o.txt and .json')
    return 0


def main(argv):
    if len(argv) == 2 and argv[0] == 'o' and argv[1] in ('dry', 'write'):
        return o(argv[1])
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
