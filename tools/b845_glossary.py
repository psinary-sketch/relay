# -*- coding: utf-8 -*-
"""b845, (R455)(5)(e): THE GLOSSARIES AFTER THE KEYS OF GROUP K. One bank, data/b845_glossary.txt, written when the editions are written and
before a gate is read; carried from tools/b844_glossary.py by the standing carry (data/b845_carry_glossary.txt) and mended as (5)(e) says.

(5)(e): "THE NAME OF AN ENTRY IS COMPARED WITH A LEADING "The", "A" OR "An" TAKEN OFF AND WITHOUT REGARD TO CAPITALS, and the scratch's control
for it is a planted pair, "The control" beside "Control", which it must print as one name standing twice (b844's defect (g)). For each of the
twenty papers the scratch prints, after the keys, each name that stands twice in the Glossary by that comparison: none is wanted. For each of
the eleven keys that enter the entry Relay it says SAME where the entry's words equal the text of block [G], and DIFFERS otherwise, these being
no difference: the form of the paper's Glossary about the name; in a table, the opening letter in lower case and the full stop at the close
left out; and it prints the count of the word "relay" in the paper outside its Glossary, which is at least one in each. For IB-K1 it prints the
entry Control of Invariance Barriers whole, the shared text of (R454)'s block [G] with the paper's own sentence after it."

THE MENDS OF b844's TOOL: the twice-reading compares names by norm() (the article off, capitals ignored), where b844's compared the name as
written; the twice-reading runs over all twenty Glossaries, where b844's ran over the papers that took an entry; a Glossary line in the
monograph's form (the name in bold and a dash) is read as an entry; the text compared is [G7] Relay (data/b845_texts.txt), the keys those of
group K whose NEW enters a Relay entry; the six texts of (R454)'s block [G] are not compared again at this act (no key of this act enters one).
The editions are read at PLACE-papers HEAD, at the names part 2 gives. Nothing of a paper is printed but its Glossary's entries named here.
The foot: KEYS OF GROUP K n ; PAPERS n ; RELAY ENTRIES n ; SAME n ; DIFFERS n ; TWICE n ; RELAY WITH NO USE n ; CONTROLS n OF n.

Usage: python -X utf8 -I -u tools/b845_glossary.py [write]   (no argument: the dry run, nothing written)"""
import io, os, re, subprocess, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
T = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, T)
import b845_keys as K
D = os.path.join(os.path.dirname(T), 'data')
OUT = os.path.join(D, 'b845_glossary.txt')
N_K, N_RELAY, N_PAPERS = 17, 11, 20
RELAY_PAPERS = ('A_Place_to_Stand', 'BALANCE_AND_POSITIVITY', 'INVARIANCE_BARRIERS', 'PATHS_TO_THE_CRITICAL_LINE', 'SIMPLICITY_OF_RIEMANN_ZEROS',
                'THE_ALPOGE_ARCHIVE_BESIDE_WEILS_CRITERION', 'THE_CONTROL_AT_DISCRIMINANT_MINUS_23', 'THE_EXCLUSION_ARGUMENT_FOR_XI_STEP_BY_STEP',
                'THE_LEVEL_CURVES_OF_THE_REAL_PART_OF_XI', 'THE_RESIDUE_OF_RH', 'Which_Structure_Confines')   # ### (R455)(4)(c), the eleven
READ_G7 = ('G7 Relay', '(i) NOT APPLICABLE, a definition of the word, naming no statement ; (ii) NOT APPLICABLE ; (iii) SAME ; (iv) NOT APPLICABLE ; (v) NOT APPLICABLE')


def git(*a):
    return subprocess.run(['git', '-C', K.PP] + list(a), capture_output=True).stdout.decode('utf-8')


def g7():
    for l in io.open(os.path.join(D, 'b845_texts.txt'), encoding='utf-8').read().split('\n'):
        m = re.match(r'^\[G7\] Relay\. (.*)$', l)
        if m:
            return m.group(1).strip()
    return None


def entry(line):
    """(name, text, form) of a Glossary line, or None"""
    m = re.match(r'^\|\s*([^|]+?)\s*\|\s*(.*?)\s*\|\s*$', line)
    if m and not re.match(r'^[-: ]+$', m.group(1)) and m.group(1).lower() not in ('term', 'word', 'name', 'entry'):
        return m.group(1), m.group(2), 'table'
    m = re.match(r'^(- )?\*\*(.+?)\.\*\*\s*(.*)$', line)
    if m:
        return m.group(2), m.group(3), 'list' if m.group(1) else 'paragraph'
    m = re.match(r'^(- )?\*\*(.+?)\*\*\s+[—–]\s+(.*)$', line)   # ### b845: the monograph's form, the name in bold and a dash ((4)(c))
    if m:
        return m.group(2), m.group(3), 'dash'
    return None


def norm(name):
    """(5)(e): the name with a leading The, A or An taken off and without regard to capitals"""
    n = re.sub(r'\s+', ' ', name.strip())
    n = re.sub(r'^(the|a|an)\s+', '', n, flags=re.I)
    return n.lower()


def glossary(L):
    """the lines of the Glossary section: (first, last) 0-based, or None"""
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


def compare(text, want, form):
    t = text.strip()
    core = want[:-1] if want.endswith('.') else want
    if form == 'table' and t[:1].lower() == core[:1].lower():   # ### (5)(e): in a table, the opening letter in lower case is no difference
        t = core[:1] + t[1:]
    return 'SAME' if t in (core, core + '.') else 'DIFFERS'


def main(argv):
    W = argv == ['write']
    G7 = g7()
    out = ['b845 -- (R455)(5)(e): THE GLOSSARIES AFTER THE KEYS OF GROUP K, each name standing twice by the comparison with the article taken off,'
           ' and each entry Relay set beside [G7] (data/b845_texts.txt), read in each edition at PLACE-papers HEAD %s by tools/b845_glossary.py'
           % git('rev-parse', '--short=8', 'HEAD').strip(), '']
    C = []

    def case(ok, words):
        C.append(bool(ok))
        out.append('  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', words))
    out += ['## THE CONTROLS']
    case(G7 and G7.startswith("This laboratory's public repository") and G7.endswith('by path and line.'), '[G7] Relay read from the texts bank (%d characters)' % len(G7 or ''))
    pl = twice([(1, entry('**The control.** a')), (2, entry('**Control.** b'))])
    case(len(pl) == 1 and pl[0][0] == 'control' and len(pl[0][1]) == 2, 'PLANTED: "The control" beside "Control" read as one name standing twice (%r)' % (pl,))
    pl2 = twice([(1, entry('**Relay.** a')), (2, entry('**Kernel.** b')), (3, entry('| An instruction | c |')), (4, entry('**Instructions** — d'))])
    case(pl2 == [], 'PLANTED: Relay, Kernel, "An instruction" and "Instructions" read as four names, none twice (%r)' % (pl2,))
    case(entry('**Relay** — x') == ('Relay', 'x', 'dash') and entry('| Relay | x |') == ('Relay', 'x', 'table') and entry('- **Relay.** x') == ('Relay', 'x', 'list'),
         'PLANTED FORMS: the dash, the table and the list read as entries named Relay')
    case(compare("this laboratory's x", "This laboratory's x.", 'table') == 'SAME' and compare("This laboratory's x", "This laboratory's x.", 'paragraph') == 'SAME'
         and compare("This laboratory's y.", "This laboratory's x.", 'list') == 'DIFFERS', 'PLANTED COMPARE: lower case and no full stop in a table SAME, another word DIFFERS')
    out += ['', '## THE SEAT`S READ OF [G7], ONCE, FOR THE FIVE PARTS OF (5)(d)', '  %s: %s' % READ_G7]
    t = io.open(os.path.join(D, 'b845_keys.txt'), encoding='utf-8').read()
    eds, _h, keys, _l = K.parse(t)
    new_of = {e['src']: e['new'] for e in eds}
    kk = [k for k in keys if re.search(r'-K\d+$', k['id'])]
    cache = {}

    def lines(ed):
        if ed not in cache:
            cache[ed] = git('show', 'HEAD:' + ed).split('\n')
        return cache[ed]
    out += ['', '## THE KEYS OF GROUP K, %d: each by its paper and item; for each that enters the entry Relay, the entry read in the edition' % len(kk)]
    n = dict(R=0, S=0, D=0, TW=0, NU=0)
    relay_eds = []
    for k in kk:
        ed = new_of[k['paper']]
        L = lines(ed)
        enters = any((entry(l.strip()) or ('',))[0] == 'Relay' for l in (k['new'] or '').split('\n') if l.strip() and l.strip() not in k['anchor'])
        out += ['  %s | %s | %s' % (k['id'], os.path.basename(ed), k['item'][:300])]
        if not enters:
            out += ['    ENTERS NO ENTRY RELAY: a mend of b844, read by the names below']
            continue
        n['R'] += 1
        relay_eds.append(ed)
        hits = [(ln, e) for ln, e in entries(L, glossary(L)) if norm(e[0]) == 'relay']
        if len(hits) != 1:
            v, where = 'DIFFERS', 'the entry found %d times in the Glossary' % len(hits)
        else:
            ln, (_nm, txt, form) = hits[0]
            v, where = compare(txt, G7, form), ':%d, a %s entry' % (ln, form)
        n['S' if v == 'SAME' else 'D'] += 1
        gl = glossary(L)
        body = '\n'.join(L[:gl[0]] + L[gl[1]:]) if gl else '\n'.join(L)
        c = len(re.findall(r'\brelay\b', body, re.I))
        if c == 0:
            n['NU'] += 1
        out += ['    Relay: %s -- %s ; "relay" outside the Glossary %d%s' % (v, where, c, '' if c else ' -- NO USE, AN ITEM')]
        if v == 'DIFFERS' and len(hits) == 1:
            out += ['      THE EDITION: %s' % hits[0][1][1], '      [G7]:        %s' % G7]
    out += ['', '## THE TWENTY GLOSSARIES: each name standing twice by the comparison of (5)(e) (none wanted)']
    for e in eds:
        ed = e['new']
        L = lines(ed)
        gl = glossary(L)
        ents = entries(L, gl)
        tw = twice(ents)
        n['TW'] += len(tw)
        out += ['  %s: Glossary %s ; entries %d ; TWICE %s' % (os.path.basename(ed), (':%d to :%d' % (gl[0] + 1, gl[1])) if gl else 'NOT FOUND', len(ents),
                                                           '; '.join('%s (%s)' % (a, ' / '.join(b)) for a, b in tw) or 'none')]
        if os.path.basename(ed).startswith('INVARIANCE_BARRIERS'):
            ctl = [(ln, x) for ln, x in ents if norm(x[0]) == 'control']
            for ln, x in ctl:
                out += ['    IB-K1, THE ENTRY Control OF INVARIANCE BARRIERS WHOLE, :%d: %s' % (ln, L[ln - 1].strip())]
            if not ctl:
                out += ['    IB-K1: NO ENTRY Control FOUND']
    case(len(kk) == N_K, 'the keys of group K: %d, part 2 names %d' % (len(kk), N_K))
    case(n['R'] == N_RELAY and sorted(re.sub(r'_v[\d_]+\.md$', '', os.path.basename(x)) for x in relay_eds) == sorted(RELAY_PAPERS),
         'the keys that enter Relay: %d, in the eleven papers (4)(c) names' % n['R'])
    case(len(eds) == N_PAPERS and all(glossary(lines(e['new'])) for e in eds), 'a Glossary found in each of the %d editions' % len(eds))
    held = n['TW'] == 0 and n['S'] == N_RELAY and n['D'] == 0 and n['NU'] == 0 and all(C)
    out += ['', '### ### **(5)(e): KEYS OF GROUP K %d ; PAPERS %d ; RELAY ENTRIES %d ; SAME %d ; DIFFERS %d ; TWICE %d ; RELAY WITH NO USE %d ; CONTROLS %d OF %d AS WANTED ; (N5) %s.**' % (
        len(kk), len(eds), n['R'], n['S'], n['D'], n['TW'], n['NU'], sum(C), len(C), 'HOLDS' if held else 'DOES NOT HOLD')]
    txt = '\n'.join(out) + '\n'
    if W:
        with open(OUT, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(txt)
        print('WRITTEN data/b845_glossary.txt %d bytes' % len(txt.encode('utf-8')))
        print(out[-1])
    else:
        print(txt)
        print('DRY, NOTHING WRITTEN')


if __name__ == '__main__':
    main(sys.argv[1:])
