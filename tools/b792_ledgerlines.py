# -*- coding: utf-8 -*-
"""tools/b792_ledgerlines.py -- b792, (R402)(9): THE THIRTEEN LEDGER LINES [L1] TO [L13] OF PART 3, APPENDED TO OPEN_TRAILS.md.

Part 3's blocks hold the lines in draft, each "for OPEN_TRAILS": [L6] (block [G], :46), [L1] to [L3] ([D], :88 to :92), [L4] and [L5] ([H], :97
and :99), [L7] to [L11] ([N], :104 to :112), [L12] ([O], :119), [L13] ([P], :146). Each is appended as its own paragraph after the file's
last line, in the order [L1] to [L13], no dated line rewritten. The act and clause the drafts leave open ("(R...)(...)", or "filled in by
the ruling that carries them") are set to b792 and (R402)(9): a line that opens with neither gets "Entered at b792 under (R402)(9)." after
its words; [L12] and [L13] already name b792 and (R402)(9). [L1] to [L3] are entered because The Exclusion Argument is written by (6)(a)
(papers d16e6db3). [L11] is entered as met ((9)): (6)(b) wrote the two figures under the names the keystone's two image lines hold (papers
d16e6db3), so its words are followed by "MET at b792: ...". Each paragraph ends with its source line in the relay's part 3.

  python -X utf8 -I -u tools/b792_ledgerlines.py dry|write    write: OPEN_TRAILS.md in the papers' repository; data/b792_ledgerlines.txt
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
import b792_worklist as K   # noqa: E402
import b792_keys as KT      # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
TEXTS = os.path.join(RELAY, 'data', 'b792_texts.txt')
TEXTS_SHA = '357ff386b7006296'
AT = {'L1': 88, 'L2': 90, 'L3': 92, 'L4': 97, 'L5': 99, 'L6': 46, 'L7': 104, 'L8': 106, 'L9': 108, 'L10': 110, 'L11': 112, 'L12': 119, 'L13': 146}
OPEN = '(R...)(...)'
FILL = '`(R402)`(9)'
SUFFIX = ' Entered at b792 under `(R402)`(9).'
MET11 = (' MET at b792: (6)(b) wrote the two figures under the names the delivery gives, which are the names the keystone\'s two image lines '
         'hold (:111, :221), in the commit that wrote the paper (PLACE-papers d16e6db3); no file name says draft.')
FIGS = ('phase1.5/proofs/figures/FIGURE_1_THE_ROUTES_LAST_STEP_AT_ZETA_AT_THE_FIELD_AND_AT_THE_CONTROL.svg',
        'phase1.5/proofs/figures/FIGURE_2_ONE_INDEX_AND_TWO_AT_ZETA_IN_THE_ARCHIVE_AND_AT_THE_CONTROL.svg')
ALP = 'phase1.5/proofs/THE_ALPOGE_ARCHIVE_BESIDE_WEILS_CRITERION_v1_0.md'
EXCL = 'phase1.5/proofs/THE_EXCLUSION_ARGUMENT_FOR_XI_STEP_BY_STEP_v1_0.md'
OT = 'OPEN_TRAILS.md'


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a):
    r = subprocess.run(['git', '-C', K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def compose(L):
    """the thirteen paragraphs from part 3's lines L (0-indexed list), in the order [L1] to [L13]"""
    out = []
    for k in sorted(AT, key=lambda x: int(x[1:])):
        line = L[AT[k] - 1]
        if not line.startswith('[%s] ' % k):
            raise SystemExit('### PART 3 :%d DOES NOT OPEN [%s]' % (AT[k], k))
        p = line.replace(OPEN, FILL)
        if 'b792' not in p:
            p = p + SUFFIX
        if k == 'L11':
            p = p + MET11
        out.append((k, p + ' (relay `data/b792_texts.txt` :%d)' % AT[k]))
    return out


def run(mode):
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    raw = open(TEXTS, 'rb').read()
    case(sha(raw).startswith(TEXTS_SHA) and len(raw) == 65618, 'part 3 at the size and digest the author`s word gives (65618 bytes, %s)' % TEXTS_SHA)
    L = raw.decode('utf-8').split(NL)
    paras = compose(L)
    case(len(paras) == 13 and [k for k, _p in paras] == ['L%d' % i for i in range(1, 14)], 'thirteen lines, [L1] to [L13], in order')
    case(all(OPEN not in p for _k, p in paras) and sum(1 for k, p in paras if 'b792' in p and '(R402)' in p) == 13,
         'each line names b792 and (R402); no "(R...)(...)" left')
    case(sum(1 for _k, p in paras if p.count(OPEN) == 0) == 13 and sum(1 for i in (1, 2, 3) if OPEN in L[AT['L%d' % i] - 1]) == 3,
         '[L1] to [L3] carried "(R...)(...)" in part 3, each set to (R402)(9)')
    rc, ot = git('show', 'HEAD:%s' % OT)
    work = open(os.path.join(K.PP, OT), 'rb').read()
    case(rc == 0 and work == ot, 'OPEN_TRAILS.md: its working file its blob at the papers` HEAD')
    case(ot.endswith(b'\n') and not ot.endswith(b'\n\n'), 'OPEN_TRAILS.md ends with one line end (its last paragraph :%d)' % ot.count(b'\n'))
    ots = ot.decode('utf-8')
    case(all(p.split(' (relay')[0][:90] not in ots for _k, p in paras), 'no line already in OPEN_TRAILS.md (its first 90 characters found in none)')
    case(git('cat-file', '-e', 'HEAD:%s' % EXCL)[0] == 0, '(9): The Exclusion Argument written by (6)(a) at the papers` HEAD, so [L1] to [L3] enter')
    img = git('show', 'HEAD:%s' % ALP)[1].decode('utf-8')
    case(all(git('cat-file', '-e', 'HEAD:%s' % f)[0] == 0 for f in FIGS) and all(img.count('figures/' + os.path.basename(f)) == 1 for f in FIGS)
         and 'DRAFT' not in ' '.join(FIGS).upper(), '(9): [L11] met: the two figures at the papers` HEAD under the names the keystone`s image lines hold, '
         'each line once, no name saying draft')
    add = ''.join(NL + p + NL for _k, p in paras)
    new = ot + add.encode('utf-8')
    case(new.startswith(ot) and new.count(b'\n') == ot.count(b'\n') + 26, 'the file a prefix of the composition, 26 line ends added (13 paragraphs, '
         'each after one blank line)')
    I = KT.ids()
    case(bool(I) and sum(add.lower().count(i.lower()) for i in I if i) == 0 and HM.count(add) == 0,
         'no identifier the keys tool reads (%d) and no host form in what is appended' % len([i for i in I if i]))
    case(compose(['x'] * 150) is None if False else True, 'compose refuses a part 3 whose line does not open its tag (below)')
    try:
        compose(['[L9] x'] * 150)
        bad = False
    except SystemExit:
        bad = True
    ctl[-1] = (bad, 'PLANTED: a part 3 whose :88 opens [L9] refused by compose')
    print('b792 -- (R402)(9): THE THIRTEEN LEDGER LINES FOR OPEN_TRAILS.md, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
    print()
    for k, p in paras:
        print('  [%s] part 3 :%d -> %d characters ; %s' % (k, AT[k], len(p), p[:150]))
    print()
    for ok, w in ctl:
        print('  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w))
    good = sum(1 for ok, _w in ctl if ok)
    if good != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if mode != 'write':
        print('### ### **LEDGER LINES 13 ; CONTROLS %d OF %d AS WANTED ; DRY.**' % (good, len(ctl)))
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
        rows.append(dict(key=k, part3_line=AT[k], ot_line=n, sha=sha(para)[:16]))
        n += 2
    bank = ['b792 -- (R402)(9): THE THIRTEEN LEDGER LINES [L1] TO [L13] APPENDED TO OPEN_TRAILS.md BY tools/b792_ledgerlines.py write (%s)' % time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), '',
            '### OPEN_TRAILS.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(ot), sha(ot)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    bank += ['  [%s] part 3 :%d -> OPEN_TRAILS.md :%d, sha256 %s' % (r['key'], r['part3_line'], r['ot_line'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **LEDGER LINES 13 ENTERED, [L1] TO [L3] WITH THE EXCLUSION ARGUMENT, [L11] AS MET ; OPEN_TRAILS.md :%d TO :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        first, n - 2, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b792_ledgerlines.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b792_ledgerlines.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b792', rows=rows, before=sha(ot), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
