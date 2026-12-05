# -*- coding: utf-8 -*-
"""tools/b779_facts.py -- b779, (R389)(10), Component 4: THE FACT ITEMS [G1] TO [G8] OF PART 3'S BLOCK [F], EACH ONE LINE OF OPEN_TRAILS AT
THE EDITION IT NAMES.

  dry [--lines]  compose every line in memory from the papers' HEAD, read each anchor, run the controls, print (with --lines the added
                 text); nothing written
  write          the same, then append to the papers' working file OPEN_TRAILS.md (its HEAD text with lines appended, its old bytes a
                 prefix of its new), read it back, and bank data/b779_facts.txt and .json (mode x)

WHAT IS COMPOSED (part 3 of (R389) = data/b779_texts.txt; carried from tools/b778_facts.py, its five gate items dropped: every item the
author's words on this act's nine questions carry rides on a line of the closing, as each question's option says, and takes no line here):
  [F] (:58-:66)  [G1] to [G8], each one line of OPEN_TRAILS at the edition it names, its words as part 3 gives them (each opens "FACT ITEM,");
                 each edition named by a file the copy of record by REGISTRY (the latest row update naming the row's ID, or the row itself
                 where no update names it). [G1] names every paper citing the retitled paper by its earlier title; [G5] the act that
                 computes and banks and [G7] the next act that edits tools: no file; [G6] the papers' folder day1, its three files read at
                 HEAD and none edited; [G8] The Silence of Foundations and the Interfacets study, the study named by the edition's own
                 reference line.

The lines for v7.0, the items carried and the lines for the author's read are the closing's and take no line here. No git write; nothing
fetched; no paper's file edited; no line of a ledger above its end changed. Committed before its run.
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
import b779_worklist as K          # noqa: E402
import b779_keys as KT             # noqa: E402
import b779_ledgers as LG          # noqa: E402
import orders as O                 # noqa: E402
import rowid as RI                 # noqa: E402
import hostmask as HM              # noqa: E402

NL = '\n'
ACT = 'b779'
PART3, PART3_SHA = 'data/b779_texts.txt', '842931165ca6dcec'
REG_BANK, REG_BLOB = 'data/b779_registrations.txt', 'da8fe2fd'
BANK_TXT, BANK_JSON = os.path.join(D, 'b779_facts.txt'), os.path.join(D, 'b779_facts.json')
OT = 'OPEN_TRAILS.md'

BK = 'day1/A_Place_to_Stand_v6_1.md'
SMC = 'day1/Seven_Mechanism_Classes_v5_0.md'
TIE = 'day1/Third_Identity_Element_v4_0.md'
SIL = 'day1/Silence_of_Foundations_v3_1.md'
TRV = 'phase2/quantum/TRIVIUM_CODE_VERIFICATION.md'
SVS = 'phase1.5/method/SIEVE_TO_SIDE.md'
# ### THE COPY OF RECORD of each ID (REGISTRY at the papers' HEAD, read by git grep before the tool); read again by the controls
RECORD = {'d1-1': BK, 'd1-5': SMC, 'd1-6': TIE, 'd1-7': SIL, 'p2-17': TRV, '1.5h-5': SVS}
F_MARK_LN, F_LNS = 58, tuple(range(59, 67))
DAY1_THREE = ('day1/HELD_F7_two_clause_reframe.md', 'day1/Silence_of_Foundations_CORRESPONDENCE.md', 'day1/CORRESPONDENCE_NOTE.md')

# ### [F]: (the edition it names, the files the controls read at HEAD, the subject its words open with, the title words each file's title holds)
F_FOR = {1: ('THE NEXT EDITION OF EVERY PAPER THAT CITES BY ITS EARLIER TITLE THE PAPER WHOSE COPY OF RECORD IS %s' % SMC, [SMC],
             'every paper that cites The Seven Mechanism Classes of ξ(s) by title', 'The Instructions in the Specification of ξ(s), Stage by Stage'),
         2: ('THE NEXT EDITION OF %s (v7.0)' % BK, [BK], 'A Place to Stand', 'A Place to Stand'),
         3: ('THE NEXT EDITION OF %s' % TRV, [TRV, TIE], 'Trivium [[7,1,3]] Code Verification (phase2/quantum)', 'Code Verification'),
         4: ('THE NEXT EDITION OF %s' % SVS, [SVS], 'From Sieve to SIDE (phase1.5/method)', 'Sieve to SIDE'),
         5: ('THE ACT THAT COMPUTES AND BANKS', [], 'the act that computes and banks', None),
         6: ('THE PAPERS\' FOLDER day1, ITS THREE FILES NAMED, NONE EDITED OR REMOVED BY THIS ACT', [], 'the papers\' folder day1', None),
         7: ('THE NEXT ACT THAT EDITS TOOLS', [], 'the next act that edits tools', None),
         8: ('THE NEXT EDITION OF %s, AND THE INTERFACETS STUDY, A STUDY OF THE PROGRAMME AS THAT EDITION\'S REFERENCE LINE NAMES IT' % SIL,
             [SIL], 'The Silence of Foundations and the Interfacets study', 'Silence of Foundations')}
# ### anchors read at HEAD: (path, line, phrase)
ANCHORS = ((8, SIL, 227, 'The Interfacets study, a study of the programme'), (8, SIL, 102, '(60/64)'), (8, SIL, 184, 'Interfacets study'),
           (6, 'REGISTRY.md', 475, 'Held set `day1/HELD_F7_two_clause_reframe.md`'), (6, 'REGISTRY.md', 475, 'Monograph **v5.12'),
           (1, SMC, None, '# The Instructions in the Specification of ξ(s), Stage by Stage: Which Structures Bear on the Zeros and the Condition '
            'Each Carries'))
# ### the relay's reads [G5] and [G7] rest on: (item, relay file, line, phrase)
RELAY_READS = ((7, 'data/b778_closing.txt', 374, '(data/b778_carry_worklist.txt :256)'),
               (7, 'data/b778_closing.txt', 86, 'data/b778_carry_worklist.txt (host 0 ; profile 0 ; paths 1)'))
G7_READING = ('[G7] cites "b778\'s closing :256"; the closing\'s own :256 is the heading of its part (i), and the line it rests on is the '
              'closing\'s :374, which cites the carry bank data/b778_carry_worklist.txt :256 (and :86, which counts that bank\'s one path). '
              'The item is entered as part 3 writes it; this reading stands in the bank and the closing')


def f_line(k, ln, words):
    return ('A FACT ITEM FOR %s, entered at b779 under `(R389)`(10), part 3\'s [G%d] as written (relay `data/b779_texts.txt` :%d): %s' % (
        F_FOR[k][0], k, ln, words))


def screened(text):
    import card as C
    sc = C.screens()
    fl = C.screen_lines(text.split(NL), sc)
    return sum(len(v) for v in fl.values()), sc['word_read']


def relay_git(*a):
    r = subprocess.run(['git', '-C', RELAY] + list(a), capture_output=True)
    return r.returncode, r.stdout.decode('utf-8', 'replace').strip()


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

    # ### part 3
    p3b = open(os.path.join(RELAY, PART3), 'rb').read()
    case(LG.sha(p3b).startswith(PART3_SHA) and b'\r' not in p3b, 'part 3 at its delivered bytes (sha256 opening %s)' % PART3_SHA)
    P3 = p3b.decode('utf-8').split(NL)
    FW = {}
    for k, ln in zip(range(1, 9), F_LNS):
        m = re.match(r'^  \[G%d\] (FACT ITEM, .+)$' % k, P3[ln - 1])
        FW[k] = m.group(1) if m else None
    case(all(FW.values()) and P3[F_MARK_LN - 1].startswith('---- [F] FACT ITEMS'), 'the eight fact items at part 3 :%d-:%d, [G1] to [G8] in '
         'order, each opening "FACT ITEM,", under the block`s head at :%d' % (F_LNS[0], F_LNS[-1], F_MARK_LN))
    case(not re.match(r'^  \[G%d\] (FACT ITEM, .+)$' % 2, P3[F_LNS[0] - 1]), 'PLANTED: [G2]`s needle at [G1]`s line refused')
    case(all(FW[k] and FW[k].startswith('FACT ITEM, %s' % F_FOR[k][2]) for k in F_FOR), 'each fact item opens with the subject its edition '
         'names: %s' % ' ; '.join('[G%d] %s' % (k, F_FOR[k][2]) for k in F_FOR))

    # ### OPEN_TRAILS at HEAD and its working file
    pp8 = LG.git('rev-parse', '--short=8', 'HEAD')[1].decode().strip()
    head = LG.at_head(OT)
    if head is None or not head.endswith(NL) or '\r' in head:
        LG.die('%s NOT READ AT HEAD, OR NOT ENDING WITH A NEWLINE, OR WITH A CARRIAGE RETURN' % OT)
    case(open(os.path.join(K.PP, OT), 'rb').read() == head.encode('utf-8'), '%s: its working file its blob at the papers` HEAD %s' % (OT, pp8))
    OL = head.split(NL)
    r0 = dict(O.read(OL))

    # ### the editions and the files, at HEAD
    files = sorted(set(p for k in F_FOR for p in F_FOR[k][1]) | set(DAY1_THREE))
    texts = {p: LG.at_head(p) for p in files + ['REGISTRY.md']}
    case(all(texts[p] is not None for p in files), 'every file a fact item names or rests on stands at HEAD: %d files' % len(files))
    if not all(texts[p] is not None for p in files):
        LG.die('A FILE NOT AT HEAD')
    reg = texts['REGISTRY.md']
    rec, how = record_of(reg)
    case(all(rec[i] == p for i, p in RECORD.items()), 'EACH EDITION A FACT ITEM NAMES IS ITS ROW`S COPY OF RECORD: %s' % ' ; '.join(
        '%s %s by %s' % (i, 'AS NAMED' if rec[i] == p else 'READS ' + str(rec[i]), how[i]) for i, p in RECORD.items()))
    case(rec['d1-5'] != 'day1/Seven_Mechanism_Classes_v4_0.md' and rec['d1-7'] != 'day1/Silence_of_Foundations_v3_0.md',
         'PLANTED: the sources this act wrote from are not the copies of record (d1-5 v4.0, d1-7 v3.0)')
    named = set(p for k in F_FOR for p in F_FOR[k][1])
    case(named <= set(RECORD.values()), 'every edition named is a copy of record the controls read')
    ttl = {k: LG.title_of(texts[F_FOR[k][1][0]]) or '' for k in F_FOR if F_FOR[k][1]}
    case(all(F_FOR[k][3].lower() in ttl[k].lower() for k in ttl), 'each named edition`s title holds its words, read without case: %s' % ' ; '.join(
        '[G%d] %s' % (k, ttl[k][:70]) for k in sorted(ttl)))
    case(FW[1] and ttl[1] in FW[1] and 'formerly The Seven Mechanism Classes of ξ(s)' in FW[1], '[G1] carries both titles, the title of '
         'record whole as the edition`s head gives it, and the earlier after "formerly"')
    case(not any(x.lower() in ttl[2].lower() for x in ('Code Verification', 'Sieve to SIDE')), 'PLANTED: another paper`s title words not '
         'found in A Place to Stand`s title')
    an = []
    for k, p, ln, ph in ANCHORS:
        L = texts[p].split(NL)
        if ln is None:
            hits = [i for i, l in enumerate(L, 1) if l.strip() == ph]
            an.append(('[G%d]' % k, len(hits) == 1, '%s %s at %s' % (p.split('/')[-1], ph, hits)))
        else:
            an.append(('[G%d]' % k, 1 <= ln <= len(L) and ph in L[ln - 1], '%s :%d %s' % (p.split('/')[-1], ln, ph)))
    for k, p, ln, ph in RELAY_READS:
        L = LG.rel(p).split(NL)
        an.append(('[G%d]' % k, 1 <= ln <= len(L) and ph in L[ln - 1], 'relay %s :%d %s' % (p, ln, ph)))
    case(all(x[1] for x in an), 'EACH ANCHOR READ AT ITS LINE: %d of %d%s' % (sum(1 for x in an if x[1]), len(an), (' ; NOT ' + '; '.join(
        '%s %s' % (x[0], x[2]) for x in an if not x[1])) if not all(x[1] for x in an) else ''))
    L475 = reg.split(NL)
    case('HELD_F7_two_clause_reframe.md' not in L475[475] and 'The Interfacets study' not in texts[SIL].split(NL)[227],
         'PLANTED: the anchors a line off refused (REGISTRY :476, the edition`s :228)')
    rc, blob = relay_git('rev-parse', 'HEAD:%s' % REG_BANK)
    rc2, first = relay_git('log', '--diff-filter=A', '--format=%H', '--', REG_BANK)
    adds = [x for x in first.split(NL) if x]
    case(rc == 0 and rc2 == 0 and blob.startswith(REG_BLOB) and len(adds) == 1 and adds[0].startswith('e5295927'),
         '[G5]: the registration %s at the relay`s HEAD, '
         'its blob %s, added by e5295927 (step 1) and committed alone' % (REG_BANK, blob[:8]))
    case(all(p.startswith('day1/') and LG.git('ls-files', '--error-unmatch', p)[0] == 0 for p in DAY1_THREE) and all(
        p.split('/')[-1] in FW[6] for p in DAY1_THREE), '[G6]: the three files it names tracked in the folder day1 at HEAD, each named in '
        'its words: %s' % ', '.join(p.split('/')[-1] for p in DAY1_THREE))
    st = LG.git('status', '--porcelain', '--', *DAY1_THREE)[1].decode().strip()
    case(st == '', '[G6]: none of the three changed in the working copy (this act edits none)')

    # ### the lines
    n_ot = len(OL) - 1
    today = time.strftime('%Y-%m-%d', time.gmtime())
    ot_head = ('**Dated head, %s, b779, `(R389)`(10), with part 3\'s block [F]: its lines for OPEN_TRAILS**, appended at the end of the file '
               '(its last line :%d), so that no line before them moves: [G1] to [G8], each one line at the edition it names, its words as '
               'part 3 gives them (relay `data/b779_facts.txt`). The items the author\'s words on this act\'s nine questions carry, the lines '
               'for v7.0 and the lines for the author\'s read stand in the closing (relay `data/b779_closing.txt`).' % (today, n_ot))
    f_lines = [('[G%d]' % k, f_line(k, ln, FW[k])) for k, ln in zip(range(1, 9), F_LNS)]
    added = [('head', ot_head)] + f_lines
    ot_new = head + NL + (NL + NL).join(l for _k, l in added) + NL
    NLs = ot_new.split(NL)
    at = {k: n_ot + 2 + 2 * j for j, (k, _l) in enumerate(added)}
    case(all(NLs[at[k] - 1] == l for k, l in added), 'each added line at its place in the composed file, after a blank line (:%d to :%d)' % (
        n_ot + 2, n_ot + 2 * len(added)))
    case(all(f_line(k, F_LNS[k - 1], FW[k]).endswith(P3[F_LNS[k - 1] - 1][len('  [G%d] ' % k):]) for k in F_FOR), 'each [G] line ends with '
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
    W = ['b779 -- (R389)(10): THE FACT ITEMS [G1] TO [G8] OF PART 3`S BLOCK [F], by tools/b779_facts.py %s (%s); the papers` HEAD %s' % (
        mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), pp8), '',
         '### No line of a paper printed. OPEN_TRAILS appended at its end, its HEAD bytes a prefix of its new bytes. Each fact item entered',
         '### as part 3 writes it. The items the author`s words on the nine questions carry ride on lines of the closing, as each option says.',
         '', '## THE FACT ITEMS: [G1] TO [G8] (8), EACH ONE LINE OF OPEN_TRAILS']
    W += ['  %s at :%d -- %s' % (k, at[k], F_FOR[int(k[2])][0]) for k, _l in f_lines]
    W += ['', '## THE COPIES OF RECORD (%d)' % len(RECORD)] + ['  %s %s, by %s' % (i, p, how[i]) for i, p in RECORD.items()]
    W += ['', '## THE ANCHORS (%d)' % len(an)] + ['  %s %s -- %s' % (x[0], 'AS NAMED' if x[1] else 'NOT AS NAMED', x[2]) for x in an]
    W += ['', '## THE SEAT`S READING OF ONE CITATION', '  ' + G7_READING.replace("'", '`')]
    W += ['', '## THE LINES ADDED: OPEN_TRAILS %d (the head 1, fact items %d)' % (len(added), len(f_lines))]
    W += ['', '## THE CONTROLS'] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    op = sum(1 for v in s1.values() if v[0] == 'OPEN')
    verdict = ('### ### **[F]: FACT ITEMS %d ([G1] TO [G8]), EACH AT THE EDITION IT NAMES ; COPIES OF RECORD %d ; ANCHORS %d OF %d ; THE ROSTER '
               '%d, OPEN %d, UNCHANGED ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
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
             anchors=[dict(item=x[0], ok=x[1], what=x[2]) for x in an], reading_g7=G7_READING,
             roster=dict(orders=len(s1), open=op), controls=[dict(ok=ok, words=w) for ok, w in ctl], verdict=verdict)
    text_out = text + NL
    json_out = json.dumps(J, ensure_ascii=False, indent=1) + NL
    with open(BANK_TXT, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(text_out)
    with open(BANK_JSON, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(json_out)
    print('written OPEN_TRAILS.md in the papers` working copy ; data/b779_facts.txt ; data/b779_facts.json')
    return 0


def main(argv):
    if argv[:1] == ['dry']:
        return run('dry')
    if argv[:1] == ['write']:
        return run('write')
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
