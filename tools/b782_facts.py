# -*- coding: utf-8 -*-
"""tools/b782_facts.py -- b782, (R392)(4) AND (8): THE ANNOTATION TO THE READING OF F2, PART 3'S [A1] AT THE END OF FINDINGS AND [A2] AT
THE END OF OPEN_TRAILS (Component 1); THE FACT ITEMS [K1] TO [K3] OF PART 3'S BLOCK [F], EACH ONE LINE AT THE END OF OPEN_TRAILS (Component 4).

  annot dry [--lines] | annot write   compose [A1] and [A2] as part 3 writes them (data/b782_texts.txt :4-:5 at the relay's HEAD), read each
                                      anchor and each figure they rest on, run the controls; write appends one line to the papers' working
                                      FINDINGS.md and one to OPEN_TRAILS.md (each its HEAD text with the line after a blank line, its old bytes a
                                      prefix of its new), reads both back, and banks data/b782_annotation.txt and .json (mode x)
  facts dry [--lines] | facts write   the same for [K1] to [K3] (part 3 :13-:15), three lines at the end of OPEN_TRAILS, [A2] standing at HEAD
                                      before them; banks data/b782_facts.txt and .json (mode x)
  readback annot | readback facts     one ls-remote of the papers' main; each line its bank names read at its line in the blob of that commit;
                                      banks data/b782_annotation_readback.txt or data/b782_facts_readback.txt (mode x)

Carried from tools/b781_facts.py under this act's name: its helpers from tools/b779_ledgers.py as that tool committed them, the identifiers
from tools/b781_keys.py. A line refused by a control: nothing written, the controls printed whole ((4)). No git write; nothing fetched but the
one ls-remote of readback; no paper's file edited; no line of a ledger above its end changed. Committed before its run.
"""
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
import b782_worklist as K          # noqa: E402
import b781_keys as KT             # noqa: E402
import b779_ledgers as LG          # noqa: E402
import orders as O                 # noqa: E402
import rowid as RI                 # noqa: E402
import hostmask as HM              # noqa: E402

NL = '\n'
ACT = 'b782'
PART3, PART3_SHA = 'data/b782_texts.txt', '6046dd3cd859d63b'
REG, REG_SHA = 'data/b779_registrations.txt', '2e6c76ebabe75630'
READING = 'data/b781_ladder_reading.txt'
CORR = 'data/b782_corrigendum.txt'
WORDS = 'data/b782_author_words.txt'
B781C = 'data/b781_closing.txt'
MONO = 'day1/A_Place_to_Stand_v7_1.md'
OT, FI = 'OPEN_TRAILS.md', 'FINDINGS.md'
A_MARK, A_LNS = 3, {'[A1]': 4, '[A2]': 5}
A_RX = {'[A1]': re.compile(r'^\[A1\] FINDINGS: "(.+)"$'),
        '[A2]': re.compile(r'^\[A2\] OPEN_TRAILS, beside the fact item b781 entered for the criterion paper at OPEN_TRAILS :20603: "(.+)"$')}
A_FILE = {'[A1]': FI, '[A2]': OT}
F_MARK, K_LNS = 12, (13, 14, 15)
K_FOR = {1: ('EACH PAPER INSIDE THE GATED REPOSITORY, AT ITS NEXT EDITION', 'EACH PAPER INSIDE THE GATED REPOSITORY, AT ITS NEXT EDITION MADE FOR ITS CONTENT:'),
         2: ("THE MONOGRAPH'S NEXT EDITION", "THE MONOGRAPH'S NEXT EDITION:"),
         3: ("THE NAVIGATOR'S SEAT", "THE NAVIGATOR'S SEAT:")}
# ### the papers' lines [A] rests on: (item, file, line, phrase)
A_ANCHORS = (('[A1]', FI, 16746, '**Dated addition (2026-12-05, b781'),
             ('[A1]', FI, 16746, 'THE WEIL FORM OF THE EPSTEIN CONTROL ON A WINDOW, COMPUTED: F2, OBSERVED'),
             ('[A2]', OT, 20603, 'A FACT ITEM FOR THE NEXT EDITION OF day1/ONE_PAGE_PROOF_v3_1.md'),
             ('[A2]', OT, 20603, 'The control shows no run of very small eigenvalues'))
# ### the phrases each [A] line must carry, each the figure or place a control below reads
A_PHRASES = {'[A1]': ('to the dated addition of b781 at FINDINGS :16746 (THE WEIL FORM OF THE EPSTEIN CONTROL ON A WINDOW, COMPUTED: F2, OBSERVED)',
                      'at lambda^2 = 50 is 2 at N = 240 and at N = 480', '"the run is a mark of the Euler product"',
                      'shows counts from 0 to 3 at the ten windows, 3 at lambda^2 = 50, at both N',
                      '(relay data/b781_ladder.txt, data/b781_ladder_reading.txt)', 'corrigendum (bp) of (R392)', 'No dated line is rewritten.'),
             '[A2]': ('TO THE FACT ITEM AT OPEN_TRAILS :20603', '"The control shows no run of very small eigenvalues"', 'FINDINGS carries the annotation of the same date')}
ROW_RX = re.compile(r'^  N (240|480) lambda\^2 +(\d+) \| hypothesis .*? \| Q0 (\S+) \| zeta_K (\S+) \| zeta (\S+) ')
LAD_RX = re.compile(r'^  H-LADDER, by the tool, at N = 240: (\S+) ; at N = 480: (\S+) ;')


def rhead(p):
    """a relay file at the relay's HEAD, refused unless its working file is the same bytes"""
    r = subprocess.run(['git', '-C', RELAY, 'show', 'HEAD:%s' % p], capture_output=True)
    if r.returncode != 0:
        LG.die('relay %s NOT AT THE RELAY`S HEAD' % p)
    w = open(os.path.join(RELAY, *p.split('/')), 'rb').read()
    if w.replace(b'\r', b'') != r.stdout.replace(b'\r', b''):
        LG.die('relay %s: ITS WORKING FILE IS NOT ITS BLOB AT THE RELAY`S HEAD' % p)
    return r.stdout


def screened(text):
    import card as C
    sc = C.screens()
    fl = C.screen_lines(text.split(NL), sc)
    return sum(len(v) for v in fl.values()), sc['word_read']


def rows_of(text):
    """{N: [(window, Q0, zeta_K, zeta)]} from the reading's rows, and (H-LADDER at 240, at 480)"""
    rows, lad = {}, (None, None)
    for l in text.split(NL):
        m = ROW_RX.match(l)
        if m:
            rows.setdefault(int(m.group(1)), []).append((int(m.group(2)), m.group(3), m.group(4), m.group(5)))
        m = LAD_RX.match(l)
        if m:
            lad = (m.group(1), m.group(2))
    return rows, lad


def a_figures(rows):
    """the figures [A1] states, each read from the rows: (Q0 at 50 is 2 at both N ; zeta_K 0 to 3 over ten windows, 3 at 50, at both N)"""
    ok_q, ok_k = True, True
    for n in (240, 480):
        R = rows.get(n, [])
        if len(R) != 10 or not all(q.isdigit() and k.isdigit() for _w, q, k, _z in R):
            return False, False
        at50 = [r for r in R if r[0] == 50]
        ok_q = ok_q and len(at50) == 1 and at50[0][1] == '2'
        ks = [int(k) for _w, _q, k, _z in R]
        ok_k = ok_k and min(ks) == 0 and max(ks) == 3 and len(at50) == 1 and at50[0][2] == '3'
    return ok_q, ok_k


def common(ctl, case):
    case(os.path.normcase(os.path.abspath(K.PP)) == os.path.normcase(os.path.abspath(LG.K.PP)), 'the papers` place this act`s worklist names is '
         'the one the carried helpers read')
    p3b = rhead(PART3)
    case(LG.sha(p3b).startswith(PART3_SHA) and b'\r' not in p3b, 'part 3 at its delivered bytes (sha256 opening %s)' % PART3_SHA)
    pp8 = LG.git('rev-parse', '--short=8', 'HEAD')[1].decode().strip()
    heads = {}
    for f in (OT, FI):
        h = LG.at_head(f)
        if h is None or not h.endswith(NL) or '\r' in h:
            LG.die('%s NOT READ AT HEAD, OR NOT ENDING WITH A NEWLINE, OR WITH A CARRIAGE RETURN' % f)
        case(open(os.path.join(K.PP, f), 'rb').read() == h.encode('utf-8'), '%s: its working file its blob at the papers` HEAD %s' % (f, pp8))
        L = h.split(NL)
        case(L[-2].strip() != '', '%s: its last line :%d not blank, so the line appended stands at the end' % (f, len(L) - 1))
        heads[f] = h
    return p3b.decode('utf-8').split(NL), heads, pp8


def ledger_controls(case, heads, news):
    I = KT.ids()
    for f in (OT, FI):
        head, new = heads[f], news[f]
        add = new[len(head):]
        case(new.encode('utf-8').startswith(head.encode('utf-8')), '%s: its HEAD bytes a prefix of the composed bytes (%d -> %d)' % (
            f, len(head.encode('utf-8')), len(new.encode('utf-8'))))
        case(KT.idvec(head, I) == KT.idvec(new, I), '%s: identifiers not risen' % f)
        odd = [i for i, l in enumerate(add.split(NL), 1) if l.count('`') % 2]
        case(not odd, '%s: every added line carries its backticks in pairs%s' % (f, (' ; ODD AT ADDED LINES ' + str(odd)) if odd else ''))
        pz = LG.POSSESSIVE.findall(add)
        case(not pz, '%s: no backtick possessive in the added lines%s' % (f, (' ; ' + str(pz[:6])) if pz else ''))
        rf = RI.refusals(head, new)
        case(not rf, '%s: no ledger row whose ID the file already holds (tools/standing/rowid.py)%s' % (f, (' ; ' + str(rf)) if rf else ''))
        case(HM.count(add) == 0, '%s: host forms in the added lines %d' % (f, HM.count(add)))
        sn, wr = screened(add) if add else (0, 'READ')
        case(sn == 0 and wr == 'READ', '%s: the card`s screens over the added lines %d ; the [Q] word %s' % (f, sn, wr))
        twice = [l for l in add.split(NL) if len(l) > 40 and (new.count(l) != 1 or head.count(l) != 0)]
        case(not twice, '%s: each added line entered one time and absent at HEAD%s' % (f, (' ; NOT ' + str(len(twice))) if twice else ''))
    OL0, OL1 = heads[OT].split(NL), news[OT].split(NL)
    r0, r1 = dict(O.read(OL0)), dict(O.read(OL1))
    s0 = {n: (o['status'], o['decided_at'], o['entry']) for n, o in r0.items()}
    s1 = {n: (o['status'], o['decided_at'], o['entry']) for n, o in r1.items()}
    case(s1 == s0, 'THE ROSTER UNCHANGED: %d orders, %d OPEN at HEAD and composed, every status and deciding line the same' % (
        len(s0), sum(1 for v in s0.values() if v[0] == 'OPEN')))
    new_names = set(O.NAME.findall(news[OT][len(heads[OT]):])) - set(O.NAME.findall(heads[OT]))
    case(not new_names, 'no order name new to OPEN_TRAILS in the added lines%s' % ((' ; NEW ' + ' '.join(sorted(new_names))) if new_names else ''))
    pnamed = set(re.findall(r'(?<![\w/])((?:day1|phase1\.5|phase2)/[^\s`(),]+\.md)', news[OT][len(heads[OT]):] + news[FI][len(heads[FI]):]))
    case(not pnamed, 'no paper file named in the added lines%s' % ((' ; ' + ' '.join(sorted(pnamed))) if pnamed else ''))
    case(I and len(I) >= 4, 'the identifiers read: %d (never printed)' % len(I))
    return I, s1


def compose_annot(case, P3, heads):
    case(P3[A_MARK - 1].startswith('---- [A] THE ANNOTATION'), 'the block [A] under its head at part 3 :%d' % A_MARK)
    AW = {}
    for k, ln in A_LNS.items():
        m = A_RX[k].match(P3[ln - 1])
        AW[k] = m.group(1).replace('\\"', '"') if m else None
    case(all(AW.values()), 'the two lines at part 3 :%d and :%d, [A1] for FINDINGS and [A2] for OPEN_TRAILS beside :20603, each read by its '
         'whole shape' % (A_LNS['[A1]'], A_LNS['[A2]']))
    case(not A_RX['[A1]'].match(P3[A_LNS['[A2]'] - 1]) and not A_RX['[A2]'].match(P3[A_LNS['[A1]'] - 1]), 'PLANTED: each line`s shape at the '
         'other`s line refused')
    for k in A_LNS:
        miss = [ph for ph in A_PHRASES[k] if AW[k] is None or AW[k].count(ph) != 1]
        case(not miss, '%s carries once each phrase a control reads: %d of %d%s' % (k, len(A_PHRASES[k]) - len(miss), len(A_PHRASES[k]),
                                                                                       (' ; NOT ' + ' | '.join(miss)) if miss else ''))
    case(AW['[A1]'] and AW['[A1]'].startswith('**Dated annotation (2026-12-05, b782, (R392)(4))') and AW['[A2]'] and
         AW['[A2]'].startswith('ANNOTATION (2026-12-05, b782, (R392)(4))'), 'each line dated 2026-12-05 and naming b782 and (R392)(4)')
    case(all(AW[k] and '\\' not in AW[k] for k in AW), 'no escape left in either line after part 3`s \\" read as a quotation mark')
    # ### the anchors at the papers' HEAD
    an = []
    for k, f, ln, ph in A_ANCHORS:
        L = heads[f].split(NL)
        an.append((k, 1 <= ln <= len(L) and ph in L[ln - 1], '%s :%d %s' % (f, ln, ph)))
    case('THE WEIL FORM OF THE EPSTEIN CONTROL' not in heads[FI].split(NL)[16744] and 'The control shows no run' not in heads[OT].split(NL)[20601],
         'PLANTED: the anchors a line off refused (FINDINGS :16745, OPEN_TRAILS :20602)')
    # ### the relay's reads: the registration's second clause, the corrigendum's (bp)
    rgb = rhead(REG)
    case(LG.sha(rgb).startswith(REG_SHA), 'the registration at its committed bytes (sha256 opening %s, relay e5295927)' % REG_SHA)
    RG = rgb.decode('utf-8').split(NL)
    an.append(('[A1]', 'the run is a mark of the Euler product' in RG[70] and 'The control shows no' in RG[69],
               'relay %s :70-:71 the sentence for F2, its two clauses' % REG))
    CL = rhead(CORR).decode('utf-8').split(NL)
    bp = [i for i, l in enumerate(CL, 1) if l.startswith('  (bp) The registration b779 committed')]
    an.append(('[A1]', len(bp) == 1, 'relay %s :%s the corrigendum (bp)' % (CORR, bp[0] if len(bp) == 1 else bp)))
    case(all(x[1] for x in an), 'EACH ANCHOR READ AT ITS LINE: %d of %d%s' % (sum(1 for x in an if x[1]), len(an), (' ; NOT ' + '; '.join(
        '%s %s' % (x[0], x[2]) for x in an if not x[1])) if not all(x[1] for x in an) else ''))
    # ### the figures, from the reading b781 banked
    rows, lad = rows_of(rhead(READING).decode('utf-8'))
    okq, okk = a_figures(rows)
    case(okq, '[A1]`s count at the control: Q0 at lambda^2 = 50 is 2 at N = 240 and at N = 480 (%s)' % ' ; '.join(
        'N %d %s' % (n, [r[1] for r in rows.get(n, []) if r[0] == 50]) for n in (240, 480)))
    case(okk, '[A1]`s counts at zeta_K: 0 to 3 over the ten windows, 3 at lambda^2 = 50, at both N (%s)' % ' ; '.join(
        'N %d %s' % (n, ' '.join(r[2] for r in rows.get(n, []))) for n in (240, 480)))
    case(all(r[3].isdigit() and int(r[3]) > max(int(r[1]), int(r[2])) for r in rows.get(240, [])) and len(rows.get(240, [])) == 10,
         'the run zeta shows: at N = 240 zeta`s count above Q0`s and zeta_K`s at each of the ten windows (%s)' % ' '.join(r[3] for r in rows.get(240, [])))
    case(lad == ('F2', 'F2'), 'H-LADDER read F2 at N = 240 and at N = 480 in the reading banked: %s' % (lad,))
    pr, _l = rows_of('  N 240 lambda^2 50 | hypothesis x | Q0 3 | zeta_K 3 | zeta 96 (forced)\n')
    case(a_figures(pr) == (False, False), 'PLANTED: a reading with one window and Q0 3 at lambda^2 = 50 not read as [A1]`s figures')
    lines = [('[A1]', FI, AW['[A1]']), ('[A2]', OT, AW['[A2]'])]
    return lines, an


def compose_facts(case, P3, heads):
    case(P3[F_MARK - 1].startswith('---- [F] THE FACT ITEMS'), 'the block [F] under its head at part 3 :%d' % F_MARK)
    KW = {}
    for k, ln in zip((1, 2, 3), K_LNS):
        m = re.match(r'^\[K%d\] (.+)$' % k, P3[ln - 1])
        KW[k] = m.group(1) if m else None
    case(all(KW.values()), 'the three fact items at part 3 :%d-:%d, [K1] to [K3] in order' % (K_LNS[0], K_LNS[-1]))
    case(not re.match(r'^\[K2\] (.+)$', P3[K_LNS[0] - 1]), 'PLANTED: [K2]`s needle at [K1]`s line refused')
    case(all(KW[k] and KW[k].startswith(K_FOR[k][1]) for k in K_FOR), 'each fact item opens with the edition or seat it names: %s' % ' ; '.join(
        '[K%d] %s' % (k, K_FOR[k][1]) for k in K_FOR))
    a2 = A_RX['[A2]'].match(P3[A_LNS['[A2]'] - 1])
    a2t = a2.group(1).replace('\\"', '"') if a2 else None
    case(a2t and heads[OT].count(a2t) == 1, 'the annotation [A2] stands at the papers` HEAD once, entered before the fact items')
    an = []
    ML = LG.at_head(MONO)
    an.append(('[K2]', ML is not None and 'This edition is v7.0' in ML.split(NL)[2028], 'PLACE-papers %s :2029 "This edition is v7.0"' % MONO))
    CB = rhead(B781C).decode('utf-8').split(NL)
    an.append(('[K2]', 'v7.1 :2029' in CB[380], 'relay %s :381 the item v7.1 :2029' % B781C))
    WB = rhead(WORDS).decode('utf-8')
    an.append(('[K1]', WB.count('[W8] ') == 1 and WB.count('[W9] ') == 1, 'relay %s [W8] and [W9] banked once each' % WORDS))
    case(all(x[1] for x in an), 'EACH ANCHOR READ AT ITS LINE: %d of %d%s' % (sum(1 for x in an if x[1]), len(an), (' ; NOT ' + '; '.join(
        '%s %s' % (x[0], x[2]) for x in an if not x[1])) if not all(x[1] for x in an) else ''))
    case(ML is not None and 'This edition is v7.0' not in ML.split(NL)[2027], 'PLANTED: the monograph`s anchor a line off refused (:2028)')
    lines = [('[K%d]' % k, OT, 'A FACT ITEM FOR %s, entered at b782 under `(R392)`(8), part 3\'s [K%d] as written (relay `data/b782_texts.txt` :%d): %s' % (
        K_FOR[k][0], k, ln, KW[k])) for k, ln in zip((1, 2, 3), K_LNS)]
    case(all(l.endswith(P3[K_LNS[int(k[2]) - 1] - 1][len(k) + 1:]) for k, _f, l in lines), 'each [K] line ends with part 3`s line as written')
    return lines, an


def run(kind, mode):
    ctl = []

    def case(ok, words):
        ctl.append((bool(ok), words))

    P3, heads, pp8 = common(ctl, case)
    lines, an = (compose_annot if kind == 'annot' else compose_facts)(case, P3, heads)
    news, at = dict(heads), {}
    for k, f, l in lines:
        n_before = len(news[f].split(NL)) - 1
        news[f] = news[f] + NL + l + NL
        at[k] = n_before + 2
    case(all(news[f].split(NL)[at[k] - 1] == l and news[f].split(NL)[at[k] - 2] == '' for k, f, l in lines),
         'each added line at its place, after a blank line: %s' % ' ; '.join('%s %s :%d' % (k, f, at[k]) for k, f, _l in lines))
    I, s1 = ledger_controls(case, heads, news)

    good = sum(1 for ok, _w in ctl if ok)
    what = ('(R392)(4): THE ANNOTATION TO THE READING OF F2, PART 3`S [A1] AT THE END OF FINDINGS AND [A2] AT THE END OF OPEN_TRAILS'
            if kind == 'annot' else '(R392)(8): THE FACT ITEMS [K1] TO [K3] OF PART 3`S BLOCK [F], EACH ONE LINE AT THE END OF OPEN_TRAILS')
    W = ['b782 -- %s, by tools/b782_facts.py %s %s (%s); the papers` HEAD %s' % (what, kind, mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), pp8), '',
         '### No line of a paper printed. Each ledger appended at its end, its HEAD`s bytes a prefix of its new bytes; each line as part 3 writes it',
         '### (data/b782_texts.txt), part 3`s escaped quotation marks read as quotation marks; no dated line rewritten.', '',
         '## THE LINES (%d)' % len(lines)] + ['  %s at %s :%d' % (k, f, at[k]) for k, f, _l in lines]
    W += ['', '## THE ANCHORS (%d)' % len(an)] + ['  %s %s -- %s' % (x[0], 'AS NAMED' if x[1] else 'NOT AS NAMED', x[2]) for x in an]
    W += ['', '## THE CONTROLS'] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    op = sum(1 for v in s1.values() if v[0] == 'OPEN')
    verdict = ('### ### **%s: LINES %d (%s) ; ANCHORS %d OF %d ; THE ROSTER %d, OPEN %d, UNCHANGED ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
        'THE ANNOTATION' if kind == 'annot' else 'THE FACT ITEMS', len(lines), ' ; '.join('%s %s :%d' % (k, f, at[k]) for k, f, _l in lines),
        sum(1 for x in an if x[1]), len(an), len(s1), op, good, len(ctl), 'WRITTEN' if mode == 'write' else 'DRY'))
    W += ['', verdict]
    text = NL.join(W)
    print(text)
    if mode == 'dry' and '--lines' in sys.argv:
        for k, f, l in lines:
            print('\n## THE ADDED LINE %s, %s :%d\n%s' % (k, f, at[k], l))
    if good != len(ctl):
        LG.die('A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if mode != 'write':
        return 0
    if HM.count(text) or sum(text.lower().count(x.lower()) for x in I):
        LG.die('A HOST FORM OR AN IDENTIFIER IN THE BANK')
    stem = 'b782_annotation' if kind == 'annot' else 'b782_facts'
    bt, bj = os.path.join(D, stem + '.txt'), os.path.join(D, stem + '.json')
    for p in (bt, bj):
        if os.path.exists(p):
            LG.die('%s STANDS' % os.path.basename(p))
    for f in (OT, FI):
        if open(os.path.join(K.PP, f), 'rb').read() != heads[f].encode('utf-8'):
            LG.die('THE WORKING FILE %s IS NOT ITS HEAD BLOB' % f)
    back = {}
    for f in (OT, FI):
        if news[f] == heads[f]:
            continue
        with open(os.path.join(K.PP, f), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(news[f])
        back[f] = open(os.path.join(K.PP, f), 'rb').read() == news[f].encode('utf-8')
        print('READ BACK: %s %s' % (f, 'EQUAL' if back[f] else 'DIFFERS'))
    if not all(back.values()):
        sys.exit('### A LEDGER READ BACK DIFFERS')
    J = dict(act=ACT, kind=kind, at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), pp_head=LG.git('rev-parse', 'HEAD')[1].decode().strip(),
             ledgers=[dict(file=f, old_bytes=len(heads[f].encode('utf-8')), new_bytes=len(news[f].encode('utf-8')), sha=LG.sha(news[f])) for f in (OT, FI)],
             lines=[dict(key=k, file=f, line=at[k], text=l, sha256=LG.sha(l)) for k, f, l in lines],
             anchors=[dict(item=x[0], ok=x[1], what=x[2]) for x in an],
             roster=dict(orders=len(s1), open=op), controls=[dict(ok=ok, words=w) for ok, w in ctl], verdict=verdict)
    with open(bt, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(text + NL)
    with open(bj, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(json.dumps(J, ensure_ascii=False, indent=1) + NL)
    print('written %s in the papers` working copy ; data/%s.txt ; data/%s.json' % (' and '.join(sorted(back)), stem, stem))
    return 0


def readback(kind):
    stem = 'b782_annotation' if kind == 'annot' else 'b782_facts'
    J = json.load(open(os.path.join(D, stem + '.json'), encoding='utf-8'))
    out = os.path.join(D, stem + '_readback.txt')
    if os.path.exists(out):
        LG.die('%s STANDS' % os.path.basename(out))
    r = subprocess.run(['git', '-C', K.PP, 'ls-remote', 'origin', 'refs/heads/main'], capture_output=True, text=True)
    rm = r.stdout.split()[0] if r.returncode == 0 and r.stdout.strip() else None
    if not rm:
        LG.die('THE PAPERS` REMOTE MAIN NOT READ (ls-remote exit %d)' % r.returncode)
    head = LG.git('rev-parse', 'HEAD')[1].decode().strip()
    have = subprocess.run(['git', '-C', K.PP, 'cat-file', '-e', rm], capture_output=True).returncode == 0
    rows, ok = [], have
    for x in J['lines']:
        b = subprocess.run(['git', '-C', K.PP, 'show', '%s:%s' % (rm, x['file'])], capture_output=True) if have else None
        L = b.stdout.decode('utf-8').split(NL) if b is not None and b.returncode == 0 else []
        eq = 1 <= x['line'] <= len(L) and L[x['line'] - 1] == x['text'] and LG.sha(L[x['line'] - 1]) == x['sha256']
        ok = ok and eq
        rows.append('  %s at %s :%d in the blob at the remote`s main: %s (sha256 %s)' % (x['key'], x['file'], x['line'], 'EQUAL' if eq else 'NOT EQUAL',
                                                                                          x['sha256'][:16]))
    W = ['b782 -- THE LINES OF data/%s.json READ BACK AT THE PAPERS` REMOTE ((R392)(4)%s), by tools/b782_facts.py readback %s (%s)' % (
        stem, ' and (8)' if kind == 'facts' else '', kind, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())), '',
         '  the remote`s main %s (one ls-remote) ; the papers` HEAD %s ; equal %s ; the commit present in the clone %s' % (rm[:8], head[:8], rm == head, have)]
    W += rows
    W += ['', '### ### **READ BACK AT THE REMOTE: %d LINES, %s ; THE REMOTE`S MAIN %s%s.**' % (len(rows), 'EACH EQUAL' if ok else 'NOT ALL EQUAL', rm[:8],
                                                                                         ', THE PAPERS` HEAD' if rm == head else ', NOT THE PAPERS` HEAD')]
    text = NL.join(W)
    print(text)
    if HM.count(text):
        LG.die('A HOST FORM IN THE BANK')
    with open(out, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(text + NL)
    print('written data/%s_readback.txt' % stem)
    return 0 if ok else 3


def main(argv):
    if len(argv) >= 2 and argv[0] in ('annot', 'facts') and argv[1] in ('dry', 'write') and set(argv[2:]) <= {'--lines'}:
        return run(argv[0], argv[1])
    if len(argv) == 2 and argv[0] == 'readback' and argv[1] in ('annot', 'facts'):
        return readback(argv[1])
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
