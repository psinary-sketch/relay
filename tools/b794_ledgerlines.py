# -*- coding: utf-8 -*-
"""tools/b794_ledgerlines.py -- b794, (R404)(9) and (6)(f): THE THREE LEDGER LINES [L1] TO [L3] OF BLOCK [L] AND THE TWO CLOSING LINES OF
(6)(f), APPENDED TO OPEN_TRAILS.md. From tools/b792_ledgerlines.py, its form kept.

Block [L] of the texts bank holds the three lines (relay data/b794_texts.txt :7 to :9), each "for OPEN_TRAILS". Each is appended as its own
paragraph after the file's last line, in the order [L1] to [L3], no dated line rewritten; a line that does not name b794 gets "Entered at b794
under `(R404)`(9)." after its words ([L2] alone). Then the two closing lines (6)(f) orders where the Alpöge paper has entered: the fact item at
OPEN_TRAILS :20601 and the line [K7] at :20703, each in the form the file's earlier closing lines take ("... CLOSED at bNNN under ..."), its
words the seat's, naming only what the banks show: the paper's entry and the answer it entered on. Each paragraph ends with its source.

  python -X utf8 -I -u tools/b794_ledgerlines.py dry|write    write: OPEN_TRAILS.md in the papers' repository; data/b794_ledgerlines.txt
                                                              and .json

No identifier or host form in what it appends (counted, never printed); no git write; nothing fetched. A control not as wanted holds the
whole write. Committed before its run.
"""
import hashlib
import io
import json
import os
import subprocess
import sys
import time

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b794_worklist as K   # noqa: E402
import b794_keys as KT      # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
TEXTS = os.path.join(RELAY, 'data', 'b794_texts.txt')
TEXTS_SHA = '862f9e40'
AT = {'L1': 7, 'L2': 8, 'L3': 9}
SUFFIX = ' Entered at b794 under `(R404)`(9).'
OT = 'OPEN_TRAILS.md'
SAFE = os.path.join(os.path.dirname(RELAY), 'Leveled-Foundations-Safe')
ALP = 'phase1.5/proofs/THE_ALPOGE_ARCHIVE_BESIDE_WEILS_CRITERION_v1_1.md'
ALP_SAFE = 'THE_ALPOGE_ARCHIVE_BESIDE_WEILS_CRITERION_v1_1.md'
ALP_GATED = '432810ff'
ANSWERS = os.path.join(RELAY, 'data', 'b794_author_answers.txt')
ALP_ANSWER = 'Does the Alpöge paper enter the gated repository?"="Enter it, items carried"'
OPENS = {20601: "A FACT ITEM FOR THE NAVIGATOR'S SEAT, entered at b781 under `(R391)`(8), part 3's [J3] as written",
         20703: "[K7] THE ALPÖGE KEYSTONE, STAGE TWO: "}
CLOSE = [
    ('C20601',
     "THE FACT ITEM AT OPEN_TRAILS :20601 CLOSED at b794 under `(R404)`(6)(f): b781's fact item for the navigator's seat, the keystone draft on "
     "the Alpöge archive beside the criterion and its control. The paper stands written and entered: `%s` (v1.1, the papers' 59415548), "
     "entered in the gated repository at this act (its 432810ff) on the author's answer to the second question of (6)(d), \"Enter it, items "
     "carried\" (relay `data/b794_author_answers.txt`); its four items, carried to its next edition by lines of the closing, stand in relay "
     "`data/b794_gate_read_ALP.txt`." % ALP),
    ('C20703',
     "[K7] AT OPEN_TRAILS :20703 CLOSED at b794 under `(R404)`(6)(f): the line on the Alpöge keystone's second stage. The keystone entered the "
     "gated repository at this act as v1.1 (`%s`, the gated repository's 432810ff) on the author's answer to the second question of (6)(d) "
     "(relay `data/b794_author_answers.txt`). The seat did not read at this act whether the key P1b for Paths to the Critical Line, the pole "
     "conditions of the archive at the control and the fifth draft's body each stand in v1.1; what the gate read of the paper prints is in "
     "relay `data/b794_gate_read_ALP.txt`." % ALP),
]


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def compose(L):
    """the three paragraphs from the texts' lines L, in the order [L1] to [L3], then the two closing lines"""
    out = []
    for k in sorted(AT, key=lambda x: int(x[1:])):
        line = L[AT[k] - 1]
        if not line.startswith('[%s] ' % k):
            raise SystemExit('### THE TEXTS :%d DO NOT OPEN [%s]' % (AT[k], k))
        p = line
        if 'b794' not in p:
            p = p + SUFFIX
        out.append((k, p + ' (relay `data/b794_texts.txt` :%d)' % AT[k]))
    out += CLOSE
    return out


def run(mode):
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    raw = open(TEXTS, 'rb').read()
    case(sha(raw).startswith(TEXTS_SHA), 'the texts bank at its banked bytes (%d bytes, sha256 opening %s)' % (len(raw), TEXTS_SHA))
    L = raw.decode('utf-8').split(NL)
    paras = compose(L)
    case([k for k, _p in paras] == ['L1', 'L2', 'L3', 'C20601', 'C20703'], 'five paragraphs: [L1] to [L3] in order, then the two closing lines')
    case(all('b794' in p and '(R404)' in p for _k, p in paras), 'each paragraph names b794 and (R404)')
    case(sum(1 for k, p in paras if p.endswith(SUFFIX + ' (relay `data/b794_texts.txt` :%d)' % AT.get(k, 0))) == 1
         and SUFFIX not in dict(paras)['L1'] and SUFFIX not in dict(paras)['L3'], '[L2] alone takes the suffix; [L1] and [L3] name b794 in their words')
    rc, ot = git('show', 'HEAD:%s' % OT)
    work = open(os.path.join(K.PP, OT), 'rb').read()
    case(rc == 0 and work == ot, 'OPEN_TRAILS.md: its working file its blob at the papers` HEAD')
    case(ot.endswith(b'\n') and not ot.endswith(b'\n\n'), 'OPEN_TRAILS.md ends with one line end (its last paragraph :%d)' % ot.count(b'\n'))
    ots = ot.decode('utf-8')
    OL = ots.split(NL)
    for n, w in sorted(OPENS.items()):
        case(OL[n - 1].startswith(w), '(6)(f): OPEN_TRAILS :%d opens as the ruling names it ("%s...")' % (n, w[:40]))
    case(all(p.split(' (relay')[0][:90] not in ots for _k, p in paras), 'no line already in OPEN_TRAILS.md (its first 90 characters found in none)')
    case(ots.count('CLOSED at b794') == 0 and ots.count(':20601 CLOSED') == 0 and ots.count('[K7] AT OPEN_TRAILS :20703 CLOSED') == 0,
         'neither item closed before in the file')
    case(git('cat-file', '-e', 'HEAD:%s' % ALP)[0] == 0, '(6)(f): the Alpöge paper v1.1 at the papers` HEAD')
    rcs, tip = git('rev-parse', 'HEAD', repo=SAFE)
    case(rcs == 0 and git('cat-file', '-e', 'HEAD:%s' % ALP_SAFE, repo=SAFE)[0] == 0
         and git('merge-base', '--is-ancestor', ALP_GATED, 'HEAD', repo=SAFE)[0] == 0
         and git('cat-file', '-e', '%s:%s' % (ALP_GATED, ALP_SAFE), repo=SAFE)[0] == 0
         and git('cat-file', '-e', '%s^:%s' % (ALP_GATED, ALP_SAFE), repo=SAFE)[0] != 0,
         '(6)(f): the Alpöge paper entered the gated repository at %s (absent at its parent) and stands at the clone`s HEAD %s' % (
             ALP_GATED, tip.decode().strip()[:8]))
    ans = io.open(ANSWERS, encoding='utf-8').read()
    case(ans.count(ALP_ANSWER) == 1, '(6)(f): the author`s answer "Enter it, items carried" to the second question read once in the answers bank')
    add = ''.join(NL + p + NL for _k, p in paras)
    new = ot + add.encode('utf-8')
    case(new.startswith(ot) and new.count(b'\n') == ot.count(b'\n') + 10, 'the file a prefix of the composition, 10 line ends added (5 paragraphs, '
         'each after one blank line)')
    I = KT.ids()
    case(bool(I) and sum(add.lower().count(i.lower()) for i in I if i) == 0 and HM.count(add) == 0,
         'no identifier the keys tool reads (%d) and no host form in what is appended' % len([i for i in I if i]))
    try:
        compose(['[L3] x'] * 20)
        bad = False
    except SystemExit:
        bad = True
    case(bad, 'PLANTED: a texts bank whose :7 opens [L3] refused by compose')
    case(not ('ZZ-NOT-A-LINE' in OL[20600]), 'PLANTED (negative): an opening the line does not hold is not found (the check of :20601 can fail)')
    print('b794 -- (R404)(9), (6)(f): THE LEDGER LINES AND THE CLOSING LINES FOR OPEN_TRAILS.md, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
    print()
    for k, p in paras:
        print('  [%s] %d characters ; %s' % (k, len(p), p[:150]))
    print()
    for ok, w in ctl:
        print('  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w))
    good = sum(1 for ok, _w in ctl if ok)
    if good != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if mode != 'write':
        print('### ### **LEDGER LINES 3 AND CLOSING LINES 2 ; CONTROLS %d OF %d AS WANTED ; DRY.**' % (good, len(ctl)))
        return 0
    p = os.path.join(K.PP, OT)
    with open(p + '.tmp', 'wb') as f:
        f.write(new)
    os.replace(p + '.tmp', p)
    back = open(p, 'rb').read()
    eq = back == new
    first = ot.count(b'\n') + 2
    rows = []
    n = first
    for k, para in paras:
        rows.append(dict(key=k, texts_line=AT.get(k), ot_line=n, sha=sha(para)[:16]))
        n += 2
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    bank = ['b794 -- (R404)(9), (6)(f): THE THREE LEDGER LINES [L1] TO [L3] AND THE TWO CLOSING LINES APPENDED TO OPEN_TRAILS.md BY tools/b794_ledgerlines.py write (%s)' % stamp, '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    bank += ['  [%s] %s -> OPEN_TRAILS.md :%d, sha256 %s' % (r['key'], 'texts :%d' % r['texts_line'] if r['texts_line'] else 'the seat`s words, (6)(f)', r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 3 AND CLOSING LINES 2 ENTERED ; OPEN_TRAILS.md :%d TO :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        first, n - 2, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b794_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b794_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b794', rows=rows, before=sha(ot), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
