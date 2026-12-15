# -*- coding: utf-8 -*-
"""tools/b815_errata.py -- b815, (R425)(9)(b) AND (c): A DATED LINE FOR EACH OF THE SEVEN EDITIONS, AND THE ENTRY [E1], APPENDED TO ERRATA.md.
From tools/b814_errata.py, its dated lines' form and checks kept, under this act's name ((R425)(2)(ci)); written by the Write tool and
committed before its run.

(9)(b): "For each edition this act writes, a dated line in ERRATA.md in the form of its dated lines of 15 December 2026 (ERRATA.md :1571 to
:1609), saying which deposited edition the paper has or that it has none, and in a sentence what the edition changes." (9)(c): "THE ENTRY
[E1] of block [E], filed in ERRATA.md in the form of the entry at its :1501 to :1513, under the next free number of the act's date, where The
Instructions' edition v5.6 is written; its line Status is set by the seat from the banks."

THE DATED LINES, one for each edition in (6)'s order. A paper with a deposited edition (A Place to Stand, The Instructions) names it, the
line of its own section "For readers of the deposited edition" that names it and the REGISTRY row that gives that version, as :1597 and :1591
do; a paper with none (five) names its own section for readers of an earlier edition (or its Errata section), which names no deposit, and its
REGISTRY row, which with its row updates names no deposit. Then the sentence of what the edition changes, by its keys as part 2's head and
(R425)(4)(c) name them, and "No entry is filed by this line." THE ENTRY: the texts' [E1] (:12 to :17), its heading under E-2026-12-15-1 (no
entry of the act's date stands), its Filed line dated, and its Status from the banks. The editions are the papers' b5bb6881, each equal at
HEAD; sections and rows read at the papers' HEAD by scratch errlines815.py (read only).

  python -X utf8 -I -u tools/b815_errata.py dry|write    write: ERRATA.md in the papers' repository; data/b815_errata.txt and .json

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
import b815_worklist as K   # noqa: E402
import b815_keys as KT      # noqa: E402
import b815_gate as GT      # noqa: E402
import hostmask as HM       # noqa: E402

NL = '\n'
DATE = '2026-12-15'
ER = 'ERRATA.md'
REG = 'REGISTRY.md'
ED7 = 'b5bb6881'
GATED_SEVEN = '6e05254c'
ENTRY_ID = 'E-2026-12-15-1'
TEXTS = os.path.join(RELAY, 'data', 'b815_texts.txt')
TEXTS_SHA = 'e5f58ba7'
E_AT = (12, 17)
DEPOSIT_RX = re.compile(r'deposit|Zenodo|DOI', re.I)
ROWDEP_RX = re.compile(r'Zenodo|DOI|PUBLISHED|deposited as')
DEPOSITED_SEVEN = 'outputs/DEPOSITED-v1.1.2/Seven_Mechanism_Classes.md'
DEPOSITED_SEVEN_AT = 67
DEPOSITED_SEVEN_NEEDLE = 'The Epstein zeta functions provide model-theoretic separation: they possess C₃ (functional equation) but lack C₅'
LATE = ' the wording%s b814\'s gate reads printed for its closing.'
CHANGE = {
    'APTS': ('The edition says Independence of the condition on the two structures of the object, the archimedean and the multiplicative '
             '(§9.3), and calls the seven classes and their closures separate, each class\'s exclusion checked on its own and none resting on '
             'another class\'s result (keys PS-I1 to PS-I7); the opening of Appendix R10 gives the second reason the earlier theorem is '
             'withdrawn, the proof it reports standing below as history (PS-I8); and four sentences of Parts II and IV are re-cut: the '
             'programme\'s row in the table of translations, what the method eliminates in the words of the template above it, the test at the '
             'Continuum Hypothesis with its criteria named for what they test, and what the five paths cover (PS-B1 to PS-B4). Four sentences '
             'of its own that call the classes or their constraints independent of one another, untouched by a key, were printed by its gate '
             'and are carried to its next edition (relay `data/b815_gate_read_APTS.txt`). Its deposited edition is read for the word by the '
             'navigator before an entry on it is drafted (%s, its Scope).' % ENTRY_ID),
    'PATHS': ('The edition calls the derivation paths separate lines of work, in the place of "independent" (key PA-I1), by the wording shown '
              'to the author on 11 December 2026, and takes up the fact item at `OPEN_TRAILS.md:20561`; its text is otherwise as it stood in '
              'v1.13.'),
    'SEVEN': ('The edition says "separate" in the place of "independent" for the sources, adds once where Independence is said, sets the '
              'labels at the transformation stage and the output stage, and adds one row to its note for readers of the deposited edition '
              '(keys IN-I1 to IN-I5 and IN-E1). The deposited edition v3.3 holds the sentence on the Epstein zeta functions corrected at v5.5 '
              'and the word (`%s:%d`); its entry is %s, filed after these lines.' % (DEPOSITED_SEVEN, DEPOSITED_SEVEN_AT, ENTRY_ID)),
    'EPS': ('The edition\'s Summary gives the properties of §6 each at its reach, the continuation, the functional equation and the count at '
            'every form and the explicit formula and the criterion at each form that represents 1; the heading of §6 names the family beside '
            'the control; and the closing paragraph of Theorem 6 says that the inequality fails at some test function, which is what the '
            'equivalence gives (keys CT-G1 to CT-G3):' + LATE % 's'),
    'EXCL': ('The edition\'s step 5 has one form of statement at ζ and at Z, ζ being no member of the family of forms, and says that the '
             'verdict differs from one function to another (keys EX-G1 and EX-G2):' + LATE % 's'),
    'ARITY': ('The edition names Weil\'s criterion at ζ again in the two sentences that named it, standing as they now do after the sentence '
              'on the forms (key IA-G1):' + LATE % ''),
    'INV': ('The edition says "each form of the family that represents 1" where it said "those forms" (key IB-G1); after the sentence on '
            'what is compiled across the family it says that in Tate\'s terms these are the Riemann–Roch side of the theory, the functional '
            'equation of a lattice sum coming from Poisson summation over the lattice, which asks nothing about a product over primes, and '
            'that the place of the zeros is not among its consequences, as the located zero shows (key IB-R1); and its References take '
            'Tate\'s thesis (key IB-R2). The read of the thesis at its text found the theorem it names for Riemann and Roch, derived from its '
            'Poisson formula for the adeles and used for the functional equation (relay `data/b815_tate_read.txt`).'),
}
# ### (key, the short title, the deposited edition or None, its date as said, the line of its own section that names the deposit (or the
# ### heading of its section for readers of an earlier edition, or of errata), the REGISTRY row, the row's line (deposited) or None)
PAPERS = (
    ('APTS', 'A Place to Stand', 'v5.10.2', 'deposited in July 2026', 2045, 'd1-1', 83),
    ('PATHS', 'Paths to the critical line', None, None, 344, '1.5a-5', None),
    ('SEVEN', 'The Instructions in the Specification of ξ(s)', 'v3.3', 'of 24 July 2026', 238, 'd1-5', 87),
    ('EPS', 'The Control at Discriminant −23', None, None, 587, '1.5c-24', None),
    ('EXCL', 'The Exclusion Argument for ξ(s), Step by Step', None, None, 182, '1.5a-9', None),
    ('ARITY', 'Index Arity at the Critical Line', None, None, 123, '1.5a-7', None),
    ('INV', 'Invariance Barriers', None, None, 182, '1.5h-8', None),
)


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


def dated(P, PL):
    key, title, dep, when, at, row, rowline = P
    title_h = upper(title)
    path = GT.EDITIONS[key]
    v = version(path)
    if dep:
        h = '**Dated line (%s, b815, `(R425)`(9)(b)) — %s %s: ITS DEPOSITED EDITION IS %s.**' % (DATE, title_h, v, dep)
        body = ('%s %s (`%s`, the papers\' %s) is written by part 2\'s keys of `(R425)`; its deposited edition is %s, %s, the one its own '
                'section "For readers of the deposited edition" names (`%s:%d`), and REGISTRY row %s gives that version (`REGISTRY.md:%d`).'
                % (title, v, path, ED7, dep, when, path, at, row, rowline))
    else:
        sec = PL[at - 1].lstrip('#').strip()
        h = '**Dated line (%s, b815, `(R425)`(9)(b)) — %s %s: NO DEPOSITED EDITION.**' % (DATE, title_h, v)
        body = ('%s %s (`%s`, the papers\' %s) is written by part 2\'s keys of `(R425)`; the paper has none: its own section "%s" (`%s:%d`) '
                'names no deposit, and REGISTRY row %s, read with its row updates, names no deposit.' % (title, v, path, ED7, sec, path, at, row))
    return h + ' ' + body + ' ' + CHANGE[key] + ' No entry is filed by this line.'


def entry(TL):
    """the entry [E1] from the texts' lines :12 to :17, in the form of ERRATA :1501 to :1513"""
    a, b = E_AT
    E = TL[a - 1:b]
    if not E[0].startswith('[E1] HEADING: ') or not E[1].startswith('**Filed:** the act\'s date, under') or not E[5].startswith('**Scope:**'):
        raise SystemExit('### THE TEXTS :%d TO :%d ARE NOT THE ENTRY [E1] AS DELIVERED' % (a, b))
    head = '## %s -- %s' % (ENTRY_ID, E[0][len('[E1] HEADING: '):])
    filed = E[1].replace('**Filed:** the act\'s date, under', '**Filed:** %s, under' % DATE, 1)
    status = ('**Status:** corrected at v5.5 and v5.6, the edition v5.6 entered in the gated repository by `(R425)`(6)(d) at its %s (relay '
              '`data/b815_safe.txt`); the deposited edition v3.3 stands as deposited.' % GATED_SEVEN)
    return [head, filed] + E[2:6] + [status]


def run(mode):
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))
    case([P[0] for P in PAPERS] == list(GT.ORDER), 'the seven papers in (6)`s order, the gate tool`s ORDER')
    case(all(P[1].lower() in GT.TITLES[P[0]].lower() for P in PAPERS), 'each short title read inside its edition`s own head title')
    raw = open(TEXTS, 'rb').read()
    case(sha(raw).startswith(TEXTS_SHA), 'the texts bank at its banked bytes (%d bytes, sha256 opening %s)' % (len(raw), TEXTS_SHA))
    TL = raw.decode('utf-8').split(NL)
    rc, er = git('show', 'HEAD:%s' % ER)
    work = open(os.path.join(K.PP, ER), 'rb').read()
    case(rc == 0 and work == er, 'ERRATA.md: its working file its blob at the papers` HEAD')
    case(er.endswith(b'\n') and not er.endswith(b'\n\n'), 'ERRATA.md ends with one line end (its last line :%d)' % er.count(b'\n'))
    ers = er.decode('utf-8')
    EL = ers.split(NL)
    ACT_RX = re.compile(r'\bb815\b')
    case(not ACT_RX.search(ers) and bool(ACT_RX.search('(2026-12-15, b815, `(R425)`(9)(b))')) and not ACT_RX.search('`2b234fcdb815750d`'),
         'ERRATA.md holds no line of b815 (the name read as a word: %d substring hit(s)) ; PLANTED: a dated line of b815 is found, a hash '
         'holding the letters passes' % ers.count('b815'))
    ID_RX = re.compile(r'^## E-%s-(\d+)\b' % DATE, re.M)
    taken = [int(n) for n in ID_RX.findall(ers)]
    case(taken == [] and ID_RX.findall('## E-%s-1 -- x\n' % DATE) == ['1'],
         'no entry of the act`s date stands, so [E1] takes %s ; PLANTED: an entry of the date is found' % ENTRY_ID)
    case(EL[1570].startswith('**Dated line (2026-12-15, b814, `(R424)`(9)(b)) — THE CONTROL AT DISCRIMINANT −23 v1.11: NO DEPOSITED EDITION.**')
         and EL[1608].startswith('**Dated line (2026-12-15, b814, `(R424)`(9)(b)) — SIMPLICITY OF RIEMANN ZEROS v2.0.7: NO DEPOSITED EDITION.**')
         and EL[1596].startswith('**Dated line (2026-12-15, b814, `(R424)`(9)(b)) — A PLACE TO STAND v7.10: ITS DEPOSITED EDITION IS v5.10.2.**'),
         'ERRATA :1571 to :1609 the form`s lines, as (9)(b) names them')
    case(EL[1500].startswith('## E-2026-12-13-2 -- ') and EL[1502].startswith('**Filed:** 2026-12-13, under')
         and EL[1504].startswith('**What the lines say:**') and EL[1506].startswith('**What is true:**')
         and EL[1508].startswith('**The correction:**') and EL[1510].startswith('**Scope:**') and EL[1512].startswith('**Status:**'),
         'ERRATA :1501 to :1513 the entry`s form, as (9)(c) names it: heading, Filed, What the lines say, What is true, The correction, '
         'Scope, Status, one blank line between')
    rr, reg = git('show', 'HEAD:%s' % REG)
    RL = reg.decode('utf-8').split(NL)
    lines = []
    for P in PAPERS:
        key, title, dep, when, at, row, rowline = P
        path = GT.EDITIONS[key]
        rcp, pb = git('show', '%s:%s' % (ED7, path))
        rch, ph = git('show', 'HEAD:%s' % path)
        PL = pb.decode('utf-8').split(NL)
        case(rcp == 0 and rch == 0 and pb == ph and bool(pb), '%s: the edition at the papers` %s and at HEAD, equal' % (key, ED7))
        if dep:
            case(PL[at - 3] == '## For readers of the deposited edition' and 'deposited' in PL[at - 1] and dep in PL[at - 1],
                 '%s: its :%d names the deposited edition (%s), under its heading For readers of the deposited edition at :%d' % (key, at, dep, at - 2))
            cells = [c.strip() for c in RL[rowline - 1].split('|')]
            want = 'v5.18' if dep == 'v5.10.2' else dep
            case(len(cells) > 5 and cells[1] == row and cells[4] == want and (dep != 'v5.10.2' or 'v5.10.2' in RL[rowline - 1]),
                 '%s: REGISTRY :%d is row %s and gives the version %s' % (key, rowline, row, dep))
        else:
            j = at
            while j < len(PL) and not PL[j].startswith('#'):
                j += 1
            sect = NL.join(PL[at - 1:j])
            case(PL[at - 1].startswith('#') and (PL[at - 1].lstrip('#').strip().startswith('For readers of') or PL[at - 1].lstrip('#').strip() == 'Errata')
                 and not DEPOSIT_RX.search(sect), '%s: its section at :%d to :%d names no deposit' % (key, at, j))
            rows_of = [l for l in RL if re.search(r'(\(|\| )%s(;|\s\|)' % re.escape(row), l)]
            case(bool(rows_of) and not any(ROWDEP_RX.search(l) for l in rows_of),
                 '%s: REGISTRY row %s with its row updates (%d lines) names no deposit' % (key, row, len(rows_of)))
        lines.append(dated(P, PL))
    rcd, db = git('show', 'HEAD:%s' % DEPOSITED_SEVEN)
    DL = db.decode('utf-8').split(NL)
    case(rcd == 0 and DEPOSITED_SEVEN_NEEDLE in DL[DEPOSITED_SEVEN_AT - 1] and 'genuinely independent' in DL[DEPOSITED_SEVEN_AT - 1],
         'The Instructions: the deposited copy %s holds the corrected sentence and the word at :%d' % (DEPOSITED_SEVEN, DEPOSITED_SEVEN_AT))
    safe = io.open(os.path.join(RELAY, 'data', 'b815_safe.txt'), encoding='utf-8').read()
    case(GATED_SEVEN in safe and 'THE_INSTRUCTIONS_IN_THE_SPECIFICATION_OF_XI_v5_6.md' in safe
         and git('cat-file', '-e', 'HEAD:data/b815_safe.txt', repo=RELAY)[0] == 0,
         'the Status`s source: data/b815_safe.txt, committed at the relay`s HEAD, names v5.6 entered at %s' % GATED_SEVEN)
    E = entry(TL)
    case(len(E) == 7 and E[0].startswith('## %s -- The Instructions in the Specification of ξ(s), Stage by Stage: ' % ENTRY_ID)
         and E[1].startswith('**Filed:** %s, under `(R425)`(9)(c)' % DATE) and "the act's date" not in E[1]
         and [e.split(':**')[0] for e in E[1:]] == ['**Filed', '**What the lines say', '**What is true', '**The correction', '**Scope', '**Status'],
         'the entry [E1]: its heading under %s and its six lines in the form`s order, Filed dated' % ENTRY_ID)
    try:
        entry(['x'] * 20)
        bad = False
    except SystemExit:
        bad = True
    case(bad, 'PLANTED: a texts bank whose :12 is not [E1] refused by entry')
    case(len(lines) == 7 and len(set(l.split('—')[1].split(':')[0] for l in lines)) == 7, 'seven dated lines, one for each edition')
    case(sum(1 for l in lines if 'ITS DEPOSITED EDITION IS' in l.split('**')[1]) == 2
         and sum(1 for l in lines if 'NO DEPOSITED EDITION' in l.split('**')[1]) == 5, 'two name a deposited edition, five say the paper has none')
    case(all(CHANGE[P[0]] in l for P, l in zip(PAPERS, lines)), 'each dated line says in its sentence what the edition changes')
    case(all(l.endswith('No entry is filed by this line.') for l in lines), 'each dated line says no entry is filed by it')
    allp = lines + E
    case(all(l.count('`') % 2 == 0 for l in allp) and '`a` b`'.count('`') % 2 == 1,
         'each appended paragraph`s code spans closed (an even count of backticks) ; PLANTED: an odd count is found')
    add = ''.join(NL + p + NL for p in allp)
    new = er + add.encode('utf-8')
    case(new.startswith(er) and new.count(b'\n') == er.count(b'\n') + 28, 'the file a prefix of the composition, 28 line ends added (7 lines '
         'and the entry`s 7 paragraphs, each after one blank line)')
    I = KT.ids()
    case(bool(I) and sum(add.lower().count(i.lower()) for i in I if i) == 0 and HM.count(add) == 0,
         'no identifier the keys tool reads (%d) and no host form in what is appended' % len([i for i in I if i]))
    case(not re.search(r'\d+\.\d{5,}', add), 'no figure with five or more places in what is appended (no value of a zero)')
    case('Ξ' not in add and add.count('ξ(s)') >= 2, 'no capital Xi in what is appended, xi(s) kept in the headings')
    PLb = git('show', '%s:%s' % (ED7, GT.EDITIONS['INV']))[1].decode('utf-8').split(NL)
    case(not PLb[181].startswith('## For readers of the deposited edition'),
         'PLANTED (negative): Invariance Barriers` :182 is not a deposited edition`s heading (the check can fail)')
    cells_bad = [c.strip() for c in RL[89].split('|')]
    case(cells_bad[4] != 'v3.3', 'PLANTED (negative): REGISTRY :90 read for v3.3 fails (the row check can fail)')
    print('b815 -- (R425)(9)(b), (c): THE DATED LINES AND THE ENTRY OF ERRATA, %s (%s)' % (mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
    print()
    for p in allp:
        print('  ' + (p if mode != 'write' else p[:200]))   # ### the dry prints each paragraph whole, for the read by hand before the write
    print()
    for ok, w in ctl:
        print('  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w))
    good = sum(1 for ok, _w in ctl if ok)
    if good != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if mode != 'write':
        print('### ### **ENTRIES 1 (%s) ; DATED LINES 7 ; CONTROLS %d OF %d AS WANTED ; DRY.**' % (ENTRY_ID, good, len(ctl)))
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
    for P, para in zip(PAPERS, lines):
        rows.append(dict(item='dated line %s' % P[0], er_line=n, lines=1, deposited=P[2], sha=sha(para)[:16]))
        n += 2
    rows.append(dict(item='entry %s' % ENTRY_ID, er_line=n, lines=13, deposited='v3.3', sha=sha(NL.join(E))[:16]))
    last = n + 12
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    bank = ['b815 -- (R425)(9)(b), (c): THE SEVEN DATED LINES AND THE ENTRY %s APPENDED TO ERRATA.md BY tools/b815_errata.py write (%s)' % (ENTRY_ID, stamp), '',
            '### ERRATA.md: %d bytes, sha256 %s before; %d bytes, sha256 %s after; read back %s' % (len(er), sha(er)[:16], len(new), sha(new)[:16], 'EQUAL' if eq else 'DIFFERS'), '']
    bank += ['  %s (%s) -> ERRATA.md :%d (%d line%s), sha256 %s' % (r['item'], 'deposited ' + r['deposited'] if r['deposited'] else 'none deposited',
                                                                    r['er_line'], r['lines'], '' if r['lines'] == 1 else 's', r['sha']) for r in rows]
    bank += [''] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    bank += ['', '### ### **ENTRIES 1 (%s) ; DATED LINES 7 ; ERRATA.md :%d TO :%d ; READ BACK %s ; CONTROLS %d OF %d AS WANTED.**' % (
        ENTRY_ID, first, last, 'EQUAL' if eq else 'DIFFERS', good, len(ctl))]
    with io.open(os.path.join(RELAY, 'data', 'b815_errata.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(bank) + NL)
    with io.open(os.path.join(RELAY, 'data', 'b815_errata.json'), 'x', encoding='utf-8', newline='\n') as f:
        json.dump(dict(act='b815', rows=rows, before=sha(er), after=sha(new), read_back=eq), f, indent=1)
    print(NL.join(bank))
    return 0 if eq else 1


if __name__ == '__main__':
    if sys.argv[1:] in (['dry'], ['write']):
        sys.exit(run(sys.argv[1]))
    sys.exit(__doc__)
