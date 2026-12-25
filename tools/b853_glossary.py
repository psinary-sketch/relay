# -*- coding: utf-8 -*-
"""b853, (R463)(5)(e): THE GLOSSARIES AFTER THE KEYS. One bank, data/b853_glossary.txt, written when the editions are written and before a
gate is read; carried from tools/b852_glossary.py by scratch mkgloss849.py and set from (R463)(5)(e)'s own words:

(5)(e): "No entry Relay is compared at this act, none being written. For each of the twenty papers as they would stand inside the scratch
prints each name that stands twice in the Glossary, by the comparison with a leading article taken off and without regard to capitals, its
planted pair printed as one name standing twice: none is wanted. Where a key of this act writes in a Glossary, the entry's name is read
after the key. A name that stands twice is an item of that paper's gate by (6)(b)."

WHAT IS SET FROM b852's TOOL (scratch setrest853.py): the twenty are the seven editions of part 2 (data/b853_keys.txt) at the
papers' HEAD, and the thirteen papers that take no key, each read at the HEAD at its digest inside ((5)(a), the thirteen of
tools/b853_repin.py's STANDING); the keys of group B placed by their item, the 8 version keys unplaced; each key whose place falls
in its source's Glossary printed with the names of the entries its new text writes, read after the key ((5)(e), (2)). The reading of
a Glossary line, norm() and twice() are b852's unchanged. Nothing of a paper is printed but its Glossary's place, counts and entry names.
The foot: PAPERS n ; EDITIONS n ; STANDING n ; TWICE n ; THE KEYS IN A GLOSSARY n ; NO ENTRY RELAY COMPARED ; CONTROLS n OF n ; the reading of (5)(e).

Usage: python -X utf8 -I -u tools/b853_glossary.py [write]   (no argument: the dry run, nothing written)"""
import hashlib, io, os, re, subprocess, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
T = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, T)
import b853_keys as K
D = os.path.join(os.path.dirname(T), 'data')
OUT = os.path.join(D, 'b853_glossary.txt')
N_EDS, N_STAND, N_PAPERS = 7, 13, 20
STANDING = (('phase1.5/spectral/BALANCE_AND_POSITIVITY_v1_0_20.md', '90fb4c1a16a90c52'),
            ('day1/Exhaustive_Enumeration_v3_14.md', '76866cc5066a7ef7'),
            ('phase1.5/method/INVARIANCE_BARRIERS_v2_25.md', 'ebe55d7bb9ccecab'),
            ('day1/Silence_of_Foundations_v3_17.md', '95a381deaeae97a6'),
            ('day1/Spectral_Inertness_v3_14.md', 'f1ea8aa08a247b5b'),
            ('phase1.5/proofs/THE_ALPOGE_ARCHIVE_BESIDE_WEILS_CRITERION_v1_23.md', '127749c71b2754aa'),
            ('phase1.5/proofs/THE_EXCLUSION_ARGUMENT_FOR_XI_STEP_BY_STEP_v1_17.md', '1f6f165e51acb953'),
            ('phase1.5/rcurve/THE_LEVEL_CURVES_OF_THE_REAL_PART_OF_XI_v1_0_14.md', '22edfd3c32b36e69'),
            ('phase1.5/deep-structure/THE_PAIR_TWO_THREE_AND_THE_SEVEN_QUADRATIC_FIELDS_v1_17.md', '333732d7fe542380'),
            ('phase1.5/proofs/THE_UNCONDITIONAL_SURROUND_v1_22.md', '0b4eaf2e866e26e1'),
            ('day1/Third_Identity_Element_v4_17.md', '729626152ea673fb'),
            ('day1/WEIL_POSITIVITY_IS_EQUIVALENT_TO_THE_RIEMANN_HYPOTHESIS_v3_21.md', '11c626f3bc7ebeef'),
            ('day1/Which_Structure_Confines_v3_1_25.md', 'f3dc2f86e2dc01af'))   # ### (R463)(2), the thirteen that take no key, as tools/b853_repin.py has them
TWO = ()   # ### (R463)(5)(e): the entries a key writes are read in THE KEYS IN A GLOSSARY below, by their names after the key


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
    out = ['b853 -- (R463)(5)(e): THE GLOSSARIES AFTER THE KEYS, each name standing twice by the comparison with the article taken off, over the'
           ' twenty papers as they would stand inside (the seven editions and the thirteen that stand); each key that writes in a Glossary read after the key,'
           ' read at PLACE-papers HEAD %s by tools/b853_glossary.py' % head, '']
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
    t = io.open(os.path.join(D, 'b853_keys.txt'), encoding='utf-8').read()
    eds = K.parse(t)[0]   # ### b853: part 2 alone, no part 3 at this act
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
    out += ['', '## THE KEYS IN A GLOSSARY ((5)(e), (2)): each key whose place, the source`s line its item names, falls in its source`s Glossary, with the names of the entries its new text writes, read after the key']
    inside, placed, unplaced, found_once = 0, 0, [], 0
    keys = K.parse(t)[2]
    for e in eds:
        sL = git('show', 'HEAD:' + e['src']).decode('utf-8').split('\n')
        etx = git('show', 'HEAD:' + e['new']).decode('utf-8')
        sgl = glossary(sL)
        for k in [k for k in keys if k['paper'] == e['src']]:
            m = re.search(r'the place at :(\d+)', k['item'])   # ### b852 mend: the place stands in the key's item, not its ref
            ln = int(m.group(1)) if m else None
            placed += 1 if ln else 0
            unplaced.extend([] if ln else [k['id']])
            if sgl and ln and sgl[0] + 1 <= ln <= sgl[1]:
                inside += 1
                nm = [entry(x.strip())[0] for x in k['new'].split('\n') if entry(x.strip())]
                once = (etx.count(k['new']) == 1) if k['new'] else True
                found_once += 1 if once else 0
                el = (etx[:etx.find(k['new'])].count('\n') + 1) if (k['new'] and k['new'] in etx) else None
                # ### b853 mend after its dry of 02:44Z: a run inside an entry names the entry it stands in, read at the edition's line after the key ((5)(e))
                EL_ = etx.split('\n')
                host = entry(EL_[el - 1].strip()) if el else None
                out.append('  IN A GLOSSARY: %s %s at the source`s :%d, the edition`s :%s ; its new text found once in the edition %s ; the entries it writes, by name after the key: %s' % (
                    os.path.basename(e['new']), k['id'], ln, el if el else '-', once, '; '.join(nm) or ('a run inside the entry %s' % (host[0] if host else 'NOT READ AT THE EDITION`S LINE'))))
    ah = [k for k in keys if re.search(r'-B\d+$', k['id'])]   # ### b853: group B, 9, and the 8 version keys
    case(placed == len(ah) == 9 and len(unplaced) == 8 and all(re.search(r'-V\d+$', x) for x in unplaced),
         'each key of group B placed by its item (%d of %d) ; unplaced %d, each a version key' % (placed, len(ah), len(unplaced)))
    case(found_once == inside, 'each key in a Glossary: its new text found once in its edition (%d of %d), so that the names are read after the key' % (found_once, inside))
    case(nogl == 0, 'a Glossary found in each of the twenty (not found %d)' % nogl)
    held = ntw == 0 and all(C)
    out += ['', '### ### **(5)(e): PAPERS %d ; EDITIONS %d ; STANDING %d ; TWICE %d ; THE KEYS IN A GLOSSARY %d ; NO ENTRY RELAY COMPARED, NONE WRITTEN ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
        len(papers), len(eds), sum(1 for p in papers if p[0] == 'STANDS'), ntw, inside, sum(C), len(C), 'NONE STANDING TWICE, AS WANTED' if held else 'NOT AS WANTED')]
    txt = '\n'.join(out) + '\n'
    if W:
        with open(OUT, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(txt)
        print('WRITTEN data/b853_glossary.txt %d bytes' % len(txt.encode('utf-8')))
        print(out[-1])
    else:
        print(txt)
        print('DRY, NOTHING WRITTEN')


if __name__ == '__main__':
    main(sys.argv[1:])
