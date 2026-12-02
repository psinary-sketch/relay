# -*- coding: utf-8 -*-
"""tools/b775_sweep.py -- b775, (R385)(5) and part 2's (S)(5): THE SWEEP FOR MUTUAL LIGHT, for an entering paper E against each paper
P inside the gated repository. It prints; it decides nothing. Written by the Write tool and committed before any run of it (N2).

  python -X utf8 -I -u tools/b775_sweep.py controls
  python -X utf8 -I -u tools/b775_sweep.py sweep <key> --file <E> --inside <folder> [--take <a.md,b.md>] [--bank]

  --file and --inside are never printed: a paper is named by its title. --take keeps only the named files of the folder (a dry over
  editions in scratch). --bank writes data/b775_sweep_<key>.txt, refused where the act's scan needles stand in the report.

(i)   each declaration cited by both, read to its full name at its tag by the map of Lean's own readers
      (tools/b775_safe_leanmap.py read_row), the two claims side by side with the two grades and statuses;
(ii)  each pointer from E to P and from P to E as the map between papers reads it (tools/b775_safe_papermap.py build), with the
      section of the paper pointed to printed beneath: the section, part, appendix or statement the sentence names where the paper
      pointed to carries it; else the section sharing the most words with the sentence, three or more, the words printed; else the
      paper's head. How each was found is printed and counted;
(iii) each term defined in both glossaries (a section headed Glossary or Symbols; '- **T.** d', '**T.** d', '**T** -- d' and table
      rows), names split at commas and semicolons, folded for case, dashes, a leading 'the' and a plural; the two definitions side by
      side; a name of one standing whole within a name of the other printed apart as near, for the read;
(iv)  each sentence of E, outside its references, matched by the needles below, the seat's reading of the left-hand side of each claim
      of data/b775_claims.txt, the needles printed with their yield and the claim's three parts beneath each match.
"""
import collections
import io
import os
import re
import sys
import time

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
sys.path.insert(0, T)
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b775_safe_leanmap as LM   # noqa: E402
import b775_safe_papermap as PM  # noqa: E402
import b775_gate as G            # noqa: E402

NL = '\n'
ROOT = 'D:/'
CLAIMS = 'data/b775_claims.txt'
STOP = set('the of a an and in to at on is are be by for with from as that this its it or not no which each every one two their its '
           'there these those than then into onto over under where when what who whom whose here also only same such more most less '
           'paper papers section part'.split())
WORD_RX = re.compile(r"[a-z\u00e0-\u00ff\u03b1-\u03c9][a-z\u00e0-\u00ff\u03b1-\u03c90-9']+")
LOC_RX = re.compile(r'\u00a7\s*(\d+(?:\.\d+)*)|\b(?:Section|Chapter|Part)\s+([0-9IVX]+)\b|\bAppendix\s+([A-Z])\b|'
                    r'\b(Theorem|Lemma|Proposition|Corollary)\s+(\d+(?:\.\d+)*)')
GLOSS_HEAD = re.compile(r'^(?:[0-9IVX]+\.?\s+|[A-Z]\.\s+)?(?:glossary|symbols)\b', re.I)
NEEDLES = {
    'C1': [r'proof of the riemann hypothesis', r'\bproves? the (?:riemann )?hypothesis', r'certified premise',
           r'rests on (?:a|one) (?:single )?(?:certified )?premise'],
    'C2': [r'\b(?:route|path|register)s?\b[^.]{0,80}\b(?:closes|closed|reach(?:es)? the (?:critical )?line|places? the zeros)'],
    'C3': [r'monoton\w*[^.]{0,120}\bequivalent', r'\bequivalent[^.]{0,120}monoton\w*'],
    'C4': [r'seven (?:mechanism )?classes[^.]{0,160}(?:seven )?(?:quadratic )?fields', r'quadratic fields[^.]{0,160}seven (?:mechanism )?classes',
           r'\bone object\b', r'\bpair(?:ed|ing)\b[^.]{0,80}\b(?:classes|fields)\b'],
    'C5': [r'(?:conservation of spectra|spectral(?:ly)? inert\w*)[^.]{0,160}\b(?:lean|compiled|verified|formali[sz]ed)\b',
           r'\b(?:lean|compiled|verified|formali[sz]ed)\b[^.]{0,160}(?:conservation of spectra|spectral(?:ly)? inert\w*)'],
    'C6': [r'barrier[^.]{0,120}(?:\bZFC\b|formal system|unprovab|cannot be proved|independen)', r'(?:\bZFC\b|formal system)[^.]{0,120}barrier',
           r'formal system', r'cannot be proved', r'unprovab\w*'],
    'C7': [r'criterion[^.]{0,120}\b(?:prov\w*|refut\w*|fails?)\b[^.]{0,80}\bcontrol', r'control[^.]{0,80}\brefut\w*'],
    'C8': [r'\b34\s*(?:to|\u2013|-)\s*60\b', r'widths?[^.]{0,60}\b34\b'],
    'C9': [r'li coefficients?[^.]{0,160}\b(?:lean|compiled|derived|finite range|first \d)', r'\u03bb_n\s*(?:>|\u2265)\s*0[^.]{0,100}(?:n\s*\u2264|up to|lean)'],
    'C10': [r'\b(?:every|all|each) (?:nontrivial )?zeros?[^.]{0,40}\b(?:is|are) (?:proved )?simple',
            r'simplicity[^.]{0,60}\b(?:is proved|proved|established|a theorem|derived)\b'],
    'C11': [r'conductor (?:of|is) 24', r'\bmodulus 24', r'conductor[^.]{0,60}\ball seven'],
    'C12': [r'braid group[^.]{0,120}universal', r'universal central extension'],
    'C13': [r'five times', r'\bfive tests?\b', r'correlation study', r'tested[^.]{0,60}known answers'],
    'C14': [r'\bone identification', r'single identification', r'count of (?:the )?classes[^.]{0,80}\b(?:finding|result|theorem)',
            r'\b(?:finding|result)[^.]{0,80}count of (?:the )?classes', r'exhaustive catalogue[^.]{0,120}identification'],
    'C15': [r'finite euler product', r'\bno (?:analytic |meromorphic )?continuation'],
    'C16': [r'fix(?:es|ed)? (?:each|every) point', r'\bpointwise\b', r'fixes the (?:critical )?line'],
}
NEEDLES_RX = {k: [re.compile(n, re.I) for n in v] for k, v in NEEDLES.items()}
# the second matcher: each claim's subject alone, counted and not printed, so that the needles' narrowing shows its yield beside them
SUBJECT = dict(C1=r'\bprov\w*|\bproof\b', C2=r'\broutes?\b|\bpaths?\b|\bregisters?\b', C3=r'monoton', C4=r'quadratic fields?|mechanism class',
               C5=r'conservation of spectra|spectral(?:ly)? inert', C6=r'barrier|\bZFC\b|formal system', C7=r'\bcontrol\b', C8=r'\bwidths?\b',
               C9=r'li coefficient|λ_n', C10=r'simpl(?:e|icity)', C11=r'conductor|modulus', C12=r'braid|central extension',
               C13=r'\btests?\b|\btested\b|correlation', C14=r'catalogue|identification|count of (?:the )?classes', C15=r'euler product',
               C16=r'\bfix(?:es|ed)?\b')
SUBJECT_RX = {k: re.compile(v, re.I) for k, v in SUBJECT.items()}


def rel(p):
    return os.path.join(RELAY, *p.split('/'))


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def cut(s, n):
    s = s.strip()
    return s if len(s) <= n else s[:n] + '...'


def words(s):
    return set(w for w in WORD_RX.findall(PM.fold(s)) if len(w) >= 4 and w not in STOP)


def read_claims(text=None):
    """{'C1': [the claim as made, what stands, its home], ...} from part 4 between CLAIMS BEGIN and CLAIMS END."""
    if text is None:
        text = io.open(rel(CLAIMS), encoding='utf-8').read()
    body = text.split('CLAIMS BEGIN', 1)[1].split('CLAIMS END', 1)[0]
    out = collections.OrderedDict()
    for l in body.split(NL):
        m = re.match(r'^\((C\d+)\)\s+(.*)$', l.strip())
        if m:
            out[m.group(1)] = [x.strip() for x in m.group(2).split(' | ')]
    return out


# ================================================================================ (i) DECLARATIONS
def cited(text, K):
    """({(kernel, full name): [(line, label, claim, grade, status, ref)]}, rows refused) from the paper's Correspondence tables."""
    out, refused = {}, 0
    for _h, trs, prefix in LM.tables(text):
        for ln, c in trs:
            placed, why, _notes = LM.read_row(K, c, prefix)
            refused += bool(why)
            for p in placed:
                out.setdefault((p['kernel'], p['full']), []).append((ln, c[0], c[1], c[5], c[6], p['ref']))
    return out, refused


# ================================================================================ (ii) POINTERS AND THE SECTION BENEATH
def sections(text):
    """[(line, level, heading, [(line, text)])], the head first as '(the head)', then each heading of level two or more."""
    out, cur = [], [0, 1, '(the head)', []]
    for i, l in enumerate(text.split(NL), 1):
        if PM.HEAD_RX.match(l) and PM.level(l) >= 2:
            out.append(cur)
            cur = [i, PM.level(l), l.lstrip('#').strip(), []]
        else:
            cur[3].append((i, l))
    out.append(cur)
    return out


def first_lines(sec, n=3):
    return [(i, l) for i, l in sec[3] if l.strip() and not PM.HEAD_RX.match(l)][:n]


def clause_of(sentence, span):
    """the part of the sentence between the semicolons round the span: a list of papers gives each its own clause."""
    k = sentence.find(span) if span else -1
    if k < 0:
        return sentence
    a, b = sentence.rfind(';', 0, k), sentence.find(';', k)
    return sentence[a + 1 if a >= 0 else 0:b if b >= 0 else len(sentence)]


def locate(text, sentence, span=None):
    """(how, section) for the paper pointed to, read from the pointer's own clause: the place it names, else the most words shared
    (three or more), else the head."""
    S = sections(text)
    sentence = clause_of(sentence, span)
    for m in LOC_RX.finditer(sentence):
        num = m.group(1) or m.group(2) or m.group(3)
        if num:
            for s in S[1:]:
                h = s[2]
                if re.match(r'^(?:Part\s+|Chapter\s+|Appendix\s+)?%s(?:[.:\s]|$)' % re.escape(num), h) or ('\u00a7' + num) in h:
                    return 'NAMED (%s)' % m.group(0), s
        else:
            name = '%s %s' % (m.group(4), m.group(5))
            for s in S:
                for k, (i, l) in enumerate(s[3]):
                    if re.search(r'(?:^|\*\*|\*)%s\b' % re.escape(name), l.strip()):
                        return 'NAMED (%s)' % m.group(0), [i, s[1], cut(l, 160), s[3][k:]]
    ws = words(sentence) - (words(span) if span else set())
    best, bs, bw = 0, None, set()
    for s in S:
        sw = words(s[2] + ' ' + ' '.join(l for _i, l in s[3]))
        n = len(ws & sw)
        if n > best:
            best, bs, bw = n, s, ws & sw
    if best >= 3:
        return 'BY WORDS SHARED (%d: %s)' % (best, ', '.join(sorted(bw)[:8])), bs
    return 'THE HEAD (no place named, fewer than three words shared)', S[0]


# ================================================================================ (iii) GLOSSARIES
def glossary(text):
    """[(line, [names], definition)] from the section headed Glossary or Symbols."""
    out, at = [], 0
    for i, l in enumerate(text.split(NL), 1):
        if PM.HEAD_RX.match(l):
            if GLOSS_HEAD.match(l.lstrip('#').strip()):
                at = PM.level(l)
            elif at and PM.level(l) <= at:
                at = 0
            continue
        if not at:
            continue
        s = l.strip()
        m = re.match(r'^(?:[-*+]\s+)?\*\*(.+?)\*\*\s*(?:[\u2014\u2013:-]\s*)?(.*)$', s)
        if m:
            term, d = m.group(1).strip().rstrip('.:').strip(), m.group(2).strip()
        elif s.startswith('|'):
            c = [x.strip().replace('\x00', '|') for x in s.replace('\\|', '\x00').strip('|').split('|')]
            if len(c) < 2 or re.match(r'^:?-{2,}', c[0]) or c[0].lower() in ('term', 'symbol'):
                continue
            term, d = c[0], ' | '.join(c[1:])
        else:
            continue
        out.append((i, [x.strip() for x in re.split(r'[;,]\s+', term) if x.strip()], d))
    return out


def tfold(s):
    s = re.sub(r'^the\s+', '', PM.fold(s))
    s = re.sub(r"'s\b", '', s)
    w = s.split()
    if w and len(w[-1]) > 3 and w[-1].endswith(('sses', 'shes', 'ches', 'xes')):
        w[-1] = w[-1][:-2]
    elif w and len(w[-1]) > 3 and w[-1].endswith('s') and not w[-1].endswith('ss'):
        w[-1] = w[-1][:-1]
    return ' '.join(w)


def terms(gE, gP):
    both, near = [], []
    for e in gE:
        fe = set(tfold(x) for x in e[1])
        for p in gP:
            fp = set(tfold(x) for x in p[1])
            if fe & fp:
                both.append((e, p))
            elif any(re.search(r'(?<!\w)%s(?!\w)' % re.escape(a), b) for a in fe for b in fp if len(a) >= 5 and a != b) or \
                    any(re.search(r'(?<!\w)%s(?!\w)' % re.escape(b), a) for a in fe for b in fp if len(b) >= 5 and a != b):
                near.append((e, p))
    return both, near


# ================================================================================ (iv) THE CORRECTED CLAIMS
def sentences(text):
    L = text.split(NL)
    refs = G.ref_lines(L)
    out, code = [], False
    for i, l in enumerate(L, 1):
        if l.strip().startswith('```'):
            code = not code
            continue
        if code or i in refs or PM.HEAD_RX.match(l) or not l.strip():
            continue
        for s in re.split(r'(?<=[.!?])\s+|\s\|\s', l):
            s = s.strip(' |')
            if len(s) >= 8:
                out.append((i, s))
    return out


def claim_matches(text):
    S = sentences(text)
    hits = collections.OrderedDict((k, []) for k in NEEDLES)
    subj = collections.Counter()
    for i, s in S:
        for k, rxs in NEEDLES_RX.items():
            if any(r.search(s) for r in rxs):
                hits[k].append((i, s))
            if SUBJECT_RX[k].search(s):
                subj[k] += 1
    return S, hits, subj


# ================================================================================ THE REPORT
def report(key, et, E, inside, K, claims, same):
    W = ['b775 -- (S)(5) THE SWEEP FOR MUTUAL LIGHT, FOR THE ENTERING TEXT %s (*%s*) AGAINST THE %d PAPER(S) INSIDE, at %s, by '
         'tools/b775_sweep.py. It prints; it decides nothing.' % (key, et, len(inside), utc())]
    if same:
        W.append('  a paper inside carrying the entering title, left out of the sweep: %d' % len(same))
    rows, _c = PM.build([('E.md', et, E)] + inside)
    cE, refE = cited(E, K)
    tot = collections.Counter()
    how = collections.Counter()
    for _f, pt, ptext in inside:
        W += ['', '## AGAINST *%s*' % pt]
        cP, _refP = cited(ptext, K)
        shared = sorted(set(cE) & set(cP))
        W.append('### (i) declarations cited by both: %d (the entering cites %d, this paper %d)' % (len(shared), len(cE), len(cP)))
        for k in shared:
            W.append('  `%s` at %s' % (k[1], k[0]))
            for tag, src in (('E', cE[k]), ('P', cP[k])):
                for ln, lab, claim, grade, status, ref in src:
                    W.append('    %s :%d %s at %s | claim: %s | grade: %s | status: %s' % (tag, ln, lab, ref, cut(claim, 300), grade, cut(status, 200)))
        ep = [r for r in rows if r[0] == et and r[2] == pt]
        pe = [r for r in rows if r[0] == pt and r[2] == et]
        W.append('### (ii) pointers: the entering to this paper %d ; this paper to the entering %d' % (len(ep), len(pe)))
        for direction, rs, target in (('E -> P', ep, ptext), ('P -> E', pe, E)):
            for _citing, sec, _to, span, sent, kind in rs:
                h, s = locate(target, sent, span)
                how[h.split(' (')[0]] += 1
                W.append('  %s, at %s%s: %s' % (direction, sec, ' (a reference entry)' if kind == 'entry' else '', cut(sent, 400)))
                W.append('      beneath, the section of the paper pointed to, %s: %s' % (h, s[2]))
                W += ['      | :%d %s' % (i, cut(l, 300)) for i, l in first_lines(s, 3)]
        gE, gP = glossary(E), glossary(ptext)
        both, near = terms(gE, gP)
        W.append('### (iii) terms defined in both glossaries: %d (the entering defines %d, this paper %d) ; near, for the read: %d' % (
            len(both), len(gE), len(gP), len(near)))
        for e, p in both:
            W.append('  %s  |  %s' % (' / '.join(e[1]), ' / '.join(p[1])))
            W.append('    E :%d %s' % (e[0], cut(e[2], 400)))
            W.append('    P :%d %s' % (p[0], cut(p[2], 400)))
        for e, p in near:
            W.append('  NEAR: E :%d %s  |  P :%d %s' % (e[0], ' / '.join(e[1]), p[0], ' / '.join(p[1])))
        tot.update(shared=len(shared), pointers=len(ep) + len(pe), terms=len(both), near=len(near))
    S, hits, subj = claim_matches(E)
    met = sum(1 for k in hits if hits[k])
    matched = len(set(x for v in hits.values() for x in v))
    W += ['', '## (iv) THE CORRECTED CLAIMS (data/b775_claims.txt, %d claims): the entering paper`s sentences %d, matched %d, claims met %d ; '
              'the needles are the seat`s reading of each claim`s left-hand side, and a second matcher counts the sentences naming its '
              'subject alone, not printed' % (len(claims), len(S), matched, met)]
    for k, v in hits.items():
        W.append('  (%s) the needles: %s ; matched %d ; the subject (%s) named in %d sentence(s)' % (
            k, ' ; '.join(NEEDLES[k]), len(v), SUBJECT[k], subj[k]))
        for i, s in v:
            W.append('      :%d %s' % (i, cut(s, 400)))
        if v and k in claims:
            c = claims[k] + ['', '', '']
            W.append('      THE CLAIM AS MADE: %s | WHAT STANDS: %s | ITS HOME: %s' % (c[0], c[1], c[2]))
    vac = ', SO (i) TO (iii) ARE VACUOUS' if not inside else ''
    W += ['', '### ### **THE SWEEP FOR TEXT %s: PAPERS INSIDE %d%s ; (i) DECLARATIONS BOTH CITE %d ; (ii) POINTERS %d (THE SECTION BENEATH '
              'NAMED %d, BY WORDS SHARED %d, THE HEAD %d) ; (iii) TERMS IN BOTH %d, NEAR %d ; (iv) SENTENCES MATCHED %d OF %d, CLAIMS MET %d '
              'OF %d ; THE ENTERING PAPER`S ROWS REFUSED %d ; IT DECIDES NOTHING.**' % (
                  key, len(inside), vac, tot['shared'], tot['pointers'], how['NAMED'], how['BY WORDS SHARED'], how['THE HEAD'], tot['terms'],
                  tot['near'], matched, len(S), met, len(claims), refE)]
    return NL.join(W) + NL


def sweep(key, path, inside_dir, take, bank):
    E = io.open(path, encoding='utf-8').read()
    et = PM.title_of(E) or key
    inside = PM.papers_in(inside_dir)
    if take:
        inside = [p for p in inside if p[0] in take]
    same = [p for p in inside if PM.fold(p[1]) == PM.fold(et)]
    inside = [p for p in inside if p not in same]
    out = report(key, et, E, inside, LM.Kernels(ROOT), read_claims(), same)
    hit = G.needles_in(out, G.live_ids())
    if hit:
        print('### THE SWEEP`S REPORT CARRIES AN IDENTIFIER (%d kind(s)): NOTHING PRINTED AND NOTHING BANKED' % len(hit))
        return 1
    print(out, end='')
    if bank:
        p = rel('data/b775_sweep_%s.txt' % key)
        with open(p + '.tmp', 'wb') as f:
            f.write(out.encode('utf-8'))
        os.replace(p + '.tmp', p)
        print('written data/b775_sweep_%s.txt' % key)
    return 0


# ================================================================================ THE PLANTED CONTROLS
def controls():
    cases = []

    def case(w, f):
        try:
            v = bool(f())
        except Exception as e:      # noqa: BLE001 -- a control that raises reads NOT AS WANTED with its reason
            v, w = False, w + ' [raised %s]' % type(e).__name__
        cases.append((w, v))
    head = '| Label | Claim | Declaration | Kernel and tag | File and line | Grade | Status |\n|---|---|---|---|---|---|---|\n'
    row_k = '| %s | the class | `B321.classK` | SIDE-explicit-formula v0.47 | `SIDEExplicitFormula/H2Sign.lean` :24 | definition | definition |\n'
    row_h = '| P2 | the inequality | `B321.h2_sign` | SIDE-explicit-formula v0.47 | `SIDEExplicitFormula/H2Sign.lean` :29 | definition | definition |\n'
    E = ('# Alpha Paper on Things\n\nHead line about the criterion.\n\n## 1. The First Section\n\nWe use *Beta Paper on Others*, its \u00a72, '
         'for the bound. The criterion fails at the control for widths from 34 to 60.\n\n## Correspondence\n\n' + head + row_k % 'A1' +
         '\n## For readers of the deposited edition\n\nnone.\n\n## Glossary\n\n- **Control.** A function sharing the properties.\n'
         '- **Configuration, schema.** A set of points.\n- **Lone term.** Only here.\n- **Mechanism classes.** The seven.\n\n'
         '## References\n\n- B. Author. A book. 1990.\n')
    P = ('# Beta Paper on Others\n\nHead.\n\n## 1. Intro\n\nSome words.\n\n## 2. The Bound Section\n\nThe bound holds with constants.\n\n'
         '## 3. Detection At Control Widths\n\nWidths and detection, the control, the criterion which fails.\n\n**Theorem 3.2.** A statement.\n\n'
         '## Correspondence\n\n' + head + row_k % 'B1' + row_h + '\n## Glossary\n\n**The control** \u2014 The function at -23.\n\n'
         '**Schema** \u2014 Setting.\n\n| Term | Meaning |\n|:--|:--|\n| Gamma thing | a table term |\n| Class | one of seven |\n\n'
         '## References\n\n- C. Other. *Alpha Paper on Things*. 2026.\n')
    K = LM.Kernels(ROOT)
    cE, rE = cited(E, K)
    cP, rP = cited(P, K)
    case('(i) the declaration both cite found once by its full name, the one only the other cites not',
         lambda: sorted(set(cE) & set(cP)) == [('SIDE-explicit-formula', 'SIDEExplicitFormula.B321.classK')] and len(cP) == 2 and rE == rP == 0)
    case('(ii) a section the sentence names (\u00a72) printed beneath, NAMED',
         lambda: locate(P, 'We use *Beta Paper on Others*, its \u00a72, for the bound.', 'Beta Paper on Others')[1][2] == '2. The Bound Section')
    case('(ii) a statement the sentence names (Theorem 3.2) printed beneath, NAMED',
         lambda: locate(P, 'by its Theorem 3.2 the statement holds', None)[0].startswith('NAMED (Theorem 3.2)'))
    case('(ii) no place named: the section sharing three words or more, BY WORDS SHARED',
         lambda: locate(P, 'detection at control widths where the criterion fails', None)[1][2] == '3. Detection At Control Widths')
    case('(ii) no place named and fewer than three words shared: THE HEAD',
         lambda: locate(P, 'xyzzy plugh quux.', None)[0].startswith('THE HEAD'))
    case('(ii) a section number the paper pointed to lacks (\u00a79): not NAMED', lambda: not locate(P, 'its \u00a79 xyzzy', None)[0].startswith('NAMED'))
    case('(ii) a pointer in a list read at its own clause: the words of another paper`s clause not taken, THE HEAD',
         lambda: locate(P, '*Gamma Paper*, the detection at control widths where the criterion fails, its \u00a72; *Beta Paper on Others*, the whole.',
                        'Beta Paper on Others')[0].startswith('THE HEAD'))
    gE, gP = glossary(E), glossary(P)
    both, near = terms(gE, gP)
    case('(iii) the glossaries read in three shapes: four terms and four, a heading row and a rule row left out',
         lambda: len(gE) == 4 and len(gP) == 4 and [g[1] for g in gP][2:] == [['Gamma thing'], ['Class']])
    case('(iii) terms in both by folded name (Control / The control; Configuration, schema / Schema), the lone term not',
         lambda: sorted(' / '.join(e[1]) for e, _p in both) == ['Configuration / schema', 'Control'])
    case('(iii) a name within another printed apart as near (Mechanism classes / Class)', lambda: [(e[1], p[1]) for e, p in near] == [(['Mechanism classes'], ['Class'])])
    case('(iii) a name of four letters within another not near (Zero side / SIDE)', lambda: terms([(1, ['Zero side'], 'd')], [(2, ['SIDE'], 'd')]) == ([], []))
    S, hits, subj = claim_matches(E)
    case('(iv) the planted sentence on widths matched by C8 and the criterion`s by C7; the head line by none',
         lambda: [i for i, _s in hits['C8']] == [7] and len(hits['C7']) == 1 and not any(s.startswith('Head line') for v in hits.values() for _i, s in v))
    _S2, h2, s2 = claim_matches('# X\n\nConservation of Spectra is a theorem of the page. Conservation of Spectra is compiled in Lean.\n')
    case('(iv) a sentence naming the subject alone counted by the second matcher and not printed; the claim`s predicate printed',
         lambda: s2['C5'] == 2 and [s for _i, s in h2['C5']] == ['Conservation of Spectra is compiled in Lean.'])
    claims = read_claims()
    case('(iv) the claims file read: sixteen claims, each in three parts, every claim with its needles',
         lambda: list(claims) == ['C%d' % n for n in range(1, 17)] and all(len(v) == 3 for v in claims.values()) and set(claims) == set(NEEDLES))
    out = report('PX', 'Alpha Paper on Things', E, [('p.md', 'Beta Paper on Others', P)], K, claims, [])
    case('(v) the report`s verdict: one paper inside, one declaration, two pointers, two terms, the claims met',
         lambda: 'PAPERS INSIDE 1 ; (i) DECLARATIONS BOTH CITE 1 ; (ii) POINTERS 2' in out and 'TERMS IN BOTH 2, NEAR 1' in out)
    out0 = report('PX', 'Alpha Paper on Things', E, [], K, claims, [])
    case('(v) no paper inside: (i) to (iii) named VACUOUS in the verdict`s sentence', lambda: 'PAPERS INSIDE 0, SO (i) TO (iii) ARE VACUOUS' in out0)
    ids = dict(name='Planted Author Name', orcid='0000-0002-1825-0097', address='planted.address@example.invalid', previous='Planted Previous Name')
    case('(vi) a report carrying a planted name refused by the needles; the synthetic report carries none',
         lambda: G.needles_in(out + 'Planted Author Name', ids) == ['name'] and G.needles_in(out, ids) == [])
    ok = 0
    for i, (w, v) in enumerate(cases, 1):
        ok += v
        print('  (%d) %-118s %s' % (i, w, 'AS WANTED' if v else 'NOT AS WANTED'))
    print('### ### **THE SWEEP TOOL`S CONTROLS: %d OF %d AS WANTED.**' % (ok, len(cases)))
    return 0 if ok == len(cases) else 1


def main(argv):
    def opt(n):
        return argv[argv.index(n) + 1] if n in argv and argv.index(n) + 1 < len(argv) else None
    if argv[:1] == ['controls']:
        return controls()
    if argv[:1] == ['sweep'] and len(argv) >= 2 and opt('--file') and opt('--inside'):
        take = set(opt('--take').split(',')) if opt('--take') else None
        return sweep(argv[1], opt('--file'), opt('--inside'), take, '--bank' in argv)
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
