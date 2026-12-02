# -*- coding: utf-8 -*-
"""tools/b775_lines.py -- b775, (R385)(4)(e) and (6): THE LINES EACH EDITION BRINGS TO THE OTHER DOCUMENTS OF THE PAPERS' REPOSITORY,
each line a text names read before the text is filed. Written by the Write tool and committed before any run of it (N2).

  python -X utf8 -I -u tools/b775_lines.py controls
  python -X utf8 -I -u tools/b775_lines.py dry <key> --in <dir> --answers <json> [--edition <file>]   compose, read, print; write nothing
  python -X utf8 -I -u tools/b775_lines.py write <key> --in <dir>          answers from data/b775_fill_answers.json alone

THIS FORM COMPOSES TEXTS [1] TO [9] (components 1 and 2); texts [10] to [18] are refused until the tool's next form, committed before
it runs. For each key, after its edition is written by tools/b775_write.py and before the papers' commit that takes both:
  REGISTRY   one block appended at the file's end in the form of b618's and b769's blocks (REGISTRY :976-:1000, :1561-:1571), no row
             above edited: the row named by its ID and line, its File and Version cells as they stand, the edition's version and file,
             its title (its first heading) and its version line; a text's own words on the row (text [8]'s note) beneath; (T)(9)'s
             dated note on row 1.5f-4 with the book, in its words as written. Texts [1] and [3]'s rows by the answer rows_unnamed
             (data/b775_put_7.json question 1): appended or none.
  ERRATA     each erratum appended at the end, numbered E-<date>-<n> after the date's highest; text [2]'s widths erratum by the answer
             widths (question 2): words, in the words of that question's first option, or held; (T)(9)'s erratum with the book by
             the answer errata_form (question 3): errata (the heading after the number, each field's name in bold, the words as
             written joined across their wraps) or as_written (the labelled lines as part 2 gives them).
  OPEN_TRAILS one dated head and the lines part 2's [T] gives, at the end: (T)(8)'s and (T)(9)'s orders with the book, each line from
             its name to its clause's end as written; the roster (tools/standing/orders.py) read before and after, each order the key
             enters absent before and OPEN after, no other status moved.
  A DATED LINE beneath a named line of another file, no line of it rewritten: text [2]'s beneath
             phase2/method/THE_FINDINGS_AS_THEY_STAND.md :493, by the widths answer.
THE READ: every line the key's lines name, at the papers' HEAD, a kernel's clone at the ref named, the relay at its HEAD, or the delivered
text's keys by the composer's parse (tools/b775_edition.py), each with an anchor (exact, normalised, or across the line's wrap, by
tools/b773_errata.py's read_row); a line NOT AS NAMED or NOT FOUND holds the write.
THE HOLDS: the edition WRITTEN (data/b775_editions.json) and its file's bytes at the papers' working tree equal to the bank's; the papers'
working tree clean but for that file; each ledger's bytes at HEAD a prefix of its new bytes (N3); no source file of the eighteen
touched; no field left; backticks paired; the identifiers and the account counted and never printed, none allowed; the card's screens.
No PLACE-papers line is printed but what this tool composes and a named line NOT AS NAMED through the screens; no git write; nothing
fetched; no kernel written.
"""
import collections
import io
import json
import os
import re
import subprocess
import sys

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b775_worklist as K   # noqa: E402
import b773_errata as E     # noqa: E402
import b775_edition as E5   # noqa: E402

ACT, NL, PP = 'b775', '\n', K.PP
REG, ERR, OT = 'REGISTRY.md', 'ERRATA.md', 'OPEN_TRAILS.md'
CLAUSES, CLAUSES_SHA16 = 'data/b775_clauses.txt', '802aa2224ace59b4'
PUT7 = 'data/b775_put_7.json'
ANSWERS = 'data/b775_fill_answers.json'
EJSON = 'data/b775_editions.json'
LBANK, LJSON = 'data/b775_lines.txt', 'data/b775_lines.json'
OPTIONS = dict(versions=('major', 'minor'), rows_unnamed=('appended', 'none'), widths=('words', 'held'), errata_form=('errata', 'as_written'))
VERSIONS = {
    'major': dict(P1='v3.0', P2='v1.0', P3='v6.0', P4='v3.0.0', P5='v3.0', P6='v3.0', P7='v4.0', P8='v3.0', P9='v3.0'),
    'minor': dict(P1='v2.1', P2='v0.3', P3='v6.0', P4='v2.6.0', P5='v2.4', P6='v2.4', P7='v3.4', P8='v2.4', P9='v2.4'),
}
COMPOSED = tuple('P%d' % i for i in range(1, 10))
LABELS = ('Heading', 'Filed', 'What the lines say', 'What is true', 'The correction', 'Scope', 'Status')
FINDS = 'phase2/method/THE_FINDINGS_AS_THEY_STAND.md'

# ### THE ROWS EACH KEY'S BLOCK NAMES: (ID, REGISTRY line, the File cell's anchor, the answer that gates it or None, the text's own words)
ROWS = dict(
    P1=[('d1-8', 90, '`day1/ONE_PAGE_PROOF.md`', 'rows_unnamed', None)],
    P2=[('1.5c-24', 180, '`phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_v0_2.md`', None, None)],
    P3=[('d1-1', 83, '`day1/A_Place_to_Stand.md`', 'rows_unnamed', None)],
    P4=[('d1-3', 85, '`day1/Which_Structure_Confines.md`', None, None)],
    P5=[('d1-2', 84, '`day1/Exhaustive_Enumeration.md`', None, None)],
    P6=[('d1-4', 86, '`day1/Spectral_Inertness.md`', None, None)],
    P7=[('d1-5', 87, '`day1/Seven_Mechanism_Classes.md`', None, None)],
    P8=[('d1-7', 89, '`day1/Silence_of_Foundations.md`', None,
         'The row\'s note, "10 systems, falsifiable", gives way to the paper\'s nine, as the edition\'s text orders it (its paragraph on '
         'what the edition changes in other documents: "its note of ten systems gives way to the paper\'s nine").')],
    P9=[('d1-6', 88, '`day1/Third_Identity_Element.md`', None, None)],
)
# ### THE NAMED LINES EACH KEY READS: (where, path, line or (a, b), anchor); where pp | k (kernel, ref, file) | relay | keys (text key, ids)
READS = dict(
    P1=[('pp', REG, 90, '| d1-8 |'), ('pp', REG, 1336, 'd1-8, its next edition')],
    P2=[('pp', REG, 180, '| 1.5c-24 |'),
        ('pp', 'phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_v0_2.md', 242, 'for widths from 34 to 60'),
        ('pp', FINDS, 493, 'from width 34 to 60'),
        ('pp', 'FINDINGS.md', 5533, 'negative beyond its bound at widths 34-35, 39-60'),
        ('relay', 'data/b522_report.txt', (54, 90), 'negative beyond B : [34.0, 35.0, 39.0')],
    P3=[('pp', REG, 83, '| d1-1 |'), ('pp', REG, 209, '| 1.5f-4 |'),
        ('pp', 'phase1.5/structural/FOUNDATIONS_OF_THE_SIDE_PROGRAMME.md', 230, 'bypasses this obstruction'),
        ('pp', 'phase1.5/structural/FOUNDATIONS_OF_THE_SIDE_PROGRAMME.md', 232, 'The 167-year delay of RH was structural'),
        ('pp', 'phase1.5/structural/FOUNDATIONS_OF_THE_SIDE_PROGRAMME.md', 485, 'machine-checkable end-to-end'),
        ('pp', 'phase1.5/structural/FOUNDATIONS_OF_THE_SIDE_PROGRAMME.md', 161, 'formally verified in Lean 4'),
        ('pp', 'phase1.5/structural/FOUNDATIONS_OF_THE_SIDE_PROGRAMME.md', 161, '22 theorems'),
        ('k', ('SIDE-compression', 'main', 'SIDECompression/ChainLength.lean'), 39, 'theorem compression'),
        ('k', ('SIDE-compression', 'main', 'SIDECompression/Basic.lean'), 153, 'theorem xi_compression'),
        ('k', ('SIDE-compression', 'main', 'SIDECompression/Basic.lean'), 165, 'theorem xi_chain_length_seven'),
        ('k', ('SIDE-explicit-formula', 'v0.47', 'SIDEExplicitFormula/Seam.lean'), 101, 'theorem h2_sign_iff_rh'),
        ('pp', 'internal/CONVERGENCE.md', (11664, 11700), 'r = +0.3385'),
        ('pp', 'internal/CONVERGENCE.md', (11664, 11700), '(n=56)'),
        ('pp', 'internal/CONVERGENCE.md', (11664, 11700), '-0.21'),
        ('pp', 'internal/CONVERGENCE.md', (11664, 11700), '879'),
        ('pp', 'internal/CONVERGENCE.md', 35884, '879 L-functions'),
        ('pp', 'internal/CONVERGENCE.md', (35884, 35885), 'r = +0.42'),
        ('keys', 'P3', None, ('L-392', 'L-393', 'L-394', 'L-395', 'L-396'))],
    P4=[('pp', REG, 85, '| d1-3 |')],
    P5=[('pp', REG, 84, '| d1-2 |')],
    P6=[('pp', REG, 86, '| d1-4 |'),
        ('pp', 'day1/Spectral_Inertness.md', 57, 'ProductFormula.conservation_of_spectra'),
        ('pp', 'day1/Spectral_Inertness.md', 113, '`conservation_of_spectra` states (1 : ℚ)^s = 1')],
    P7=[('pp', REG, 87, '| d1-5 |'),
        ('pp', 'day1/Seven_Mechanism_Classes.md', 155, 'conservation_of_spectra states (1 : ℚ)^s = 1')],
    P8=[('pp', REG, 89, '| d1-7 |'), ('pp', REG, 89, '10 systems'),
        ('pp', 'day1/Silence_of_Foundations.md', 70, 'product formula and distributive law')],
    P9=[('pp', REG, 88, '| d1-6 |')],
)
# ### PART 2'S [T] LINES THIS FORM ENTERS (data/b775_clauses.txt, its lines; each read and its first words checked)
T8_ORDER = ((191, 203), 'W-ORD-CORRELATION-STUDY-DATA ENTERED', 'Nothing of the study enters the deposit.')
T9_NOTE = ((206, 211), 'REGISTRY: row 1.5f-4 takes a dated note and no new file: ', 'The file stays unedited.')
T9_ERRATUM = (213, 227)
T9_ORDER = ((228, 234), 'W-ORD-SILENCE-ACROSS-FIELDS ENTERED', 'deposit of Phases 1.1 to 1.5.')
T9_NOTE_ROW = ('1.5f-4', 209, '`phase1.5/structural/FOUNDATIONS_OF_THE_SIDE_PROGRAMME.md`')
# ### the papers' untracked files standing before this act's editions, each by its path and the opening of its sha256 (scratch
# ### ppstatus775.py, 2026-12-02T14:47:24Z); any other entry of the working tree but the edition's new file holds the write
STANDING_UNTRACKED = {'.githooks/pre-push.b304-backup': 'bf112af62a679bef', 'internal/BLOB_SENSITIVITY_2026-08-29.md': '8078d26feabf637d'}


def rel(p):
    return os.path.join(RELAY, *p.split('/'))


def standing_sha(p):
    f = os.path.join(PP, *p.split('/'))
    return E.sha(open(f, 'rb').read())[:16] if os.path.isfile(f) else None


def relay_committed(p):
    b = open(rel(p), 'rb').read()
    return E.git(RELAY, 'show', 'HEAD:' + p, raw=True) == b, b


# ================================================================================ PART 2 AND THE SEVENTH QUESTION
def clauses():
    ok, b = relay_committed(CLAUSES)
    if not ok or E.sha(b)[:16] != CLAUSES_SHA16 or b'\r' in b:
        E.die('%s NOT ITS BANKED BYTES (committed %s, sha256 %s)' % (CLAUSES, ok, E.sha(b)[:16]))
    return b.decode('utf-8').split(NL)


def joined(CL, a, b):
    return ' '.join(l.strip() for l in CL[a - 1:b] if l.strip())


def t_line(CL, spec):
    (a, b), start, end = spec
    j = joined(CL, a, b)
    i = j.find(start)
    if i < 0 or not j.endswith(end) or j.count(start) != 1:
        E.die('PART 2 :%d-:%d DOES NOT READ "%s" ... "%s"' % (a, b, start, end))
    return j[i:]


def t_note(CL, spec):
    (a, b), start, end = spec
    j = joined(CL, a, b)
    if not j.startswith(start) or not j.endswith(end):
        E.die('PART 2 :%d-:%d DOES NOT OPEN "%s"' % (a, b, start))
    return j[len(start):]


def t_fields(CL, a, b):
    """the labelled lines of an erratum in part 2: [(label, words joined across the wraps)], each label once and in LABELS' order."""
    out = []
    for l in CL[a - 1:b]:
        m = re.match(r'^  (%s): (.*)$' % '|'.join(re.escape(x) for x in LABELS), l)
        if m:
            out.append([m.group(1), m.group(2).strip()])
        elif l.startswith('    ') and out:
            out[-1][1] += ' ' + l.strip()
        elif l.strip():
            E.die('PART 2 :%d-:%d: A LINE OF NO LABEL AND NO WRAP (%s)' % (a, b, l[:40]))
    if [x for x, _w in out] != list(LABELS):
        E.die('PART 2 :%d-:%d: THE LABELS READ %s' % (a, b, [x for x, _w in out]))
    return [(x, w) for x, w in out]


def t_raw(CL, a, b):
    return [l[2:] if l.startswith('  ') else l for l in CL[a - 1:b]]


def put7_widths():
    """the first option of the seventh question's second question, parsed by its labels into the erratum's fields and the dated line."""
    ok, b = relay_committed(PUT7)
    if not ok:
        E.die('%s NOT COMMITTED AT THE RELAY`S HEAD' % PUT7)
    q = json.loads(b.decode('utf-8'))['questions']
    qq = [x for x in q if x.get('header') == 'Widths entry']
    if len(qq) != 1 or not qq[0]['options'][0]['label'].startswith('These words'):
        E.die('%s: THE WIDTHS QUESTION OR ITS FIRST OPTION NOT READ' % PUT7)
    return parse_widths(qq[0]['options'][0]['description'])


def parse_widths(desc):
    labs = list(LABELS) + ['The dated line beneath :493']
    pos, at = [], 0
    for lab in labs:
        i = desc.find(lab + ": '", at)
        if i < 0:
            E.die('THE WIDTHS OPTION: THE LABEL "%s" NOT FOUND IN ITS PLACE' % lab)
        pos.append((lab, i))
        at = i + len(lab)
    out = []
    for n, (lab, i) in enumerate(pos):
        v = desc[i + len(lab) + 3:(pos[n + 1][1] if n + 1 < len(pos) else len(desc))].rstrip()
        v = v[:-2] if v.endswith("'.") else (v[:-1] if v.endswith("'") else v)
        out.append((lab, v))
    return out


# ================================================================================ THE PIECES
def errata_number(base_e, date):
    ns = [int(m.group(1)) for m in re.finditer(r'(?m)^## E-%s-(\d+)\b' % re.escape(date), base_e)]
    return (max(ns) if ns else 0) + 1


def erratum_errata_form(fields, date, n):
    d = dict(fields)
    L = ['## E-%s-%d -- %s' % (date, n, d['Heading'])]
    for lab in LABELS[1:]:
        L += ['', '**%s.** %s' % (lab, d[lab])]
    return NL.join(L)


def erratum_as_written(raw, date, n):
    return NL.join(['## E-%s-%d' % (date, n), ''] + raw)


def widths_erratum(W, date, n):
    d = dict(W)
    head = d['Heading'].replace('<date>', date).replace('<n>', str(n))
    if not head.startswith('## E-%s-%d -- ' % (date, n)):
        E.die('THE WIDTHS HEADING DOES NOT OPEN WITH ITS NUMBER')
    L = [head]
    for lab in LABELS[1:]:
        L += ['', '**%s.** %s' % (lab, d[lab].replace('<date>', date).replace('<n>', str(n)))]
    dated = d['The dated line beneath :493'].replace('<date>', date).replace('<n>', str(n))
    return NL.join(L), dated


def reg_cells(line):
    c = [x.strip() for x in line.split('|')]
    return c[1:-1] if len(c) >= 3 else []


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


def reg_block(key, date, parts, notes, ed):
    """parts: [(ID, line, cells)] the rows updated; notes: [str] beneath; ed: dict(new_path, version, title, vline)."""
    named = [p[0] for p in parts]
    ids = ', '.join(named + [n[0] for n in notes if n[0] not in named])
    tag = '<!-- b775 (R385)(4)(e) ROW UPDATE, %s, TEXT [%s] -->' % (date, key[1:])
    what = []
    if parts:
        what.append('the edition written beside its file')
    if any(n[0] == T9_NOTE_ROW[0] for n in notes):
        what.append('(T)(9)\'s dated note')
    L = [tag, '', '## Row update — %s (%s; b775, under the author\'s ruling `(R385)`(4)(e)%s: %s; fold into %s table at next hand edit)' % (
        date, ids, ' and (6)' if any(n[0] == T9_NOTE_ROW[0] for n in notes) else '', ' and '.join(what), 'their' if len(parts) + len(notes) > 1 else 'its'),
        '', 'Appended; **no row above is edited.** The edition is a new file beside its source; neither the source nor the file the row\'s '
        'File cell names is edited; the new cells are read from the edition\'s own head. Bank: relay `data/b775_lines.json`.' if parts else
        'Appended; **no row above is edited.** Bank: relay `data/b775_lines.json`.']
    if parts:
        L += ['', '| ID | row | File and Version cells as they stand | the source the edition is written from | the edition: version and file '
                  '| the edition\'s title | the edition\'s version line |',
              '|:--|:--|:--|:--|:--|:--|:--|']
        for pid, ln, c in parts:
            L.append('| %s | `REGISTRY.md:%d` | %s, %s | `%s` | %s (`%s`) | %s | `%s:%d` |' % (
                pid, ln, c[2], c[3], ed['source'], ed['version'], ed['new_path'], ed['title'].replace('|', '\\|'), ed['new_path'], ed['vline']))
    for nid, words in notes:
        L += ['', words if nid is None else words]
    L += ['', tag, '', '*Appended by b775. No row above is edited. Nothing deposits.*']
    return NL.join(L)


def ot_head(key, date, n_ot, items):
    return ('**Dated head, %s, b775, `(R385)`(6), with the edition of text [%s]: the lines part 2\'s [T] gives for OPEN_TRAILS** (relay '
            'data/b775_clauses.txt %s), appended at the end of the file (its last line :%d), so that no line before them moves: %s.' % (
                date, key[1:], ', '.join(':%d-:%d' % spec[0] for _w, spec in items), n_ot, '; '.join(w for w, _s in items)))


def insert_beneath(text, ln, dated):
    L = text.split(NL)
    return NL.join(L[:ln] + ['', dated] + L[ln:])


# ================================================================================ THE READ
def read_named(src, rows, texts):
    out = []
    for where, path, ln, anchor in rows:
        if where == 'relay':
            L = open(rel(path), encoding='utf-8').read().split(NL)
            ok = relay_committed(path)[0]
            a, b = ln if isinstance(ln, tuple) else (ln, ln)
            t = ' '.join(L[a - 1:b]) if 1 <= a <= b <= len(L) else None
            v = ('AGREES', 'exactly, the bank committed') if (t is not None and anchor in t and ok) else (
                ('NOT AS NAMED', 'the anchor not in the line or the bank not committed') if t is not None else ('NOT FOUND', 'the line beyond the bank'))
            out.append(dict(where=where, path='relay ' + path, line=list(ln) if isinstance(ln, tuple) else ln, anchor=anchor, verdict=v[0],
                            how=v[1], line_text=None if v[0] == 'AGREES' else t))
        elif where == 'keys':
            b = texts.get(path)
            if b is None:
                out.append(dict(where=where, path='the delivered text ' + path, line=None, anchor=' '.join(anchor), verdict='NOT FOUND',
                                how='the text not found by its size and digest', line_text=None))
                continue
            K_ = E5.keys_of(E5.parse(b))[0]
            have = set(k['id'] for k in K_)
            miss = [a for a in anchor if a not in have]
            out.append(dict(where=where, path='the delivered text ' + path + '`s keys', line=None, anchor=' '.join(anchor),
                            verdict='AGREES' if not miss else 'NOT AS NAMED', how='each key read by the composer`s parse' if not miss else
                            'keys not read: %s' % ', '.join(miss), line_text=None))
        else:
            v, how, t = E.read_row(src, 'pp' if where == 'pp' else 'k', path, ln, anchor, 's')
            p = path if where == 'pp' else '%s@%s:%s' % path
            out.append(dict(where=where, path=p, line=ln if not isinstance(ln, tuple) else list(ln), anchor=anchor, verdict=v, how=how, line_text=t))
    return out


# ================================================================================ THE COMPOSITION OF ONE KEY
def compose_key(key, ans, date, base, CL, W7, ed):
    """the pieces for one key: dict(reg, err, ot, dated, orders, notes); base: {path: text at HEAD}."""
    pieces = dict(reg=None, err=[], ot=None, dated=[], orders=[], skipped=[])
    parts, notes = [], []
    for pid, ln, anchor, gate, words in ROWS.get(key, []):
        if gate and ans.get(gate) != 'appended':
            pieces['skipped'].append('%s: row %s not written, by the answer %s=%s' % (key, pid, gate, ans.get(gate)))
            continue
        line = base[REG].split(NL)[ln - 1]
        c = reg_cells(line)
        if len(c) < 4 or c[0] != pid or c[2] != anchor:
            E.die('REGISTRY :%d IS NOT ROW %s WITH ITS FILE CELL %s' % (ln, pid, anchor))
        parts.append((pid, ln, c))
        if words:
            notes.append((pid, words))
    n = errata_number(base[ERR], date)
    if key == 'P2' and ans.get('widths') == 'words':
        ent, dated = widths_erratum(W7, date, n)
        pieces['err'].append(('E-%s-%d' % (date, n), 'text [2]`s widths erratum', ent))
        pieces['dated'].append((FINDS, 493, dated))
        n += 1
    elif key == 'P2':
        pieces['skipped'].append('P2: the widths erratum and its dated line held, by the answer widths=%s' % ans.get('widths'))
    if key == 'P3':
        notes.append((T9_NOTE_ROW[0], '**%s, a dated note** (`REGISTRY.md:%d`, its File cell %s), by `(R385)`(6), part 2\'s (T)(9) as written: '
                                      '%s' % (T9_NOTE_ROW[0], T9_NOTE_ROW[1], T9_NOTE_ROW[2], t_note(CL, T9_NOTE))))
        f = t_fields(CL, *T9_ERRATUM)
        ent = erratum_errata_form(f, date, n) if ans.get('errata_form') == 'errata' else erratum_as_written(t_raw(CL, *T9_ERRATUM), date, n)
        pieces['err'].append(('E-%s-%d' % (date, n), '(T)(9)`s erratum', ent))
        n += 1
        o8, o9 = t_line(CL, T8_ORDER), t_line(CL, T9_ORDER)
        items = [('(T)(8)\'s order on the correlation study\'s data', T8_ORDER), ('(T)(9)\'s open trail for Phase 2', T9_ORDER)]
        n_ot = len(base[OT].split(NL)) - 1
        pieces['ot'] = [ot_head(key, date, n_ot, items), o8, o9]
        pieces['orders'] = ['W-ORD-CORRELATION-STUDY-DATA', 'W-ORD-SILENCE-ACROSS-FIELDS']
    if parts or notes:
        if key == 'P3':
            line = base[REG].split(NL)[T9_NOTE_ROW[1] - 1]
            c = reg_cells(line)
            if len(c) < 4 or c[0] != T9_NOTE_ROW[0] or c[2] != T9_NOTE_ROW[2]:
                E.die('REGISTRY :%d IS NOT ROW %s' % (T9_NOTE_ROW[1], T9_NOTE_ROW[0]))
        pieces['reg'] = reg_block(key, date, parts, notes, ed)
    return pieces


def apply_pieces(pieces, base):
    new = {}
    if pieces['reg']:
        new[REG] = base[REG] + NL + pieces['reg'] + NL
    if pieces['err']:
        new[ERR] = base[ERR] + NL + (NL + NL).join(e for _n, _w, e in pieces['err']) + NL
    if pieces['ot']:
        new[OT] = base[OT] + NL + (NL + NL).join(pieces['ot']) + NL
    for path, ln, dated in pieces['dated']:
        new[path] = insert_beneath(new.get(path, base[path]), ln, dated)
    return new


def composed_text(pieces):
    t = []
    if pieces['reg']:
        t.append(pieces['reg'])
    t += [e for _n, _w, e in pieces['err']]
    t += pieces['ot'] or []
    t += [d for _p, _l, d in pieces['dated']]
    return NL.join(t)


# ================================================================================ THE ROUTE
def ids():
    import b775_address_scan as SC
    import project_set as PS
    return [x for x in (SC.author_name(), SC.author_orcid(), SC.previous_address(), SC.previous_username(), PS.owner()) if x]


def load_answers(path, relay_only):
    p = os.path.abspath(path)
    if relay_only and os.path.normcase(p) != os.path.normcase(os.path.abspath(rel(ANSWERS))):
        E.die('THE WRITE ROUTE TAKES ITS ANSWERS FROM %s ALONE' % ANSWERS)
    if relay_only and not relay_committed(ANSWERS)[0]:
        E.die('%s NOT COMMITTED AT THE RELAY`S HEAD' % ANSWERS)
    a = json.load(io.open(p, encoding='utf-8'))
    vals = dict(a.get('answers', a))
    for k, opts in OPTIONS.items():
        v = vals.get(k)
        v = v.get('value') if isinstance(v, dict) else v
        if v not in opts:
            E.die('THE ANSWER %s READS %r, NOT ONE OF %s' % (k, v, opts))
        vals[k] = v
    return vals


def sources_of(texts):
    out = set()
    for b in texts.values():
        s = E5.parse(b)['source']
        if s:
            out.add(s['path'])
    return out


def edition_info(key, ans, texts, mode, edition_file):
    want = E5.wanted()
    src = (E5.parse(texts[key])['source'] or {}).get('path') if key in texts else None
    version = VERSIONS[ans['versions']][key]
    if mode == 'write':
        J = json.load(io.open(rel(EJSON), encoding='utf-8')) if os.path.isfile(rel(EJSON)) else dict(rows={})
        r = J['rows'].get(key)
        if not r or r.get('verdict') != 'WRITTEN':
            E.die('TEXT %s: ITS EDITION NOT WRITTEN BY data/b775_editions.json (%s)' % (key, (r or {}).get('verdict')))
        p = os.path.join(PP, *r['new_path'].split('/'))
        b = open(p, 'rb').read()
        if E.sha(b) != r['edition']['sha256']:
            E.die('TEXT %s: THE EDITION`S BYTES ARE NOT THE BANK`S' % key)
        text, new_path, version = b.decode('utf-8'), r['new_path'], r['version']
    else:
        if src is None:
            E.die('TEXT %s: ITS SOURCE NOT READ FROM THE DELIVERED TEXT' % key)
        stem = re.sub(r'(_v\d+(_\d+)*)?\.md$', '', src)
        new_path = '%s_%s.md' % (stem, version.replace('.', '_'))
        text = io.open(edition_file, encoding='utf-8').read() if edition_file else ''
    return dict(source=src, new_path=new_path, version=version, title=title_of(text) or want[key][2],
                vline=version_line(text, version) or 0, text=text)


def run(mode, key, indir, ans_path, edition_file=None):
    if key not in COMPOSED:
        E.die('TEXT %s IS NOT COMPOSED BY THIS FORM OF THE TOOL (texts [1] to [9]); its next form, committed before it runs' % key)
    ans = load_answers(ans_path, mode == 'write')
    want = E5.wanted()
    texts, _seen = E5.find(indir, want)
    if key not in texts:
        E.die('TEXT %s NOT FOUND BY ITS SIZE AND DIGEST' % key)
    date = E.today()
    pp_head = E.git(PP, 'rev-parse', 'HEAD').strip()
    CL = clauses()
    W7 = put7_widths() if key == 'P2' and ans['widths'] == 'words' else None
    ed = edition_info(key, ans, texts, mode, edition_file)
    paths = [REG, ERR, OT, FINDS]
    base = dict((p, E.at_head(p)) for p in paths)
    pieces = compose_key(key, ans, date, base, CL, W7, ed)
    new = apply_pieces(pieces, base)
    src = E.source()
    rows = read_named(src, READS.get(key, []), texts)
    text = composed_text(pieces)
    I = ids()
    idn = E.idcount(text, I)
    scr, wr = E.screened(text) if text else (0, 'READ')
    fields_left = sorted(set(re.findall(r'<(?:date|n|act|ruling|tail)>|‹[^›]+›', text)))
    ticks = [l[:40] for l in text.split(NL) if l.count('`') % 2]
    srcs = sources_of(texts)
    touched = sorted(new)
    from standing import orders as O
    ob = dict(O.read(base[OT].split(NL)))
    oa = dict(O.read(new.get(OT, base[OT]).split(NL)))
    moved = sorted(x for x in set(ob) | set(oa) if (ob.get(x) or {}).get('status') != (oa.get(x) or {}).get('status'))
    want_moved = sorted(pieces['orders'])
    dirty = [l for l in E.git(PP, 'status', '--porcelain', '--untracked-files=all').split(NL) if l.strip()]
    standing = [l for l in dirty if l.startswith('?? ') and STANDING_UNTRACKED.get(l[3:].strip()) == standing_sha(l[3:].strip())]
    rest = [l for l in dirty if l not in standing]
    ed_dirty_ok = len(standing) == len(STANDING_UNTRACKED) and (rest == [] if mode == 'dry' else rest == ['?? ' + ed['new_path']])
    ctl = [('the papers` path the worklist`s and b773_errata`s alike', E.PP == K.PP),
           ('each file the key writes is at HEAD in its working bytes (tools/b773_errata.py at_head): %s' % ', '.join(paths), True),
           ('no file the key writes is one of the eighteen sources (%d read from the delivered texts): %s' % (
               len(srcs), ', '.join(sorted(set(touched) & srcs)) or 'none'), not (set(touched) & srcs) and len(srcs) == len(texts)),
           ('each ledger`s bytes at HEAD a prefix of its new bytes (N3): %s' % (', '.join(p for p in (REG, ERR, OT) if p in new) or 'none written'),
            all(new[p].startswith(base[p]) for p in (REG, ERR, OT) if p in new)),
           ('each dated line inserted beneath its named line, every line of the file kept in its order: %s' % (
               ', '.join('%s :%d' % (p, l) for p, l, _d in pieces['dated']) or 'none'),
            all(new[p].split(NL)[:l] == base[p].split(NL)[:l] and new[p].split(NL)[l + 2:] == base[p].split(NL)[l:] for p, l, _d in pieces['dated'])),
           ('the orders by tools/standing/orders.py`s rule: moved %s ; wanted %s, each absent before and OPEN after' % (
               ', '.join(moved) or 'none', ', '.join(want_moved) or 'none'),
            moved == want_moved and all(x not in ob and (oa.get(x) or {}).get('status') == 'OPEN' for x in want_moved)),
           ('no field left in the composed text (%s)' % (', '.join(fields_left) or 'none'), not fields_left),
           ('each composed line`s backticks paired (odd: %d)' % len(ticks), not ticks),
           ('the author`s identifiers, the account and a host`s address in the composed text: %d (%d read, never printed)' % (idn, len(I)),
            idn == 0 and len(I) >= 4),
           ('the card`s screens over the composed text: %d ; the [Q] word %s' % (scr, wr), scr == 0 and wr == 'READ'),
           ('the edition`s title and version line read: "%s" at :%d' % (ed['title'], ed['vline']),
            bool(ed['title']) and (ed['vline'] > 0 or not pieces['reg'] or mode == 'dry')),
           ('the papers` working tree: the %d standing untracked files by their digests (%d found) and %s (other entries %d)' % (
               len(STANDING_UNTRACKED), len(standing), 'the edition`s new file alone' if mode == 'write' else 'nothing else in the dry', len(rest)),
            ed_dirty_ok)]
    bad = [r for r in rows if r['verdict'] != 'AGREES']
    ok = all(o for _w, o in ctl) and not bad
    nothing = not new
    Wl = ['%s -- (R385)(4)(e) AND (6): THE LINES OF TEXT %s, %s by tools/b775_lines.py %s; the papers` repository at HEAD %s' % (
        ACT, key, E.utc(), mode, pp_head[:8]), '',
          '## THE ANSWERS: ' + ' ; '.join('%s=%s' % (k, ans[k]) for k in OPTIONS), '', '## THE CONTROLS']
    Wl += ['  %-150s %s' % (w, 'AS WANTED' if o else 'NOT AS WANTED') for w, o in ctl]
    Wl += ['', '## THE NAMED LINES: file | line | the anchor | verdict, how']
    for r in rows:
        ln = r['line']
        lns = '-' if ln is None else (':%d-:%d' % tuple(ln) if isinstance(ln, list) else ':%d' % ln)
        Wl.append('  %s | %s | "%s" | %s, %s' % (r['path'], lns, r['anchor'], r['verdict'], r['how']))
        if r['line_text'] is not None:
            nn, _w = E.screened(r['line_text'])
            Wl.append('     THE LINE AS IT STANDS: %s' % ('<withheld: the screens flag it>' if nn or E.idcount(r['line_text'], I) else r['line_text'][:300]))
    Wl += ['', '## NOT WRITTEN BY AN ANSWER'] + ['  ' + s for s in pieces['skipped']] if pieces['skipped'] else []
    Wl += ['', '### ### **THE LINES OF TEXT %s: REGISTRY %s ; ERRATA %s ; OPEN_TRAILS %s ; DATED LINES %d ; THE NAMED LINES READ %d, AGREE %d ; '
           'CONTROLS %d OF %d AS WANTED ; %s.**' % (
               key, 'ONE BLOCK' if pieces['reg'] else 'NONE', ', '.join(n for n, _w, _e in pieces['err']) or 'NONE',
               '%d LINES' % len(pieces['ot']) if pieces['ot'] else 'NONE', len(pieces['dated']), len(rows),
               sum(1 for r in rows if r['verdict'] == 'AGREES'), sum(1 for _w, o in ctl if o), len(ctl),
               ('NOTHING TO WRITE' if nothing else ('WRITTEN' if mode == 'write' else 'DRY, NOTHING WRITTEN')) if ok else 'HELD')]
    print(NL.join(Wl))
    if idn == 0 and text:
        print('')
        print('## THE COMPOSED LINES')
        print(text)
    if mode == 'dry' or nothing:
        return 0 if ok else 1
    if not ok:
        E.die('A CONTROL NOT AS WANTED OR A NAMED LINE NOT AGREEING')
    for p, t in new.items():
        E.put(os.path.join(PP, *p.split('/')), t)
        with open(os.path.join(PP, *p.split('/')), 'rb') as f:
            if f.read().decode('utf-8') != t:
                E.die('%s: THE WRITTEN FILE IS NOT THE COMPOSED BYTES (THE PAPERS` FILE WRITTEN; READ IT)' % p)
    row = dict(key=key, at=E.utc(), pp_head=pp_head, answers=dict((k, ans[k]) for k in OPTIONS), edition=ed['new_path'],
               files=dict((p, dict(lines_before=len(base[p].split(NL)) - 1, lines_after=len(t.split(NL)) - 1, sha256=E.sha(t))) for p, t in new.items()),
               errata=[n for n, _w, _e in pieces['err']], orders=want_moved, dated=['%s :%d' % (p, l) for p, l, _d in pieces['dated']],
               pieces_sha256=E.sha(text), reads=rows, controls=[[w, o] for w, o in ctl], skipped=pieces['skipped'])
    J = json.load(io.open(rel(LJSON), encoding='utf-8')) if os.path.isfile(rel(LJSON)) else dict(act=ACT, rows={})
    if key in J['rows']:
        E.die('TEXT %s`S LINES STAND IN %s ALREADY (THE PAPERS` FILES WRITTEN; READ THEM)' % (key, LJSON))
    J['rows'][key] = row
    J['at'] = E.utc()
    E.put(rel(LJSON), json.dumps(J, ensure_ascii=False, indent=1) + NL)
    B = ['b775 -- (R385)(4)(e) AND (6): THE LINES EACH EDITION BRINGS TO THE OTHER DOCUMENTS, by tools/b775_lines.py write (%s); the lines '
         'themselves stand in the papers` repository at the commit that takes each edition' % J['at'], '']
    for k in sorted(J['rows'], key=lambda x: int(x[1:])):
        r = J['rows'][k]
        B.append('  %-4s %s | %s | errata %s | orders %s | dated %s | reads %d, agree %d | %s' % (
            k, r['at'], ' ; '.join('%s %d -> %d (%s)' % (p, f['lines_before'], f['lines_after'], f['sha256'][:16]) for p, f in r['files'].items()),
            ', '.join(r['errata']) or 'none', ', '.join(r['orders']) or 'none', ', '.join(r['dated']) or 'none', len(r['reads']),
            sum(1 for x in r['reads'] if x['verdict'] == 'AGREES'), r['edition']))
    B += ['', '### ### **THE LINES WRITTEN FOR %d TEXT(S).**' % len(J['rows'])]
    E.put(rel(LBANK), NL.join(B) + NL)
    print('')
    print('written %s in the papers` repository; %s and %s' % (', '.join(sorted(new)), LBANK, LJSON))
    return 0


# ================================================================================ THE CONTROLS
def controls():
    res = []

    def case(name, f):
        try:
            ok = bool(f())
        except SystemExit as e:
            ok, name = False, name + ' (exit: %s)' % str(e)[:80]
        except Exception as e:  # noqa: BLE001
            ok, name = False, name + ' (%s: %s)' % (type(e).__name__, str(e)[:80])
        res.append((name, ok))

    src = {('pp', 'X.md'): ['alpha', 'the widths from 34 to 60 here', 'gamma']}

    def s(where, path):
        return src.get((where, path))
    case('(1) a named line holding its anchor AGREES; one lacking it reads NOT AS NAMED (planted); a line past the file NOT FOUND (planted)',
         lambda: E.read_row(s, 'pp', 'X.md', 2, 'from 34 to 60', 's')[0] == 'AGREES' and E.read_row(s, 'pp', 'X.md', 2, 'from 34 to 61', 's')[0]
         == 'NOT AS NAMED' and E.read_row(s, 'pp', 'X.md', 9, 'alpha', 's')[0] == 'NOT FOUND')
    base_e = '# E\n\n## E-2026-12-02-1 -- a\n\n## E-2026-12-02-2 -- b\n\n## E-2026-12-01-7 -- c\n'
    case('(2) the erratum`s number after the date`s highest (planted: two of the date, one of another date): 3 ; a date with none: 1',
         lambda: errata_number(base_e, '2026-12-02') == 3 and errata_number(base_e, '2026-12-03') == 1)
    CLs = ['x'] * 4 + ['  Heading: one two', '    three', '  Filed: by this act', '  What the lines say: a', '  What is true: b',
                       '  The correction: c', '    c2', '  Scope: d', '  Status: e']
    f = t_fields(CLs, 5, 13)
    ent = erratum_errata_form(f, '2026-12-02', 4)
    case('(3) an erratum of labelled lines in ERRATA`s form: the heading after the number, its wrap joined, each field bold, every word kept',
         lambda: ent.split(NL)[0] == '## E-2026-12-02-4 -- one two three' and '**Filed.** by this act' in ent and '**The correction.** c c2' in ent
         and ent.endswith('**Status.** e'))
    case('(4) the same as written: the labels and line breaks kept beneath the number',
         lambda: erratum_as_written(t_raw(CLs, 5, 13), '2026-12-02', 4).split(NL)[:3] == ['## E-2026-12-02-4', '', 'Heading: one two'])

    def bad_labels():
        t_fields(['  Heading: a', '  Status: b'], 1, 2)
    case('(5) PLANTED: an erratum missing its middle labels refused', lambda: _exits(bad_labels))
    Wd = put7_widths()
    went, dated = widths_erratum(Wd, '2026-12-02', 5)
    case('(6) the widths option of data/b775_put_7.json read by its labels: eight fields, the heading numbered, the dated line naming the number',
         lambda: len(Wd) == 8 and went.startswith('## E-2026-12-02-5 -- The Epstein Control Object v0.2 :242') and '**Status.** Corrected by the '
         'edition; the files stand unedited.' in went and dated.startswith('Dated line, 2026-12-02, b775') and dated.endswith('ERRATA E-2026-12-02-5.')
         and '"for widths from 34 to 60"' in went)
    txt = 'l1\nl2\nl3\n'
    new = insert_beneath(txt, 2, 'D')
    case('(7) a dated line inserted beneath line 2: the lines above and below kept in order, the file`s closing newline kept',
         lambda: new == 'l1\nl2\n\nD\nl3\n')
    CL = clauses()
    case('(8) part 2`s (T)(8) and (T)(9) orders read from their names to their clauses` ends, (T)(9)`s note and erratum by their labels',
         lambda: t_line(CL, T8_ORDER).startswith('W-ORD-CORRELATION-STUDY-DATA ENTERED under this ruling') and t_line(CL, T9_ORDER).endswith(
             'deposit of Phases 1.1 to 1.5.') and t_note(CL, T9_NOTE).startswith('the paper is a synthesis of six papers') and
         [x for x, _w in t_fields(CL, *T9_ERRATUM)] == list(LABELS))
    from standing import orders as O
    trail = ['# trail', '', '`W-ORD-OLD-ONE` ENTERED at b1.', '']
    after = trail + [t_line(CL, T8_ORDER), '', t_line(CL, T9_ORDER), '']
    ob, oa = dict(O.read(trail)), dict(O.read(after))
    mv = sorted(x for x in set(ob) | set(oa) if (ob.get(x) or {}).get('status') != (oa.get(x) or {}).get('status'))
    case('(9) the roster over a planted trail with the two order lines appended: exactly the two moved, each OPEN',
         lambda: mv == ['W-ORD-CORRELATION-STUDY-DATA', 'W-ORD-SILENCE-ACROSS-FIELDS'] and all(oa[x]['status'] == 'OPEN' for x in mv))
    regl = '| d1-8 | One-Page Proof (supplement) | `day1/ONE_PAGE_PROOF.md` | v1.0 | ● | READY | 547 | note |'
    ed = dict(source='day1/ONE_PAGE_PROOF_v2_0.md', new_path='day1/ONE_PAGE_PROOF_v3_0.md', version='v3.0', title='T', vline=5)
    blk = reg_block('P1', '2026-12-02', [('d1-8', 90, reg_cells(regl))], [], ed)
    case('(10) a row block: the row by ID and line, its cells as they stand, the source and the edition beside, its markers paired, the '
         'closing line',
         lambda: '| d1-8 | `REGISTRY.md:90` | `day1/ONE_PAGE_PROOF.md`, v1.0 | `day1/ONE_PAGE_PROOF_v2_0.md` | v3.0 (`day1/ONE_PAGE_PROOF_v3_0.md`) '
         '| T | `day1/ONE_PAGE_PROOF_v3_0.md:5` |' in blk and blk.count('<!-- b775 (R385)(4)(e) ROW UPDATE') == 2
         and blk.endswith('Nothing deposits.*') and not [l for l in blk.split(NL) if l.count('`') % 2])
    blk3 = reg_block('P3', '2026-12-02', [('d1-1', 83, reg_cells(regl.replace('d1-8', 'd1-1')))], [('1.5f-4', 'N')], dict(ed))
    case('(10b) a block with a row and another row`s note names both IDs in its heading',
         lambda: '(d1-1, 1.5f-4; b775' in blk3 and blk3.count('\nN\n') == 1)
    case('(11) the version line read as a version alone: v3.0 found at line 2, not in v3.0.1 or v13.0',
         lambda: version_line('a v3.0.1 b\nv3.0, 2026-12-02\nv13.0', 'v3.0') == 2)
    case('(12) PLANTED: a key outside texts [1] to [9] refused by this form', lambda: _exits(lambda: run('dry', 'P10', '.', ANSWERS)))
    a_none = dict(versions='major', rows_unnamed='none', widths='held', errata_form='errata')
    b0 = {REG: '\n' * 100, ERR: '# E\n', OT: '# T\n', FINDS: 'x\n'}
    pz = compose_key('P1', a_none, '2026-12-02', b0, CL, None, ed)
    case('(13) text [1] with rows_unnamed=none: no block composed, the row named as not written by the answer',
         lambda: pz['reg'] is None and not apply_pieces(pz, b0) and pz['skipped'] and 'rows_unnamed=none' in pz['skipped'][0])
    b2 = {REG: '\n'.join(['x'] * 179 + ['| 1.5c-24 | The Epstein | `phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_v0_2.md` | v0.2 | - | R | 1 |']) + '\n',
          ERR: '# E\n\n## E-2026-12-02-1 -- a\n', OT: '# T\n', FINDS: '\n'.join(['f'] * 495) + '\n'}
    a_w = dict(versions='major', rows_unnamed='none', widths='words', errata_form='errata')
    p2 = compose_key('P2', a_w, '2026-12-02', b2, CL, Wd, dict(ed, new_path='phase1.5/spectral/THE_EPSTEIN_CONTROL_OBJECT_v1_0.md', version='v1.0'))
    n2 = apply_pieces(p2, b2)
    case('(14) text [2] with widths=words on planted ledgers: one block, the erratum numbered after the date`s planted one (-2), the dated '
         'line beneath :493, each ledger`s old bytes a prefix of its new',
         lambda: p2['reg'] and [n for n, _w, _e in p2['err']] == ['E-2026-12-02-2'] and n2[FINDS].split(NL)[493:495] == ['', p2['dated'][0][2]]
         and all(n2[p].startswith(b2[p]) for p in (REG, ERR)) and 'ERRATA E-2026-12-02-2.' in p2['dated'][0][2])
    b2bad = dict(b2, **{REG: b2[REG].replace('THE_EPSTEIN_CONTROL_OBJECT_v0_2', 'THE_EPSTEIN_CONTROL_OBJECT_v0_9')})
    case('(15) PLANTED: the row`s File cell not the one named refuses the composition',
         lambda: _exits(lambda: compose_key('P2', a_w, '2026-12-02', b2bad, CL, Wd, ed)))
    I = ids()
    case('(16) the identifiers read (four or more, never printed); PLANTED: a composed text carrying the first counted',
         lambda: len(I) >= 4 and E.idcount('x ' + I[0] + ' y', I) >= 1 and E.idcount(composed_text(p2), I) == 0)
    W = ['b775 -- tools/b775_lines.py controls (%s), each case naming what it plants' % E.utc(), '']
    W += ['  %-160s %s' % (n, 'AS WANTED' if o else 'NOT AS WANTED') for n, o in res]
    W += ['', '### ### **THE LINES TOOL`S CONTROLS: %d OF %d AS WANTED.**' % (sum(1 for _n, o in res if o), len(res))]
    print(NL.join(W))
    return 0 if all(o for _n, o in res) else 1


def _exits(f):
    try:
        f()
    except SystemExit:
        return True
    return False


def main(argv):
    a = list(argv)
    opt = {}
    for flag in ('--in', '--answers', '--edition'):
        if flag in a:
            i = a.index(flag)
            opt[flag] = a[i + 1]
            del a[i:i + 2]
    if a == ['controls']:
        return controls()
    if len(a) == 2 and a[0] == 'dry' and '--in' in opt and '--answers' in opt:
        return run('dry', a[1], opt['--in'], opt['--answers'], opt.get('--edition'))
    if len(a) == 2 and a[0] == 'write' and '--in' in opt and '--answers' not in opt and '--edition' not in opt:
        return run('write', a[1], opt['--in'], rel(ANSWERS))
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
