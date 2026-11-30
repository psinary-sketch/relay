# -*- coding: utf-8 -*-
"""tools/b773_ledgers.py -- b773, (R383)(5) [G2]: THE LEDGER LINES. [A6] at OPEN_TRAILS' end; [M1] and [N1] at THE_METHOD_CANON's end;
[V1] at REGISTRY's end; each line a text or an entry of [A6] names read first.

Written by the Write tool and committed before its run (N2); its reads and its file handling taken from tools/b773_errata.py (committed at
relay 6dfc99ed), imported and not copied: the texts bank by its markers and its sha256, a row read at its file and line with its anchor
(exact, normalised, or across the line's hard wrap; else NOT AS NAMED; a file or a line absent NOT FOUND), each file's working bytes equal
to its bytes at HEAD, the identifiers and the card's screens over what is appended.

  g2 dry|write   THE TEXTS: [A6] from the ferry (data/b773_ferry.txt, between its two marker lines), its words then the seventeen entries
                 they name, each from its letter to its end as data/b773_entries.txt holds it, joined in that order by single spaces, one
                 line; [M1] and [N1] from data/b773_texts.txt, each one paragraph; [V1] the same, one line. Each entered as written.
                 THE READ (N4): the lines the texts name (the canon's sections XXII, its criterion (6), XXIV and XXV; REGISTRY's d1-1 row
                 and its Zenodo row), and the lines the seventeen entries name by file and line, by order name or by a kernel's file and
                 ref ((d), (e), (f), (g), (i), (j), (w), (z), (ag), (aj)); entries (c), (o), (ab), (ah), (ai), (am) and (at) name no file,
                 line, order or ref, and are entered with nothing to read. A file at a kernel's ref read by its presence (kind f) or its
                 absence where the entry says it is not yet there (kind a); an order by its count in OPEN_TRAILS (kind o: present; kind n:
                 absent where the entry says a later ruling enters it). A row not agreeing holds the write.
                 THE WRITE: the three files in one write, each at its end, a blank line before each paragraph; the [G2] section appended to
                 data/b773_fact_items_read.txt and its json; data/b773_ledgers_g2.txt and .json, each text by its lines and sha256.
                 Controls before the write, printed, four of them planted to fire.

No PLACE-papers line is printed but the texts this tool appends and a row NOT AS NAMED through the screens; the identifiers and the account
are counted, never printed; no git write; nothing fetched.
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
import b773_worklist as K   # noqa: E402
import b773_errata as E     # noqa: E402

ACT, NL, PP = 'b773', '\n', K.PP
FERRY, FERRY_SHA = os.path.join(D, 'b773_ferry.txt'), '18abf7b8425cdd47'      # ### data/b773_stepzero.txt :6
ENTRIES, ENTRIES_SHA = os.path.join(D, 'b773_entries.txt'), '015c8a97603db7b1'
OT, CANON, REG = 'OPEN_TRAILS.md', 'phase1.5/method/THE_METHOD_CANON.md', 'REGISTRY.md'
FBANK, FJSON = os.path.join(D, 'b773_fact_items_read.txt'), os.path.join(D, 'b773_fact_items_read.json')
LBANK, LJSON = os.path.join(D, 'b773_ledgers_g2.txt'), os.path.join(D, 'b773_ledgers_g2.json')
A6_LETTERS = ('c', 'd', 'e', 'f', 'g', 'i', 'j', 'o', 'w', 'z', 'ab', 'ag', 'ah', 'ai', 'aj', 'am', 'at')
NO_PLACE = ('c', 'o', 'ab', 'ah', 'ai', 'am', 'at')
PP_BEFORE = 'd6b6dc82'   # ### [G1]'s commit in the papers (step 9), the last of the worklist's PP_CHAIN
AP, SRZ = 'day1/A_Place_to_Stand.md', 'phase1.5/simplicity/SIMPLICITY_OF_RIEMANN_ZEROS.md'
PATHS, TUS = 'phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE.md', 'phase1.5/proofs/THE_UNCONDITIONAL_SURROUND.md'
IDP = 'phase2/method/IDENTITY_PROTOCOL.md'

# ### THE ROWS of b773_errata's form: (text, where, path, line, anchor, kind); where pp or k; kind s, a phrase of the line as the seat read
# ### it through the masks (13:16:25Z-13:19:23Z) before this tool was written
ROWS = [
    ('M1', 'pp', CANON, 319, '## XXII. The deposit rubric (added 2026-11-06', 's'),
    ('M1', 'pp', CANON, 331, '(6) An outside-reader paper with a “what this does not say” section', 's'),
    ('N1', 'pp', CANON, 384, '## XXIV. What a keystone carries', 's'),
    ('N1', 'pp', CANON, 395, "## XXV. A statement's position", 's'),
    ('V1', 'pp', REG, 83, '| d1-1 | A Place to Stand (monograph) |', 's'),
    ('V1', 'pp', REG, 83, 'Zenodo v1.1.2 (ms v5.10.2)', 's'),
    ('V1', 'pp', REG, 423, 'CURRENT IMMUTABLE ZENODO STATE** — manuscript **v5.10.2**', 's'),
    ('d', 'pp', AP, 1796, '## 27.3 The Realization-Totality Premise', 's'),
    ('e', 'k', ('SIDE-explicit-formula', 'v0.46', 'SIDEExplicitFormula/Seam.lean'), 101, 'theorem h2_sign_iff_rh', 's'),
    ('f', 'pp', AP, 1707, '## 26.1 The Axiom Journey', 's'),
    ('f', 'pp', IDP, 277, '### 3.4 The Axiom Journey', 's'),
    ('g', 'pp', SRZ, 26, '**The reduction:**', 's'),
    ('g', 'pp', SRZ, 146, 'all zeros are simple', 's'),
    ('g', 'pp', SRZ, 280, 'no mechanism whatsoever produces double zeros', 's'),
    ('w', 'pp', PATHS, 468, 'uniform transversality', 's'),
    ('w', 'pp', TUS, 157, 'The two faces are the same wall', 's'),
    ('w', 'pp', 'ERRATA.md', 1191, '## E-2026-11-25-3 --', 's'),
    ('aj', 'pp', AP, 1531, '# Chapter 25: The Lean Kernel', 's'),
    ('aj', 'pp', AP, 1796, '## 27.3', 's'),
    ('ag', 'k', ('SIDE-kernel', 'v1.8', 'Bridge/ConservationBridge.lean'), None, 'ConservationHypothesis', 'g'),
]
# ### a file at a kernel's ref: (text, kernel, ref, path, kind) -- f present, a absent (not yet there, as the entry says)
FILES = [
    ('i', 'SIDE-kernel', 'origin/phase-1.5', 'README.md', 'f'),
    ('i', 'SIDE-explicit-formula', 'push-b763-keiper', 'SIDEExplicitFormula/KeiperPolygamma.lean', 'f'),
    ('i', 'SIDE-explicit-formula', 'main', 'SIDEExplicitFormula/KeiperPolygamma.lean', 'a'),
    ('i', 'SIDE-kernel', 'derivative-engine', 'Kernel/DerivativeEngine.lean', 'f'),
    ('i', 'SIDE-kernel', 'main', 'Kernel/DerivativeEngine.lean', 'a'),
    ('i', 'SIDE-kernel', 'v1.8', 'Kernel/DerivativeEngine.lean', 'a'),
]
# ### a ref at its commit: (text, kernel, ref, the commit the entry names)
REFS = [('z', 'SIDE-explicit-formula', 'push-b770-proof', 'cc2f3ba8')]
# ### an order by its count in OPEN_TRAILS at HEAD: (text, name, kind) -- o present, n absent (a later ruling enters it)
ORDERS = [('j', 'W-ORD-ROUTE-DE-EQUIV', 'o'), ('j', 'W-ORD-MIDDLE-CUT-PAPER-ROWS', 'n'), ('z', 'W-ORD-SOURCE-BUILD', 'o')]
# ### THE ORDER [A6]'S WORDS ENTER BY THE ROSTER'S RULE: tools/standing/orders.py reads an order's entry as its first mention outside a
# ### quotation, a hand section or a roll line (its RULE, :46-:56); entry (j) names W-ORD-MIDDLE-CUT-PAPER-ROWS, "an order that act's own
# ### ruling enters", and no line of OPEN_TRAILS names it at HEAD, so [A6], entered as the entries bank holds it ((R383) ferry :55), enters
# ### it OPEN at its line. No word of [A6] is changed; the move is printed in the read bank and beside the count of orders after the groups.
FIRST_MENTION = ('W-ORD-MIDDLE-CUT-PAPER-ROWS',)
# ### a relay line: (text, path, line, anchor)
RELAY_ROWS = [('z', 'data/b770_report.txt', 7, 'run 45933086394 at cc2f3ba8'), ('z', 'data/b770_report.txt', 7, 'the 13 theorems at cc2f3ba8')]


def g(repo, *a):
    r = subprocess.run(['git', '-C', repo, *a], capture_output=True)
    return r.stdout.decode('utf-8', 'replace').strip(), r.returncode


def bank_lines(path, sha16):
    with open(path, 'rb') as f:
        b = f.read()
    if E.sha(b)[:16] != sha16 or b'\r' in b:
        E.die('%s IS NOT ITS STEP-ZERO BYTES (sha256 %s)' % (os.path.basename(path), E.sha(b)[:16]))
    return b.decode('utf-8').split(NL)


def a6():
    F = bank_lines(FERRY, FERRY_SHA)
    i = [k for k, l in enumerate(F) if l.startswith('---- [A6] ')]
    j = [k for k, l in enumerate(F) if l == '---- end [A6]']
    if len(i) != 1 or len(j) != 1 or j[0] != i[0] + 2:
        E.die('THE FERRY`S [A6] IS NOT ONE LINE BETWEEN ITS TWO MARKERS')
    words = F[i[0] + 1]
    named = tuple(re.findall(r'\(([a-z]{1,2})\)', words.split('Here stand entries', 1)[1]))
    L = bank_lines(ENTRIES, ENTRIES_SHA)
    a, b = L.index('ENTRIES BEGIN'), L.index('ENTRIES END')
    ent = {}
    for l in L[a + 1:b]:
        m = re.match(r'^\(([a-z]{1,2})\) ', l)
        if m:
            if m.group(1) in ent:
                E.die('THE ENTRY (%s) STANDS TWICE' % m.group(1))
            ent[m.group(1)] = l
    return words, named, ent, F[i[0] + 1 - 1]


def kfile(kernel, ref, path):
    out, rc = g('D:/' + kernel, 'cat-file', '-e', '%s:%s' % (ref, path))
    sha_, rc2 = g('D:/' + kernel, 'rev-parse', '--short=8', ref + '^{commit}')
    return rc == 0, (sha_ if rc2 == 0 else None)


def g2(mode):
    from standing import orders as O
    X = E.texts()
    words, named, ent, marker = a6()
    pp_head = g(PP, 'rev-parse', 'HEAD')[0]
    origin = g(PP, 'rev-parse', 'origin/main')[0]
    chain = list(K.PP_CHAIN)
    base_o, base_c, base_r = E.at_head(OT), E.at_head(CANON), E.at_head(REG)
    src = E.source()
    rows = []
    for t, where, path, ln, anchor, kind in ROWS:
        if kind == 'g':
            L = src(where, path)
            hits = [i + 1 for i, l in enumerate(L or []) if anchor in l]
            v = ('AGREES', 'the name at %d lines (%s)' % (len(hits), ', '.join(':%d' % h for h in hits[:6]))) if hits else \
                (('NOT FOUND', 'the file absent at its revision') if L is None else ('NOT AS NAMED', 'the name in no line'))
            rows.append(dict(text=t, where=where, path='%s@%s:%s' % path, line=None, anchor=anchor, kind=kind, verdict=v[0], how=v[1],
                             line_text=None))
            continue
        v, how, line = E.read_row(src, where, path, ln, anchor, kind)
        rows.append(dict(text=t, where=where, path='%s@%s:%s' % path if where == 'k' else path, line=ln, anchor=anchor, kind=kind,
                         verdict=v, how=how, line_text=line))
    files = []
    for t, kern, ref, path, kind in FILES:
        there, at = kfile(kern, ref, path)
        ok = at is not None and (there if kind == 'f' else not there)
        files.append(dict(text=t, kernel=kern, ref=ref, at=at, path=path, kind=kind, there=there,
                          verdict='AGREES' if ok else ('NOT FOUND' if at is None else 'NOT AS NAMED')))
    refs = []
    for t, kern, ref, want in REFS:
        _t, at = kfile(kern, ref, '.')
        refs.append(dict(text=t, kernel=kern, ref=ref, want=want, at=at,
                         verdict='AGREES' if at == want else ('NOT FOUND' if at is None else 'NOT AS NAMED')))
    OL = base_o.split(NL)
    orders = []
    for t, name, kind in ORDERS:
        n = sum(1 for l in OL if name in l)
        orders.append(dict(text=t, name=name, kind=kind, lines=n, verdict='AGREES' if (n > 0) == (kind == 'o') else 'NOT AS NAMED'))
    rrows = []
    for t, path, ln, anchor in RELAY_ROWS:
        p = os.path.join(RELAY, *path.split('/'))
        L = open(p, encoding='utf-8').read().split(NL) if os.path.isfile(p) else None
        v = 'NOT FOUND' if L is None or ln > len(L) else ('AGREES' if anchor in L[ln - 1] else 'NOT AS NAMED')
        rrows.append(dict(text=t, path=path, line=ln, anchor=anchor, verdict=v))
    # ### the composition
    A6 = words + ' ' + ' '.join(ent[l] for l in named) if all(l in ent for l in named) else None
    M1, N1, V1 = X['M1'][2], X['N1'][2], X['V1'][2]
    new_o = base_o + NL + A6 + NL if A6 else None
    new_c = base_c + NL + M1 + NL + NL + N1 + NL
    new_r = base_r + NL + V1 + NL
    app = NL.join(x for x in (A6, M1, N1, V1) if x)
    # ### the planted controls
    p_row = E.read_row(src, 'pp', CANON, 331, '(6) An inside-reader paper', 's')
    p_file = kfile('SIDE-explicit-formula', 'main', 'SIDEExplicitFormula/KeiperPolygamma.lean')[0]
    p_ord = sum(1 for l in OL if 'W-ORD-NO-SUCH-ORDER-PLANTED' in l)
    p_a6 = (words + ' ' + ' '.join(ent[l] for l in named if l != 'w')) if A6 else ''
    ob = dict(O.read(base_o.split(NL)))
    oa = dict(O.read(new_o.split(NL))) if new_o else {}
    moved = sorted(n for n in set(ob) | set(oa) if (ob.get(n) or {}).get('status') != (oa.get(n) or {}).get('status'))
    I = E.ids()
    idn = E.idcount(app, I)
    scr, wr = E.screened(app)
    ticks = [k + 1 for k, l in enumerate(app.split(NL)) if l.count('`') % 2]
    once = dict((k, (v is not None) and (base_o + base_c + base_r).count(v) == 0 and ((new_o or '') + new_c + new_r).count(v) == 1)
                for k, v in (('A6', A6), ('M1', M1), ('N1', N1), ('V1', V1)))
    ctl = [('the ferry, the entries and the texts at their step-zero bytes (sha256 %s, %s, %s); [A6] one line between its markers'
            % (FERRY_SHA, ENTRIES_SHA, E.TEXTS_SHA), True),
           ('[A6]`s words name %d entries, the ruling`s seventeen in its order (%s), each standing once in the entries bank of %d'
            % (len(named), ' '.join('(%s)' % l for l in named), len(ent)), named == A6_LETTERS and len(ent) == 50),
           ('the papers` HEAD %s, [G1]`s commit %s the last of the worklist`s PP_CHAIN (%s), origin/main %s (N3: [G1] committed before [G2])' % (
               pp_head[:8], PP_BEFORE, chain[-1][1] if chain else 'none', origin[:8]),
            pp_head.startswith(PP_BEFORE) and chain and chain[-1][1] == PP_BEFORE),
           ('PLANTED: the canon`s :331 read for a criterion it does not hold reads NOT AS NAMED (%s)' % p_row[0], p_row[0] == 'NOT AS NAMED'),
           ('PLANTED: KeiperPolygamma.lean read as present on SIDE-explicit-formula`s main reads absent (%s)' % ('PRESENT' if p_file else 'ABSENT'),
            not p_file),
           ('PLANTED: an order no line names counts 0 in OPEN_TRAILS (%d)' % p_ord, p_ord == 0),
           ('PLANTED: [A6] with entry (w) left out reads unequal to the composed line (%s)' % ('EQUAL' if p_a6 == A6 else 'UNEQUAL'),
            bool(A6) and p_a6 != A6),
           ('[A6] composed: its words and the seventeen entries joined by single spaces, one line, %d characters' % len(A6 or ''),
            bool(A6) and NL not in A6),
           ('each text entered one time, absent at HEAD: %s' % ' '.join('%s %s' % (k, v) for k, v in once.items()), all(once.values())),
           ('no field left in the appended text (%s)' % (sorted(set(E.FIELD.findall(app))) or 'none'), not E.FIELD.findall(app)),
           ('each appended line`s backticks paired (lines odd: %s)' % (ticks or 'none'), not ticks),
           ('OPEN_TRAILS`, the canon`s and REGISTRY`s bytes at HEAD each a prefix of the new bytes (no line moves)',
            bool(new_o) and new_o.startswith(base_o) and new_c.startswith(base_c) and new_r.startswith(base_r)),
           ('the orders by tools/standing/orders.py`s rule: at HEAD %d, OPEN %d ; after the write %d, OPEN %d ; moved %s ; the move the '
            'rule makes of [A6]`s own words, and no other: %s entered OPEN by its first mention, in entry (j), which says a later act`s ruling '
            'enters it (the dry run of 13:22:26Z held on it)' % (
               len(ob), sum(1 for o in ob.values() if o['status'] == 'OPEN'), len(oa), sum(1 for o in oa.values() if o['status'] == 'OPEN'),
               moved or 'none', ', '.join(FIRST_MENTION)),
            moved == list(FIRST_MENTION) and set(oa) == set(ob) | set(FIRST_MENTION)
            and all((oa.get(n) or {}).get('status') == 'OPEN' for n in FIRST_MENTION)),
           ('the author`s identifiers, the account and a host`s address in the appended text: %d (%d read, never printed)' % (idn, len(I)),
            idn == 0 and len(I) >= 4),
           ('the card`s screens over the appended text: %d ; the [Q] word %s' % (scr, wr), scr == 0 and wr == 'READ')]
    allrows = rows + files + refs + orders + rrows
    bad = [r for r in allrows if r['verdict'] != 'AGREES']
    ok = all(o for _w, o in ctl) and not bad
    P = ['', '## [G2] THE LEDGER LINES, READ %s by tools/b773_ledgers.py g2; the papers` repository at HEAD %s; [A6] from data/b773_ferry.txt '
         'and data/b773_entries.txt, [M1], [N1] and [V1] from data/b773_texts.txt' % (E.utc(), pp_head[:8]),
         '### the rows in [G1]`s form (kind s: a phrase of the line as the seat read it through the masks, 13:16:25Z-13:19:23Z; kind g: a name '
         'searched in a kernel`s file); a kernel`s file read at its ref by its presence (f) or its absence (a), a ref at its commit, an order '
         'by its count in OPEN_TRAILS (o present, n absent), a relay line at its anchor', '', '## THE CONTROLS']
    P += ['  %-160s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    P += ['', '## THE ROWS: text | file | line | kind | the anchor | verdict, how']
    for r in rows:
        P.append('  [%s] | %s | %s | %s | "%s" | %s, %s' % (r['text'], r['path'], E.fmt_line(r['line']) if r['line'] else '-', r['kind'],
                                                         r['anchor'], r['verdict'], r['how']))
        if r['line_text'] is not None:
            n, _w = E.screened(r['line_text'])
            P.append('     THE LINE AS IT STANDS: %s' % ('<withheld: the screens flag it>' if n else r['line_text'][:400]))
    for f in files:
        P.append('  (%s) | %s at %s (%s) | %s | %s | %s' % (f['text'], f['kernel'], f['ref'], f['at'], f['path'],
                                                     'present' if f['kind'] == 'f' else 'absent, not yet there', f['verdict']))
    for r in refs:
        P.append('  (%s) | %s %s at %s, named %s | %s' % (r['text'], r['kernel'], r['ref'], r['at'], r['want'], r['verdict']))
    for o in orders:
        P.append('  (%s) | OPEN_TRAILS %s | %d lines | %s | %s' % (o['text'], o['name'], o['lines'],
                                                           'present' if o['kind'] == 'o' else 'absent, an order a later ruling enters', o['verdict']))
    for r in rrows:
        P.append('  (%s) | relay %s | :%d | "%s" | %s' % (r['text'], r['path'], r['line'], r['anchor'], r['verdict']))
    P += ['', '## THE ENTRIES OF [A6] WITH NOTHING TO READ: %s, each naming no file, line, order or ref; entered as the entries bank holds them'
          % ', '.join('(%s)' % l for l in NO_PLACE),
          '## THE PLACES: [A6] at OPEN_TRAILS` end (its last line :%d); [M1] and [N1] at the canon`s end (:%d), each one paragraph, entered as '
          'written: the canon`s sections since b743 carry an HTML marker and an italic line of provenance, and [M1] and [N1] carry their '
          'provenance in their own words; [V1] at REGISTRY`s end (:%d), entered as written, naming the row d1-1 (:83) by its title and not by '
          'its line' % (len(base_o.split(NL)) - 1, len(base_c.split(NL)) - 1, len(base_r.split(NL)) - 1),
          '## THE ROSTER: [A6]`s line enters %s OPEN by tools/standing/orders.py`s rule (an order`s entry its first mention), where entry (j) '
          'says a later act`s ruling enters it; no word of [A6] changed; one order more than the entries order, printed again beside the '
          'count of orders after the groups' % ', '.join(FIRST_MENTION)]
    nag = sum(1 for r in allrows if r['verdict'] == 'AGREES')
    P += ['', '### ### **[G2] THE NAMED LINES: READ %d ; AGREE %d ; NOT AS NAMED %d ; NOT FOUND %d ; TEXTS ENTERED 4 ([A6], [M1], [N1], [V1]) '
          'OF 4, LEFT OUT 0, NOT FOUND 0 ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
              len(allrows), nag, sum(1 for r in allrows if r['verdict'] == 'NOT AS NAMED'), sum(1 for r in allrows if r['verdict'] == 'NOT FOUND'),
              sum(1 for _w, o in ctl if o), len(ctl), ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD')]
    print(NL.join(P))
    print('')
    print('## THE APPENDED TEXT (OPEN_TRAILS, the canon, REGISTRY)')
    for x in (A6, M1, N1, V1):
        print('    ' + (x or '<none>'))
    if mode == 'dry':
        return 0 if ok else 1
    if not ok:
        E.die('A CONTROL NOT AS WANTED OR A ROW NOT AGREEING')
    for p in (LBANK, LJSON):
        if os.path.exists(p):
            E.die('%s STANDS ALREADY' % os.path.basename(p))
    fb = open(FBANK, encoding='utf-8').read()
    fj = json.load(open(FJSON, encoding='utf-8'))
    if '## [G2] ' in fb or 'G2' in fj.get('groups', {}):
        E.die('THE READ BANK HOLDS A [G2] SECTION ALREADY')
    sect = NL.join(P) + NL
    if E.idcount(sect, I) or E.screened(sect)[0]:
        E.die('AN IDENTIFIER, THE ACCOUNT OR A SCREENED LINE IN THE BANK`S SECTION')
    for rel, new in ((OT, new_o), (CANON, new_c), (REG, new_r)):
        E.put(os.path.join(PP, *rel.split('/')), new)
    for rel, new in ((OT, new_o), (CANON, new_c), (REG, new_r)):
        with open(os.path.join(PP, *rel.split('/')), 'rb') as f:
            if f.read().decode('utf-8') != new:
                E.die('%s: THE WRITTEN FILE IS NOT THE COMPOSED BYTES (THE PAPERS` FILES WRITTEN; READ THEM)' % rel)
    led = []
    for key, rel, base, new, t in (('A6', OT, base_o, new_o, A6), ('M1', CANON, base_c, new_c, M1), ('N1', CANON, base_c, new_c, N1),
                                   ('V1', REG, base_r, new_r, V1)):
        L = new.split(NL)
        first = L.index(t.split(NL)[0], len(base.split(NL)) - 1) + 1
        led.append(dict(key=key, file=rel, first=first, last=first + len(t.split(NL)) - 1, sha256=E.sha(t)))
    E.put(FBANK, fb.rstrip(NL) + NL + sect)
    fj.setdefault('groups', {})['G2'] = dict(at=E.utc(), pp_head=pp_head, rows=rows, files=files, refs=refs, orders=orders, relay=rrows,
                                             controls=[[w, o] for w, o in ctl])
    E.put(FJSON, json.dumps(fj, ensure_ascii=False, indent=1) + NL)
    LP = ['%s -- (R383)(5) [G2]: THE LEDGER LINES, EACH BY ITS LINES AND sha256 (%s; the papers` HEAD %s before the write)' % (
        ACT, E.utc(), pp_head[:8]), '', '## key | file | lines | sha256']
    LP += ['  [%s] | %s | :%d to :%d | %s' % (r['key'], r['file'], r['first'], r['last'], r['sha256'][:16]) for r in led]
    LP += ['', '### ### **[G2]: OPEN_TRAILS %d TO %d LINES ; THE CANON %d TO %d ; REGISTRY %d TO %d ; TEXTS ENTERED 4, LEFT OUT 0, NOT FOUND 0 ; '
           'sha256 %s, %s, %s.**' % (len(base_o.split(NL)) - 1, len(new_o.split(NL)) - 1, len(base_c.split(NL)) - 1, len(new_c.split(NL)) - 1,
                                     len(base_r.split(NL)) - 1, len(new_r.split(NL)) - 1, E.sha(new_o)[:16], E.sha(new_c)[:16], E.sha(new_r)[:16])]
    E.put(LBANK, NL.join(LP) + NL)
    E.put(LJSON, json.dumps(dict(act=ACT, group='G2', at=E.utc(), pp_head=pp_head, rows=led, trail_sha256=E.sha(new_o),
                                 canon_sha256=E.sha(new_c), registry_sha256=E.sha(new_r)), ensure_ascii=False, indent=1) + NL)
    print(NL.join(LP))
    print('written OPEN_TRAILS.md, THE_METHOD_CANON.md and REGISTRY.md in the papers` repository; the [G2] section of '
          'data/b773_fact_items_read.txt and .json; data/b773_ledgers_g2.txt and .json')
    return 0


def main(argv):
    if len(argv) == 2 and argv[0] == 'g2' and argv[1] in ('dry', 'write'):
        return g2(argv[1])
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
