# -*- coding: utf-8 -*-
"""b847, (R457)(5)(e): THE GLOSSARIES AFTER THE KEYS. One bank, data/b847_glossary.txt, written when the editions are written and before a
gate is read; carried from tools/b846_glossary.py by scratch mkgloss847.py and set from (R457)(5)(e)'s own words:

(5)(e): "No entry Relay is compared at this act, none being written. For each of the twenty papers as they would stand inside the scratch
prints each name that stands twice in the Glossary, by the comparison with a leading article taken off and without regard to capitals, its
planted pair printed as one name standing twice: none is wanted. For the one entry a key writes in, Account of the Alpöge paper, it prints
the entry whole, and the seat reads it beside the body's own use of the word."

WHAT IS SET FROM b846's TOOL: the twenty are the nine editions of part 2 (data/b847_keys.txt) at the papers' HEAD and the eleven papers that
take no key, each read at the HEAD at its digest inside ((5)(a), the eleven of tools/b847_repin.py's STANDING); the one entry a key writes is
printed whole, found once. The reading of a Glossary line, norm() and twice() are b846's unchanged. Nothing of a paper is printed but its
Glossary's lines named here.
The foot: PAPERS n ; EDITIONS n ; STANDING n ; TWICE n ; THE ENTRY FOUND n OF 1 ; CONTROLS n OF n ; (N5).

Usage: python -X utf8 -I -u tools/b847_glossary.py [write]   (no argument: the dry run, nothing written)"""
import hashlib, io, os, re, subprocess, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
T = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, T)
import b847_keys as K
D = os.path.join(os.path.dirname(T), 'data')
OUT = os.path.join(D, 'b847_glossary.txt')
N_EDS, N_STAND, N_PAPERS = 9, 11, 20
STANDING = (('phase1.5/spectral/BALANCE_AND_POSITIVITY_v1_0_18.md', '91f580f708ff8585'),
            ('phase1.5/deep-structure/THE_PAIR_TWO_THREE_AND_THE_SEVEN_QUADRATIC_FIELDS_v1_15.md', '56891b2e147e17e7'),
            ('day1/Third_Identity_Element_v4_13.md', 'a7cfd6db18410f87'),
            ('day1/WEIL_POSITIVITY_IS_EQUIVALENT_TO_THE_RIEMANN_HYPOTHESIS_v3_19.md', '1addbd1a87b23fe6'),
            ('day1/Which_Structure_Confines_v3_1_23.md', 'a36c2c1f47139bcc'),
            ('day1/Exhaustive_Enumeration_v3_13.md', '276891e1b213e81c'),
            ('phase1.5/simplicity/SIMPLICITY_OF_RIEMANN_ZEROS_v2_0_18.md', '498f82f4faaee39d'),
            ('day1/Spectral_Inertness_v3_12.md', '735839758e5f785a'),
            ('phase1.5/proofs/THE_EXCLUSION_ARGUMENT_FOR_XI_STEP_BY_STEP_v1_14.md', '21ad8198f79c2828'),
            ('day1/THE_INSTRUCTIONS_IN_THE_SPECIFICATION_OF_XI_v5_16.md', 'a170eafb01f13270'),
            ('phase1.5/rcurve/THE_LEVEL_CURVES_OF_THE_REAL_PART_OF_XI_v1_0_14.md', '22edfd3c32b36e69'))   # ### (R457)(2), the eleven that take no key, as tools/b847_repin.py has them
TWO = (('THE_ALPOGE_ARCHIVE_BESIDE_WEILS_CRITERION', 'account'),)   # ### (R457)(5)(e), the one entry a key writes in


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
    out = ['b847 -- (R457)(5)(e): THE GLOSSARIES AFTER THE KEYS, each name standing twice by the comparison with the article taken off, over the'
           ' twenty papers as they would stand inside (the nine editions and the eleven that stand), and the one entry a key writes in printed'
           ' whole, read at PLACE-papers HEAD %s by tools/b847_glossary.py' % head, '']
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
    t = io.open(os.path.join(D, 'b847_keys.txt'), encoding='utf-8').read()
    eds = K.parse(t)[0]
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
    out += ['', '## THE ONE ENTRY A KEY WRITES IN, PRINTED WHOLE, for the seat`s read beside the body`s own use of the word']
    for stem, nm in TWO:
        hits = found.get(nm, [])
        out += ['  %s, the entry %s: found %d time(s)' % (stem, nm, len(hits))]
        out += ['    :%d %s' % h for h in hits]
    two = sum(1 for _s, nm in TWO if len(found.get(nm, [])) == 1)
    case(nogl == 0, 'a Glossary found in each of the twenty (not found %d)' % nogl)
    held = ntw == 0 and two == 1 and all(C)
    out += ['', '### ### **(5)(e): PAPERS %d ; EDITIONS %d ; STANDING %d ; TWICE %d ; THE ENTRY FOUND %d OF 1 ; CONTROLS %d OF %d AS WANTED ; (N5) %s.**' % (
        len(papers), len(eds), sum(1 for p in papers if p[0] == 'STANDS'), ntw, two, sum(C), len(C), 'HOLDS' if held else 'DOES NOT HOLD')]
    txt = '\n'.join(out) + '\n'
    if W:
        with open(OUT, 'x', encoding='utf-8', newline='\n') as fh:
            fh.write(txt)
        print('WRITTEN data/b847_glossary.txt %d bytes' % len(txt.encode('utf-8')))
        print(out[-1])
    else:
        print(txt)
        print('DRY, NOTHING WRITTEN')


if __name__ == '__main__':
    main(sys.argv[1:])
