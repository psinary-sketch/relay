# -*- coding: utf-8 -*-
"""tools/b773_annotate.py -- b773, (R383)(5) [G7]: THE DATED ANNOTATIONS of entries (a) and (h), each one line appended as (4) orders,
and the line of entry (k) beneath the held document's status line, no other byte of it changed.

Written by the Write tool and committed before its run (N2); its reads from tools/b773_errata.py (relay 6dfc99ed) and tools/b773_orders.py
(relay d94b3dcd), imported and not copied.

  g7 dry|write   (a) one dated line at OPEN_TRAILS' end naming the historical ledger's item E-5 by its place
                 (archive/2026-08-24-ledger-split/OPEN_TRAILS-archive-2-historical-landings-and-programs.md :2335), the archive file not
                 edited ((4)), in the entry's own words: E-5 CLOSED, and the classical fact.
                 (h) the seat's search of OPEN_TRAILS.md and FINDINGS.md for the archimedean kernel's zero placed at 2 pi: the two files as
                 named, and the two ledgers' split archives of 2026-08-24 beside them; each line found printed with its place in
                 data/b773_annotations.txt with the count; each line found annotated by one dated line at its ledger's end naming its place,
                 in the entry's words: the zero is u0 of relay data/b440_closing.txt :42. The matcher's positive control: the same matcher
                 over two papers that place the zero at 2 pi; a wider matcher's lines printed beside for the hand read.
                 (k) the entry's quoted line inserted beneath phase1.5/proofs/HELD_WMINEDERIV_crystallization.md :3, no other byte changed.
                 THE WRITE: OPEN_TRAILS.md, its lines at its end, no line above them changed; the held document, one line after :3;
                 data/b773_annotations.txt; the [G7] section of data/b773_fact_items_read.txt and its json; data/b773_lines_g7.txt and .json.

No PLACE-papers line is printed but the lines this tool appends and the rows and lines read, through the screens; the identifiers and the
account are counted, never printed; no git write; nothing fetched; nothing built.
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
import b773_worklist as K   # noqa: E402
import b773_errata as E     # noqa: E402
import b773_orders as O3    # noqa: E402

ACT, NL, PP = 'b773', '\n', K.PP
ENTRIES, ENTRIES_SHA = os.path.join(D, 'b773_entries.txt'), 'd55b0c906c4339f2'
OT, FIND = 'OPEN_TRAILS.md', 'FINDINGS.md'
ARCH = 'archive/2026-08-24-ledger-split/'
OT_A1 = ARCH + 'OPEN_TRAILS-archive-1-seam-records-through-nineteenth.md'
OT_A2 = ARCH + 'OPEN_TRAILS-archive-2-historical-landings-and-programs.md'
FI_A1 = ARCH + 'FINDINGS-archive-1-entries-through-2026-08-20c.md'
FI_A2 = ARCH + 'FINDINGS-archive-2-entries-2026-08-21-and-22.md'
NAMED = (OT, FIND)
ARCHIVES = (OT_A1, OT_A2, FI_A1, FI_A2)
LEDGER_OF = {OT: OT, OT_A1: OT, OT_A2: OT, FIND: FIND, FI_A1: FIND, FI_A2: FIND}
CONTROL = {'day1/A_Place_to_Stand.md': {2279, 2285}, 'phase1.5/proofs/THE_RESIDUE_OF_RH.md': {148}}
HELD, HELD_STATUS = 'phase1.5/proofs/HELD_WMINEDERIV_crystallization.md', 3
E5_LINE = 2335
B440, B440_LINE, U0 = 'data/b440_closing.txt', 42, 'u0 = 6.289835988836902779665090100822'
ABANK = os.path.join(D, 'b773_annotations.txt')
FBANK, FJSON = os.path.join(D, 'b773_fact_items_read.txt'), os.path.join(D, 'b773_fact_items_read.json')
LBANK, LJSON = os.path.join(D, 'b773_lines_g7.txt'), os.path.join(D, 'b773_lines_g7.json')
PP_BEFORE = '5e94f354'   # ### [G6]'s commit in the papers (step 28), the last of the worklist's PP_CHAIN
LEFT = 'W-ORD-ANNEX-D-SINGLE-ZERO'   # ### the order [G3] left out NOT AS NAMED: named in no appended line
SCRATCH_H = (0, 1)   # ### the seat's scratch read of 16:23Z-16:24Z: the two files as named 0 lines, their split archives 1

# ### THE MATCHER: a line that names the kernel and places a zero, a crossing or a sign change at 2 pi
#     ("u = 2pi", "u ~ 2pi", "at 2pi", "near 2pi", "at u = 2pi"), 2 pi as the symbol or as "pi" spelled
TWO_PI = r'2\s*(?:π|pi\b)'
ZM = re.compile(r'(?:(?<![A-Za-z0-9_])u\s*[=≈~]\s*' + TWO_PI + r'|\b(?:at|near)\s+(?:`?u\s*[=≈~]\s*)?' + TWO_PI + r')(?![0-9A-Za-z/²])')
KW = re.compile(r'ψ|digamma|W_∞|W_inf|h₊|h_\+|archimedean|kernel')
# ### THE WIDER MATCHER, for the hand read: 2 pi standing alone or 6.28, in a line that names the kernel
W2 = re.compile(r'(?<![0-9A-Za-z.])2 ?(?:π|pi\b)(?![0-9A-Za-z/²])|6\.28')
PLANTED = [('the kernel Re ψ(1/4 + iu/2) − log π crosses at `u = 2π`', True),
           ('`W_∞` changes sign near 2π on the admissible class', True),
           ('And `2π` is not `u0`; `h₊(2π) = −1.06e−03`', False),
           ('a window with support L = log(T/2π)', False),
           ('the kernel crosses zero at u = 2πe', False)]


def zm(line):
    return bool(ZM.search(line) and KW.search(line))


def g7(mode):
    from standing import orders as O
    with open(ENTRIES, 'rb') as f:
        eb = f.read()
    et = eb.decode('utf-8')
    day = E.today()
    pp_head = E.git(PP, 'rev-parse', 'HEAD').strip()
    chain = list(K.PP_CHAIN)
    base_o = E.at_head(OT)
    base_h = E.at_head(HELD)
    src = E.source()
    rows = []

    def row(group, item, where, path, ln, anchor, kind):
        v, how, line = O3.read_one(src, item, where, path, ln, anchor, kind)
        rows.append(dict(group=group, item=item, where=where, path=path, line=ln, anchor=anchor, kind=kind, verdict=v, how=how, line_text=line))
        return v
    # ### (a)
    row('a', 'E-5', 'pp', OT_A2, E5_LINE, 'E-5 — THE ANGLE SITTING (~0.4).', 's')
    row('a', 'E-5', 'pp', OT_A2, E5_LINE, 'The 3π/4 Frobenius angle (the supersingular balanced position) against the metaplectic quarter-twist', 's')
    row('a', 'entry', 'relay', 'data/b773_entries.txt', 5, '(a) E-5 CLOSED. Item E-5 of the historical ledger closes by one dated line beneath it', 's')
    e5 = []
    for p in NAMED + ARCHIVES:
        for i, l in enumerate(src('pp', p)):
            if re.search(r'(?<![A-Za-z0-9-])E-5(?![0-9])', l):
                e5.append((p, i + 1, bool(re.match(r'^- \*\*E-5 — ', l))))
    # ### (h)
    row('h', 'entry', 'relay', 'data/b773_entries.txt', 19, 'the zero is u0 of relay data/b440_closing.txt :42', 's')
    row('h', 'zero', 'relay', B440, B440_LINE, U0, 's')
    row('h', 'record', 'pp', OT, 6011, 'It is the zero of a different function agreeing with h₊ to O(u⁻²)', 's')
    row('h', 'record', 'pp', OT, 6113, 'which is not u0', 's')
    found, yields, wide = [], {}, []
    for p in NAMED + ARCHIVES:
        L = src('pp', p)
        n = 0
        for i, l in enumerate(L):
            if zm(l):
                n += 1
                found.append(dict(path=p, line=i + 1, text=l, ledger=LEDGER_OF[p]))
            elif W2.search(l) and KW.search(l):
                m = W2.search(l)
                wide.append(dict(path=p, line=i + 1, window=l[max(0, m.start() - 90):m.end() + 90]))
        yields[p] = (n, len(L) - 1 if L and L[-1] == '' else len(L))   # ### the lines read, the empty piece after the final line end not counted
    n_named = sum(yields[p][0] for p in NAMED)
    n_arch = sum(yields[p][0] for p in ARCHIVES)
    for x in found:
        row('h', 'found', 'pp', x['path'], x['line'], 'crossing at u = 2π', 's')
    ctl_found = {}
    for p, want in CONTROL.items():
        ctl_found[p] = sorted(i + 1 for i, l in enumerate(src('pp', p)) if zm(l))
    ctl_ok = all(set(want) <= set(ctl_found[p]) for p, want in CONTROL.items())
    pl_ok = [zm(t) == w for t, w in PLANTED]
    # ### (k)
    row('k', 'held', 'pp', HELD, 1, 'HELD DIFF SET', 's')
    row('k', 'held', 'pp', HELD, HELD_STATUS, 'Status: HELD for author ruling. NOTHING applied.', 's')
    row('k', 'entry', 'relay', 'data/b773_entries.txt', 25, 'The act adds one dated line beneath its status line and changes no other byte of it', 's')
    kl = [l for l in et.split(NL) if l.startswith('(k) ')]
    km = re.search(r'changes no other byte of it: "([^"]+)"', kl[0]) if len(kl) == 1 else None
    K_LINE = km.group(1) if km else ''
    HL = base_h.split(NL)
    new_h = NL.join(HL[:HELD_STATUS] + [K_LINE] + HL[HELD_STATUS:])
    NH = new_h.split(NL)
    # ### the OPEN_TRAILS lines
    A_LINE = ('Dated line, %s, b773, `(R383)`(5) [G7], entry (a), to the historical ledger\'s item E-5, %s :%d, its words kept and the '
              'archive file not edited: E-5 CLOSED. The Frobenius angle 3 pi / 4 and the quarter-twist are tied at the prime 2 by the number '
              '1 + i, a classical fact.' % (day, OT_A2, E5_LINE))
    H_LINES = []
    for x in found:
        kept = 'its words kept and the archive file not edited' if x['path'].startswith(ARCH) else 'its words kept and the line not rewritten'
        H_LINES.append((x, 'Dated line, %s, b773, `(R383)`(5) [G7], entry (h), an annotation to %s :%d, which places the archimedean '
                           'kernel\'s zero at 2 pi, %s, and no ERRATA entry (the search and its count in relay data/b773_annotations.txt): '
                           'the zero is u0 of relay data/b440_closing.txt :42.' % (day, x['path'], x['line'], kept)))
    ot_app = [A_LINE] + [t for x, t in H_LINES if x['ledger'] == OT]
    fi_app = [t for x, t in H_LINES if x['ledger'] == FIND]
    new_o = base_o + NL + (NL + NL).join(ot_app) + NL
    NO = new_o.split(NL)
    nb = len(base_o.split(NL)) - 1
    led = [dict(key='a', file=OT, line=NO.index(A_LINE, nb) + 1, sha256=E.sha(A_LINE))]
    led += [dict(key='h', file=OT, line=NO.index(t, nb) + 1, sha256=E.sha(t), place='%s :%d' % (x['path'], x['line']))
            for x, t in H_LINES if x['ledger'] == OT]
    led += [dict(key='k', file=HELD, line=HELD_STATUS + 1, sha256=E.sha(K_LINE))]
    # ### the annotations bank
    AL = ['%s -- (R383)(5) [G7], ENTRY (h): THE LINES THAT PLACE THE ARCHIMEDEAN KERNEL`S ZERO AT 2 PI, FOUND BY THE SEAT`S SEARCH OF '
          'OPEN_TRAILS.md AND FINDINGS.md, EACH WITH ITS PLACE, AND THEIR ANNOTATIONS (%s; the papers` HEAD %s)' % (ACT, E.utc(), pp_head[:8]), '',
          '### the entry`s words: "Five dated lines that place it at 2 pi each take one annotation beneath and no ERRATA entry: the zero is u0 '
          'of relay data/b440_closing.txt :42. The five lines are found by the seat`s search of OPEN_TRAILS.md and FINDINGS.md for the '
          'kernel`s zero placed at 2 pi; each line found is printed in data/b773_annotations.txt with its place, and where the count is not '
          'five the bank prints the count and the lines found are annotated" (relay data/b773_entries.txt, entry (h)).',
          '### THE MATCHER: a line that names the kernel (psi, the digamma, W_inf, h+, "archimedean" or "kernel") and places a value at 2 pi '
          'in one of the forms "u = 2 pi", "u ~ 2 pi", "at 2 pi", "near 2 pi" or "at u = 2 pi", 2 pi as the symbol or spelled, not followed '
          'by a further letter or digit; each file read at the papers` HEAD.',
          '### THE SCOPE: the two files as named; and beside them, read the same way, the two ledgers` split archives of 2026-08-24 '
          '(archive/2026-08-24-ledger-split/, two files of OPEN_TRAILS and two of FINDINGS), which hold those ledgers` lines before that '
          'date, as entry (a) reads the second of them as "the historical ledger". Each line found annotated by one dated line at its '
          'ledger`s end naming its place; no archive file is edited ((4)). The reading of the scope is the seat`s (data/b773_misses.txt (17)).', '',
          '## THE YIELD, BY FILE: file | lines matching | lines read']
    AL += ['  %s | %d | %d' % (p, yields[p][0], yields[p][1]) for p in NAMED + ARCHIVES]
    AL += ['', '## THE TWO FILES AS NAMED: %d LINES ; THEIR SPLIT ARCHIVES: %d LINES ; THE COUNT %d, %s' % (
        n_named, n_arch, n_named + n_arch, 'FIVE' if n_named + n_arch == 5 else 'NOT FIVE'), '', '## THE LINES FOUND, EACH WITH ITS PLACE']
    for x in found:
        n, _w = E.screened(x['text'])
        AL.append('  %s :%d -- %s' % (x['path'], x['line'], '<withheld: the screens flag it>' if n else x['text']))
    if not found:
        AL.append('  none')
    AL += ['', '## THE ANNOTATIONS, ONE DATED LINE EACH AT ITS LEDGER`S END']
    for d in led:
        if d['key'] == 'h':
            AL.append('  OPEN_TRAILS.md :%d, to %s, sha256 %s' % (d['line'], d['place'], d['sha256'][:16]))
    AL += ['', '## THE ZERO: relay %s :%d reads "%s" (AGREES); OPEN_TRAILS :6011 and :6113 read that 2 pi is not u0, the zero of a '
           'different function agreeing with the kernel to O(u^-2) and its classical asymptote (each AGREES); they place no zero at 2 pi and '
           'take no annotation.' % (B440, B440_LINE, U0), '',
           '## THE MATCHER`S POSITIVE CONTROL: the same matcher over two papers that place the zero at 2 pi finds %s. These are paper lines; '
           'no paper sentence is edited at this act (N5), and they are printed here for the measure, not annotated.' % '; '.join(
               '%s %s' % (p, ', '.join(':%d' % i for i in ctl_found[p])) for p in CONTROL),
           '## THE MATCHER`S PLANTED LINES: %d of %d read as wanted.' % (sum(pl_ok), len(pl_ok)), '',
           '## THE WIDER READING, FOR THE HAND READ: 2 pi standing alone or 6.28 in a line that names the kernel and that the matcher does not '
           'take, %d lines; read by the seat, none places the kernel`s zero at 2 pi (OPEN_TRAILS :6011 says it is not there; the others write 2 '
           'pi in a factor 1/(2 pi) or a scaling by 2 pi, in a log 2 pi, or name u0 at 6.2898...):' % len(wide)]
    for w in wide:
        n, _w = E.screened(w['window'])
        AL.append('  %s :%d -- %s' % (w['path'], w['line'], '<withheld: the screens flag it>' if n else w['window']))
    AL += ['', '### ### **(h): THE TWO FILES AS NAMED %d LINES ; THEIR SPLIT ARCHIVES %d ; THE COUNT %d, %s ; ANNOTATED %d ; THE CONTROL %s ; '
           'NO ERRATA ENTRY.**' % (n_named, n_arch, n_named + n_arch, 'FIVE' if n_named + n_arch == 5 else 'NOT FIVE', len(H_LINES),
                                    'FOUND' if ctl_ok else 'NOT FOUND')]
    atext = NL.join(AL) + NL
    # ### the controls
    ob = dict(O.read(base_o.split(NL)))
    oa = dict(O.read(new_o.split(NL)))
    moved = sorted(n for n in set(ob) | set(oa) if (ob.get(n) or {}).get('status') != (oa.get(n) or {}).get('status'))
    app = ot_app + fi_app + [K_LINE]
    text = NL.join(app)
    I = E.ids()
    allt = text + NL + atext
    idn = E.idcount(allt, I)
    scr, wr = E.screened(allt)
    ticks = [k + 1 for k, l in enumerate(app) if l.count('`') % 2]
    once = all(base_o.count(x) == 0 and new_o.count(x) == 1 for x in ot_app) and base_h.count(K_LINE) == 0 and new_h.count(K_LINE) == 1
    agree = {g: all(r['verdict'] == 'AGREES' for r in rows if r['group'] == g) for g in ('a', 'h', 'k')}
    items = [x for x in e5 if x[2]]
    ctl = [('the entries at their amended bytes (sha256 %s), LF, entries (a), (h) and (k) once each' % ENTRIES_SHA,
            E.sha(eb)[:16] == ENTRIES_SHA and b'\r' not in eb and len(kl) == 1),
           ('the papers` HEAD %s, [G6]`s commit %s the last of the worklist`s PP_CHAIN (%s) (N3: [G6] committed before [G7])' % (
               pp_head[:8], PP_BEFORE, chain[-1][1] if chain else 'none'), pp_head.startswith(PP_BEFORE) and bool(chain) and chain[-1][1] == PP_BEFORE),
           ('(a): the named lines read %s ; the item E-5 stands once as an item in the ledgers and their archives (%s), mentions beside %d' % (
               'AGREE' if agree['a'] else 'NOT AS NAMED', ', '.join('%s :%d' % (p, i) for p, i, _h in items) or 'none', len(e5) - len(items)),
            agree['a'] and [(p, i) for p, i, _h in items] == [(OT_A2, E5_LINE)]),
           ('(h): the named lines read %s ; the matcher`s planted lines %d of %d as wanted' % (
               'AGREE' if agree['h'] else 'NOT AS NAMED', sum(pl_ok), len(pl_ok)), agree['h'] and all(pl_ok)),
           ('(h) POSITIVE CONTROL: the matcher finds %s' % '; '.join('%s %s' % (p, ctl_found[p]) for p in CONTROL), ctl_ok),
           ('(h): the counts equal to the seat`s scratch read (the two files %d, their archives %d; read %d, %d)' % (
               SCRATCH_H[0], SCRATCH_H[1], n_named, n_arch), (n_named, n_arch) == SCRATCH_H),
           ('(h): each line found in OPEN_TRAILS or its archives, each annotated once (%d found, %d annotated)' % (len(found), len(H_LINES)),
            all(x['ledger'] == OT for x in found) and len(H_LINES) == len(found) and not fi_app),
           ('(k): the named lines read %s ; the line is entry (k)`s quoted words (%d characters)' % (
               'AGREE' if agree['k'] else 'NOT AS NAMED', len(K_LINE)), agree['k'] and K_LINE.startswith('SUPERSEDED 2026-11-27 by the author')),
           ('(k): the held document`s new bytes, the new :%d taken out, equal its bytes at HEAD (no other byte changed)' % (HELD_STATUS + 1),
            NL.join(NH[:HELD_STATUS] + NH[HELD_STATUS + 1:]) == base_h and NH[HELD_STATUS] == K_LINE),
           ('the two papers files written in the worklist`s PP_EDITED (N5)', OT in K.PP_EDITED and HELD in K.PP_EDITED),
           ('the order [G3] left out named in no appended line or bank (%d)' % allt.count(LEFT), allt.count(LEFT) == 0),
           ('no order named in the appended lines (%d)' % text.count('W-ORD-'), text.count('W-ORD-') == 0),
           ('each appended line entered one time, absent at HEAD', once),
           ('no field left in the appended lines (%s)' % (sorted(set(E.FIELD.findall(text))) or 'none'), not E.FIELD.findall(text)),
           ('each appended line`s backticks paired (lines odd: %s)' % (ticks or 'none'), not ticks),
           ('OPEN_TRAILS` bytes at HEAD a prefix of the new bytes (no line moves)', new_o.startswith(base_o)),
           ('the orders by tools/standing/orders.py`s rule: at HEAD %d, OPEN %d ; after the write %d, OPEN %d ; moved %d (%s)' % (
               len(ob), sum(1 for o in ob.values() if o['status'] == 'OPEN'), len(oa), sum(1 for o in oa.values() if o['status'] == 'OPEN'),
               len(moved), ', '.join(moved) or 'none'), not moved and set(oa) == set(ob)),
           ('the author`s identifiers, the account and a host`s address in the lines and the bank: %d (%d read, never printed)' % (idn, len(I)),
            idn == 0 and len(I) >= 4),
           ('the card`s screens over the lines and the bank: %d ; the [Q] word %s' % (scr, wr), scr == 0 and wr == 'READ')]
    ok = all(o for _w, o in ctl)
    P = ['', '## [G7] THE DATED ANNOTATIONS OF ENTRIES (a) AND (h) AND THE LINE OF ENTRY (k), READ %s by tools/b773_annotate.py g7; the papers` '
         'repository at HEAD %s' % (E.utc(), pp_head[:8]), '### kinds: s a phrase of the line (relay exactly; papers normalised, no fetch)', '',
         '## THE CONTROLS']
    P += ['  %-160s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    P += ['', '## THE ROWS: group | item | file | line | the anchor | verdict, how']
    for r in rows:
        P.append('  (%s) [%s] | %s | :%d | "%s" | %s, %s' % (r['group'], r['item'], r['path'], r['line'], r['anchor'], r['verdict'], r['how']))
        if r['line_text'] is not None:
            n, _w = E.screened(r['line_text'])
            P.append('     THE LINE AS IT STANDS: %s' % ('<withheld: the screens flag it>' if n else r['line_text'][:400]))
    P += ['', '## E-5 IN THE LEDGERS AND THEIR ARCHIVES: %s' % '; '.join('%s :%d%s' % (p, i, ' (THE ITEM)' if h else '') for p, i, h in e5)]
    P += ['', '## THE OUTCOMES: (a) the dated line appended naming %s :%d ; (h) the two files as named %d lines, their split archives %d, '
          'the count %d, %s, annotated %d ; (k) the line beneath %s :%d' % (
              OT_A2, E5_LINE, n_named, n_arch, n_named + n_arch, 'FIVE' if n_named + n_arch == 5 else 'NOT FIVE', len(H_LINES), HELD, HELD_STATUS)]
    nag = sum(1 for r in rows if r['verdict'] == 'AGREES')
    P += ['', '### ### **[G7] THE NAMED LINES: READ %d ; AGREE %d ; NOT AS NAMED %d ; NOT FOUND %d ; OPEN_TRAILS LINES %d ; THE HELD DOCUMENT 1 '
          'LINE ; THE ORDERS %d, OPEN %d, MOVED %d ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
              len(rows), nag, sum(1 for r in rows if r['verdict'] == 'NOT AS NAMED'), sum(1 for r in rows if r['verdict'] == 'NOT FOUND'),
              len(ot_app), len(oa), sum(1 for o in oa.values() if o['status'] == 'OPEN'), len(moved), sum(1 for _w, o in ctl if o), len(ctl),
              ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD')]
    print(NL.join(P))
    print('')
    print('## THE APPENDED TEXT (OPEN_TRAILS)')
    for x in ot_app:
        print('    ' + x)
    print('## THE LINE BENEATH THE HELD DOCUMENT`S :%d' % HELD_STATUS)
    print('    ' + K_LINE)
    print('')
    print('## THE ANNOTATIONS BANK WHOLE')
    print(atext)
    if mode == 'dry':
        return 0 if ok else 1
    if not ok:
        E.die('A CONTROL NOT AS WANTED')
    for p in (ABANK, LBANK, LJSON):
        if os.path.exists(p):
            E.die('%s STANDS ALREADY' % os.path.basename(p))
    fb = open(FBANK, encoding='utf-8').read()
    fj = json.load(open(FJSON, encoding='utf-8'))
    if '## [G7] ' in fb or 'G7' in fj.get('groups', {}):
        E.die('THE READ BANK HOLDS A [G7] SECTION ALREADY')
    sect = NL.join(P) + NL
    if E.idcount(sect, I) or E.screened(sect)[0]:
        E.die('AN IDENTIFIER, THE ACCOUNT OR A SCREENED LINE IN THE BANK`S SECTION')
    for rel, t in ((OT, new_o), (HELD, new_h)):
        E.put(os.path.join(PP, *rel.split('/')), t)
        with open(os.path.join(PP, *rel.split('/')), 'rb') as f:
            if f.read().decode('utf-8') != t:
                E.die('%s: THE WRITTEN FILE IS NOT THE COMPOSED BYTES (THE PAPERS` FILE WRITTEN; READ IT)' % rel)
    E.put(ABANK, atext)
    E.put(FBANK, fb.rstrip(NL) + NL + sect)
    fj.setdefault('groups', {})['G7'] = dict(at=E.utc(), pp_head=pp_head, rows=rows, e5=e5,
                                             h=dict(named=n_named, archives=n_arch, found=[dict(path=x['path'], line=x['line']) for x in found],
                                                    control=ctl_found, wide=[dict(path=w['path'], line=w['line']) for w in wide]),
                                             controls=[[w, o] for w, o in ctl])
    E.put(FJSON, json.dumps(fj, ensure_ascii=False, indent=1) + NL)
    LP = ['%s -- (R383)(5) [G7]: THE LINES APPENDED AND THE LINE BENEATH THE HELD DOCUMENT`S STATUS LINE, EACH BY ITS FILE, LINE AND sha256 '
          '(%s; the papers` HEAD %s before the write)' % (ACT, E.utc(), pp_head[:8]), '', '## key | file | line | sha256 of the line']
    LP += ['  [%s] | %s | :%d | %s' % (d['key'], d['file'], d['line'], d['sha256'][:16]) for d in led]
    LP += ['', '## the bank: data/b773_annotations.txt | %d lines | %s' % (atext.count(NL), E.sha(atext)[:16])]
    LP += ['', '### ### **[G7]: OPEN_TRAILS %d TO %d LINES, sha256 %s ; THE HELD DOCUMENT %d TO %d LINES, sha256 %s ; LINES %d.**' % (
        nb, len(NO) - 1, E.sha(new_o)[:16], len(HL) - 1, len(NH) - 1, E.sha(new_h)[:16], len(led))]
    E.put(LBANK, NL.join(LP) + NL)
    E.put(LJSON, json.dumps(dict(act=ACT, group='G7', at=E.utc(), pp_head=pp_head, lines=led, ot_sha256=E.sha(new_o),
                                 held_sha256=E.sha(new_h), bank=dict(annotations=E.sha(atext))), ensure_ascii=False, indent=1) + NL)
    print(NL.join(LP))
    print('written OPEN_TRAILS.md and %s in the papers` repository; data/b773_annotations.txt; the [G7] section of '
          'data/b773_fact_items_read.txt and .json; data/b773_lines_g7.txt and .json' % HELD)
    return 0


def main(argv):
    if len(argv) == 2 and argv[0] == 'g7' and argv[1] in ('dry', 'write'):
        return g7(argv[1])
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
