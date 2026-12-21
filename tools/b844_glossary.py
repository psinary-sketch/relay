# -*- coding: utf-8 -*-
"""b844, (R454)(5)(e): EACH GLOSSARY ENTRY A KEY OF GROUP G WROTE SET BESIDE ITS TEXT. One bank, data/b844_glossary.txt, written when
the editions are written and before a gate is read (data/b844_misses.txt (3): a tool of this act, committed before its run).

For each of the 43 keys of group G (data/b844_keys.txt) it names each entry the key enters (the six names of block [G] among the entry
openings of the key's NEW, the anchor carried at its start or its end set apart), reads that entry as it stands in the edition's
Glossary (PLACE-papers at HEAD, the edition part 2 names), and says SAME where the entry's words equal block [G]'s text for that name
(data/b844_texts.txt :13 to :18), DIFFERS otherwise. No difference, by (5)(e): the form of the paper's Glossary about the name; in a
table, the opening letter in lower case and the full stop at the close left out; in The Exclusion Argument, the index of the letter C
on the line; and a sentence after the block's text, printed whole. For each of the nineteen papers it prints each name standing twice in
its Glossary, and each of the six names whose entry the paper took with the count of that word's uses outside its Glossary and outside
the titles of other papers (an italic span is a title's form here and is set apart). The seat's read of the six texts for the five parts
of (5)(d) is printed. The foot: ENTRIES n ; SAME n ; DIFFERS n ; TWICE n ; NO USE n.

Usage: python -X utf8 -I -u tools/b844_glossary.py [write]   (no argument: the dry run, nothing written)"""
import io, os, re, subprocess, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
T = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, T)
import b844_keys as K
D = os.path.join(os.path.dirname(T), 'data')
OUT = os.path.join(D, 'b844_glossary.txt')
SIX = ('Kernel', 'Grade', 'classK', 'Located statement', 'Control', 'Instruction')
WORD = {'Kernel': r'\bkernels?\b', 'Grade': r'\bgrades?\b', 'classK': r'classK', 'Located statement': r'\blocated statements?\b',
        'Control': r'\bcontrols?\b', 'Instruction': r'\binstructions?\b'}
EXCL = 'THE_EXCLUSION_ARGUMENT_FOR_XI'
SUB = str.maketrans('₁₂₃₄₅₆₇', '1234567')
READ_G = [   # ### the seat's read of the six texts, block [G], once, for the five parts of (5)(d)
    ('G1 Kernel', '(i) NOT APPLICABLE, a definition of the word, naming no statement ; (ii) NOT APPLICABLE ; (iii) SAME ; (iv) NOT APPLICABLE ; (v) NOT APPLICABLE'),
    ('G2 Grade', '(i) NOT APPLICABLE, the vocabulary of the Grade column, each word defined as the Correspondences use it ; (ii) NOT APPLICABLE ; (iii) SAME ; (iv) NOT APPLICABLE ; (v) NOT APPLICABLE'),
    ('G3 classK', '(i) SAME, B321.classK as the kernel defines it (even, twice continuously differentiable, of compact support, an autocorrelation h ∗ h̃ of such an h; Halves.lean :44 unpacks it so) ; (ii) NOT APPLICABLE ; (iii) SAME ; (iv) NOT APPLICABLE ; (v) NOT APPLICABLE'),
    ('G4 Located statement', '(i) SAME, the criterion compiled as equivalent to the Hypothesis in both directions (the criterion paper :31, "Every equivalence above, in both directions"); it says what the statement is and nothing of where the Hypothesis stands ; (ii) NOT APPLICABLE ; (iii) SAME ; (iv) NOT APPLICABLE ; (v) NOT APPLICABLE'),
    ('G5 Control', '(i) SAME, the zero off the line compiled (zq_offline_zero) and the coefficients not multiplicative (zq_coeff_not_multiplicative); the functional equation of the same kind as the family`s statement holds it (familyStatement_holds) ; (ii) NOT APPLICABLE ; (iii) SAME ; (iv) NOT APPLICABLE ; (v) NOT APPLICABLE, the title in italics is no label'),
    ('G6 Instruction', '(i) NOT APPLICABLE, names nothing compiled ; (ii) NOT APPLICABLE ; (iii) SAME, the seven determine ξ together and no one is said to place a zero ; (iv) SAME, the seven of (R449)(4)(c) with the letters The Instructions gives them (its :11), and the sentence on the mechanism class says how instruction and class stand ; (v) NOT APPLICABLE'),
]


def git(*a):
    return subprocess.run(['git', '-C', K.PP] + list(a), capture_output=True).stdout.decode('utf-8')


def block():
    t = io.open(os.path.join(D, 'b844_texts.txt'), encoding='utf-8').read().split('\n')
    G = {}
    for l in t:
        m = re.match(r'^\[G(\d)\] (.+?)\. (.*)$', l)
        if m and m.group(2) in SIX:
            G[m.group(2)] = m.group(3)
    return G


def entry(line):
    """(name, text, form) of a Glossary line, or None"""
    m = re.match(r'^\|\s*([^|]+?)\s*\|\s*(.*?)\s*\|\s*$', line)
    if m and not re.match(r'^[-: ]+$', m.group(1)) and m.group(1).lower() not in ('term', 'word', 'name', 'entry'):
        return m.group(1), m.group(2), 'table'
    m = re.match(r'^(- )?\*\*(.+?)\.\*\*\s*(.*)$', line)
    if m:
        return m.group(2), m.group(3), 'list' if m.group(1) else 'paragraph'
    return None


def six(name):
    for s in SIX:
        if name.strip().lower() == s.lower():
            return s
    return None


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


def compare(text, want, form, excl):
    w = want.translate(SUB) if excl else want
    t = text.translate(SUB) if excl else text
    core = w[:-1] if w.endswith('.') else w
    if form == 'table' and t[:1].lower() == core[:1].lower():   # ### (5)(e): the opening letter in lower case is no difference, not a rule; a name (Weil) keeps its capital
        t = core[:1] + t[1:]
    if not t.startswith(core):
        return 'DIFFERS', None
    r = t[len(core):]
    if r in ('', '.'):
        return 'SAME', None
    if re.match(r'^[.;] \S', r):
        return 'SAME', r[2:]
    return 'DIFFERS', None


def main(argv):
    W = argv == ['write']
    G = block()
    out = ['b844 -- (R454)(5)(e): EACH GLOSSARY ENTRY A KEY OF GROUP G WROTE SET BESIDE ITS TEXT (block [G], data/b844_texts.txt :13 to :18),'
           ' read in each edition at PLACE-papers HEAD %s by tools/b844_glossary.py' % git('rev-parse', '--short=8', 'HEAD').strip(), '',
           '## THE SEAT`S READ OF THE SIX TEXTS, ONCE, FOR THE FIVE PARTS OF (5)(d)']
    out += ['  %s: %s' % x for x in READ_G]
    ok_block = len(G) == 6
    out += ['  BLOCK [G] READ: %d of 6 names %s' % (len(G), 'AS WANTED' if ok_block else 'NOT AS WANTED')]
    t = io.open(os.path.join(D, 'b844_keys.txt'), encoding='utf-8').read()
    eds, _h, keys, _l = K.parse(t)
    new_of = {e['src']: e['new'] for e in eds}
    gk = [k for k in keys if re.search(r'-G\d+$', k['id'])]
    out += ['', '## THE KEYS OF GROUP G, %d, EACH ENTRY IT ENTERS READ IN THE EDITION' % len(gk)]
    n = dict(E=0, S=0, D=0, TW=0, NU=0)
    took = {}
    cache = {}
    for k in gk:
        ed = new_of[k['paper']]
        if ed not in cache:
            cache[ed] = git('show', 'HEAD:' + ed).split('\n')
        L = cache[ed]
        new, an = k['new'] or '', k['anchor']
        names = []
        for l in new.split('\n'):   # ### a line of NEW held whole in the anchor is the anchor carried, not an entry entered (the dry run's defect: a strip of the anchor at NEW's start read a replaced entry as none)
            if not l.strip() or l.strip() in an:
                continue
            e = entry(l.strip())
            if not e:   # ### a key that replaces part of an entry's line: its NEW ends before the line does; the name read from the entry's opening
                m = re.match(r'^(?:\|\s*([^|]+?)\s*\||(?:- )?\*\*(.+?)\.\*\*)', l.strip())
                e = ((m.group(1) or m.group(2)), '', '') if m else None
            if e and six(e[0]) and six(e[0]) not in names:
                names.append(six(e[0]))
        itemn = [s for s in SIX if re.search(r'\b%s\b' % re.escape(s), k['item'])]
        out += ['  %s | %s | %s' % (k['id'], os.path.basename(ed), k['item']),
                '    ENTERS: %s ; THE ITEM NAMES: %s ; %s' % (', '.join(names) or 'NONE', ', '.join(itemn) or 'NONE',
                                                           'AGREE' if sorted(names) == sorted(itemn) else 'DO NOT AGREE')]
        gl = glossary(L)
        for nm in names:
            n['E'] += 1
            took.setdefault(ed, [])
            if nm not in took[ed]:
                took[ed].append(nm)
            hits = [(i + 1, entry(L[i].strip())) for i in range(*gl) if entry(L[i].strip()) and six(entry(L[i].strip())[0]) == nm] if gl else []
            if len(hits) != 1:
                v, after, where = 'DIFFERS', None, 'the entry found %d times in the Glossary' % len(hits)
            else:
                ln, (_nm, txt, form) = hits[0]
                v, after = compare(txt, G[nm], form, EXCL in ed)
                where = ':%d, a %s entry' % (ln, form)
            n['S' if v == 'SAME' else 'D'] += 1
            out += ['    %s: %s -- %s' % (nm, v, where)]
            if after:
                out += ['      A SENTENCE AFTER THE BLOCK`S TEXT, WHOLE: %s' % after]
            if v == 'DIFFERS' and len(hits) == 1:
                out += ['      THE EDITION: %s' % hits[0][1][1], '      THE BLOCK:   %s' % G[nm]]
    out += ['', '## THE NINETEEN PAPERS: EACH NAME STANDING TWICE IN THE GLOSSARY, AND THE USES OF EACH WORD TAKEN, OUTSIDE THE GLOSSARY AND THE TITLES']
    for ed in sorted(took):
        L = cache[ed]
        gl = glossary(L)
        cnt = {}
        for i in range(*gl):
            e = entry(L[i].strip())
            if e:
                cnt[e[0].strip().lower()] = cnt.get(e[0].strip().lower(), 0) + 1
        twice = sorted(x for x, c in cnt.items() if c > 1)
        n['TW'] += len(twice)
        body = '\n'.join(L[:gl[0]] + L[gl[1]:])
        body = re.sub(r'(?<![*\w])\*(?!\*)[^*\n]+?(?<!\*)\*(?![*\w])', ' ', body)
        uses = []
        for nm in took[ed]:
            c = len(re.findall(WORD[nm], body, re.I if nm != 'classK' else 0))
            uses.append('%s %d' % (nm, c))
            if c == 0:
                n['NU'] += 1
        out += ['  %s: Glossary :%d to :%d ; TWICE %s ; TAKEN AND USES: %s' % (os.path.basename(ed), gl[0] + 1, gl[1], ', '.join(twice) or 'none', ' ; '.join(uses))]
    ok = ok_block and len(gk) == 43 and len(took) == 19
    out += ['', '### ### **(5)(e): KEYS OF GROUP G %d ; PAPERS %d ; ENTRIES %d ; SAME %d ; DIFFERS %d ; TWICE %d ; NO USE %d ; (N5) %s.**' % (
        len(gk), len(took), n['E'], n['S'], n['D'], n['TW'], n['NU'],
        'HOLDS' if ok and n['D'] == 0 and n['TW'] == 0 and n['NU'] <= 3 else 'DOES NOT HOLD')]
    txt = '\n'.join(out) + '\n'
    if W:
        with open(OUT, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(txt)
        print('WRITTEN data/b844_glossary.txt %d bytes' % len(txt.encode('utf-8')))
    else:
        print(txt)
        print('DRY, NOTHING WRITTEN')


if __name__ == '__main__':
    main(sys.argv[1:])
