# -*- coding: utf-8 -*-
"""b869, (R479)(5)(e): THE GLOSSARIES AFTER THE KEYS. One bank, data/b869_glossary.txt, written when the editions are written and before a
gate is read; carried from tools/b855_glossary.py by scratch mkgloss849.py and set from (R479)(5)(e)'s own words:

(5)(e): "No entry Relay is compared at this act, none being written. For each of the twenty papers as they would stand inside the scratch
prints each name that stands twice in the Glossary, by the comparison with a leading article taken off and without regard to capitals, its
planted pair printed as one name standing twice: none is wanted. Where a key of this act writes in a Glossary, the entry's name is read
after the key. A name that stands twice is an item of that paper's gate by (6)(b)."

WHAT IS SET FROM b867's TOOL (scratch set869.py, (R479)(2)(io)): the twenty are the one edition of part 2 (data/b869_keys.txt) at the
papers' HEAD, and the nineteen papers that take no key, each read at the HEAD at its digest inside ((5)(a), the nineteen of
tools/b869_repin.py's STANDING); the keys of group G placed by their item, the 1 version key unplaced; ONE KEY WRITES IN A GLOSSARY,
CT-G9, one entry, The class family of a field; a member; a weight, and the controls are set to that one entry written and to its name
standing once ((5)(e), b867's defect (e)); each key whose place falls
in its source's Glossary printed with the names of the entries its new text writes, read after the key ((5)(e), (2)). The reading of
a Glossary line, norm() and twice() are b855's unchanged. Nothing of a paper is printed but its Glossary's place, counts and entry names.
The foot: PAPERS n ; EDITIONS n ; STANDING n ; TWICE n ; THE KEYS IN A GLOSSARY n ; NO ENTRY RELAY COMPARED ; CONTROLS n OF n ; the reading of (5)(e).

Usage: python -X utf8 -I -u tools/b869_glossary.py [write]   (no argument: the dry run, nothing written)"""
import hashlib, io, os, re, subprocess, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
T = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, T)
import b869_keys as K
D = os.path.join(os.path.dirname(T), 'data')
OUT = os.path.join(D, 'b869_glossary.txt')
N_EDS, N_STAND, N_PAPERS = 1, 19, 20   # ### b869 ((R479)(2)(io), (5)(e)): the Control`s one edition, the nineteen standing, the criterion paper v3.25 among them
STANDING = (('day1/A_Place_to_Stand_v7_39.md', '1b6e26afb0e072f3'),
            ('phase1.5/spectral/BALANCE_AND_POSITIVITY_v1_0_22.md', '9c890c9b3dddb54b'),
            ('day1/Exhaustive_Enumeration_v3_15.md', 'b070696c4cb7e850'),
            ('phase1.5/proofs/INDEX_ARITY_AT_THE_CRITICAL_LINE_v1_21.md', '0e489181b49c1935'),
            ('phase1.5/method/INVARIANCE_BARRIERS_v2_25.md', 'ebe55d7bb9ccecab'),
            ('phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_34.md', '6edf8d2b01119d9f'),
            ('phase1.5/simplicity/SIMPLICITY_OF_RIEMANN_ZEROS_v2_0_21.md', '144a9f36cd71acca'),
            ('day1/Silence_of_Foundations_v3_18.md', '15fb6fc0bad1ea93'),
            ('day1/Spectral_Inertness_v3_15.md', '56a53f3a92112fe6'),
            ('phase1.5/proofs/THE_ALPOGE_ARCHIVE_BESIDE_WEILS_CRITERION_v1_24.md', 'b2884f62aa2d5387'),
            ('phase1.5/proofs/THE_EXCLUSION_ARGUMENT_FOR_XI_STEP_BY_STEP_v1_19.md', '636a13925c641f17'),
            ('day1/THE_INSTRUCTIONS_IN_THE_SPECIFICATION_OF_XI_v5_20.md', '28af9d45b7a16cb7'),
            ('phase1.5/rcurve/THE_LEVEL_CURVES_OF_THE_REAL_PART_OF_XI_v1_0_14.md', '22edfd3c32b36e69'),
            ('phase1.5/deep-structure/THE_PAIR_TWO_THREE_AND_THE_SEVEN_QUADRATIC_FIELDS_v1_17.md', '333732d7fe542380'),
            ('phase1.5/proofs/THE_RESIDUE_OF_RH_v2_28.md', '7296cbfe2a5701b3'),
            ('phase1.5/proofs/THE_UNCONDITIONAL_SURROUND_v1_24.md', 'c7384bff2be8095c'),
            ('day1/Third_Identity_Element_v4_19.md', '8a735d58002b90f1'),
            ('day1/WEIL_POSITIVITY_IS_EQUIVALENT_TO_THE_RIEMANN_HYPOTHESIS_v3_25.md', '555a02e21dce0195'),
            ('day1/Which_Structure_Confines_v3_1_27.md', 'da2216ca1b11abbe'))   # ### (R479)(5)(e), the nineteen that take no key, as tools/b869_repin.py has them (scratch inside869.py, inside 2cffb4e9)
TWO = ()   # ### (R479)(5)(e): the entries a key writes are read in THE KEYS IN A GLOSSARY below, by their names after the key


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
    out = ['b869 -- (R479)(5)(e): THE GLOSSARIES AFTER THE KEYS, each name standing twice by the comparison with the article taken off, over the'
           ' twenty papers as they would stand inside (the one edition and the nineteen that stand); each key that writes in a Glossary read after the key,'
           ' read at PLACE-papers HEAD %s by tools/b869_glossary.py' % head, '']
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
    t = io.open(os.path.join(D, 'b869_keys.txt'), encoding='utf-8').read()
    eds = [e for e in K.parse(t)[0] if e['src'] not in K.STRUCK]   # ### b869: part 2 alone, no part 3 at this act ; mend of 19:26Z: the paper carried by (4)(e) (K.STRUCK) takes no edition and is read as it stands, among STANDING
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
    GLN = []   # ### b869 ((5)(e)): the names of the entries the keys write, read after the key
    keys = K.parse(t)[2]
    for e in eds:
        sL = git('show', 'HEAD:' + e['src']).decode('utf-8').split('\n')
        etx = git('show', 'HEAD:' + e['new']).decode('utf-8')
        sgl = glossary(sL)
        for k in [k for k in keys if k['paper'] == e['src']]:
            m = re.search(r'the place at :(\d+)', k['item'])   # ### b855 mend: the place stands in the key's item, not its ref
            ln = int(m.group(1)) if m else None
            placed += 1 if ln else 0
            unplaced.extend([] if ln else [k['id']])
            if sgl and ln and sgl[0] + 1 <= ln <= sgl[1]:
                inside += 1
                nm_all = [entry(x.strip())[0] for x in k['new'].split('\n') if entry(x.strip())]
                # ### b869 mend after its dry of 01:50Z: the new text carries the entry it anchors on (v1.31 :603, The field's functions), which stood
                # ### in the source's Glossary; an entry written is a name of the new text that the source's Glossary does not hold ((5)(e), one entry)
                src_names = set(norm(entry(sL[j - 1].strip())[0]) for j in range(sgl[0] + 1, sgl[1] + 1) if entry(sL[j - 1].strip()))
                nm = [x for x in nm_all if norm(x) not in src_names]
                carried_ = [x for x in nm_all if norm(x) in src_names]
                out.append('  CARRIED IN THE KEY`S NEW TEXT, STANDING IN THE SOURCE`S GLOSSARY BEFORE THE KEY (not written by it): %s' % ('; '.join(carried_) or 'none'))
                once = (etx.count(k['new']) == 1) if k['new'] else True
                found_once += 1 if once else 0
                el = (etx[:etx.find(k['new'])].count('\n') + 1) if (k['new'] and k['new'] in etx) else None
                # ### b869 mend after its dry of 02:44Z: a run inside an entry names the entry it stands in, read at the edition's line after the key ((5)(e))
                GLN.extend(nm)
                EL_ = etx.split('\n')
                host = entry(EL_[el - 1].strip()) if el else None
                out.append('  IN A GLOSSARY: %s %s at the source`s :%d, the edition`s :%s ; its new text found once in the edition %s ; the entries it writes, by name after the key: %s' % (
                    os.path.basename(e['new']), k['id'], ln, el if el else '-', once, '; '.join(nm) or ('a run inside the entry %s' % (host[0] if host else 'NOT READ AT THE EDITION`S LINE'))))
    ah = [k for k in keys if re.search(r'-G\d+$', k['id']) and k['paper'] in set(e['src'] for e in eds)]   # ### b869 ((R479)(2)(io)): group G of the edition written, 9, and its 1 version key
    case(placed == len(ah) == 9 and len(unplaced) == 1 and all(re.search(r'-V\d+$', x) for x in unplaced),
         'each key of group G placed by its item (%d of %d) ; unplaced %d, each a version key' % (placed, len(ah), len(unplaced)))
    case(found_once == inside, 'each key in a Glossary: its new text found once in its edition (%d of %d), so that the names are read after the key' % (found_once, inside))
    case(nogl == 0, 'a Glossary found in each of the twenty (not found %d)' % nogl)
    case(inside == 1 and [norm(x) for x in GLN] == [norm('The class family of a field; a member; a weight')],
         '(5)(e): one key writes in a Glossary (%d), CT-G9, one entry written, named The class family of a field; a member; a weight (read after the key: %s)' % (inside, '; '.join(GLN) or 'none'))
    held = ntw == 0 and all(C)
    out += ['', '### ### **(5)(e): PAPERS %d ; EDITIONS %d ; STANDING %d ; TWICE %d ; THE KEYS IN A GLOSSARY %d ; NO ENTRY RELAY COMPARED, NONE WRITTEN ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
        len(papers), len(eds), sum(1 for p in papers if p[0] == 'STANDS'), ntw, inside, sum(C), len(C), 'NONE STANDING TWICE, AS WANTED' if held else 'NOT AS WANTED')]
    txt = '\n'.join(out) + '\n'
    if W:
        with open(OUT, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(txt)
        print('WRITTEN data/b869_glossary.txt %d bytes' % len(txt.encode('utf-8')))
        print(out[-1])
    else:
        print(txt)
        print('DRY, NOTHING WRITTEN')


if __name__ == '__main__':
    main(sys.argv[1:])
