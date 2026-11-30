# -*- coding: utf-8 -*-
"""tools/b773_standing.py -- b773, (R383)(5) [G6]: THREE BANKS -- the lines of entry (af), listed; the other seat's tasks priced, entry (u);
the rows of entry (ae) -- and the dated line the author's word of 2026-11-30 orders for the committed line written from entry (g).

Written by the Write tool and committed before its run (N2); its reads from tools/b773_errata.py (relay 6dfc99ed) and tools/b773_orders.py
(relay d94b3dcd), imported and not copied.

  g6 dry|write   (af) data/b773_standing_sentences.txt: each line of a current edition (the file its REGISTRY row names), outside One Page,
                 that holds one of "Riemann Hypothesis", "RH", "h2_sign" or "Weil positivity" together with one of "proved", "proof",
                 "theorem", "open", "conditional", "equivalent", "premise", "holds" or "true", listed by paper and line and not classed;
                 each line by its number, the terms it holds and its sha256, no text of a line. THE FILE A ROW NAMES: each file its File
                 cell names, save that where the record's appended amendments to that row (the row update of b618, REGISTRY :982-:1000,
                 and the dated notes to a row) name an edition of higher version standing at HEAD, that edition is read in place of the
                 cell's first file. THE READING: literal (each term as a substring; "RH" and "h2_sign" as written, the others in any case),
                 and beside it the word reading (each term at a word's start, "RH" bounded on both sides), each line tagged. No second
                 OPEN_TRAILS line: (af)'s was written at [G3] (:19781).
                 (u) data/b773_alpoge_tasks_price.txt: [a] to [d] priced from the record's band engine and its banked timings (the band
                 unit files of b709, b711, b713, b717 and b755, every row's seconds summed, the rows derived from another not counted),
                 each a range, the seat's reading; a price that cannot be read from the banks printed NOT PRICED with the reason; [j] of
                 entry (x) located in a bank or priced; nothing of [e] to [i]; no zero printed and no member of the cluster's bundle named.
                 One dated line at OPEN_TRAILS' end names the bank and says that none is built.
                 (ae) data/b773_mechanism_rows.txt: the rows the record holds at an instance, each by its bank or its compiled statement,
                 b763's row among them, a row that rests on the literature entered as owed until its source comes by the author's own
                 fetch. No OPEN_TRAILS line: (ae)'s fact item was written at [G4] (:19837).
                 (g) one dated line at OPEN_TRAILS' end naming :19743 ([A6]) and giving entry (g)'s revised words; :19743 not rewritten.
                 THE WRITE: the three banks; OPEN_TRAILS.md, two lines at its end, no line above them changed; the [G6] section of
                 data/b773_fact_items_read.txt and its json; data/b773_banks_g6.txt and .json.

No PLACE-papers line is printed but the lines this tool appends and the rows read, through the screens; the identifiers and the account are
counted, never printed; no git write; nothing fetched; nothing built; no zero of any list printed.
"""
import glob
import json
import math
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
PRESEAL, PRESEAL_SHA = os.path.join(D, 'b773_author_words_preseal.txt'), '05daab5995090ab6'
OT, REG = 'OPEN_TRAILS.md', 'REGISTRY.md'
SBANK = os.path.join(D, 'b773_standing_sentences.txt')
PBANK = os.path.join(D, 'b773_alpoge_tasks_price.txt')
MBANK = os.path.join(D, 'b773_mechanism_rows.txt')
FBANK, FJSON = os.path.join(D, 'b773_fact_items_read.txt'), os.path.join(D, 'b773_fact_items_read.json')
GBANK, GJSON = os.path.join(D, 'b773_banks_g6.txt'), os.path.join(D, 'b773_banks_g6.json')
PP_BEFORE = 'b6881f98'   # ### [G5]'s commit in the papers (step 23), the last of the worklist's PP_CHAIN
LEFT = 'W-ORD-ANNEX-D-SINGLE-ZERO'   # ### the order [G3] left out NOT AS NAMED: named in no appended line
A6_LINE = 19743
OLD_G = 'stated as a conditional not proved until its Lean compiles. REVISED 2026-11-29 in that one word.'
NEW_G = 'stated with the statement it rests on. REVISED 2026-11-29, and on 2026-11-30 in its closing words, by the author.'
WSC = 'day1/Which_Structure_Confines_v2_5_0.md'
MANIFEST = 'clusters/lean-archive-november-2026/MANIFEST.txt'
SOF = 'day1/Silence_of_Foundations.md'
SOFC = 'day1/Silence_of_Foundations_CORRESPONDENCE.md'
SP4 = ('SIDE-explicit-formula', 'v0.46', 'SIDEExplicitFormula/Schema/ZQ/OffZero/SP4.lean')
TEXT_EXT = ('.md', '.py', '.lean', '.txt', '.json', '.tex')

# ================================================================================ (af)
IDRE = re.compile(r'^(d1|1\.5[a-z]|p2)-[A-Za-z0-9]+$')
BT = re.compile(r'`([^`]+)`')
ONE_PAGE = ('d1-8',)
A_LIT = [('Riemann Hypothesis', re.compile(r'Riemann Hypothesis', re.I)), ('RH', re.compile(r'RH')),
         ('h2_sign', re.compile(r'h2_sign')), ('Weil positivity', re.compile(r'Weil positivity', re.I))]
A_WORD = [('Riemann Hypothesis', re.compile(r'(?<![A-Za-z0-9])Riemann Hypothesis', re.I)),
          ('RH', re.compile(r'(?<![A-Za-z0-9])RH(?![A-Za-z0-9])')),
          ('h2_sign', re.compile(r'(?<![A-Za-z0-9_])h2_sign')), ('Weil positivity', re.compile(r'(?<![A-Za-z0-9])Weil positivity', re.I))]
B_WORDS = ('proved', 'proof', 'theorem', 'open', 'conditional', 'equivalent', 'premise', 'holds', 'true')
B_LIT = [(w, re.compile(re.escape(w), re.I)) for w in B_WORDS]
B_WORD = [(w, re.compile(r'(?<![A-Za-z0-9])' + re.escape(w), re.I)) for w in B_WORDS]
# ### two stricter readings, yields only: the nine words in lower case as written (V3); every term as written, at a word's start (V4)
B_CS = [(w, re.compile(r'(?<![A-Za-z0-9])' + re.escape(w))) for w in B_WORDS]
A_CS = [('Riemann Hypothesis', re.compile(r'(?<![A-Za-z0-9])Riemann Hypothesis')), ('RH', re.compile(r'(?<![A-Za-z0-9])RH(?![A-Za-z0-9])')),
        ('h2_sign', re.compile(r'(?<![A-Za-z0-9_])h2_sign')), ('Weil positivity', re.compile(r'(?<![A-Za-z0-9])Weil positivity'))]
NAV_BOUND = (988, 111)   # ### the navigator's count of 2026-11-28 by a like pattern, an upper bound and no banked figure (entry (af))


def vt(s):
    m = re.match(r'\s*v(\d+(?:\.\d+)*)', s or '')
    return tuple(int(x) for x in m.group(1).split('.')) if m else None


def cells(l):
    return [x.strip() for x in l.strip().strip('|').split('|')]


def terms(line, A, B):
    return [n for n, rx in A if rx.search(line)], [n for n, rx in B if rx.search(line)]


def af_read(src, files_at_head):
    L = src('pp', REG)
    rows, order = {}, []
    for i, l in enumerate(L):
        if not l.startswith('| '):
            continue
        c = cells(l)
        if len(c) < 3 or not IDRE.match(c[0]) or c[0] in rows:
            continue
        f = [x for x in BT.findall(c[2]) if '/' in x or x.endswith(TEXT_EXT)]
        if not f:
            continue
        rows[c[0]] = dict(id=c[0], line=i + 1, cells=f, cell=f[0], version=c[3] if len(c) > 3 else '',
                          status=re.sub(r'[*`]', '', c[5] if len(c) > 5 else '').strip())
        order.append(c[0])
    # ### the amendments: the row update (ID | `REGISTRY.md:<n>` | as it stands | v.. (`edition`; ...) | ...) and the dated notes to a row
    amend = []
    for i, l in enumerate(L):
        if l.startswith('| '):
            c = cells(l)
            if len(c) > 3 and IDRE.match(c[0]) and re.match(r'`REGISTRY\.md:\d+`$', c[1]):
                ed = BT.findall(c[3])
                if ed:
                    amend.append(dict(id=c[0], line=i + 1, edition=ed[0], version=c[3], how='the row update'))
        elif l.startswith('*Dated note'):
            m = re.search(r'to the rows? ([A-Za-z0-9.\-]+) \(:\d+\)', l)
            s = re.search(r'\bat (v[\d.]+) \(`([^`]+)`\)', l)
            if m and s:
                amend.append(dict(id=m.group(1), line=i + 1, edition=s.group(2), version=s.group(1), how='a dated note to the row'))
    taken = {}
    for rid in order:
        r = rows[rid]
        take, why = r['cell'], None
        best = vt(r['version'])
        for a in amend:
            if a['id'] != rid or a['edition'] == r['cell']:
                continue
            va = vt(a['version'])
            if a['edition'] in files_at_head and va and (best is None or va > best):
                take, best = a['edition'], va
                why = '%s at REGISTRY :%d, %s above the Version cell %s, the File cell`s %s beside' % (
                    a['how'], a['line'], a['version'].split(' ')[0], r['version'][:12], r['cell'])
        taken[rid] = [(take, why)] + [(x, None) for x in r['cells'][1:]]
    return rows, order, amend, taken


def af_scan(src, rows, order, taken, files_at_head):
    byfile, notfound, excluded, other = {}, [], [], []
    for rid in order:
        for f, why in taken[rid]:
            if rid in ONE_PAGE:
                excluded.append((rid, f))
            elif f.endswith('/') or not f.endswith(TEXT_EXT):
                other.append((rid, f))
            elif f not in files_at_head:
                notfound.append((rid, f))
            else:
                byfile.setdefault(f, dict(rows=[], why=[]))
                byfile[f]['rows'].append(rid)
                if why:
                    byfile[f]['why'].append(why)
    out = []
    for f in sorted(byfile):
        L = src('pp', f) or []
        hits = []
        for i, l in enumerate(L):
            a, b = terms(l, A_LIT, B_LIT)
            if a and b:
                aw, bw = terms(l, A_WORD, B_WORD)
                _a3, b3 = terms(l, A_WORD, B_CS)
                a4, _b4 = terms(l, A_CS, B_CS)
                hits.append(dict(line=i + 1, a=a, b=b, word=bool(aw and bw), v3=bool(aw and b3), v4=bool(a4 and b3), sha=E.sha(l)[:12]))
        out.append(dict(file=f, rows=byfile[f]['rows'], why=byfile[f]['why'], n=len(L), sha=E.sha(NL.join(L))[:16], hits=hits))
    return out, notfound, excluded, other


# ================================================================================ (u)
RUNS = [('b713', 15, 'list', 'x^2 + xy + 4y^2'), ('b717', 39, 'list', 'x^2 + xy + 10y^2'),
        ('b755', 59, 'list', 'x^2 + xy + 15y^2'), ('b709', 23, 'pairs', 'x^2 + xy + 6y^2'), ('b711', 23, 'list', 'x^2 + xy + 6y^2')]
TO200 = ('b713', 'b717', 'b755')
SCRATCH_TOTALS = {'b713': 8169, 'b717': 5754, 'b755': 2937, 'b709': 44641, 'b711': 23434}   # ### the seat's scratch read, 15:35Z
PAIR = re.compile(r'^\s*pair\s+\d+\s*:\s*rho\s*=\s*([0-9.]+)\s*\+\s*([0-9.]+)\s*i')


def units(act, kind):
    out = []
    for p in sorted(glob.glob(os.path.join(D, '%s_%s_units_band_*.jsonl' % (act, kind)))):
        tag = os.path.basename(p)[len('%s_%s_units_band_' % (act, kind)):-len('.jsonl')]
        rows = [json.loads(x) for x in open(p, encoding='utf-8') if x.strip()]
        s = sum(r['seconds'] for r in rows if isinstance(r.get('seconds'), (int, float)) and 'derived_from' not in r)
        lo, hi = (None, None) if tag == 'base' else (float(tag.split('_')[0]), float(tag.split('_')[1]))
        out.append(dict(file=os.path.basename(p), lo=lo, hi=hi, rows=len(rows), seconds=s))
    return out


def N(t, d):
    return 0.0 if t <= 0 else (t / math.pi) * math.log(t * math.sqrt(d) / (2 * math.pi * math.e)) + 1.0


def Z(d, a, b):
    return N(b, d) - N(a, d)


def u_price():
    U = {a: units(a, k) for a, _d, k, _f in RUNS}
    tot = {a: sum(x['seconds'] for x in U[a]) for a in U}
    dd = {a: d for a, d, _k, _f in RUNS}
    P = {}
    # ### [a]: -31 to 460. [0, 200] from the three lists to 200, scaled by the main term's zeros; [200, 445] from the -23 bands; [445, 460]
    # ### carried from b711's last band; the lower reading takes the latest engine's rate against b709's over [145, 200]
    s1 = {a: tot[a] * Z(31, 0, 200) / Z(dd[a], 0, 200) for a in TO200}
    sec23 = sum(x['seconds'] for x in U['b709'] if x['lo'] is not None and x['lo'] >= 200) + tot['b711']
    s2 = sec23 * Z(31, 200, 445) / Z(23, 200, 445)
    last = [x for x in U['b711'] if x['lo'] == 430.0][0]
    s3 = last['seconds'] / Z(23, 430, 445) * Z(31, 445, 460)
    new = sum(x['seconds'] for x in U['b755'] if x['lo'] is not None and x['lo'] >= 145) / Z(59, 145, 200)
    old = sum(x['seconds'] for x in U['b709'] if x['lo'] is not None and x['hi'] <= 200) / Z(23, 150, 200)
    f = new / old
    P['a'] = dict(s1=s1, s2=s2, s3=s3, sec23=sec23, f=f, new=new, old=old, last=last['seconds'],
                  lo=min(s1.values()) + (s2 + s3) * f, hi=max(s1.values()) + s2 + s3)
    # ### [d] at -35, from the three lists to 200
    e = {a: tot[a] * Z(35, 0, 200) / Z(dd[a], 0, 200) for a in TO200}
    P['d35'] = dict(each=e, lo=min(e.values()), hi=max(e.values()))
    return U, tot, P


def h(s):
    return '%.2f h' % (s / 3600.0)


# ================================================================================ (ae)
MROWS = [
    ('ROW 1, CLASS-GROUP AVERAGING (b726)', 'AT AN INSTANCE',
     ['the family, the ingredients, the mechanism and the onsets as relay data/b726_mechanisms.txt :7-:12 give them',
      'the instance by its bank: the 69 certified off-line zeros of Z_Q0, Q0 = x^2 + xy + 6y^2 at discriminant -23, to height 445 '
      '(data/b725_registration_2026-10-30.txt :159, as data/b726_mechanisms.txt :11 cites it; the list complete to 445, '
      'data/b711_list.txt :19)',
      'the instance by its compiled statement: zq_offline_zero (SIDE-explicit-formula v0.46, SIDEExplicitFormula/Schema/ZQ/OffZero/SP4.lean '
      ':32)',
      'the record`s further certified lists of Epstein zeta functions in the same band form, each by its bank: x^2 + xy + 4y^2 at -15, 37 '
      'off-line pairs to 199.33082 (data/b713_list.txt :74); x^2 + xy + 10y^2 at -39, 31 pairs to 200 (data/b717_list.txt :69); '
      'x^2 + xy + 15y^2 at -59, 22 pairs to 200 (data/b755_list_59.txt :59)']),
    ('ROW 1b, THE FUNCTION OF DAVENPORT AND HEILBRONN, AS ENTRY (q) NAMES ITS ROW (cited at data/b726_mechanisms.txt :8, :11 as the same '
     'mechanism)', 'AT AN INSTANCE',
     ['the instance by its bank: the reading of Spira (1994), p. 747, four zeros off the line with ordinate between 0 and 200 '
      '(data/b773_spira_reading.txt :8), the source by the author`s fetch of 2026-11-27 (BIBLIOGRAPHY.md :269, `Spira1994`), as entry (q) '
      'places it (OPEN_TRAILS :19797)',
      'beside it, as data/b726_mechanisms.txt :11 cites it: the kernel`s witness, SIDE-kernel v1.8 dh_witness (data/b710_r5_controls.txt '
      ':110), within the model of two points that entry (l) leaves standing as written (Kernel/Cascade/SieveCeilingWitness.lean :87-:95)']),
    ('ROW 2, SIZE (b726, b728)', 'AT AN INSTANCE',
     ['the instance by its bank: the frame G_c(s) = zeta(s + c/2) zeta(s - c/2), each zero rho of zeta giving zeros at rho + c/2 and '
      'rho - c/2 (data/b725_dial.txt :4; data/b726_mechanisms.txt :14-:19, :33-:34)']),
    ('ROW 3, ADDITIVE STRUCTURE, BEURLING SYSTEMS (b726, b732)', 'OWED, RESTING ON THE LITERATURE',
     ['NO INSTANCE FOUND of a Beurling system carrying a functional equation with a zero off its centre line (data/b726_mechanisms.txt '
      ':25, :39; data/b732_beurling_read.txt :26); the row`s mechanism stands at the weaker instance those banks read, zeros off Re s = '
      '1/2 with no functional equation stated (data/b726_mechanisms.txt :25, :42)',
      'the row rests on the literature those banks read, its sources read in part, or not read, by a fetch seat (data/b726_mechanisms.txt '
      ':40-:41), and is entered as owed until its source comes by the author`s own fetch']),
    ('THE CANDIDATE ROW, SPIRA (1994), p. 748', 'A CANDIDATE, AT AN INSTANCE BY CONSTRUCTION',
     ['zeta times the four linear factors s - 1/2 +- 1/4 +- i: a functional equation, no zero to the right of 1, zeros off the line '
      '(data/b773_spira_reading.txt :12), a candidate row as entry (q) places it (OPEN_TRAILS :19797); the four zeros of the factors stand '
      'by construction, and ERRATA E-2026-11-30-2, its (6), forms the same function with xi in place of zeta']),
]


def b763_search():
    hits = []
    for p in sorted(glob.glob(os.path.join(D, 'b763_*.txt')) + glob.glob(os.path.join(D, 'b763_*.json'))):
        for i, l in enumerate(open(p, encoding='utf-8', errors='replace').read().replace('\r', '').split(NL)):
            if re.search(r'(?i)mechanism[ _-]table', l):
                hits.append((os.path.basename(p), i + 1))
    return hits


# ================================================================================ THE ROUTE
def g6(mode):
    from standing import orders as O
    with open(ENTRIES, 'rb') as f:
        eb = f.read()
    et = eb.decode('utf-8')
    with open(PRESEAL, 'rb') as f:
        pb = f.read()
    day = E.today()
    pp_head = E.git(PP, 'rev-parse', 'HEAD').strip()
    chain = list(K.PP_CHAIN)
    base_o = E.at_head(OT)
    src = E.source()
    FILES = set(x for x in E.git(PP, 'ls-tree', '-r', '--name-only', 'HEAD').split(NL) if x)
    rows = []

    def row(group, item, where, path, ln, anchor, kind):
        v, how, line = O3.read_one(src, item, where, path, ln, anchor, kind)
        p = ('%s@%s:%s' % path) if where == 'k' else path
        rows.append(dict(group=group, item=item, where=where, path=p, line=ln, anchor=anchor, kind=kind, verdict=v, how=how, line_text=line))
        return v
    # ### (g): the committed line and the bank's amended entry
    row('g', 'A6', 'pp', OT, A6_LINE, OLD_G, 's')
    row('g', 'A6', 'pp', OT, A6_LINE, '(g) SIMPLICITY OF RIEMANN ZEROS :26, :146, :280 are struck at its next edition', 's')
    row('g', 'entry', 'relay', 'data/b773_entries.txt', 17, NEW_G, 's')
    row('g', 'word', 'relay', 'data/b773_author_words_preseal.txt', 2, 'are replaced by "stated with the statement it rests on"', 's')
    gl = [l for l in et.split(NL) if l.startswith('(g) ')]
    gtext = gl[0] if len(gl) == 1 else ''
    # ### (af)
    row('af', 'reg', 'pp', REG, 85, '| d1-3 |', 's')
    row('af', 'reg', 'pp', REG, 90, '`day1/ONE_PAGE_PROOF.md`', 's')
    row('af', 'reg', 'pp', REG, 982, '| ID | row | Version cell as it stands | Version cell, read from the edition |', 's')
    row('af', 'reg', 'pp', REG, 990, '`phase1.5/method/ENUMERA_v1_6.md`', 's')
    row('af', 'reg', 'pp', REG, 1257, 'to the row d1-3 (:85)', 's')
    row('af', 'order', 'pp', OT, 19781, 'W-ORD-STANDING-IN-ONE-PLACE', 's')
    row('af', 'control', 'pp', SOF, 15, 'The Riemann Hypothesis is equivalent to h2_sign', 's')
    rws, order, amend, taken = af_read(src, FILES)
    scan, af_nf, af_ex, af_other = af_scan(src, rws, order, taken, FILES)
    n_lit = sum(len(s['hits']) for s in scan)
    n_word = sum(sum(1 for x in s['hits'] if x['word']) for s in scan)
    n_files_hit = sum(1 for s in scan if s['hits'])
    sof_listed = any(s['file'] == SOF and any(x['line'] == 15 for x in s['hits']) for s in scan)
    planted = [('The Riemann Hypothesis is proved here.', True, True, True, True), ('PERHAPS the gap stays open.', True, False, False, False),
               ('The Riemann Hypothesis.', False, False, False, False), ('Weil positivity holds on classK.', True, True, True, True),
               ('RH thresholds.', True, False, False, False), ('The RH is OPEN.', True, True, False, False),
               ('the riemann hypothesis is open', True, True, True, False)]
    pl_ok = []
    for t, lit, word, v3, v4 in planted:
        a, b = terms(t, A_LIT, B_LIT)
        aw, bw = terms(t, A_WORD, B_WORD)
        _a3, b3 = terms(t, A_WORD, B_CS)
        a4, _b4 = terms(t, A_CS, B_CS)
        pl_ok.append(bool(a and b) == lit and bool(aw and bw) == word and bool(aw and b3) == v3 and bool(a4 and b3) == v4)
    yv = {k: (sum(sum(1 for x in s['hits'] if x[k]) for s in scan), sum(1 for s in scan if any(x[k] for x in s['hits'])))
          for k in ('word', 'v3', 'v4')}
    bystat = {}
    for s in scan:
        k = (rws[s['rows'][0]]['status'].split(' ') or ['-'])[0].strip(';,.') or '-'
        f0, l0 = bystat.get(k, (0, 0))
        bystat[k] = (f0 + (1 if s['hits'] else 0), l0 + len(s['hits']))
    departures = [(rid, taken[rid][0][0], taken[rid][0][1]) for rid in order if taken[rid][0][0] != rws[rid]['cell']]
    # ### (u)
    row('u', 'a', 'pp', MANIFEST, 29, '2401c143261c36bb', 's')
    row('u', 'a', 'pp', MANIFEST, 29, '1105', 's')
    row('u', 'a', 'pp', MANIFEST, 3, 'Workspace grade throughout: nothing of them compiled,', 's')
    row('u', 'a', 'relay', 'data/b711_list.txt', 19, 'THE LIST COMPLETE TO 445.0', 's')
    row('u', 'a', 'relay', 'data/b716_price.txt', 14, 'derived from another not counted -- 8169 s', 's')
    row('u', 'a', 'relay', 'data/b716_price.txt', 9, 'D = 4c - 1', 's')
    row('u', 'b', 'relay', 'data/b713_list.txt', 74, 'THE LIST COMPLETE TO 199.33082', 's')
    row('u', 'b', 'relay', 'data/b713_list.txt', 72, 'THE LEAST HEIGHT OF A ZERO WITH Re rho > 1', 's')
    row('u', 'c', 'relay', 'data/b716_price.txt', 32, 'the coefficients to the cut 32532: one foreground call', 's')
    row('u', 'd', 'relay', 'data/b717_list.txt', 69, 'THE LIST COMPLETE TO 200.0, THE COUNTS CERTIFIED', 's')
    row('u', 'd', 'relay', 'data/b755_list_59.txt', 59, 'THE LIST COMPLETE TO 200.0, THE COUNTS CERTIFIED', 's')
    row('u', 'd', 'relay', 'tools/b755_list.py', 210, '(4 * c - 1)', 's')
    row('u', 'j', 'pp', SOF, 15, 'We test this pattern across nine systems', 's')
    row('u', 'j', 'pp', SOFC, 12, 'HELD -- the paper', 's')
    row('u', 'j', 'relay', 'data/b714_author_answers.txt', 18, 'the pattern tested across nine systems | HELD -- the paper', 's')
    U, tot, PR = u_price()
    pairs15 = [float(m.group(1)) for m in (PAIR.match(x) for x in open(os.path.join(D, 'b713_list.txt'), encoding='utf-8')) if m]
    re1 = sum(1 for a in pairs15 if a > 1)
    # ### (ae)
    for a, ln, anc in (('b726_mechanisms.txt', 7, '## ROW 1 -- CLASS-GROUP AVERAGING'),
                       ('b726_mechanisms.txt', 8, 'Davenport-Heilbronn cited as the same mechanism'),
                       ('b726_mechanisms.txt', 11, 'the 69 certified off-line zeros of Z_Q0 to height 445'),
                       ('b726_mechanisms.txt', 11, 'SIDE-kernel v1.8 dh_witness (data/b710_r5_controls.txt :110)'),
                       ('b726_mechanisms.txt', 14, '## ROW 2 -- SIZE'),
                       ('b726_mechanisms.txt', 18, 'each zero rho of zeta gives zeros at rho + c/2 and rho - c/2'),
                       ('b726_mechanisms.txt', 21, '## ROW 3 -- ADDITIVE STRUCTURE'),
                       ('b726_mechanisms.txt', 25, 'NO INSTANCE FOUND of a Beurling system carrying a functional equation'),
                       ('b726_mechanisms.txt', 28, 'stays OPEN for its fourth row'),
                       ('b726_mechanisms.txt', 41, 'NOT READ'),
                       ('b726_mechanisms.txt', 42, 'mechanism stands at that weaker instance'),
                       ('b725_registration_2026-10-30.txt', 159, 'certified off-line zeros to height 445'),
                       ('b725_dial.txt', 4, 'The frame G_c(s) = zeta(s + c/2) zeta(s - c/2)'),
                       ('b710_r5_controls.txt', 110, 'theorem dh_witness'),
                       ('b732_beurling_read.txt', 26, 'NO INSTANCE FOUND'),
                       ('b773_spira_reading.txt', 8, '(e) p. 747. Four zeros off the line'),
                       ('b773_spira_reading.txt', 12, '(i) p. 748. The remark that'),
                       ('b713_list.txt', 74, 'OFF-LINE PAIRS 37'), ('b717_list.txt', 69, 'OFF-LINE PAIRS 31'),
                       ('b755_list_59.txt', 59, 'OFF-LINE PAIRS 22'), ('b711_list.txt', 19, 'THE LIST COMPLETE TO 445.0')):
        row('ae', 'row', 'relay', 'data/' + a, ln, anc, 's')
    row('ae', 'row', 'k', SP4, 32, 'theorem zq_offline_zero', 's')
    row('ae', 'row', 'pp', 'BIBLIOGRAPHY.md', 269, '`Spira1994`', 's')
    row('ae', 'row', 'pp', OT, 19797, 'is a candidate row', 's')
    row('ae', 'row', 'relay', 'data/b773_entries.txt', 27, "SIDE-kernel's model of two points (Kernel/Cascade/SieveCeilingWitness.lean :87-:95) stands as written", 's')
    row('ae', 'b763', 'pp', OT, 18861, "with the row that b763's result supplies", 's')
    row('ae', 'b763', 'pp', OT, 16678, 'standing OPEN for its fourth row', 's')
    row('ae', 'b763', 'relay', 'data/b762_ferry.txt', 63, "with the row that b763's result supplies", 's')
    hits763 = b763_search()
    # ================================================================ THE TEXTS
    # ### (af)'s bank
    SL = ['%s -- (R383)(5) [G6], ENTRY (af): THE LINES OF THE CURRENT EDITIONS THAT HOLD A STANDING TERM AND A STANDING WORD, LISTED BY PAPER '
          'AND LINE AND NOT CLASSED (%s; the papers` HEAD %s)' % (ACT, E.utc(), pp_head[:8]), '',
          '### the entry`s words: "listing by paper and line each line of a current edition (the file its REGISTRY row names) that holds one '
          'of "Riemann Hypothesis", "RH", "h2_sign" or "Weil positivity" together with one of "proved", "proof", "theorem", "open", '
          '"conditional", "equivalent", "premise", "holds" or "true"; the lines are listed and not classed" (relay data/b773_entries.txt, '
          'entry (af)); the order W-ORD-STANDING-IN-ONE-PLACE at OPEN_TRAILS :19781; outside One Page (REGISTRY d1-8, day1/ONE_PAGE_PROOF.md).',
          '### THE FILE A ROW NAMES: each row of REGISTRY whose ID is a paper`s (d1-, 1.5x-, p2-), at its first row naming a file, every file '
          'its File cell names; save that where the record`s appended amendments to that row (the row update of b618, REGISTRY :982-:1000, '
          'and the dated notes to a row) name an edition of higher version than the row`s Version cell standing at the papers` HEAD, that '
          'edition is read in place of the cell`s first file, and the cell`s file is printed beside. A file named by two rows is read once. '
          'A file absent at HEAD is printed NOT FOUND; a folder or a file not of text is printed and not read. Every status is read.',
          '### THE READING, by line: LITERAL -- each term as a substring, "RH" and "h2_sign" as written and the others in any case; the bank '
          'lists every line the literal reading holds. WORD -- each term at a word`s start, "RH" bounded on both sides by no letter or digit; '
          'a line that holds it is tagged WORD, one that holds the literal reading alone LITERAL ONLY (a term inside a longer word: PERHAPS, '
          'thresholds). No text of any line is printed: each by its number, the terms it holds and the opening of its sha256.',
          '### THE NAVIGATOR`S COUNT BESIDE, NOT GATING: %d lines in %d files by a like pattern, superseded editions among them, an upper '
          'bound and no banked figure (entry (af)).' % NAV_BOUND, '']
    SL.append('## THE EDITIONS READ IN PLACE OF A FILE CELL: %s' % ('; '.join('%s %s, by %s' % (r, f, w) for r, f, w in departures) or 'none'))
    SL.append('## THE FILES NOT AT THE PAPERS` HEAD, NOT FOUND: %s' % ('; '.join('%s %s' % (r, f) for r, f in af_nf) or 'none'))
    SL.append('## A FOLDER OR A FILE NOT OF TEXT, NOT READ: %s' % ('; '.join('%s %s' % (r, f) for r, f in af_other) or 'none'))
    SL.append('## OUTSIDE ONE PAGE, NOT READ: %s' % '; '.join('%s %s' % (r, f) for r, f in af_ex))
    SL.append('## THE YIELDS OF FOUR READINGS, the first listed below and the others printed for the measure: LITERAL %d lines in %d files ; '
              'WORD %d in %d ; WORD WITH THE NINE WORDS IN LOWER CASE AS WRITTEN %d in %d ; EVERY TERM AS WRITTEN, AT A WORD`S START %d in '
              '%d' % (n_lit, n_files_hit, yv['word'][0], yv['word'][1], yv['v3'][0], yv['v3'][1], yv['v4'][0], yv['v4'][1]))
    SL.append('## THE LITERAL YIELD BY THE STATUS CELL`S FIRST WORD (the file`s first row): %s' % '; '.join(
        '%s %d lines in %d files' % (k, bystat[k][1], bystat[k][0]) for k in sorted(bystat, key=lambda z: -bystat[z][1])))
    SL.append('## BESIDE THE NAVIGATOR`S BOUND: the literal reading lists %d lines, %s the bound of %d lines in %d files that entry (af) gives as '
              'an upper bound by a like pattern; that pattern is not banked and is not reconstructed here, so the difference is printed and '
              'not explained, and the readings above are its measure.' % (
                  n_lit, 'ABOVE' if n_lit > NAV_BOUND[0] else 'WITHIN', NAV_BOUND[0], NAV_BOUND[1]))
    SL.append('')
    SL.append('## line | the standing terms held | the standing words held | WORD or LITERAL ONLY | sha256 of the line, opening')
    for s in scan:
        st = '; '.join(sorted(set(rws[r]['status'][:40] for r in s['rows'])))
        SL.append('')
        SL.append('## %s | REGISTRY %s | %s | %d lines, sha256 %s | LINES LISTED %d, WORD %d' % (
            s['file'], ', '.join('%s (:%d)' % (r, rws[r]['line']) for r in s['rows']), st or '-', s['n'], s['sha'], len(s['hits']),
            sum(1 for x in s['hits'] if x['word'])))
        for x in s['hits']:
            SL.append('  :%d | %s | %s | %s | %s' % (x['line'], ' + '.join(x['a']), ' + '.join(x['b']), 'WORD' if x['word'] else 'LITERAL ONLY',
                                                     x['sha']))
    SL += ['', '### ### **(af): REGISTRY ROWS %d ; FILES READ %d, WITH A LINE LISTED %d ; NOT FOUND %d ; NOT READ, A FOLDER OR NOT TEXT %d ; '
           'OUTSIDE ONE PAGE %d ; LINES LISTED %d (LITERAL), OF THEM WORD %d ; THE NAVIGATOR`S UPPER BOUND %d LINES IN %d FILES BESIDE ; '
           'LISTED, NOT CLASSED.**' % (len(order), len(scan), n_files_hit, len(af_nf), len(af_other), len(af_ex), n_lit, n_word,
                                       NAV_BOUND[0], NAV_BOUND[1])]
    stext = NL.join(SL) + NL
    # ### (u)'s bank
    pa, d35 = PR['a'], PR['d35']
    PL = ['%s -- (R383)(5) [G6], ENTRY (u): THE OTHER SEAT`S TASKS PRICED FROM THE RECORD`S OWN ENGINE AND ITS BANKED TIMINGS; NONE BUILT; '
          'NO ZERO PRINTED (%s)' % (ACT, E.utc()), '',
          '### the entry`s words: "A price is banked for each of [a] to [d] ... A price cannot be read from the banks for one of them: that one '
          'is printed NOT PRICED with the reason. Nothing of [e] to [i] is priced or built by this item." (relay data/b773_entries.txt, entry '
          '(u)); [j] by entry (x): "rider 9, the run across nine systems at day1/Silence_of_Foundations.md :15, joined to the tasks of (u) as '
          '[j], to be located in a bank or priced".',
          '### THE ENGINE: the certify engine and band route of b713, b667`s engine made sqrt(D) for the form (1,1,c), D = 4c - 1 '
          '(data/b716_price.txt :8-:9; tools/b755_list.py :210-:213), in b709`s foreground band form. ITS BANKED TIMINGS: the band unit files '
          'below, every row`s seconds summed and the rows derived from another not counted, as data/b716_price.txt :13-:14 summed b713`s. '
          'Each price is the seat`s reading, a range in foreground hours: the measured seconds over the same heights times the ratio of '
          'zeros by the main term N(T) = (T/pi) log(T sqrt(D) / (2 pi e)) + 1 (data/b713_list.txt :8). No figure here is a timing of this '
          'act, no list`s zero is printed, and no member of the cluster`s bundle is named.',
          '', '## THE BANKED TIMINGS: act | discriminant, form | band unit files | rows | seconds']
    for a, d, k, fm in RUNS:
        PL.append('  %s | -%d, %s | %d files (%s) | %d | %d' % (a, d, fm, len(U[a]), k, sum(x['rows'] for x in U[a]), round(tot[a])))
    PL += ['', '## [a] THE ZEROS OFF THE LINE AT DISCRIMINANT -31 TO HEIGHT 460 BY THE BAND ENGINE, SET AGAINST THE LIST OF 53: PRICED',
           '  the list of 53 located: a member of the workspace bundle that b769 committed in the papers, at %s :29, 1105 bytes, its sha256 '
           'opening 2401c143261c36bb as entry (u) names it; workspace grade, nothing of it compiled, run or reproduced by the programme`s '
           'tools (:3-:4); its comparison is a read of that member beside the band list, no price of its own.' % MANIFEST,
           '  -31 = 4 . 8 - 1, the form x^2 + xy + 8y^2, within the engine`s substitution.',
           '  [0, 200], from the three lists to 200 by the same engine, each scaled by the main term`s zeros at -31 over its own: %s.' % (
               '; '.join('%s %s' % (a, h(pa['s1'][a])) for a in TO200)),
           '  [200, 445], from the -23 bands (b709`s from 200 to 325, b711`s from 325 to 445, %d s) scaled to -31: %s.' % (round(pa['sec23']), h(pa['s2'])),
           '  [445, 460], b711`s band [430, 445] (%d s) carried per zero to -31, an EXTRAPOLATION above the banks` heights: %s.' % (
               round(pa['last']), h(pa['s3'])),
           '  THE LOWER READING takes the latest engine`s rate: b755`s seconds per zero over [145, 200] (%.1f) against b709`s over [150, 200] '
           '(%.1f), a factor %.3f applied to [200, 460].' % (pa['new'], pa['old'], pa['f']),
           '  ### THE PRICE OF [a]: %s TO %s (the lower: the least of the three over [0, 200] with [200, 460] at the factor; the upper: the '
           'greatest of the three over [0, 200] with [200, 460] at the -23 seconds).' % (h(pa['lo']), h(pa['hi'])),
           '',
           '## [b] THE FOUR ZEROS OF THE CONTROL AT DISCRIMINANT -15 WITH REAL PART ABOVE 1 THAT THE REPORT NAMES, CERTIFIED: NOT PRICED',
           '  THE REASON: the report is a document of the cluster`s bundle, which this act does not read at content, and the four zeros`s '
           'heights stand in no bank. The record`s -15 list, complete to 199.33082 (data/b713_list.txt :74), holds %d of its %d off-line pairs '
           'with real part above 1 (counted from its pair lines; its least such height at :72, not printed); the band engine`s cost rises '
           'with height (data/b716_price.txt :15-:16), so no price is read without the heights.' % (re1, len(pairs15)),
           '',
           '## [c] THE MATRIX TEST AT DISCRIMINANT -23 FROM THE COEFFICIENTS BELOW 55, ON 400 POINTS: NOT PRICED',
           '  THE REASON: no engine of the record runs a matrix test and no bank times one; the work stands in the cluster`s bundle at '
           'workspace grade (%s :3-:4), nothing of it run by the programme`s tools. Beside, not a price of the test: the record`s coefficient '
           'route reached the cut 32532 in one foreground call (data/b716_price.txt :32).' % MANIFEST,
           '',
           '## [d] CERTIFIED LISTS TO HEIGHT 200 AT DISCRIMINANTS -20 AND -35',
           '  -35 = 4 . 9 - 1, the form x^2 + xy + 9y^2, within the engine`s substitution: PRICED from the three lists to 200, each scaled by '
           'the main term`s zeros at -35 over its own: %s. ### THE PRICE AT -35: %s TO %s.' % (
               '; '.join('%s %s' % (a, h(d35['each'][a])) for a in TO200), h(d35['lo']), h(d35['hi'])),
           '  -20: NOT PRICED. THE REASON: -20 is not of the form 4c - 1, the engine stands carried to the forms x^2 + xy + cy^2 alone '
           '(tools/b755_list.py :210-:213), and no bank times its port to a form of discriminant -20.',
           '',
           '## [j] THE RUN ACROSS NINE SYSTEMS, day1/Silence_of_Foundations.md :15 (rider 9 of entry (x)): NOT LOCATED IN A BANK, NOT PRICED',
           '  THE REASON: no bank of the relay holds a run across the nine systems (a search of its tools and banks for the paper`s phrases '
           'finds its sentences quoted in tables and answers and no run); the record grades the sentence as the paper`s survey, "HELD -- the '
           'paper`s survey", at :57-:63, :76-:81 and :86 (%s :12; data/b714_author_answers.txt :18); no engine of the record runs it, so no '
           'banked timing prices it. It passes to the act after with the tasks of (u).' % SOFC,
           '',
           '## [e] TO [i]: not priced and not built, as entry (u) orders.',
           '',
           '### ### **(u): [a] PRICED %s TO %s ; [b] NOT PRICED ; [c] NOT PRICED ; [d] -35 PRICED %s TO %s, -20 NOT PRICED ; [j] NOT LOCATED, NOT '
           'PRICED ; NONE BUILT ; NO ZERO PRINTED.**' % (h(pa['lo']), h(pa['hi']), h(d35['lo']), h(d35['hi']))]
    ptext = NL.join(PL) + NL
    # ### (ae)'s bank
    ML = ['%s -- (R383)(5) [G6], ENTRY (ae): THE ROWS OF THE MECHANISM TABLE THE RECORD HOLDS AT AN INSTANCE, EACH BY ITS BANK OR ITS '
          'COMPILED STATEMENT (%s; the papers` HEAD %s)' % (ACT, E.utc(), pp_head[:8]), '',
          '### the entry`s words: "one bank, data/b773_mechanism_rows.txt, with the rows the record holds at an instance, each by its bank or '
          'its compiled statement, b763`s row among them, a row that rests on the literature entered as owed until its source comes by the '
          'author`s own fetch" (relay data/b773_entries.txt, entry (ae)); the table stands in Which Structure Confines at that paper`s next '
          're-cut (OPEN_TRAILS :19837). The rows are the table of relay data/b726_mechanisms.txt as b726, b728 and b732 left it and the two '
          'rows entry (q) places (OPEN_TRAILS :19797). Each cited line read before this bank was written. The table asserts nothing about '
          'zeta (data/b726_mechanisms.txt :4).', '']
    for title, state, lines in MROWS:
        ML.append('## %s: %s' % (title, state))
        ML += ['  %s' % x for x in lines]
        ML.append('')
    ML += ['## b763`S ROW: NOT FOUND',
           '  the record`s words: "taken up at the act after b763, with the row that b763`s result supplies" (OPEN_TRAILS :18861; relay '
           'data/b762_ferry.txt :63); no line of the record names that row. A search of b763`s banks for the table (relay data/b763_*.txt '
           'and .json) finds %d lines (%s), none a row of the table; OPEN_TRAILS :16678 leaves the order "standing OPEN for its fourth '
           'row". The row passes to the act after.' % (len(hits763), ', '.join('%s :%d' % (f, l) for f, l in hits763) or 'none'), '',
           '### ### **(ae): ROWS AT AN INSTANCE 3 (ROW 1, ROW 1b, ROW 2) ; A CANDIDATE AT AN INSTANCE BY CONSTRUCTION 1 ; OWED, RESTING ON THE '
           'LITERATURE 1 (ROW 3) ; b763`S ROW NOT FOUND, PASSING TO THE ACT AFTER.**']
    mtext = NL.join(ML) + NL
    # ### the two OPEN_TRAILS lines
    G_LINE = ('Dated line, %s, b773, `(R383)`(5) [G6], by the author\'s word of 2026-11-30 (relay data/b773_author_words_preseal.txt), to '
              'OPEN_TRAILS :%d, the line [A6] entered at [G2], which holds entry (g) in its words as delivered and is not rewritten: entry (g) '
              'as revised reads "%s"' % (day, A6_LINE, gtext))
    U_LINE = ('Dated line, %s, b773, `(R383)`(5) [G6], entry (u): the other seat\'s tasks [a] to [d], with [j] of entry (x) beside them, are '
              'priced in relay data/b773_alpoge_tasks_price.txt from the record\'s own engine and its banked timings, no zero printed in that '
              'bank, each whose price cannot be read from the banks printed NOT PRICED there with the reason; none is built.' % day)
    app = [G_LINE, U_LINE]
    new_o = base_o + NL + (NL + NL).join(app) + NL
    text = NL.join(app)
    ob = dict(O.read(base_o.split(NL)))
    oa = dict(O.read(new_o.split(NL)))
    moved = sorted(n for n in set(ob) | set(oa) if (ob.get(n) or {}).get('status') != (oa.get(n) or {}).get('status'))
    I = E.ids()
    allt = text + NL + stext + ptext + mtext
    idn = E.idcount(allt, I)
    scr, wr = E.screened(allt)
    ticks = [k + 1 for k, l in enumerate(app) if l.count('`') % 2]
    once = all(base_o.count(x) == 0 and new_o.count(x) == 1 for x in app)
    zeroish = re.findall(r'\d+\.\d{6,}', ptext + mtext)
    member = re.findall(r'zeros_m31|certified_m31|ALPOGE_ARCHIVE|\.zip', allt)
    agree = {g: all(r['verdict'] == 'AGREES' for r in rows if r['group'] == g) for g in ('g', 'af', 'u', 'ae')}
    ctl = [('the entries at their amended bytes (sha256 %s, the author`s word of 2026-11-30), LF, entry (g) once' % ENTRIES_SHA,
            E.sha(eb)[:16] == ENTRIES_SHA and b'\r' not in eb and len(gl) == 1),
           ('the author`s word banked verbatim (data/b773_author_words_preseal.txt, sha256 %s)' % PRESEAL_SHA, E.sha(pb)[:16] == PRESEAL_SHA),
           ('the papers` HEAD %s, [G5]`s commit %s the last of the worklist`s PP_CHAIN (%s) (N3: [G5] committed before [G6])' % (
               pp_head[:8], PP_BEFORE, chain[-1][1] if chain else 'none'), pp_head.startswith(PP_BEFORE) and bool(chain) and chain[-1][1] == PP_BEFORE),
           ('(g): OPEN_TRAILS :%d holds entry (g) as delivered, and the entries bank`s :17 and the word hold it as revised: %s' % (
               A6_LINE, 'AGREE' if agree['g'] else 'NOT AS NAMED'), agree['g']),
           ('(af): the named lines read %s ; REGISTRY rows %d, files read %d, NOT FOUND %d, not read %d, outside One Page %s' % (
               'AGREE' if agree['af'] else 'NOT AS NAMED', len(order), len(scan), len(af_nf), len(af_other), ', '.join(r for r, _f in af_ex)),
            agree['af'] and [r for r, _f in af_ex] == ['d1-8'] and not any(s['file'].startswith('day1/ONE_PAGE') for s in scan)),
           ('(af): the editions read in place of a File cell: %s (d1-3 and 1.5h-3 read by hand)' % (
               ', '.join('%s %s' % (r, f) for r, f, _w in departures) or 'none'),
            sorted((r, f) for r, f, _w in departures) == [('1.5h-3', 'phase1.5/method/ENUMERA_v1_6.md'), ('d1-3', WSC)]),
           ('(af) POSITIVE CONTROL: %s :15 ("The Riemann Hypothesis is equivalent to h2_sign") listed (%s)' % (SOF, sof_listed), sof_listed),
           ('(af) PLANTED: seven lines read by the four readings as wanted (%s)' % ', '.join('AS WANTED' if o else 'NOT' for o in pl_ok), all(pl_ok)),
           ('(u): the named lines read %s ; the cluster`s list located by entry (u)`s digest at %s :29' % (
               'AGREE' if agree['u'] else 'NOT AS NAMED', MANIFEST), agree['u']),
           ('(u): the band timings equal to the seat`s scratch read: %s' % '; '.join(
               '%s %d %s' % (a, round(tot[a]), 'EQUAL' if round(tot[a]) == SCRATCH_TOTALS[a] else 'NOT EQUAL') for a in tot),
            all(round(tot[a]) == SCRATCH_TOTALS[a] for a in tot)),
           ('(u): the -15 list`s pair lines %d, as its summary line reads (37)' % len(pairs15), len(pairs15) == 37),
           ('(u): each price a finite range, lower below upper ([a] %s-%s, [d] -35 %s-%s)' % (h(pa['lo']), h(pa['hi']), h(d35['lo']), h(d35['hi'])),
            all(0 < p['lo'] <= p['hi'] < 1e7 for p in (pa, d35)) and 0 < pa['f'] < 1),
           ('(u)/(ae): no figure of six or more decimals in either bank (a list`s zero; found %d)' % len(zeroish), not zeroish),
           ('no member, archive or folder of the cluster`s bundle named in the lines and the banks (found %d)' % len(member), not member),
           ('(ae): the named lines read %s (the banks, the kernel`s statement at v0.46, BIBLIOGRAPHY :269, OPEN_TRAILS)' % (
               'AGREE' if agree['ae'] else 'NOT AS NAMED'), agree['ae']),
           ('the order [G3] left out named in no appended line or bank (%d)' % allt.count(LEFT), allt.count(LEFT) == 0),
           ('no order named in the two appended lines (%d)' % text.count('W-ORD-'), text.count('W-ORD-') == 0),
           ('each appended line entered one time, absent at HEAD', once),
           ('no field left in the appended lines (%s)' % (sorted(set(E.FIELD.findall(text))) or 'none'), not E.FIELD.findall(text)),
           ('each appended line`s backticks paired (lines odd: %s)' % (ticks or 'none'), not ticks),
           ('OPEN_TRAILS` bytes at HEAD a prefix of the new bytes (no line moves)', new_o.startswith(base_o)),
           ('the orders by tools/standing/orders.py`s rule: at HEAD %d, OPEN %d ; after the write %d, OPEN %d ; moved %d (%s)' % (
               len(ob), sum(1 for o in ob.values() if o['status'] == 'OPEN'), len(oa), sum(1 for o in oa.values() if o['status'] == 'OPEN'),
               len(moved), ', '.join(moved) or 'none'), not moved and set(oa) == set(ob)),
           ('the author`s identifiers, the account and a host`s address in the lines and the three banks: %d (%d read, never printed)' % (
               idn, len(I)), idn == 0 and len(I) >= 4),
           ('the card`s screens over the lines and the three banks: %d ; the [Q] word %s' % (scr, wr), scr == 0 and wr == 'READ')]
    ok = all(o for _w, o in ctl)
    P = ['', '## [G6] THE THREE BANKS AND THE LINE FOR :%d, READ %s by tools/b773_standing.py g6; the papers` repository at HEAD %s' % (
        A6_LINE, E.utc(), pp_head[:8]), '### kinds: s a phrase of the line (relay exactly; papers or a kernel`s clone at its tag normalised, no '
        'fetch)', '', '## THE CONTROLS']
    P += ['  %-160s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    P += ['', '## THE ROWS: group | item | file | line | the anchor | verdict, how']
    for r in rows:
        P.append('  (%s) [%s] | %s | %s | "%s" | %s, %s' % (r['group'], r['item'], r['path'], ':%d' % r['line'] if r['line'] else '-',
                                                          r['anchor'], r['verdict'], r['how']))
        if r['line_text'] is not None:
            n, _w = E.screened(r['line_text'])
            P.append('     THE LINE AS IT STANDS: %s' % ('<withheld: the screens flag it, or a list or the bundle is read>'
                                                          if n or r['group'] == 'u' else r['line_text'][:300]))
    P += ['', '## THE OUTCOMES: (g) the dated line appended naming :%d ; (af) %d lines listed in %d files, NOT FOUND %d, not read %d ; (u) [a] '
          'and [d] at -35 priced, [b], [c] and [d] at -20 NOT PRICED, [j] NOT LOCATED ; (ae) 5 rows, b763`s NOT FOUND' % (
              A6_LINE, n_lit, n_files_hit, len(af_nf), len(af_other))]
    nag = sum(1 for r in rows if r['verdict'] == 'AGREES')
    P += ['', '### ### **[G6] THE NAMED LINES: READ %d ; AGREE %d ; NOT AS NAMED %d ; NOT FOUND %d ; BANKS 3 ; OPEN_TRAILS LINES 2 ; THE ORDERS '
          '%d, OPEN %d, MOVED %d ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
              len(rows), nag, sum(1 for r in rows if r['verdict'] == 'NOT AS NAMED'), sum(1 for r in rows if r['verdict'] == 'NOT FOUND'),
              len(oa), sum(1 for o in oa.values() if o['status'] == 'OPEN'), len(moved), sum(1 for _w, o in ctl if o), len(ctl),
              ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN') if ok else 'HELD')]
    print(NL.join(P))
    print('')
    print('## THE APPENDED TEXT (OPEN_TRAILS)')
    for x in app:
        print('    ' + x)
    print('')
    print('## THE BANKS: (af) %d lines, %d bytes ; (u) %d lines ; (ae) %d lines' % (len(SL), len(stext.encode('utf-8')), len(PL), len(ML)))
    print('')
    print('## (u)`S BANK WHOLE')
    print(ptext)
    print('## (ae)`S BANK WHOLE')
    print(mtext)
    print('## (af)`S BANK, ITS HEAD AND TAIL')
    for x in SL[:12] + ['  ...'] + SL[-3:]:
        print(x)
    if mode == 'dry':
        return 0 if ok else 1
    if not ok:
        E.die('A CONTROL NOT AS WANTED')
    for p in (SBANK, PBANK, MBANK, GBANK, GJSON):
        if os.path.exists(p):
            E.die('%s STANDS ALREADY' % os.path.basename(p))
    fb = open(FBANK, encoding='utf-8').read()
    fj = json.load(open(FJSON, encoding='utf-8'))
    if '## [G6] ' in fb or 'G6' in fj.get('groups', {}):
        E.die('THE READ BANK HOLDS A [G6] SECTION ALREADY')
    sect = NL.join(P) + NL
    if E.idcount(sect, I) or E.screened(sect)[0]:
        E.die('AN IDENTIFIER, THE ACCOUNT OR A SCREENED LINE IN THE BANK`S SECTION')
    E.put(os.path.join(PP, OT), new_o)
    with open(os.path.join(PP, OT), 'rb') as f:
        if f.read().decode('utf-8') != new_o:
            E.die('OPEN_TRAILS.md: THE WRITTEN FILE IS NOT THE COMPOSED BYTES (THE PAPERS` FILE WRITTEN; READ IT)')
    E.put(SBANK, stext)
    E.put(PBANK, ptext)
    E.put(MBANK, mtext)
    NLs = new_o.split(NL)
    nb = len(base_o.split(NL)) - 1
    led = [dict(key=k, line=NLs.index(l, nb) + 1, sha256=E.sha(l)) for k, l in (('g', G_LINE), ('u', U_LINE))]
    E.put(FBANK, fb.rstrip(NL) + NL + sect)
    fj.setdefault('groups', {})['G6'] = dict(at=E.utc(), pp_head=pp_head, rows=rows,
                                             af=dict(rows=len(order), files=len(scan), listed=n_lit, word=n_word, not_found=af_nf,
                                                     not_read=af_other, departures=departures, yields=yv, by_status=bystat),
                                             u=dict(totals={a: round(v) for a, v in tot.items()}, a=dict(lo=pa['lo'], hi=pa['hi']),
                                                    d35=dict(lo=d35['lo'], hi=d35['hi'])),
                                             ae=dict(b763_hits=hits763), controls=[[w, o] for w, o in ctl])
    E.put(FJSON, json.dumps(fj, ensure_ascii=False, indent=1) + NL)
    LP = ['%s -- (R383)(5) [G6]: THE TWO OPEN_TRAILS LINES, EACH BY ITS LINE AND sha256, AND THE THREE BANKS (%s; the papers` HEAD %s before '
          'the write)' % (ACT, E.utc(), pp_head[:8]), '', '## key | OPEN_TRAILS line | sha256 of the line']
    LP += ['  [%s] | :%d | %s' % (r['key'], r['line'], r['sha256'][:16]) for r in led]
    LP += ['', '## the banks: file | lines | sha256']
    LP += ['  %s | %d | %s' % (os.path.relpath(p, RELAY).replace(os.sep, '/'), t.count(NL), E.sha(t)[:16])
           for p, t in ((SBANK, stext), (PBANK, ptext), (MBANK, mtext))]
    LP += ['', '### ### **[G6]: OPEN_TRAILS %d TO %d LINES ; LINES 2 ; sha256 %s ; BANKS 3.**' % (nb, len(NLs) - 1, E.sha(new_o)[:16])]
    E.put(GBANK, NL.join(LP) + NL)
    E.put(GJSON, json.dumps(dict(act=ACT, group='G6', at=E.utc(), pp_head=pp_head, lines=led, ot_sha256=E.sha(new_o),
                                 banks={os.path.basename(p): E.sha(t) for p, t in ((SBANK, stext), (PBANK, ptext), (MBANK, mtext))}),
                            ensure_ascii=False, indent=1) + NL)
    print(NL.join(LP))
    print('written OPEN_TRAILS.md in the papers` repository; data/b773_standing_sentences.txt, data/b773_alpoge_tasks_price.txt, '
          'data/b773_mechanism_rows.txt; the [G6] section of data/b773_fact_items_read.txt and .json; data/b773_banks_g6.txt and .json')
    return 0


def main(argv):
    if len(argv) == 2 and argv[0] == 'g6' and argv[1] in ('dry', 'write'):
        return g6(argv[1])
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
