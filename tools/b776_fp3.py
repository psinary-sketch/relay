# -*- coding: utf-8 -*-
"""tools/b776_fp3.py -- b776, (R386)(6)(b) AND PART 4 :76: FP-3`S CHAPTER POINTERS READ AT THEIR CHAPTERS IN A PLACE TO STAND v6.1,
BEFORE THE PARAGRAPH IS BANKED WITH THE GATE. Written by the Write tool and committed before any run of it.

  python -X utf8 -I -u tools/b776_fp3.py controls      the controls, each naming what it plants
  python -X utf8 -I -u tools/b776_fp3.py dry           the bank printed, nothing written
  python -X utf8 -I -u tools/b776_fp3.py write         data/b776_fp3_read.txt and .json written (mode x)

Part 4 :76 orders: "For FP-3, each chapter pointer is read at its chapter in the edition written under (4) before the paragraph is banked;
a pointer the chapter does not bear out is struck from the paragraph, and the closing prints each one struck. No pointer is moved to another
chapter by the seat." The reads are the seat`s, made through masked readers of the edition at the papers` HEAD (their times in the events bank);
this tool carries each place`s class with the lines it rests on, and checks every quoted line at its number, inside its place, in the edition
whose digest is the editions bank`s. THE SEAT`S STANDARD: a chapter bears its pointer out when one of its own lines, quoted here at its
number, says of what the chapter holds what the paragraph`s sentence says of the place; a chapter whose lines say none of it is struck. No
pointer is moved, and no word of the paragraph changes but the struck pointers. Each class is the seat`s reading, open to the author`s strike.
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
import b776_worklist as K   # noqa: E402
import b776_gate as GT      # noqa: E402

NL = '\n'
BANK, JBANK = 'data/b776_fp3_read.txt', 'data/b776_fp3_read.json'
PART4, FP3_LINE, ORDER_LINE = 'data/b776_sources_frame.txt', 75, 76
TITLE = 'A Place to Stand'

# ### each pointer: its words in FP-3 (found once), what the sentence says of its places, and each place`s class with its lines.
# ### a place: (place, 'BORNE' or 'STRUCK', [(line, quote), ...], the seat`s words on what the chapter holds)
POINTERS = [
    (1, '(Chapters 8, 10 and 15, and §28.5)', 'the specification set out as instructions, the list shown complete at the places of the rationals', [
        ('8', 'BORNE', [(537, 'the catalogue of mechanism classes is complete'), (541, 'the completeness theorem derives from Ostrowski')],
         'the condition of exhaustiveness, the catalogue complete by Ostrowski`s classification of the places of the rationals'),
        ('10', 'BORNE', [(613, 'is exhaustive. (From Exhaustiveness, certified by a completeness theorem)'),
                         (617, 'as the completeness theorem that certifies Step 3')],
         'the syllogism`s third step, the catalogue exhaustive, certified by Ostrowski`s theorem'),
        ('15', 'BORNE', [(939, 'The catalogue is exhaustive.'), (941, 'An eighth mechanism class would require an eighth place of ℚ.')],
         'the seven classes, exhaustive by Ostrowski`s classification (§15.4)'),
        ('28.5', 'BORNE', [(1735, 'a classification theorem certifying exhaustiveness'), (1737, 'No place exists beyond {∞} ∪ {primes}.')],
         'the four completeness claims of the formation count, each with its classification theorem'),
    ]),
    (2, '(Chapters 1 to 6 and 13 to 16)', 'each instruction, by its own condition, singling out σ = 1/2, compiled class by class', [
        ('1', 'BORNE', [(143, 'solves to σ = 1/2')], 'the balance of a prime power with its reflection, which solves to σ = 1/2'),
        ('2', 'BORNE', [(195, 'is identified by five **convergent** routes'), (207, 'from its own premises')],
         'the convergent derivations of σ = 1/2 (§2.3), each from its own premises'),
        ('3', 'STRUCK', [(227, '(`stormer_bound`)'), (233, 'The number seven is not chosen.')],
         'Størmer`s theorem on consecutive {2,3}-smooth integers, compiled, and the count seven it forces; no line of it names σ = 1/2'),
        ('4', 'BORNE', [(296, 'The critical line is where ξ is real-valued — a consequence of the functional equation composed with conjugate symmetry.')],
         'the analytical structure at the line (§4.5), the reflection with conjugation setting ξ real there'),
        ('5', 'BORNE', [(346, 'each class independently identifies the critical line or is spectrally silent')],
         'the structural redundancy of the seven classes (§5.4), each identifying the line or silent'),
        ('6', 'BORNE', [(397, 'Their convergence at σ = 1/2 is the structural fact.')], 'the threads of Part I converging at σ = 1/2'),
        ('13', 'STRUCK', [(771, 'spectrally inert'), (777, 'structurally essential and spectrally silent')],
         'Conservation of Spectra, the product formula carrying nothing in s; no line of it names σ = 1/2'),
        ('14', 'STRUCK', [(811, 'the most essential components say the least about behavior'), (819, 'This explains why n₄ = 0 in the formation count')],
         'the Silence of Foundations, the interfaces silent on the zeros and n₄ = 0; no line of it names σ = 1/2'),
        ('15', 'BORNE', [(874, 'compiled as a condition on a real σ'), (889, 'if and only if σ = 1/2. The balance condition identifies the critical line.')],
         'the search class by class (§15.3), each class`s condition and its compiled exclusion'),
        ('16', 'BORNE', [(1003, 'each instruction of the specification does so by its own condition, and each such statement is compiled')],
         'the paths, each instruction singling out σ = 1/2 by its own condition, compiled'),
    ]),
    (3, '(Chapters 9, 10 and 18)', 'no instruction places the zeros by itself, so that a zero off the line would need a coordination among them that none accounts for', [
        ('9', 'BORNE', [(582, 'each constraining the system through its own reasoning, without deriving from or referencing the others'),
                        (597, 'a system can satisfy one constraint without the other')],
         'the independence of the constraints (§9.3), and the reflection without the Euler product leaving zeros off the line; the step to a '
         'coordination none accounts for is stated at Chapter 10 :637'),
        ('10', 'BORNE', [(627, 'independent reasons cannot conspire'), (637, 'Independent structures cannot conspire.')],
         'the Mechanism Theorem, independent constraints that cannot conspire'),
        ('18', 'BORNE', [(1101, 'none producing the codimension-2 coincidence Re = Im = 0 at σ ≠ 1/2'),
                         (1117, 'that ξ has no codimension-2 coincidence off the line is the located statement')],
         'the codimension closure, no class producing the off-line coincidence'),
    ]),
    (4, '(Chapters 16 and 21 to 24)', 'its paths each identify the line and stop where the record gives the reason; none is claimed to close', [
        ('16', 'BORNE', [(1003, 'A path is a line of classical mathematics that singles out σ = 1/2 from its own premises'),
                         (1003, 'a path identifies the line')],
         'the five paths, each identifying the line, the step to the zeros the located statement'),
        ('21', 'BORNE', [(1338, 'a statement that rests on the level-curve form of the Hypothesis')],
         'the route from simplicity toward the line, and what it rests on'),
        ('22', 'BORNE', [(1401, 'By §22.4 the chain stops here.')], 'the route from simplicity and the level-curve form, where its chain stops'),
        ('23', 'BORNE', [(1443, 'this route does not reach it'), (1455, 'a fifth identification of σ = 1/2')],
         'the fifth path, the R-curves, and the zero it does not reach'),
        ('24', 'STRUCK', [(1467, 'whether all zeros of ξ are simple'), (1500, 'Not a route'), (1507, 'none, alone or together, proves it')],
         'three traditions bearing on whether all zeros are simple, each with what it reaches and none proving it; none of them identifies '
         'the line, and its table calls the control`s row no route'),
    ]),
    (5, 'in Chapter 19 and §27.3', 'the fourth step, the located statement, reported', [
        ('19', 'BORNE', [(1162, 'if and only if the located statement holds')], 'the assembly, the Hypothesis equivalent to the located statement'),
        ('27.3', 'BORNE', [(1683, 'Weil positivity on classK (`h2_sign`)')], 'the located statement, what it is and where the account meets it'),
    ]),
    (6, 'in Chapter 17', 'the fifth step, the control, reported', [
        ('17', 'BORNE', [(1083, 'a zero off the line is compiled'), (1085, 'This is the removal test')],
         'the controlled experiment, the Epstein function at discriminant −23 with a compiled zero off the line'),
    ]),
]
# ### FP-3 after the read: each struck pointer`s words with the struck chapters taken out, no chapter added or moved
STRUCK_SPANS = {2: '(Chapters 1, 2, 4 to 6, 15 and 16)', 4: '(Chapters 16 and 21 to 23)'}
# ### a struck place: the sentence`s own needle, its yield in the place printed and required 0
STRUCK_NEEDLE = {2: re.compile(r'1/2|one half', re.I), 4: re.compile(r'identif', re.I)}
READINGS = [
    'THE STANDARD is the seat`s: a chapter bears its pointer out when one of its own lines, quoted at its number, says of what the chapter '
    'holds what the paragraph`s sentence says of the place; a chapter whose lines say none of it is struck. A range of chapters is read '
    'chapter by chapter, each a pointer.',
    'POINTER 2: the book`s own words for the class-by-class reading are "each class independently identifies the critical line or is '
    'spectrally silent" (:346) and "identifies σ = 1/2 or is spectrally inert" (:947); Chapters 13 and 14 hold the silent side and are '
    'struck from the sentence that says each instruction singles out σ = 1/2. The paragraph`s words are not changed: part 4 :76 strikes '
    'pointers alone.',
    'POINTER 3: Chapter 16 states the sentence nearly word for word (:1003, "No instruction places the zeros by itself", and "a coordination '
    'among separate instructions that none of them accounts for"); it is not among the pointer`s chapters, and no pointer is moved.',
    'POINTER 4: Chapter 24 is struck on its subject, three traditions on simplicity and none a path that identifies the line; its lines bear '
    'out the sentence`s other two clauses (each says what it reaches, :1495-:1500; none proves it, :1507).',
]


def rel(p):
    return os.path.join(RELAY, *p.split('/'))


def sha(b):
    return hashlib.sha256(b).hexdigest()


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def die(msg):
    print('### ### **REFUSED: %s -- NOTHING WRITTEN.**' % msg)
    sys.exit(1)


def git(*a):
    r = subprocess.run(['git', '-C', K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def places_of(span):
    secs = re.findall(r'§(\d+\.\d+)', span)
    s2 = re.sub(r'§\d+\.\d+', ' ', span)
    out = []
    for m in re.finditer(r'(\d+)(?:\s+to\s+(\d+))?', s2):
        a, b = int(m.group(1)), int(m.group(2) or m.group(1))
        out += [str(x) for x in range(a, b + 1)]
    return out + secs


def span_of(L, place):
    if '.' in place:
        h = [i for i, l in enumerate(L) if re.match(r'^##\s+%s\s' % re.escape(place), l)]
        stop = r'^#{1,2}\s'
    else:
        h = [i for i, l in enumerate(L) if re.match(r'^#\s+Chapter\s+%s:' % re.escape(place), l)]
        stop = r'^#\s'
    if len(h) != 1:
        return None
    s = h[0]
    e = next((j for j in range(s + 1, len(L)) if re.match(stop, L[j])), len(L))
    return s + 1, e      # ### 1-based first line (the heading) and last line, inclusive


def quote_ok(L, sp, line, q):
    return sp is not None and sp[0] <= line <= sp[1] and q in L[line - 1]


def edition():
    eds = json.load(io.open(rel('data/b776_editions.json'), encoding='utf-8'))['papers']
    e = eds[GT.IDX['APTS']]
    rc, blob = git('show', 'HEAD:%s' % e['edition'])
    if rc != 0:
        die('%s NOT AT THE PAPERS` HEAD' % e['edition'])
    work = open(os.path.join(K.PP, *e['edition'].split('/')), 'rb').read()
    # ### amendment 2 to (R386), the author's word on question 5: the book composed again with A2.1 and A2.2; its digest from its own bank
    am2 = GT.book_amend2(e['edition'])
    if am2:
        e = dict(e, comp_sha=am2['comp_sha'], amend2=am2)
    return e, blob, work


def banks():
    """the first read's banks, or, once amendment 2's bank stands, the read made again on the composition: data/b776_fp3_read_2.txt, .json"""
    s = GT.sfx('APTS')
    return BANK.replace('.txt', s + '.txt'), JBANK.replace('.json', s + '.json')


def fp3():
    P4 = io.open(rel(PART4), encoding='utf-8').read().split(NL)
    m = GT.FP_RX.match(P4[FP3_LINE - 1])
    order = P4[ORDER_LINE - 1].strip()
    return m, order


def after(para, spans=STRUCK_SPANS):
    out = para
    for n, s in spans.items():
        old = [p for p in POINTERS if p[0] == n][0][1]
        out = out.replace(old, s)
    return out


def struck_ok(para, spans=STRUCK_SPANS):
    """each struck span: its places the original`s minus the struck, in the original`s order; every other word of the paragraph equal."""
    for n, s in spans.items():
        p = [x for x in POINTERS if x[0] == n][0]
        want = [pl for pl in places_of(p[1]) if pl not in [x[0] for x in p[3] if x[1] == 'STRUCK']]
        if places_of(s) != want:
            return False
    a = after(para, spans)
    return a.count('(') == para.count('(') and a.count(')') == para.count(')') and all(a.count(s) == 1 for s in spans.values())


def build():
    e, blob, work = edition()
    if work != blob or sha(blob) != e['comp_sha']:
        die('%s: THE WORKING FILE, THE BLOB AT HEAD AND THE EDITIONS BANK DO NOT AGREE' % e['edition'])
    L = blob.decode('utf-8').split(NL)
    m, order = fp3()
    if not m or m.group(1) != 'FP-3' or m.group(2) != TITLE:
        die('PART 4 :%d IS NOT FP-3 FOR %s' % (FP3_LINE, TITLE))
    para = m.group(3)
    rows, bad, nq, nb, ns, struck = [], [], 0, 0, 0, []
    for n, span, says, pls in POINTERS:
        if para.count(span) != 1:
            bad.append('pointer %d`s words found %d times in FP-3' % (n, para.count(span)))
        if places_of(span) != [x[0] for x in pls]:
            bad.append('pointer %d`s places %s, the table %s' % (n, places_of(span), [x[0] for x in pls]))
        prow = dict(n=n, span=span, says=says, places=[])
        for pl, cls, qs, holds in pls:
            sp = span_of(L, pl)
            if sp is None:
                bad.append('%s: its heading not found once' % pl)
            qrows = []
            for line, q in qs:
                ok = quote_ok(L, sp, line, q)
                nq += 1
                if not ok:
                    bad.append('%s: the quote at :%d not at its line inside its place' % (pl, line))
                qrows.append(dict(line=line, quote=q, ok=ok))
            yld = None
            if cls == 'STRUCK':
                ns += 1
                struck.append((n, pl))
                if sp:
                    yld = [i for i in range(sp[0] + 1, sp[1] + 1) if STRUCK_NEEDLE[n].search(L[i - 1]) and not L[i - 1].startswith('#')]
                    if yld:
                        bad.append('%s: struck from pointer %d, its span holds %d line(s) by the sentence`s needle' % (pl, n, len(yld)))
            else:
                nb += 1
            prow['places'].append(dict(place=pl, cls=cls, span=sp, heading=(L[sp[0] - 1].lstrip('# ').strip() if sp else None), quotes=qrows,
                                       holds=holds, needle_yield=(None if yld is None else len(yld))))
        rows.append(prow)
    rest = para
    for p in POINTERS:
        rest = rest.replace(p[1], ' ')
    loose = re.findall(r'Chapters?\s+\d+|§\s*\d+', rest)
    if loose:
        bad.append('a chapter pointer of FP-3 outside the six pointers: %s' % loose)
    if not struck_ok(para):
        bad.append('the struck paragraph`s places are not the original`s minus the struck')
    return e, blob, L, para, order, rows, bad, nq, nb, ns, struck


def render(e, blob, para, order, rows, nq, nb, ns, struck, ctl):
    hd = git('rev-parse', '--short=8', 'HEAD')[1].decode().strip()
    fa = after(para)
    out = ['b776 -- (R386)(6)(b) AND PART 4 :%d: FP-3`S CHAPTER POINTERS READ AT THEIR CHAPTERS IN A PLACE TO STAND, BEFORE THE PARAGRAPH IS '
           'BANKED WITH THE GATE, at %s, by tools/b776_fp3.py' % (ORDER_LINE, utc()),
           '### the edition: %s, %d bytes, sha256 %s, at the papers` HEAD %s, equal to its working file and to the editions bank`s composition'
           % (e['edition'], len(blob), sha(blob)[:16], hd),
           '### the order, part 4 :%d (relay %s), as written: %s' % (ORDER_LINE, PART4, order),
           '### FP-3 as part 4 :%d writes it: "%s"' % (FP3_LINE, para),
           '### the reads: the seat`s, through masked readers of the edition at the papers` HEAD (scratch fp3read776.py and idctx776.py), their '
           'times in relay data/b776_events.txt; this tool checks every quoted line at its number inside its place']
    if e.get('amend2'):
        out.append('### the read made again on the edition composed under amendment 2 to (R386) (relay data/b776_amend2.txt; the author`s word, relay '
                   'data/b776_author_words_preseal.txt :38-:52, its 5.: "The four strikes of misses (18) stand, and FP-3 is banked with Chapters 3, 13, '
                   '14 and 24 struck"): the places, the classes and the quotes carried unchanged from the first read (relay %s, of the composition '
                   'opening %s, standing as written), each quote checked again at its line in this composition' % (BANK, e['amend2']['previous_sha'][:16]))
    out.append('')
    for r in rows:
        out.append('## POINTER %d, %s: %s' % (r['n'], r['span'], r['says']))
        for p in r['places']:
            nm = ('Chapter %s' % p['place']) if '.' not in p['place'] else ('§%s' % p['place'])
            where = (':%d-:%d, %s' % (p['span'][0], p['span'][1], p['heading'])) if p['span'] else '### ITS HEADING NOT FOUND ONCE'
            out.append('  %s (%s): %s -- %s' % (nm, where, 'BORNE OUT' if p['cls'] == 'BORNE' else 'STRUCK', p['holds']))
            for q in p['quotes']:
                out.append('    :%d "%s"%s' % (q['line'], q['quote'], '' if q['ok'] else ' ### NOT AT ITS LINE'))
            if p['needle_yield'] is not None:
                out.append('    the sentence`s needle %r in its span: %d line(s)' % (STRUCK_NEEDLE[r['n']].pattern, p['needle_yield']))
        out.append('')
    out.append('## STRUCK, printed by the closing: %s' % ' ; '.join('Chapter %s from pointer %d' % (pl, n) for n, pl in struck))
    out.append('## FP-3 AFTER THE READ, for the gate`s line (d): "%s"' % fa)
    out.append('## THE SEAT`S READINGS, each open to the author`s strike:')
    out += ['  (%d) %s' % (i, x) for i, x in enumerate(READINGS, 1)]
    out.append('### ### **FP-3: POINTERS %d ; PLACES %d ; BORNE OUT %d ; STRUCK %d (%s) ; QUOTES %d AT THEIR LINES ; CONTROLS %d OF %d AS WANTED.**' % (
        len(rows), nb + ns, nb, ns, ' ; '.join('CHAPTER %s FROM POINTER %d' % (pl, n) for n, pl in struck), nq, ctl[0], ctl[1]))
    return NL.join(out) + NL, fa


def controls(quiet=False):
    res = []

    def case(name, fn):
        try:
            ok = bool(fn())
        except SystemExit:
            ok = False
        except Exception as x:   # noqa: BLE001
            ok, name = False, name + ' (raised %s)' % type(x).__name__
        res.append(ok)
        if not quiet:
            print('  %-130s %s' % (name[:130], 'AS WANTED' if ok else '### NOT AS WANTED'))

    e, blob, work = edition()
    L = blob.decode('utf-8').split(NL)
    m, order = fp3()
    para = m.group(3) if m else ''
    case('(1) the edition at the papers` HEAD equal to its working file and to the editions bank`s composition', lambda: work == blob and sha(blob) == e['comp_sha'])
    case('(2) part 4 :75 is FP-3 for A Place to Stand, and :76 is the order of its read', lambda: m and m.group(1) == 'FP-3' and m.group(2) == TITLE
         and order.startswith('For FP-3, each chapter pointer is read at its chapter'))
    case('(3) the places parsed: "(Chapters 1 to 6 and 13 to 16)" reads 1 to 6 and 13 to 16 ; "(Chapters 8, 10 and 15, and §28.5)" reads 8, 10, 15, 28.5',
         lambda: places_of('(Chapters 1 to 6 and 13 to 16)') == ['1', '2', '3', '4', '5', '6', '13', '14', '15', '16']
         and places_of('(Chapters 8, 10 and 15, and §28.5)') == ['8', '10', '15', '28.5'])
    case('(4) a chapter`s span runs from its heading to the next heading of its level: Chapter 17 at :1058-:1092, §27.3 at :1679-:1703',
         lambda: span_of(L, '17') == (1058, 1092) and span_of(L, '27.3') == (1679, 1703))
    case('(5) PLANTED: a quote moved one line refused', lambda: not quote_ok(L, span_of(L, '17'), 1084, 'a zero off the line is compiled'))
    case('(6) PLANTED: a quote at its text but outside its place refused (Chapter 17`s quote asked inside Chapter 18)',
         lambda: not quote_ok(L, span_of(L, '18'), 1083, 'a zero off the line is compiled'))
    case('(7) PLANTED: a place with no heading refused (Chapter 99, §99.9)', lambda: span_of(L, '99') is None and span_of(L, '99.9') is None)
    case('(8) PLANTED: a struck span adding a chapter (13 moved into pointer 2`s struck form) refused',
         lambda: not struck_ok(para, {2: '(Chapters 1, 2, 4 to 6, 13, 15 and 16)', 4: STRUCK_SPANS[4]}))
    case('(9) PLANTED: a struck span losing a chapter borne out (15 dropped from pointer 2) refused',
         lambda: not struck_ok(para, {2: '(Chapters 1, 2, 4 to 6 and 16)', 4: STRUCK_SPANS[4]}))
    case('(10) the struck paragraph: the two pointers` words replaced once each, every other character of FP-3 equal',
         lambda: struck_ok(para) and after(para).replace(STRUCK_SPANS[2], POINTERS[1][1]).replace(STRUCK_SPANS[4], POINTERS[3][1]) == para)
    case('(11) the identifier screen reads a planted needle in a line and none in this tool`s quotes',
         lambda: GT.ids_hit('x %s y' % GT.KT.ids()[0]) and not GT.ids_hit(NL.join(q for p in POINTERS for x in p[3] for _l, q in x[2])))
    case('(12) every place of a pointer classed, none silent: the six pointers` places 25, the table 25',
         lambda: sum(len(places_of(p[1])) for p in POINTERS) == 25 == sum(len(p[3]) for p in POINTERS))
    return sum(res), len(res)


def main():
    a = sys.argv[1:]
    if not a or a[0] not in ('controls', 'dry', 'write'):
        print(__doc__)
        return 2
    if a[0] == 'controls':
        k, n = controls()
        print('### ### **THE FP-3 TOOL`S CONTROLS: %d OF %d AS WANTED.**' % (k, n))
        return 0 if k == n else 1
    ctl = controls(quiet=True)
    e, blob, L, para, order, rows, bad, nq, nb, ns, struck = build()
    txt, fa = render(e, blob, para, order, rows, nq, nb, ns, struck, ctl)
    if GT.ids_hit(txt):
        die('THE BANK CARRIES AN IDENTIFIER (%d kind(s))' % len(GT.ids_hit(txt)))
    print(txt, end='')
    if bad or ctl[0] != ctl[1]:
        for b in bad:
            print('### ' + b)
        die('%d READ(S) NOT AS CARRIED ; CONTROLS %d OF %d' % (len(bad), ctl[0], ctl[1]))
    if a[0] == 'write':
        bk, jb = banks()
        if os.path.exists(rel(bk)) or os.path.exists(rel(jb)):
            die('%s OR %s STANDS ALREADY' % (bk, jb))
        with open(rel(bk), 'x', encoding='utf-8', newline='\n') as f:
            f.write(txt)
        j = dict(at=utc(), edition=e['edition'], bytes=len(blob), sha256=sha(blob), fp3=para, fp3_after=fa, order=order,
                 struck=[dict(pointer=n, place=pl) for n, pl in struck], pointers=rows, quotes=nq, borne=nb, struck_n=ns,
                 controls=dict(as_wanted=ctl[0], of=ctl[1]), readings=READINGS)
        with open(rel(jb), 'x', encoding='utf-8', newline='\n') as f:
            f.write(json.dumps(j, ensure_ascii=False, indent=1) + NL)
        print('written %s ; written %s' % (bk, jb))
    return 0


if __name__ == '__main__':
    sys.exit(main())
