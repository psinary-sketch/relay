# -*- coding: utf-8 -*-
"""b852, (R462)(5)(e): THE GLOSSARIES AFTER THE KEYS. One bank, data/b852_glossary.txt, written when the editions are written and before a
gate is read; carried from tools/b851_glossary.py by scratch mkgloss849.py and set from (R462)(5)(e)'s own words:

(5)(e): "No entry Relay is compared at this act, none being written. For each of the twenty papers as they would stand inside the scratch
prints each name that stands twice in the Glossary, by the comparison with a leading article taken off and without regard to capitals, its
planted pair printed as one name standing twice: none is wanted. No key of this act writes in a Glossary. A name that stands twice is an
item of that paper's gate by (6)(b)."

WHAT IS SET FROM b851's TOOL (scratch setgloss851.py): the twenty are the three editions of part 2 (data/b852_keys.txt) at the papers'
HEAD, and the seventeen papers that take no key, each read at the HEAD at its digest inside ((5)(a), the seventeen of
tools/b852_repin.py's STANDING); the keys of group N placed by their item, the 4 version keys unplaced. The reading of
a Glossary line, norm() and twice() are b851's unchanged. Nothing of a paper is printed but its Glossary's place and counts.
The foot: PAPERS n ; EDITIONS n ; STANDING n ; TWICE n ; NO ENTRY WRITTEN AT THIS ACT ; CONTROLS n OF n ; the reading of (5)(e).

Usage: python -X utf8 -I -u tools/b852_glossary.py [write]   (no argument: the dry run, nothing written)"""
import hashlib, io, os, re, subprocess, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
T = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, T)
import b852_keys as K
D = os.path.join(os.path.dirname(T), 'data')
OUT = os.path.join(D, 'b852_glossary.txt')
N_EDS, N_STAND, N_PAPERS = 3, 17, 20
STANDING = (('phase1.5/method/INVARIANCE_BARRIERS_v2_25.md', 'ebe55d7bb9ccecab'),
            ('phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_31.md', '7cfb7fe08e309b9c'),
            ('phase1.5/spectral/THE_CONTROL_AT_DISCRIMINANT_MINUS_23_v1_28.md', 'eeaaa40097052c87'),
            ('phase1.5/spectral/BALANCE_AND_POSITIVITY_v1_0_20.md', '90fb4c1a16a90c52'),
            ('day1/Exhaustive_Enumeration_v3_13.md', '276891e1b213e81c'),
            ('phase1.5/proofs/INDEX_ARITY_AT_THE_CRITICAL_LINE_v1_19.md', 'f770e7601914d0e7'),
            ('phase1.5/simplicity/SIMPLICITY_OF_RIEMANN_ZEROS_v2_0_19.md', '5270aea9f28df766'),
            ('day1/Silence_of_Foundations_v3_16.md', 'f8040f5a012ff8f9'),
            ('day1/Spectral_Inertness_v3_13.md', '2ddbc6406248b7de'),
            ('phase1.5/proofs/THE_ALPOGE_ARCHIVE_BESIDE_WEILS_CRITERION_v1_22.md', '816ac774dad8c650'),
            ('day1/THE_INSTRUCTIONS_IN_THE_SPECIFICATION_OF_XI_v5_17.md', 'd9410f7ead2715f6'),
            ('phase1.5/rcurve/THE_LEVEL_CURVES_OF_THE_REAL_PART_OF_XI_v1_0_14.md', '22edfd3c32b36e69'),
            ('phase1.5/deep-structure/THE_PAIR_TWO_THREE_AND_THE_SEVEN_QUADRATIC_FIELDS_v1_16.md', 'e627807de71c6626'),
            ('phase1.5/proofs/THE_RESIDUE_OF_RH_v2_25.md', 'e559818127bc27fa'),
            ('phase1.5/proofs/THE_UNCONDITIONAL_SURROUND_v1_22.md', '0b4eaf2e866e26e1'),
            ('day1/WEIL_POSITIVITY_IS_EQUIVALENT_TO_THE_RIEMANN_HYPOTHESIS_v3_20.md', '9e0d8b326294fc6c'),
            ('day1/Which_Structure_Confines_v3_1_24.md', 'dc983116bc5e45a9'))   # ### (R462)(2), the seventeen that take no key, as tools/b852_repin.py has them
TWO = ()   # ### (R462)(5)(e): no key of this act writes in a Glossary


def git(*a):
    return subprocess.run(['git', '-C', K.PP] + list(a), capture_output=True).stdout


def entry(line):
    """(name, text, form) of a Glossary line, or None"""
    m = re.match(r'^\|\s*([^|]+?)\s*\|\s*(.*?)\s*\|\s*$', line)
    if m and not re.match(r'^[-: ]+$', m.group(1)) and m.group(1).lower() not in ('term', 'word', 'name', 'entry'):
        return m.group(1), m.group(2), 'table'
    m = re.match(r'^(- )?\*\*(.+?)\.\*\*\s*(.*)$', line)
    if m:
        return m.group(2), m.group(3), 'list' if m.group(1) else 'paragraph'
    m = re.match(r'^(- )?\*\*(.+?)\*\*\s+[—–]\s+(.*)$', line)
    if m:
        return m.group(2), m.group(3), 'dash'
    return None


def norm(name):
    """(5)(e): the name with a leading The, A or An taken off and without regard to capitals"""
    n = re.sub(r'\s+', ' ', name.strip())
    n = re.sub(r'^(the|a|an)\s+', '', n, flags=re.I)
    return n.lower()


def glossary(L):
    for i, l in enumerate(L):
        m = re.match(r'^(#{1,6}) .*Glossary', l)
        if m:
            lev = len(m.group(1))
            j = i + 1
            while j < len(L) and not re.match(r'^#{1,%d} ' % lev, L[j]):
                j += 1
            return i, j
    return None


def entries(L, gl):
    return [(i + 1, entry(L[i].strip())) for i in range(*gl) if entry(L[i].strip())] if gl else []


def twice(ents):
    cnt = {}
    for _ln, e in ents:
        cnt.setdefault(norm(e[0]), []).append(e[0])
    return sorted((k, v) for k, v in cnt.items() if len(v) > 1)


def main(argv):
    W = argv == ['write']
    head = git('rev-parse', '--short=8', 'HEAD').decode('utf-8').strip()
    out = ['b852 -- (R462)(5)(e): THE GLOSSARIES AFTER THE KEYS, each name standing twice by the comparison with the article taken off, over the'
           ' twenty papers as they would stand inside (the three editions and the seventeen that stand); no key of this act writes in a Glossary,'
           ' read at PLACE-papers HEAD %s by tools/b852_glossary.py' % head, '']
    C = []

    def case(ok, words):
        C.append(bool(ok))
        out.append('  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', words))
    out += ['## THE CONTROLS']
    pl = twice([(1, entry('**The control.** a')), (2, entry('**Control.** b'))])
    case(len(pl) == 1 and pl[0][0] == 'control' and len(pl[0][1]) == 2, 'PLANTED: "The control" beside "Control" read as one name standing twice (%r)' % (pl,))
    pl2 = twice([(1, entry('**Exhaustive.** a')), (2, entry('**Domain Ostrowski** — b')), (3, entry('| An instruction | c |')), (4, entry('**Instructions** — d'))])
    case(pl2 == [], 'PLANTED: Exhaustive, Domain Ostrowski, "An instruction" and "Instructions" read as four names, none twice (%r)' % (pl2,))
    case(entry('**Exhaustive** — x') == ('Exhaustive', 'x', 'dash') and entry('| Exhaustive | x |') == ('Exhaustive', 'x', 'table') and entry('- **Exhaustive.** x') == ('Exhaustive', 'x', 'list'),
         'PLANTED FORMS: the dash, the table and the list read as entries named Exhaustive')
    t = io.open(os.path.join(D, 'b852_keys.txt'), encoding='utf-8').read()
    eds = K.parse(t)[0]   # ### b852: part 2 alone, no part 3 at this act
    papers = [('EDITION', e['new'], git('show', 'HEAD:' + e['new'])) for e in eds]
    for f, d in STANDING:
        raw = git('cat-file', '-p', 'HEAD:' + f)
        papers.append(('STANDS' if hashlib.sha256(raw).hexdigest().startswith(d) else 'STANDS, NOT AT ITS DIGEST INSIDE', f, raw))
    case(len(eds) == N_EDS and sum(1 for p in papers if p[0] == 'STANDS') == N_STAND and len(papers) == N_PAPERS,
         'the twenty: editions %d of %d, standing at their digests %d of %d' % (len(eds), N_EDS, sum(1 for p in papers if p[0] == 'STANDS'), N_STAND))
    out += ['', '## THE TWENTY GLOSSARIES: each name standing twice by the comparison of (5)(e) (none wanted)']
    ntw, found, nogl = 0, {}, 0
    for kind, f, raw in papers:
        L = raw.decode('utf-8').split('\n')
        gl = glossary(L)
        nogl += 0 if gl else 1
        ents = entries(L, gl)
        tw = twice(ents)
        ntw += len(tw)
        out += ['  %s (%s): Glossary %s ; entries %d ; TWICE %s' % (os.path.basename(f), kind, (':%d to :%d' % (gl[0] + 1, gl[1])) if gl else 'NOT FOUND', len(ents),
                                                                '; '.join('%s (%s)' % (a, ' / '.join(b)) for a, b in tw) or 'none')]
        for stem, nm in TWO:
            if os.path.basename(f).startswith(stem) and kind == 'EDITION':
                found[nm] = [(ln, L[ln - 1].strip()) for ln, x in ents if norm(x[0]) == nm]
    out += ['', '## NO ENTRY: no key of this act writes in a Glossary ((5)(e)); each key`s place read against the Glossary of its edition']
    inside, placed, unplaced = 0, 0, []
    keys = K.parse(t)[2]
    for e in eds:
        raw = git('show', 'HEAD:' + e['new']).decode('utf-8')
        L = raw.split('\n')
        gl = glossary(L)
        for k in [k for k in keys if k['paper'] == e['src']]:
            m = re.search(r'the place at :(\d+)', k['item'])   # ### b851 mend: the place stands in the key's item, not its ref (the dry of 21:14Z read 0 of 58 placed, nothing written)
            ln = int(m.group(1)) if m else None
            placed += 1 if ln else 0
            unplaced.extend([] if ln else [k['id']])
            if gl and ln and gl[0] + 1 <= ln <= gl[1]:
                inside += 1
                out.append('  IN A GLOSSARY: %s %s at :%d' % (os.path.basename(e['new']), k['id'], ln))
    # ### b851 mend 2: the dry of 21:17Z read 43 of 58 placed, the 15 unplaced the version keys, whose item names the version line and no line
    # ### number; the 43 of groups A and H are placed by their item and the 15 are the version keys, none in a Glossary
    ah = [k for k in keys if re.search(r'-N\d+$', k['id'])]   # ### b852: group N, 5, and the 4 version keys
    case(inside == 0 and placed == len(ah) == 5 and len(unplaced) == 4 and all(re.search(r'-V\d+$', x) for x in unplaced),
         'no key`s place (its item`s line, each edition keeping its source`s count of lines) in its edition`s Glossary (%d) ; placed %d, the keys of group N %d ; unplaced %d, each a version key' % (
             inside, placed, len(ah), len(unplaced)))
    case(nogl == 0, 'a Glossary found in each of the twenty (not found %d)' % nogl)
    held = ntw == 0 and all(C)
    out += ['', '### ### **(5)(e): PAPERS %d ; EDITIONS %d ; STANDING %d ; TWICE %d ; NO ENTRY WRITTEN AT THIS ACT ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
        len(papers), len(eds), sum(1 for p in papers if p[0] == 'STANDS'), ntw, sum(C), len(C), 'NONE STANDING TWICE, AS WANTED' if held else 'NOT AS WANTED')]
    txt = '\n'.join(out) + '\n'
    if W:
        with open(OUT, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(txt)
        print('WRITTEN data/b852_glossary.txt %d bytes' % len(txt.encode('utf-8')))
        print(out[-1])
    else:
        print(txt)
        print('DRY, NOTHING WRITTEN')


if __name__ == '__main__':
    main(sys.argv[1:])
