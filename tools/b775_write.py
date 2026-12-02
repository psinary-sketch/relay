# -*- coding: utf-8 -*-
"""tools/b775_write.py -- b775, (R385)(4)(a), (b), (d): EACH EDITION COMPOSED AGAIN, ITS DIGEST COMPARED (N1), ITS FIELDS FILLED FROM
THE BANKS, AND WRITTEN AS A NEW VERSIONED FILE BESIDE ITS SOURCE IN PLACE-papers, THE SOURCE UNEDITED. Written by the Write tool and
committed before any run of it (N2).

  python -X utf8 -I -u tools/b775_write.py controls                                   the planted controls, each naming what it plants
  python -X utf8 -I -u tools/b775_write.py p7cells [--bank]                           text [7]'s five cells read against SIDE-kernel v1.8
  python -X utf8 -I -u tools/b775_write.py dry <key|all> --in <dir> --answers <json>  compose, compare, fill and check; print figures; write nothing
  python -X utf8 -I -u tools/b775_write.py write <key> --in <dir> --answers <json>    the same, then the edition file and data/b775_editions.*

THE ANSWERS: a JSON file of the author's answers, each value one of the options the composer put (data/b775_put_1.json to _put_4.json):
versions major|minor ; l189 digest|held ; ax_unreached note|marker|held ; ax_narrower none|note ; limap_deposit none|marker ;
this_edition file|date|marker ; p2_pins follow|stay|held (data/b775_put_5.json) ; p3_ids and selfcites marker|excepted|held
(data/b775_put_6.json). The write route takes it from the relay alone (data/b775_fill_answers.json, each value with the line of
the bank the author's answer stands in); the dry route takes any file, for a run before the answers.

THE IDENTIFIERS ((R385)(11), (S)(2); data/b775_put_6.json): the author's name, the ORCID, the previous address and the previous name, each
read as the act's committed scan reads it (tools/b775_address_scan.py); never printed. An edition carrying any of them at a line
ID_LINES does not name for its text refuses; at the named lines the answer governs: marker writes ‹AUTHOR› and ‹ORCID› in place of the
name and the ORCID, every other byte as composed; held and excepted refuse (the scan takes no exception at this act).

THE FIELDS (the texts' paragraphs of fields, read 2026-12-02T12:27Z and 12:57Z):
  VERSION   the version table of the answer (data/b775_put_1.json's options); the book's v6.0 stands in its text.
  DATE      the UTC date at the run, %Y-%m-%d, as tools/b760_edition.py filled its date.
  AX        the profile the rows printed at their tags share (data/b775_reach.json): 'propext, Classical.choice and Quot.sound' where every
            printed row of the text prints the three, else 'no axiom beyond propext, Classical.choice and Quot.sound'; where a row of the
            text is not printed, the field says it is the profile of the rows printed, and (ax_unreached note) each such row's Status
            cell says its axioms are not in the print. ax_narrower note: each row printing fewer than three gives them in its Status cell.
  BANK      text [2]: outcome (c), no act has banked the quantity (data/b775_events.txt (33)): BLOCK F's two keys applied, each OLD
            standing exactly once. Text [10]: relay data/b773_rcurve_rerun.txt :1639, its count read at the run.
  R-POINTS  the book: the count data/b773_rcurve_rerun.txt :1639 banks, read at the run ('POINTS <n>, ON EACH OF THE TWO FORMS').
  DEPOSIT   the book: SIDE-explicit-formula from REGISTRY :925 (its deposit pin NONE), the line's words confirmed at the papers' HEAD;
            SIDE-li-map by the answer, REGISTRY :567 confirmed.
  THIS-EDITION  the book: by the answer.
  Text [7]'s five cells of 0/0 under Formal Verification: confirmed from SIDE-kernel v1.8's build record (run 38197671140, relay
            data/b653_runner_SIDE-kernel.txt :186-:241, every terminal's print) and the files at v1.8 (70aba3c): each cell's file or
            chain read for 'sorry' in code and for axiom declarations, comments stripped; a cell read otherwise takes the figures.
A field kept as its marker by an answer stays, and the bank lists it; any other marker left refuses the write.
(4)(d): tools/class_scheme.py's scheme_of on the source and on the edition, printed; texts [7] and [9] are written only on STAGE.
No line of a source, a text or an edition is printed; the identifiers are never read out.
"""
import collections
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
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b775_worklist as K      # noqa: E402
import b775_edition as E       # noqa: E402
import b775_fields as FLD      # noqa: E402
import class_scheme as CS      # noqa: E402
import b775_rows as RW         # noqa: E402

NL = '\n'
ANSWERS_RELAY = 'data/b775_fill_answers.json'
EBANK, EJSON = 'data/b775_editions.txt', 'data/b775_editions.json'
P7BANK = 'data/b775_p7cells.txt'
REACH, ROWS = 'data/b775_reach.json', 'data/b775_rows.json'
RCURVE, RCURVE_LINE = 'data/b773_rcurve_rerun.txt', 1639
RCURVE_RX = re.compile(r'POINTS (\d+), ON EACH OF THE TWO FORMS')
THREE = 'propext, Classical.choice and Quot.sound'
STANDARD = ('propext', 'Classical.choice', 'Quot.sound')
VERSIONS = {
    'major': dict(P1='v3.0', P2='v1.0', P3='v6.0', P4='v3.0.0', P5='v3.0', P6='v3.0', P7='v4.0', P8='v3.0', P9='v3.0', P10='v1.0',
                  P11='v1.0', P12='v1.0', P13='v2.0', P14='v1.0.0', P15='v2.0.0', P16='v1.0.0', P17='v1.0', P18='v2.0'),
    'minor': dict(P1='v2.1', P2='v0.3', P3='v6.0', P4='v2.6.0', P5='v2.4', P6='v2.4', P7='v3.4', P8='v2.4', P9='v2.4', P10='v0.8',
                  P11='v0.6', P12='v0.20', P13='v1.3', P14='v0.10.0', P15='v1.2.0', P16='v0.3.0', P17='v0.3', P18='v1.5'),
}
OPTIONS = dict(versions=('major', 'minor'), l189=('digest', 'held'), ax_unreached=('note', 'marker', 'held'), ax_narrower=('none', 'note'),
               limap_deposit=('none', 'marker'), this_edition=('file', 'date', 'marker'), p2_pins=('follow', 'stay', 'held'),
               p3_ids=('marker', 'excepted', 'held'), selfcites=('marker', 'excepted', 'held'))
# ### data/b775_put_6.json: the lines of each edition (as composed and filled) that carry an identifier from the source, named in the
# ### questions; read 2026-12-02T13:44:22Z by a scratch reader over the dry editions, counts and numbers alone. No other line may carry one.
PUT6 = 'data/b775_put_6.json'
ID_LINES = dict(P3=(9, 10, 2278, 2279), P4=(243, 245), P5=(178, 180), P6=(180,), P7=(287,), P8=(217, 221), P9=(268, 270))
_IDS = {}


def live_ids():
    """the four needles as the act's committed scan reads them, read once per run; never printed."""
    if not _IDS:
        import b775_address_scan as AS
        _IDS.update(name=AS.author_name(), orcid=AS.author_orcid(), address=AS.previous_address(), previous=AS.previous_username())
    return _IDS


def ids_apply(key, t, ans, ids, lines=None):
    """(text, the lines carrying an identifier, the markers written) by the answer; raises ValueError on any refusal. `ids` the needles,
    `lines` a stand-in for ID_LINES (controls alone)."""
    lines = ID_LINES if lines is None else lines
    low = dict((k, v.lower()) for k, v in ids.items())
    hit, bad = [], []
    for i, l in enumerate(t.split(NL), 1):
        ll = l.lower()
        kinds = [k for k in ('name', 'orcid', 'address', 'previous') if low[k] and low[k] in ll]
        if kinds:
            hit.append(i)
            if 'address' in kinds:
                bad.append(i)
    if bad:
        raise ValueError('the previous address at %d line(s): no answer covers it' % len(bad))
    if not hit:
        return t, [], []
    if tuple(hit) != tuple(lines.get(key, ())):
        raise ValueError('an identifier at %d line(s), the question naming %d for this text: the lines differ' % (len(hit), len(lines.get(key, ()))))
    a = ans['p3_ids'] if key == 'P3' else ans['selfcites']
    if a == 'held':
        raise ValueError('HELD: %d line(s) carrying an identifier, held by the answer on %s' % (len(hit), PUT6))
    if a == 'excepted':
        raise ValueError('%d line(s) carrying an identifier and the act`s scan takes no exception at this act' % len(hit))
    out = re.sub(re.escape(ids['name']), '‹AUTHOR›', t, flags=re.I)
    out = out.replace(ids['orcid'], '‹ORCID›')
    # ### the previous name stands on a named line only within the name the marker takes; standing apart, it is left and refuses
    left = [i for i, l in enumerate(out.split(NL), 1) if any(low[k] and low[k] in l.lower() for k in ('name', 'orcid', 'previous'))]
    if left:
        raise ValueError('an identifier left after its marker at %d line(s)' % len(left))
    kept = [m for m in ('AUTHOR', 'ORCID') if '‹%s›' % m in out and '‹%s›' % m not in t]
    return out, hit, kept
# ### data/b775_put_5.json, its first option, taken by the author's word of 2026-12-02 (data/b775_author_words_preseal.txt): text [2]'s
# ### pins rows and its table's opening line, each OLD standing once in the composition and each pair read in the bank before it is applied
PUT5 = 'data/b775_put_5.json'
P2_PINS = (
    ("| SIDE-explicit-formula v0.46 | `ffefddc6`; closing build from source, run 45521560784 |",
     "| SIDE-explicit-formula v0.47 | `f1bb361f`; the tag's build, run 46696087455, its cache restored |"),
    ("| SIDE-kernel v1.8 | `70aba3c`; one statement, the barrier of §1 |",
     "| SIDE-kernel v1.9 | `4705c56`; one statement, the barrier of §1 |"),
    ("by the tag's closing build from source", "by the build at the tag"),
)


def pins_in_bank(bank_text):
    """each pair of P2_PINS read in the bank: the OLD in the question, the NEW once in the first option; raises otherwise."""
    q = json.loads(bank_text)['questions'][0]
    opt = q['options'][0]['description']
    for old, new in P2_PINS:
        if old not in q['question'] or opt.count(new) != 1:
            raise ValueError('a line of the pins not read in the bank as the first option gives it')
    return True


def apply_pins(t):
    """the three lines of P2_PINS applied, each OLD standing once; returns (text, the line each stood at)."""
    at = []
    for old, new in P2_PINS:
        hit = [i for i, l in enumerate(t.split(NL), 1) if old in l]
        t = apply_part(t, old, new)
        at.append(hit[0])
    return t, at
# ### the registry lines the book's DEPOSIT cells rest on, each confirmed by its words at the papers' HEAD before it is cited
REG_EF = (925, ('SIDE-explicit-formula', 'NONE'))
REG_LI = (567, ('| SIDE-li-map |',))
DEPOSIT_EF = 'none; the registry`s deposit pin for this kernel reads NONE (REGISTRY :925)'.replace('`', "'")
DEPOSIT_LI = 'none; the registry names this kernel`s public repository and no deposit (REGISTRY :567)'.replace('`', "'")
# ### text [7]'s cells: the file of each, at SIDE-kernel v1.8
SK18 = ('SIDE-kernel', '70aba3cd739270e354278a8b4eb439f5349e5495')
SK18_BUILD = ('data/b653_runner_SIDE-kernel.txt', 186, 241, 38197671140)
P7_CELLS = (('`StructuralCount.lean`', ('StructuralCount.lean',)), ('`PoissonExhaustion.lean`', ('PoissonExhaustion.lean',)),
            ('`ProductFormula` chain', ('ProductFormula*',)), ('`Layer1.lean`', ('Layer1.lean',)),
            ('`TheBridgeComplete.lean`', ('TheBridgeComplete.lean',)))
SCHEME_GATED = ('P7', 'P9')
# ### text [2]'s :13: "each row's tag and line are read again by the act's row tool and the cells follow the tool; a declaration the tool
# ### does not find at the later tag stops the edition" -- the row tool's 'later' read of each row (data/b775_rows.json), AT, the tag moved
FOLLOW = ('P2',)


def follow_later(key, L, rows):
    """each row of `key` carrying a later read: its kernel cell's stated tag moved to the tag the row tool read it at; returns
    [(kernel, old tag, new tag)] moved. Any later read not AT, any row not at its line, any old tag not named once in its cell refuses."""
    moved = []
    mine = [r for r in rows if r['key'] == key]
    for r in mine:
        lt = r.get('later')
        if not lt:
            continue
        if lt.get('verdict') != 'AT':
            raise ValueError('the row %s at :%d reads %s at the later tag: the edition stops' % (r['label'], r['line'], lt.get('verdict')))
        parts = cells_of(L[r['line'] - 1])
        if parts is None or parts[1].strip() != r['label']:
            raise ValueError('the row at :%d is not the row of label %s' % (r['line'], r['label']))
        kc = parts[4]
        for k, new in sorted(lt['refs'].items()):
            olds = [x[1] for x in r['kernels'] if x[0] == k]
            if len(olds) != 1:
                raise ValueError('the row at :%d names %s %d times in its read' % (r['line'], k, len(olds)))
            old = '%s %s' % (k, olds[0])
            if kc.count(old) != 1:
                raise ValueError('the kernel cell at :%d names %s %d times' % (r['line'], old, kc.count(old)))
            kc = kc.replace(old, '%s %s' % (k, new))
            moved.append((k, olds[0], new))
        parts[4] = kc
        L[r['line'] - 1] = '|'.join(parts)
    stale = [r for r in mine if not r.get('later') and any(x[0] in RW.ACT_TAGS and x[1] != RW.ACT_TAGS[x[0]][0] for x in r['kernels'])]
    if stale:
        raise ValueError('%d rows of the text state an earlier tag and carry no later read (the first :%d)' % (len(stale), stale[0]['line']))
    return moved


def die(w):
    sys.exit('### %s -- NOTHING WRITTEN' % w)


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def rel(p):
    return os.path.join(RELAY, *p.split('/'))


def jload(p):
    return json.load(io.open(rel(p), encoding='utf-8'))


# ================================================================================ NAMES
def new_path(src_path, version):
    """the edition's file beside its source: the source's stem, its own version suffix dropped, and the new version's figures joined
    by underscores (as day1/Which_Structure_Confines_v2_5_0.md)."""
    if not re.match(r'^v\d+(\.\d+)+$', version):
        raise ValueError('a version not of the form v<n>.<n>[.<n>]: %s' % version)
    stem = re.sub(r'(_v\d+(_\d+)*)?\.md$', '', src_path)
    return '%s_%s.md' % (stem, version.replace('.', '_'))


# ================================================================================ THE CELLS OF A ROW
def cells_of(line):
    """the cells of a table row split on unescaped pipes, or None where the line is not a row of seven cells."""
    if not line.startswith('|'):
        return None
    parts = re.split(r'(?<!\\)\|', line)
    if len(parts) != 9 or parts[-1].strip() != '':
        return None
    return parts


def add_status_note(line, note):
    """the row with `note` added at the end of its seventh (Status) cell, every other byte as it stood; None if not a row of seven."""
    parts = cells_of(line)
    if parts is None:
        return None
    st = parts[7]
    lead = st[:len(st) - len(st.lstrip(' '))]
    body = st.strip(' ')
    parts[7] = lead + body.rstrip('.') + note + ' '
    return '|'.join(parts)


# ================================================================================ THE AXIOM FIELD
def ax_profile(found_profiles):
    return THREE if found_profiles and all(tuple(p) == STANDARD for p in found_profiles) else 'no axiom beyond ' + THREE


def fill_ax(line, profile, partial):
    """the AX marker of one line filled by its form: '(‹AX›)' (A), 'share: ‹AX›' (B), or a sentence of its own (C)."""
    q = ' for each row printed at its tag' if partial else ''
    if '(‹AX›)' in line:
        return line.replace('(‹AX›)', '(%s%s)' % (profile, q), 1), 'A'
    if 'share: ‹AX›' in line:
        return line.replace('share: ‹AX›', 'share: %s%s' % (profile, q), 1), 'B'
    if '‹AX›' in line:
        who = 'Each row printed at its tag' if partial else 'Each row'
        return line.replace('‹AX›', '%s depends on %s.' % (who, profile), 1), 'C'
    return line, None


def narrow_words(p):
    p = tuple(p)
    if not p:
        return '; its print names no axiom'
    return '; its print names %s alone' % (' and '.join(p) if len(p) <= 2 else ', '.join(p[:-1]) + ' and ' + p[-1])


def unreached_words(names, all_of_row, outcome):
    where = 'any banked print at its commit' if outcome == 'NO PRINT RECORD AT THE TAG' else 'the print of the build at its tag'
    if all_of_row:
        return '; its axioms are not in %s' % where
    return '; the axioms of %s are not in %s' % (', '.join('`%s`' % n for n in names), where)


# ================================================================================ BLOCK F
def block_f(text_bytes):
    """text [2]'s BLOCK F keys: [(id, old line, new line)]."""
    P = E.parse(text_bytes)
    out = []
    for it in P['items']:
        if it['block'] == 'F':
            if not it['old'] or not it['new'] or len(it['old']) != 1 or len(it['new']) != 1:
                raise ValueError('a BLOCK F key at :%d not of one OLD line and one NEW line' % it['at'])
            out.append((it['head'][0], it['old'][0], it['new'][0]))
    return out


def apply_part(text, old, new):
    n = text.count(old)
    if n != 1:
        raise ValueError('an OLD standing %d times, not once' % n)
    return text.replace(old, new, 1)


# ================================================================================ TEXT [7]'S CELLS
def strip_lean_comments(s):
    out, i, depth, n = [], 0, 0, len(s)
    while i < n:
        if depth == 0 and s.startswith('--', i):
            j = s.find('\n', i)
            i = n if j < 0 else j
            continue
        if s.startswith('/-', i):
            depth += 1
            i += 2
            continue
        if depth and s.startswith('-/', i):
            depth -= 1
            i += 2
            continue
        if depth == 0 and s[i] == '"':
            j = i + 1
            while j < n and s[j] != '"':
                j += 2 if s[j] == '\\' else 1
            out.append('""')
            i = j + 1
            continue
        if depth == 0:
            out.append(s[i])
        i += 1
    return ''.join(out)


AXIOM_DECL = re.compile(r'(?m)^\s*(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|unsafe)\s+)*axiom\s+\S')
SORRY = re.compile(r'(?<![\w.])sorry(?![\w.])')


def file_figures(text):
    c = strip_lean_comments(text)
    return len(SORRY.findall(c)), len(AXIOM_DECL.findall(c))


def build_terminals(lines):
    out = {}
    for l in lines:
        m = re.match(r'^\s+(\S+)\s+(DERIVES|\S+)\s+\[([^\]]*)\]\s*$', l)
        if m:
            out[m.group(1)] = (m.group(2), FLD.canon(m.group(3).split(',')))
    return out


def lake_libs(text):
    """the libraries a lakefile builds: (the module prefixes its `.submodules` globs take, the roots it names)."""
    return set(re.findall(r'\.submodules\s+`([\w.]+)', text)), set(re.findall(r'roots\s*:=\s*#\[\s*`([\w.]+)', text))


def built_by(path, subs, roots):
    mod = path[:-len('.lean')].replace('/', '.')
    return mod in roots or any(mod.startswith(s + '.') for s in subs)


def p7_read():
    """[(cell, files, sorry, axioms, terminals printed, all DERIVES within the three, built, vacuous, verdict)] and the build's facts.
    A cell whose files declare no terminal of the print is VACUOUS on that arm: its 0/0 rests on the source read and the build's exit."""
    k, c = SK18
    bank, a, z, run = SK18_BUILD
    L = io.open(rel(bank), encoding='utf-8').read().split(NL)
    tail = [l for l in L if l.startswith('### ### **RUN %d' % run)]
    ok_build = bool(tail) and 'BUILD EXIT 0' in tail[0] and 'GATE DERIVES' in tail[0]
    term = build_terminals(L[a - 1:z])
    tree = subprocess.run(['git', '-C', 'D:/' + k, 'ls-tree', '-r', '--name-only', c], capture_output=True)
    if tree.returncode:
        raise ValueError('SIDE-kernel v1.8`s commit not in the clone')
    paths = [p for p in tree.stdout.decode('utf-8', 'replace').split('\n') if p.endswith('.lean')]
    lake = subprocess.run(['git', '-C', 'D:/' + k, 'show', '%s:lakefile.lean' % c], capture_output=True).stdout.decode('utf-8', 'replace')
    subs, roots = lake_libs(lake)
    rows = []
    for cell, pats in P7_CELLS:
        fs = [p for p in paths if any((os.path.basename(p) == q) or (q.endswith('*') and os.path.basename(p).startswith(q[:-1])) for q in pats)]
        fs = [p for p in fs if not p.startswith('legacy/')]
        s_n = a_n = 0
        declared = set()
        for p in fs:
            t = subprocess.run(['git', '-C', 'D:/' + k, 'show', '%s:%s' % (c, p)], capture_output=True).stdout.decode('utf-8', 'replace')
            sn, an = file_figures(t)
            s_n += sn
            a_n += an
            lines = t.replace('\r', '').split('\n')
            for i, l in enumerate(lines, 1):
                if FLD.DECL_RX.search(l):
                    fn = FLD.full_name(lines, i)
                    if fn:
                        declared.add(fn)
        tp = [n for n in term if n in declared]
        within = all(term[n][0] == 'DERIVES' and all(x in STANDARD for x in term[n][1]) for n in tp)
        built = bool(fs) and all(built_by(p, subs, roots) for p in fs)
        if not fs:
            verdict = 'NO FILE'
        elif not built:
            verdict = 'NOT IN THE BUILD'
        elif not ok_build:
            verdict = 'NO BUILD RECORD'
        elif s_n == 0 and a_n == 0 and within:
            verdict = 'CONFIRMED 0/0'
        else:
            verdict = 'READ %d/%d' % (s_n, a_n)
        rows.append(dict(cell=cell, files=fs, sorry=s_n, axioms=a_n, terminals=len(tp), within=within, built=built, vacuous=len(tp) == 0,
                         verdict=verdict))
    return rows, dict(run=run, bank=bank, lines='%d-%d' % (a, z), build_ok=ok_build, terminals=len(term), commit=c[:8],
                      subs=sorted(subs), roots=sorted(roots))


def p7_apply(text, rows):
    """each cell read otherwise takes its figures; returns (text, changed cells)."""
    changed = []
    L = text.split(NL)
    for r in rows:
        if r['verdict'] == 'CONFIRMED 0/0':
            continue
        if not r['verdict'].startswith('READ '):
            raise ValueError('text [7]`s cell %s reads %s at v1.8' % (r['cell'], r['verdict']))
        hit = [i for i, l in enumerate(L) if l.startswith('| %s |' % r['cell']) and l.rstrip().endswith('| 0/0 |')]
        if len(hit) != 1:
            raise ValueError('text [7]`s cell %s found %d times' % (r['cell'], len(hit)))
        i = hit[0]
        L[i] = L[i].rstrip()[:-len('0/0 |')] + '%d/%d |' % (r['sorry'], r['axioms'])
        changed.append(r['cell'])
    return NL.join(L), changed


# ================================================================================ THE FILL
def read_rpoints():
    L = io.open(rel(RCURVE), encoding='utf-8').read().split(NL)
    m = RCURVE_RX.search(L[RCURVE_LINE - 1]) if len(L) >= RCURVE_LINE else None
    if not m:
        raise ValueError('data/b773_rcurve_rerun.txt :1639 does not read its count')
    return m.group(1)


def reg_line(n, words, show):
    b = show('REGISTRY.md')
    L = b.decode('utf-8').split(NL) if b is not None else []
    if len(L) < n or not all(w in L[n - 1] for w in words):
        raise ValueError('REGISTRY :%d does not carry %s at the papers` HEAD' % (n, words))
    return True


def fill(key, comp, text_bytes, ans, date, reach, show, p7rows=None, npath=None, rows=None, pins_bank=None, ids=None, id_lines=None):
    """(edition text, report) for one composition; raises ValueError on any refusal. npath: the edition's own file, for THIS-EDITION;
    rows: data/b775_rows.json's rows, for a text whose cells follow the row tool; pins_bank: a stand-in for the bank, controls alone;
    ids, id_lines: stand-ins for the needles and ID_LINES, controls alone."""
    rep = dict(fields=collections.Counter(), kept=[], notes=[], block_f=[], p7=[], ax_form=[], followed=0, pins=[], ids=[])
    t = comp
    ver = VERSIONS[ans['versions']][key]
    # ### BLOCK F first: its keys are on the composition as composed, the marker BANK inside F-2's OLD
    if key == 'P2':
        for kid, old, new in block_f(text_bytes):
            t = apply_part(t, old, new)
            rep['block_f'].append(kid)
        if len(rep['block_f']) != 2:
            raise ValueError('text [2]`s BLOCK F read %d keys, not two' % len(rep['block_f']))
        if ans['p2_pins'] == 'held':
            raise ValueError('HELD: text [2]`s edition held to the next ruling by the answer on its pins')
        if ans['p2_pins'] == 'follow':
            pins_in_bank(io.open(rel(PUT5), encoding='utf-8').read() if pins_bank is None else pins_bank)
            t, rep['pins'] = apply_pins(t)
    L = t.split(NL)
    moved = []
    if key in FOLLOW:
        if key == 'P2' and ans.get('p2_pins') == 'stay':
            pass    # ### the answer: the cells, the pins and the opening line stand as composed; the closing says so
        elif rows is None:
            raise ValueError('the rows bank not given for a text whose cells follow the row tool')
        else:
            moved = follow_later(key, L, rows)
            rep['followed'] = len(moved)
    elif rows is not None and any(r['key'] == key and r.get('later') for r in rows):
        raise ValueError('a later read for a text with no sentence that its cells follow the tool')
    names = [x for x in reach if x['key'] == key]
    found = [x['profile'] for x in names if x['outcome'] == 'FOUND']
    outside = sorted(set(a for p in found for a in p if a not in STANDARD))
    if outside:
        raise ValueError('a profile outside the three (%s): the edition stops' % ', '.join(outside))
    unreached = [x for x in names if x['outcome'] != 'FOUND']
    if unreached and ans['ax_unreached'] == 'held':
        raise ValueError('HELD: %d names not printed at their tags, the answer holding such an edition' % len(unreached))
    profile = ax_profile(found)
    partial = bool(unreached)
    # ### the Status notes, row by row, by the reach bank's line and label
    by_line = collections.OrderedDict()
    for x in names:
        by_line.setdefault(x['line'], []).append(x)
    for ln, xs in by_line.items():
        parts = cells_of(L[ln - 1])
        if parts is None or parts[1].strip() != xs[0]['label']:
            raise ValueError('the row at :%d is not the row of label %s' % (ln, xs[0]['label']))
        note = ''
        un = [x for x in xs if x['outcome'] != 'FOUND']
        # ### texts [10], [11] and [13] note such a row in their own paragraphs of fields, whichever answer is given
        if un and (ans['ax_unreached'] == 'note' or key in ('P10', 'P11', 'P13')):
            note += unreached_words([x['full'] or x['written'] for x in un], len(un) == len(xs), un[0]['outcome'])
        if ans['ax_narrower'] == 'note':
            for x in xs:
                if x['outcome'] == 'FOUND' and tuple(x['profile']) != STANDARD:
                    note += narrow_words(x['profile']) if len(xs) == 1 else narrow_words(x['profile']).replace('its print', 'the print of `%s`' % x['written'])
        if note:
            L[ln - 1] = add_status_note(L[ln - 1], note)
            rep['notes'].append(xs[0]['label'])
    keep_ax = partial and ans['ax_unreached'] == 'marker' and key not in ('P10', 'P11', 'P13')
    rpoints = read_rpoints() if key in ('P3', 'P10') else None
    for i, l in enumerate(L):
        if '‹' not in l:
            continue
        if '‹VERSION›' in l:
            l = l.replace('‹VERSION›', ver)
            rep['fields']['VERSION'] += 1
        if '‹DATE›' in l:
            rep['fields']['DATE'] += l.count('‹DATE›')
            l = l.replace('‹DATE›', date)
        if '‹AX›' in l:
            if keep_ax:
                rep['kept'].append('AX')
            else:
                l, form = fill_ax(l, profile, partial)
                rep['fields']['AX'] += 1
                rep['ax_form'].append(form)
        if '‹BANK›' in l:
            if key != 'P10':
                raise ValueError('a BANK marker in text %s outside the route' % key)
            l = l.replace('‹BANK›', 'relay data/b773_rcurve_rerun.txt :%d' % RCURVE_LINE)
            rep['fields']['BANK'] += 1
        if '‹R-POINTS›' in l:
            rep['fields']['R-POINTS'] += l.count('‹R-POINTS›')
            l = l.replace('‹R-POINTS›', rpoints)
        if '‹DEPOSIT›' in l:
            if l.startswith('| SIDE-explicit-formula |'):
                reg_line(REG_EF[0], REG_EF[1], show)
                l = l.replace('‹DEPOSIT›', DEPOSIT_EF)
                rep['fields']['DEPOSIT'] += 1
            elif l.startswith('| SIDE-li-map |'):
                if ans['limap_deposit'] == 'none':
                    reg_line(REG_LI[0], REG_LI[1], show)
                    l = l.replace('‹DEPOSIT›', DEPOSIT_LI)
                    rep['fields']['DEPOSIT'] += 1
                else:
                    rep['kept'].append('DEPOSIT')
            else:
                raise ValueError('a DEPOSIT marker on a row of no kernel the route reads')
        if '‹THIS-EDITION›' in l:
            a = ans['this_edition']
            if a == 'marker':
                rep['kept'].append('THIS-EDITION')
            else:
                if a == 'file' and not npath:
                    raise ValueError('THIS-EDITION by its file with no file named')
                w = ('This edition is %s, of %s, in the file `%s`, and is not deposited.' % (ver, date, npath)
                     if a == 'file' else 'This edition is %s, of %s, and is not deposited.' % (ver, date))
                l = l.replace('‹THIS-EDITION›', w)
                rep['fields']['THIS-EDITION'] += 1
        L[i] = l
    t = NL.join(L)
    for k, old, new in sorted(set(moved)):
        if ('%s %s' % (k, old)) in t:
            raise ValueError('%s %s still named after the cells followed the tool' % (k, old))
    if key == 'P7':
        rows = p7rows if p7rows is not None else p7_read()[0]
        t, ch = p7_apply(t, rows)
        rep['p7'] = ch
    t, rep['ids'], idk = ids_apply(key, t, ans, live_ids() if ids is None else ids, id_lines)
    rep['kept'] += idk
    left = sorted(set(E.FIELD_RX.findall(t)))
    unexpected = [f for f in left if f not in rep['kept']]
    if unexpected:
        raise ValueError('markers left that no answer keeps: %s' % unexpected)
    return t, rep


# ================================================================================ THE ROUTES
def load_answers(path, relay_only):
    p = os.path.abspath(path)
    if relay_only and os.path.normcase(p) != os.path.normcase(os.path.abspath(rel(ANSWERS_RELAY))):
        die('THE WRITE ROUTE TAKES ITS ANSWERS FROM %s ALONE' % ANSWERS_RELAY)
    a = json.load(io.open(p, encoding='utf-8'))
    vals = a.get('answers', a)
    for k, opts in OPTIONS.items():
        v = vals.get(k)
        v = v.get('value') if isinstance(v, dict) else v
        if v not in opts:
            die('THE ANSWER %s READS %r, NOT ONE OF %s' % (k, v, opts))
        vals[k] = v
    return vals


def one(key, got, show, ans, date, reach, writing, rows=None):
    """compose, compare, fill and check one text; returns a row for the bank and the edition bytes (None where refused)."""
    rows = rows if rows is not None else jload(ROWS)['rows']
    r, cb = E.compose_one(key, got[key], show)
    s = r.get('source') or {}
    row = dict(key=key, title=E.wanted()[key][2], source=s.get('path'), verdict=None, composition=r.get('composition'),
               expected=r.get('expected'), held=[h['id'] for h in r.get('held', [])], version=VERSIONS[ans['versions']][key], date=date)
    v = r['verdict']
    held_ok = key == 'P3' and row['held'] == ['L-189'] and ans['l189'] == 'digest'
    eq = cb is not None and r.get('composition') and r['composition']['sha256'] == (r.get('expected') or {}).get('sha256')
    if not (v == 'EQUAL' or (held_ok and eq and not r['anomalies'])):
        row['verdict'] = 'NOT WRITTEN: %s' % v
        return row, None
    row['new_path'] = new_path(s['path'], row['version'])
    try:
        text, rep = fill(key, cb.decode('utf-8'), got[key], ans, date, reach, show, npath=row['new_path'], rows=rows)
    except ValueError as e:
        row['verdict'] = 'NOT WRITTEN: %s' % e
        return row, None
    eb = text.encode('utf-8')
    if not text.endswith(NL) or b'\r' in eb:
        row['verdict'] = 'NOT WRITTEN: the edition`s closing newline or line ends'
        return row, None
    src_text = (show(s['path']) or b'').decode('utf-8')
    sc_src, sc_ed = CS.scheme_of(src_text), CS.scheme_of(text)
    row['scheme'] = dict(source=list(sc_src), edition=list(sc_ed), source_declared=CS.declared_scheme(src_text))
    if key in SCHEME_GATED and sc_ed[0] != 'STAGE':
        row['verdict'] = 'NOT WRITTEN: class_scheme reads %s for the edition, STAGE wanted' % (sc_ed[0],)
        return row, None
    row.update(edition=dict(lines=text.count(NL), bytes=len(eb), sha256=sha(eb)), fields=dict(rep['fields']), kept=rep['kept'],
               notes=rep['notes'], block_f=rep['block_f'], p7=rep['p7'], ax_form=rep['ax_form'], followed=rep['followed'], pins=rep['pins'],
               ids=rep['ids'])
    if show(row['new_path']) is not None or os.path.exists(os.path.join(K.PP, *row['new_path'].split('/'))):
        row['verdict'] = 'NOT WRITTEN: the new file already stands'
        return row, None
    row['verdict'] = 'TO WRITE' if writing else 'READY'
    return row, eb


def row_line(r):
    e, c = r.get('edition') or {}, r.get('composition') or {}
    return ('%-4s %s -> %s %s | composition %s | edition %s lines, %s B, %s | fields %s | kept %s | notes %d | cells followed %s | pins at '
            '%s | identifier markers at %s | F %s | p7 %s | scheme %s | %s'
            % (r['key'], r.get('source'), r.get('new_path', '-'), r.get('version'), (c.get('sha256') or '-')[:16], e.get('lines', '-'),
               e.get('bytes', '-'), (e.get('sha256') or '-')[:16], r.get('fields', {}), r.get('kept', []), len(r.get('notes', [])),
               r.get('followed', 0), r.get('pins', []), r.get('ids', []), r.get('block_f', []), r.get('p7', []),
               (r.get('scheme') or {}).get('edition', '-'), r['verdict']))


def route_run(which, indir, ans_path, writing):
    ans = load_answers(ans_path, writing)
    if writing and which == 'all':
        die('THE WRITE ROUTE TAKES ONE KEY')
    want = E.wanted()
    got, _ = E.find(indir, want)
    show = E.pp_show_head()
    reach = jload(REACH)['names']
    date = time.strftime('%Y-%m-%d', time.gmtime())
    rows = []
    for k in (E.KEYS if which == 'all' else [which]):
        if k not in got:
            rows.append(dict(key=k, verdict='NOT FOUND'))
            print('%-4s NOT FOUND' % k)
            continue
        row, eb = one(k, got, show, ans, date, reach, writing)
        if writing and eb is not None:
            row = write_edition(row, eb, show)
        rows.append(row)
        print(row_line(row))
    n = collections.Counter(r['verdict'].split(':')[0] for r in rows)
    print('### ### **THE EDITIONS, %s: %s ; DATE %s.**' % ('WRITE' if writing else 'DRY', ' ; '.join('%s %d' % kv for kv in sorted(n.items())), date))
    return 0 if all(not r['verdict'].startswith('NOT') for r in rows) else 1


def write_edition(row, eb, show):
    pp = K.PP
    dst = os.path.join(pp, *row['new_path'].split('/'))
    st = subprocess.run(['git', '-C', pp, 'status', '--porcelain', '--', row['source']], capture_output=True).stdout.decode().strip()
    if st:
        row['verdict'] = 'NOT WRITTEN: the source is not clean in the papers` tree'
        return row
    if os.path.exists(dst):
        row['verdict'] = 'NOT WRITTEN: the new file already stands'
        return row
    with open(dst, 'xb') as f:
        f.write(eb)
    back = open(dst, 'rb').read()
    st2 = subprocess.run(['git', '-C', pp, 'status', '--porcelain', '--', row['source']], capture_output=True).stdout.decode().strip()
    row['read_back'] = sha(back) == row['edition']['sha256']
    row['source_unchanged'] = st2 == ''
    row['written_at'] = utc()
    row['verdict'] = 'WRITTEN' if row['read_back'] and row['source_unchanged'] else 'WRITTEN, READ BACK DIFFERS'
    bank_row(row)
    return row


def bank_row(row):
    try:
        J = jload(EJSON)
    except (OSError, ValueError):
        J = dict(act='b775', rows={})
    J['rows'][row['key']] = row
    J['at'] = utc()
    s = json.dumps(J, ensure_ascii=False, indent=1) + NL
    with open(rel(EJSON) + '.tmp', 'wb') as f:
        f.write(s.encode('utf-8'))
    os.replace(rel(EJSON) + '.tmp', rel(EJSON))
    W = ['b775 -- (R385)(4): THE EDITIONS WRITTEN, EACH BESIDE ITS SOURCE, by tools/b775_write.py write (%s); no line of an edition in '
         'this bank' % J['at'], '', '### rows: key | source -> the new file, version | the composition`s sha256 | the edition | the fields '
         'filled | markers kept | Status notes | BLOCK F | text [7]`s cells | class_scheme | verdict', '']
    for k in E.KEYS:
        if k in J['rows']:
            W.append('  ' + row_line(J['rows'][k]))
    W += ['', '### ### **EDITIONS WRITTEN %d OF %d.**' % (sum(1 for r in J['rows'].values() if r['verdict'] == 'WRITTEN'), len(E.KEYS))]
    with open(rel(EBANK) + '.tmp', 'wb') as f:
        f.write((NL.join(W) + NL).encode('utf-8'))
    os.replace(rel(EBANK) + '.tmp', rel(EBANK))


def route_p7(bank):
    rows, facts = p7_read()
    L = ['b775 -- (R385)(4)(b), TEXT [7]`S FIVE CELLS OF 0/0 UNDER FORMAL VERIFICATION, READ AGAINST SIDE-kernel v1.8 (%s)' % utc(), '',
         '### the build record: run %d, relay %s :%s (build exit 0 and gate DERIVES read from its verdict: %s ; terminals printed %d) ; the '
         'files at %s by git show in the clone, comments stripped, `sorry` in code and axiom declarations counted' % (
             facts['run'], facts['bank'], facts['lines'], facts['build_ok'], facts['terminals'], facts['commit']), '',
         '### the lakefile at %s builds the submodules of %s and the roots %s; a cell`s files are read as built where each falls under them' % (
             facts['commit'], ', '.join(facts['subs']) or 'none', ', '.join(facts['roots']) or 'none'), '',
         '## cell | files at v1.8 | sorry | axiom declarations | the build`s terminals declared in them, each DERIVES within the three | built '
         'by the lakefile`s globs | verdict']
    for r in rows:
        L.append('  %s | %s | %d | %d | %s | %s | %s' % (
            r['cell'], ', '.join(r['files']) or 'none', r['sorry'], r['axioms'],
            ('0, VACUOUS ON THIS ARM' if r['vacuous'] else '%d, %s' % (r['terminals'], 'WITHIN' if r['within'] else 'NOT WITHIN')),
            'yes' if r['built'] else 'no', r['verdict']))
    ok = [r for r in rows if r['verdict'] == 'CONFIRMED 0/0']
    v = ('### ### **TEXT [7]`S CELLS: CONFIRMED %d OF %d, %d OF THEM VACUOUS ON THE TERMINAL ARM (no terminal of the print declared in the '
         'cell`s files, its 0/0 resting on the source read and the build`s exit alone).**' % (len(ok), len(rows), sum(1 for r in ok if r['vacuous'])))
    L += ['', v]
    print(NL.join(L))
    if bank:
        with open(rel(P7BANK) + '.tmp', 'wb') as f:
            f.write((NL.join(L) + NL).encode('utf-8'))
        os.replace(rel(P7BANK) + '.tmp', rel(P7BANK))
        print('written %s' % P7BANK)
    return 0


# ================================================================================ THE PLANTED CONTROLS
def route_controls():
    cases = []
    # ### synthetic needles in place of the live ones: the controls read no identifier and call no remote
    _IDS.clear()
    _IDS.update(name='Planted Author Name', orcid='0000-0002-1825-0097', address='planted.address@example.invalid',
                previous='Planted Previous Name')

    def case(w, f):
        try:
            v = bool(f())
        except Exception as e:      # noqa: BLE001 -- a control that raises reads NOT AS WANTED with its reason
            v = False
            w += ' [raised %s]' % type(e).__name__
        cases.append((w, v))

    def raises(f, words):
        try:
            f()
        except ValueError as e:
            return words in str(e)
        return False

    case('a three-figure version named with underscores beside a bare source',
         lambda: new_path('day1/Which_Structure_Confines.md', 'v3.0.0') == 'day1/Which_Structure_Confines_v3_0_0.md')
    case('a versioned source`s own suffix dropped', lambda: new_path('day1/ONE_PAGE_PROOF_v2_0.md', 'v3.0') == 'day1/ONE_PAGE_PROOF_v3_0.md')
    case('a version of another form refused', lambda: raises(lambda: new_path('a.md', '3.0'), 'not of the form'))
    row = '| C1 | the claim \\| with a pipe | `A.b` | K v1 | `F.lean` :3 | DERIVES | derived |'
    case('a Status note at the seventh cell, an escaped pipe kept',
         lambda: add_status_note(row, '; X') == '| C1 | the claim \\| with a pipe | `A.b` | K v1 | `F.lean` :3 | DERIVES | derived; X |')
    case('a line of six cells refused as a row', lambda: add_status_note('| a | b | c | d | e | f |', '; X') is None)
    case('AX form A filled, the qualifier where a row is unprinted',
         lambda: fill_ax('read from the build (‹AX›).', THREE, True)[0] == 'read from the build (%s for each row printed at its tag).' % THREE)
    case('AX form B filled', lambda: fill_ax('The axiom profile the rows share: ‹AX›.', THREE, False)[0] == 'The axiom profile the rows share: %s.' % THREE)
    case('AX form C a sentence', lambda: fill_ax('names). ‹AX› A grade', 'no axiom beyond ' + THREE, False) ==
         ('names). Each row depends on no axiom beyond %s. A grade' % THREE, 'C'))
    case('the profile: every printed row the three', lambda: ax_profile([list(STANDARD), list(STANDARD)]) == THREE)
    case('the profile: one narrower row', lambda: ax_profile([list(STANDARD), ['propext']]) == 'no axiom beyond ' + THREE)
    case('a part OLD standing twice refused', lambda: raises(lambda: apply_part('ab ab', 'ab', 'c'), 'standing 2 times'))
    case('a part OLD absent refused', lambda: raises(lambda: apply_part('ab', 'x', 'c'), 'standing 0 times'))
    case('a part OLD once replaced', lambda: apply_part('a, b, c', ', b', '') == 'a, c')
    case('a comment`s sorry not counted, a code sorry counted, an axiom declared counted',
         lambda: file_figures('-- sorry\n/- sorry /- nested -/ sorry -/\ntheorem t : True := sorry\naxiom ax : False\n"sorry"\n') == (1, 1))
    case('no sorry and no axiom in a clean file', lambda: file_figures('theorem t : True := trivial\n-- axiom x\n') == (0, 0))
    case('the build record`s terminal rows read', lambda: build_terminals(["  A.b    DERIVES    ['Classical.choice', 'Quot.sound', 'propext']",
                                                                          '### head']) == {'A.b': ('DERIVES', STANDARD)})
    case('the unreached words for a whole row', lambda: unreached_words(['x'], True, 'UNREACHED') == '; its axioms are not in the print of the build at its tag')
    case('the unreached words for a row with no print record', lambda: 'any banked print at its commit' in unreached_words(['x'], True, 'NO PRINT RECORD AT THE TAG'))
    case('the narrower words', lambda: narrow_words(['propext']) == '; its print names propext alone' and narrow_words([]) == '; its print names no axiom')
    case('the R-curve count read at its line', lambda: read_rpoints() == '750')
    # ### a synthetic text through fill(): fields, notes, and the refusals
    comp = NL.join(['# T', '', '‹VERSION›, ‹DATE›', '', 'The axiom profile of the rows is read from the build (‹AX›).', '',
                    '| L1 | claim | `A.x` | K v1 | `F.lean` :1 | DERIVES | derived |',
                    '| L2 | claim | `A.y` | K v1 | `F.lean` :2 | DERIVES | derived |', ''])
    reach = [dict(key='P5', label='L1', line=7, outcome='FOUND', profile=list(STANDARD), written='A.x', full='A.x'),
             dict(key='P5', label='L2', line=8, outcome='UNREACHED', profile=None, written='A.y', full='A.y')]
    base = dict(versions='major', l189='digest', ax_unreached='note', ax_narrower='none', limap_deposit='none', this_edition='file')
    t, rep = fill('P5', comp, b'', base, '2026-12-02', reach, None)
    case('the synthetic fill: version and date', lambda: '\nv3.0, 2026-12-02\n' in t)
    case('the synthetic fill: AX with its qualifier', lambda: '(%s for each row printed at its tag)' % THREE in t)
    case('the synthetic fill: one Status note on the unprinted row alone',
         lambda: rep['notes'] == ['L2'] and 'derived; its axioms are not in the print of the build at its tag |' in t)
    case('the synthetic fill: no marker left', lambda: '‹' not in t)
    case('ax_unreached held refuses the text', lambda: raises(lambda: fill('P5', comp, b'', dict(base, ax_unreached='held'), 'd', reach, None), 'HELD'))
    t2, rep2 = fill('P5', comp, b'', dict(base, ax_unreached='marker'), 'd', reach, None)
    case('ax_unreached marker keeps AX and adds no note', lambda: rep2['kept'] == ['AX'] and rep2['notes'] == [] and '‹AX›' in t2)
    bad = comp.replace('| L1 |', '| L9 |')
    case('a row whose label differs at its line refused', lambda: raises(lambda: fill('P5', bad, b'', base, 'd', reach, None), 'not the row of label'))
    case('a marker no route fills refused', lambda: raises(lambda: fill('P5', comp + '‹ODD›\n', b'', base, 'd', reach, None), 'markers left'))
    case('a BANK marker outside text [10] refused', lambda: raises(lambda: fill('P5', comp + '‹BANK›\n', b'', base, 'd', reach, None), 'outside the route'))
    case('p7 cells: a cell read otherwise takes its figures',
         lambda: p7_apply('| `Layer1.lean` | x | 0/0 |', [dict(cell='`Layer1.lean`', verdict='READ 1/0', sorry=1, axioms=0)]) ==
         ('| `Layer1.lean` | x | 1/0 |', ['`Layer1.lean`']))
    case('class_scheme`s own fixtures hold, both polarities', lambda: CS.self_test(verbose=False) is True)
    lk = 'lean_lib Kernel where\n  globs := #[.submodules `Kernel]\nlean_lib Bridge where\n  globs := #[.submodules `Bridge]\nlean_lib M where\n  roots := #[`MetaKernel]\n'
    case('the lakefile`s libraries read: two submodule globs and one root', lambda: lake_libs(lk) == ({'Kernel', 'Bridge'}, {'MetaKernel'}))
    case('a file under a glob built, a root built, a file under none not built',
         lambda: built_by('Kernel/Layer1.lean', *lake_libs(lk)) and built_by('MetaKernel.lean', *lake_libs(lk))
         and not built_by('legacy/Layer1.lean', *lake_libs(lk)) and not built_by('KernelX/A.lean', *lake_libs(lk)))
    # ### the cells following the row tool (text [2]'s rule), on a synthetic row
    fl = ['| §1 | a claim | `A.x` | SIDE-explicit-formula v0.46 | `F.lean` :3 | DERIVES | derived |']
    frow = dict(key='P2', label='§1', line=1, kernels=[['SIDE-explicit-formula', 'v0.46', 'ffefddc0']],
                later=dict(refs={'SIDE-explicit-formula': 'v0.47'}, verdict='AT', why=[]))
    case('a row with a later read AT: its cell moves to the later tag, the rest of the row as it stood',
         lambda: follow_later('P2', list(fl), [frow]) == [('SIDE-explicit-formula', 'v0.46', 'v0.47')])
    case('the moved row`s text', lambda: (lambda L: (follow_later('P2', L, [frow]), L[0])[1])(list(fl)) ==
         '| §1 | a claim | `A.x` | SIDE-explicit-formula v0.47 | `F.lean` :3 | DERIVES | derived |')
    case('a later read not AT stops the edition',
         lambda: raises(lambda: follow_later('P2', list(fl), [dict(frow, later=dict(frow['later'], verdict='MISS'))]), 'the edition stops'))
    case('an old tag named twice in its cell refused',
         lambda: raises(lambda: follow_later('P2', [fl[0].replace('v0.46 |', 'v0.46, SIDE-explicit-formula v0.46 |')], [frow]), 'names SIDE-explicit-formula v0.46 2 times'))
    case('a row stating an earlier tag with no later read refused',
         lambda: raises(lambda: follow_later('P2', list(fl), [dict(frow, later=None)]), 'carry no later read'))
    case('a later read on a text with no following sentence refused',
         lambda: raises(lambda: fill('P5', comp, b'', base, 'd', reach, None, rows=[dict(frow, key='P5')]), 'no sentence'))
    case('a profile outside the three stops the edition',
         lambda: raises(lambda: fill('P5', comp, b'', base, 'd', [dict(reach[0], profile=['propext', 'sorryAx'])], None), 'outside the three'))
    # ### text [2]'s pins, by the author's word on data/b775_put_5.json
    syn = NL.join(['x', 'the profile, by the tag`s closing build from source.'.replace('`', "'"), P2_PINS[0][0], P2_PINS[1][0], ''])
    case('the pins applied: three lines, each at its line, every other byte kept',
         lambda: apply_pins(syn) == (NL.join(['x', 'the profile, by the build at the tag.', P2_PINS[0][1], P2_PINS[1][1], '']), [3, 4, 2]))
    case('a pins OLD absent refused', lambda: raises(lambda: apply_pins(syn.replace('v1.8', 'v1.7')), 'standing 0 times'))
    case('the live bank carries the three pairs as its first option gives them', lambda: pins_in_bank(io.open(rel(PUT5), encoding='utf-8').read()))
    case('a bank whose first option lacks a NEW refused',
         lambda: raises(lambda: pins_in_bank(io.open(rel(PUT5), encoding='utf-8').read().replace('its cache restored', 'restored')), 'not read in the bank'))
    case('p7 cells: a cell not in the build refused, not rewritten',
         lambda: raises(lambda: p7_apply('| `Layer1.lean` | x | 0/0 |', [dict(cell='`Layer1.lean`', verdict='NOT IN THE BUILD', sorry=0, axioms=0)]),
                        'reads NOT IN THE BUILD'))
    case('THIS-EDITION by its file names the file', lambda: 'in the file `day1/X_v6_0.md`, and is not deposited.' in
         fill('P5', comp + '‹THIS-EDITION›\n', b'', base, '2026-12-02', reach, None, npath='day1/X_v6_0.md')[0])
    case('THIS-EDITION by its file with no file named refused',
         lambda: raises(lambda: fill('P5', comp + '‹THIS-EDITION›\n', b'', base, 'd', reach, None), 'no file named'))
    case('THIS-EDITION kept by the marker answer', lambda: fill('P5', comp + '‹THIS-EDITION›\n', b'', dict(base, this_edition='marker'), 'd', reach,
                                                               None)[1]['kept'] == ['THIS-EDITION'])
    # ### the identifiers, by data/b775_put_6.json: synthetic needles and lines
    ia = dict(base, p3_ids='marker', selfcites='marker')
    sc = NL.join(['# T', '- Planted Author Name. A companion paper. 2026.', 'body', '- planted author name. Another. 2026.', ''])
    case('self-citations by the marker answer: the name at its two named lines reads ‹AUTHOR›, every other byte kept',
         lambda: ids_apply('P5', sc, ia, _IDS, dict(P5=(2, 4))) ==
         (sc.replace('Planted Author Name', '‹AUTHOR›').replace('planted author name', '‹AUTHOR›'), [2, 4], ['AUTHOR']))
    bk = NL.join(['Planted Author Name', 'ORCID 0000-0002-1825-0097', 'x', ''])
    case('the book`s lines by the marker answer: ‹AUTHOR› and ‹ORCID›',
         lambda: ids_apply('P3', bk, ia, _IDS, dict(P3=(1, 2))) == (NL.join(['‹AUTHOR›', 'ORCID ‹ORCID›', 'x', '']), [1, 2], ['AUTHOR', 'ORCID']))
    case('the held answer refuses', lambda: raises(lambda: ids_apply('P5', sc, dict(ia, selfcites='held'), _IDS, dict(P5=(2, 4))), 'HELD'))
    case('the excepted answer refuses while the scan takes no exception',
         lambda: raises(lambda: ids_apply('P3', bk, dict(ia, p3_ids='excepted'), _IDS, dict(P3=(1, 2))), 'takes no exception'))
    case('an identifier at a line the question does not name refuses',
         lambda: raises(lambda: ids_apply('P5', sc, ia, _IDS, dict(P5=(2,))), 'the lines differ'))
    case('an identifier in a text the question names no line of refuses',
         lambda: raises(lambda: ids_apply('P1', sc, ia, _IDS, dict(P5=(2, 4))), 'the lines differ'))
    case('the previous address refuses, no answer covering it',
         lambda: raises(lambda: ids_apply('P5', sc + 'mail planted.address@example.invalid\n', ia, _IDS, dict(P5=(2, 4))), 'no answer covers'))
    case('the previous name at a line the question does not name refuses',
         lambda: raises(lambda: ids_apply('P5', sc + 'by Planted Previous Name\n', ia, _IDS, dict(P5=(2, 4))), 'the lines differ'))
    case('the previous name within the name on a named line: taken by the ‹AUTHOR› marker, nothing left',
         lambda: ids_apply('P5', sc, ia, dict(_IDS, previous='author name'), dict(P5=(2, 4)))[1:] == ([2, 4], ['AUTHOR']))
    case('the previous name standing apart on a named line: left after the marker, refused',
         lambda: raises(lambda: ids_apply('P5', sc.replace('A companion paper', 'Planted Previous Name'), ia, _IDS, dict(P5=(2, 4))),
                        'left after its marker'))
    case('a text with no identifier passes unchanged', lambda: ids_apply('P5', 'a\nb\n', ia, _IDS, dict()) == ('a\nb\n', [], []))
    case('through fill: the ‹AUTHOR› marker kept, not refused as a marker left',
         lambda: (lambda r: r[1]['kept'] == ['AUTHOR'] and r[1]['ids'] == [9])(
             fill('P5', comp + '- Planted Author Name. A paper.\n', b'', ia, 'd', reach, None, id_lines=dict(P5=(9,)))))
    case('the live table: fourteen lines over texts [3] to [9]',
         lambda: sum(len(v) for v in ID_LINES.values()) == 14 and sorted(ID_LINES) == ['P3', 'P4', 'P5', 'P6', 'P7', 'P8', 'P9'])
    case('the banked questions name every line of the live table',
         lambda: (lambda q: all(re.search(r':%d\b' % n, q[0 if k == 'P3' else 1]['question']) for k, v in ID_LINES.items() for n in v))(
             json.loads(io.open(rel(PUT6), encoding='utf-8').read())['questions']))
    ok = 0
    for i, (w, v) in enumerate(cases, 1):
        ok += v
        print('  (%d) %-110s %s' % (i, w, 'AS WANTED' if v else 'NOT AS WANTED'))
    print('### ### **THE WRITE TOOL`S CONTROLS: %d OF %d AS WANTED.**' % (ok, len(cases)))
    return 0 if ok == len(cases) else 1


def main(argv):
    def opt(name):
        return argv[argv.index(name) + 1] if name in argv and argv.index(name) + 1 < len(argv) else None
    if argv[:1] == ['controls']:
        return route_controls()
    if argv[:1] == ['p7cells']:
        return route_p7('--bank' in argv)
    if argv[:1] in (['dry'], ['write']) and len(argv) >= 2 and (argv[1] in E.KEYS or (argv[1] == 'all' and argv[0] == 'dry')) \
            and opt('--in') and opt('--answers'):
        return route_run(argv[1], os.path.abspath(opt('--in')), opt('--answers'), argv[0] == 'write')
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
