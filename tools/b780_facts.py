# -*- coding: utf-8 -*-
"""tools/b780_facts.py -- b780, (R390)(8), Component 4: THE FACT ITEMS [H1] TO [H11] OF PART 3'S BLOCK [F], EACH ONE LINE OF OPEN_TRAILS AT
THE EDITION OR THE ACT IT NAMES.

  dry [--lines]  compose every line in memory from the papers' HEAD, read each anchor, run the controls, print (with --lines the added
                 text); nothing written
  write          the same, then append to the papers' working file OPEN_TRAILS.md (its HEAD text with lines appended, its old bytes a
                 prefix of its new), read it back, and bank data/b780_facts.txt and .json (mode x)

WHAT IS COMPOSED (part 3 of (R390) = data/b780_texts.txt; carried from tools/b779_facts.py under this act's name, its helpers read from
tools/b779_ledgers.py as that tool committed them):
  [F] (:38-:49)  [H1] to [H11], each one line of OPEN_TRAILS at the edition or the act it names, its words as part 3 gives them (each opens
                 "FACT ITEM,"); [H1] to [H8] each at the next edition of a paper named by its file, the copy of record by REGISTRY (the latest
                 row update naming the row's ID, or the row itself where no update names it); [H9] the Lean act's second cut, [H10] the
                 navigator's seat and [H11] the next act that edits tools: no file.

The items the author's words on this act's two questions carry and the lines (6)(b) lists for the papers' next editions are the closing's and
take no line here. No git write; nothing fetched; no paper's file edited; no line of a ledger above its end changed. Committed before its run.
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
import b780_worklist as K          # noqa: E402
import b780_keys as KT             # noqa: E402
import b779_ledgers as LG          # noqa: E402
import orders as O                 # noqa: E402
import rowid as RI                 # noqa: E402
import hostmask as HM              # noqa: E402

NL = '\n'
ACT = 'b780'
PART3, PART3_SHA = 'data/b780_texts.txt', '31e1b6015f28c91f'
BANK_TXT, BANK_JSON = os.path.join(D, 'b780_facts.txt'), os.path.join(D, 'b780_facts.json')
OT = 'OPEN_TRAILS.md'

PATHS = 'phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_4.md'
RES = 'phase1.5/proofs/THE_RESIDUE_OF_RH_v2_4.md'
SMC = 'day1/Seven_Mechanism_Classes_v5_0.md'
SPEC = 'day1/Spectral_Inertness_v3_1.md'
WHICH = 'day1/Which_Structure_Confines_v3_1_0.md'
EXH = 'day1/Exhaustive_Enumeration_v3_1.md'
SIL = 'day1/Silence_of_Foundations_v3_1.md'
TIE = 'day1/Third_Identity_Element_v4_0.md'
# ### THE COPY OF RECORD of each ID, as b779's ledgers wrote them (tools/b779_ledgers.py EIGHT); read again by the controls from REGISTRY
RECORD = {'1.5a-5': PATHS, '1.5a-8': RES, 'd1-5': SMC, 'd1-4': SPEC, 'd1-3': WHICH, 'd1-2': EXH, 'd1-7': SIL, 'd1-6': TIE}
F_MARK_LN, F_LNS = 38, tuple(range(39, 50))

# ### [F]: (the edition or act it names, the files the controls read at HEAD, the subject its words open with, the title words each file's title holds)
F_FOR = {1: ('THE NEXT EDITION OF %s' % PATHS, [PATHS], 'Paths to the Critical Line', 'Paths to the Critical Line'),
         2: ('THE NEXT EDITION OF %s' % RES, [RES], 'The Residue of the Riemann Hypothesis', 'Residue'),
         3: ('THE NEXT EDITION OF %s' % SMC, [SMC], 'The Instructions in the Specification of ξ(s), Stage by Stage',
             'The Instructions in the Specification'),
         4: ('THE NEXT EDITION OF %s' % SPEC, [SPEC], 'Spectral Inertness of the Product Formula', 'Spectral Inertness'),
         5: ('THE NEXT EDITION OF %s' % WHICH, [WHICH], 'Which Structure Confines the Zeros?', 'Which Structure Confines'),
         6: ('THE NEXT EDITION OF %s' % EXH, [EXH], 'Exhaustive Enumeration as a Mathematical Method', 'Exhaustive Enumeration'),
         7: ('THE NEXT EDITION OF %s' % SIL, [SIL], 'The Silence of Foundations', 'Silence of Foundations'),
         8: ('THE NEXT EDITION OF %s' % TIE, [TIE], 'The Third Identity Element of Arithmetic', 'Third Identity Element'),
         9: ('THE LEAN ACT\'S SECOND CUT', [], 'the Lean act\'s second cut', None),
         10: ('THE NAVIGATOR\'S SEAT, HELD AT THE AUTHOR\'S WORD OF 4 DECEMBER 23:29', [], 'the navigator\'s seat', None),
         11: ('THE NEXT ACT THAT EDITS TOOLS', [], 'the next act that edits tools', None)}
# ### anchors read at the papers' HEAD: (item, path, line, phrase)
ANCHORS = ((1, 'BIBLIOGRAPHY.md', 317, 'math/0506326'), (5, 'BIBLIOGRAPHY.md', 335, 'Stark1975'), (5, 'BIBLIOGRAPHY.md', 298, 'math/9204217'),
           (6, 'BIBLIOGRAPHY.md', 271, 'AppelHaken1976'), (6, 'BIBLIOGRAPHY.md', 272, 'AppelHakenKoch1977'), (6, 'BIBLIOGRAPHY.md', 273, 'Gonthier2008'))
# ### the relay's reads the items rest on, b779's closing at the lines each item cites: (item, relay file, line, phrase)
RELAY_READS = ((1, 'data/b779_closing.txt', 502, '  PATHS '), (1, 'data/b779_closing.txt', 504, '  PATHS '),
               (2, 'data/b779_closing.txt', 505, '  RES '), (2, 'data/b779_closing.txt', 507, '  RES '),
               (3, 'data/b779_closing.txt', 508, '  INSTR '), (3, 'data/b779_closing.txt', 512, '  INSTR '),
               (4, 'data/b779_closing.txt', 513, '  SPEC '), (4, 'data/b779_closing.txt', 515, '  SPEC '),
               (5, 'data/b779_closing.txt', 516, '  WHICH '), (5, 'data/b779_closing.txt', 520, '  WHICH '),
               (6, 'data/b779_closing.txt', 521, '  EXH '), (6, 'data/b779_closing.txt', 525, '  EXH '),
               (7, 'data/b779_closing.txt', 526, '  SIL '), (7, 'data/b779_closing.txt', 529, '  SIL '),
               (8, 'data/b779_closing.txt', 530, '  THIRD '), (11, 'data/b779_closing.txt', 530, 'Lehme'))


def f_line(k, ln, words):
    return ('A FACT ITEM FOR %s, entered at b780 under `(R390)`(8), part 3\'s [H%d] as written (relay `data/b780_texts.txt` :%d): %s' % (
        F_FOR[k][0], k, ln, words))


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


def run(mode):
    ctl = []

    def case(ok, words):
        ctl.append((bool(ok), words))

    case(os.path.normcase(os.path.abspath(K.PP)) == os.path.normcase(os.path.abspath(LG.K.PP)), 'the papers` place this act`s worklist names is '
         'the one the carried helpers read')
    # ### part 3
    p3b = open(os.path.join(RELAY, PART3), 'rb').read()
    case(LG.sha(p3b).startswith(PART3_SHA) and b'\r' not in p3b, 'part 3 at its delivered bytes (sha256 opening %s)' % PART3_SHA)
    P3 = p3b.decode('utf-8').split(NL)
    FW = {}
    for k, ln in zip(range(1, 12), F_LNS):
        m = re.match(r'^  \[H%d\] (FACT ITEM, .+)$' % k, P3[ln - 1])
        FW[k] = m.group(1) if m else None
    case(all(FW.values()) and P3[F_MARK_LN - 1].startswith('---- [F] FACT ITEMS'), 'the eleven fact items at part 3 :%d-:%d, [H1] to [H11] in '
         'order, each opening "FACT ITEM,", under the block`s head at :%d' % (F_LNS[0], F_LNS[-1], F_MARK_LN))
    case(not re.match(r'^  \[H%d\] (FACT ITEM, .+)$' % 2, P3[F_LNS[0] - 1]), 'PLANTED: [H2]`s needle at [H1]`s line refused')
    case(all(FW[k] and FW[k].startswith('FACT ITEM, %s' % F_FOR[k][2]) for k in F_FOR), 'each fact item opens with the subject its edition '
         'or act names: %s' % ' ; '.join('[H%d] %s' % (k, F_FOR[k][2]) for k in F_FOR))

    # ### OPEN_TRAILS at HEAD and its working file
    pp8 = LG.git('rev-parse', '--short=8', 'HEAD')[1].decode().strip()
    head = LG.at_head(OT)
    if head is None or not head.endswith(NL) or '\r' in head:
        LG.die('%s NOT READ AT HEAD, OR NOT ENDING WITH A NEWLINE, OR WITH A CARRIAGE RETURN' % OT)
    case(open(os.path.join(K.PP, OT), 'rb').read() == head.encode('utf-8'), '%s: its working file its blob at the papers` HEAD %s' % (OT, pp8))
    OL = head.split(NL)
    r0 = dict(O.read(OL))

    # ### the editions and the files, at HEAD
    files = sorted(set(p for k in F_FOR for p in F_FOR[k][1]))
    texts = {p: LG.at_head(p) for p in files + ['REGISTRY.md', 'BIBLIOGRAPHY.md']}
    case(all(texts[p] is not None for p in files), 'every file a fact item names stands at HEAD: %d files' % len(files))
    if not all(texts[p] is not None for p in files):
        LG.die('A FILE NOT AT HEAD')
    reg = texts['REGISTRY.md']
    rec, how = record_of(reg)
    case(all(rec[i] == p for i, p in RECORD.items()), 'EACH EDITION A FACT ITEM NAMES IS ITS ROW`S COPY OF RECORD: %s' % ' ; '.join(
        '%s %s by %s' % (i, 'AS NAMED' if rec[i] == p else 'READS ' + str(rec[i]), how[i]) for i, p in RECORD.items()))
    case(rec['d1-5'] != 'day1/Seven_Mechanism_Classes_v4_0.md' and rec['d1-7'] != 'day1/Silence_of_Foundations_v3_0.md',
         'PLANTED: the sources b779 wrote from are not the copies of record (d1-5 v4.0, d1-7 v3.0)')
    named = set(p for k in F_FOR for p in F_FOR[k][1])
    case(named == set(RECORD.values()), 'every edition named is a copy of record the controls read, and every copy read is named')
    ttl = {k: LG.title_of(texts[F_FOR[k][1][0]]) or '' for k in F_FOR if F_FOR[k][1]}
    case(all(F_FOR[k][3].lower() in ttl[k].lower() for k in ttl), 'each named edition`s title holds its words, read without case: %s' % ' ; '.join(
        '[H%d] %s' % (k, ttl[k][:70]) for k in sorted(ttl)))
    case(not any(x.lower() in ttl[1].lower() for x in ('Silence of Foundations', 'Exhaustive Enumeration')), 'PLANTED: another paper`s title '
         'words not found in Paths` title')
    an = []
    for k, p, ln, ph in ANCHORS:
        L = texts[p].split(NL)
        an.append(('[H%d]' % k, 1 <= ln <= len(L) and ph in L[ln - 1], '%s :%d %s' % (p.split('/')[-1], ln, ph)))
    for k, p, ln, ph in RELAY_READS:
        L = LG.rel(p).split(NL)
        an.append(('[H%d]' % k, 1 <= ln <= len(L) and ph in L[ln - 1], 'relay %s :%d %s' % (p, ln, ph.strip())))
    case(all(x[1] for x in an), 'EACH ANCHOR READ AT ITS LINE: %d of %d%s' % (sum(1 for x in an if x[1]), len(an), (' ; NOT ' + '; '.join(
        '%s %s' % (x[0], x[2]) for x in an if not x[1])) if not all(x[1] for x in an) else ''))
    BL = texts['BIBLIOGRAPHY.md'].split(NL)
    case('Stark1975' not in BL[335] and 'math/0506326' not in BL[317], 'PLANTED: the anchors a line off refused (BIBLIOGRAPHY :336, :318)')

    # ### the lines
    n_ot = len(OL) - 1
    today = time.strftime('%Y-%m-%d', time.gmtime())
    ot_head = ('**Dated head, %s, b780, `(R390)`(8), with part 3\'s block [F]: its lines for OPEN_TRAILS**, appended at the end of the file '
               '(its last line :%d), so that no line before them moves: [H1] to [H11], each one line at the edition or the act it names, its '
               'words as part 3 gives them (relay `data/b780_facts.txt`). The items the author\'s words on this act\'s two questions carry and '
               'the lines for the papers\' next editions stand in the closing (relay `data/b780_closing.txt`).' % (today, n_ot))
    f_lines = [('[H%d]' % k, f_line(k, ln, FW[k])) for k, ln in zip(range(1, 12), F_LNS)]
    added = [('head', ot_head)] + f_lines
    ot_new = head + NL + (NL + NL).join(l for _k, l in added) + NL
    NLs = ot_new.split(NL)
    at = {k: n_ot + 2 + 2 * j for j, (k, _l) in enumerate(added)}
    case(all(NLs[at[k] - 1] == l for k, l in added), 'each added line at its place in the composed file, after a blank line (:%d to :%d)' % (
        n_ot + 2, n_ot + 2 * len(added)))
    case(all(f_line(k, F_LNS[k - 1], FW[k]).endswith(P3[F_LNS[k - 1] - 1][len('  [H%d] ' % k):]) for k in F_FOR), 'each [H] line ends with '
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
    pnamed = set(re.findall(r'(?<![\w/])((?:day1|phase1\.5|phase2)/[^\s`(),]+\.md)', add))
    case(pnamed and pnamed <= set(RECORD.values()), 'every paper file the added lines name, bare or in backticks, is a copy of record the '
         'controls read: %d' % len(pnamed))
    case(I and len(I) >= 4, 'the identifiers read: %d (never printed)' % len(I))

    # ### the record
    good = sum(1 for ok, _w in ctl if ok)
    W = ['b780 -- (R390)(8): THE FACT ITEMS [H1] TO [H11] OF PART 3`S BLOCK [F], by tools/b780_facts.py %s (%s); the papers` HEAD %s' % (
        mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), pp8), '',
         '### No line of a paper printed. OPEN_TRAILS appended at its end, its HEAD bytes a prefix of its new bytes. Each fact item entered',
         '### as part 3 writes it. The items the author`s words on the two questions carry ride on lines of the closing.',
         '', '## THE FACT ITEMS: [H1] TO [H11] (11), EACH ONE LINE OF OPEN_TRAILS']
    W += ['  %s at :%d -- %s' % (k, at[k], F_FOR[int(k[2:-1])][0].replace("'", '`')) for k, _l in f_lines]
    W += ['', '## THE COPIES OF RECORD (%d)' % len(RECORD)] + ['  %s %s, by %s' % (i, p, how[i]) for i, p in RECORD.items()]
    W += ['', '## THE ANCHORS (%d)' % len(an)] + ['  %s %s -- %s' % (x[0], 'AS NAMED' if x[1] else 'NOT AS NAMED', x[2]) for x in an]
    W += ['', '## THE LINES ADDED: OPEN_TRAILS %d (the head 1, fact items %d)' % (len(added), len(f_lines))]
    W += ['', '## THE CONTROLS'] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    op = sum(1 for v in s1.values() if v[0] == 'OPEN')
    verdict = ('### ### **[F]: FACT ITEMS %d ([H1] TO [H11]), EACH AT THE EDITION OR THE ACT IT NAMES ; COPIES OF RECORD %d ; ANCHORS %d OF %d ; '
               'THE ROSTER %d, OPEN %d, UNCHANGED ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
                   len(f_lines), len(RECORD), sum(1 for x in an if x[1]), len(an), len(s1), op, good, len(ctl),
                   'WRITTEN' if mode == 'write' else 'DRY'))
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
             head_line=at['head'], fact_items=[dict(key=k, line=at[k], text=l, sha256=LG.sha(l)) for k, l in f_lines],
             records={i: dict(path=p, by=how[i]) for i, p in RECORD.items()},
             anchors=[dict(item=x[0], ok=x[1], what=x[2]) for x in an],
             roster=dict(orders=len(s1), open=op), controls=[dict(ok=ok, words=w) for ok, w in ctl], verdict=verdict)
    with open(BANK_TXT, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(text + NL)
    with open(BANK_JSON, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(json.dumps(J, ensure_ascii=False, indent=1) + NL)
    print('written OPEN_TRAILS.md in the papers` working copy ; data/b780_facts.txt ; data/b780_facts.json')
    return 0


def main(argv):
    if argv[:1] == ['dry']:
        return run('dry')
    if argv[:1] == ['write']:
        return run('write')
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
