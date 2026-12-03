# -*- coding: utf-8 -*-
"""tools/b776_ledgers.py -- b776, (R386)(4)(e) to (h) AND (7): THE LEDGERS' LINES FOR THE EIGHT EDITIONS.

  dry     compose every line in memory from the papers' HEAD, run the controls, print; nothing written
  write   the same, then append to the papers' working files REGISTRY.md, OPEN_TRAILS.md, ERRATA.md and FINDINGS.md (each the HEAD
          text with lines appended, its old bytes a prefix of its new), read each back, and bank data/b776_ledgers.txt and .json (mode x)

WHAT IS COMPOSED, clause by clause:
  (4)(e)  a REGISTRY block per edition in the form b775's lines tool wrote (tools/b775_lines.py reg_block; REGISTRY :1575-:1587), its
          table row read from the row as it stands and from the edition's own head, a line beneath naming its keys by count
  (4)(f)  the orders and fact items naming one of the eight papers at its next edition, from the orders bank (tools/standing/orders.py
          read) and the ledger (OPEN_TRAILS; ERRATA's scope lines beside it), found by two matchers whose yields are printed, each line
          read by hand and given one disposition (HAND below): carried by one OPEN_TRAILS line, or the reason none is owed
  (7)     each item of part 3 a key of part 2 serves: one OPEN_TRAILS line naming the edition and the key; the fact item lines of [F24]
          to [F28] and the line [L1] in part 3's words
  (4)(h)  ERRATA [E1] and [E2] of part 4, the number and the date set, every word as written, the heading at the ledger's level and the
          fields apart as the ledger's entries stand; each entry's search of the other editions b775 wrote run first, its finds printed
  (4)(g)  one dated line at the end of FINDINGS.md on the INTEGRATION lines at :16669 and :16742; check 29 and the entry's line read the
          control paper's edition from REGISTRY (tools/b776_control_edition.py, relay fc2af3d5), which this tool's control reads at v1_1
          on the composed REGISTRY

No git write; nothing fetched; no paper's file edited; no line of a ledger above its end changed.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import time

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
import b776_worklist as K          # noqa: E402
import b776_keys as KT             # noqa: E402
import b776_control_edition as CE  # noqa: E402
import orders as O                 # noqa: E402
import rowid as RI                 # noqa: E402

NL = '\n'
ACT, DATE = 'b776', '2026-12-03'
EDS_COMMIT = '93a506c5'
CHECK29_COMMIT = 'fc2af3d5'
PARTS = (('data/b776_keys.txt', 'f6b0302aa9103b14'), ('data/b776_texts.txt', '684c82a2eb135d05'), ('data/b776_sources_frame.txt', '8ccfc70bfba80bf7'))
LEDGERS = ('REGISTRY.md', 'OPEN_TRAILS.md', 'ERRATA.md', 'FINDINGS.md')
BANK_TXT, BANK_JSON = os.path.join(D, 'b776_ledgers.txt'), os.path.join(D, 'b776_ledgers.json')

# ### the eight papers in (4)'s order: (code, source, edition, REGISTRY ID, title as (R386) names it)
EIGHT = (('APTS', 'day1/A_Place_to_Stand_v6_0.md', 'day1/A_Place_to_Stand_v6_1.md', 'd1-1', 'A Place to Stand'),
         ('CRIT', 'day1/ONE_PAGE_PROOF_v3_0.md', 'day1/ONE_PAGE_PROOF_v3_1.md', 'd1-8', 'Weil Positivity Is Equivalent to the Riemann Hypothesis'),
         ('CTRL', 'phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_v1_0.md', 'phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_v1_1.md', '1.5c-24',
          'The Epstein Control Object at Discriminant −23'),
         ('RES', 'phase1.5/proofs/THE_RESIDUE_OF_RH_v2_0.md', 'phase1.5/proofs/THE_RESIDUE_OF_RH_v2_1.md', None, 'The Residue of the Riemann Hypothesis'),
         ('PATHS', 'phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_0.md', 'phase1.5/proofs/PATHS_TO_THE_CRITICAL_LINE_v1_1.md', None, 'Paths to the Critical Line'),
         ('SURR', 'phase1.5/proofs/THE_UNCONDITIONAL_SURROUND_v1_0.md', 'phase1.5/proofs/THE_UNCONDITIONAL_SURROUND_v1_1.md', None, 'The Unconditional Surround of ξ'),
         ('ARITY', 'phase1.5/proofs/INDEX_ARITY_AT_THE_CRITICAL_LINE_v1_0.md', 'phase1.5/proofs/INDEX_ARITY_AT_THE_CRITICAL_LINE_v1_1.md', None,
          'Index Arity at the Critical Line'),
         ('IB', 'phase1.5/method/INVARIANCE_BARRIERS_v2_0.md', 'phase1.5/method/INVARIANCE_BARRIERS_v2_1.md', '1.5h-8', 'Invariance Barriers in Analytic Number Theory'))
CODES = [e[0] for e in EIGHT]
ED = {e[0]: dict(src=e[1], new=e[2], rid=e[3], title=e[4]) for e in EIGHT}

# ### (7): the keys whose item cell names no item of part 3 and which serve one, read from part 3 and (7): [K1] serves [F22]; [K2] serves
# ### [F23] and [F24] ("[F24]: met at Invariance Barriers by [K2]"); [F26] met at the criterion paper by R2, at the control paper by S6;
# ### [F34] by B-REF-37, Thom's reference line (the author's word, data/b776_author_words_preseal.txt :4)
K1_SET = ('L13.1', 'L28.1', 'L40.1', 'L42.1', 'K1-REF')
K2_SET = ('L127.1', 'L127.2', 'K2-REF')
EXTRA_ITEMS = {'R2.1': ['[F26]'], 'S6.1': ['[F26]'], 'B-REF-37': ['[F34]']}
SERVED_WANTED = ['[F]'] + ['[F%d]' % n for n in (2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 26, 29, 30, 31, 32, 33,
                                                 34, 35, 36)]
ITEMS40 = ['[B]', '[B2]', '[D]', '[L1]', '[F]'] + ['[F%d]' % n for n in range(2, 37)]
NO_KEY = {'[B]': 'a BIBLIOGRAPHY row as part 3 writes it, by (5)(d): BIBLIOGRAPHY.md section 8 at the papers` e3a2cae2 (Component 1)',
          '[B2]': 'a BIBLIOGRAPHY row as part 3 writes it, by (5)(d), its grade POINTER-ONLY: BIBLIOGRAPHY.md section 8 at the papers` e3a2cae2',
          '[D]': 'to the Lean act`s second cut ((7), (8)), by one line of the closing',
          '[F6]': 'to the act that computes and banks, as a figure to compute and no figure to enter ((7), (8)); Balance and Positivity takes no edition here',
          '[L1]': 'entered in OPEN_TRAILS as queued ((7))',
          '[F25]': 'one fact item line for each of the five papers it names ((7)); no note placed at this act',
          '[F27]': 'one fact item line for the six Day 1 companions ((7))',
          '[F28]': 'two fact item lines, Exhaustive Enumeration as a Proof Method and The Case for Simplicity, the withdrawal line in part 3`s words ((7))'}

# ### the current files of the papers (7)'s fact items name outside the eight, each read at HEAD before a line names it
WSC = 'day1/Which_Structure_Confines_v3_0_0.md'
DAY1_SIX = ('day1/Which_Structure_Confines_v3_0_0.md', 'day1/Exhaustive_Enumeration_v3_0.md', 'day1/Spectral_Inertness_v3_0.md',
            'day1/Seven_Mechanism_Classes_v4_0.md', 'day1/Silence_of_Foundations_v3_0.md', 'day1/Third_Identity_Element_v3_0.md')
ENUMERA, CASE = 'phase1.5/method/ENUMERA.md', 'phase1.5/simplicity/CASE_FOR_SIMPLICITY.md'
# ### part 3's ranges, each opening under its head line (checked)
P3 = {'[F24]': (453, 455, 466), '[L1]': (468, 470, 481), '[F25]': (483, 485, 491), '[F26]': (519, 521, 553), '[F27]': (572, 574, 579),
      '[F28]': (581, 582, 582)}
FACT_LINES = (('[F24]', ('CTRL',)), ('[F24]', (WSC,)), ('[F25]', ('RES',)), ('[F25]', ('PATHS',)), ('[F25]', ('APTS',)), ('[F25]', ('CTRL',)),
              ('[F25]', (WSC,)), ('[F26]', ('IB',)), ('[F26]', ('SURR',)), ('[F26]', ('PATHS',)), ('[F27]', DAY1_SIX), ('[F28]', (ENUMERA,)),
              ('[F28]', (CASE,)))

# ### (4)(f): THE HAND READING of every line the two matchers yield at the papers' HEAD (b776 events, Component 2): per paper, 'C<n>' for
# ### the carried line n of CARRY, or the reason no line is owed
HAND = {
    ('OT', 12647): {'APTS': 'C1'},
    ('OT', 12851): {'PATHS': 'C2', 'SURR': 'C2', 'IB': 'C2'},
    ('OT', 13397): {'CRIT': 'NO LINE: the order W-ORD-DAY1-PATCH-VERSIONS, which the roster reads closed (its deciding line :15092)'},
    ('OT', 13605): {'CRIT': 'NO LINE: the order W-ORD-LABEL-READER, a reader`s order naming the page as an instance, which the roster reads closed (:18436)'},
    ('OT', 13629): {'APTS': 'NO LINE: the writing law of b645 for every keystone edition, a law and no item of one paper'},
    ('OT', 18693): {'RES': 'NO LINE: b759`s root answer, naming the paper as the keystone after Which Structure Confines; the next edition it names is that paper`s'},
    ('OT', 18703): {'APTS': 'C3'},
    ('OT', 18709): {'APTS': 'NO LINE: W-ORD-RECUT-QUOTE-C4 names the monograph as the place key C4 changed; the lines it carries are two other documents`'},
    ('OT', 18883): {'APTS': 'C4', 'RES': 'C4', 'SURR': 'C4', 'ARITY': 'C4'},
    ('OT', 18895): {'CRIT': 'NO LINE for the page itself: the order`s lines are the papers that name the page (relay data/b762_onepage_map.txt); A Place to Stand among them, carried by C5',
                    'APTS': 'C5'},
    ('OT', 19513): {'APTS': 'C6'},
    ('OT', 19517): {'APTS': 'C7', 'SURR': 'SERVED AT v1.0 BY b775: its lines bank says so (data/b775_lines.json P11, the closing line naming OPEN_TRAILS :19517)'},
    ('OT', 19591): {'CTRL': 'NO LINE: b769`s root answer, naming the tip that served the control paper; no item'},
    ('OT', 19595): {c: 'C8' for c in CODES},
    ('OT', 19669): {'CTRL': 'NO LINE: b771`s root answer, naming the tip that served the control paper and its next edition; no item'},
    ('OT', 19731): {'APTS': 'C9'},
    ('OT', 19733): {'PATHS': 'C10', 'SURR': 'C10'},
    ('OT', 19735): {'ARITY': 'SERVED AT v1.0 BY b775: its lines bank says so (data/b775_lines.json P12, the closing line naming OPEN_TRAILS :19735)'},
    ('OT', 19741): {'APTS': 'C11', 'IB': 'C11'},
    ('OT', 19743): {'APTS': 'C12', 'PATHS': 'C12', 'SURR': 'C12',
                    'CTRL': 'NO LINE for the control paper: entry (o) had its edition entered at the texts act (b775`s v1.0); entry (j)`s rows wait under W-ORD-MIDDLE-CUT-PAPER-ROWS, carried by C22'},
    ('OT', 19781): dict([(c, 'C13') for c in CODES if c != 'CRIT'] + [('CRIT', 'NO LINE for the page itself: the order`s object is each sentence outside One Page')]),
    ('OT', 19815): {'IB': 'C14'},
    ('OT', 19817): {'RES': 'C15'},
    ('OT', 19829): {'CRIT': 'C16'},
    ('OT', 19833): {'PATHS': 'C17'},
    ('OT', 19835): {'CRIT': 'C18'},
    ('OT', 19839): {'APTS': 'NO LINE: a fact item for THE_FINDINGS_AS_THEY_STAND, naming the monograph`s key as its source; no item of the monograph'},
    ('OT', 19843): {'IB': 'C19', 'CTRL': 'NO LINE for the control paper: its identity is named as the ground of the item for Invariance Barriers'},
    ('OT', 19849): {'SURR': 'C20'},
    ('OT', 19921): {'PATHS': 'C21'},
    ('OT', 19925): {'APTS': 'C22', 'CTRL': 'C22', 'SURR': 'C22'},
    ('OT', 20187): {'CTRL': 'C23'},
    ('ER', 851): {'APTS': 'C1'},
    ('ER', 1313): {'APTS': 'C24'},
    ('ER', 1327): {'APTS': 'C25'},
    ('ER', 1355): {'APTS': 'C26'},
    ('ER', 1383): {'APTS': 'C27'},
    ('ER', 1399): {'PATHS': 'NO LINE: E-2026-12-02-3`s scope says the next edition of Paths to the Critical Line does not carry the restatement; its item is another paper`s'},
    ('ER', 1413): {'APTS': 'C28'},
    ('ER', 1425): {'IB': 'SERVED AT v2.0 BY b775: E-2026-12-02-5`s own status line (ERRATA :1429) reads it corrected by the edition'},
}
# ### the carried lines: (id, sources, papers, order or None with its entry, what the item is)
CARRY = (
    ('C1', (('OT', 12647), ('ER', 851)), ('APTS',), None,
     'b613`s fact item (i) with ERRATA E-2026-10-04-1 (ERRATA.md :841, its scope :851): the valence-7 primes are p ≡ 1 mod 24 alone, where the deposited monograph`s Appendix F gives p ≡ ±1 mod 24, and the monograph takes the correction at its next version'),
    ('C2', (('OT', 12851),), ('PATHS', 'SURR', 'IB'), None,
     'the residue sentences of `(R231)`(3)(iv) listed for their documents` next editions, among them Invariance Barriers at v1.4 :433, Paths to the Critical Line at v0.7 :99 and The Unconditional Surround at v0.5 :35, :92 and :153'),
    ('C3', (('OT', 18703),), ('APTS',), ('W-ORD-RECUT-QUOTE-W4', 18703),
     'key W4`s re-cut of a sentence of Which Structure Confines the Zeros, which the monograph`s line :1096 carried at the order`s entry'),
    ('C4', (('OT', 18883),), ('APTS', 'RES', 'SURR', 'ARITY'), ('W-ORD-SIGN-SECTORS', 18883),
     'the sentence that the positive assembly facing the prime sum is the pole term plus the archimedean term, read at each named paper`s next edition and giving way there to the order`s three statements; its trigger also the next runner build of SIDE-explicit-formula'),
    ('C5', (('OT', 18895),), ('APTS',), ('W-ORD-ONEPAGE-POINTERS', 18895),
     'the lines that name One Page beside the word proof, re-cut at each such paper`s next edition (relay `data/b762_onepage_map.txt` :363-:366 names the monograph`s :2200, :2204, :2699 and :2713 at that map`s head)'),
    ('C6', (('OT', 19513),), ('APTS',), None,
     'b769`s fact item on the theorem of the monograph`s section 22.4, with ERRATA E-2026-11-25-1'),
    ('C7', (('OT', 19517),), ('APTS',), None,
     'b769`s fact item on the size of ζ′ at the zeros, with ERRATA E-2026-11-25-3 (the monograph`s :694, :1420, :1422 and :1792 as that item numbers them)'),
    ('C8', (('OT', 19595),), tuple(CODES), None,
     'the author`s ruling (c) of 2026-11-26, entered at b770: the plain file name holds a paper`s current edition and an earlier edition takes a name carrying its version, applied to each paper at the act that enters its next edition. This act writes each edition at the name part 2 gives (`(R386)`(4)(a)) and edits and removes no source file (`(R386)`(12)), so (c) is not applied here; it is carried, for the author, to the act that next sets the names of the editions'),
    ('C9', (('OT', 19731),), ('APTS',), None,
     'b773`s fact item on the monograph`s lines :317 and :319 as it numbers them, with The Trivium Identity Subspace and Constance'),
    ('C10', (('OT', 19733),), ('PATHS', 'SURR'), None,
     'b773`s fact item with ERRATA E-2026-11-30-3, Paths to the Critical Line :181 and The Unconditional Surround :118 as it numbers them'),
    ('C11', (('OT', 19741),), ('APTS', 'IB'), None,
     'b773`s line: A Place to Stand takes [E8], [E9], [E10] and [E11] at its next edition, and Invariance Barriers :388 to :398 takes [E10]'),
    ('C12', (('OT', 19743),), ('APTS', 'PATHS', 'SURR'), None,
     'the author`s rulings of 2026-11-26 to 2026-11-29 entered at b773, the entries that name a paper at its next edition: (d) the registers, (e) the companions` closing line, (f) the axiom journey at the monograph, (w) Paths to the Critical Line :468 and The Unconditional Surround :157, (ag) in each paper, and (ai) the mechanism theorem`s standing in the monograph'),
    ('C13', (('OT', 19781),), tuple(c for c in CODES if c != 'CRIT'), ('W-ORD-STANDING-IN-ONE-PLACE', 19781),
     'each sentence of a current edition outside One Page that states where the Hypothesis stands, classed and re-cut at each paper`s next edition, its condition that an edition is not entered while its own list holds a line stating a standing apart from One Page`s; the gate of `(R386)`(6) prints this order beside each paper it puts'),
    ('C14', (('OT', 19815),), ('IB',), None, 'b773`s fact item [X3], the lines :410, :425 and :509 as it numbers them'),
    ('C15', (('OT', 19817),), ('RES',), None, 'b773`s fact item [X4], the words "positive ledger" at :91 as it numbers them'),
    ('C16', (('OT', 19829),), ('CRIT',), None, 'b773`s fact item, entry (s): liCoeff_two_pos is an input beside liCoeff_one_pos'),
    ('C17', (('OT', 19833),), ('PATHS',), None, 'b773`s fact item, entry (t)(iii): the verdict of Annex C'),
    ('C18', (('OT', 19835),), ('CRIT',), None, 'b773`s fact item, entry (t)(v): "An effective form of the criterion"'),
    ('C19', (('OT', 19843),), ('IB',), None, 'b773`s fact item, entry (ar): Proposition 3.5, the product-formula interface said to be absent from the control'),
    ('C20', (('OT', 19849),), ('SURR',), None, 'b773`s fact item, entry (ar): the paper`s standing for the count of the output'),
    ('C21', (('OT', 19921),), ('PATHS',), None, 'b774`s fact item, entry (t)(iv): Annex D :488 and :492 as it numbers them, beside the order W-ORD-ANNEX-D-SINGLE-ZERO'),
    ('C22', (('OT', 19925),), ('APTS', 'CTRL', 'SURR'), ('W-ORD-MIDDLE-CUT-PAPER-ROWS', 19743),
     'the paper rows of the middle cut, each waiting for the act after the tag that holds its row'),
    ('C23', (('OT', 20187),), ('CTRL',), None, 'b775`s fact item, part 2`s (T)(7): the six properties` standing at the control'),
    ('C24', (('ER', 1313),), ('APTS',), None, 'ERRATA E-2026-11-30-7 (ERRATA.md :1303, its scope :1313): the monograph`s paragraph "Why 2 and 3?"'),
    ('C25', (('ER', 1327),), ('APTS',), None, 'ERRATA E-2026-11-30-8 (ERRATA.md :1317, its scope :1327): simplicity of the zeros said to be proved for function fields'),
    ('C26', (('ER', 1355),), ('APTS',), None, 'ERRATA E-2026-11-30-10 (ERRATA.md :1345, its scope :1355): the method said to have predicted the independence of the Continuum Hypothesis'),
    ('C27', (('ER', 1383),), ('APTS',), None, 'ERRATA E-2026-12-02-2 (ERRATA.md :1375, its correction :1383): A Place to Stand at its next edition, Chapters 10 and 16 and section 27.3'),
    ('C28', (('ER', 1413),), ('APTS',), None, 'ERRATA E-2026-12-02-4 (ERRATA.md :1403, its scope :1413): A Place to Stand`s Chapter 20 read for the same sentences at its next edition'),
)
# ### the matchers of (4)(f), version 1 and version 2 (lineage printed; both run)
M1 = [('APTS', r'A_Place_to_Stand|A Place to Stand'), ('CRIT', r'ONE_PAGE_PROOF|One Page Proof|Weil Positivity Is Equivalent'),
      ('CTRL', r'EPSTEIN_CONTROL_OBJECT|Epstein Control Object|the control paper'), ('RES', r'THE_RESIDUE_OF_RH|Residue of the Riemann Hypothesis|Residue of RH'),
      ('PATHS', r'PATHS_TO_THE_CRITICAL_LINE|Paths to the Critical Line'), ('SURR', r'THE_UNCONDITIONAL_SURROUND|Unconditional Surround'),
      ('ARITY', r'INDEX_ARITY_AT_THE_CRITICAL_LINE|Index Arity'), ('IB', r'INVARIANCE_BARRIERS|Invariance Barriers')]
M2 = [('APTS', r'the monograph'), ('CRIT', r'One Page|the criterion paper|ONE_PAGE'), ('CTRL', r'Epstein control|the control object')]
NE = re.compile(r'(?i)next editions?')
# ### (4)(h): part 4's entries, their lines; the searches their scopes order
E1_LINES, E2_LINES = (86, 92), (96, 102)
E1_SEARCH, E2_SEARCH = ('1.1339',), ('made rigorous by Hecke', 'proved by Artin and Whaples', 'computationally confirmed', 'merkwürdige')


def die(msg):
    sys.exit('### ' + msg + ' -- NOTHING WRITTEN')


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git(*a):
    r = subprocess.run(['git', '-C', K.PP] + list(a), capture_output=True)
    return r.returncode, r.stdout


def at_head(path, rev='HEAD'):
    rc, out = git('show', '%s:%s' % (rev, path))
    return out.decode('utf-8') if rc == 0 else None


def rel(path):
    return open(os.path.join(RELAY, path), encoding='utf-8').read()


def cells(line):
    c = [x.strip() for x in line.split('|')]
    return c[1:-1] if len(c) >= 3 else []


def version_of(path):
    m = KT.PATH_VER.search(path)
    return 'v%s.%s' % (m.group(1), m.group(2))


def version_line(text, version):
    rx = re.compile(r'(?<![\w.])%s(?![\w]|\.\d)' % re.escape(version))
    for i, l in enumerate(text.split(NL), 1):
        if rx.search(l):
            return i
    return None


def title_of(text):
    for l in text.split(NL):
        if l.startswith('# '):
            return l[2:].strip()
    return None


def joined(lines, a, b):
    return ' '.join(l.strip() for l in lines[a - 1:b] if l.strip())


# ================================================================================ (4)(e) REGISTRY
def b775_rows(reg):
    """{edition b775 wrote: (REGISTRY line of the row, ID)} from b775's row-update tables"""
    out = {}
    for l in reg.split(NL):
        c = cells(l)
        if len(c) == 7 and c[0].startswith('`REGISTRY.md:'):
            m = CE.PATH_RX.search(c[4])
            if m:
                out[m.group(1)] = (int(c[0].strip('`').split(':')[1]), c[1])
    return out


def reg_block(n, code, row_ln, rid, row_cells, text, ekeys):
    e = ED[code]
    ver = version_of(e['new'])
    tag = '<!-- b776 (R386)(4)(e) ROW UPDATE, %s, EDITION [%d] -->' % (DATE, n)
    L = [tag, '', '## Row update — %s (%s; b776, under the author\'s ruling `(R386)`(4)(e): the edition written beside its file; fold into its '
         'table at next hand edit)' % (DATE, rid), '',
         'Appended; **no row above is edited.** The edition is a new file beside its source; neither the source nor the file the row\'s File '
         'cell names is edited; the new cells are read from the edition\'s own head. Bank: relay `data/b776_editions.json`.', '',
         '| row | ID | File and Version cells as they stand | the source the edition is written from | the edition: version and file '
         '| the edition\'s title | the edition\'s version line |', '|:--|:--|:--|:--|:--|:--|:--|',
         '| `REGISTRY.md:%d` | %s | %s, %s | `%s` | %s (`%s`) | %s | `%s:%d` |' % (
             row_ln, rid, row_cells[2], row_cells[3], e['src'], ver, e['new'], title_of(text).replace('|', '\\|'), e['new'], version_line(text, ver)),
         '', ekeys, '', tag, '', '*Appended by b776. No row above is edited. Nothing deposits.*']
    return NL.join(L)


# ================================================================================ (7) THE ITEMS A KEY SERVES
def item_tags(k):
    if k['id'] in K1_SET:
        return ['[F22]']
    if k['id'] in K2_SET:
        return ['[F23]', '[F24]']
    if k['id'] in EXTRA_ITEMS:
        return EXTRA_ITEMS[k['id']]
    return sorted(set('[%s]' % m for m in re.findall(r'\[(F\d*)', k['item'])))


def item_head(T3, tag):
    for i, l in enumerate(T3, 1):
        if l.startswith(tag + ' '):
            return i
    for i, l in enumerate(T3, 1):
        if l.startswith('---- ') and tag in l:
            return i
    return None


def served_lines(keys, T3):
    by = {}
    for k in keys:
        code = [c for c in CODES if ED[c]['src'] == k['paper']]
        for t in item_tags(k):
            by.setdefault(t, {}).setdefault(code[0], []).append((k['id'], k['at']))
    out = []
    for t in sorted(by, key=lambda x: (len(x), x)):
        parts = []
        for c in CODES:
            if c in by[t]:
                ks = by[t][c]
                parts.append('at `%s` (%s) by part 2\'s key%s %s' % (ED[c]['new'], version_of(ED[c]['new']), 's' if len(ks) > 1 else '',
                                                                      ', '.join('%s (:%d)' % (i, a) for i, a in ks)))
        tail = ''
        if t == '[F24]':
            tail = ' It is met there by [K2]; the two other papers it names take its fact item lines below.'
        elif t == '[F26]':
            tail = ' The three other papers it names take its fact item lines below.'
        elif t == '[F29]':
            tail = ' The epigraph is cut, by the author\'s mark (relay `data/b776_author_words_preseal.txt` :4).'
        elif t == '[F34]':
            tail = ' Thom\'s reference line alone, the body unchanged, by the author\'s mark (relay `data/b776_author_words_preseal.txt` :4).'
        out.append((t, 'A KEY SERVED AT AN EDITION, entered at b776 under `(R386)`(7): part 3\'s item %s (relay `data/b776_texts.txt` :%d) is served %s '
                    '(the papers\' %s).%s' % (t, item_head(T3, t), '; '.join(parts), EDS_COMMIT, tail)))
    return by, out


def fact_lines(T3):
    out = []
    for tag, targets in FACT_LINES:
        h, a, b = P3[tag]
        files = [ED[t]['new'] if t in ED else t for t in targets]
        what = ('THE NEXT EDITION OF %s' % files[0]) if len(files) == 1 else ('THE NEXT EDITIONS OF %s and %s' % (', '.join(files[:-1]), files[-1]))
        rng = (':%d' % a) if a == b else (':%d-:%d' % (a, b))
        out.append((tag, files, 'A FACT ITEM FOR %s, entered at b776 under `(R386)`(7), part 3\'s %s as written (relay `data/b776_texts.txt` %s): %s' % (
            what, tag, rng, joined(T3, a, b))))
    h, a, b = P3['[L1]']
    out.append(('[L1]', [], joined(T3, a, b)))
    return out


# ================================================================================ (4)(f) THE ITEMS AT A NEXT EDITION
def matched(OT, ER):
    h1, h2, he = {}, {}, {}
    for i, l in enumerate(OT, 1):
        if NE.search(l):
            w = [k for k, rx in M1 if re.search('(?i)' + rx, l)]
            if w:
                h1[i] = w
    for i, l in enumerate(OT, 1):
        if i not in h1 and NE.search(l):
            w = [k for k, rx in M2 if re.search('(?i)' + rx, l)]
            if w:
                h2[i] = w
    for i, l in enumerate(ER, 1):
        if NE.search(l):
            w = sorted(set(k for k, rx in M1 + M2 if re.search('(?i)' + rx, l)))
            if w:
                he[i] = w
    return h1, h2, he


# ### the papers' ledgers take an apostrophe where the relay's banks write a backtick: a backtick possessive left in a ledger line pairs with
# ### the line's code spans (the lesson of act`s, an odd count of backticks); the two shapes, a word's `s and a plural's s` before a space
APOS = (re.compile(r'(?<=[a-z0-9])`(?=s\b)'), re.compile(r'(?<=s)`(?= [a-z])'))
POSSESSIVE = re.compile(r'[a-z0-9]`s\b|[a-z]s` [a-z]')


def apos(s):
    for rx in APOS:
        s = rx.sub("'", s)
    return s


def carry_line(c):
    cid, srcs, papers, order, what = c
    what = apos(what)
    files = ['`%s`' % ED[p]['new'] for p in papers]
    fl = files[0] if len(files) == 1 else ', '.join(files[:-1]) + ' and ' + files[-1]
    where = '; '.join('%s :%d' % ('OPEN_TRAILS' if s == 'OT' else 'ERRATA.md', ln) for s, ln in srcs)
    if cid == 'C8':
        return ('AN ITEM NAMING EACH PAPER AT ITS NEXT EDITION, entered at b776 under `(R386)`(4)(f) with the editions %s (the papers\' %s): %s '
                '(%s).' % (fl, EDS_COMMIT, what, where))
    many = len(papers) > 1
    if order:
        return ('THE ORDER `%s` (its entry :%d) AT THE EDITIONS OF b776, under `(R386)`(4)(f): %s (%s). It names %s at %s next edition%s; no key of '
                'part 2 cites it, and the edition%s this act writes (%s, the papers\' %s) %s not read against it here. The order stands as the '
                'roster reads it, its trigger unchanged, and is carried to %s edition after this one.' % (
                    order[0], order[1], what, where, ', '.join(ED[p]['title'] for p in papers), 'each paper\'s' if many else 'its', '',
                    's' if many else '', fl, EDS_COMMIT, 'are' if many else 'is', 'each paper\'s' if many else 'the paper\'s'))
    return ('AN ITEM NAMING A PAPER AT ITS NEXT EDITION, entered at b776 under `(R386)`(4)(f): %s (%s). It names %s at %s next edition; no key '
            'of part 2 cites it, and the edition%s this act writes (%s, the papers\' %s) %s not read against it here. It is carried to %s '
            'edition after this one, where %s lines are read against the item.' % (
                what, where, ', '.join(ED[p]['title'] for p in papers), 'each paper\'s' if many else 'its', 's' if many else '', fl, EDS_COMMIT,
                'are' if many else 'is', 'each paper\'s' if many else 'the paper\'s', 'their' if many else 'its'))


# ================================================================================ (4)(h) ERRATA
def erratum(P4, rng, n):
    raw = P4[rng[0] - 1:rng[1]]
    if not raw[0].startswith('### E-‹date›-‹n› — '):
        die('PART 4`S ENTRY AT :%d DOES NOT OPEN WITH ITS HEADING' % rng[0])
    fill = lambda s: s.replace('‹date›', DATE).replace('‹n›', str(n))   # noqa: E731
    L = ['## ' + fill(raw[0])[4:]]
    for l in raw[1:]:
        if not l.startswith('**'):
            die('PART 4`S ENTRY AT :%d HOLDS A LINE THAT IS NO FIELD' % rng[0])
        L += ['', fill(l)]
    return NL.join(L)


def searches(b775_eds, phrases, exclude):
    out = []
    for p in b775_eds:
        if p == exclude:
            continue
        t = at_head(p) or ''
        for ph in phrases:
            ls = [i for i, l in enumerate(t.split(NL), 1) if ph in l]
            if ls:
                out.append((p, ph, ls))
    return out


# ================================================================================ (4)(g) FINDINGS
def findings_line():
    return ('**Dated addition (%s, b776, `(R386)`(4)(g)) — THE INTEGRATION LINES AT :16669 AND :16742 NAME THE CONTROL PAPER AT v0_2.** The '
            'INTEGRATION lines that close the entries at :16600 (b774, under `(R384)`) and :16673 (b775, under `(R385)`), at :16669 and :16742, '
            'name `phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_v0_2.md` as the keystone of the cluster The Epstein instance, where b775 wrote '
            'the control paper\'s edition v1.0, `phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_v1_0.md` (REGISTRY.md :1597), on 2026-12-02: '
            'b774\'s entry was written before that edition stood, b775\'s after it. Both entries are dated records and are not rewritten. From '
            'this act the entry\'s INTEGRATION line names the control paper at the edition REGISTRY\'s row 1.5c-24 and its row updates give '
            'at the record, and the standing suite\'s check 29 reads the same (relay `tools/b776_control_edition.py`, committed at %s, its '
            'planted control at `data/b776_check29.txt`).' % (DATE, CHECK29_COMMIT))


# ================================================================================ THE RUN
def run(mode):
    W, ctl = [], []

    def case(ok, words):
        ctl.append((bool(ok), words))

    # ### the parts and the editions
    for p, want in PARTS:
        case(sha(open(os.path.join(RELAY, p), 'rb').read()).startswith(want), 'the part %s at sha256 opening %s' % (p, want))
    T3 = rel('data/b776_texts.txt').split(NL)
    P4 = rel('data/b776_sources_frame.txt').split(NL)
    eds_bank = json.loads(rel('data/b776_editions.json'))
    rc, _o = git('merge-base', '--is-ancestor', EDS_COMMIT, 'HEAD')
    case(rc == 0, 'the editions` commit %s an ancestor of the papers` HEAD' % EDS_COMMIT)
    texts = {}
    for i, c in enumerate(CODES):
        t = at_head(ED[c]['new'])
        pb = eds_bank['papers'][i]
        texts[c] = t
        case(t is not None and pb['edition'] == ED[c]['new'] and pb['source'] == ED[c]['src'] and sha(t).startswith(pb['comp_sha'][:16]),
             '%s at HEAD, its sha256 the editions bank`s composition' % ED[c]['new'])
    head = {f: at_head(f) for f in LEDGERS}
    for f in LEDGERS:
        if head[f] is None or not head[f].endswith(NL):
            die('%s NOT READ AT HEAD, OR NOT ENDING WITH A NEWLINE' % f)

    # ### (4)(e) REGISTRY
    reg = head['REGISTRY.md']
    rows = b775_rows(reg)
    RL = reg.split(NL)
    blocks = []
    for n, c in enumerate(CODES, 1):
        if ED[c]['src'] not in rows:
            die('NO ROW UPDATE OF b775 NAMES %s' % ED[c]['src'])
        ln, rid = rows[ED[c]['src']]
        rc_ = cells(RL[ln - 1])
        if not rc_ or rc_[0] != rid or (ED[c]['rid'] and ED[c]['rid'] != rid):
            die('REGISTRY :%d IS NOT ROW %s' % (ln, rid))
        ED[c]['rid_read'], ED[c]['row_ln'] = rid, ln
        pb = eds_bank['papers'][n - 1]
        applied = sum(1 for r in pb['rows'] if r.get('verdict') == 'APPLIED')
        if pb['returned_d']:
            ek = ('**Keys of part 2 applied:** %d of %d; %s returned under `(R386)`(4)(d) and (5)(b) by the author\'s word on question 2 (relay '
                  '`data/b776_author_words_preseal.txt` :12); the edition\'s sha256 opens %s beside part 2\'s %s (relay `data/b776_editions.txt`).' % (
                      applied, pb['keys'], ', '.join(x if isinstance(x, str) else x[0] for x in pb['returned_d']), pb['comp_sha'][:16], pb['want_sha'][:16]))
        else:
            ek = ('**Keys of part 2 applied:** %d of %d; the edition at part 2\'s sha256, opening %s (relay `data/b776_keys.txt`, '
                  '`data/b776_editions.txt`).' % (applied, pb['keys'], pb['comp_sha'][:16]))
        blocks.append(reg_block(n, c, ln, rid, rc_, texts[c], ek))
    reg_new = reg + NL + (NL + NL).join(blocks) + NL
    case(CE.edition(reg) == 'phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_v1_0.md', 'check 29`s reader at HEAD: v1_0')
    case(CE.edition(reg_new) == ED['CTRL']['new'], 'check 29`s reader on the composed REGISTRY: %s' % ED['CTRL']['new'])
    plant_no_ctrl = reg + NL + (NL + NL).join(b for b, c in zip(blocks, CODES) if c != 'CTRL') + NL
    case(CE.edition(plant_no_ctrl) != ED['CTRL']['new'], 'PLANTED: the composed REGISTRY without the control paper`s block: check 29 reads no v1_1')

    # ### (7)
    _eds, _heads, keys, _left = KT.parse(rel('data/b776_keys.txt'))
    by, sl = served_lines(keys, T3)
    case(sorted(by, key=lambda x: (len(x), x)) == sorted(SERVED_WANTED, key=lambda x: (len(x), x)),
         'the items a key of part 2 serves: %d, the items (7) and part 3 read as served: %d' % (len(by), len(SERVED_WANTED)))
    case(all(item_head(T3, t) for t in by), 'each served item`s head read in part 3')
    for tag, (h, a, b) in P3.items():
        case(tag in T3[h - 1] and (a == h + 1 or T3[a - 2].strip() == ''), 'part 3`s %s at :%d, its words :%d-:%d' % (tag, h, a, b))
        case(T3[b].strip() == '', 'part 3`s %s ends at :%d before a blank line' % (tag, b))
    fl = fact_lines(T3)
    for f in [WSC, ENUMERA, CASE] + list(DAY1_SIX):
        case(at_head(f) is not None, '%s at HEAD' % f)
    rel775 = json.loads(rel('data/b775_lines.json'))['rows']
    case([rel775['P%d' % i]['edition'] for i in range(4, 10)] == list(DAY1_SIX), 'the six Day 1 companions` files those b775 wrote (P4-P9)')
    dispo40 = {}
    for t in ITEMS40:
        if t in by:
            dispo40[t] = 'served by part 2`s keys at %s' % ', '.join(ED[c]['new'] for c in CODES if c in by[t])
        elif t in NO_KEY:
            dispo40[t] = NO_KEY[t]
    case(len(dispo40) == 40 and all(dispo40.values()), 'the 40 items of part 3, one disposition each: %d' % len(dispo40))

    # ### (4)(f)
    OT, ER = head['OPEN_TRAILS.md'].split(NL), head['ERRATA.md'].split(NL)
    h1, h2, he = matched(OT, ER)
    got = set(('OT', i) for i in h1) | set(('OT', i) for i in h2) | set(('ER', i) for i in he)
    case(got == set(HAND), 'THE MATCHERS` YIELD equal to the hand reading: matcher 1 %d, matcher 2 %d, ERRATA %d ; hand %d%s' % (
        len(h1), len(h2), len(he), len(HAND), (' ; NOT READ ' + str(sorted(got - set(HAND))) + ' ; NOT YIELDED ' + str(sorted(set(HAND) - got))) if got != set(HAND) else ''))
    case(all(set(w) <= set(HAND[('OT', i)]) for i, w in list(h1.items()) + list(h2.items())) and all(set(w) <= set(HAND[('ER', i)]) for i, w in he.items()),
         'every paper a matcher reads on a line has its disposition in the hand reading')
    used = set(v for d in HAND.values() for v in d.values() if v.startswith('C') and v[1:].isdigit())
    case(used == set(c[0] for c in CARRY), 'every carried line used and none unused: %d' % len(CARRY))
    case(all(set(c[2]) == set(p for s in c[1] for p, v in HAND[s].items() if v == c[0]) for c in CARRY), 'each carried line names the papers its sources give it')
    case('OPEN_TRAILS :19517' in ' '.join(rel775['P11']['closing']) and 'OPEN_TRAILS :19735' in ' '.join(rel775['P12']['closing'])
         and 'corrected by the edition' in ER[1428], 'the three SERVED AT b775 readings in their banks (P11, P12, ERRATA :1429)')
    cl = [(c[0], carry_line(c)) for c in CARRY]

    # ### (4)(h)
    b775_eds = [rel775['P%d' % i]['edition'] for i in range(1, 19)]
    case(len(b775_eds) == 18 and ED['CTRL']['src'] in b775_eds and ED['APTS']['src'] in b775_eds, 'the eighteen editions b775 wrote, read from its lines bank')
    f1 = searches(b775_eds, E1_SEARCH, ED['CTRL']['src'])
    f2 = searches(b775_eds, E2_SEARCH, ED['APTS']['src'])
    w1 = searches([ED[c]['new'] for c in CODES], E1_SEARCH, ED['CTRL']['new'])
    w2 = searches([ED[c]['new'] for c in CODES], E2_SEARCH, ED['APTS']['new'])
    case(not re.search(r'(?m)^##+ E-%s-' % DATE, head['ERRATA.md']), 'no ERRATA entry dated %s at HEAD' % DATE)
    e1, e2 = erratum(P4, E1_LINES, 1), erratum(P4, E2_LINES, 2)
    er_new = head['ERRATA.md'] + NL + e1 + NL + NL + e2 + NL
    case(re.findall(r'(?m)^## E-%s-(\d+)\b' % DATE, er_new) == ['1', '2'], 'the composed ERRATA: E-%s-1 and -2, numbered as the ledger`s headings are read' % DATE)
    case('‹' not in e1 + e2 and '›' not in e1 + e2, 'no mark of part 4 left unfilled')

    # ### (4)(g)
    fd = findings_line()
    fi_new = head['FINDINGS.md'] + NL + fd + NL
    FL = head['FINDINGS.md'].split(NL)
    case(FL[16668].startswith('INTEGRATION:') and 'v0_2.md' in FL[16668] and FL[16741].startswith('INTEGRATION:') and 'v0_2.md' in FL[16741]
         and FL[16599].startswith('## ') and '(R384)' in FL[16599] and FL[16672].startswith('## ') and '(R385)' in FL[16672],
         'FINDINGS :16669 and :16742 the INTEGRATION lines naming v0_2, closing the entries at :16600 (R384) and :16673 (R385)')

    # ### OPEN_TRAILS composed
    n_ot = len(head['OPEN_TRAILS.md'].split(NL)) - 1
    ot_head = ('**Dated head, %s, b776, `(R386)`(4)(f) and (7), with the eight editions of (4) (the papers\' %s): its lines for OPEN_TRAILS**, '
               'appended at the end of the file (its last line :%d), so that no line before them moves: each item of part 3 a key of part 2 '
               'serves, one line naming the edition and the key (relay `data/b776_texts.txt`, `data/b776_keys.txt`); the fact item lines of '
               '[F24] to [F28] and the line [L1], in part 3\'s words; and each order or fact item naming one of the eight papers at its next '
               'edition that no key of part 2 cites, one line carrying it (relay `data/b776_ledgers.txt`).' % (DATE, EDS_COMMIT, n_ot))
    ot_lines = [ot_head] + [x for _t, x in sl] + [x for _t, _f, x in fl] + [x for _c, x in cl]
    ot_new = head['OPEN_TRAILS.md'] + NL + (NL + NL).join(ot_lines) + NL
    added_ot = (NL + NL).join(ot_lines)
    new_names = set(O.NAME.findall(added_ot)) - set(O.NAME.findall(head['OPEN_TRAILS.md']))
    case(not new_names, 'no order name new to OPEN_TRAILS in the added lines%s' % ((' ; NEW ' + ' '.join(sorted(new_names))) if new_names else ''))
    r0 = dict(O.read(head['OPEN_TRAILS.md'].split(NL)))
    r1 = dict(O.read(ot_new.split(NL)))
    s0 = {n: (o['status'], o['decided_at'], o['entry']) for n, o in r0.items()}
    s1 = {n: (o['status'], o['decided_at'], o['entry']) for n, o in r1.items()}
    op0, op1 = sum(1 for v in s0.values() if v[0] == 'OPEN'), sum(1 for v in s1.values() if v[0] == 'OPEN')
    case(s0 == s1 and len(s0) == 248 and op0 == 78, 'THE ROSTER: %d orders, %d open at HEAD ; %d, %d on the composed file, each status and deciding line unchanged' % (
        len(s0), op0, len(s1), op1))
    plant = ot_new + NL + 'A planted line: `W-ORD-SIGN-SECTORS` CARRIED again.' + NL
    sp = {n: (o['status'], o['decided_at'], o['entry']) for n, o in O.read(plant.split(NL))}
    case(sp != s1, 'PLANTED: a line with a capital entry word beside an order moves its deciding line, and the control reads it')
    plant2 = ot_new + NL + 'A planted line naming `W-ORD-B776-PLANTED-NAME`.' + NL
    case(len(dict(O.read(plant2.split(NL)))) == 249, 'PLANTED: a new order name in an added line raises the roster to 249')
    for c in CARRY:
        if c[3]:
            o = r0.get(c[3][0])
            case(o is not None and o['status'] == 'OPEN' and o['entry'] == c[3][1], 'the carried order %s OPEN at its entry :%s in the roster (the hand gives :%d)' % (
                c[3][0], o['entry'] if o else 'ABSENT', c[3][1]))
    plant3 = 'A planted line: b613`s item, in `(R386)`(4)(f).'
    case(plant3.count('`') % 2 == 1 and apos(plant3).count('`') % 2 == 0 and not POSSESSIVE.search(apos(plant3)),
         'PLANTED: a backtick possessive beside a code span reads odd, and the repair reads it even')

    # ### the ledgers: prefix, identifiers, rows
    new = {'REGISTRY.md': reg_new, 'OPEN_TRAILS.md': ot_new, 'ERRATA.md': er_new, 'FINDINGS.md': fi_new}
    I = KT.ids()
    for f in LEDGERS:
        case(new[f].encode('utf-8').startswith(head[f].encode('utf-8')), '%s: its HEAD bytes a prefix of the composed bytes (%d -> %d)' % (
            f, len(head[f].encode('utf-8')), len(new[f].encode('utf-8'))))
        a0, a1 = KT.idvec(head[f], I), KT.idvec(new[f], I)
        case(a0 == a1, '%s: identifiers not risen %s -> %s' % (f, a0, a1))
        odd = [i for i, l in enumerate(new[f][len(head[f]):].split(NL), 1) if l.count('`') % 2]
        case(not odd, '%s: every added line carries its backticks in pairs%s' % (f, (' ; ODD AT ADDED LINES ' + str(odd)) if odd else ''))
        pz = POSSESSIVE.findall(new[f][len(head[f]):])
        case(not pz, '%s: no backtick possessive in the added lines%s' % (f, (' ; ' + str(pz[:6])) if pz else ''))
        rf = RI.refusals(head[f], new[f])
        case(not rf, '%s: no ledger row whose ID the file already holds (tools/standing/rowid.py)%s' % (f, (' ; ' + str(rf)) if rf else ''))
    named = set(re.findall(r'`((?:day1|phase1\.5|phase2)/[^`\s]+\.md)`', '\n'.join(new[f][len(head[f]):] for f in LEDGERS)))
    named |= set(re.findall(r'(?:OF|EDITIONS OF) ((?:day1|phase1\.5|phase2)/\S+?\.md)', added_ot))
    case(all(at_head(p) is not None for p in named), 'every paper file the added lines name stands at HEAD: %d' % len(named))

    # ### the record
    good = sum(1 for ok, _w in ctl if ok)
    W += ['b776 -- (R386)(4)(e) TO (h) AND (7): THE LEDGERS` LINES FOR THE EIGHT EDITIONS, by tools/b776_ledgers.py %s (%s); the papers` HEAD %s' % (
        mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), git('rev-parse', '--short=8', 'HEAD')[1].decode().strip()), '',
        '### No line of a paper printed. Each ledger appended at its end, its HEAD bytes a prefix of its new bytes. The words of (4)(f)`s',
        '### carried lines and dispositions are the seat`s, from its hand reading of each line the matchers yield, each open to the author`s strike.',
        '### THE MATCHERS` LINEAGE: version 1, "next edition" with a paper`s file stem or title; version 2, the papers` other names (the',
        '### monograph, One Page, the criterion paper, the Epstein control) on the lines version 1 left; ERRATA`s lines read by both.', '',
        '## (4)(e) THE REGISTRY BLOCKS, ONE PER EDITION']
    for c in CODES:
        W.append('  [%s] REGISTRY :%d %s -> %s (%s)' % (c, ED[c]['row_ln'], ED[c]['rid_read'], ED[c]['new'], version_of(ED[c]['new'])))
    W += ['', '## (4)(f) THE ORDERS AND FACT ITEMS NAMING A PAPER AT ITS NEXT EDITION, BY PAPER (matcher 1 %d, matcher 2 %d, ERRATA %d lines)' % (
        len(h1), len(h2), len(he))]
    nf = {}
    for c in CODES:
        W.append('  %s (%s):' % (ED[c]['title'], ED[c]['new']))
        for s in sorted(HAND):
            if c in HAND[s]:
                v = HAND[s][c]
                nf[c] = nf.get(c, 0) + 1
                W.append('    %s :%d -- %s' % ('OPEN_TRAILS' if s[0] == 'OT' else 'ERRATA.md', s[1], ('CARRIED BY ONE LINE (%s)' % v) if v in used else v))
    W += ['', '## (7) THE ITEMS OF PART 3, ONE DISPOSITION EACH (40, and the sets [K1] [K2])']
    W += ['  %-6s %s' % (t, dispo40[t]) for t in ITEMS40]
    W += ['  [K1]   the keys L13.1, L28.1, L40.1, L42.1 and K1-REF at %s, serving [F22]' % ED['ARITY']['new'],
          '  [K2]   the keys L127.1, L127.2 and K2-REF at %s, serving [F23] and [F24]' % ED['IB']['new']]
    W += ['', '## (4)(h) THE SEARCHES BEFORE EACH ERRATA ENTRY, IN THE OTHER EDITIONS b775 WROTE (and, apart, in this act`s eight)']
    W.append('  [E1] "1.1339" in b775`s 17 other editions: %s' % ('; '.join('%s :%s' % (p, ','.join(map(str, ls))) for p, _ph, ls in f1) or 'NONE FOUND'))
    W.append('  [E2] four phrases in b775`s 17 other editions: %s' % ('; '.join('%s "%s" :%s' % (p, ph, ','.join(map(str, ls))) for p, ph, ls in f2) or 'NONE FOUND'))
    W.append('  apart, [E1] in this act`s 7 other editions: %s' % ('; '.join('%s :%s' % (p, ','.join(map(str, ls))) for p, _ph, ls in w1) or 'NONE FOUND'))
    W.append('  apart, [E2] in this act`s 7 other editions: %s' % ('; '.join('%s "%s" :%s' % (p, ph, ','.join(map(str, ls))) for p, ph, ls in w2) or 'NONE FOUND'))
    W.append('  the entries: E-%s-1 (part 4 :%d-:%d, the control paper) and E-%s-2 (part 4 :%d-:%d, A Place to Stand)' % (DATE, E1_LINES[0], E1_LINES[1], DATE, E2_LINES[0], E2_LINES[1]))
    W += ['', '## (4)(g) FINDINGS: one dated line at the end; check 29`s reader on the composed REGISTRY reads %s' % CE.edition(reg_new)]
    W += ['', '## THE LINES ADDED: REGISTRY %d ; OPEN_TRAILS %d (the head 1, served 32, fact items 13, [L1] 1, carried %d) ; ERRATA 2 entries ; FINDINGS 1' % (
        len(blocks), len(ot_lines), len(cl))]
    W += ['', '## THE CONTROLS'] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    verdict = ('### ### **LEDGERS: REGISTRY BLOCKS 8 ; OPEN_TRAILS LINES %d (SERVED %d, FACT ITEMS %d, [L1] 1, CARRIED %d) ; (4)(f) SOURCES %d ; ERRATA 2 ; '
               'FINDINGS 1 ; CHECK 29 READS %s ; THE ROSTER %d, OPEN %d, UNCHANGED ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
                   len(ot_lines), len(sl), len(fl) - 1, len(cl), len(HAND), version_of(CE.edition(reg_new)), len(s1), op1, good, len(ctl),
                   'WRITTEN' if mode == 'write' else 'DRY'))
    W += ['', verdict]
    print(NL.join(W))
    if mode == 'dry' and '--lines' in sys.argv:
        print('\n## THE ADDED TEXT, LEDGER BY LEDGER')
        for f in LEDGERS:
            print('==== %s' % f)
            print(new[f][len(head[f]):])
    if good != len(ctl):
        die('A CONTROL NOT AS WANTED')
    if mode != 'write':
        return 0
    for f in LEDGERS:
        p = os.path.join(K.PP, f)
        if open(p, 'rb').read() != head[f].encode('utf-8'):
            die('THE WORKING FILE %s IS NOT ITS HEAD BLOB' % f)
    for f in LEDGERS:
        with open(os.path.join(K.PP, f), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(new[f])
    back = {f: open(os.path.join(K.PP, f), 'rb').read() == new[f].encode('utf-8') for f in LEDGERS}
    print('READ BACK: ' + ' ; '.join('%s %s' % (f, 'EQUAL' if back[f] else 'DIFFERS') for f in LEDGERS))
    if not all(back.values()):
        sys.exit('### A LEDGER READ BACK DIFFERS')
    J = dict(act=ACT, at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), pp_head=git('rev-parse', 'HEAD')[1].decode().strip(),
             ledgers={f: dict(old_bytes=len(head[f].encode('utf-8')), new_bytes=len(new[f].encode('utf-8')), sha=sha(new[f])) for f in LEDGERS},
             registry=[dict(code=c, row=ED[c]['row_ln'], id=ED[c]['rid_read'], edition=ED[c]['new']) for c in CODES],
             served={t: {c: by[t][c] for c in by[t]} for t in by}, items40=dispo40, hand={'%s:%d' % s: HAND[s] for s in sorted(HAND)},
             carried=[dict(id=c[0], sources=['%s:%d' % s for s in c[1]], papers=list(c[2])) for c in CARRY],
             searches=dict(e1=f1, e2=f2, e1_b776=w1, e2_b776=w2), errata=['E-%s-1' % DATE, 'E-%s-2' % DATE], check29=CE.edition(reg_new),
             roster=dict(orders=len(s1), open=op1), controls=[dict(ok=ok, words=w) for ok, w in ctl], verdict=verdict)
    with open(BANK_TXT, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(NL.join(W) + NL)
    with open(BANK_JSON, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(json.dumps(J, ensure_ascii=False, indent=1) + NL)
    print('written REGISTRY.md OPEN_TRAILS.md ERRATA.md FINDINGS.md in the papers` working copy ; data/b776_ledgers.txt ; data/b776_ledgers.json')
    return 0


def main(argv):
    if argv[:1] == ['dry']:
        return run('dry')
    if argv[:1] == ['write']:
        return run('write')
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
