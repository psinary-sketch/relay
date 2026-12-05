# -*- coding: utf-8 -*-
"""tools/b781_facts.py -- b781, (R391)(8) AND (4)(g), Component 5: THE FACT ITEMS [J1] TO [J3] OF PART 3'S BLOCK [F], AND THE SENTENCES OF
(4)(g) FOR THE OUTCOME READ, EACH ONE LINE OF OPEN_TRAILS AT THE EDITION OR THE ACT IT NAMES; ONE DATED LINE OF FINDINGS MARKED OBSERVED.

  dry <H-LADDER> <H-ONSET> [--lines]   compose every line in memory from the papers' HEAD and the relay's HEAD, read each anchor, run the
                                       controls, print (with --lines the added text); nothing written
  write <H-LADDER> <H-ONSET>           the same, then append to the papers' working files OPEN_TRAILS.md and FINDINGS.md (each its HEAD text
                                       with lines appended, its old bytes a prefix of its new), read them back, and bank data/b781_facts.txt
                                       and .json (mode x)
  <H-LADDER> is the seat's hand reading of H-LADDER (F1, F2, F3, F4, HELD or NOT-DECIDED) and <H-ONSET> of H-ONSET-FULL (the least listed
  window read negative, a number, NOT-HELD or NOT-DECIDED); each refused unless it equals the tool's reading in data/b781_ladder_reading.txt
  at the relay's HEAD, and H-LADDER refused where its verdicts at N = 240 and N = 480 differ. A reading NOT DECIDED composes no sentence
  ((4)(f): no sentence for a paper is entered from it).

WHAT IS COMPOSED (carried from tools/b780_facts.py under this act's name; its helpers read from tools/b779_ledgers.py as that tool committed
them):
  [F] (part 3 = data/b781_texts.txt :18-:21)  [J1] to [J3], each one line of OPEN_TRAILS at the edition or the act it names, its words as part 3
                 gives them: [J1] the next edition of day1/ONE_PAGE_PROOF_v3_1.md, the copy of record by REGISTRY; [J2] the next act that
                 computes; [J3] the navigator's seat.
  (4)(g)         the registration's sentence for the outcome read (data/b779_registrations.txt :66-:77 at the relay's HEAD, quoted as written):
                 F1 or F2: one line of FINDINGS and a fact item for the criterion paper (day1/ONE_PAGE_PROOF_v3_1.md); H-ONSET-FULL, either
                 reading: a fact item for the section The figure of Which Structure Confines the Zeros? (day1/Which_Structure_Confines_v3_1_0.md);
                 F3 or F4: no sentence (the table banked, the count law entered as not found in the closing); H-LADDER HELD: refused here, the
                 tool naming no edition of the Epstein paper (the act's reading is not that outcome).
No git write; nothing fetched; no paper's file edited; no line of a ledger above its end changed. Committed before its run.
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
import b781_worklist as K          # noqa: E402
import b781_keys as KT             # noqa: E402
import b779_ledgers as LG          # noqa: E402
import orders as O                 # noqa: E402
import rowid as RI                 # noqa: E402
import hostmask as HM              # noqa: E402

NL = '\n'
ACT = 'b781'
PART3, PART3_SHA = 'data/b781_texts.txt', 'ea62b74058b154ec'
REG, REG_SHA = 'data/b779_registrations.txt', '2e6c76ebabe75630'
READING = 'data/b781_ladder_reading.txt'
BANK_TXT, BANK_JSON = os.path.join(D, 'b781_facts.txt'), os.path.join(D, 'b781_facts.json')
OT, FI = 'OPEN_TRAILS.md', 'FINDINGS.md'
OPP = 'day1/ONE_PAGE_PROOF_v3_1.md'
WHICH = 'day1/Which_Structure_Confines_v3_1_0.md'
RECORD = {'d1-8': OPP, 'd1-3': WHICH}
F_MARK_LN, J_LNS = 18, (19, 20, 21)
J_FOR = {1: ('THE NEXT EDITION OF %s' % OPP, [OPP], 'THE NEXT EDITION OF %s:' % OPP),
         2: ('THE NEXT ACT THAT COMPUTES, AFTER b781', [], 'THE NEXT ACT THAT COMPUTES, AFTER THIS ONE:'),
         3: ('THE NAVIGATOR\'S SEAT', [], 'THE NAVIGATOR\'S SEAT:')}
# ### anchors read at the papers' HEAD: (item, path, line, phrase)
ANCHORS = (('[J1]', OPP, 15, 'A Lean archive of November 2026'), ('[J2]', OT, 20551, "part 3's [G5] as written"),
           ('[J2]', OT, 20503, "part 3's [F6] as written"), ('(4)(g)', WHICH, 86, '### The figure'))
# ### the relay's reads the items rest on: (item, relay file, line, phrase)
RELAY_READS = (('[J2]', 'data/b780_closing.txt', 485, '[G5] (OPEN_TRAILS :20551)'),
               ('[J2]', 'data/b780_closing.txt', 486, 'the three quantities and the search (R384)(9) names'),
               ('(4)(g)', REG, 44, '(F2) at Q0 at lambda^2 = 50, a count of 5 or fewer'),
               ('(4)(g)', REG, 75, 'Either to the section The figure of Which Structure Confines the Zeros?'))
SENT_AT = {'HELD': (67, 69), 'F1': (70, 70), 'F2': (70, 71), 'ONSET HELD': (73, 74), 'ONSET NOT HELD': (74, 75)}
SENT_RX = {'HELD': r'H-LADDER HELD at Q0 and zeta_K: "([^"]+)"', 'F1': r'F1: "([^"]+)"', 'F2': r'F2: "([^"]+)"',
           'ONSET HELD': r'H-ONSET-FULL HELD: "([^"]+)"', 'ONSET NOT HELD': r'NOT HELD: "([^"]+)"'}
BRACKET = '[the least listed window read negative]'
LAD_RX = re.compile(r'^  H-LADDER, by the tool(?:, at N = 240)?: (F1|F2|F3|F4|H-LADDER HELD|H-LADDER NOT DECIDED)\b')
LAD480_RX = re.compile(r'; at N = 480: (F1|F2|F3|F4|H-LADDER HELD|H-LADDER NOT DECIDED)\b')
ONS_RX = re.compile(r'^  H-ONSET-FULL, by the tool: H-ONSET-FULL (HELD|NOT HELD|NOT DECIDED)\b(?:.*?lambda\^2 = (\d+) \(at N = 240: (\w+) ; at N = 480: ([\w ]+)\))?')
ROW50_RX = re.compile(r'^  N (240|480) lambda\^2 50 \| hypothesis .*? \| Q0 (\d+|UNDECIDED|NOT RUN) \| zeta_K (\d+|UNDECIDED|NOT RUN) \|')


def rhead(p):
    """a relay file at the relay's HEAD, refused unless its working file is the same bytes"""
    r = subprocess.run(['git', '-C', RELAY, 'show', 'HEAD:%s' % p], capture_output=True)
    if r.returncode != 0:
        LG.die('relay %s NOT AT THE RELAY`S HEAD' % p)
    w = open(os.path.join(RELAY, *p.split('/')), 'rb').read()
    if w.replace(b'\r', b'') != r.stdout.replace(b'\r', b''):
        LG.die('relay %s: ITS WORKING FILE IS NOT ITS BLOB AT THE RELAY`S HEAD' % p)
    return r.stdout


def j_line(k, ln, words):
    return 'A FACT ITEM FOR %s, entered at b781 under `(R391)`(8), part 3\'s [J%d] as written (relay `data/b781_texts.txt` :%d): %s' % (
        J_FOR[k][0], k, ln, words)


def screened(text):
    import card as C
    sc = C.screens()
    fl = C.screen_lines(text.split(NL), sc)
    return sum(len(v) for v in fl.values()), sc['word_read']


def record_of(reg):
    """{ID: path}: the latest row update naming the ID (b777's reader), or the ID's own row where no update names it"""
    last, own = {}, {}
    for l in reg.split(NL):
        c = LG.cells(l)
        if len(c) == 7 and c[0].startswith('`REGISTRY.md:'):
            mm = LG.PATH_RX.search(c[4])
            if mm:
                last[c[1]] = mm.group(1)
        elif len(c) >= 3 and c[0] in RECORD and c[0] not in own:
            mm = LG.PATH_RX.search(c[2])
            if mm:
                own[c[0]] = mm.group(1)
    return {i: last.get(i, own.get(i)) for i in RECORD}, {i: ('ROW UPDATE' if i in last else 'ITS ROW') for i in RECORD}


def parse_reading(text):
    """(H-LADDER at N = 240, at N = 480 or None, H-ONSET word, its window or None, at N = 240, at N = 480, {N: (Q0, zeta_K) at 50})"""
    lad = l480 = ons = win = a240 = a480 = None
    row50 = {}
    for l in text.split(NL):
        m = LAD_RX.match(l)
        if m:
            lad = m.group(1)
            m2 = LAD480_RX.search(l)
            l480 = m2.group(1) if m2 else None
        m = ONS_RX.match(l)
        if m:
            ons, win, a240, a480 = m.group(1), (int(m.group(2)) if m.group(2) else None), m.group(3), m.group(4)
        m = ROW50_RX.match(l)
        if m:
            row50[int(m.group(1))] = (m.group(2), m.group(3))
    return lad, l480, ons, win, a240, a480, row50


def run(mode, hand_lad, hand_ons):
    ctl = []

    def case(ok, words):
        ctl.append((bool(ok), words))

    case(os.path.normcase(os.path.abspath(K.PP)) == os.path.normcase(os.path.abspath(LG.K.PP)), 'the papers` place this act`s worklist names is '
         'the one the carried helpers read')
    # ### part 3
    p3b = rhead(PART3)
    case(LG.sha(p3b).startswith(PART3_SHA) and b'\r' not in p3b, 'part 3 at its delivered bytes (sha256 opening %s)' % PART3_SHA)
    P3 = p3b.decode('utf-8').split(NL)
    JW = {}
    for k, ln in zip((1, 2, 3), J_LNS):
        m = re.match(r'^\[J%d\] (.+)$' % k, P3[ln - 1])
        JW[k] = m.group(1) if m else None
    case(all(JW.values()) and P3[F_MARK_LN - 1].startswith('---- [F] THE FACT ITEMS'), 'the three fact items at part 3 :%d-:%d, [J1] to [J3] '
         'in order, under the block`s head at :%d' % (J_LNS[0], J_LNS[-1], F_MARK_LN))
    case(not re.match(r'^\[J%d\] (.+)$' % 2, P3[J_LNS[0] - 1]), 'PLANTED: [J2]`s needle at [J1]`s line refused')
    case(all(JW[k] and JW[k].startswith(J_FOR[k][2]) for k in J_FOR), 'each fact item opens with the edition or act it names: %s' % ' ; '.join(
        '[J%d] %s' % (k, J_FOR[k][2]) for k in J_FOR))
    # ### the registration and the tool's reading, at the relay's HEAD
    rgb = rhead(REG)
    case(LG.sha(rgb).startswith(REG_SHA), 'the registration at its committed bytes (sha256 opening %s, relay e5295927)' % REG_SHA)
    RG = rgb.decode('utf-8').split(NL)
    S = {}
    for key, (a, b) in SENT_AT.items():
        m = re.search(SENT_RX[key], ' '.join(RG[a - 1:b]))
        S[key] = m.group(1) if m else None
    case(all(S.values()), 'the registration`s sentences read at their lines: %s' % ' ; '.join('%s :%d-:%d' % (k, a, b) for k, (a, b) in SENT_AT.items()))
    case(S['ONSET HELD'] and S['ONSET HELD'].count(BRACKET) == 1, 'the onset sentence holds its bracket once')
    rtext = rhead(READING).decode('utf-8')
    lad, l480, ons, win, a240, a480, row50 = parse_reading(rtext)
    case(lad is not None and ons is not None, 'the tool`s reading read: H-LADDER at N = 240 %s, at N = 480 %s ; H-ONSET-FULL %s, window %s (at N = 240 '
         '%s ; at N = 480 %s)' % (lad, l480, ons, win, a240, a480))
    want_lad = {'HELD': 'H-LADDER HELD', 'NOT-DECIDED': 'H-LADDER NOT DECIDED'}.get(hand_lad, hand_lad)
    case(hand_lad in ('F1', 'F2', 'F3', 'F4', 'HELD', 'NOT-DECIDED') and want_lad == lad, 'THE SEAT`S HAND READING OF H-LADDER %s EQUALS THE '
         'TOOL`S %s' % (hand_lad, lad))
    case(l480 is None or l480 == lad, 'THE VERDICT OF H-LADDER THE SAME AT N = 240 AND N = 480: %s and %s' % (lad, l480))
    want_ons = {'NOT-HELD': ('NOT HELD', None), 'NOT-DECIDED': ('NOT DECIDED', None)}.get(
        hand_ons, ('HELD', int(hand_ons)) if hand_ons.isdigit() else ('?', None))
    case(want_ons == (ons, win), 'THE SEAT`S HAND READING OF H-ONSET-FULL %s EQUALS THE TOOL`S %s %s' % (hand_ons, ons, win))
    pl = parse_reading('  H-LADDER, by the tool, at N = 240: F1 ; at N = 480: F1 ; x\n  H-ONSET-FULL, by the tool: H-ONSET-FULL NOT HELD: x')
    case(pl[0] == 'F1' and pl[2] == 'NOT HELD' and pl[0] != want_lad, 'PLANTED: a reading of F1 and NOT HELD parsed as such and not the seat`s')
    if lad == 'H-LADDER HELD':
        LG.die('H-LADDER HELD: THIS TOOL NAMES NO EDITION OF THE EPSTEIN PAPER -- NOTHING COMPOSED')
    if lad not in ('F1', 'F2', 'F3', 'F4', 'H-LADDER NOT DECIDED'):
        LG.die('H-LADDER READ %s: NOT A READING OF THE REGISTRATION -- NOTHING COMPOSED' % lad)
    case(240 in row50 and row50[240][0].isdigit(), 'the count at lambda^2 = 50 read from the reading`s rows: %s' % ' ; '.join(
        'N %d Q0 %s zeta_K %s' % (n, q, k) for n, (q, k) in sorted(row50.items())))

    # ### OPEN_TRAILS and FINDINGS at HEAD and their working files
    pp8 = LG.git('rev-parse', '--short=8', 'HEAD')[1].decode().strip()
    heads = {}
    for f in (OT, FI):
        h = LG.at_head(f)
        if h is None or not h.endswith(NL) or '\r' in h:
            LG.die('%s NOT READ AT HEAD, OR NOT ENDING WITH A NEWLINE, OR WITH A CARRIAGE RETURN' % f)
        case(open(os.path.join(K.PP, f), 'rb').read() == h.encode('utf-8'), '%s: its working file its blob at the papers` HEAD %s' % (f, pp8))
        heads[f] = h
    OL = heads[OT].split(NL)
    r0 = dict(O.read(OL))

    # ### the editions, at HEAD
    texts = {p: LG.at_head(p) for p in sorted(RECORD.values()) + ['REGISTRY.md']}
    case(all(texts[p] is not None for p in RECORD.values()), 'every file a line names stands at HEAD: %d files' % len(RECORD))
    rec, how = record_of(texts['REGISTRY.md'])
    case(all(rec[i] == p for i, p in RECORD.items()), 'EACH EDITION A LINE NAMES IS ITS ROW`S COPY OF RECORD: %s' % ' ; '.join(
        '%s %s by %s' % (i, 'AS NAMED' if rec[i] == p else 'READS ' + str(rec[i]), how[i]) for i, p in RECORD.items()))
    case(rec['d1-8'] != 'day1/ONE_PAGE_PROOF_v3_0.md' and rec['d1-3'] != 'day1/Which_Structure_Confines_v3_0_0.md',
         'PLANTED: the editions before the copies of record are not them (d1-8 v3.0, d1-3 v3.0.0)')
    ttl = {OPP: LG.title_of(texts[OPP]) or '', WHICH: LG.title_of(texts[WHICH]) or ''}
    case('Weil positivity is equivalent to the Riemann Hypothesis' in ttl[OPP] and 'Which Structure Confines' in ttl[WHICH],
         'each named edition`s title holds its words: %s ; %s' % (ttl[OPP][:70], ttl[WHICH][:70]))
    an = []
    for k, p, ln, ph in ANCHORS:
        L = (heads[p] if p in heads else texts[p]).split(NL)
        an.append((k, 1 <= ln <= len(L) and ph in L[ln - 1], '%s :%d %s' % (p.split('/')[-1], ln, ph)))
    for k, p, ln, ph in RELAY_READS:
        L = rhead(p).decode('utf-8').split(NL)
        an.append((k, 1 <= ln <= len(L) and ph in L[ln - 1], 'relay %s :%d %s' % (p, ln, ph)))
    case(all(x[1] for x in an), 'EACH ANCHOR READ AT ITS LINE: %d of %d%s' % (sum(1 for x in an if x[1]), len(an), (' ; NOT ' + '; '.join(
        '%s %s' % (x[0], x[2]) for x in an if not x[1])) if not all(x[1] for x in an) else ''))
    case('A Lean archive of November 2026' not in texts[OPP].split(NL)[13] and '### The figure' not in texts[WHICH].split(NL)[84],
         'PLANTED: the anchors a line off refused (%s :14, %s :85)' % (OPP.split('/')[-1], WHICH.split('/')[-1]))

    # ### the lines
    today = time.strftime('%Y-%m-%d', time.gmtime())
    n_ot, n_fi = len(OL) - 1, len(heads[FI].split(NL)) - 1
    q240, q480 = row50.get(240, ('NOT RUN', ''))[0], row50.get(480, ('NOT RUN', ''))[0]
    obs = ('Q0`s count of eigenvalues read positive beyond their bound and below 10^-2 at lambda^2 = 50, the two sectors together, %s at N = 240 '
           'and %s at N = 480' % (q240, q480)).replace('`', "'")
    g_lines, fi_lines = [], []
    if lad in ('F1', 'F2'):
        a, b = SENT_AT[lad]
        g_lines.append(('(4)(g) %s' % lad, 'A FACT ITEM FOR THE NEXT EDITION OF %s, entered at b781 under `(R391)`(4)(g), the registration\'s sentence '
                        'for %s as written (relay `data/b779_registrations.txt` :%d-:%d), on the reading banked (relay `data/b781_ladder_reading.txt`): '
                        '"%s" Observed: %s (the bar of %s at relay `data/b779_registrations.txt` :%d).' % (
                            OPP, lad, a, b, S[lad], obs, lad, 43 if lad == 'F1' else 44)))
        fi_lines.append(('FINDINGS', '**Dated addition (%s, b781, `(R391)`(4)(g)) — THE WEIL FORM OF THE EPSTEIN CONTROL ON A WINDOW, COMPUTED: %s, '
                         'OBSERVED.** The registration b779 committed alone (relay `data/b779_registrations.txt`, relay `e5295927`) computed at b781 by '
                         'tools/b781_ladder.py, its controls C1 to C3 read AS WANTED before any figure of the control (relay `data/b781_ladder_controls.txt`), '
                         'and read by its bar %s: "%s" Observed: %s, on the family of 2N + 1 cosines and sines of the window, each eigenvalue read '
                         'in balls (relay `data/b781_ladder.txt`, `data/b781_ladder_reading.txt`). A count on a finite family, marked observed; no '
                         'statement about the zeros of ζ or of any L-function.' % (today, lad, lad, S[lad], obs)))
    sent = None
    if ons in ('HELD', 'NOT HELD'):
        if ons == 'HELD':
            sent = S['ONSET HELD'].replace(BRACKET, str(win))
            a, b = SENT_AT['ONSET HELD']
        else:
            sent = S['ONSET NOT HELD']
            a, b = SENT_AT['ONSET NOT HELD']
        g_lines.append(('(4)(g) H-ONSET-FULL', 'A FACT ITEM FOR THE NEXT EDITION OF %s, ITS SECTION The figure (:86), entered at b781 under `(R391)`(4)(g), '
                        'the registration\'s sentence for H-ONSET-FULL %s as written (relay `data/b779_registrations.txt` :%d-:%d)%s: "%s" The reading: '
                        'relay `data/b781_ladder_reading.txt` (the least listed window read negative beyond its bound at N = 240: %s ; at N = 480: %s).' % (
                            WHICH, ons, a, b, ', the least listed window read negative set in its bracket' if ons == 'HELD' else '', sent, a240, a480)))
    ot_head = ('**Dated head, %s, b781, `(R391)`(8) and (4)(g): its lines for OPEN_TRAILS**, appended at the end of the file (its last line :%d), '
               'so that no line before them moves: part 3\'s [J1] to [J3], each one line at the edition or the act it names, its words as part 3 '
               'gives them, and the fact items of (4)(g) for the outcome read, each with the registration\'s sentence as written (relay '
               '`data/b781_facts.txt`).' % (today, n_ot))
    j_lines = [('[J%d]' % k, j_line(k, ln, JW[k])) for k, ln in zip((1, 2, 3), J_LNS)]
    added = [('head', ot_head)] + j_lines + g_lines
    ot_new = heads[OT] + NL + (NL + NL).join(l for _k, l in added) + NL
    fi_new = heads[FI] + NL + (NL + NL).join(l for _k, l in fi_lines) + NL if fi_lines else heads[FI]
    NLs = ot_new.split(NL)
    at = {k: n_ot + 2 + 2 * j for j, (k, _l) in enumerate(added)}
    case(all(NLs[at[k] - 1] == l for k, l in added), 'each added line at its place in OPEN_TRAILS, after a blank line (:%d to :%d)' % (
        n_ot + 2, n_ot + 2 * len(added)))
    fat = {k: n_fi + 2 + 2 * j for j, (k, _l) in enumerate(fi_lines)}
    case(all(fi_new.split(NL)[fat[k] - 1] == l for k, l in fi_lines), 'each added line at its place in FINDINGS: %d' % len(fi_lines))
    case(all(j_line(k, J_LNS[k - 1], JW[k]).endswith(P3[J_LNS[k - 1] - 1][len('[J%d] ' % k):]) for k in J_FOR), 'each [J] line ends with part 3`s '
         'line as written')
    case(all(('"%s"' % S[lad]) in l for _k, l in g_lines[:1] + fi_lines) if lad in ('F1', 'F2') else True, 'the sentence for %s quoted whole in its '
         'fact item and its FINDINGS line' % lad)
    case((sent is None and not any(k == '(4)(g) H-ONSET-FULL' for k, _l in g_lines)) or (('"%s"' % sent) in g_lines[-1][1] and BRACKET not in ot_new),
         'the onset sentence quoted whole, its bracket filled, or none composed for a reading NOT DECIDED')
    r1 = dict(O.read(NLs))
    s0 = {n: (o['status'], o['decided_at'], o['entry']) for n, o in r0.items()}
    s1 = {n: (o['status'], o['decided_at'], o['entry']) for n, o in r1.items()}
    case(s1 == s0, 'THE ROSTER UNCHANGED: %d orders, %d OPEN at HEAD and composed, every status and deciding line the same' % (
        len(s0), sum(1 for v in s0.values() if v[0] == 'OPEN')))
    new_names = set(O.NAME.findall(ot_new[len(heads[OT]):])) - set(O.NAME.findall(heads[OT]))
    case(not new_names, 'no order name new to OPEN_TRAILS in the added lines%s' % ((' ; NEW ' + ' '.join(sorted(new_names))) if new_names else ''))

    # ### the ledgers: prefix, identifiers, backticks, possessives, row IDs, host forms, screens
    I = KT.ids()
    for f, new in ((OT, ot_new), (FI, fi_new)):
        head = heads[f]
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
        sn, wr = screened(add)
        case(sn == 0 and wr == 'READ', '%s: the card`s screens over the added lines %d ; the [Q] word %s' % (f, sn, wr))
        twice = [l for l in add.split(NL) if len(l) > 40 and (new.count(l) != 1 or head.count(l) != 0)]
        case(not twice, '%s: each added line entered one time and absent at HEAD%s' % (f, (' ; NOT ' + str(len(twice))) if twice else ''))
    pnamed = set(re.findall(r'(?<![\w/])((?:day1|phase1\.5|phase2)/[^\s`(),]+\.md)', ot_new[len(heads[OT]):] + fi_new[len(heads[FI]):]))
    case(pnamed and pnamed <= set(RECORD.values()), 'every paper file the added lines name, bare or in backticks, is a copy of record the '
         'controls read: %d' % len(pnamed))
    case(I and len(I) >= 4, 'the identifiers read: %d (never printed)' % len(I))

    # ### the record
    good = sum(1 for ok, _w in ctl if ok)
    W = ['b781 -- (R391)(8) AND (4)(g): THE FACT ITEMS [J1] TO [J3] OF PART 3`S BLOCK [F] AND THE SENTENCES FOR THE OUTCOME READ, by '
         'tools/b781_facts.py %s %s %s (%s); the papers` HEAD %s' % (mode, hand_lad, hand_ons, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), pp8), '',
         '### No line of a paper printed. OPEN_TRAILS and FINDINGS appended at their ends, each HEAD`s bytes a prefix of its new bytes. Each fact',
         '### item of [F] entered as part 3 writes it; each sentence of (4)(g) as the registration writes it, on the seat`s hand reading equal to',
         '### the tool`s.', '', '## THE READING: H-LADDER %s (at N = 240 %s ; at N = 480 %s) ; H-ONSET-FULL %s %s (at N = 240 %s ; at N = 480 %s)' % (
             hand_lad, lad, l480, ons, win, a240, a480), '',
         '## THE LINES: OPEN_TRAILS %d (the head 1, [F] %d, (4)(g) %d) ; FINDINGS %d' % (len(added), len(j_lines), len(g_lines), len(fi_lines))]
    W += ['  %s at OPEN_TRAILS :%d' % (k, at[k]) for k, _l in j_lines + g_lines] + ['  %s at FINDINGS :%d' % (k, fat[k]) for k, _l in fi_lines]
    W += ['', '## THE COPIES OF RECORD (%d)' % len(RECORD)] + ['  %s %s, by %s' % (i, p, how[i]) for i, p in RECORD.items()]
    W += ['', '## THE ANCHORS (%d)' % len(an)] + ['  %s %s -- %s' % (x[0], 'AS NAMED' if x[1] else 'NOT AS NAMED', x[2]) for x in an]
    W += ['', '## THE CONTROLS'] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    op = sum(1 for v in s1.values() if v[0] == 'OPEN')
    verdict = ('### ### **[F] AND (4)(g): FACT ITEMS %d ([J1] TO [J3] AND %d OF (4)(g)), EACH AT THE EDITION OR THE ACT IT NAMES ; FINDINGS %d ; THE '
               'READING H-LADDER %s, H-ONSET-FULL %s %s ; COPIES OF RECORD %d ; ANCHORS %d OF %d ; THE ROSTER %d, OPEN %d, UNCHANGED ; CONTROLS %d OF '
               '%d AS WANTED ; %s.**' % (len(j_lines) + len(g_lines), len(g_lines), len(fi_lines), lad, ons, win if win else '', len(RECORD),
                                         sum(1 for x in an if x[1]), len(an), len(s1), op, good, len(ctl), 'WRITTEN' if mode == 'write' else 'DRY'))
    W += ['', verdict]
    text = NL.join(W)
    print(text)
    if mode == 'dry' and '--lines' in sys.argv:
        print('\n## THE ADDED TEXT, OPEN_TRAILS')
        print(ot_new[len(heads[OT]):])
        print('## THE ADDED TEXT, FINDINGS')
        print(fi_new[len(heads[FI]):])
    if good != len(ctl):
        LG.die('A CONTROL NOT AS WANTED')
    if mode != 'write':
        return 0
    if HM.count(text) or sum(text.lower().count(x.lower()) for x in I):
        LG.die('A HOST FORM OR AN IDENTIFIER IN THE BANK')
    for p in (BANK_TXT, BANK_JSON):
        if os.path.exists(p):
            LG.die('%s STANDS' % os.path.basename(p))
    for f in (OT, FI):
        if open(os.path.join(K.PP, f), 'rb').read() != heads[f].encode('utf-8'):
            LG.die('THE WORKING FILE %s IS NOT ITS HEAD BLOB' % f)
    back = {}
    for f, new in ((OT, ot_new), (FI, fi_new)):
        if new == heads[f]:
            back[f] = True
            continue
        with open(os.path.join(K.PP, f), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(new)
        back[f] = open(os.path.join(K.PP, f), 'rb').read() == new.encode('utf-8')
        print('READ BACK: %s %s' % (f, 'EQUAL' if back[f] else 'DIFFERS'))
    if not all(back.values()):
        sys.exit('### A LEDGER READ BACK DIFFERS')
    J = dict(act=ACT, at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), pp_head=LG.git('rev-parse', 'HEAD')[1].decode().strip(),
             reading=dict(h_ladder=lad, h_ladder_480=l480, h_onset=ons, window=win, at_240=a240, at_480=a480, row50={str(k): v for k, v in row50.items()},
                          hand=[hand_lad, hand_ons]),
             ledgers=[dict(file=f, old_bytes=len(heads[f].encode('utf-8')), new_bytes=len(n.encode('utf-8')), sha=LG.sha(n)) for f, n in ((OT, ot_new), (FI, fi_new))],
             head_line=at['head'], fact_items=[dict(key=k, line=at[k], text=l, sha256=LG.sha(l)) for k, l in j_lines + g_lines],
             findings=[dict(key=k, line=fat[k], text=l, sha256=LG.sha(l)) for k, l in fi_lines],
             records={i: dict(path=p, by=how[i]) for i, p in RECORD.items()},
             anchors=[dict(item=x[0], ok=x[1], what=x[2]) for x in an],
             roster=dict(orders=len(s1), open=op), controls=[dict(ok=ok, words=w) for ok, w in ctl], verdict=verdict)
    with open(BANK_TXT, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(text + NL)
    with open(BANK_JSON, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(json.dumps(J, ensure_ascii=False, indent=1) + NL)
    print('written OPEN_TRAILS.md and FINDINGS.md in the papers` working copy ; data/b781_facts.txt ; data/b781_facts.json')
    return 0


def main(argv):
    if len(argv) >= 3 and argv[0] in ('dry', 'write') and argv[1:] and set(argv[3:]) <= {'--lines'}:
        return run(argv[0], argv[1], argv[2])
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
