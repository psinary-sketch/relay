# -*- coding: utf-8 -*-
"""tools/b803_errata.py -- b803, (R413)(9)(b): THE THREE ENTRIES [E-a] TO [E-c] OF BLOCK [E], AND A DATED LINE FOR EACH OF THE ELEVEN
EDITIONS, APPENDED TO ERRATA.md. Written by the Write tool under this act's name and committed before its run.

THE ENTRIES, in block [E]'s order, numbered by the act's date: E-2026-12-13-1 ([E-a], data/b803_texts.txt :8 to :20), E-2026-12-13-2
([E-b], :24 to :36) and E-2026-12-13-3 ([E-c], :38). [E-a] and [E-b] are filed: the keys each names were applied (data/b803_editions.json,
each key APPLIED) and the editions entered (data/b803_safe.txt). Each takes its text whole with three placeholders set: <date>-<n> to its
number, <date> to the act's date, <ruling and clause> to (R413)(4) and (9)(b). [E-c] is one line in the texts; it is set out in ERRATA's
form, its words unchanged: a heading from its title in sentence case, the Filed line the seat's ((9)(b): "its Filed line set by the seat"),
then its own parts, each opening a paragraph at its label in bold ("What was predicted", "What is true", "The correction", "Scope",
"Status").

THE DATED LINES, one for each edition in part 2's order, in the form of ERRATA :1467 to :1481: a paper with a deposited edition names it,
the line of its own section that names it and the REGISTRY row that gives that version; a paper with none names its own section, which
names no deposit, and its REGISTRY row, which names no deposit read with its row updates. The line of the paper that an entry corrects
names that entry. The editions are the papers' 47802e8 (b803 component 1).

  python -X utf8 -I -u tools/b803_errata.py dry|write    write: ERRATA.md in the papers' repository; data/b803_errata.txt and .json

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
import b803_worklist as K   # noqa: E402
import b803_keys as KT      # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
DATE = '2026-12-13'
TEXTS = os.path.join(RELAY, 'data', 'b803_texts.txt')
TEXTS_SHA = 'bf1fb448693ea269'
ER = 'ERRATA.md'
REG = 'REGISTRY.md'
EDCOMMIT = '47802e8'
CLAUSE = '`(R413)`(4) and (9)(b)'
BLOCKS = {'a': (8, 20), 'b': (24, 36)}
EC_LINE = 38
# ### part 2's order, each with its short title (the ruling's (6) and line :5), the deposit it names and its REGISTRY row
# ### (key, path, title, deposited edition or None, the line of its own section that names it, the REGISTRY row, the row's line or None, entry)
PAPERS = (
    ('RES', 'phase1.5/proofs/THE_RESIDUE_OF_RH_v2_9.md', 'The Residue of the Riemann Hypothesis', None, 279, '1.5a-8', None, None),
    ('WSC', 'day1/Which_Structure_Confines_v3_1_5.md', 'Which Structure Confines the Zeros?', 'v2.3', 212, 'd1-3', 85, 2),
    ('SI', 'day1/Spectral_Inertness_v3_4.md', 'Spectral Inertness of the Product Formula', 'v2.3', 153, 'd1-4', 86, 2),
    ('SIL', 'day1/Silence_of_Foundations_v3_4.md', 'The Silence of Foundations', 'v2.3', 189, 'd1-7', 89, None),
    ('EXH', 'day1/Exhaustive_Enumeration_v3_5.md', 'Exhaustive Enumeration as a Mathematical Method', 'v2.3', 154, 'd1-2', 84, None),
    ('THIRD', 'day1/Third_Identity_Element_v4_5.md', 'The Third Identity Element of Arithmetic', 'v2.3', 224, 'd1-6', 88, 1),
    ('PATHS', 'phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_10.md', 'Paths to the critical line', None, 343, '1.5a-5', None, None),
    ('BAL', 'phase1.5/spectral/BALANCE_AND_POSITIVITY_v1_0_6.md', 'Balance and Positivity', None, 161, '1.5c-16', None, None),
    ('APTS', 'day1/A_Place_to_Stand_v7_7.md', 'A Place to Stand', 'v5.10.2', 2041, 'd1-1', 83, None),
    ('EPS', 'phase1.5/spectral/THE_CONTROL_AT_DISCRIMINANT_MINUS_23_v1_8.md', 'The Control at Discriminant −23', None, 552, '1.5c-24', None, None),
    ('SIMP', 'phase1.5/simplicity/SIMPLICITY_OF_RIEMANN_ZEROS_v2_0_6.md', 'Simplicity of Riemann Zeros', None, 147, '1.5b-6', None, None),
)
LABELS = ('What was predicted', 'What is true', 'The correction', 'Scope', 'Status')
DEPOSIT_RX = re.compile(r'deposit|Zenodo|DOI', re.I)


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a, repo=None):
    r = subprocess.run(['git', '-C', repo or K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def version(path):
    m = re.search(r'_v(\d+(?:_\d+)*)\.md$', path)
    return 'v' + m.group(1).replace('_', '.')


def entry_ab(L, which, n):
    a, b = BLOCKS[which]
    t = NL.join(L[a - 1:b])
    t = t.replace('## E-<date>-<n> -- ', '## E-%s-%d -- ' % (DATE, n), 1)
    t = t.replace('**Filed:** <date>, under <ruling and clause>, ', '**Filed:** %s, under %s, ' % (DATE, CLAUSE), 1)
    return t


def entry_c(line, n):
    head, rest = line.split('. Filed: ', 1)
    if not head.startswith('[E-c] '):
        raise SystemExit('### THE TEXTS :%d DO NOT OPEN [E-c]' % EC_LINE)
    title = head[len('[E-c] '):]
    title = title[0] + title[1:].lower()
    for w in ('november', 'december'):
        title = title.replace(w, w.capitalize())
    filed_words, rest = rest.split(' What was predicted', 1)
    rest = 'What was predicted' + rest
    cut = [rest.index(LABELS[0])] + [rest.index(' ' + lb) + 1 for lb in LABELS[1:]]
    parts = [rest[cut[i]:(cut[i + 1] - 1 if i + 1 < len(cut) else len(rest))] for i in range(len(cut))]
    paras = []
    for lb, p in zip(LABELS, parts):
        if not p.startswith(lb):
            raise SystemExit('### [E-c]: A PART DOES NOT OPEN %s' % lb)
        paras.append('**%s**%s' % (lb, p[len(lb):]))
    on = filed_words.split(', on ', 1)[1]
    filed = '**Filed:** %s, under `(R413)`(9)(b), on %s' % (DATE, on)   # ### no key: (9)(b) alone
    return NL.join(['## E-%s-%d -- %s' % (DATE, n, title), '', filed] + sum([['', p] for p in paras], [])), filed_words, parts


def dated(P, PL, REGL):
    key, path, title, dep, at, row, rowline, ent = P
    v = version(path)
    tail = ('The entry E-%s-%d is filed with it.' % (DATE, ent)) if ent else 'No entry is filed by this line.'
    if dep:
        when = 'deposited in July 2026' if dep == 'v5.10.2' else 'of 24 July 2026'
        h = '**Dated line (%s, b803, `(R413)`(9)(b)) — %s %s: ITS DEPOSITED EDITION IS %s.**' % (DATE, title.upper(), v, dep)
        body = ('%s %s (`%s`, the papers\' %s) is written by part 2\'s keys of `(R413)`; its deposited edition is %s, %s, the one its own '
                'section "For readers of the deposited edition" names (`%s:%d`), and REGISTRY row %s gives that version (`REGISTRY.md:%d`). %s'
                % (title, v, path, EDCOMMIT, dep, when, path, at, row, rowline, tail))
    else:
        sec = PL[at - 1].lstrip('#').strip()
        h = '**Dated line (%s, b803, `(R413)`(9)(b)) — %s %s: NO DEPOSITED EDITION.**' % (DATE, title.upper(), v)
        body = ('%s %s (`%s`, the papers\' %s) is written by part 2\'s keys of `(R413)`; the paper has none: its own section "%s" (`%s:%d`) '
                'names no deposit, and REGISTRY row %s, read with its row updates, names no deposit. %s'
                % (title, v, path, EDCOMMIT, sec, path, at, row, tail))
    return h + ' ' + body


def run(mode):
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    raw = open(TEXTS, 'rb').read()
    case(sha(raw).startswith(TEXTS_SHA), 'the texts bank at its banked bytes (%d bytes, sha256 opening %s)' % (len(raw), TEXTS_SHA))
    L = raw.decode('utf-8').split(NL)
    case(L[5].startswith('---- [E-a] goes with group A') and L[21].startswith('---- [E-b] goes with group B') and L[EC_LINE - 1].startswith('[E-c] ')
         and L[38].startswith('---- end [E]'), 'the texts` block [E]: [E-a] at :6, [E-b] at :22, [E-c] at :38, its end at :39')
    ea, eb = entry_ab(L, 'a', 1), entry_ab(L, 'b', 2)
    ec, ec_filed, ec_parts = entry_c(L[EC_LINE - 1], 3)
    for nm, e in (('E-a', ea), ('E-b', eb), ('E-c', ec)):
        case('<' not in e.replace('<->', '') and e.startswith('## E-%s-' % DATE), '%s: its number set and no placeholder left' % nm)
    case(re.sub(r'\*\*|\n', ' ', ec).count(' ') > 0 and all(p in ec for p in [x[len(lb):] for lb, x in zip(LABELS, ec_parts)]),
         '[E-c]: each of its five parts stands whole in the entry, its words unchanged')
    # ### the keys each filed entry names, APPLIED
    EJ = json.load(io.open(os.path.join(RELAY, 'data', 'b803_editions.json'), encoding='utf-8'))
    applied = set(r['id'] for p in EJ['papers'] for r in p['rows'] if r['verdict'] == 'APPLIED')
    want_a = ['TI-H%d' % i for i in range(1, 9)] + ['TI-H12']
    want_b = ['SI-G1', 'SI-G2', 'SI-G3', 'SI-G4', 'WS-G1', 'WS-G2']
    case(all(k in applied for k in want_a) and all(k in applied for k in want_b),
         '[E-a]`s keys TI-H1 to TI-H8 and TI-H12, and [E-b]`s SI-G1 to SI-G4, WS-G1 and WS-G2, each APPLIED (data/b803_editions.json): both filed')
    sf = io.open(os.path.join(RELAY, 'data', 'b803_safe.txt'), encoding='utf-8').read()
    case(all(('### ### **%s ENTERED IN PLACE' % k) in sf for k in ('THIRD', 'SI', 'WSC')), 'the three papers the two entries correct entered (data/b803_safe.txt)')
    rc, er = git('show', 'HEAD:%s' % ER)
    work = open(os.path.join(K.PP, ER), 'rb').read()
    case(rc == 0 and work == er, 'ERRATA.md: its working file its blob at the papers` HEAD')
    case(er.endswith(b'\n') and not er.endswith(b'\n\n'), 'ERRATA.md ends with one line end (its last line :%d)' % er.count(b'\n'))
    ers = er.decode('utf-8')
    case(('## E-%s-' % DATE) not in ers and 'b803' not in ers, 'ERRATA.md holds no entry of this date and no line of b803')
    case(ers.split(NL)[1466].startswith('**Dated line (2026-12-04, b779, `(R389)`(5)(f)) — PATHS TO THE CRITICAL LINE v1.4: NO DEPOSITED EDITION.**'),
         'ERRATA :1467 the form`s first line, as (9)(b) names it')
    rr, reg = git('show', 'HEAD:%s' % REG)
    RL = reg.decode('utf-8').split(NL)
    lines = []
    for P in PAPERS:
        key, path, title, dep, at, row, rowline, ent = P
        rcp, pb = git('show', '%s:%s' % (EDCOMMIT, path))
        rch, ph = git('show', 'HEAD:%s' % path)
        PL = pb.decode('utf-8').split(NL)
        case(rcp == 0 and rch == 0 and pb == ph, '%s: the edition at the papers` %s and at HEAD, equal' % (key, EDCOMMIT))
        if dep:
            case(('deposited' in PL[at - 1]) and (dep in PL[at - 1]) and PL[at - 3].startswith('## For readers of the deposited edition'),
                 '%s: its :%d names the deposited edition %s, under its heading For readers of the deposited edition' % (key, at, dep))
            case(RL[rowline - 1].startswith('| %s | ' % row) and ('| %s |' % ('v2.3' if dep == 'v2.3' else 'v5.18')) in RL[rowline - 1]
                 and (dep == 'v2.3' or 'v5.10.2' in RL[rowline - 1]),
                 '%s: REGISTRY :%d is row %s and gives the version %s' % (key, rowline, row, dep))
        else:
            j = at
            while j < len(PL) and not PL[j].startswith('#'):
                j += 1
            sect = NL.join(PL[at - 1:j])
            case(PL[at - 1].startswith('#') and not DEPOSIT_RX.search(sect),
                 '%s: its section at :%d to :%d names no deposit (no "deposit", "Zenodo" or "DOI")' % (key, at, j))
            rows_of = [l for l in RL if re.search(r'(\(|\| )%s(;|\s\|)' % re.escape(row), l)]
            case(bool(rows_of) and not any(re.search(r'Zenodo|DOI|PUBLISHED|deposited as', l) for l in rows_of),
                 '%s: REGISTRY row %s with its row updates (%d lines) names no deposit' % (key, row, len(rows_of)))
        lines.append(dated(P, PL, RL))
    case(len(lines) == 11 and len(set(l.split('—')[1].split(':')[0] for l in lines)) == 11, 'eleven dated lines, one for each edition')
    case(sum(1 for l in lines if 'is filed with it' in l) == 3, 'three dated lines name an entry: The Third Identity Element (1), Spectral Inertness and Which Structure Confines (2)')
    paras = [ea, eb, ec] + lines
    add = ''.join(NL + p + NL for p in paras)
    new = er + add.encode('utf-8')
    case(new.startswith(er), 'the file a prefix of the composition')
    I = KT.ids()
    case(bool(I) and sum(add.lower().count(i.lower()) for i in I if i) == 0 and HM.count(add) == 0,
         'no identifier the keys tool reads (%d) and no host form in what is appended' % len([i for i in I if i]))
    case(not re.search(r'\d+\.\d{5,}', add), 'no figure with five or more places in what is appended (no value of a zero)')
    try:
        entry_c('[E-x] A. Filed: with x, on y What was predicted z', 3)
        bad = False
    except (SystemExit, ValueError):
        bad = True
    case(bad, 'PLANTED: an [E-c] line opening another key, or missing its parts, refused')
    bogus = list(PAPERS[1])
    bogus[4] = 1
    PLb = git('show', '%s:%s' % (EDCOMMIT, bogus[1]))[1].decode('utf-8').split(NL)
    case(not ('deposited' in PLb[0] and 'v2.3' in PLb[0]), 'PLANTED (negative): Which Structure Confines` :1 names no deposited edition (the check can fail)')
    print('b803 -- (R413)(9)(b): THE ENTRIES OF ERRATA AND THE DATED LINES, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
    print()
    for p in paras:
        print('  ' + p.replace(NL, ' / ')[:240])
    print()
    for ok, w in ctl:
        print('  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w))
    good = sum(1 for ok, _w in ctl if ok)
    if good != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if mode != 'write':
        print('### ### **ENTRIES 3 ; DATED LINES 11 ; CONTROLS %d OF %d AS WANTED ; DRY.**' % (good, len(ctl)))
        return 0
    p = os.path.join(K.PP, ER)
    with open(p + '.tmp', 'wb') as f:
        f.write(new)
    os.replace(p + '.tmp', p)
    back = open(p, 'rb').read()
    eq = back == new
    first = er.count(b'\n') + 2
    rows = []
    n = first
    for i, para in enumerate(paras):
        nm = ('E-%s-%d' % (DATE, i + 1)) if i < 3 else 'dated line %s' % PAPERS[i - 3][0]
        rows.append(dict(item=nm, er_line=n, lines=para.count(NL) + 1, sha=sha(para)[:16]))
        n += para.count(NL) + 2
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    bank = ['b803 -- (R413)(9)(b): THE THREE ENTRIES AND THE ELEVEN DATED LINES APPENDED TO ERRATA.md BY tools/b803_errata.py write (%s)' % stamp, '',
            '### ERRATA.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(er), sha(er)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    bank += ['  %s -> ERRATA.md :%d (%d line(s)), sha256 %s' % (r['item'], r['er_line'], r['lines'], r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **ENTRIES 3 FILED (E-%s-1 TO -3) ; DATED LINES 11 ; ERRATA.md :%d TO :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        DATE, first, n - 2, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b803_errata.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b803_errata.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b803', rows=rows, before=sha(er), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
