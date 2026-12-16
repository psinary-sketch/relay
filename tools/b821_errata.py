# -*- coding: utf-8 -*-
"""tools/b821_errata.py -- b821, (R431)(9)(b) AND (c): A DATED LINE FOR EACH OF THE TEN EDITIONS, THE DATED LINE [D1], AND THE FOUR
ENTRIES [E1] TO [E4], APPENDED TO ERRATA.md.
b820's tool for ERRATA under this act's name ((R431)(2)(da)), written whole by the Write tool from tools/b820_errata.py, its form kept;
committed before its run.

(9)(b): "For each edition this act writes, a dated line in ERRATA.md in the form of its dated lines of b820 (ERRATA.md :1645 to :1683),
saying which deposited edition the paper has or that it has none, and in a sentence what the edition changes; and the one dated line [D1]
of block [E], on the entry E-2026-12-16-1, which is appended and edits no line of that entry."
(9)(c): "THE FOUR ENTRIES [E1] TO [E4] of block [E], one for each paper of group M, each holding its paper's section word for word, in the
form of the entries E-2026-12-16-3 to E-2026-12-16-9: before filing, the seat sets the entry's text beside the section in the paper's edition
before this act, at the lines the entry gives; they agree, the entry is filed; they differ in a character, it is not filed, the difference
is printed and it goes to the navigator."

CHANGED FROM b820's: the ten papers of part 2 (data/b821_keys.txt, sha256 opening 34a72663b16a194c), the texts bank data/b821_texts.txt
(sha256 opening 352b3fa8); the editions' papers commit c8f08c35; part 2's REPLACE-LINE kind read beside REPLACE-PART; group M the four
papers PAIR, EXCL, PATHS and EPS, each entry's heading set beside the heading its entry quotes ("headed ..."), the two sections headed
Errata among them; no entry of the deposited edition (b820's [E1] and [E2] and their quoted runs are gone); the dated line [D1] appended
verbatim after the ten; the entries numbered E-2026-12-16-10 to -13, the next free numbers of the act's date (a control); the scan for a
deposit named in a whole edition reads "deposit" and "Zenodo" in any case and "DOI" as a word in capitals (b820's pattern, in any case,
finds "doing"; a planted control prints both).

  python -X utf8 -I -u tools/b821_errata.py dry|write    write: ERRATA.md in the papers' repository; data/b821_errata.txt and .json

No identifier or host form in what it appends (counted, never printed); no value of a zero; no git write; nothing fetched. A control not as
wanted holds the whole write; an entry not filed is no control and is printed with its cause.
"""
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import time

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b821_worklist as K   # noqa: E402
import b821_keys as KT      # noqa: E402
import b821_gate as GT      # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
DATE = '2026-12-16'
ER = 'ERRATA.md'
REG = 'REGISTRY.md'
ED = 'c8f08c35'   # ### the papers' commit of the ten editions (data/b821_steps.json, step 7)
KEYS = os.path.join(RELAY, 'data', 'b821_keys.txt')
KEYS_SHA = '34a72663b16a194c'
TEXTS = os.path.join(RELAY, 'data', 'b821_texts.txt')
TEXTS_SHA = '352b3fa8'
DEP_HEAD = '## For readers of the edition deposited in July 2026'
DEPOSIT_RX = re.compile(r'(?i:deposit|zenodo)|\bDOI\b')
NOTDEP_RX = re.compile(r'not deposited', re.I)
ROWDEP_RX = re.compile(r'Zenodo|DOI|PUBLISHED|deposited as')
LEVEL_CURRENCY = re.compile(r'currency → wave \([^)]*\)')
WANT_ORDER = ['SIMP', 'RES', 'LEVEL', 'INV', 'APTS', 'BAL', 'PAIR', 'EXCL', 'PATHS', 'EPS']
WITH_ITEMS = ['INV', 'BAL', 'EXCL']
# ### (the short title, the deposited edition or None, the REGISTRY row, the row's line (deposited) or None): b820's table for the same papers
INFO = {
    'SIMP': ('Simplicity of Riemann Zeros', None, '1.5b-6', None),
    'RES': ('The Residue of the Riemann Hypothesis', None, '1.5a-8', None),
    'LEVEL': ('The Level Curves of the Real Part of ξ', None, '1.5g-4', None),
    'INV': ('Invariance Barriers', None, '1.5h-8', None),
    'APTS': ('A Place to Stand', 'v5.10.2', 'd1-1', 83),
    'BAL': ('Balance and Positivity', None, '1.5c-16', None),
    'PAIR': ('The Pair {2, 3} and the Seven Quadratic Fields of Conductor Dividing 24', None, '1.5e-7', None),
    'EXCL': ('The Exclusion Argument for ξ(s), Step by Step', None, '1.5a-9', None),
    'PATHS': ('Paths to the critical line', None, '1.5a-5', None),
    'EPS': ('The Control at Discriminant −23', None, '1.5c-24', None),
}
# ### group M: the paper's key, its block [En] in the texts, its entry's number, and the line of its predecessor's section (each the entry's own cite)
GROUP_M = {'PAIR': ('PR-M1', 1, 10, 134), 'EXCL': ('EX-M1', 2, 11, 182), 'PATHS': ('PA-M1', 3, 12, 344), 'EPS': ('CT-M1', 4, 13, 587)}


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def version(path):
    m = re.search(r'_v(\d+(?:_\d+)*)\.md$', path)
    return 'v' + m.group(1).replace('_', '.')


def upper(title):
    """the heading's capitals; xi and xi(s) kept in small letters (b814's mend)"""
    return title.upper().replace('Ξ(S)', 'ξ(s)').replace('Ξ', 'ξ')


def pred_path(key):
    return GT.EDITIONS[key].rsplit('/', 1)[0] + '/' + GT.EARLIER[key]


def part2_keys(text):
    """{paper key: [(id, description)]} from part 2, each source by its predecessor's file name; REPLACE-PART and REPLACE-LINE"""
    out, cur = {}, None
    for l in text.split(NL):
        m = re.match(r'==== (\S+) ====$', l)
        if m:
            cur = [k for k in GT.ORDER if m.group(1).endswith('/' + GT.EARLIER[k])]
            cur = cur[0] if len(cur) == 1 else None
            if cur:
                out[cur] = []
            continue
        m = re.match(r'KEY (\S+) \| REPLACE-(?:PART|LINE) \| (.*)$', l)
        if m and cur:
            out[cur].append((m.group(1), m.group(2).split(' | ')[0]))
    return out


def items_of(key):
    t = io.open(os.path.join(RELAY, 'data', 'b821_gate_read_%s.txt' % key), encoding='utf-8').read()
    L = [l for l in t.split(NL) if l.startswith('## THE ITEMS: ')]
    return int(L[0].split()[3]) if len(L) == 1 else None


def change(key, keys):
    ks = [(i, d) for i, d in keys if not re.search(r'-V\d+$', i)]
    nv = len(keys) - len(ks)
    s = ('The edition takes %d key%s of part 2 beside its version key%s: %s.' % (
        len(ks), '' if len(ks) == 1 else 's', '' if nv == 1 else 's', '; '.join('%s (%s)' % (d, i) for i, d in ks)))
    n = items_of(key)
    if n == 0:
        s += (' Its gate printed no item, and it entered the gated repository by `(R431)`(6)(d) (relay `data/b821_gate_read_%s.txt`, '
              '`data/b821_safe.txt`).' % key)
    else:
        s += (' Its gate printed %d item%s, which the closing carries to a short papers act, and it entered the gated repository on the '
              'author\'s answer to the question of `(R431)`(6)(e) (relay `data/b821_gate_read_%s.txt`, `data/b821_author_answers.txt`).'
              % (n, '' if n == 1 else 's', key))
    return s


def block(TL, name):
    """the lines of block [name] of the texts, between its marker and the next, trailing blanks off"""
    a = TL.index('---- [%s] ----' % name)
    b = a + 1
    while not TL[b].startswith('---- '):
        b += 1
    B = TL[a + 1:b]
    while B and not B[-1].strip():
        B.pop()
    return B


def account(B):
    """an entry of group M: its account, the lines after 'word for word as ... held it:' up to the line **The correction:**"""
    i = [j for j, l in enumerate(B) if l.startswith("**What is true:** the section's own account, word for word as ")]
    k = [j for j, l in enumerate(B) if l.startswith('**The correction:**')]
    if len(i) != 1 or len(k) != 1:
        return None
    A = B[i[0] + 1:k[0]]
    while A and not A[0].strip():
        A.pop(0)
    while A and not A[-1].strip():
        A.pop()
    return A


def first_diff(A, P):
    for j in range(max(len(A), len(P))):
        a = A[j] if j < len(A) else '<none>'
        p = P[j] if j < len(P) else '<none>'
        if a != p:
            c = next((x for x in range(min(len(a), len(p))) if a[x] != p[x]), min(len(a), len(p)))
            return 'line %d of the account, character %d: entry %r / edition %r' % (j + 1, c + 1, a[max(0, c - 30):c + 30], p[max(0, c - 30):c + 30])
    return None


def run(mode):
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    case(list(GT.ORDER) == WANT_ORDER and set(INFO) == set(GT.ORDER), 'the ten papers in (6)`s order, the gate tool`s ORDER')
    case(all(INFO[k][0].lower() in GT.TITLES[k].lower() for k in GT.ORDER), 'each short title read inside its edition`s own head title')
    kraw = open(KEYS, 'rb').read()
    traw = open(TEXTS, 'rb').read()
    case(sha(kraw).startswith(KEYS_SHA) and sha(traw).startswith(TEXTS_SHA), 'part 2 and the texts bank at their banked bytes (%s, %s)' % (KEYS_SHA, TEXTS_SHA))
    PK = part2_keys(kraw.decode('utf-8'))
    nV = sum(1 for v in PK.values() for i, _d in v if re.search(r'-V\d+$', i))
    nM = sum(1 for v in PK.values() for i, _d in v if re.search(r'-M\d+$', i))
    nP = sum(1 for v in PK.values() for i, _d in v if re.search(r'-P\d+$', i))
    case(set(PK) == set(GT.ORDER) and sum(len(v) for v in PK.values()) == 23 and (nP, nM, nV) == (8, 4, 11),
         'part 2 read: 23 keys in 10 papers, group P %d, group M %d, version %d' % (nP, nM, nV))
    case(all(items_of(k) is not None for k in GT.ORDER) and sorted(k for k in GT.ORDER if items_of(k)) == sorted(WITH_ITEMS),
         'each gate read holds its line THE ITEMS once; items in the three of the question of (6)(e) and in no other')
    rc, er = git('show', 'HEAD:%s' % ER)
    work = open(os.path.join(K.PP, ER), 'rb').read()
    case(rc == 0 and work == er, 'ERRATA.md: its working file its blob at the papers` HEAD')
    case(er.endswith(b'\n') and not er.endswith(b'\n\n'), 'ERRATA.md ends with one line end (its last line :%d)' % er.count(b'\n'))
    ers = er.decode('utf-8')
    EL = ers.split(NL)
    case(not re.search(r'\bb821\b', ers) and ers.count('## E-2026-12-16-9 -- ') == 1 and ers.count('## E-2026-12-16-1 -- ') == 1
         and not re.search(r'## E-2026-12-16-1\d -- ', ers), 'ERRATA.md holds no line of b821; E-2026-12-16-1 and -9 stand once and no -10 or above (the next free -10)')
    case(EL[1644].startswith('**Dated line (2026-12-16, b820, `(R430)`(9)(b)) — THE PAIR {2, 3}') and EL[1712].startswith('## E-2026-12-16-3 -- '),
         'ERRATA :1645 the form`s dated line, :1713 the form`s entry')
    rr, reg = git('show', 'HEAD:%s' % REG)
    RL = reg.decode('utf-8').split(NL)
    TL = traw.decode('utf-8').split(NL)
    E = dict((n, block(TL, 'E%d' % n)) for n in range(1, 5))
    D1 = block(TL, 'D1')
    case(all(E[n] and E[n][0].startswith('## E-2026-12-16-%d -- ' % (9 + n)) and E[n][2].startswith('**Filed:** 2026-12-16, under `(R431)`(9)(c)')
             and E[n][-1].startswith('**Status:**') for n in E), 'the four entries of the texts, each its heading E-2026-12-16-10 to -13, its line Filed and its line Status')
    case(len(D1) == 1 and D1[0].startswith('2026-12-16, under `(R431)`(9)(b), on the entry E-2026-12-16-1: '),
         'the dated line [D1] one line, on the entry E-2026-12-16-1')
    # ### the entries' checks: filed or not, with cause
    filed, cause = {}, {}
    for key, (mk, n, num, at) in GROUP_M.items():
        B = E[n]
        m = re.search(r'\(`([^`]+\.md)` :(\d+) to :(\d+)\)', B[4] if len(B) > 4 else '')
        hm = re.search(r'section headed "(.+?)" \(`', B[4] if len(B) > 4 else '')
        pp = pred_path(key)
        rcp, pb = git('show', 'HEAD:%s' % pp)
        PL = pb.decode('utf-8').split(NL) if rcp == 0 else []
        ok_cite = bool(m) and m.group(1) == GT.EARLIER[key] and int(m.group(2)) == at
        ok_head = bool(hm) and bool(PL) and PL[at - 1].startswith('#') and PL[at - 1].lstrip('#').strip() == hm.group(1)
        A = account(B)
        if not (ok_cite and ok_head and A is not None and mk in B[2]):
            filed[n] = False
            cause[n] = 'its cite, its heading, its key or its account not read as wanted (cite %s, heading %s, key %s, account %s)' % (
                ok_cite, ok_head, mk in B[2], A is not None)
            continue
        b = int(m.group(3))
        P = PL[at:b]
        while P and not P[0].strip():
            P.pop(0)
        while P and not P[-1].strip():
            P.pop()
        d = first_diff(A, P)
        filed[n] = d is None and key in GT.EDITIONS
        cause[n] = ('the account equal to `%s` :%d to :%d, %d lines, character by character, under its heading at :%d' % (pp, at + 1, b, len(A), at)) if d is None else ('DIFFERS: ' + d)
    case(sorted(filed) == [1, 2, 3, 4], 'a disposition for each of the four entries')
    # ### the dated lines
    lines = []
    for key in GT.ORDER:
        title, depv, row, rowline = INFO[key]
        path = GT.EDITIONS[key]
        v = version(path)
        rcp, pb = git('show', '%s:%s' % (ED, path))
        rch, ph = git('show', 'HEAD:%s' % path)
        PL = pb.decode('utf-8').split(NL)
        case(rcp == 0 and rch == 0 and pb == ph and bool(pb), '%s: the edition at the papers` %s and at HEAD, equal' % (key, ED))
        title_h = upper(title)
        if depv:
            hs = [j for j, l in enumerate(PL) if l == DEP_HEAD]
            j = hs[0] if len(hs) == 1 else None
            sect = []
            if j is not None:
                e = j + 1
                while e < len(PL) and not PL[e].startswith('#'):
                    e += 1
                sect = list(range(j, e))
            at = next((x + 1 for x in sect if depv in PL[x]), None)
            case(j is not None and at is not None, '%s: its one heading For readers of the edition deposited in July 2026 at :%s, its section naming %s at :%s'
                 % (key, j + 1 if j is not None else None, depv, at))
            cells = [c.strip() for c in RL[rowline - 1].split('|')]
            case(len(cells) > 5 and cells[1] == row and cells[4] == 'v5.18' and 'v5.10.2' in RL[rowline - 1],
                 '%s: REGISTRY :%d is row %s and gives the version %s' % (key, rowline, row, depv))
            h = '**Dated line (%s, b821, `(R431)`(9)(b)) — %s %s: ITS DEPOSITED EDITION IS %s.**' % (DATE, title_h, v, depv)
            body = ('%s %s (`%s`, the papers\' %s) is written by part 2\'s keys of `(R431)`; its deposited edition is %s, deposited in July 2026, '
                    'the one its own section "For readers of the edition deposited in July 2026" names (`%s:%s`), and REGISTRY row %s gives that '
                    'version (`REGISTRY.md:%d`).' % (title, v, path, ED, depv, path, at, row, rowline))
        else:
            h = '**Dated line (%s, b821, `(R431)`(9)(b)) — %s %s: NO DEPOSITED EDITION.**' % (DATE, title_h, v)
            heads = [j for j, l in enumerate(PL) if l.startswith('#') and ('For readers of' in l or l.lstrip('#').strip() == 'Errata')]
            if key in GROUP_M:
                mk, n, num, at = GROUP_M[key]
                pp = pred_path(key)
                PP_ = git('show', 'HEAD:%s' % pp)[1].decode('utf-8').split(NL)
                sec = PP_[at - 1].lstrip('#').strip()
                case(not heads and PP_[at - 1].startswith('#'), '%s: the edition holds no section for readers of earlier writing or of errata; '
                     'its predecessor`s at :%d, taken out by %s' % (key, at, mk))
                where = ('stands word for word as entry E-2026-12-16-%d, filed after these lines' % num) if filed[n] else (
                    'is the text of entry E-2026-12-16-%d, not filed at this act (relay `data/b821_errata.txt`)' % num)
                body = ('%s %s (`%s`, the papers\' %s) is written by part 2\'s keys of `(R431)`; the paper has none: its section "%s" (`%s:%d`), '
                        'which spoke of writing that was not deposited, is taken out whole by key %s and %s, and REGISTRY row %s, '
                        'read with its row updates, names no deposit.' % (title, v, path, ED, sec, pp, at, mk, where, row))
            else:
                whole = pb.decode('utf-8')
                case(not heads and not DEPOSIT_RX.search(NOTDEP_RX.sub('', whole)),
                     '%s: no section for readers of an earlier edition or of errata, and no deposit named in the whole edition ("not deposited" set '
                     'aside: %d)' % (key, len(NOTDEP_RX.findall(whole))))
                body = ('%s %s (`%s`, the papers\' %s) is written by part 2\'s keys of `(R431)`; the paper has none: it holds no section for readers '
                        'of an earlier edition and names no deposit, and REGISTRY row %s, read with its row updates, names no deposit.' % (title, v, path, ED, row))
            rows_of = [l for l in RL if re.search(r'(\(|\| )%s(;|\s\|)' % re.escape(row), l)]
            if key == 'LEVEL':
                rows_of = [LEVEL_CURRENCY.sub('', l) for l in rows_of]
            case(bool(rows_of) and not any(ROWDEP_RX.search(l) for l in rows_of),
                 '%s: REGISTRY row %s with its row updates (%d lines) names no deposit' % (key, row, len(rows_of)))
        lines.append(h + ' ' + body + ' ' + change(key, PK[key]) + ' No entry is filed by this line.')
    case(len(lines) == 10 and sum(1 for l in lines if 'ITS DEPOSITED EDITION IS' in l.split('**')[1]) == 1
         and sum(1 for l in lines if 'NO DEPOSITED EDITION' in l.split('**')[1]) == 9, 'ten dated lines: one names a deposited edition, nine say the paper has none')
    paras = lines + [D1[0]]
    case(all(l.count('`') % 2 == 0 for l in paras) and '`a` b`'.count('`') % 2 == 1,
         'each dated line`s code spans closed (an even count of backticks) ; PLANTED: an odd count is found')
    ents = [E[n] for n in range(1, 5) if filed[n]]
    add = ''.join(NL + p + NL for p in paras) + ''.join(NL + NL.join(B) + NL for B in ents)
    new = er + add.encode('utf-8')
    case(new.startswith(er) and new.count(b'\n') == er.count(b'\n') + 22 + sum(1 + len(B) for B in ents),
         'the file a prefix of the composition, %d line ends added' % (22 + sum(1 + len(B) for B in ents)))
    I = KT.ids()
    case(bool(I) and sum(add.lower().count(i.lower()) for i in I if i) == 0 and HM.count(add) == 0,
         'no identifier the keys tool reads (%d) and no host form in what is appended' % len([i for i in I if i]))
    case(not re.search(r'\d+\.\d{5,}', add), 'no figure with five or more places in what is appended (no value of a zero)')
    case('Ξ' not in add, 'no capital Xi in what is appended')
    # ### PLANTED (negative): the checks can fail
    A4 = account(E[4])
    case(A4 is not None and first_diff(A4[:-1] + [A4[-1] + 'x'], A4) is not None and first_diff(A4, A4) is None,
         'PLANTED: an account with one character added differs, and an account equals itself')
    cells_bad = [c.strip() for c in RL[89].split('|')]
    case(cells_bad[4] != 'v2.3', 'PLANTED (negative): REGISTRY :90 read for v2.3 fails (the row check can fail)')
    case(DEPOSIT_RX.search('DOI 10.1') and DEPOSIT_RX.search('the edition Deposited') and DEPOSIT_RX.search('Zenodo')
         and not DEPOSIT_RX.search('doing different work') and re.search(r'deposit|Zenodo|DOI', 'doing', re.I),
         'PLANTED: the deposit pattern finds DOI, deposited and Zenodo and not "doing", which b820`s pattern finds')
    print('b821 -- (R431)(9)(b) AND (c): THE DATED LINES AND THE ENTRIES OF ERRATA, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
    print()
    for p in paras:
        print('  ' + (p if mode != 'write' else p[:200]))   # ### the dry prints each line whole, for the read by hand before the write
    print()
    for n in range(1, 5):
        print('  [E%d] E-2026-12-16-%d %s: %s' % (n, 9 + n, 'FILED' if filed[n] else 'NOT FILED', cause[n]))
    print()
    for ok, w in ctl:
        print('  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w))
    good = sum(1 for ok, _w in ctl if ok)
    nf = sum(1 for n in filed if filed[n])
    if good != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if mode != 'write':
        print('### ### **DATED LINES 10 AND [D1] ; ENTRIES TO BE FILED %d OF 4 ; CONTROLS %d OF %d AS WANTED ; DRY.**' % (nf, good, len(ctl)))
        return 0
    p = os.path.join(K.PP, ER)
    with open(p + '.tmp', 'wb') as f:
        f.write(new)
    os.replace(p + '.tmp', p)
    back = open(p, 'rb').read()
    eq = back == new
    first = er.count(b'\n') + 2
    rows = []
    n_ = first
    for key, para in zip(GT.ORDER, lines):
        rows.append(dict(item='dated line %s' % key, er_line=n_, lines=1, deposited=INFO[key][1], sha=sha(para)[:16]))
        n_ += 2
    rows.append(dict(item='dated line [D1] on E-2026-12-16-1', er_line=n_, lines=1, deposited=None, sha=sha(D1[0])[:16]))
    n_ += 2
    for n in range(1, 5):
        if filed[n]:
            rows.append(dict(item='entry E-2026-12-16-%d' % (9 + n), er_line=n_, lines=len(E[n]), filed=True, cause=cause[n], sha=sha(NL.join(E[n]))[:16]))
            n_ += 1 + len(E[n])
        else:
            rows.append(dict(item='entry E-2026-12-16-%d' % (9 + n), filed=False, cause=cause[n]))
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    bank = ['b821 -- (R431)(9)(b) AND (c): THE TEN DATED LINES, [D1] AND THE ENTRIES OF BLOCK [E] APPENDED TO ERRATA.md BY tools/b821_errata.py write (%s)' % stamp, '',
            '### ERRATA.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(er), sha(er)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    for r in rows:
        if r.get('filed') is False:
            bank.append('  %s NOT FILED: %s' % (r['item'], r['cause']))
        elif 'filed' in r:
            bank.append('  %s FILED -> ERRATA.md :%d (%d lines), sha256 %s ; %s' % (r['item'], r['er_line'], r['lines'], r['sha'], r['cause']))
        else:
            bank.append('  %s (%s) -> ERRATA.md :%d (1 line), sha256 %s' % (r['item'], 'deposited ' + r['deposited'] if r['deposited'] else 'none deposited', r['er_line'], r['sha']))
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **DATED LINES 10 AND [D1] ; ENTRIES FILED %d OF 4 ; ERRATA.md :%d TO :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        nf, first, n_ - 2, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b821_errata.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b821_errata.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b821', rows=rows, before=sha(er), after=sha(new), read_back=eq), f, indent=1, ensure_ascii=False)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
