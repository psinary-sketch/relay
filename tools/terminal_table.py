# -*- coding: utf-8 -*-
"""terminal_table.py -- (R107) K0. ### **THE TERMINAL TABLE, GENERATED.**

### ### **AN INSTRUMENT OUTPUT, NOT A TRACKING DOCUMENT.** ### (R107): regenerated at every close
### by the closing suite, filed under `relay/data`, cited by keystones as a bank, ### **AND NO PROSE
### LIVES IN IT.**
###
### ### **IT CONFERS NO GRADE AND MOVES NONE.** ### Every grade is READ from a ledger cell and
### carried with the act and line that wrote it. ### Where two cells grade one name differently the
### row records `CONFLICT` and quotes BOTH ### **WITHOUT CHOOSING** -- a table that resolves a
### disagreement has conferred a grade.
###
### ### **EVERY REPOSITORY IS READ AS COMMITTED BLOBS THROUGH `git show`, NEVER THROUGH THE WORKING
### ### TREE.** ### A dirty working file is not what a pin cites.
###
### This module is SHARED and not act-stemmed, because (R107) has the closing suite re-run it.
###
### ### **THE SYNONYM MAP (b554, the author`s ruling (R164)(2)(a)), APPLIED BEFORE THE CONFLICT TEST:**
###     ENCODES-CONCLUSION            -> ENCODES
###     ENCODES-CONCLUSION-or-SHELL   -> ENCODES      (this tool`s compound string `ENCODES-CONCLUSION \\ SHELL`)
###     INTERFACES-on-named-premise   -> INTERFACES   (the grade pattern already reads the word INTERFACES alone)
###     INTERFACES-on-false-premise   -> INTERFACES   (b565, (R175)(4): the grade axis; the tier, T2, is not a grade)
### A terminal whose cells carry one grade string keeps that string; cells whose mapped grades agree read the
### mapped grade; CONFLICT only where the mapped grades still differ.
"""
import io
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
D = os.path.join(ROOT, 'data')
DRIVE = os.path.join('D:', os.sep)
PP = os.path.join(DRIVE, 'MY-DOwnloads', 'PLACE-papers')
SIDE = os.path.join(DRIVE, 'SIDE-global-section')
NL = chr(10)
L = []

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

# ### ### **THE MATCHER IS b378's, IMPORTED AND NOT COPIED.** ### b435: a cure in one tool is not a
# ### guard; a matcher COPIED is a matcher that drifts from the fixtures that prove it.
import b378_terminals as B378          # noqa: E402

GRADES = ('DERIVES', 'INTERFACES', 'SHELL', 'ENCODES-CONCLUSION', 'ENCODES')
# ### **THE LONGER NAME FIRST**, or `ENCODES` swallows every `ENCODES-CONCLUSION`.
GRADE_RE = re.compile(r'\b(DERIVES|INTERFACES|SHELL|ENCODES-CONCLUSION|ENCODES)\b')
# ### ### **b636, (R246)(2)(ii): THE TWO NAME PATTERNS READ LEAN IDENTIFIERS AS LEAN DOES.** ### The ASCII classes stopped at the first
# ### character outside them (\u211d, \u2080, \u2081) and cut thirteen printed names to their heads (relay data/b635_phantom_names.txt). ID_FIRST is
# ### Lean's isIdFirst (ASCII letters, `_`, isLetterLike: Greek but \u03bb \u03a0 \u03a3, Coptic, polytonic Greek, the letter-like block \u2100-\u214f with \u211d,
# ### the mathematical alphanumerics \ud835\udc9c-\ud835\udd9f); ID_REST is Lean's isIdRest (those, digits, `'`, `!`, `?`, and isSubScriptAlnum: \u2080-\u2089, \u2090-\u209c,
# ### \u1d62-\u1d6a, \u2c7c). Each pattern keeps its shape; only its classes widen. tools/test_name_patterns_b636.py is its test.
ID_FIRST = ('A-Za-z_\u03b1-\u03ba\u03bc-\u03c9\u0391-\u039f\u03a1\u03a2\u03a4-\u03a9\u03ca-\u03fb\u1f00-\u1ffe\u2100-\u214f'
            '\U0001d49c-\U0001d59f')
ID_REST = ID_FIRST + "0-9'!?\u2080-\u2089\u2090-\u209c\u1d62-\u1d6a\u2c7c"
NAME_RE = re.compile('`([%s][%s]*(?:\\.[%s][%s]*)*)`' % (ID_FIRST, ID_REST, ID_FIRST, ID_REST))
PRINT_SRC = re.compile("^[ \\t]*#print[ \\t]+axioms[ \\t]+([%s][%s.\u2019]*)" % (ID_FIRST, ID_REST),
                       re.M)
# ### the captured-stdout dialect: `'Name' does not depend on any axioms`
# ###                          or `'Name' depends on axioms: [propext, ...]`
PRINT_OUT = re.compile(r"^'([A-Za-z_][A-Za-z0-9_.]*)'[ \t]+(does not depend on any axioms"
                       r"|depends on axioms:.*)$", re.M)
ARTEFACT = re.compile(r'(?:^|/)(AxiomCheck[^/]*\.lean|PrintAxioms[^/]*\.lean|'
                      r'[^/]*AxiomCheck[^/]*\.lean|AXIOM_PRINTS[^/]*\.txt)$')
ACT_RE = re.compile(r'\bb(\d{2,4})\b')


def rec(s=''):
    L.append(s)
    print(s)


def read(p):
    try:
        with open(p, 'rb') as fh:
            return fh.read().decode('utf-8', 'replace').replace(chr(13), '')
    except Exception:
        return ''


def git(repo, *a):
    return subprocess.run(['git', '-C', repo] + list(a), capture_output=True,
                          text=True, encoding='utf-8', errors='replace')


def gs(repo, *a):
    return git(repo, *a).stdout.replace(chr(13), '').strip()


# ### ### **THE TREE IS FETCHED ONCE PER (repo, ref) AND HELD.** ### The first version called
# ### `git show` per file per name: 44 repositories x ~700 ledger names x hundreds of files is
# ### hundreds of thousands of processes, and it did not finish. ### **A CORRECT INSTRUMENT THAT
# ### ### CANNOT COMPLETE IS NOT AN INSTRUMENT**, so the whole tree comes back in ONE `git archive`
# ### and every later read is a dictionary lookup. ### The bytes are still THE COMMITTED BYTES --
# ### the working tree is never consulted.
_TREE = {}


def tree(repo, ref):
    key = (repo, ref)
    if key in _TREE:
        return _TREE[key]
    import tarfile
    import io as _io
    out = {}
    r = subprocess.run(['git', '-C', repo, 'archive', '--format=tar', ref],
                       capture_output=True)
    if r.returncode == 0:
        try:
            with tarfile.open(fileobj=_io.BytesIO(r.stdout)) as tf:
                for m in tf.getmembers():
                    if not m.isfile():
                        continue
                    if not (m.name.endswith('.lean') or m.name.endswith('.txt')
                            or m.name.endswith('.md')):
                        continue
                    if m.size > 4000000:
                        continue
                    f = tf.extractfile(m)
                    if f is not None:
                        out[m.name] = f.read().decode('utf-8', 'replace').replace(chr(13), '')
        except Exception:
            out = {}
    _TREE[key] = out
    return out


def blob(repo, ref, path):
    """### ### **THE FILE AS COMMITTED AT A REF.** ### Never the working tree."""
    return tree(repo, ref).get(path)


def kernels():
    """### ### **THE ROSTER, ON DISK.** ### b378's predicate, and BOTH figures printed."""
    named = sorted(n for n in os.listdir(DRIVE) if n.startswith('SIDE-'))
    withgit = [(n, os.path.join(DRIVE, n)) for n in named
               if os.path.isdir(os.path.join(DRIVE, n, '.git'))]
    return named, withgit


# =====================================================================================================
# ### THE LEDGERS
# =====================================================================================================
SUPERSEDE_RE = re.compile(r'SUPERSEDES row (\d+):')
CORR_LABEL = 'SIDE-global-section/CORRESPONDENCE.md'


def corr_row_lines():
    """### row number -> its line in SIDE-global-section`s CORRESPONDENCE.md."""
    out = {}
    for i, ln in enumerate(read(os.path.join(SIDE, 'CORRESPONDENCE.md')).split(NL), 1):
        m = re.match(r'^\|\s*(\d+)\s*\|', ln)
        if m:
            out[int(m.group(1))] = i
    return out


def supersede(cells):
    """### ### **THE SUPERSESSION RULE (b553, the author`s ruling (R163)(1)).** ### The ledger admits appends and no edits, so a
    ### correction could not clear a CONFLICT under the distinct-grades rule. ### A CORRESPONDENCE.md grade cell reading
    ### `SUPERSEDES row N: <grade>` removes, for the terminal it names, every grade cell read from row N`s line of that ledger;
    ### the superseding cell stays and so carries the grade. ### Every other cell is read as before."""
    rows = [int(m.group(1)) for c in cells if c['ledger'] == CORR_LABEL for m in [SUPERSEDE_RE.search(c.get('quote') or '')] if m]
    if not rows:
        return cells
    lines = corr_row_lines()
    gone = set(lines[n] for n in rows if n in lines)
    return [c for c in cells if not (c['ledger'] == CORR_LABEL and c['line'] in gone)]


def sort_corr_by_row(cells, lines=None):
    """### ### **THE ROW-SORT (b570, the author`s ruling (R180)(2)(i)).** ### *Rows keep the numbers of their writing; the
    ### regeneration sorts by number; no row renumbered.* ### A name`s grade cells read from CORRESPONDENCE are put in the
    ### order of their ROW NUMBERS, in the places the CORRESPONDENCE cells held, before the act:line cell is chosen; every other
    ### cell keeps its place. b569`s rows were written 414, 415, 416, 418, 419, 417 (its defect (i)); the file is not edited."""
    lines = corr_row_lines() if lines is None else lines
    num = {v: k for k, v in lines.items()}
    idx = [i for i, c in enumerate(cells) if c['ledger'] == CORR_LABEL]
    if len(idx) < 2:
        return cells
    srt = sorted((cells[i] for i in idx), key=lambda c: (num.get(c['line'], 10 ** 9), c['line']))
    out = list(cells)
    for i, c in zip(idx, srt):
        out[i] = c
    return out


TRAIL_SUP_RE = re.compile(r'SUPERSEDES OPEN_TRAILS :(\d+) for `?([A-Za-z_][A-Za-z0-9_.]*)`?:')
TRAIL_LABEL = 'PLACE-papers/OPEN_TRAILS.md'
_TRAIL_DIRECTIVES = []


def trail_directives():
    """### every `SUPERSEDES OPEN_TRAILS :N for <terminal>:` line in the ledgers, as (N, terminal, the ledger carrying it)."""
    if not _TRAIL_DIRECTIVES:
        for label, path in ledger_files():
            for m in TRAIL_SUP_RE.finditer(read(path) or ''):
                _TRAIL_DIRECTIVES.append((int(m.group(1)), m.group(2), label))
        _TRAIL_DIRECTIVES.append(None)      # ### read once, even when there are none
    return [d for d in _TRAIL_DIRECTIVES if d]


def supersede_trail(cells, name):
    """### ### **THE TRAIL-LINE FORM (b554, the author`s ruling (R164)(2)(b)).** ### A ledger line carrying
    ### `SUPERSEDES OPEN_TRAILS :N for <terminal>:` removes, for that terminal alone (its short or its qualified name), every
    ### grade cell read from OPEN_TRAILS.md`s line N. ### The line itself carries no grade word, so it adds no cell."""
    gone = set(n for n, t, _ in trail_directives() if name == t or name.endswith('.' + t) or t.endswith('.' + name))
    if not gone:
        return cells
    return [c for c in cells if not (c['ledger'] == TRAIL_LABEL and c['line'] in gone)]


FIND_SUP_RE = re.compile(r'SUPERSEDES FINDINGS :(\d+) for `?([A-Za-z_][A-Za-z0-9_.]*)`?:')
FIND_LABEL = 'PLACE-papers/FINDINGS.md'
_FIND_DIRECTIVES = []


def find_directives():
    """### every `SUPERSEDES FINDINGS :N for <terminal>:` line in the ledgers, as (N, terminal, the ledger carrying it, its line)."""
    if not _FIND_DIRECTIVES:
        for label, path in ledger_files():
            text = read(path) or ''
            for m in FIND_SUP_RE.finditer(text):
                _FIND_DIRECTIVES.append((int(m.group(1)), m.group(2), label, text.count(NL, 0, m.start()) + 1))
        _FIND_DIRECTIVES.append(None)       # ### read once, even when there are none
    return [d for d in _FIND_DIRECTIVES if d]


def supersede_findings(cells, name):
    """### ### **THE FINDINGS-LINE FORM (b563, the author`s ruling (R173)(3)).** ### A ledger line carrying
    ### `SUPERSEDES FINDINGS :N for <terminal>: <grade>` removes, for that terminal alone (its short or its qualified name),
    ### every grade cell read from FINDINGS.md`s line N. ### The directive line adds no cell for that terminal: its grade
    ### text is the author`s words, printed in the run`s header, not a table cell -- as the trail-line form adds none."""
    ds = [d for d in find_directives() if name == d[1] or name.endswith('.' + d[1]) or d[1].endswith('.' + name)]
    if not ds:
        return cells
    gone = set(d[0] for d in ds)
    own = set((d[2], d[3]) for d in ds)
    return [c for c in cells if not ((c['ledger'] == FIND_LABEL and c['line'] in gone) or (c['ledger'], c['line']) in own)]


FACES_SUP_RE = re.compile(r'SUPERSEDES FACES_LEDGER :(\d+) for `?([A-Za-z_][A-Za-z0-9_.]*)`?:')
FACES_LABEL = 'PLACE-papers/FACES_LEDGER.md'
_FACES_DIRECTIVES = []
_FACES_HIT = set()


class FacesRefusal(Exception):
    """### a FACES_LEDGER-form directive whose cited line holds no grade cell for its terminal: the regeneration refuses."""


def faces_directives():
    """### every `SUPERSEDES FACES_LEDGER :N for <terminal>:` line in the ledgers, as (N, terminal, the ledger carrying it, its line)."""
    if not _FACES_DIRECTIVES:
        for label, path in ledger_files():
            text = read(path) or ''
            for m in FACES_SUP_RE.finditer(text):
                _FACES_DIRECTIVES.append((int(m.group(1)), m.group(2), label, text.count(NL, 0, m.start()) + 1))
        _FACES_DIRECTIVES.append(None)      # ### read once, even when there are none
    return [d for d in _FACES_DIRECTIVES if d]


def supersede_faces(cells, name, directives=None):
    """### ### **THE FACES_LEDGER-LINE FORM (b571, the author`s ruling (R181)(2)).** ### A ledger line carrying
    ### `SUPERSEDES FACES_LEDGER :N for <terminal>: <grade>` removes, for that terminal alone (its short or its qualified name),
    ### every grade cell read from FACES_LEDGER.md`s line N. ### The directive line adds no cell for that terminal: its grade
    ### text is the author`s words, printed in the run`s header, as the FINDINGS form`s is. ### A directive that removes no
    ### cell is recorded as not hit; `faces_refusals` names it and `build` REFUSES before anything is written."""
    ds = [d for d in (faces_directives() if directives is None else directives)
          if name == d[1] or name.endswith('.' + d[1]) or d[1].endswith('.' + name)]
    if not ds:
        return cells
    out = list(cells)
    for d in ds:
        hit = [c for c in out if c['ledger'] == FACES_LABEL and c['line'] == d[0]]
        if hit:
            _FACES_HIT.add(d)
        own = (d[2], d[3])
        out = [c for c in out if c not in hit and (c['ledger'], c['line']) != own]
    return out


def faces_refusals(directives=None):
    """### the directives that removed no cell: each cites a FACES_LEDGER line holding no grade cell for its terminal."""
    return [d for d in (faces_directives() if directives is None else directives) if d not in _FACES_HIT]

SYNONYMS = {'ENCODES-CONCLUSION': 'ENCODES',
            'ENCODES-CONCLUSION ' + chr(92) + ' SHELL': 'ENCODES',
            'INTERFACES-on-named-premise': 'INTERFACES',
            'INTERFACES-on-false-premise': 'INTERFACES'}   # ### b565, the author`s ruling (R175)(4): the grade axis


def synonym(grade):
    """### ### **THE SYNONYM MAP (b554, the author`s ruling (R164)(2)(a)).** ### One verdict in two vocabularies is one
    ### verdict: the map is applied before the conflict test and nowhere else."""
    return SYNONYMS.get(grade, grade)


# ### b630, (R240)(3) and the author's answer before b630's seal (relay data/b630_author_answers.txt, prompt 1): THE PROVENANCE COLUMN.
# ### A row graded by ledger cells reads `cell`. A row absent from the table at relay RULE_BASELINE and carrying no cell takes the
# ### shared E0 rule's reading of its statement as this table prints it -- a theorem by its header, a definition DEF -- and reads
# ### `rule`. Every other row reads `none` and keeps UNGRADED: the rule's readings of those rows are banked by the act, not applied.
# ### A row graded by cells whose rule reading differs is printed, as b625's 33 were. No grade name is minted.
# ### b632, (R242)(3) and the author's answer before b632's seal (relay data/b632_author_answers.txt, prompt 1), W-ORD-TABLE-RULE-GRADES
# ### after its second reader agreed on 58 of 60: THE BASELINE CONDITION RETIRED. Every row no ledger cell grades and whose statement the
# ### rule reads takes the rule's reading and reads `rule`, wherever it entered the table; a row with neither reads `none`. RULE_BASELINE
# ### and baseline_keys stay, read by the build's halt and by the b630 test, and no longer decide a grade.
RULE_BASELINE = '75227e9c'
_DECL_KW = re.compile(r'^\s*(?:@\[[^\]]*\]\s*)*(?:(?:private|protected|noncomputable|nonrec|partial|unsafe)\s+)*'
                      r'(theorem|lemma|def|abbrev|instance|structure|class|inductive)\b\s*')


def rule_reading(statement, name):
    """### RETURN (kind, grade): kind 'theorem' or 'def'; the shared E0 rule's grade of the statement's header (the text after the
    ### declared name), DEF for a definition; (None, None) where no statement is read or its keyword is none of these."""
    import e0_rule as E0
    m = _DECL_KW.match(statement or '')
    if not m:
        return None, None
    if m.group(1) not in ('theorem', 'lemma'):
        return 'def', 'DEF'
    head = re.sub(r'^\S+', '', statement[m.end():], count=1)
    return 'theorem', E0.grade(' '.join(head.split()), 'theorem')[0]


def baseline_keys():
    """### the (repo, name) rows of the table at relay RULE_BASELINE, read by git; a row absent there is new to the table."""
    r = subprocess.run(['git', '-C', ROOT, 'show', '%s:data/terminal_table.json' % RULE_BASELINE], capture_output=True)
    if r.returncode != 0:
        return None
    return set((x['repo'], x['name']) for x in json.loads(r.stdout.decode('utf-8')).get('rows', []))


# ### ### **b635, (R245)(2)-(3) AND THE AUTHOR'S TWO ANSWERS BEFORE b635'S SEAL (relay data/b635_author_answers.txt): THE ELABORATED
# ### READING GRADES SIDE-explicit-formula.** A row of that kernel no ledger cell grades takes the shared rule's grade of its ELABORATED type
# ### (relay data/elab_types.txt, the reader's bank), the textual reading's where the reader has no type; its provenance reads `rule-elab`
# ### where the elaborated grade differs from the textual reading or the textual reading defers (a type_of% conclusion), else `rule`. A row
# ### of the kernel whose declaration the reader found in a module outside the kernel's own roots carries the mark `upstream` beside its
# ### grade. A name on the re-point map (relay data/table_repoint.json) is read under its new name; a name on the retire list (relay
# ### data/table_retire.json) is no row. Each entry of either file cites its source.
ELAB_KERNEL = 'SIDE-explicit-formula'
ELAB_TYPES = os.path.join(D, 'elab_types.txt')
RETIRE_FILE = os.path.join(D, 'table_retire.json')
REPOINT_FILE = os.path.join(D, 'table_repoint.json')
KERNEL_ROOTS = ('SIDEExplicitFormula', 'Zeta23', 'Lc', 'Hadamard', 'FunctionsOfOneComplexVariable')
# ### ### **b636, (R246)(4): THE ELABORATED READING EXTENDED TO SIDE-structural-error-correction.** Each kernel the reader has read has its
# ### types bank and its module roots; a row of such a kernel no ledger cell grades takes the rule's grade of its elaborated type, provenance
# ### `rule-elab` where the textual reading differs or defers, else `rule`, as for the explicit-formula kernel. Its bank is the reader's own
# ### at relay data/b636_elab_sec.txt (tools/b634_elab.py --kernel SIDE-structural-error-correction, at v0.2.2 = 6bf19ab).
ELAB_BANKS = {ELAB_KERNEL: ELAB_TYPES, 'SIDE-structural-error-correction': os.path.join(D, 'b636_elab_sec.txt')}
ELAB_ROOTS = {ELAB_KERNEL: KERNEL_ROOTS, 'SIDE-structural-error-correction': ('SIDEStructuralErrorCorrection',)}
_ELAB = {}


def elab_bank(path=None):
    """### the reader's bank read back: {name: dict(kind, binders=[(kind, name, type)], concl, module)}."""
    path = path or ELAB_TYPES
    if path in _ELAB:
        return _ELAB[path]
    out, cur = {}, None
    for l in (read(path) or '').replace(chr(13), '').split(NL):
        m = re.match(r'^DECL (\S+) KIND (\S+) HEADER \d+ TOTAL \d+$', l)
        if m:
            cur = out[m.group(1)] = dict(kind=m.group(2), binders=[], concl='', module=None)
            continue
        if cur is None:
            continue
        m = re.match(r'^MODULE (\S+) (\S+)$', l)
        m2 = re.match(r'^BINDER (explicit|implicit|strict-implicit|instance) (\S+) : (.*)$', l)
        if m:
            cur['module'] = m.group(2)
        elif m2:
            cur['binders'].append(m2.groups())
        elif l.startswith('CONCL '):
            cur['concl'] = l[6:]
        elif l == 'END':
            cur = None
    _ELAB[path] = out
    return out


def elab_reading(name, path=None):
    """### RETURN (grade, module) of a name the reader typed, its header rendered in the textual rule's syntax; None where it has no type."""
    import e0_rule as E0
    e = elab_bank(path).get(name)
    if e is None:
        return None
    parts = []
    for k, b, t in e['binders']:
        parts.append({'explicit': '(%s : %s)', 'implicit': '{%s : %s}', 'strict-implicit': '⦃%s : %s⦄'}.get(k, '[%s%s]') % ((b, t) if k != 'instance' else ('', t)))
    head = (' '.join(parts) + ' : ' + e['concl']).strip()
    return E0.grade(head, 'theorem' if e['kind'] == 'theorem' else 'def')[0], e['module']


def _jfile(p, key):
    try:
        return json.loads(read(p) or '{}').get(key) or []
    except ValueError:
        return []


def retire_set(path=None):
    return set((x['repo'], x['name']) for x in _jfile(path or RETIRE_FILE, 'retire'))


def repoint_map(path=None):
    return dict(((x['repo'], x['old']), x['new']) for x in _jfile(path or REPOINT_FILE, 'repoint'))


def repoint_and_retire(name, pop, rmap=None, rset=None):
    """### the population of repository `name` with each re-pointed name under its new name and each retired name gone: RETURN
    ### (pop, re-pointed [(old, new)], retired [names])."""
    rmap = repoint_map() if rmap is None else rmap
    rset = retire_set() if rset is None else rset
    moved, gone = [], []
    for old in sorted(list(pop)):
        new = rmap.get((name, old))
        if new and new != old:
            pop.setdefault(new, {}).update(pop.pop(old))
            moved.append((old, new))
    for n in sorted(list(pop)):
        if (name, n) in rset:
            pop.pop(n)
            gone.append(n)
    return pop, moved, gone


def provenance(rows, base, elab_path=None, elab_paths=None):
    """### mark every row cell, rule, rule-elab or none, grading the rule's rows; RETURN the cell rows whose rule reading differs.
    ### `elab_path` names the explicit-formula kernel's bank (b635); `elab_paths` maps any kernel of ELAB_BANKS to a bank (b636)."""
    differ = []
    for r in rows:
        kind, rr = rule_reading(r.get('statement'), r['name'])
        if r['repo'] in ELAB_BANKS:
            p = (elab_paths or {}).get(r['repo']) or (elab_path if r['repo'] == ELAB_KERNEL else None) or ELAB_BANKS[r['repo']]
            er = elab_reading(r['name'], p)
        else:
            er = None
        if er is not None and er[1] and er[1].split('.')[0] not in ELAB_ROOTS.get(r['repo'], KERNEL_ROOTS):
            r['mark'] = 'upstream'
        if r.get('grade_cells'):
            r['provenance'] = 'cell'
            if rr is not None and rr != 'DEFERRED' and r['grade'] != 'CONFLICT' and synonym(r['grade']) != rr:
                differ.append((r['repo'], r['name'], r['grade'], rr))
        elif er is not None:          # ### b635: the elaborated reading grades the kernel
            r['grade'] = er[0]
            r['provenance'] = 'rule-elab' if (rr is None or rr == 'DEFERRED' or rr != er[0]) else 'rule'
        elif rr is not None and rr != 'DEFERRED':          # ### b632: the 75227e9c condition retired -- every row no cell grades takes the rule
            r['grade'], r['provenance'] = rr, 'rule'
        else:
            r['provenance'] = 'none'
        if r['repo'] in ELAB_BANKS and er is None and r.get('statement_state') == 'UNRESOLVED':
            r['mark'] = 'upstream'          # ### b637: a declaration neither the generator's resolver nor the reader finds in the kernel
        if r.get('mark') == 'upstream':     # ### b637, (R247)(2): a kind and not a grade
            UPSTREAM.append((r['repo'], r['name'], r['grade'], r.get('provenance')))
            r['kind'] = 'upstream'
            r['grade'], r['provenance'] = '—', 'none'
    return differ


# ### ### **b637, (R247)(2) AND OPEN_TRAILS BENEATH :12955: UPSTREAM ROWS A KIND AND NOT A GRADE.** *A table row whose declaration lives
# ### outside every kernel (the five Mathlib names, riemannZeta₀ among them, and any row the upstream mark reaches) is a kind and not a
# ### terminal: its grade cell reads — with the kind upstream, its provenance none, and it is excluded from every grade count the census and
# ### the deposit bank print; the generator's counts re-read with the exclusion, printed before and after. The programme grades what its
# ### kernels state; Mathlib's theorems are cited, not graded.* Read here as: a row the upstream mark reaches (the reader found its
# ### declaration in a module outside the kernel's roots), and a row of a kernel the reader has read whose statement the generator's
# ### resolver finds in no file of the kernel and which the reader typed nowhere (the five Mathlib names of AxiomCheckKeiper.lean), takes
# ### the grade —, the kind `upstream` and the provenance none; its grade and provenance before the exclusion are kept in UPSTREAM and
# ### printed by the build beside the counts with the rows and without them.
UPSTREAM = []


def ledger_files():
    """### ### **EVERY LEDGER, INCLUDING THE ARCHIVE'S SPLIT LOOMS.** ### b494 found the 2026-07-26
    ### census in the archive, not the live loom: ### **A SPLIT MOVES A LEDGER, IT DOES NOT RETIRE
    ### IT**, and a reader that lists only the live files reads a truncated record."""
    out = []
    for n in ('REGISTRY.md', 'FINDINGS.md', 'VERIFICATION_LOOM.md', 'OPEN_TRAILS.md',
              'CASCADE_ANCHORS_CORRECTED.md', 'FACES_LEDGER.md'):
        p = os.path.join(PP, n)
        if os.path.exists(p):
            out.append(('PLACE-papers/' + n, p))
    out.append(('SIDE-global-section/CORRESPONDENCE.md', os.path.join(SIDE, 'CORRESPONDENCE.md')))
    arch = os.path.join(PP, 'archive')
    for dirpath, _, files in os.walk(arch):
        rel = os.path.relpath(dirpath, PP).replace(os.sep, '/')
        if any(rel == d or rel.startswith(d + '/') for d in RETIRED_DIRS):
            continue   # ### b707, (R317)(2) (b706's (i)): a retired paper's copy is not a ledger; its stale grade words stay out of the table
        for f in sorted(files):
            if f.endswith('.md'):
                p = os.path.join(dirpath, f)
                out.append(('PLACE-papers/' + os.path.relpath(p, PP).replace(os.sep, '/'), p))
    return out


# ### b707, (R317)(2): the directories under PLACE-papers/archive/ that hold RETIRED COPIES of papers (b706's (R316)(3) moved the seventeen
# ### unversioned partner copies here), excluded from the ledger walk by path; the 2026-08-24 ledger split stays in reach (a split moves a
# ### ledger, it does not retire it).
RETIRED_DIRS = ('archive/2026-10-22-b706-partner-copies',)


# ### ### **A MENTION IS NOT A GRADE CELL, AND THE FIRST MATCHER COULD NOT TELL THEM APART.**
# ### Version 1 took ANY LINE carrying a grade word and EVERY backticked name on it. ### These
# ### ledgers carry 2,000-character re-grade paragraphs that name a dozen keystones and use three
# ### grade words about DIFFERENT ones; version 1 paired every name with every grade on the line
# ### and reported ### **67 CONFLICTS**, of which the two read by hand were both artefacts --
# ### `identity_formation_bijection` "conflicting" because a paragraph mentioning it elsewhere
# ### says DERIVES about `CLASS_NUMBER_ANOMALY`.
# ### ### **BOTH YIELDS ARE PRINTED** (b381's lineage rule: never replace a matcher silently).
WINDOW = 120

# ### ### **b771, (R381)(4) [K34]: A GRADE THE LINE GIVES TO STATEMENTS IT SPEAKS OF IN WORDS IS NOT AN EARLIER NAME'S CELL.**
# ### b770's [D1] (OPEN_TRAILS :19607 at the papers' 9f0ebf1f) names the two new statements, then "its half at zeta being
# ### `rh_imp_h2_sign`, compiled at an earlier act. Each statement binds its premises and nothing else; its grade is INTERFACES on those
# ### named premises": v4 took INTERFACES, 95 characters on, as rh_imp_h2_sign's cell, and the regenerated table moved
# ### SIDEExplicitFormula.B321.rh_imp_h2_sign from DERIVES to CONFLICT; the statement and its proof did not change.
# ### ### **v5: A NAME STANDING IN AN EARLIER SENTENCE OF THE LINE THAN THE GRADE WORD IS NOT ITS CELL WHERE THE GRADE'S OWN SENTENCE
# ### ### OPENS ON STATEMENTS SPOKEN OF IN WORDS** (each, every, all, both, these, those or the, before statement(s), theorem(s),
# ### lemma(s) or declaration(s)) and names none by name: the line's grammar gives that grade to those statements. A name in the grade's
# ### own sentence, a name after the grade, and a table row's own cell read as v4 read them. The sentence's end is a full stop, `!` or `?`
# ### (closing marks after it allowed) before white space and a capital, a backtick, `*`, `[` or `(`, not after e.g., i.e., cf., vs. and
# ### the like. Measured before this edit against relay HEAD's committed table (scratch k34m.py, 04:41Z): v4 427 cells over 245 names,
# ### v5 426 over 245, the one cell apart [D1]'s, rows moved 0, added 0, gone 0. A plain same-sentence rule moved two other committed
# ### rows and dropped two (04:37Z), and a rule refusing every earlier sentence's name where the grade's sentence names none dropped
# ### test_1_substrate_steane's row (04:39Z); both discarded, their yields printed in data/b771_repairs.txt. No ledger line is rewritten.
SENT_ABBREV = ('e.g', 'i.e', 'cf', 'vs', 'etc', 'al', 'approx', 'resp', 'Thm', 'Lem', 'Prop', 'Cor', 'Def', 'Eq', 'Fig', 'Sec', 'No', 'p', 'pp')
SENT_END = re.compile(r'[.!?][*`"\')\]]*\s+(?=[A-Z`*\[(])')
WORDS_SUBJECT = re.compile(r'[\s*_]*(?:Each|Every|All|Both|These|Those|The)\s+(?:[a-z-]+\s+){0,2}?(?:statements?|theorems?|lemmas?|declarations?)\b')


def sentence_ends(seg):
    """b771 [K34]: the offsets in `seg` of each sentence's closing mark."""
    out = []
    for m in SENT_END.finditer(seg):
        w = re.search(r'([A-Za-z][A-Za-z.]*)$', seg[:m.start()])
        if w and w.group(1).rstrip('.') in SENT_ABBREV:
            continue
        out.append(m.start())
    return out


def same_sentence(ends, x, y):
    """b771 [K34]: True where no sentence's closing mark lies between offsets x and y."""
    lo, hi = min(x, y), max(x, y)
    return not any(lo <= s < hi for s in ends)


def _names_on(ln):
    out = []
    for m in NAME_RE.finditer(ln):
        nm = m.group(1)
        if '.' not in nm and not re.search(r'[a-z]_[a-z]', nm) and len(nm) < 6:
            continue              # ### a bare short token is a word, not a terminal name
        if nm.endswith(('.md', '.json', '.lean', '.toml', '.txt', '.py')):
            continue
        out.append((m.start(), m.end(), nm))
    return out


def _segments(ln):
    """### ### **A TABLE ROW IS A ROW OF CELLS, AND A CELL IS THE UNIT THE ORDER NAMES.**
    ### Splitting on `|` keeps a grade in column 5 from reaching a name in column 2."""
    if ln.lstrip().startswith('|'):
        off, out = 0, []
        for part in ln.split('|'):
            out.append((off, part))
            off += len(part) + 1
        return out
    return [(0, ln)]


def grade_cells_v3():
    """### ### **VERSION 3, KEPT SO ITS YIELD CAN BE RE-RUN.** ### Nearest-name attachment, but
    ### BLIND TO COMPOUND VERDICTS: it read `ENCODES-CONCLUSION \ SHELL` as two cells."""
    cells = []
    for label, path in ledger_files():
        text = read(path)
        for i, ln in enumerate(text.split(NL), 1):
            if not GRADE_RE.search(ln):
                continue
            for off, seg in _segments(ln):
                gs_ = [(m.start(), m.end(), m.group(1)) for m in GRADE_RE.finditer(seg)]
                names = _names_on(seg)
                if not gs_ or not names:
                    continue
                for g0, g1, gr in gs_:
                    best, bd = None, None
                    for a0, b0, nm in names:
                        d = abs((g0 - b0) if g0 >= b0 else (a0 - g1))
                        if d <= WINDOW and (bd is None or d < bd):
                            best, bd = nm, d
                    if best is not None:
                        cells.append(dict(name=best, grade=gr, ledger=label, line=i))
    return cells


def grade_cells_v2():
    """### ### **VERSION 2, KEPT SO ITS YIELD CAN BE RE-RUN AND NOT MERELY RECALLED.**
    ### Every name within `WINDOW` of a grade takes that grade. ### Discarded: proximity is not
    ### attachment, and this made the relation a CROSS PRODUCT inside a crowded line."""
    cells = []
    for label, path in ledger_files():
        text = read(path)
        for i, ln in enumerate(text.split(NL), 1):
            if not GRADE_RE.search(ln):
                continue
            for off, seg in _segments(ln):
                gs_ = [(m.start(), m.group(1)) for m in GRADE_RE.finditer(seg)]
                if not gs_:
                    continue
                for a0, b0, nm in _names_on(seg):
                    near = sorted((abs(gp - (a0 if gp < a0 else b0)), gr) for gp, gr in gs_
                                  if abs(gp - (a0 if gp < a0 else b0)) <= WINDOW)
                    if near:
                        cells.append(dict(name=nm, grade=near[0][1], ledger=label, line=i))
    return cells


def grade_cells(loose=False, sentences=True):
    """### ### **EVERY GRADE CELL: `(name, grade, ledger, line, quote)`.**
    ### b771 [K34]: `sentences` (default True) applies v5's rule (above, at SENT_END); sentences=False is v4, kept so its yield is
    ### printed beside v5's by build().

    ### ### **TIGHT (the one used):** ### the name and the grade word lie in the SAME table cell
    ### (or the same non-table line) and ### **WITHIN 120 CHARACTERS OF EACH OTHER**, so the pairing
    ### is a local one a reader can see. ### **LOOSE (printed for its yield only):** ### version 1.
    ### ### **THE QUOTE IS THE PAIRING'S OWN NEIGHBOURHOOD**, so a disagreement can be READ.
    """
    cells = []
    for label, path in ledger_files():
        text = read(path)
        if not text:
            continue
        for i, ln in enumerate(text.split(NL), 1):
            if not GRADE_RE.search(ln):
                continue
            act = ACT_RE.search(ln)
            act = ('b' + act.group(1)) if act else None
            if loose:
                grades = sorted(set(GRADE_RE.findall(ln)), key=lambda x: -len(x))
                for _, _, nm in _names_on(ln):
                    cells.append(dict(name=nm, grade=grades[0], ledger=label, line=i,
                                      act=act, quote=ln.strip()[:400]))
                continue
            for off, seg in _segments(ln):
                gs_ = [(m.start(), m.end(), m.group(1)) for m in GRADE_RE.finditer(seg)]
                if not gs_:
                    continue
                names = _names_on(seg)
                if not names:
                    continue
                # ### ### **v3: A GRADE ATTACHES TO THE NEAREST NAME, NOT TO EVERY NAME NEAR IT.**
                # ### v2 gave each NAME every grade within the window, so a line reading
                # ### *"`bright_access_required` -- ENCODES-CONCLUSION \ SHELL. ... inherits
                # ### `sieve_ceiling`'s status"* graded BOTH names twice and reported a conflict
                # ### on `sieve_ceiling`, which that line does not grade at all.
                # ### ### **THE RELATION IS MANY-GRADES-TO-ONE-NAME, NOT A CROSS PRODUCT.**
                # ### ### **A COMPOUND GRADE IS ONE CELL, NOT TWO CELLS DISAGREEING.**
                # ### The order defines CONFLICT as *"two ledger cells grade one name
                # ### differently"*. ### These ledgers routinely write ONE verdict as
                # ### `ENCODES-CONCLUSION \ SHELL`, `SHELL / hypothesis-assumed`,
                # ### `SHELL/ENCODES until wired`, or recite the vocabulary
                # ### `DERIVES/INTERFACES/SHELL Correspondence`. ### v3 read every one of those as
                # ### a disagreement and reported 12 conflicts, of which hand-reading found ONE
                # ### genuine. ### **ADJACENT GRADE WORDS JOINED BY A SEPARATOR ARE A SINGLE
                # ### ### COMPOUND VERDICT**, recorded as such and never as a conflict.
                merged = []
                for g0, g1, gr in gs_:
                    if merged:
                        p0, p1, pg = merged[-1]
                        # ### ### **THE SEPARATOR CLASS MUST CONTAIN A LITERAL BACKSLASH.**
                        # ### These ledgers write the compound as `ENCODES-CONCLUSION \ SHELL`.
                        # ### The first version of this class lost its backslash to a heredoc
                        # ### (b483's and b490's trap, a third time), so the commonest compound
                        # ### in the corpus did not merge and the count moved by one.
                        # ### Emphasis markers count as separators too: the ledgers also write
                        # ### `**DERIVES** / **INTERFACES**`, which is 7 characters of join.
                        # ### ### **NO REGEX HERE AT ALL.** ### Two attempts to write this as a
                        # ### character class lost the literal backslash -- once to the heredoc
                        # ### that wrote the file, once to the class itself, where a leading
                        # ### `\` escaped the `*` beside it instead of standing for itself.
                        # ### **A SEPARATOR TEST THAT CANNOT SEE ITS COMMONEST SEPARATOR IS A
                        # ### ### TEST THAT PASSES BY NOT FIRING**, so this strips the separator
                        # ### characters by value and asks whether anything is left.
                        between = seg[p1:g0]
                        SEP = chr(92) + '*/,-— \t()[]' + chr(39) + '"'
                        rest = (between or '').strip(SEP).strip().lower()
                        if len(between) <= 16 and rest in ('', 'or', 'and', 'vs', 'then'):
                            merged[-1] = (p0, g1, pg + ' \ ' + gr)
                            continue
                    merged.append((g0, g1, gr))
                gs_ = merged
                ends = sentence_ends(seg) if sentences else []
                for g0, g1, gr in gs_:
                    # ### b771 [K34]: the grade's own sentence, whether it names a statement, and whether it opens on statements in words
                    s_lo = max([s + 1 for s in ends if s < g0] or [0])
                    s_hi = min([s for s in ends if s >= g1] or [len(seg)])
                    in_words = (sentences and not any(a0 >= s_lo and b0 <= s_hi + 1 for a0, b0, _ in names)
                                and bool(WORDS_SUBJECT.match(seg[s_lo:g0])))
                    best, bd = None, None
                    for a0, b0, nm in names:
                        d = (g0 - b0) if g0 >= b0 else (a0 - g1)
                        d = abs(d)
                        if in_words and g0 >= b0 and not same_sentence(ends, b0, g0):
                            continue
                        if d <= WINDOW and (bd is None or d < bd):
                            best, bd = (a0, b0, nm), d
                    if best is None:
                        continue
                    a0, b0, nm = best
                    lo = max(0, min(a0, g0) - 60)
                    cells.append(dict(name=nm, grade=gr, ledger=label, line=i, act=act,
                                      distance=bd,
                                      quote=seg[lo:max(b0, g1) + 60].strip()[:400]))
    return cells


# =====================================================================================================
# ### THE PRINTS
# =====================================================================================================
def prints_at(repo, ref):
    """### ### **BOTH SHAPES.** ### `#print axioms NAME` SOURCE lines in an `AxiomCheck*.lean`, and
    ### CAPTURED STDOUT in an `AXIOM_PRINTS*.txt`. ### **A READER THAT KNOWS ONE SHAPE SEES HALF THE
    ### POPULATION AND REPORTS A CLEAN NUMBER** -- which is why both are read and both are counted."""
    files = [f for f in sorted(tree(repo, ref)) if ARTEFACT.search(f)]
    src, out = {}, {}
    for f in files:
        t = blob(repo, ref, f)
        if t is None:
            continue
        if f.endswith('.lean'):
            for m in PRINT_SRC.finditer(t):
                src.setdefault(m.group(1), []).append(f)
        else:
            for m in PRINT_OUT.finditer(t):
                out[m.group(1)] = dict(profile=m.group(2).strip(), file=f)
    return files, src, out


# =====================================================================================================
# ### ### **THE TWO TABLE WORK-ORDERS OF (R123)(2), EXECUTED AT b516 UNDER (R125)(4).**
# =====================================================================================================
BANKED_RE = re.compile(r'(?:^|/)b(\d{3,4})_[A-Za-z_]*profiles?[A-Za-z_]*\.json$')


def profiles_from_obj(obj):
    """### ### **W-ORD-TABLE-PROFILE-JSON.** ### Every STRING anywhere in a banked JSON that is a line of the captured-stdout
    ### dialect -- `'Name' depends on axioms: [...]` or `'Name' does not depend on any axioms` -- read as a profile of Name.
    ### A string that is not a whole line of that dialect is not a profile, however close it looks."""
    out = {}
    stack = [obj]
    while stack:
        x = stack.pop()
        if isinstance(x, dict):
            # ### ### **A QUOTATION THE BANK ITSELF MARKS AS NOT PRINTED AGAINST ITS REF IS NOT A PROFILE** (b516`s first run
            # ### read b456`s `printed_against_0e5233f: false` lines -- quoted from a deposit note -- as profiles of SIDE-kernel).
            if any(k.startswith('printed_against') and v is False for k, v in x.items()):
                continue
            # ### ### **A RECORD CARRYING A `file` AND A `line` IS A QUOTATION OF A DOCUMENT AT AN ADDRESS, NOT THE ACT`S OWN
            # ### PRINTED OUTPUT** (b516`s second run: b456`s bank, whose verdict is ABSENT, quotes the same lines from reports).
            if 'file' in x and 'line' in x:
                continue
            stack.extend(x.values())
        elif isinstance(x, list):
            stack.extend(x)
        elif isinstance(x, str):
            for m in PRINT_OUT.finditer(x.strip()):
                out[m.group(1)] = m.group(2).strip()
    return out


def banked_profiles():
    """### relay's COMMITTED `data/*_profile*.json` banks, read as committed blobs at relay's HEAD; the LATEST act's bank wins."""
    files = [f for f in gs(ROOT, 'ls-files', 'data/*_profile*.json').split(NL) if f.strip() and BANKED_RE.search(f)]
    files.sort(key=lambda f: int(BANKED_RE.search(f).group(1)))
    got = {}
    for f in files:
        r = git(ROOT, 'show', 'HEAD:' + f)
        if r.returncode != 0:
            continue
        try:
            obj = json.loads(r.stdout)
        except Exception:
            continue
        for n, p in profiles_from_obj(obj).items():
            got[n] = dict(profile=p, file=f)
    return got, files


def dedup_pop(pop):
    """### ### **W-ORD-TABLE-SHORTNAME-DEDUP.** ### A LEDGER-ONLY name with no namespace is dropped when a QUALIFIED name of the
    ### same repository, present by its own artefact, ends in the same segment. ### A qualified ledger-only name, or a short
    ### name with no qualified twin, is kept. Returns (kept, dropped)."""
    qual = set()
    for n, at in pop.items():
        if '.' in n and any(v.get('kind') != 'ledger-only' for v in at.values()):
            qual.add(B378.split(n)[1])
    kept, dropped = {}, []
    for n, at in pop.items():
        if '.' not in n and all(v.get('kind') == 'ledger-only' for v in at.values()) and n in qual:
            dropped.append(n)
            continue
        kept[n] = at
    return kept, sorted(dropped)


def workorder_fixtures():
    """### BOTH POLARITIES, ON SYNTHETIC INPUT WRITTEN HERE AND DRAWN FROM NO BANK. ### The tool HALTS if one fails."""
    cases = []
    pop = {'A.B.foo': {'HEAD': dict(kind='source')}, 'foo': {'HEAD': dict(kind='ledger-only')},
           'bar': {'HEAD': dict(kind='ledger-only')}, 'baz': {'HEAD': dict(kind='source')},
           'Q.baz': {'HEAD': dict(kind='source')}, 'C.D.qux': {'HEAD': dict(kind='ledger-only')}, 'qux': {'HEAD': dict(kind='ledger-only')}}
    kept, dropped = dedup_pop(pop)
    cases.append(('dedup DROPS a ledger-only short name beside its qualified twin', dropped == ['foo'] or 'foo' in dropped))
    cases.append(('dedup KEEPS a short name with no qualified twin', 'bar' in kept))
    cases.append(('dedup KEEPS a short name present by its own artefact', 'baz' in kept))
    cases.append(('dedup KEEPS a short name whose twin is itself ledger-only', 'qux' in kept))
    cases.append(('dedup drops exactly one here', dropped == ['foo']))
    good = {'lines': ["'X.y' depends on axioms: [propext, Classical.choice, Quot.sound]"], 'n': {'deep': ["'Z.w' does not depend on any axioms"]}}
    bad = {'lines': ["X.y depends on axioms: [propext]", "the profile of 'X.y' depends on axioms: [propext]"]}
    pg, pb = profiles_from_obj(good), profiles_from_obj(bad)
    cases.append(('json READS a whole dialect line', pg.get('X.y') == 'depends on axioms: [propext, Classical.choice, Quot.sound]'))
    cases.append(('json READS a nested no-axiom line', pg.get('Z.w') == 'does not depend on any axioms'))
    cases.append(('json REFUSES an unquoted name and a line that is not the dialect', pb == {}))
    q = {'tag': [{'text': "'K.t' depends on axioms: [propext]", 'printed_against_abc': False},
                 {'text': "'K.u' depends on axioms: [propext]", 'printed_against_abc': True}]}
    pq = profiles_from_obj(q)
    cases.append(('json REFUSES a quotation its bank marks not printed against its ref', 'K.t' not in pq))
    cases.append(('json READS the same line where the bank marks it printed', 'K.u' in pq))
    qa = {'elsewhere': [{'file': 'report.md', 'line': 7, 'text': "'K.v' depends on axioms: [propext]"}], 'lines': ["'K.w' depends on axioms: [propext]"]}
    pa = profiles_from_obj(qa)
    cases.append(('json REFUSES a line quoted from a document at a file and line', 'K.v' not in pa))
    cases.append(('json READS the act`s own printed line beside it', 'K.w' in pa))
    return all(ok for _, ok in cases), cases



def statement(repo, ref, name):
    """### ### **THE STATEMENT AS THE SOURCE FILE PRINTS IT, FROM THE DECLARATION LINE UP TO `:=`.**

    ### Taken from the FILE AT THE REF and ### **NEVER FROM A README** -- a README paraphrases, and
    ### a paraphrase in a column headed STATEMENT is a claim this table is not entitled to make.
    ### ### **AN UNRESOLVED STATEMENT IS A CELL, NOT A DROPPED ROW** -- (S1).
    """
    ns, last = B378.split(name)
    pat = B378.decl_re(last)
    T = tree(repo, ref)
    for f in sorted(T):
        if not f.endswith('.lean'):
            continue
        t = T[f]
        # ### ### **THE CHEAP TEST FIRST.** ### `declares()` runs two regexes; a plain substring
        # ### test on the last segment rejects the overwhelming majority of files for free.
        if last not in t:
            continue
        if not B378.declares(t, name, f):
            continue
        m = pat.search(t)
        if not m:
            continue
        rest = t[m.start():]
        # ### up to the FIRST `:=` at depth 0, or to the declaration's end if it has none
        cut, depth = None, 0
        i = 0
        while i < len(rest) - 1:
            c = rest[i]
            if c in '([{':
                depth += 1
            elif c in ')]}':
                depth -= 1
            elif c == ':' and rest[i + 1] == '=' and depth <= 0:
                cut = i
                break
            elif c == NL and rest[i + 1] not in ' \t' and i > 0:
                nxt = rest[i + 1:i + 40]
                if re.match(r'^(?:@\[|theorem|lemma|def|abbrev|instance|end|namespace|/-)', nxt):
                    cut = i
                    break
            i += 1
        body = rest[:cut] if cut is not None else rest[:600]
        return dict(text=NL.join(x.rstrip() for x in body.strip().split(NL)), file=f)
    return None


# =====================================================================================================
def pins_from_registry():
    """### ### **THE PIN REGISTRY'S KERNEL TABLE CITES, PER REPOSITORY -- OR NONE.**
    ### (S3): the table names a pin for a HANDFUL, not for the roster, and ### **AN EMPTY PIN IS A
    ### FINDING ABOUT THE REGISTRY, SAID AND NOT SILENTLY DOUBLED.**"""
    text = read(os.path.join(PP, 'REGISTRY.md'))
    head = text.find('## DEPOSIT-PIN / WORKING-HEAD')
    if head < 0:
        return {}, None
    # ### ### **`str.find` RETURNS A CHARACTER OFFSET, NOT A LINE NUMBER.** ### The first run
    # ### printed `REGISTRY kernel table at line 143979` for a file of 938 lines -- a figure
    # ### absurd enough to catch, which is luck. ### A plausible wrong offset would have stood.
    line_no = text.count(NL, 0, head) + 1
    seg = text[head:]
    end = seg.find(NL + '## ', 10)
    seg = seg[:end] if end > 0 else seg
    pins = {}
    for ln in seg.split(NL):
        if not ln.startswith('|'):
            continue
        cells = [c.strip() for c in ln.split('|')]
        if len(cells) < 3:
            continue
        rm = re.search(r'`(SIDE-[A-Za-z0-9-]+)`', cells[1])
        if not rm:
            continue
        pm = re.search(r'`(v[0-9][A-Za-z0-9._-]*|[0-9a-f]{7,40}|NONE)`', cells[2])
        pins[rm.group(1)] = dict(pin=(pm.group(1) if pm else None), cell=cells[2][:300])
    return pins, line_no


def resolve(repo, pin):
    if not pin or pin == 'NONE':
        return None
    r = git(repo, 'rev-parse', '%s^{commit}' % pin)
    return r.stdout.strip() if r.returncode == 0 else None


def build():
    named, repos = kernels()
    pins, pin_line = pins_from_registry()
    cells = grade_cells()
    loose = grade_cells(loose=True)
    v2 = grade_cells_v2()
    v3 = grade_cells_v3()
    v4c = grade_cells(sentences=False)   # ### b771 [K34]: v4's yield, printed beside v5's
    by_name = {}
    for c in cells:
        by_name.setdefault(c['name'], []).append(c)
        _, last = B378.split(c['name'])
        by_name.setdefault('~' + last, []).append(c)

    rec('=' * 104)
    rec('(R107) K0 -- THE TERMINAL TABLE. ### **GENERATED; NO GRADE CONFERRED, NONE MOVED.**')
    rec('=' * 104)
    rec('  ### THE SYNONYM MAP (b554, (R164)(2)(a)), applied before the conflict test : %s' % SYNONYMS)
    rec('  ### THE TRAIL-LINE SUPERSESSIONS READ (b554, (R164)(2)(b)) : %s' % (trail_directives() or 'NONE'))
    rec('  ### THE FINDINGS-LINE SUPERSESSIONS READ (b563, (R173)(3)) : %s' % (find_directives() or 'NONE'))
    rec('  ### THE FACES_LEDGER-LINE SUPERSESSIONS READ (b571, (R181)(2)) : %s' % (faces_directives() or 'NONE'))
    rec('  `SIDE-*` directories on D:\\      : ### **%d**' % len(named))
    rec('  of those, carrying a `.git`      : ### **%d**  (b378`s own predicate)' % len(repos))
    rec('  ### **BOTH FIGURES ARE PRINTED** -- a roster counted one way is a roster with a')
    rec('  ### convention hidden in it.')
    # ### ### **NEVER DEFER A FORMAT PAST THE `rec()` THAT PRINTS IT.** ### The shape
    # ### `rec('... %d'); L[-1] = L[-1] % n` printed a RAW `%d` to the terminal and to the bank,
    # ### and it has now bitten three times (b494's closing, b495's push, here). ### The value is
    # ### formatted AT THE CALL or it is not formatted at all.
    rec('  ledgers read : ### **%d**  (including the archive`s split looms -- b494 found the'
        % len(ledger_files()))
    rec('  ### 2026-07-26 census there, and ### **A SPLIT MOVES A LEDGER, IT DOES NOT RETIRE IT**)')
    rec('  ### THE GRADE-CELL MATCHER, BOTH VERSIONS, YIELD PRINTED.')
    rec('    v1 LOOSE (any name on any line carrying a grade word) : %d cells, %d names'
        % (len(loose), len(set(c['name'] for c in loose))))
    rec('    v2 WINDOWED (every name within %d chars of a grade)  : %d cells, %d names'
        % (WINDOW, len(v2), len(set(c['name'] for c in v2))))
    rec('    v3 NEAREST (each grade attaches to its NEAREST name)   : %d cells, %d names'
        % (len(v3), len(set(c['name'] for c in v3))))
    rec('    ### **v4 COMPOUND-AWARE (adjacent grades = ONE verdict)    : %d cells, %d names**'
        % (len(v4c), len(set(c['name'] for c in v4c))))
    rec('    ### **v5 SENTENCE-AWARE (b771 [K34]: a grade given to statements in words is no earlier name`s) : %d cells, %d names**'
        % (len(cells), len(set(c['name'] for c in cells))))
    rec('    ### ### **v1 AND v2 ARE DISCARDED AND THEIR YIELDS ARE PRINTED ANYWAY** -- b381`s')
    rec('    ### rule, that a matcher is never replaced silently. ### These ledgers carry')
    rec('    ### 2,000-character re-grade paragraphs naming a dozen keystones and using three')
    rec('    ### grade words about DIFFERENT ones. ### **v1 PAIRED EVERY NAME WITH EVERY GRADE ON')
    rec('    ### THE LINE** and reported 67 CONFLICTS; two read by hand were both artefacts.')
    rec('    ### **v2 BOUNDED IT TO A TABLE CELL AND A %d-CHARACTER WINDOW** and reported 17;' % WINDOW)
    rec('    ### hand-reading all 17 found the residue still crossed -- a line grading')
    rec('    ### `bright_access_required` ENCODES-CONCLUSION and mentioning `sieve_ceiling`')
    rec('    ### graded BOTH. ### **v3 MAKES THE RELATION MANY-GRADES-TO-ONE-NAME**: each grade')
    rec('    ### goes to its NEAREST name and to no other. ### **A MENTION IS NOT A GRADE CELL,')
    rec('    ### AND PROXIMITY IS NOT ATTACHMENT.**')
    rec('    ### ### **v3 REPORTED 12 CONFLICTS AND HAND-READING ALL 12 FOUND ONE GENUINE.**')
    rec('    ### The other eleven were ONE CELL writing a COMPOUND verdict --')
    rec('    ### `ENCODES-CONCLUSION \ SHELL`, `SHELL / hypothesis-assumed`, `SHELL/ENCODES`')
    rec('    ### -- or reciting the vocabulary `DERIVES/INTERFACES/SHELL Correspondence`.')
    rec('    ### ### **THE ORDER DEFINES CONFLICT AS TWO CELLS GRADING ONE NAME DIFFERENTLY**, and')
    rec('    ### a compound verdict is ONE cell. ### v4 joins adjacent grade words into a single')
    rec('    ### verdict and the residue is hand-read in the components bank, row by row.')
    rec('  REGISTRY kernel table at line %s ; repositories it names a pin for : ### **%d of %d**'
        % (pin_line, len(pins), len(repos)))
    rec('')

    # ### the matcher, fixtured BEFORE it is used -- b378's own discipline, carried not copied
    # ### ### **IT RETURNS `(ok, cases)`.** ### Unpacking it as a bare list made `c['got']`
    # ### subscript a bool and crash. ### **A CRASH IS THE KIND OUTCOME**: had it returned a
    # ### truthy object the arm would have reported ALL PASS having checked nothing.
    ok, fx = B378.fixtures(verbose=False)
    ok = bool(ok) and all(c['got'] is c['want'] for c in fx)
    rec('  ### THE MATCHER IS `b378_terminals.py`S, ### **IMPORTED AND NOT COPIED.**')
    rec('    fixtures, both dialects, both polarities : ### **%s** (%d cases)'
        % ('ALL PASS' if ok else '### FAILED', len(fx)))
    if not ok:
        rec('    ### ### **HALT. ### A MATCHER THAT FAILS ITS OWN FIXTURES MEASURES NOTHING.**')
        return None
    rec('')

    wok, wcases = workorder_fixtures()
    rec('  ### THE TWO TABLE WORK-ORDERS OF (R123)(2), b516 -- FIXTURES, BOTH POLARITIES : ### **%s** (%d cases)'
        % ('ALL PASS' if wok else '### FAILED', len(wcases)))
    for what, okc in wcases:
        rec('      %-72s %s' % (what, 'PASS' if okc else '### FAIL'))
    if not wok:
        rec('    ### ### **HALT. ### A WORK-ORDER THAT FAILS ITS OWN FIXTURES WRITES NOTHING.**')
        return None
    BANKED, banked_files = banked_profiles()
    rec('  banked profile JSONs read (committed, relay HEAD) : %d ; names profiled there : %d' % (len(banked_files), len(BANKED)))
    rec('')
    DEDUP, FROMJSON, REPOINTED, RETIRED = [], [], [], []
    rows, unresolved_names, seen = [], [], set()
    for name, path in repos:
        head = gs(path, 'rev-parse', 'HEAD')
        pinrec = pins.get(name) or {}
        pin = pinrec.get('pin')
        pin_sha = resolve(path, pin)
        refs = [('HEAD', head)]
        if pin_sha and pin_sha != head:
            refs.insert(0, (pin, pin_sha))

        # ### the population at each ref
        pop = {}
        art_by_ref = {}
        for label, ref in refs:
            files, src, out = prints_at(path, ref)
            art_by_ref[label] = files
            for n in src:
                pop.setdefault(n, {})[label] = dict(kind='source', file=src[n][0], profile=None)
            for n, v in out.items():
                pop.setdefault(n, {})[label] = dict(kind='stdout', file=v['file'],
                                                    profile=v['profile'])
        # ### names a LEDGER cites that this repository declares
        for c in cells:
            n = c['name']
            if n in pop:
                continue
            for label, ref in refs:
                st = statement(path, ref, n)
                if st:
                    pop.setdefault(n, {})[label] = dict(kind='ledger-only', file=st['file'],
                                                        profile=None)
                    break

        pop, dropped = dedup_pop(pop)
        DEDUP.extend((name, d) for d in dropped)
        pop, moved_, gone_ = repoint_and_retire(name, pop)          # ### b635, (R245)(2)-(3)
        REPOINTED.extend((name, o, n_) for o, n_ in moved_)
        RETIRED.extend((name, n_) for n_ in gone_)
        for n in sorted(pop):
            key = (name, n)
            if key in seen:
                continue
            seen.add(key)
            at = pop[n]
            ref_label, ref_sha = (refs[0][0], refs[0][1])
            src_ref = refs[0][0] if refs[0][0] in at else (refs[-1][0] if refs[-1][0] in at else None)
            st = statement(path, dict(refs).get(src_ref, head), n) if src_ref else None
            profile = next((at[l]['profile'] for l, _ in refs if l in at and at[l]['profile']), None)
            psrc = 'kernel tree' if profile else None
            if not profile and n in BANKED:
                profile, psrc = BANKED[n]['profile'], 'relay:' + BANKED[n]['file']
                FROMJSON.append((name, n, BANKED[n]['file']))
            _, last = B378.split(n)
            mine = [c for c in by_name.get(n, []) + by_name.get('~' + last, [])]
            uniq, seencell = [], set()
            for c in mine:
                k = (c['ledger'], c['line'], c['grade'])
                if k not in seencell:
                    seencell.add(k)
                    uniq.append(c)
            uniq = sort_corr_by_row(supersede_faces(supersede_findings(supersede_trail(supersede(uniq), n), n), n))
            distinct = sorted(set(c['grade'] for c in uniq))
            mapped = sorted(set(synonym(c['grade']) for c in uniq))
            rows.append(dict(
                repo=name, name=n, head=head[:12],
                pin=(pin or None), pin_sha=(pin_sha[:12] if pin_sha else None),
                pin_cell=(pinrec.get('cell') if pinrec else None),
                refs=[l for l, _ in refs],
                present_at=sorted(at),
                statement=(st['text'] if st else None),
                statement_file=(st['file'] if st else None),
                statement_state=('RESOLVED' if st else 'UNRESOLVED'),
                profile=(profile or 'NOT PROFILED'),
                profile_state=('PROFILED' if profile else 'NOT PROFILED'),
                profile_source=psrc,
                grade=(distinct[0] if len(distinct) == 1 else
                       ('UNGRADED' if not distinct else ('CONFLICT' if len(mapped) > 1 else mapped[0]))),
                grade_cells=[dict(grade=c['grade'], ledger=c['ledger'], line=c['line'],
                                  act=c['act'], quote=c['quote']) for c in uniq],
                conflict=(sorted(distinct) if len(mapped) > 1 else None), mark=None))

    # ### names a ledger cites that resolve in NO repository at ANY ref
    declared = set(r['name'] for r in rows) | set(B378.split(r['name'])[1] for r in rows)
    retired_names = set(n_ for _r, n_ in RETIRED)
    for n in sorted(set(c['name'] for c in cells)):
        if n in declared or B378.split(n)[1] in declared or n in retired_names:
            continue
        unresolved_names.append(n)
    rec('  ### b635: RE-POINTED (relay data/table_repoint.json) %d %s ; RETIRED (relay data/table_retire.json) %d %s' % (
        len(REPOINTED), ['%s/%s -> %s' % x for x in REPOINTED], len(RETIRED), ['%s/%s' % x for x in RETIRED]))

    base = baseline_keys()
    if base is None:
        rec('  ### ### **HALT. ### THE RULE`S BASELINE TABLE AT relay %s DOES NOT READ.**' % RULE_BASELINE)
        return None
    UPSTREAM[:] = []
    differ = provenance(rows, base)
    pv = {}
    for r in rows:
        pv[r['provenance']] = pv.get(r['provenance'], 0) + 1
    up = set((x[0], x[1]) for x in UPSTREAM)
    g_with, g_without = {}, {}
    for r in rows:
        k_ = dict(((x[0], x[1]), x[2]) for x in UPSTREAM).get((r['repo'], r['name']), r['grade'])
        g_with[k_] = g_with.get(k_, 0) + 1
        if (r['repo'], r['name']) not in up:
            g_without[r['grade']] = g_without.get(r['grade'], 0) + 1
    rec('  ### b637, (R247)(2), THE UPSTREAM ROWS A KIND : ### **%d** rows, their grades before the exclusion %s ; the grade counts with them %s ; '
        'without them %s' % (len(UPSTREAM), dict((x[2], sum(1 for y in UPSTREAM if y[2] == x[2])) for x in UPSTREAM),
                             dict(sorted(g_with.items())), dict(sorted(g_without.items()))))
    rec('  ### THE PROVENANCE COLUMN (b630, (R240)(3)) : %s ; rows graded by the rule : %s' % (
        pv, ['%s/%s %s' % (r['repo'], r['name'], r['grade']) for r in rows if r['provenance'] == 'rule']))
    rec('  ### rows graded by cells whose rule reading differs : ### **%d** %s' % (len(differ), ['%s/%s %s|rule %s' % x for x in differ][:40]))
    rec('  ### W-ORD-TABLE-SHORTNAME-DEDUP : short ledger-only rows dropped beside a qualified twin : ### **%d** %s'
        % (len(DEDUP), ['%s/%s' % x for x in DEDUP][:12]))
    rec('  ### W-ORD-TABLE-PROFILE-JSON : rows profiled from a banked JSON (their own tree silent) : ### **%d** %s'
        % (len(FROMJSON), ['%s <- %s' % (x[1], x[2]) for x in FROMJSON][:12]))
    refused = faces_refusals()
    if refused:
        # ### (R181)(2): a FACES_LEDGER-form line citing a line that holds no cell for its terminal is REFUSED -- before
        # ### any file is written, so a wrong citation cannot regenerate a table at all.
        rec('  ### ### **REFUSED: FACES_LEDGER-FORM LINE(S) CITING A LINE THAT HOLDS NO CELL FOR THE TERMINAL : %s**' % refused)
        raise FacesRefusal('FACES_LEDGER-form directive(s) citing a line with no cell for the terminal: %s' % refused)
    rec('')
    return dict(named=len(named), repos=len(repos), rows=rows, loose_cells=len(loose),
                v2_cells=len(v2), v3_cells=len(v3),
                unresolved_names=unresolved_names, ledgers=len(ledger_files()), dedup=DEDUP, fromjson=FROMJSON,
                cells=len(cells), pins_named=len(pins), pin_line=pin_line)


def ei_marks(rows):
    """### (R154)(4): the E/I mark of CP-3 (b544) as a column -- read from data/b544_ei.json; a row whose (repo, name) is a ZETA
    ### declaration there takes its mark, every other row prints the dash. The mark is read, never computed here."""
    p = os.path.join(D, 'b544_ei.json')
    marks = json.loads(read(p)).get('marks', {}) if os.path.exists(p) else {}
    by = {}
    for k, v in marks.items():
        repo, full = k.split('|', 1)
        by.setdefault(repo, []).append((full, v))
    for r in rows:
        hit = [v for full, v in by.get(r['repo'], []) if full == r['name'] or full.endswith('.' + r['name']) or r['name'].endswith('.' + full)]
        r['zeta_row'] = bool(hit)
        r['ei'] = hit[0] if hit else '—'


def emit(R):
    rows = R['rows']
    ei_marks(rows)
    npro = [r for r in rows if r['profile_state'] == 'NOT PROFILED']
    ungr = [r for r in rows if r['grade'] == 'UNGRADED']
    conf = [r for r in rows if r['grade'] == 'CONFLICT']
    enc = [r for r in rows if r['grade'].startswith('ENCODES')]
    unst = [r for r in rows if r['statement_state'] == 'UNRESOLVED']

    rec('  ### THE COUNTS.')
    rec('  ' + '-' * 100)
    rec('    rows (repo, name)                                  : ### **%d**' % len(rows))
    rec('    NOT PROFILED                                       : ### **%d**' % len(npro))
    rec('    UNGRADED                                           : ### **%d**' % len(ungr))
    rec('    CONFLICT                                           : ### **%d**' % len(conf))
    rec('    ENCODES-graded (ENCODES or ENCODES-CONCLUSION)     : ### **%d**' % len(enc))
    rec('    names a ledger cites resolving in NO repo, any ref : ### **%d**'
        % len(R['unresolved_names']))
    rec('    (and, not asked for but owed by (S1)) STATEMENT UNRESOLVED : ### **%d**' % len(unst))
    rec('')

    # ---- the JSON and the MD
    prior_path = os.path.join(D, 'terminal_table.json')
    prior = None
    if os.path.exists(prior_path):
        try:
            prior = json.loads(read(prior_path))
        except Exception:
            prior = None
    if prior is not None:
        io.open(os.path.join(D, 'terminal_table_prior.json'), 'w', encoding='utf-8',
                newline=NL).write(json.dumps(prior, indent=1, ensure_ascii=False))

    payload = dict(generated_by='tools/terminal_table.py', ruling='(R107) K0',
                   repos_named=R['named'], repos_with_git=R['repos'],
                   ledgers=R['ledgers'], grade_cells=R['cells'],
                   grade_cells_loose_v1=R['loose_cells'], grade_cells_v2=R['v2_cells'],
                   grade_cells_v3=R['v3_cells'], grade_window=120,
                   grade_matcher='v4 nearest-name, compound-aware',
                   pins_named=R['pins_named'], registry_table_line=R['pin_line'],
                   counts=dict(rows=len(rows), not_profiled=len(npro), ungraded=len(ungr),
                               conflict=len(conf), encodes=len(enc),
                               ledger_names_unresolved=len(R['unresolved_names']),
                               statement_unresolved=len(unst)),
                   workorders_b516=dict(shortname_dedup=[list(x) for x in R['dedup']],
                                        profile_json=[list(x) for x in R['fromjson']]),
                   unresolved_names=R['unresolved_names'], rows=rows)
    io.open(os.path.join(D, 'terminal_table.json'), 'w', encoding='utf-8',
            newline=NL).write(json.dumps(payload, indent=1, ensure_ascii=False))

    M = ['# TERMINAL TABLE', '',
         '*(R107) K0. Generated by `tools/terminal_table.py`; regenerated at every close.*',
         '*INSTRUMENT OUTPUT. No prose lives here. Every grade is read from a ledger cell and carried with the act and line that '
         'wrote it (provenance cell), or, for a row no cell grades, read by the shared E0 rule from its statement (provenance rule, '
         '(R240)(3), (R242)(3)); a row with neither is UNGRADED (provenance none).*', '',
         '| repo | name | pin | HEAD | statement | profile | grade | provenance | act:line | conflict | E/I (b544) |',
         '|:--|:--|:--|:--|:--|:--|:--|:--|:--|:--|:--|']
    for r in sorted(rows, key=lambda x: (x['repo'], x['name'])):
        st = (r['statement'] or 'UNRESOLVED').replace('|', '\\|').replace(NL, ' ')
        st = (st[:160] + '…') if len(st) > 160 else st
        gc = r['grade_cells'][0] if r['grade_cells'] else None
        where = ('%s:%d' % (gc['ledger'], gc['line'])) if gc else ''
        act = (gc['act'] or '') if gc else ''
        cf = ' / '.join(r['conflict']) if r['conflict'] else ''
        M.append('| `%s` | `%s` | %s | `%s` | `%s` | %s | **%s**%s | %s | %s %s | %s | %s |'
                 % (r['repo'], r['name'], ('`%s`' % r['pin']) if r['pin'] else '*none cited*',
                    r['head'], st, r['profile'][:60], r['grade'], ' *upstream*' if r.get('mark') == 'upstream' else '',
                    r.get('provenance', 'none'), act, where, cf, r['ei']))
    M += ['', '## CONFLICTS, BOTH CELLS QUOTED', '']
    if not conf:
        M.append('*none*')
    for r in conf:
        M.append('**`%s` / `%s`** — %s' % (r['repo'], r['name'], ' vs '.join(r['conflict'])))
        for c in r['grade_cells']:
            M.append('- **%s** — `%s:%d`%s — %s'
                     % (c['grade'], c['ledger'], c['line'],
                        (' (%s)' % c['act']) if c['act'] else '', c['quote'][:300]))
        M.append('')
    M += ['## NAMES A LEDGER CITES THAT RESOLVE IN NO REPOSITORY AT ANY REF', '']
    M.append(', '.join('`%s`' % n for n in R['unresolved_names']) or '*none*')
    M.append('')
    io.open(os.path.join(D, 'terminal_table.md'), 'w', encoding='utf-8',
            newline=NL).write(NL.join(M) + NL)

    # ---- the diff against the prior run
    rec('  ### THE DIFF AGAINST THE PRIOR RUN.')
    rec('  ' + '-' * 100)
    if prior is None:
        rec('    ### ### **NO PRIOR RUN. ### THIS IS THE FIRST.**')
        rec('    ### The diff is a cell of this instrument from the next close onward; saying')
        rec('    ### "no change" on a first run would be a reassuring line about nothing.')
        diff = dict(first_run=True)
    else:
        was = {(x['repo'], x['name']): x for x in prior.get('rows', [])}
        now = {(r['repo'], r['name']): r for r in rows}
        added = sorted(set(now) - set(was))
        gone = sorted(set(was) - set(now))
        moved = [k for k in sorted(set(now) & set(was))
                 if (now[k]['grade'], now[k]['profile_state']) != (was[k]['grade'],
                                                                   was[k]['profile_state'])]
        rec('    rows added : %d ; rows gone : %d ; grade-or-profile changed : %d'
            % (len(added), len(gone), len(moved)))
        for k in moved[:20]:
            rec('      %s / %s : %s|%s -> %s|%s' % (k[0], k[1], was[k]['grade'],
                                                    was[k]['profile_state'], now[k]['grade'],
                                                    now[k]['profile_state']))
        diff = dict(first_run=False, added=added, gone=gone, changed=moved)
    rec('')
    rec('  written: data/terminal_table.json, data/terminal_table.md')
    rec('=' * 104)
    return payload, diff


def main():
    try:
        R = build()
    except FacesRefusal as e:
        print('### ### **TERMINAL TABLE REFUSED, NOTHING WRITTEN: %s**' % e)
        return 8
    if R is None:
        return 2
    payload, diff = emit(R)
    io.open(os.path.join(D, 'terminal_table_run.txt'), 'w', encoding='utf-8',
            newline=NL).write(NL.join(L) + NL)
    json.dump(diff, io.open(os.path.join(D, 'terminal_table_diff.json'), 'w',
                            encoding='utf-8', newline=NL), indent=1, ensure_ascii=False)
    return 0


if __name__ == '__main__':
    sys.exit(main())
