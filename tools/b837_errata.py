# -*- coding: utf-8 -*-
"""tools/b837_errata.py -- b837, (R447)(9)(b): A DATED LINE FOR EACH OF THE SEVENTEEN EDITIONS, APPENDED TO ERRATA.md.
b837's own: carried from tools/b836_errata.py (data/b837_carry_errata.txt) and set by the Edit tool for the seventeen papers of part 2 dated
2026-12-19 (b933d1eb879f1048), its 58 keys of group Y named in each line as b836's tool named group X, its 18 version keys, the editions'
papers commit 1f07b51e, ERRATA.md ending at :2124 (b836's dated line for The Third Identity Element), the form b836's; the five whose gate
reads print one item each entered on the author's answer to (6)(e) and so said in their lines. The words below are b836's as carried.
b835's tool for ERRATA under this act's name, carried by tools/standing/carry.py (data/b837_carry_errata.txt; b835 -> b837, R445 -> R447,
--shifted) and set by hand (Edit), its form kept; committed before its run. Its history before b835 stands in tools/b833_errata.py's,
tools/b834_errata.py's and tools/b835_errata.py's docstrings.

(9)(b): "For each edition this act writes, a dated line in ERRATA.md in the form of its dated lines of b835, saying which deposited edition
the paper has or that it has none, and in a sentence what the edition changes; a paper that takes the pins and the re-pin alone says in its
line that its rows are cited at v0.63 and that its text is otherwise as it stood. No entry is filed at this act and no deposited file is
edited."

CHANGED FROM b835's: the twenty papers of part 2 in (6)'s order (data/b837_keys.txt, 251046 bytes, sha256 opening 5fc144c6726156aa, the
keys dated 2026-12-19), the texts bank data/b837_texts.txt (sha256 opening 94691bbf); the editions' papers commit d201d15d, the papers'
HEAD dec20483; part 2's groups X, S, R and version (22, 34, 362 and 21), REPLACE-PART alone; no entry filed; the form's dated lines are
b835's, ERRATA :2074 to :2084 (scratch erprobe836.py); INFO for the twenty as b820's tool held it, the titles of Invariance Barriers in
Analytic Number Theory and Paths as b835's and b822's; the sentence of what an edition changes names each key of group X by its words and id
and counts the keys of groups S and R, a paper with no key of group X saying its rows are cited at v0.63 and its text otherwise as it stood;
b820's branch for a paper with no deposited edition whose own section for readers names no deposit brought back; the gate reads printing
items 0 at each of the twenty: each entered by (6)(d) (data/b837_gate_read_<KEY>.txt, data/b837_safe.txt).

  python -X utf8 -I -u tools/b837_errata.py dry|write    write: ERRATA.md in the papers' repository; data/b837_errata.txt and .json

No identifier or host form in what it appends (counted, never printed); no value of a zero; no git write; nothing fetched. A control not as
wanted holds the whole write.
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
import b837_worklist as K   # noqa: E402
import b837_keys as KT      # noqa: E402
import b837_gate as GT      # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
DATE = '2026-12-19'
ER = 'ERRATA.md'
REG = 'REGISTRY.md'
ED = '1f07b51e'   # ### b837: the papers' commit of the seventeen editions (events (27), step 9), an ancestor of the papers' HEAD bb37a1f1
KEYS = os.path.join(RELAY, 'data', 'b837_keys.txt')
KEYS_SHA = 'b933d1eb879f1048'   # ### b837: part 2 dated 2026-12-19
TEXTS = os.path.join(RELAY, 'data', 'b837_texts.txt')
TEXTS_SHA = 'a06a555e'
DEP_HEAD = '## For readers of the edition deposited in July 2026'
DEPOSIT_RX = re.compile(r'(?i:deposit|zenodo)|\bDOI\b')
NOTDEP_RX = re.compile(r'not deposited', re.I)
ROWDEP_RX = re.compile(r'Zenodo|DOI|PUBLISHED|deposited as')
# ### b837's mend, b821's carried (tools/b821_errata.py :61, :296 to :297): REGISTRY :218, row 1.5g-4 of The Level Curves, holds the clause
# ### "currency → wave (...)" naming the DOIs of the monograph and of two kernels, none of this paper; that clause set aside for LEVEL alone
LEVEL_CURRENCY = re.compile(r'currency → wave \([^)]*\)')
WANT_ORDER = ['APTS', 'EXH', 'ARITY', 'INV', 'PATHS', 'SIMP', 'SIL', 'SI', 'ALP', 'EPS', 'EXCL', 'SEVEN', 'LEVEL', 'PAIR', 'US', 'OPP',
              'WSC']   # ### b837: the seventeen of part 2 in (6)'s order
HEAD_ONLY = ('OPP',)   # ### a paper whose deposited-edition section names its edition by the month alone (b820's line :1673)
ITEMED = ('APTS', 'EXCL', 'SEVEN', 'OPP', 'WSC')   # ### b837: the five gate reads printing one item each, entered on the answer of (6)(e)
WANT_ITEMS = [1 if k in ITEMED else 0 for k in WANT_ORDER]   # ### the seventeen gate reads' THE ITEMS lines (data/b837_gate_read_<KEY>.txt)
ER_LINES = 2124   # ### b837: ERRATA.md's last line before this act, b836's dated line for The Third Identity Element v4.8
WANT_GROUPS = dict(Y=58, V=18)   # ### (R447)(4)(c): 58 keys of group Y and 18 version keys
# ### (the short title, the deposited edition or None, the REGISTRY row, the row's line (deposited) or None): b820's INFO for the twenty
# ### (tools/b820_errata.py :65 to :84), the title of Invariance Barriers as b835's; REGISTRY :83 to :90 the rows d1-1 to d1-8 at the
# ### papers' HEAD (dec20483) by scratch erprobe836.py
INFO = {
    'APTS': ('A Place to Stand', 'v5.10.2', 'd1-1', 83),
    'ARITY': ('Index Arity at the Critical Line', None, '1.5a-7', None),
    'INV': ('Invariance Barriers in Analytic Number Theory', None, '1.5h-8', None),
    'PATHS': ('Paths to the critical line', None, '1.5a-5', None),
    'SIMP': ('Simplicity of Riemann Zeros', None, '1.5b-6', None),
    'SI': ('Spectral Inertness of the Product Formula', 'v2.3', 'd1-4', 86),
    'ALP': ("The Alpöge Archive Beside Weil's Criterion and Its Control at Discriminant −23", None, '1.5a-12', None),
    'EPS': ('The Control at Discriminant −23', None, '1.5c-24', None),
    'EXCL': ('The Exclusion Argument for ξ(s), Step by Step', None, '1.5a-9', None),
    'PAIR': ('The Pair {2, 3} and the Seven Quadratic Fields of Conductor Dividing 24', None, '1.5e-7', None),
    'US': ('The Unconditional Surround of ξ', None, '1.5a-6', None),
    'OPP': ('Weil Positivity Is Equivalent to the Riemann Hypothesis', 'v1.0', 'd1-8', 90),
    'WSC': ('Which Structure Confines the Zeros?', 'v2.3', 'd1-3', 85),
    'EXH': ('Exhaustive Enumeration as a Mathematical Method', 'v2.3', 'd1-2', 84),
    'SIL': ('The Silence of Foundations', 'v2.3', 'd1-7', 89),
    'SEVEN': ('The Instructions in the Specification of ξ(s)', 'v3.3', 'd1-5', 87),
    'LEVEL': ('The Level Curves of the Real Part of ξ', None, '1.5g-4', None),
}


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
    t = io.open(os.path.join(RELAY, 'data', 'b837_gate_read_%s.txt' % key), encoding='utf-8').read()
    L = [l for l in t.split(NL) if l.startswith('## THE ITEMS: ')]
    return int(L[0].split()[3]) if len(L) == 1 else None


def group(i):
    m = re.search(r'-([XSRVY])\d+$', i)
    return m.group(1) if m else None


def change(key, keys):
    """b837: each key of group X by its words and id; the keys of groups S and R counted; a paper with no key of group X says that its rows
    are cited at v0.63 and that its text is otherwise as it stood ((9)(b))"""
    # ### b836's: part 2 named CT-X2 and CT-X5 by their section alone ("6: ...", "6, ..."); the line says §6. b837: the keys of group Y
    # ### are this act's keys of prose, read as b836 read group X
    X = [(i, re.sub(r'^(\d+)([:,] )', '§\\1\\2', d)) for i, d in keys if group(i) == 'Y']
    nS = sum(1 for i, _d in keys if group(i) == 'S')
    nR = sum(1 for i, _d in keys if group(i) == 'R')
    nV = sum(1 for i, _d in keys if group(i) == 'V')
    pins = []
    if nS:
        pins.append('%d key%s of group S, which bring%s its head%s, tables of pins and sentences naming the tag at which a statement is '
                    'checked to SIDE-explicit-formula v0.63 (`4a5ce557`)' % (nS, '' if nS == 1 else 's', 's' if nS == 1 else '',
                                                                            '' if nS == 1 else 's'))
    if nR:
        pins.append('%d key%s of group R, one a row, each setting the tag cell of a row of SIDE-explicit-formula to v0.63 and no other '
                    'character of it' % (nR, '' if nR == 1 else 's'))
    vk = ' beside its version key%s' % ('' if nV == 1 else 's')
    if X:
        s = ('The edition takes %d key%s of group Y of part 2%s: %s' % (len(X), '' if len(X) == 1 else 's', vk,
                                                                       '; '.join('%s (%s)' % (d, i) for i, d in X)))
        s += ('. Beside %s it takes %s.' % ('it' if len(X) == 1 else 'them', '; and '.join(pins))) if pins else '.'
    else:
        s = ('The edition takes the pins and the re-pin alone%s: %s; its rows of SIDE-explicit-formula are cited at v0.63, and its text is '
             'otherwise as it stood.' % (vk, '; and '.join(pins)))
    n = items_of(key)
    if n == 0:
        s += (' Its gate printed no item, and it entered the gated repository by `(R447)`(6)(d) (relay `data/b837_gate_read_%s.txt`, '
              '`data/b837_safe.txt`).' % key)
    else:   # ### b820's form for an edition with items entered on the author's answer (ERRATA :1655)
        s += (' Its gate printed %d item%s, which the closing carries to the next papers act, and it entered the gated repository on the '
              'author\'s answer to the question of `(R447)`(6)(e) (relay `data/b837_gate_read_%s.txt`, `data/b837_author_answers.txt`).'
              % (n, '' if n == 1 else 's', key))
    return s


def body_of(text):
    """b822's mend: the edition less its References section (from the heading '## References' to the next heading of level 2 or the end), a
    cited source's DOI being no deposit of the paper; returns the text and the count of lines set aside"""
    L = text.split(NL)
    out, skip, n = [], False, 0
    for l in L:
        if l.startswith('## '):
            skip = l.strip() == '## References'
        if skip:
            n += 1
            continue
        out.append(l)
    return NL.join(out), n


def run(mode):
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    case(list(GT.ORDER) == WANT_ORDER and set(INFO) == set(GT.ORDER), 'the seventeen papers in (6)`s order, the gate tool`s ORDER')
    case(all(INFO[k][0].lower() in GT.TITLES[k].lower() for k in GT.ORDER), 'each short title read inside its edition`s own head title')
    kraw = open(KEYS, 'rb').read()
    traw = open(TEXTS, 'rb').read()
    case(sha(kraw).startswith(KEYS_SHA) and sha(traw).startswith(TEXTS_SHA), 'part 2 and the texts bank at their banked bytes (%s, %s)' % (KEYS_SHA, TEXTS_SHA))
    PK = part2_keys(kraw.decode('utf-8'))
    NG = dict((g, sum(1 for v in PK.values() for i, _d in v if group(i) == g)) for g in 'YV')
    nall = sum(len(v) for v in PK.values())
    case(set(PK) == set(GT.ORDER) and nall == 76 and NG == WANT_GROUPS and sum(NG.values()) == nall,
         'part 2 read: %d keys in %d papers, groups %s (wanted 76, %s)' % (nall, len(PK), NG, WANT_GROUPS))
    case(group('PS-Y1') == 'Y' and group('EE-V1') == 'V' and group('PS-R19') == 'R' and group('PS-W1') is None,
         'PLANTED: the group read from the id`s letter, a letter outside X, S, R, V and Y read as none')
    case([items_of(k) for k in GT.ORDER] == WANT_ITEMS, 'each gate read holds its line THE ITEMS once: %s' % [items_of(k) for k in GT.ORDER])
    rc, er = git('show', 'HEAD:%s' % ER)
    work = open(os.path.join(K.PP, ER), 'rb').read()
    case(rc == 0 and work == er, 'ERRATA.md: its working file its blob at the papers` HEAD')
    case(er.endswith(b'\n') and not er.endswith(b'\n\n') and er.count(b'\n') == ER_LINES,
         'ERRATA.md ends with one line end (its last line :%d, wanted :%d)' % (er.count(b'\n'), ER_LINES))
    ers = er.decode('utf-8')
    EL = ers.split(NL)
    case(not re.search(r'\bb837\b', ers) and ers.count('## E-2026-12-16-13 -- ') == 1 and not re.search(r'## E-2026-12-1[67]-(1[4-9]|[2-9]\d) -- ', ers)
         and not re.search(r'## E-2026-12-17-\d+ -- ', ers),
         'ERRATA.md holds no line of b837; E-2026-12-16-13 stands once and none above it (no entry filed at this act)')
    case(EL[2123].startswith('**Dated line (2026-12-19, b836, `(R446)`(9)(b)) — THE THIRD IDENTITY ELEMENT OF ARITHMETIC v4.8: ITS DEPOSITED EDITION IS v2.3.**'),
         'ERRATA :2124 the form`s dated line of b836 (b837: the form is b836`s, (R447)(9)(b))')
    rr, reg = git('show', 'HEAD:%s' % REG)
    RL = reg.decode('utf-8').split(NL)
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
            named = at is not None
            if j is not None and not named and key in HEAD_ONLY:
                # ### b837's mend: the criterion paper's section names the edition by its month alone, at v3.10 as at v3.11; b820's line
                # ### (ERRATA :1673) cited the heading (:93), REGISTRY row d1-8 giving v1.0; the heading cited here in that form
                at = j + 1
            case(j is not None and at is not None, '%s: its one heading For readers of the edition deposited in July 2026 at :%s, its section %s'
                 % (key, j + 1 if j is not None else None, ('naming %s at :%s' % (depv, at)) if named else
                    ('naming no version, the heading cited as b820`s line cites it (HEAD_ONLY), the version from REGISTRY' if at else 'naming no version')))
            cells = [c.strip() for c in RL[rowline - 1].split('|')]
            case(len(cells) > 5 and cells[1] == row and depv in RL[rowline - 1],
                 '%s: REGISTRY :%d is row %s and gives the version %s' % (key, rowline, row, depv))
            h = '**Dated line (%s, b837, `(R447)`(9)(b)) — %s %s: ITS DEPOSITED EDITION IS %s.**' % (DATE, title_h, v, depv)
            body = ('%s %s (`%s`, the papers\' %s) is written by part 2\'s keys of `(R447)`; its deposited edition is %s, deposited in July 2026, '
                    'the one its own section "For readers of the edition deposited in July 2026" names (`%s:%s`), and REGISTRY row %s gives that '
                    'version (`REGISTRY.md:%d`).' % (title, v, path, ED, depv, path, at, row, rowline))
        else:
            h = '**Dated line (%s, b837, `(R447)`(9)(b)) — %s %s: NO DEPOSITED EDITION.**' % (DATE, title_h, v)
            heads = [j for j, l in enumerate(PL) if l.startswith('#') and ('For readers of' in l or l.lstrip('#').strip() == 'Errata')]
            if heads:
                # ### b820's branch (tools/b820_errata.py :333 to :343): the paper's own section names no deposit
                at = heads[0] + 1
                e = at
                while e < len(PL) and not PL[e].startswith('#'):
                    e += 1
                sect = NL.join(PL[at - 1:e])
                case(len(heads) == 1 and not DEPOSIT_RX.search(NOTDEP_RX.sub('', sect)),
                     '%s: its one section at :%d to :%d names no deposit ("not deposited" set aside: %d)' % (key, at, e, len(NOTDEP_RX.findall(sect))))
                sec = PL[at - 1].lstrip('#').strip()
                body = ('%s %s (`%s`, the papers\' %s) is written by part 2\'s keys of `(R447)`; the paper has none: its own section "%s" (`%s:%d`) '
                        'names no deposit, and REGISTRY row %s, read with its row updates, names no deposit.' % (title, v, path, ED, sec, path, at, row))
            else:
                whole, nref = body_of(pb.decode('utf-8'))
                case(not DEPOSIT_RX.search(NOTDEP_RX.sub('', whole)),
                     '%s: no section for readers of an earlier edition or of errata, and no deposit named in the whole edition ("not deposited" set '
                     'aside: %d ; the References section`s %d lines set aside, a source`s DOI being no deposit of the paper)' % (key, len(NOTDEP_RX.findall(whole)), nref))
                body = ('%s %s (`%s`, the papers\' %s) is written by part 2\'s keys of `(R447)`; the paper has none: it holds no section for readers '
                        'of an earlier edition and names no deposit, and REGISTRY row %s, read with its row updates, names no deposit.' % (title, v, path, ED, row))
            rows_of = [l for l in RL if re.search(r'(\(|\| )%s(;|\s\|)' % re.escape(row), l)]
            if key == 'LEVEL':
                rows_of = [LEVEL_CURRENCY.sub('', l) for l in rows_of]
            case(bool(rows_of) and not any(ROWDEP_RX.search(l) for l in rows_of),
                 '%s: REGISTRY row %s with its row updates (%d lines) names no deposit' % (key, row, len(rows_of)))
        lines.append(h + ' ' + body + ' ' + change(key, PK[key]) + ' No entry is filed by this line.')
    case(len(lines) == 17 and sum(1 for l in lines if 'ITS DEPOSITED EDITION IS' in l.split('**')[1]) == 7
         and sum(1 for l in lines if 'NO DEPOSITED EDITION' in l.split('**')[1]) == 10, 'seventeen dated lines: seven name a deposited edition, ten say the paper has none')
    case(sum(1 for l in lines if 'takes the pins and the re-pin alone' in l) == 0 and all('key of group Y' in l or 'keys of group Y' in l for l in lines),
         'b837: each of the seventeen takes keys of group Y and its line names them; none says it takes the pins alone')
    case(sum(1 for l in lines if 'on the author\'s answer to the question of `(R447)`(6)(e)' in l) == 5 and all(
        ('(6)(e)' in l) == (k in ITEMED) for k, l in zip(GT.ORDER, lines)), 'the five entered on the answer say so in their lines, and no other')
    paras = lines
    case(all(l.count('`') % 2 == 0 for l in paras) and '`a` b`'.count('`') % 2 == 1,
         'each dated line`s code spans closed (an even count of backticks) ; PLANTED: an odd count is found')
    add = ''.join(NL + p + NL for p in paras)
    new = er + add.encode('utf-8')
    case(new.startswith(er) and new.count(b'\n') == er.count(b'\n') + 34, 'the file a prefix of the composition, 34 line ends added (17 lines)')
    I = KT.ids()
    case(bool(I) and sum(add.lower().count(i.lower()) for i in I if i) == 0 and HM.count(add) == 0,
         'no identifier the keys tool reads (%d) and no host form in what is appended' % len([i for i in I if i]))
    case(not re.search(r'\d+\.\d{5,}', add), 'no figure with five or more places in what is appended (no value of a zero)')
    case('Ξ' not in add, 'no capital Xi in what is appended')
    case('[D1]' not in add and 'E-2026-12-16-' not in add and 'E-2026-12-17-' not in add, 'no line [D1] and no entry named in what is appended')
    # ### PLANTED (negative): the checks can fail
    cells_bad = [c.strip() for c in RL[89].split('|')]
    case(cells_bad[1] != 'd1-1', 'PLANTED (negative): REGISTRY :90 read as row d1-1 fails (the row check can fail)')
    case(not EL[2121].startswith('**Dated line (2026-12-19, b836, `(R446)`(9)(b)) — THE THIRD IDENTITY ELEMENT'),
         'PLANTED (negative): :2122 read as The Third Identity Element`s line fails (the form check can fail)')
    case(DEPOSIT_RX.search(body_of('x\nthe DOI of this paper\n## References\n- a source, DOI 10.1\n## Glossary\ny')[0])
         and not DEPOSIT_RX.search(body_of('x\n## References\n- a source, DOI 10.1\n## Glossary\ny')[0]),
         'PLANTED: a DOI in a body line found, and one in the References section alone set aside')
    case(not ROWDEP_RX.search(LEVEL_CURRENCY.sub('', 'a + currency → wave (monograph/DOI 1, kernel/DOI 2).'))
         and ROWDEP_RX.search(LEVEL_CURRENCY.sub('', 'a + currency → wave (x). this paper DOI 3')),
         'PLANTED: the currency clause`s DOIs set aside for LEVEL, a DOI outside it still found')
    case(DEPOSIT_RX.search('DOI 10.1') and DEPOSIT_RX.search('the edition Deposited') and DEPOSIT_RX.search('Zenodo')
         and not DEPOSIT_RX.search('doing different work'), 'PLANTED: the deposit pattern finds DOI, deposited and Zenodo and not "doing"')
    print('b837 -- (R447)(9)(b): THE DATED LINES OF ERRATA, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
    print()
    for p in paras:
        print('  ' + (p if mode != 'write' else p[:200]))   # ### the dry prints each line whole, for the read by hand before the write
    print()
    for ok, w in ctl:
        print('  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w))
    good = sum(1 for ok, _w in ctl if ok)
    if good != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if mode != 'write':
        print('### ### **DATED LINES %d ; ENTRIES FILED 0 ; CONTROLS %d OF %d AS WANTED ; DRY.**' % (len(lines), good, len(ctl)))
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
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    bank = ['b837 -- (R447)(9)(b): THE SEVENTEEN DATED LINES APPENDED TO ERRATA.md BY tools/b837_errata.py write (%s)' % stamp, '',
            '### ERRATA.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(er), sha(er)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    for r in rows:
        bank.append('  %s (%s) -> ERRATA.md :%d (1 line), sha256 %s' % (r['item'], 'deposited ' + r['deposited'] if r['deposited'] else 'none deposited', r['er_line'], r['sha']))
    bank += ['  no entry filed at this act and no line [D1] ((R447)(9)(b))']
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **DATED LINES %d ; ENTRIES FILED 0 ; ERRATA.md :%d TO :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        len(rows), first, n_ - 2, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b837_errata.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b837_errata.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b837', rows=rows, before=sha(er), after=sha(new), read_back=eq), f, indent=1, ensure_ascii=False)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
