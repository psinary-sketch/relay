# -*- coding: utf-8 -*-
"""tools/b778_facts.py -- b778, (R388)(8) and (6)(c), Component 4: THE FACT ITEMS [F1] TO [F7] OF PART 3'S BLOCK [F], AND THE FIVE ITEMS THE
AUTHOR'S WORDS ON QUESTIONS 1 AND 2 CARRY, EACH ONE LINE OF OPEN_TRAILS.

  dry [--lines]  compose every line in memory from the papers' HEAD, read each anchor, run the controls, print (with --lines the added
                 text); nothing written
  write          the same, then append to the papers' working file OPEN_TRAILS.md (its HEAD text with lines appended, its old bytes a
                 prefix of its new), read it back, and bank data/b778_facts.txt and .json (mode x)

WHAT IS COMPOSED (part 3 of (R388) = data/b778_texts.txt; carried from tools/b777_orders.py's fact-item routes, its orders and REGISTRY
routes dropped, part 3's [O] having been served at Component 2 by tools/b778_ledgers.py):
  [F] (:34-:41)  [F1] to [F7], each one line of OPEN_TRAILS at the edition it names, its words as part 3 gives them (each opens "FACT ITEM,");
                 each edition named by a file the copy of record by REGISTRY's row updates (the latest block naming the row's ID). [F5]
                 names every paper at its next edition and [F6] the act that computes and banks: no file.
  THE AUTHOR'S WORDS ON QUESTIONS 1 AND 2 (data/b778_author_words_preseal.txt :10, :14; the typed word :17 and the wording it names :21-:23;
                 each question's option in data/b778_put_<n>.json): five items, one line of OPEN_TRAILS each, as the options say: question
                 1's two for Paths' next edition; question 2's two for the Residue's and "the claim in Paths' row T4 one more for Paths' next
                 edition". Each item as the question put it and the seat's read gives it (data/b778_gate_read_<KEY>.txt), each line of an
                 edition it cites read at its anchor. The items for R1, the heading of section 8, the lead-in, Paths' T4 and the Residue's
                 line 97 quote the author's wording from the bank, each string read there and set beside the tool's byte for byte.

The lines of (6)(a) for v7.0 and the lines for the author's read are the closing's and take no line here. No git write; nothing fetched; no
paper's file edited; no line of a ledger above its end changed. Committed before its run.
"""
import json
import os
import re
import sys
import time

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b778_worklist as K          # noqa: E402
import b778_keys as KT             # noqa: E402
import b778_ledgers as LG          # noqa: E402
import orders as O                 # noqa: E402
import rowid as RI                 # noqa: E402
import hostmask as HM              # noqa: E402

NL = '\n'
ACT, DATE = 'b778', '2026-12-04'
PART3, PART3_SHA = 'data/b778_texts.txt', '5349327a96eb8f19'
WORDS_W, WORDS_P = 'data/b778_author_words.txt', 'data/b778_author_words_preseal.txt'
BANK_TXT, BANK_JSON = os.path.join(D, 'b778_facts.txt'), os.path.join(D, 'b778_facts.json')
OT = 'OPEN_TRAILS.md'

PA = 'phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_3.md'
RS = 'phase1.5/proofs/THE_RESIDUE_OF_RH_v2_3.md'
BK = 'day1/A_Place_to_Stand_v6_1.md'
SMC = 'day1/Seven_Mechanism_Classes_v4_0.md'
WSC = 'day1/Which_Structure_Confines_v3_0_0.md'
TIE = 'day1/Third_Identity_Element_v3_0.md'
BAL = 'phase1.5/spectral/BALANCE_AND_POSITIVITY_v1_0_0.md'
# ### THE COPY OF RECORD, the latest row update naming each ID (REGISTRY at the papers' 826eecc7, read by scratch ppgrep778.py); read again
RECORD = {'1.5a-5': PA, '1.5a-8': RS, 'd1-1': BK, 'd1-5': SMC, 'd1-3': WSC, 'd1-6': TIE, '1.5c-16': BAL}
F_MARK_LN, F_LNS = 34, tuple(range(35, 42))

# ### [F]: the edition each names, the files the controls read at HEAD, and the subject its words open with
F_FOR = {1: ('THE NEXT EDITION OF %s' % BAL, [BAL], 'Balance and Positivity'),
         2: ('THE NEXT EDITION OF %s' % SMC, [SMC], 'The Seven Mechanism Classes of ξ(s)'),
         3: ('THE NEXT EDITION OF %s' % WSC, [WSC], 'Which Structure Confines'),
         4: ('THE NEXT EDITION OF %s' % TIE, [TIE], 'The Third Identity Element of Arithmetic'),
         5: ('THE NEXT EDITION OF EVERY PAPER', [], 'every paper at its next edition'),
         6: ('THE ACT THAT COMPUTES AND BANKS', [], 'the act that computes and banks'),
         7: ('THE NEXT EDITION OF %s (v7.0)' % BK, [BK], 'A Place to Stand')}

# ### the author's words, each line as the bank holds it (1-based), and the wording quoted from :21-:23
ANSWERS = {10: '"Paths" = "Enter, items carried (Recommended)"', 14: '"Residue" = "Enter, items carried (Recommended)"'}
TYPED_LN = 17
TYPED = ('choose option 3 and type: "Enter, items carried; the fact items for R1, the heading of section 8, the lead-in and Paths\' T4 take the '
         'navigator\'s wording of 4 December 13:10."')
WORDING = {21: ('Residue, the summary\'s lead-in and the Claim cell of row R1, and Paths\' row T4: ',
                'The spectrum of the squares, the inequality on a range and the Hypothesis from a zero-acting pairing, in one statement'),
           22: ('Residue, the heading of section 8: ',
                'The spectrum of the squares, the inequality on a range and the Hypothesis in one compiled statement'),
           23: ('Residue, line 97: ', 'treats simplicity as a statement beside the Hypothesis')}
W1, W2, W3 = WORDING[21][1], WORDING[22][1], WORDING[23][1]
OPT1 = 'Each of the two items becomes one fact item for the paper\'s next edition, one line of OPEN_TRAILS each'
OPT2 = ('Each of the two items becomes one fact item for this paper\'s next edition, one line of OPEN_TRAILS each, and the claim in Paths\' '
        'row T4 one more for Paths\' next edition')

# ### THE FIVE ITEMS: (key, question, words-bank cite, the item as named, read-bank line, its needle there, target, files, title, words,
# ### anchors). An anchor: (path, line, phrase) the phrase in that line; ('row', path, label, token, line) the one table row of that label
# ### holding the token, at that line; ('bank', key, line, phrase) the phrase at that line of the seat's read bank
W_PC = ("the body names a tradition with no reference line: Jacobi and Riemann at :37 and in the prior-work paragraph at :229, and Dirichlet "
        "at :49, where Selberg and Bombieri beside him have their lines; the tool of (7) prints the first by its matcher version 2, and the "
        "seat's read gives the other two. At the next edition each takes a reference line or a named carrier")
W_PF = ("the heading of section 1 (:17), Three lists, kept apart, is a count that does not say what the lists are, the shape the author's "
        "ruling on headings bars (relay `data/b778_author_words.txt` :4; part 3's [F5]). At the next edition it names them: the mechanism "
        "classes, the derivation paths and the compiled statements, the section's three lead-ins (:21, :23 and :25)")
W_RB = ("row R1's claim (:234) names the statement's first member a pairing on the squares, and the summary's lead-in (:31) and the heading "
        "of section 8 (:140) name it the pairing, where the first conclusion of `residue_irreducible` is that the spectrum of the squares does "
        "not contain the real part of every zero, as the paper itself says at :31 and :144. At the next edition, in the author's wording, the "
        "lead-in and R1's Claim "
        "cell read \"%s\", and the heading of section 8 reads \"%s\"" % (W1, W2))
W_PT = ("row T4 (:277) claims \"a pairing on the squares, the inequality on a range and the Hypothesis from a zero-acting pairing, in one "
        "statement\" for `residue_irreducible`, whose first conclusion is that the spectrum of squares does not realize the zeros, as this "
        "paper's row N4 (:264) and its :161 state the member; the seat's read of this paper's gate passed the row (relay "
        "`data/b778_defects.txt` (j)). At the next edition, in the author's wording, the Claim cell reads \"%s\"" % W1)
W_RE = ("the pointer at :97 says that Paths to the Critical Line treats simplicity as a second boundary, the words of Paths' heading of "
        "section 8 before key P13-02 re-cut it; Paths v1.3 heads its section 8 (:193) Simplicity of the zeros as a statement beside the "
        "Hypothesis. At the next edition, in the author's wording, the pointer reads that Paths \"%s\"" % W3)
GATE = (
    ('PATHS', 1, ':10', 'its item (c)-1', 37, 'ITEM (c)-1', 'THE NEXT EDITION OF %s' % PA, [PA], 'Paths to the Critical Line', W_PC,
     [(PA, 37, 'Jacobi and Riemann'), (PA, 229, "Riemann's and Jacobi's"), (PA, 49, 'Dirichlet, Selberg, Bombieri')]),
    ('PATHS', 1, ':10', 'its item (f)-1', 95, 'ITEM (f)-1', 'THE NEXT EDITION OF %s' % PA, [PA], 'Paths to the Critical Line', W_PF,
     [(PA, 17, '## 1. Three lists, kept apart'), (PA, 21, '**The mechanism classes.**'), (PA, 23, '**The derivation paths.**'),
      (PA, 25, '**The compiled statements.**')]),
    ('RES', 2, ':14, with the typed word and the wording it names beside it (:17, :21 and :22)', 'its item (b)-1', 28, 'ITEM (b)-1',
     'THE NEXT EDITION OF %s' % RS, [RS], 'The Residue of the Riemann Hypothesis', W_RB,
     [('row', RS, 'R1', 'residue_irreducible', 234), (RS, 31, '**The pairing, the inequality on a range and the Hypothesis in one statement.**'),
      (RS, 140, '## 8. The pairing, the inequality on a range and the Hypothesis in one compiled statement'),
      (RS, 144, 'the spectrum of the squares does not contain the real part of every zero')]),
    ('RES', 2, ':14, with the typed word and the wording it names beside it (:17 and :21)', 'the claim in Paths\' row T4', 39,
     'THE SAME CLAIM IN PATHS v1.3, INSIDE', 'THE NEXT EDITION OF %s' % PA, [PA], 'Paths to the Critical Line', W_PT,
     [('row', PA, 'T4', 'residue_irreducible', 277),
      (PA, 277, 'a pairing on the squares, the inequality on a range and the Hypothesis from a zero-acting pairing, in one statement'),
      ('row', PA, 'N4', 'certifiedInput_not_zeroRealizing', 264), (PA, 264, 'the spectrum of squares does not realize the zeros'),
      (PA, 161, 'spectrum of squares does not realize the zeros')]),
    ('RES', 2, ':14, with the typed word and the wording it names beside it (:17 and :23)', 'its item (e)-1', 89, 'ITEM (e)-1',
     'THE NEXT EDITION OF %s' % RS, [RS], 'The Residue of the Riemann Hypothesis', W_RE,
     [(RS, 97, 'treats simplicity as a second boundary'), (PA, 193, '## 8. Simplicity of the zeros as a statement beside the Hypothesis')]))


def f_line(k, ln, words):
    return ('A FACT ITEM FOR %s, entered at b778 under `(R388)`(8), part 3\'s [F%d] as written (relay `data/b778_texts.txt` :%d): %s' % (
        F_FOR[k][0], k, ln, words))


def g_line(g):
    key, q, wcite, item, rln, _needle, target, _files, title, words, _a = g
    return ('A FACT ITEM FOR %s, entered at b778 under `(R388)`(6)(c), the author\'s word on question %d (relay `%s` %s), %s as the question '
            'put it (relay `data/b778_put_%d.json`) and the seat\'s read gives it (relay `data/b778_gate_read_%s.txt` :%d): FACT ITEM, %s: '
            '%s.' % (target, q, WORDS_P, wcite, item, q, key, rln, title, words))


def anchor_ok(a, texts, rb):
    if a[0] == 'bank':
        _b, key, ln, ph = a
        return 1 <= ln <= len(rb[key]) and ph in rb[key][ln - 1], 'the seat`s read bank %s :%d %s' % (key, ln, ph.replace('`', "'"))
    if a[0] == 'row':
        _r, p, lab, tok, ln = a
        L = texts[p].split(NL)
        rows = [i for i, l in enumerate(L, 1) if l.startswith('|') and LG.cells(l)[:1] == [lab] and tok in l]
        return rows == [ln], '%s row %s at %s' % (p.split('/')[-1], lab, rows)
    p, ln, ph = a
    L = texts[p].split(NL)
    return 1 <= ln <= len(L) and ph in L[ln - 1], '%s :%d %s' % (p.split('/')[-1], ln, ph)


def screened(text):
    import card as C
    sc = C.screens()
    fl = C.screen_lines(text.split(NL), sc)
    return sum(len(v) for v in fl.values()), sc['word_read']


def run(mode):
    ctl = []

    def case(ok, words):
        ctl.append((bool(ok), words))

    # ### part 3 and the author's words
    p3b = open(os.path.join(RELAY, PART3), 'rb').read()
    case(LG.sha(p3b).startswith(PART3_SHA) and b'\r' not in p3b, 'part 3 at its delivered bytes (sha256 opening %s)' % PART3_SHA)
    P3 = p3b.decode('utf-8').split(NL)
    FW = {}
    for k, ln in zip(range(1, 8), F_LNS):
        m = re.match(r'^  \[F%d\] (FACT ITEM, .+)$' % k, P3[ln - 1])
        FW[k] = m.group(1) if m else None
    case(all(FW.values()) and P3[F_MARK_LN - 1].startswith('---- [F] FACT ITEMS'), 'the seven fact items at part 3 :%d-:%d, [F1] to [F7] in '
         'order, each opening "FACT ITEM,"' % (F_LNS[0], F_LNS[-1]))
    case(all(FW[k] and FW[k].startswith('FACT ITEM, %s' % F_FOR[k][2]) for k in F_FOR), 'each fact item opens with the subject its edition '
         'names: %s' % ' ; '.join('[F%d] %s' % (k, F_FOR[k][2]) for k in F_FOR))
    WP = LG.rel(WORDS_P).split(NL)
    case(all(WP[ln - 1] == v for ln, v in ANSWERS.items()), 'the author`s words on questions 1 and 2 at relay %s :10 and :14, each the '
         'option`s label' % WORDS_P)
    case(WP[TYPED_LN - 1] == TYPED, 'the author`s typed word at relay %s :%d, as the tool quotes it' % (WORDS_P, TYPED_LN))
    wq = {ln: (WP[ln - 1].startswith(pre), re.findall(r'"([^"]+)"', WP[ln - 1])) for ln, (pre, _w) in WORDING.items()}
    case(all(wq[ln][0] and wq[ln][1] == [WORDING[ln][1]] for ln in WORDING), 'THE AUTHOR`S WORDING read at relay %s :21, :22 and :23, each '
         'line opening with what it names and holding one quotation, equal byte for byte to the string the items quote' % WORDS_P)
    case(re.findall(r'"([^"]+)"', 'x "%s" y' % (W1[:-1] + 'S')) != [W1], 'PLANTED: a wording with one byte changed is not the bank`s')
    puts = {q: json.loads(LG.rel('data/b778_put_%d.json' % q))['questions'][0]['options'][0] for q in (1, 2)}
    case(all(puts[q]['label'] == 'Enter, items carried (Recommended)' for q in puts), 'each answer the first option of its question bank')
    case(OPT1 in puts[1]['description'] and OPT2 in puts[2]['description'], 'the options say how the items are carried: question 1 "%s" ; '
         'question 2 "%s"' % (OPT1, OPT2))
    n_by = {k: sum(1 for g in GATE if g[0] == k) for k in ('PATHS', 'RES')}
    case(n_by == {'PATHS': 2, 'RES': 3} and sum(1 for g in GATE if g[7] == [PA]) == 3, 'THE FIVE ITEMS AS THE OPTIONS COUNT THEM: question 1 '
         'two, question 2 two and the claim in Paths` row T4; three for Paths` next edition, two for the Residue`s')
    WW = LG.rel(WORDS_W).split(NL)
    case(len(WW) > 4 and 'of the heading "The two channels"' in WW[3] and 'Entered as a ruling on headings.' in WW[3], 'the author`s ruling '
         'on headings at relay %s :4, as the item for Paths` heading cites it' % WORDS_W)

    # ### OPEN_TRAILS at HEAD and its working file
    pp8 = LG.git('rev-parse', '--short=8', 'HEAD')[1].decode().strip()
    head = LG.at_head(OT)
    if head is None or not head.endswith(NL) or '\r' in head:
        LG.die('%s NOT READ AT HEAD, OR NOT ENDING WITH A NEWLINE, OR WITH A CARRIAGE RETURN' % OT)
    case(open(os.path.join(K.PP, OT), 'rb').read() == head.encode('utf-8'), '%s: its working file its blob at the papers` HEAD %s' % (OT, pp8))
    OL = head.split(NL)
    r0 = dict(O.read(OL))

    # ### the editions, at HEAD
    files = sorted(set(p for k in F_FOR for p in F_FOR[k][1]) | set(p for g in GATE for p in g[7]) | {PA, RS})
    texts = {p: LG.at_head(p) for p in files}
    case(all(texts[p] is not None for p in files), 'every edition a fact item names stands at HEAD: %d files' % len(files))
    if not all(texts[p] is not None for p in files):
        LG.die('AN EDITION NOT AT HEAD')
    reg = LG.at_head('REGISTRY.md')
    last = {}
    for l in reg.split(NL):
        c = LG.cells(l)
        if len(c) == 7 and c[0].startswith('`REGISTRY.md:'):
            mm = LG.PATH_RX.search(c[4])
            if mm:
                last[c[1]] = mm.group(1)
    case(all(last.get(i) == p for i, p in RECORD.items()), 'EACH EDITION A FACT ITEM NAMES IS ITS ROW`S COPY OF RECORD (the latest row update): '
         '%s' % ' ; '.join('%s %s' % (i, 'AS NAMED' if last.get(i) == p else 'READS ' + str(last.get(i))) for i, p in RECORD.items()))
    case(all(p in RECORD.values() for p in files), 'every file named is a copy of record the controls read')
    ttl = {k: next((l for l in texts[F_FOR[k][1][0]].split(NL)[:30] if l.startswith('# ')), '') for k in F_FOR if F_FOR[k][1]}
    case(all(F_FOR[k][2].lower().replace('the ', '') in ttl[k].lower().replace('the ', '') for k in ttl), 'each named edition`s title holds '
         'the subject its fact item opens with: %s' % ' ; '.join('[F%d] %s' % (k, ttl[k][2:60]) for k in sorted(ttl)))
    rb = {k: LG.rel('data/b778_gate_read_%s.txt' % k).split(NL) for k in ('PATHS', 'RES')}
    an = [(g[0] + ' ' + g[3],) + anchor_ok(a, texts, rb) for g in GATE for a in g[10]]
    case(all(x[1] for x in an), 'EACH LINE OF AN EDITION THE FIVE ITEMS CITE READ AT ITS ANCHOR: %d of %d%s' % (
        sum(1 for x in an if x[1]), len(an), (' ; NOT ' + '; '.join('%s %s' % (x[0], x[2]) for x in an if not x[1])) if not all(x[1] for x in an) else ''))
    case(not anchor_ok((PA, 38, 'Jacobi and Riemann'), texts, rb)[0] and not anchor_ok(('row', RS, 'R1', 'residue_irreducible', 269), texts, rb)[0],
         'PLANTED: an anchor a line off, and a row at another line, refused')
    case(all(g[5] in rb[g[0]][g[4] - 1] for g in GATE), 'each item at its line of the seat`s read bank: %s' % ', '.join(
        '%s :%d' % (g[0], g[4]) for g in GATE))

    # ### the lines
    n_ot = len(OL) - 1
    ot_head = ('**Dated head, %s, b778, `(R388)`(8) and (6)(c), with part 3\'s block [F] and the author\'s words on questions 1 and 2: its lines '
               'for OPEN_TRAILS**, appended at the end of the file (its last line :%d), so that no line before them moves: [F1] to [F7], each '
               'one line at the edition it names; and the five fact items the author\'s words on questions 1 and 2 carry for the next editions '
               'of Paths to the Critical Line and The Residue of the Riemann Hypothesis, those for R1, the heading of section 8, the lead-in, '
               'Paths\' row T4 and the Residue\'s pointer at line 97 in the author\'s wording (relay `data/b778_facts.txt`). The lines for '
               'v7.0 and for the author\'s read stand in the closing.' % (DATE, n_ot))
    f_lines = [('[F%d]' % k, f_line(k, ln, FW[k])) for k, ln in zip(range(1, 8), F_LNS)]
    g_lines = [('%s %s' % (g[0], g[3]), g_line(g)) for g in GATE]
    added = [('head', ot_head)] + f_lines + g_lines
    ot_new = head + NL + (NL + NL).join(l for _k, l in added) + NL
    NLs = ot_new.split(NL)
    at = {k: n_ot + 2 + 2 * j for j, (k, _l) in enumerate(added)}
    case(all(NLs[at[k] - 1] == l for k, l in added), 'each added line at its place in the composed file, after a blank line (:%d to :%d)' % (
        n_ot + 2, n_ot + 2 * len(added)))
    gl = dict(g_lines)
    case(gl['RES its item (b)-1'].count('"%s"' % W1) == 1 and gl['RES its item (b)-1'].count('"%s"' % W2) == 1
         and gl['RES the claim in Paths\' row T4'].count('"%s"' % W1) == 1 and gl['RES its item (e)-1'].count('"%s"' % W3) == 1,
         'THE AUTHOR`S WORDING QUOTED WHOLE: R1 and the lead-in, and Paths` T4, "%s" ; the heading of section 8 "%s" ; line 97 "%s"' % (W1, W2, W3))
    case(all(f_line(k, F_LNS[k - 1], FW[k]).endswith(P3[F_LNS[k - 1] - 1][len('  [F%d] ' % k):]) for k in F_FOR), 'each [F] line ends with '
         'part 3`s line as written')
    r1 = dict(O.read(NLs))
    s0 = {n: (o['status'], o['decided_at'], o['entry']) for n, o in r0.items()}
    s1 = {n: (o['status'], o['decided_at'], o['entry']) for n, o in r1.items()}
    case(s1 == s0, 'THE ROSTER UNCHANGED: %d orders, %d OPEN at HEAD and composed, every status and deciding line the same' % (
        len(s0), sum(1 for v in s0.values() if v[0] == 'OPEN')))
    new_names = set(O.NAME.findall(ot_new[len(head):])) - set(O.NAME.findall(head))
    case(not new_names, 'no order name new to OPEN_TRAILS in the added lines%s' % ((' ; NEW ' + ' '.join(sorted(new_names))) if new_names else ''))

    # ### the ledger: prefix, identifiers, backticks, possessives, row IDs, host forms, screens
    I = KT.ids()
    add = ot_new[len(head):]
    case(ot_new.encode('utf-8').startswith(head.encode('utf-8')), '%s: its HEAD bytes a prefix of the composed bytes (%d -> %d)' % (
        OT, len(head.encode('utf-8')), len(ot_new.encode('utf-8'))))
    case(KT.idvec(head, I) == KT.idvec(ot_new, I), '%s: identifiers not risen' % OT)
    odd = [i for i, l in enumerate(add.split(NL), 1) if l.count('`') % 2]
    case(not odd, '%s: every added line carries its backticks in pairs%s' % (OT, (' ; ODD AT ADDED LINES ' + str(odd)) if odd else ''))
    pz = LG.POSSESSIVE.findall(add)
    case(not pz, '%s: no backtick possessive in the added lines%s' % (OT, (' ; ' + str(pz[:6])) if pz else ''))
    rf = RI.refusals(head, ot_new)
    case(not rf, '%s: no ledger row whose ID the file already holds (tools/standing/rowid.py)%s' % (OT, (' ; ' + str(rf)) if rf else ''))
    case(HM.count(add) == 0, '%s: host forms in the added lines %d' % (OT, HM.count(add)))
    sn, wr = screened(add)
    case(sn == 0 and wr == 'READ', '%s: the card`s screens over the added lines %d ; the [Q] word %s' % (OT, sn, wr))
    twice = [l for l in add.split(NL) if len(l) > 40 and (ot_new.count(l) != 1 or head.count(l) != 0)]
    case(not twice, '%s: each added line entered one time and absent at HEAD%s' % (OT, (' ; NOT ' + str(len(twice))) if twice else ''))
    named = set(re.findall(r'(?<![\w/])((?:day1|phase1\.5|phase2)/[^\s`(),]+\.md)', add))
    case(named and all(LG.at_head(p) is not None for p in named) and named <= set(RECORD.values()), 'every paper file the added lines name, '
         'bare or in backticks, stands at HEAD and is a copy of record the controls read: %d (none named would refuse)' % len(named))
    case(I and len(I) >= 4, 'the identifiers read: %d (never printed)' % len(I))

    # ### the record
    good = sum(1 for ok, _w in ctl if ok)
    W = ['b778 -- (R388)(8) AND (6)(c): THE FACT ITEMS OF PART 3`S BLOCK [F] AND THE FIVE ITEMS OF THE AUTHOR`S WORDS ON QUESTIONS 1 AND 2, by '
         'tools/b778_facts.py %s (%s); the papers` HEAD %s' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), pp8), '',
         '### No line of a paper printed. OPEN_TRAILS appended at its end, its HEAD bytes a prefix of its new bytes. Each fact item entered',
         '### as written; the gate items as each question put them and the seat`s read gives them, the author`s wording quoted from its bank.',
         '', '## THE FACT ITEMS: [F1] TO [F7] (7) AND THE AUTHOR`S WORDS ON QUESTIONS 1 AND 2 (5), EACH ONE LINE OF OPEN_TRAILS']
    W += ['  %s at :%d -- %s' % (k, at[k], (F_FOR[int(k[2])][0] if k.startswith('[F') else dict((('%s %s' % (g[0], g[3])), g[6]) for g in GATE)[k]))
          for k, _l in f_lines + g_lines]
    W += ['', '## THE ANCHORS OF THE FIVE ITEMS (%d)' % len(an)] + ['  %s %s -- %s' % (x[0], 'AS NAMED' if x[1] else 'NOT AS NAMED', x[2])
                                                                    for x in an]
    W += ['', '## THE AUTHOR`S WORDING, QUOTED FROM relay %s :21, :22 AND :23' % WORDS_P] + ['  :%d "%s"' % (ln, WORDING[ln][1]) for ln in WORDING]
    W += ['', '## THE LINES ADDED: OPEN_TRAILS %d (the head 1, fact items %d)' % (len(added), len(f_lines) + len(g_lines))]
    W += ['', '## THE CONTROLS'] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    op = sum(1 for v in s1.values() if v[0] == 'OPEN')
    verdict = ('### ### **[F] AND THE AUTHOR`S WORDS: FACT ITEMS %d ([F] %d, THE AUTHOR`S WORDS %d: PATHS 3, THE RESIDUE 2) ; THE AUTHOR`S '
               'WORDING QUOTED 4 TIMES ; THE ROSTER %d, OPEN %d, UNCHANGED ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
                   len(f_lines) + len(g_lines), len(f_lines), len(g_lines), len(s1), op, good, len(ctl), 'WRITTEN' if mode == 'write' else 'DRY'))
    W += ['', verdict]
    text = NL.join(W)
    print(text)
    if mode == 'dry' and '--lines' in sys.argv:
        print('\n## THE ADDED TEXT')
        print(add)
    if good != len(ctl):
        LG.die('A CONTROL NOT AS WANTED')
    if mode != 'write':
        return 0
    if HM.count(text) or sum(text.lower().count(x.lower()) for x in I):
        LG.die('A HOST FORM OR AN IDENTIFIER IN THE BANK')
    for p in (BANK_TXT, BANK_JSON):
        if os.path.exists(p):
            LG.die('%s STANDS' % os.path.basename(p))
    if open(os.path.join(K.PP, OT), 'rb').read() != head.encode('utf-8'):
        LG.die('THE WORKING FILE %s IS NOT ITS HEAD BLOB' % OT)
    with open(os.path.join(K.PP, OT), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(ot_new)
    back = open(os.path.join(K.PP, OT), 'rb').read() == ot_new.encode('utf-8')
    print('READ BACK: %s %s' % (OT, 'EQUAL' if back else 'DIFFERS'))
    if not back:
        sys.exit('### THE LEDGER READ BACK DIFFERS')
    J = dict(act=ACT, at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), pp_head=LG.git('rev-parse', 'HEAD')[1].decode().strip(),
             ledger=dict(file=OT, old_bytes=len(head.encode('utf-8')), new_bytes=len(ot_new.encode('utf-8')), sha=LG.sha(ot_new)),
             head_line=at['head'], fact_items=[dict(key=k, line=at[k], text=l, sha256=LG.sha(l)) for k, l in f_lines + g_lines],
             anchors=[dict(item=x[0], ok=x[1], what=x[2]) for x in an], wording={str(ln): WORDING[ln][1] for ln in WORDING},
             roster=dict(orders=len(s1), open=op), controls=[dict(ok=ok, words=w) for ok, w in ctl], verdict=verdict)
    with open(BANK_TXT, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(text + NL)
    with open(BANK_JSON, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(json.dumps(J, ensure_ascii=False, indent=1) + NL)
    print('written OPEN_TRAILS.md in the papers` working copy ; data/b778_facts.txt ; data/b778_facts.json')
    return 0


def main(argv):
    if argv[:1] == ['dry']:
        return run('dry')
    if argv[:1] == ['write']:
        return run('write')
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
