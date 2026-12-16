# -*- coding: utf-8 -*-
"""tools/b823_errata.py -- b823, (R433)(9)(b): A DATED LINE FOR EACH OF THE FIVE EDITIONS, APPENDED TO ERRATA.md.
b822's tool for ERRATA under this act's name, carried by tools/standing/fold.py carry and written whole by the Write tool from it, its form
kept; committed before its run.

(9)(b): "For each edition this act writes, a dated line in ERRATA.md in the form of its dated lines of b822, saying which deposited edition
the paper has or that it has none, and in a sentence what the edition changes. No entry is filed at this act and no deposited file is
edited."

CHANGED FROM b822's: the five papers of part 2 (data/b823_keys.txt, 12007 bytes, sha256 opening f97bcabe713320ca, the keys dated
2026-12-16), the texts bank data/b823_texts.txt (sha256 opening 7aa00003); the editions' papers commit faf336d5; part 2's groups R and V
(8 and 6), REPLACE-PART alone; no line [D1] and no entry filed; the form's dated lines are b822's, ERRATA :2010 to :2024; each gate read
printing no item, each edition entered by (6)(d).

  python -X utf8 -I -u tools/b823_errata.py dry|write    write: ERRATA.md in the papers' repository; data/b823_errata.txt and .json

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
import b823_worklist as K   # noqa: E402
import b823_keys as KT      # noqa: E402
import b823_gate as GT      # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
DATE = '2026-12-16'
ER = 'ERRATA.md'
REG = 'REGISTRY.md'
ED = 'faf336d5'   # ### the papers' commit of the five editions
KEYS = os.path.join(RELAY, 'data', 'b823_keys.txt')
KEYS_SHA = 'f97bcabe713320ca'
TEXTS = os.path.join(RELAY, 'data', 'b823_texts.txt')
TEXTS_SHA = '7aa00003'
DEP_HEAD = '## For readers of the edition deposited in July 2026'
DEPOSIT_RX = re.compile(r'(?i:deposit|zenodo)|\bDOI\b')
NOTDEP_RX = re.compile(r'not deposited', re.I)
ROWDEP_RX = re.compile(r'Zenodo|DOI|PUBLISHED|deposited as')
WANT_ORDER = ['BAL', 'APTS', 'PATHS', 'RES', 'US']
ER_LINES = 2026   # ### ERRATA.md's last line before this act, b822's line on E-2026-12-16-11
# ### (the short title, the deposited edition or None, the REGISTRY row, the row's line (deposited) or None): b822's table
INFO = {
    'BAL': ('Balance and Positivity', None, '1.5c-16', None),
    'APTS': ('A Place to Stand', 'v5.10.2', 'd1-1', 83),
    'PATHS': ('Paths to the critical line', None, '1.5a-5', None),
    'RES': ('The Residue of the Riemann Hypothesis', None, '1.5a-8', None),
    'US': ('The Unconditional Surround of ξ', None, '1.5a-6', None),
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
    t = io.open(os.path.join(RELAY, 'data', 'b823_gate_read_%s.txt' % key), encoding='utf-8').read()
    L = [l for l in t.split(NL) if l.startswith('## THE ITEMS: ')]
    return int(L[0].split()[3]) if len(L) == 1 else None


def change(key, keys):
    ks = [(i, d) for i, d in keys if not re.search(r'-V\d+$', i)]
    nv = len(keys) - len(ks)
    s = ('The edition takes %d key%s of part 2 beside its version key%s: %s.' % (
        len(ks), '' if len(ks) == 1 else 's', '' if nv == 1 else 's', '; '.join('%s (%s)' % (d, i) for i, d in ks)))
    n = items_of(key)
    if n == 0:
        s += (' Its gate printed no item, and it entered the gated repository by `(R433)`(6)(d) (relay `data/b823_gate_read_%s.txt`, '
              '`data/b823_safe.txt`).' % key)
    else:
        s += (' Its gate printed %d item%s, which the closing carries to a short papers act (relay `data/b823_gate_read_%s.txt`).'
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
    case(list(GT.ORDER) == WANT_ORDER and set(INFO) == set(GT.ORDER), 'the five papers in (6)`s order, the gate tool`s ORDER')
    case(all(INFO[k][0].lower() in GT.TITLES[k].lower() for k in GT.ORDER), 'each short title read inside its edition`s own head title')
    kraw = open(KEYS, 'rb').read()
    traw = open(TEXTS, 'rb').read()
    case(sha(kraw).startswith(KEYS_SHA) and sha(traw).startswith(TEXTS_SHA), 'part 2 and the texts bank at their banked bytes (%s, %s)' % (KEYS_SHA, TEXTS_SHA))
    PK = part2_keys(kraw.decode('utf-8'))
    nV = sum(1 for v in PK.values() for i, _d in v if re.search(r'-V\d+$', i))
    nR = sum(1 for v in PK.values() for i, _d in v if re.search(r'-R\d+$', i))
    case(set(PK) == set(GT.ORDER) and sum(len(v) for v in PK.values()) == 14 and (nR, nV) == (8, 6),
         'part 2 read: 14 keys in 5 papers, group R %d, version %d' % (nR, nV))
    case(all(items_of(k) == 0 for k in GT.ORDER), 'each gate read holds its line THE ITEMS once, each THE ITEMS: 0')
    rc, er = git('show', 'HEAD:%s' % ER)
    work = open(os.path.join(K.PP, ER), 'rb').read()
    case(rc == 0 and work == er, 'ERRATA.md: its working file its blob at the papers` HEAD')
    case(er.endswith(b'\n') and not er.endswith(b'\n\n') and er.count(b'\n') == ER_LINES,
         'ERRATA.md ends with one line end (its last line :%d, wanted :%d)' % (er.count(b'\n'), ER_LINES))
    ers = er.decode('utf-8')
    EL = ers.split(NL)
    case(not re.search(r'\bb823\b', ers) and ers.count('## E-2026-12-16-13 -- ') == 1 and not re.search(r'## E-2026-12-1[67]-(1[4-9]|[2-9]\d) -- ', ers),
         'ERRATA.md holds no line of b823; E-2026-12-16-13 stands once and none above it (no entry filed at this act)')
    case(EL[2011].startswith('**Dated line (2026-12-16, b822, `(R432)`(9)(b)) — BALANCE AND POSITIVITY v1.0.10: NO DEPOSITED EDITION.**')
         and EL[2013].startswith('**Dated line (2026-12-16, b822, `(R432)`(9)(b)) — A PLACE TO STAND v7.15: ITS DEPOSITED EDITION IS v5.10.2.**')
         and EL[2019].startswith('**Dated line (2026-12-16, b822, `(R432)`(9)(b)) — THE UNCONDITIONAL SURROUND OF ξ v1.10: NO DEPOSITED EDITION.**'),
         'ERRATA :2012, :2014 and :2020 the form`s dated lines of b822')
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
            case(j is not None and at is not None, '%s: its one heading For readers of the edition deposited in July 2026 at :%s, its section naming %s at :%s'
                 % (key, j + 1 if j is not None else None, depv, at))
            cells = [c.strip() for c in RL[rowline - 1].split('|')]
            case(len(cells) > 5 and cells[1] == row and 'v5.10.2' in RL[rowline - 1],
                 '%s: REGISTRY :%d is row %s and gives the version %s' % (key, rowline, row, depv))
            h = '**Dated line (%s, b823, `(R433)`(9)(b)) — %s %s: ITS DEPOSITED EDITION IS %s.**' % (DATE, title_h, v, depv)
            body = ('%s %s (`%s`, the papers\' %s) is written by part 2\'s keys of `(R433)`; its deposited edition is %s, deposited in July 2026, '
                    'the one its own section "For readers of the edition deposited in July 2026" names (`%s:%s`), and REGISTRY row %s gives that '
                    'version (`REGISTRY.md:%d`).' % (title, v, path, ED, depv, path, at, row, rowline))
        else:
            h = '**Dated line (%s, b823, `(R433)`(9)(b)) — %s %s: NO DEPOSITED EDITION.**' % (DATE, title_h, v)
            heads = [j for j, l in enumerate(PL) if l.startswith('#') and ('For readers of' in l or l.lstrip('#').strip() == 'Errata')]
            whole, nref = body_of(pb.decode('utf-8'))
            case(not heads and not DEPOSIT_RX.search(NOTDEP_RX.sub('', whole)),
                 '%s: no section for readers of an earlier edition or of errata, and no deposit named in the whole edition ("not deposited" set '
                 'aside: %d ; the References section`s %d lines set aside, a source`s DOI being no deposit of the paper)' % (key, len(NOTDEP_RX.findall(whole)), nref))
            body = ('%s %s (`%s`, the papers\' %s) is written by part 2\'s keys of `(R433)`; the paper has none: it holds no section for readers '
                    'of an earlier edition and names no deposit, and REGISTRY row %s, read with its row updates, names no deposit.' % (title, v, path, ED, row))
            rows_of = [l for l in RL if re.search(r'(\(|\| )%s(;|\s\|)' % re.escape(row), l)]
            case(bool(rows_of) and not any(ROWDEP_RX.search(l) for l in rows_of),
                 '%s: REGISTRY row %s with its row updates (%d lines) names no deposit' % (key, row, len(rows_of)))
        lines.append(h + ' ' + body + ' ' + change(key, PK[key]) + ' No entry is filed by this line.')
    case(len(lines) == 5 and sum(1 for l in lines if 'ITS DEPOSITED EDITION IS' in l.split('**')[1]) == 1
         and sum(1 for l in lines if 'NO DEPOSITED EDITION' in l.split('**')[1]) == 4, 'five dated lines: one names a deposited edition, four say the paper has none')
    paras = lines
    case(all(l.count('`') % 2 == 0 for l in paras) and '`a` b`'.count('`') % 2 == 1,
         'each dated line`s code spans closed (an even count of backticks) ; PLANTED: an odd count is found')
    add = ''.join(NL + p + NL for p in paras)
    new = er + add.encode('utf-8')
    case(new.startswith(er) and new.count(b'\n') == er.count(b'\n') + 10, 'the file a prefix of the composition, 10 line ends added (5 lines)')
    I = KT.ids()
    case(bool(I) and sum(add.lower().count(i.lower()) for i in I if i) == 0 and HM.count(add) == 0,
         'no identifier the keys tool reads (%d) and no host form in what is appended' % len([i for i in I if i]))
    case(not re.search(r'\d+\.\d{5,}', add), 'no figure with five or more places in what is appended (no value of a zero)')
    case('Ξ' not in add, 'no capital Xi in what is appended')
    case('[D1]' not in add and 'E-2026-12-16-' not in add, 'no line [D1] and no entry named in what is appended')
    # ### PLANTED (negative): the checks can fail
    cells_bad = [c.strip() for c in RL[89].split('|')]
    case(cells_bad[1] != 'd1-1', 'PLANTED (negative): REGISTRY :90 read as row d1-1 fails (the row check can fail)')
    case(not EL[2011].startswith('**Dated line (2026-12-16, b822, `(R432)`(9)(b)) — A PLACE TO STAND'),
         'PLANTED (negative): :2012 read as A Place to Stand`s line fails (the form check can fail)')
    case(DEPOSIT_RX.search(body_of('x\nthe DOI of this paper\n## References\n- a source, DOI 10.1\n## Glossary\ny')[0])
         and not DEPOSIT_RX.search(body_of('x\n## References\n- a source, DOI 10.1\n## Glossary\ny')[0]),
         'PLANTED: a DOI in a body line found, and one in the References section alone set aside')
    case(DEPOSIT_RX.search('DOI 10.1') and DEPOSIT_RX.search('the edition Deposited') and DEPOSIT_RX.search('Zenodo')
         and not DEPOSIT_RX.search('doing different work'), 'PLANTED: the deposit pattern finds DOI, deposited and Zenodo and not "doing"')
    print('b823 -- (R433)(9)(b): THE DATED LINES OF ERRATA, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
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
        print('### ### **DATED LINES 5 ; ENTRIES FILED 0 ; CONTROLS %d OF %d AS WANTED ; DRY.**' % (good, len(ctl)))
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
    bank = ['b823 -- (R433)(9)(b): THE FIVE DATED LINES APPENDED TO ERRATA.md BY tools/b823_errata.py write (%s)' % stamp, '',
            '### ERRATA.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(er), sha(er)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    for r in rows:
        bank.append('  %s (%s) -> ERRATA.md :%d (1 line), sha256 %s' % (r['item'], 'deposited ' + r['deposited'] if r['deposited'] else 'none deposited', r['er_line'], r['sha']))
    bank += ['  no entry filed at this act and no line [D1] ((R433)(9)(b))']
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **DATED LINES 5 ; ENTRIES FILED 0 ; ERRATA.md :%d TO :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        first, n_ - 2, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b823_errata.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b823_errata.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b823', rows=rows, before=sha(er), after=sha(new), read_back=eq), f, indent=1, ensure_ascii=False)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
