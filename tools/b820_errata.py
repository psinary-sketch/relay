# -*- coding: utf-8 -*-
"""tools/b820_errata.py -- b820, (R430)(9)(b) AND (c): A DATED LINE FOR EACH OF THE TWENTY EDITIONS, AND THE NINE ENTRIES [E1] TO [E9],
APPENDED TO ERRATA.md.
b817's tool for ERRATA under this act's name ((R430)(2)(cx)), written whole by the Write tool from tools/b814_errata.py, whose twenty dated
lines it keeps in form (b814 wrote twenty editions of the same twenty papers), with tools/b815_errata.py's way of filing an entry from the
texts bank; committed before its run.

(9)(b): "For each edition this act writes, a dated line in ERRATA.md in the form of its dated lines of 15 and 16 December 2026 (ERRATA.md :1611
to :1623, :1639 to :1643), saying which deposited edition the paper has or that it has none, and in a sentence what the edition changes."
THE SENTENCE OF WHAT THE EDITION CHANGES is composed from part 2 itself (data/b820_keys.txt): each key of the paper but its version keys, by
its own description and its id, and the gate's verdict from the seat's gate read (its line THE ITEMS) with the clause the paper entered by.
A paper with a deposited edition names it and the line of its section "For readers of the edition deposited in July 2026" that names it, with
its REGISTRY row; a paper with none names its section for readers of an earlier edition, or says it holds none; each of the seven papers of
group M names the section its key M1 takes out, at its predecessor's line, and the entry that holds it.

(9)(c): THE NINE ENTRIES of block [E], from the texts bank (data/b820_texts.txt) as banked, each filed in the form of E-2026-12-15-1. [E1]
and [E2]: each quoted run set beside its line of the deposited edition as the papers' repository holds it
(outputs/DEPOSITED-v1.1.2/A_Place_to_Stand.md); a run not standing at its line: the entry is not filed and both are printed. [E3] to [E9]:
the entry's account set beside the section of the paper's edition before this act at the lines the entry gives, character by character; a
difference: the entry is not filed and the first difference is printed. The numbers are the texts' own, E-2026-12-16-1 to -9, the first
free numbers of the act's date (no entry of that date stands in ERRATA.md, a control).

  python -X utf8 -I -u tools/b820_errata.py dry|write    write: ERRATA.md in the papers' repository; data/b820_errata.txt and .json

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
import b820_worklist as K   # noqa: E402
import b820_keys as KT      # noqa: E402
import b820_gate as GT      # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
DATE = '2026-12-16'
ER = 'ERRATA.md'
REG = 'REGISTRY.md'
ED = 'db963091'   # ### the papers' commit of the twenty editions (data/b820_steps.json, step 8)
KEYS = os.path.join(RELAY, 'data', 'b820_keys.txt')
KEYS_SHA = '1fb386993875773f'
TEXTS = os.path.join(RELAY, 'data', 'b820_texts.txt')
TEXTS_SHA = 'dc3a48ef'
DEPOSITED = 'outputs/DEPOSITED-v1.1.2/A_Place_to_Stand.md'
DEP_HEAD = '## For readers of the edition deposited in July 2026'
DEPOSIT_RX = re.compile(r'deposit|Zenodo|DOI', re.I)
NOTDEP_RX = re.compile(r'not deposited', re.I)
ROWDEP_RX = re.compile(r'Zenodo|DOI|PUBLISHED|deposited as')
LEVEL_CURRENCY = re.compile(r'currency → wave \([^)]*\)')
# ### (the short title, the deposited edition or None, the REGISTRY row, the row's line (deposited) or None): b814's table for the same twenty
INFO = {
    'EPS': ('The Control at Discriminant −23', None, '1.5c-24', None),
    'OPP': ('Weil Positivity Is Equivalent to the Riemann Hypothesis', 'v1.0', 'd1-8', 90),
    'WSC': ('Which Structure Confines the Zeros?', 'v2.3', 'd1-3', 85),
    'INV': ('Invariance Barriers', None, '1.5h-8', None),
    'SI': ('Spectral Inertness of the Product Formula', 'v2.3', 'd1-4', 86),
    'PATHS': ('Paths to the critical line', None, '1.5a-5', None),
    'ALP': ("The Alpöge Archive Beside Weil's Criterion and Its Control at Discriminant −23", None, '1.5a-12', None),
    'EXCL': ('The Exclusion Argument for ξ(s), Step by Step', None, '1.5a-9', None),
    'US': ('The Unconditional Surround of ξ', None, '1.5a-6', None),
    'BAL': ('Balance and Positivity', None, '1.5c-16', None),
    'SEVEN': ('The Instructions in the Specification of ξ(s)', 'v3.3', 'd1-5', 87),
    'PAIR': ('The Pair {2, 3} and the Seven Quadratic Fields of Conductor Dividing 24', None, '1.5e-7', None),
    'ARITY': ('Index Arity at the Critical Line', None, '1.5a-7', None),
    'APTS': ('A Place to Stand', 'v5.10.2', 'd1-1', 83),
    'RES': ('The Residue of the Riemann Hypothesis', None, '1.5a-8', None),
    'LEVEL': ('The Level Curves of the Real Part of ξ', None, '1.5g-4', None),
    'SIL': ('The Silence of Foundations', 'v2.3', 'd1-7', 89),
    'EXH': ('Exhaustive Enumeration as a Mathematical Method', 'v2.3', 'd1-2', 84),
    'THIRD': ('The Third Identity Element of Arithmetic', 'v2.3', 'd1-6', 88),
    'SIMP': ('Simplicity of Riemann Zeros', None, '1.5b-6', None),
}
# ### group M: the paper's key, its entry's number in block [E], and the line of its predecessor's section (b814's table; each the entry's own cite)
GROUP_M = {'BAL': ('BP-M1', 3, 162), 'ARITY': ('IA-M1', 4, 123), 'INV': ('IB-M1', 5, 182), 'SIMP': ('SZ-M1', 6, 147),
           'LEVEL': ('LC-M1', 7, 145), 'RES': ('RR-M1', 8, 279), 'US': ('US-M1', 9, 227)}
# ### [E1] and [E2]: each quoted run, the deposited edition's line the entry gives for it (read by the Read tool at each line before typing)
QUOTES = (
    (1, 939, "The seven classes are independent: no class's exclusion depends on another class's result"),
    (1, 939, 'The independence is structural'),
    (1, 939, "for each pair (Cᵢ, Cⱼ), there exists a function satisfying one class's constraints but not the other's"),
    (1, 840, 'a determinate number of independent structural constraints'),
    (1, 129, 'inter-class independence'),
    (1, 352, 'independently identifies the critical line or is spectrally silent'),
    (1, 1117, 'independent constraints vanishing simultaneously'),
    (2, 428, 'Three lemmas'),
    (2, 430, 'An antisymmetric continuous function has exactly one zero on the axis'),
    (2, 432, 'Independent mechanism classes have linearly independent constraint functions'),
    (2, 432, 'The identity elements are distinct'),
)
ENTRY_QUOTED = {(1, 'The independence is structural'): 'that the independence is structural',
                (1, 'Three lemmas'): None, (2, 'Three lemmas'): 'by three lemmas',
                (2, 'The identity elements are distinct'): 'concludes that the identity elements are distinct'}
CITE = {(2, 'Three lemmas'): ':426 to :436'}   # ### the entry cites the proof by its run of lines, not by :428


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
    """{paper key: [(id, description)]} from part 2, each source by its predecessor's file name"""
    out, cur = {}, None
    for l in text.split(NL):
        m = re.match(r'==== (\S+) ====$', l)
        if m:
            cur = [k for k in GT.ORDER if m.group(1).endswith('/' + GT.EARLIER[k])]
            cur = cur[0] if len(cur) == 1 else None
            if cur:
                out[cur] = []
            continue
        m = re.match(r'KEY (\S+) \| REPLACE-PART \| (.*)$', l)
        if m and cur:
            out[cur].append((m.group(1), m.group(2).split(' | ')[0]))
    return out


def items_of(key):
    t = io.open(os.path.join(RELAY, 'data', 'b820_gate_read_%s.txt' % key), encoding='utf-8').read()
    L = [l for l in t.split(NL) if l.startswith('## THE ITEMS: ')]
    return int(L[0].split()[3]) if len(L) == 1 else None


def change(key, keys):
    ks = [(i, d) for i, d in keys if not re.search(r'-V\d+$', i)]
    nv = len(keys) - len(ks)
    s = ('The edition takes %d key%s of part 2 beside its version key%s: %s.' % (
        len(ks), '' if len(ks) == 1 else 's', '' if nv == 1 else 's', '; '.join('%s (%s)' % (d, i) for i, d in ks)))
    n = items_of(key)
    if n == 0:
        s += (' Its gate printed no item, and it entered the gated repository by `(R430)`(6)(d) (relay `data/b820_gate_read_%s.txt`, '
              '`data/b820_safe.txt`).' % key)
    else:
        s += (' Its gate printed %d item%s, which the closing carries to a short papers act, and it entered the gated repository on the '
              'author\'s answer to the question of `(R430)`(6)(e) (relay `data/b820_gate_read_%s.txt`, `data/b820_author_answers.txt`).'
              % (n, '' if n == 1 else 's', key))
    return s


def blocks(TL):
    """the entries [E1] to [E9] from the texts bank's lines, each its lines between its marker and the next, trailing blanks off"""
    out = {}
    for n in range(1, 10):
        a = TL.index('---- [E%d] ----' % n)
        b = a + 1
        while not TL[b].startswith('---- '):
            b += 1
        B = TL[a + 1:b]
        while B and not B[-1].strip():
            B.pop()
        out[n] = B
    return out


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
    case(list(GT.ORDER) == ['PAIR', 'THIRD', 'PATHS', 'APTS', 'BAL', 'SIMP', 'EPS', 'RES', 'ALP', 'EXCL', 'EXH', 'SIL', 'SI', 'SEVEN', 'OPP',
                            'WSC', 'ARITY', 'INV', 'LEVEL', 'US'] and set(INFO) == set(GT.ORDER), 'the twenty papers in (6)`s order, the gate tool`s ORDER')
    case(all(INFO[k][0].lower() in GT.TITLES[k].lower() for k in GT.ORDER), 'each short title read inside its edition`s own head title')
    kraw = open(KEYS, 'rb').read()
    traw = open(TEXTS, 'rb').read()
    case(sha(kraw).startswith(KEYS_SHA) and sha(traw).startswith(TEXTS_SHA), 'part 2 and the texts bank at their banked bytes (%s, %s)' % (KEYS_SHA, TEXTS_SHA))
    PK = part2_keys(kraw.decode('utf-8'))
    case(set(PK) == set(GT.ORDER) and sum(len(v) for v in PK.values()) == 74
         and sum(1 for v in PK.values() for i, _d in v if re.search(r'-V\d+$', i)) == 21
         and sum(1 for v in PK.values() for i, _d in v if re.search(r'-M\d+$', i)) == 7
         and sum(1 for v in PK.values() for i, _d in v if re.search(r'-N\d+$', i)) == 3,
         'part 2 read: 74 keys in 20 papers, version 21, group M 7, group N 3 (group L the 43 others: %d)'
         % sum(1 for v in PK.values() for i, _d in v if re.search(r'-L\d+$', i)))
    case(all(items_of(k) is not None for k in GT.ORDER) and sorted(k for k in GT.ORDER if items_of(k)) == sorted(['SIMP', 'RES', 'ARITY', 'INV', 'LEVEL', 'US']),
         'each gate read holds its line THE ITEMS once; items in the six of the question of (6)(e) and in no other')
    rc, er = git('show', 'HEAD:%s' % ER)
    work = open(os.path.join(K.PP, ER), 'rb').read()
    case(rc == 0 and work == er, 'ERRATA.md: its working file its blob at the papers` HEAD')
    case(er.endswith(b'\n') and not er.endswith(b'\n\n'), 'ERRATA.md ends with one line end (its last line :%d)' % er.count(b'\n'))
    ers = er.decode('utf-8')
    EL = ers.split(NL)
    case(not re.search(r'\bb820\b', ers) and 'E-2026-12-16-' not in ers, 'ERRATA.md holds no line of b820 and no entry of the act`s date')
    case(EL[1640].startswith('**Dated line (2026-12-16, b817, `(R427)`(9)(b)) — WEIL POSITIVITY IS EQUIVALENT TO THE RIEMANN HYPOTHESIS v3.9: ITS DEPOSITED EDITION IS v1.0.**')
         and EL[1642].startswith('**Dated line (2026-12-16, b817, `(R427)`(9)(b)) — INDEX ARITY AT THE CRITICAL LINE v1.9: NO DEPOSITED EDITION.**')
         and EL[1624].startswith('## E-2026-12-15-1 -- '), 'ERRATA :1641 and :1643 the form`s dated lines, :1625 the form`s entry')
    rr, reg = git('show', 'HEAD:%s' % REG)
    RL = reg.decode('utf-8').split(NL)
    rd, dep = git('show', 'HEAD:%s' % DEPOSITED)
    DL = dep.decode('utf-8').split(NL)
    TL = traw.decode('utf-8').split(NL)
    E = blocks(TL)
    case(all(E[n] and E[n][0].startswith('## E-2026-12-16-%d -- ' % n) and E[n][2].startswith('**Filed:** 2026-12-16, under `(R430)`(9)(c)')
             and E[n][-1].startswith('**Status:**') for n in E), 'the nine entries of the texts, each its heading E-2026-12-16-n, its line Filed and its line Status')
    # ### the entries' checks: filed or not, with cause
    filed, cause = {}, {}
    for n in (1, 2):
        txt = NL.join(E[n])
        bad = []
        for m, at, q in QUOTES:
            if m != n:
                continue
            eq = ENTRY_QUOTED.get((n, q), q)
            cite = CITE.get((n, q), ':%d' % at)
            in_entry = eq is None or (eq in txt and cite in txt)
            in_dep = rd == 0 and q in DL[at - 1]
            if not (in_entry and in_dep):
                bad.append('%r at :%d (in the entry %s, at the deposited line %s)' % (q, at, in_entry, in_dep))
        filed[n] = not bad
        cause[n] = '; '.join(bad) if bad else 'each quoted run standing at its line of %s' % DEPOSITED
    for key, (mk, n, at) in GROUP_M.items():
        B = E[n]
        m = re.search(r'\(`([^`]+\.md)` :(\d+) to :(\d+)\)', B[4] if len(B) > 4 else '')
        pp = pred_path(key)
        rcp, pb = git('show', 'HEAD:%s' % pp)
        PL = pb.decode('utf-8').split(NL) if rcp == 0 else []
        ok_cite = bool(m) and m.group(1) == GT.EARLIER[key] and int(m.group(2)) == at
        A = account(B)
        if not (ok_cite and PL and A is not None and PL[at - 1].startswith('## For readers of') and mk in B[2]):
            filed[n] = False
            cause[n] = 'its cite, its key or its account not read as wanted (cite %s, key %s, account %s)' % (ok_cite, mk in B[2], A is not None)
            continue
        b = int(m.group(3))
        P = PL[at:b]
        while P and not P[0].strip():
            P.pop(0)
        while P and not P[-1].strip():
            P.pop()
        d = first_diff(A, P)
        filed[n] = d is None and key in GT.EDITIONS
        cause[n] = ('the account equal to `%s` :%d to :%d, %d lines, character by character' % (pp, at + 1, b, len(A))) if d is None else ('DIFFERS: ' + d)
    case(sorted(filed) == list(range(1, 10)), 'a disposition for each of the nine entries')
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
            needle = 'July 2026' if key == 'OPP' else depv
            sect = []
            if j is not None:
                e = j + 1
                while e < len(PL) and not PL[e].startswith('#'):
                    e += 1
                sect = list(range(j, e))
            at = next((x + 1 for x in sect if needle in PL[x]), None)
            case(j is not None and at is not None, '%s: its one heading For readers of the edition deposited in July 2026 at :%s, its section naming %s at :%s'
                 % (key, j + 1 if j is not None else None, needle, at))
            cells = [c.strip() for c in RL[rowline - 1].split('|')]
            want = 'v5.18' if depv == 'v5.10.2' else depv
            case(len(cells) > 5 and cells[1] == row and cells[4] == want and (depv != 'v5.10.2' or 'v5.10.2' in RL[rowline - 1]),
                 '%s: REGISTRY :%d is row %s and gives the version %s' % (key, rowline, row, depv))
            h = '**Dated line (%s, b820, `(R430)`(9)(b)) — %s %s: ITS DEPOSITED EDITION IS %s.**' % (DATE, title_h, v, depv)
            body = ('%s %s (`%s`, the papers\' %s) is written by part 2\'s keys of `(R430)`; its deposited edition is %s, deposited in July 2026, '
                    'the one its own section "For readers of the edition deposited in July 2026" names (`%s:%s`), and REGISTRY row %s gives that '
                    'version (`REGISTRY.md:%d`).' % (title, v, path, ED, depv, path, at, row, rowline))
        else:
            h = '**Dated line (%s, b820, `(R430)`(9)(b)) — %s %s: NO DEPOSITED EDITION.**' % (DATE, title_h, v)
            heads = [j for j, l in enumerate(PL) if l.startswith('#') and ('For readers of' in l or l.lstrip('#').strip() == 'Errata')]
            if key in GROUP_M:
                mk, n, at = GROUP_M[key]
                pp = pred_path(key)
                PP_ = git('show', 'HEAD:%s' % pp)[1].decode('utf-8').split(NL)
                sec = PP_[at - 1].lstrip('#').strip()
                case(not heads and PP_[at - 1].startswith('## For readers of'), '%s: the edition holds no section for readers of an earlier edition; '
                     'its predecessor`s at :%d, taken out by %s' % (key, at, mk))
                where = ('stands word for word as entry E-2026-12-16-%d, filed after these lines' % n) if filed[n] else (
                    'is the text of entry E-2026-12-16-%d, not filed at this act (relay `data/b820_errata.txt`)' % n)
                body = ('%s %s (`%s`, the papers\' %s) is written by part 2\'s keys of `(R430)`; the paper has none: its section "%s" (`%s:%d`), '
                        'which spoke to readers of an edition that was not deposited, is taken out whole by key %s and %s, and REGISTRY row %s, '
                        'read with its row updates, names no deposit.' % (title, v, path, ED, sec, pp, at, mk, where, row))
            elif heads:
                at = heads[0] + 1
                e = at
                while e < len(PL) and not PL[e].startswith('#'):
                    e += 1
                sect = NL.join(PL[at - 1:e])
                case(len(heads) == 1 and not DEPOSIT_RX.search(NOTDEP_RX.sub('', sect)),
                     '%s: its one section at :%d to :%d names no deposit ("not deposited" set aside: %d)' % (key, at, e, len(NOTDEP_RX.findall(sect))))
                sec = PL[at - 1].lstrip('#').strip()
                body = ('%s %s (`%s`, the papers\' %s) is written by part 2\'s keys of `(R430)`; the paper has none: its own section "%s" (`%s:%d`) '
                        'names no deposit, and REGISTRY row %s, read with its row updates, names no deposit.' % (title, v, path, ED, sec, path, at, row))
            else:
                whole = pb.decode('utf-8')
                case(not DEPOSIT_RX.search(NOTDEP_RX.sub('', whole)),
                     '%s: no section for readers of an earlier edition or of errata, and no deposit named in the whole edition ("not deposited" set '
                     'aside: %d)' % (key, len(NOTDEP_RX.findall(whole))))
                body = ('%s %s (`%s`, the papers\' %s) is written by part 2\'s keys of `(R430)`; the paper has none: it holds no section for readers '
                        'of an earlier edition and names no deposit, and REGISTRY row %s, read with its row updates, names no deposit.' % (title, v, path, ED, row))
            rows_of = [l for l in RL if re.search(r'(\(|\| )%s(;|\s\|)' % re.escape(row), l)]
            if key == 'LEVEL':
                rows_of = [LEVEL_CURRENCY.sub('', l) for l in rows_of]
            case(bool(rows_of) and not any(ROWDEP_RX.search(l) for l in rows_of),
                 '%s: REGISTRY row %s with its row updates (%d lines) names no deposit' % (key, row, len(rows_of)))
        lines.append(h + ' ' + body + ' ' + change(key, PK[key]) + ' No entry is filed by this line.')
    case(len(lines) == 20 and sum(1 for l in lines if 'ITS DEPOSITED EDITION IS' in l.split('**')[1]) == 8
         and sum(1 for l in lines if 'NO DEPOSITED EDITION' in l.split('**')[1]) == 12, 'twenty dated lines: eight name a deposited edition, twelve say the paper has none')
    case(all(l.count('`') % 2 == 0 for l in lines) and '`a` b`'.count('`') % 2 == 1,
         'each dated line`s code spans closed (an even count of backticks) ; PLANTED: an odd count is found')
    ents = [E[n] for n in range(1, 10) if filed[n]]
    add = ''.join(NL + p + NL for p in lines) + ''.join(NL + NL.join(B) + NL for B in ents)
    new = er + add.encode('utf-8')
    case(new.startswith(er) and new.count(b'\n') == er.count(b'\n') + 40 + sum(1 + len(B) for B in ents),
         'the file a prefix of the composition, %d line ends added' % (40 + sum(1 + len(B) for B in ents)))
    I = KT.ids()
    case(bool(I) and sum(add.lower().count(i.lower()) for i in I if i) == 0 and HM.count(add) == 0,
         'no identifier the keys tool reads (%d) and no host form in what is appended' % len([i for i in I if i]))
    case(not re.search(r'\d+\.\d{5,}', add), 'no figure with five or more places in what is appended (no value of a zero)')
    case('Ξ' not in add, 'no capital Xi in what is appended')
    # ### PLANTED (negative): the checks can fail
    case(not ("The seven classes are independent: no class`s exclusion" in DL[938]), 'PLANTED (negative): a quoted run with one character changed is not found at its deposited line')
    A9 = account(E[9])
    case(A9 is not None and first_diff(A9[:-1] + [A9[-1] + 'x'], A9) is not None and first_diff(A9, A9) is None,
         'PLANTED: an account with one character added differs, and an account equals itself')
    cells_bad = [c.strip() for c in RL[89].split('|')]
    case(cells_bad[4] != 'v2.3', 'PLANTED (negative): REGISTRY :90 read for v2.3 fails (the row check can fail)')
    print('b820 -- (R430)(9)(b) AND (c): THE DATED LINES AND THE ENTRIES OF ERRATA, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
    print()
    for p in lines:
        print('  ' + (p if mode != 'write' else p[:200]))   # ### the dry prints each line whole, for the read by hand before the write
    print()
    for n in range(1, 10):
        print('  [E%d] E-2026-12-16-%d %s: %s' % (n, n, 'FILED' if filed[n] else 'NOT FILED', cause[n]))
    print()
    for ok, w in ctl:
        print('  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w))
    good = sum(1 for ok, _w in ctl if ok)
    nf = sum(1 for n in filed if filed[n])
    if good != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if mode != 'write':
        print('### ### **DATED LINES 20 ; ENTRIES TO BE FILED %d OF 9 ; CONTROLS %d OF %d AS WANTED ; DRY.**' % (nf, good, len(ctl)))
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
    for n in range(1, 10):
        if filed[n]:
            rows.append(dict(item='entry E-2026-12-16-%d' % n, er_line=n_, lines=len(E[n]), filed=True, cause=cause[n], sha=sha(NL.join(E[n]))[:16]))
            n_ += 1 + len(E[n])
        else:
            rows.append(dict(item='entry E-2026-12-16-%d' % n, filed=False, cause=cause[n]))
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    bank = ['b820 -- (R430)(9)(b) AND (c): THE TWENTY DATED LINES AND THE ENTRIES OF BLOCK [E] APPENDED TO ERRATA.md BY tools/b820_errata.py write (%s)' % stamp, '',
            '### ERRATA.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(er), sha(er)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    for r in rows:
        if r.get('filed') is False:
            bank.append('  %s NOT FILED: %s' % (r['item'], r['cause']))
        elif 'filed' in r:
            bank.append('  %s FILED -> ERRATA.md :%d (%d lines), sha256 %s ; %s' % (r['item'], r['er_line'], r['lines'], r['sha'], r['cause']))
        else:
            bank.append('  %s (%s) -> ERRATA.md :%d (1 line), sha256 %s' % (r['item'], 'deposited ' + r['deposited'] if r['deposited'] else 'none deposited', r['er_line'], r['sha']))
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **DATED LINES 20 ; ENTRIES FILED %d OF 9 ; ERRATA.md :%d TO :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        nf, first, n_ - 2, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b820_errata.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b820_errata.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b820', rows=rows, before=sha(er), after=sha(new), read_back=eq), f, indent=1, ensure_ascii=False)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
