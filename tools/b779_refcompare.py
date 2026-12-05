# -*- coding: utf-8 -*-
"""tools/b779_refcompare.py -- b779, (R389)(8) with (7)(a): tools/refcompare.py, as b778 kept it, run for the eight editions written under
(5), reading part 3's block [MAP] over those of (R387) and (R388); then the reference lines no map holds read by part 3 :22.

  dry     read and compare, print; nothing written
  write   the same, then bank data/b779_refcompare.txt (mode x): this tool's head, the maps it lays, its readings, the run beside, the :22
          reading and its controls, then the kept tool's print whole

WHY A WRAPPER, AND WHAT IT GIVES. b778's wrapper (tools/b778_refcompare.py) gave the kept tool its readings of a map; this act's part 3
needs more. Each reading below is printed with its yield and tried by a planted control; the kept tool's verdict rules and controls stay as
kept, and the file tools/refcompare.py is not edited.
  (1) THE MAPS LAID OVER: for each edition, part 3's [MAP] line for its paper laid over (R388)'s line for it, laid over (R387)'s
      (data/b778_texts.txt and data/b777_texts.txt, each at the size and digest its ferry gives); an entry of a later line replaces the
      entry of the same words or is added. Only Paths and the Residue have earlier lines; the Residue has no line in part 3.
  (2) THE LINES READ WHOLE: the kept reader takes a label of capitals and spaces and a version of two parts; part 3 writes "THE
      INSTRUCTIONS IN THE SPECIFICATION OF ξ(s) v5.0" and "WHICH STRUCTURE CONFINES v3.1.0". Each [MAP] line is read by a reader of any
      label and any number of parts.
  (3) THE LABEL AND VERSION GIVEN AS THE KEPT TOOL PAIRS THEM: the kept tool pairs a map line with an edition whose path contains the
      label and whose name's version (read as two parts, "_v<a>_<b>.md") equals the line's. Each laid line is given its edition's file
      stem as its label and the version the kept tool reads from the edition's name ("?" for Which_Structure_Confines_v3_1_0.md, a name
      of three parts), the table printed.
  (4) THE ROWS: "U<n>" read as this act's row SRC-U<n> (data/b779_sources.json); "b<NNN>:SRC-T<n>" and "b<NNN>:SRC-R<n>" as that
      act's row; (R388)'s "T<n>" as b778:SRC-T<n> and (R387)'s "R<n>" as b777:SRC-R<n> when their lines are laid under.
  (5) THE CARRIERS: a gloss in parentheses at the end of a carrier set aside (b778's reading); a purpose clause "X and, for <purpose>, Y"
      read as the carriers X and Y, the purpose printed and set aside; a carrier the map names that is no entry of the map read among the
      paper's reference lines by the kept tool's own rule for a line's carrier (the lines whose authors the carrier's words all name, the
      most names first), each printed with the lines it names.
  (6) BESIDE, NOT GOVERNING: THE AUTHORS OF A LINE WITH NO ITALIC TITLE. The kept reader takes such a line's first word ("E" for "E. Artin
      and G. Whaples, ..."), and the kept rule for a carrier reads authors. The kept tool is run a second time with the names before such a
      line's first comma read, each name's last word not an initial (a line with an italic title read as kept); its verdict line and each
      row whose verdict or reasons it changes are printed beside. The first run, with the authors as kept, governs.
  (7) BY PART 3 :22: "Every other reference line of the eight editions stands on the row the earlier banks give its work; where the seat
      finds no row for a line that says it was read, that line is an item at its paper's gate." Each line no laid map holds (the kept
      tool's NOT IN THE MAP) that says it was read is set beside the rows of the relay's earlier source banks (data/b<NNN>_sources.json,
      this act's excepted), its authors read as (6) reads them: a row whose work holds the line's arXiv number, or names all its authors
      and a year of the line, or names all its authors where the row or the line names no year (each printed with how it was found and
      whether it stands by the kept rule): A ROW FOUND; none: NO ROW FOUND, an item at its paper's gate, the BIBLIOGRAPHY.md lines
      naming all its authors printed beside, outside the verdict. A line not read or stating no read owes no row by :22. The kept tool's
      control of each such paper, "reference lines n, map entries m, each entry given one line", reads NOT AS WANTED by the lines :22
      reads alone; this tool accepts that and no other control otherwise than wanted.
  BESIDE, OUTSIDE EVERY VERDICT: each map entry the kept tool gives a line whose authors, read as (6) reads them, hold none of the entry's
  capitalised words, for the gate's hand read.

No git write; nothing fetched; no paper and no ledger written. Committed before its run.
"""
import contextlib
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
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import refcompare as RC   # noqa: E402
import hostmask as HM     # noqa: E402

ACT = 'b779'
NL = '\n'
BANK = os.path.join(D, 'b779_refcompare.txt')
ORIG = dict(read_map=RC.read_map, parse_target=RC.parse_target, resolve_map_carrier=RC.resolve_map_carrier, assign=RC.assign,
            authors=RC.authors, compare=RC.compare)
LOG = dict(glosses=[], purposes=[], carriers=[], R=None, main=False, seen=set(), res={})
PERM = re.compile(r'^\s+(\S.*?) (v\d+(?:\.\d+)+): (.*)$')
# ### part 3's labels (and (R388)'s and (R387)'s) to each edition's file stem, by the paper's name
OWN_LABELS = {'PATHS': 'PATHS_TO_THE_CRITICAL_LINE', 'THE THIRD IDENTITY ELEMENT': 'Third_Identity_Element',
              'THE INSTRUCTIONS IN THE SPECIFICATION OF ξ(s)': 'Seven_Mechanism_Classes', 'SPECTRAL INERTNESS': 'Spectral_Inertness',
              'WHICH STRUCTURE CONFINES': 'Which_Structure_Confines', 'EXHAUSTIVE ENUMERATION': 'Exhaustive_Enumeration',
              'THE SILENCE OF FOUNDATIONS': 'Silence_of_Foundations'}
BASE_LABELS = {'PATHS': 'PATHS_TO_THE_CRITICAL_LINE', 'RESIDUE': 'THE_RESIDUE_OF_RH'}
BASES = (('b777', 'R'), ('b778', 'T'))   # ### laid in this order: (R387)'s first, then (R388)'s over it, then part 3's
YEAR = re.compile(r'(?<![\d.])(1[5-9]\d\d|20[0-2]\d)(?![\d.])')
CNT = re.compile(r'^(\S+): reference lines (\d+), map entries (\d+), each entry given one line \(none left none, none ambiguous none\)$')


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def texts_at_digest(act):
    """part 3 of an act's delivery, at the size and digest its ferry gives; (text or None, the digest named)"""
    ferry = open(os.path.join(D, '%s_ferry.txt' % act), encoding='utf-8').read()
    tb = open(os.path.join(D, '%s_texts.txt' % act), 'rb').read()
    m = re.search(r'part 3, the texts, ([\d,]+) bytes, ([0-9a-f]{16})', ferry)
    ok = bool(m) and len(tb) == int(m.group(1).replace(',', '')) and sha(tb).startswith(m.group(2))
    return (tb.decode('utf-8') if ok else None), (m.group(2) if m else 'NOT NAMED')


def map_lines(texts):
    """every line of a [MAP] block, any label and any number of parts: [dict(label, version, entries, line)]"""
    L = (texts or '').split(NL)
    i0 = next((i for i, l in enumerate(L) if l.startswith('---- [MAP]')), None)
    out = []
    if i0 is None:
        return out
    for j in range(i0 + 1, len(L)):
        if not L[j].strip():
            break
        m = PERM.match(L[j])
        if m:
            ents = [(k.strip(), t.strip()) for k, _s, t in (e.partition(' = ') for e in m.group(3).rstrip().rstrip('.').split(' ; '))]
            out.append(dict(label=m.group(1).strip(), version=m.group(2), entries=ents, line=j + 1))
    return out


def as_rows(target, act, letter):
    """an earlier act's own-row letter ("R<n>", "T<n>") read as that act's row; other targets and the carrier's words unchanged"""
    m = re.search(r',\s*carriers? ', target)
    head, tail = (target[:m.start()], target[m.start():]) if m else (target, '')
    if head.startswith('bank:') or head.startswith('BIBLIOGRAPHY ') or head == 'none' or head.startswith('the library'):
        return target
    return re.sub(r'(?<![\w:])%s(\d+)\b' % letter, r'%s:SRC-%s\1' % (act, letter), head) + tail


def lay(ents, over):
    """lay entries over entries: the same words replaced, others added; (entries, replaced, added)"""
    ents = list(ents)
    keys = [k for k, _t in ents]
    rep, add = [], []
    for k, t in over:
        if k in keys:
            ents[keys.index(k)] = (k, t)
            rep.append(k)
        else:
            ents.append((k, t))
            keys.append(k)
            add.append(k)
    return ents, rep, add


def kept_version(path):
    v = re.search(r'_v(\d+)_(\d+)\.md$', path)
    return 'v%s.%s' % (v.group(1), v.group(2)) if v else '?'


def stem(path):
    return re.sub(r'_v\d+(?:_\d+)+\.md$', '', os.path.basename(path))


def laid_maps():
    """for each edition of data/b779_editions.json, the map line laid; with its table rows"""
    eds = json.load(open(os.path.join(D, '%s_editions.json' % ACT), encoding='utf-8'))['papers']
    own, _d = texts_at_digest(ACT)
    own_l = map_lines(own)
    base = {}
    for act, letter in BASES:
        bt, _bd = texts_at_digest(act)
        base[act] = [(x, letter) for x in map_lines(bt)]
    out, table = [], []
    for e in eds:
        st = stem(e['edition'])
        ents, layers = [], []
        for act, _letter in BASES:
            b = [(x, lt) for x, lt in base[act] if BASE_LABELS.get(x['label']) == st]
            if len(b) == 1:
                x, lt = b[0]
                ents, rep, add = lay(ents, [(k, as_rows(t, act, lt)) for k, t in x['entries']])
                layers.append('%s %s at data/%s_texts.txt :%d (%d entries; replaced %d, added %d)' % (x['label'], x['version'], act, x['line'],
                                                                                                    len(x['entries']), len(rep), len(add)))
        o = [x for x in own_l if OWN_LABELS.get(x['label']) == st]
        line = None
        if len(o) == 1:
            ents, rep, add = lay(ents, o[0]['entries'])
            line = o[0]['line']
            layers.append('%s %s at data/%s_texts.txt :%d (%d entries; replaced %s ; added %s)' % (
                o[0]['label'], o[0]['version'], ACT, line, len(o[0]['entries']), ', '.join(rep) or 'none', ', '.join(add) or 'none'))
        out.append(dict(label=st, version=kept_version(e['edition']), entries=ents, line=line or 0))
        table.append((e['edition'], st, kept_version(e['edition']), len(ents), layers, len(o)))
    return out, table


def read_map_over(_texts):
    return laid_maps()[0]


def parse_over(t):
    tt = t
    m = re.search(r',\s*(carriers?) (.+)$', t)
    if m:
        c = m.group(2)
        g = re.search(r'\s+\((.*)\)$', c)
        if g:
            if LOG['main']:
                LOG['glosses'].append((c[:g.start()], g.group(1)))
            c = c[:g.start()]
        p = re.match(r'^(.+?) and, for (.+?), (.+)$', c)
        if p:
            if LOG['main']:
                LOG['purposes'].append((p.group(1), p.group(3), p.group(2)))
            tt = t[:m.start()] + ', carriers %s and %s' % (p.group(1), p.group(3))
        else:
            tt = t[:m.start(2)] + c
    d = ORIG['parse_target'](tt)
    d['text'] = t
    rows = []
    for a, r in d['rows']:
        if a == '?':
            mu, mb = re.fullmatch(r'U(\d+)', r), re.fullmatch(r'(b\d+):(SRC-[A-Z]+\d+)', r)
            if mu:
                a, r = None, 'SRC-U' + mu.group(1)
            elif mb:
                a, r = mb.group(1), mb.group(2)
        rows.append((a, r))
    d['rows'] = rows
    return d


def authors_over(l):
    """(6): a line with no italic title: the names before its first comma, each name's last word not an initial; otherwise as kept"""
    s = l[2:]
    if s.find('*') >= 0:
        return ORIG['authors'](l)
    seg = re.split(r',\s', s, maxsplit=1)[0]
    out = []
    for it in [x.strip() for x in re.split(r'\s+and\s+|,\s*', seg) if x.strip()]:
        tk = [w for w in it.split() if not w.endswith('.')]
        if tk:
            out.append(tk[-1])
    return out or ORIG['authors'](l)


def assign_over(keys, R):
    LOG['R'] = R
    return ORIG['assign'](keys, R)


def resolve_over(carr, plural, keyline):
    out = ORIG['resolve_map_carrier'](carr, plural, keyline)
    items = [x.strip() for x in re.split(r'\s+and\s+', carr)] if plural else [carr.strip()]
    R = LOG['R'] or []
    for it in items:
        if it in keyline or any(k.startswith(it + ',') for k in keyline):
            continue
        W = RC.words(it)
        cand = [(len(set(r['authors'])), r['ln']) for r in R if r['authors'] and set(r['authors']) <= W]
        got = []
        if cand:
            top = max(c[0] for c in cand)
            got = sorted(c[1] for c in cand if c[0] == top)
            out = sorted(set(out) | set(got))
        if LOG['main']:
            LOG['carriers'].append((LOG.get('label', '?'), it, tuple(got)))
    return out


def compare_over(text, mp, banks):
    """the kept compare; the first call for each paper is its main reading, the planted controls' calls after it are not logged"""
    first = mp['label'] not in LOG['seen']
    LOG['seen'].add(mp['label'])
    LOG['main'], LOG['label'] = first, mp['label']
    try:
        res = ORIG['compare'](text, mp, banks)
    finally:
        LOG['main'] = False
    if first:
        LOG['res'][mp['label']] = res
    return res


def kept_run(with6):
    LOG.clear()
    LOG.update(glosses=[], purposes=[], carriers=[], R=None, main=False, seen=set(), res={})
    RC.read_map, RC.parse_target, RC.resolve_map_carrier, RC.assign, RC.compare = read_map_over, parse_over, resolve_over, assign_over, compare_over
    if with6:
        RC.authors = authors_over
    buf = io.StringIO()
    code = 0
    try:
        with contextlib.redirect_stdout(buf):
            code = RC.run(ACT, 'dry') or 0
    except SystemExit as x:
        code = x.code if x.code is not None else 0
    finally:
        for k_, f_ in ORIG.items():
            setattr(RC, k_, f_)
    kept = buf.getvalue().rstrip(NL)
    kv = [l for l in kept.split(NL) if l.startswith('### ### **REFCOMPARE:')]
    bad = [l.strip()[len('NOT AS WANTED '):] for l in kept.split(NL) if l.strip().startswith('NOT AS WANTED ')]
    acc = [b for b in bad if CNT.match(b) and int(CNT.match(b).group(2)) > int(CNT.match(b).group(3))]
    km = re.search(r'NOT IN THE MAP (\d+)', kv[0]) if len(kv) == 1 else None
    ad = re.search(r'AGREES (\d+) ; DIFFERS (\d+)', kv[0]) if len(kv) == 1 else None
    return dict(kept=kept, code=code, kv=kv, bad=bad, acc=acc, other=[b for b in bad if b not in acc],
                acc_lines=sum(int(CNT.match(b).group(2)) - int(CNT.match(b).group(3)) for b in acc),
                notmap=int(km.group(1)) if km else None, agrees=int(ad.group(1)) if ad else None, differs=int(ad.group(2)) if ad else None,
                glosses=list(LOG['glosses']), purposes=list(LOG['purposes']), carriers=list(LOG['carriers']), res=dict(LOG['res']))


def earlier_rows():
    """every row of the relay's earlier source banks: (bank, row, work); and the banks read with their counts"""
    rows, read = [], []
    for f in sorted(os.listdir(D)):
        m = re.match(r'^(b\d+)_sources\.json$', f)
        if not m or m.group(1) == ACT:
            continue
        try:
            j = json.load(open(os.path.join(D, f), encoding='utf-8'))
            rs = j.get('rows', []) if isinstance(j, dict) else []
        except Exception:  # noqa: BLE001
            read.append('%s NOT READ' % f)
            continue
        n = 0
        for r in rs:
            w = str(r.get('work') or '')
            if r.get('row') and w:
                rows.append((m.group(1), r.get('row'), w))
                n += 1
        read.append('%s %d' % (f, n))
    return rows, read


def find_rows(line, auth, rows):
    """the rows a line's work may stand on, each with how it was found: [(bank, row, how)]"""
    head = re.split(r'\. (?:Read|Not read)\b', line, maxsplit=1)[0]
    yrs = YEAR.findall(head)
    arx = RC.ARXIV.findall(line)
    out, seen = [], set()
    for b, rid, w in rows:
        if (b, rid) in seen:
            continue
        how = None
        if arx and any(a in w for a in arx):
            how = 'BY ITS arXiv NUMBER'
        elif auth and all(re.search(r'(?<![\w])%s(?![\w])' % re.escape(a), w) for a in auth):
            wy = YEAR.findall(w)
            if yrs and any(y in wy for y in yrs):
                how = 'BY ITS AUTHORS AND YEAR'
            elif not wy:
                how = 'BY ITS AUTHORS ALONE, THE ROW`S WORK NAMING NO YEAR'
            elif not yrs:
                how = 'BY ITS AUTHORS ALONE, THE LINE NAMING NO YEAR'
        if how:
            seen.add((b, rid))
            out.append((b, rid, how))
    return out


def run(mode):
    ctl = []

    def case(ok, w):
        ctl.append((bool(ok), w))

    for act, _lt in BASES:
        bt, bd = texts_at_digest(act)
        case(bt is not None, 'part 3 of %s`s delivery (data/%s_texts.txt) at the size and digest its ferry gives (%s)' % (act, act, bd))
    mp, table = laid_maps()
    case(len(table) == 8 and all(t[5] == 1 for t in table if not t[0].endswith('THE_RESIDUE_OF_RH_v2_4.md'))
         and len(set(t[1] for t in table)) == 8,
         'each edition one laid line, part 3`s own line for each but the Residue, the eight labels distinct')
    pl, rep, add = lay([('Apostol', 'b776:SRC-39')], [('Zzyzx', 'U1'), ('Apostol', 'U2')])
    case(add == ['Zzyzx'] and rep == ['Apostol'] and dict(pl)['Apostol'] == 'U2', 'PLANTED: a later entry of the same words replaces, a new one is added')
    case(map_lines('---- [MAP] x\n  THE INSTRUCTIONS IN THE SPECIFICATION OF ξ(s) v5.0: A = U1 ; B = none.\n  WHICH STRUCTURE CONFINES v3.1.0: C = U2.\n')
         == [dict(label='THE INSTRUCTIONS IN THE SPECIFICATION OF ξ(s)', version='v5.0', entries=[('A', 'U1'), ('B', 'none')], line=2),
             dict(label='WHICH STRUCTURE CONFINES', version='v3.1.0', entries=[('C', 'U2')], line=3)]
         and len(ORIG['read_map']('---- [MAP] x\n  WHICH STRUCTURE CONFINES v3.1.0: C = U2.\n')) == 0,
         '(2) PLANTED: a label with ξ(s) and a version of three parts read (the kept reader takes neither)')
    case(kept_version('day1/Which_Structure_Confines_v3_1_0.md') == '?' and kept_version('day1/Spectral_Inertness_v3_1.md') == 'v3.1'
         and stem('day1/Which_Structure_Confines_v3_1_0.md') == 'Which_Structure_Confines', '(3) the kept reading of a name of three parts "?", '
         'of two parts its version; the stem the name less its version')
    banks = RC.Banks(ACT, None)
    st = [banks.stands(parse_over(x), '') for x in ('U1', 'b778:SRC-T1', 'b777:SRC-R23', 'U99', 'b778:SRC-T99')]
    case(st[0][0] and st[1][0] and st[2][0] and not st[3][0] and not st[4][0], '(4) U1 stands (%s) ; b778:SRC-T1 stands (%s) ; b777:SRC-R23 '
         'stands (%s) ; PLANTED U99 and b778:SRC-T99 do not' % (st[0][1], st[1][1], st[2][1]))
    case(as_rows('T2 and T3', 'b778', 'T') == 'b778:SRC-T2 and b778:SRC-T3' and as_rows('R9, carrier Stark', 'b777', 'R') == 'b777:SRC-R9, carrier Stark'
         and as_rows('none, carrier Maynard (b777:SRC-R23)', 'b778', 'T') == 'none, carrier Maynard (b777:SRC-R23)',
         '(4) PLANTED: an earlier act`s own-row letter read as its row; "none" and the carrier`s words unchanged')
    dg = parse_over('none, carrier Maynard (a gloss (R1) here)')
    dp = parse_over('none, carrier Lee and, for the function of the section Corroboration, Spira')
    case(dg['carrier'] == 'Maynard' and dp['carrier'] == 'Lee and Spira' and dp['plural'] and dp['kind'] == 'NONE',
         '(5) PLANTED: a gloss at the end set aside ("%s") ; a purpose clause read as two carriers ("%s", plural %s)' % (dg['carrier'], dp['carrier'], dp['plural']))
    LOG['R'] = [dict(ln=7, authors=['Lee']), dict(ln=9, authors=['Spira'])]
    got = resolve_over('Lee and Spira', True, {})
    case(got == [7, 9], '(5) PLANTED: carriers no map entry holds read among the lines by their authors: %s' % got)
    LOG['R'] = None
    L6 = '- E. Artin and G. Whaples, Axiomatic characterization of fields, Bull. Amer. Math. Soc. 51 (1945). Read whole.'
    L6i = '- Y. Lee, *On the zeros of Epstein zeta functions*, arXiv:1204.6297v1 (2012), a preprint. Read whole.'
    a1, a2, a3 = authors_over(L6), authors_over(L6i), ORIG['authors'](L6)
    case(a1 == ['Artin', 'Whaples'] and a2 == ORIG['authors'](L6i) == ['Lee'] and a3 == ['E'],
         '(6) PLANTED: a line with no italic title read as %s where the kept reader takes %s ; a line with an italic title as kept, %s' % (a1, a3, a2))
    rows, read = earlier_rows()
    fr = find_rows('- E. C. Titchmarsh, *The Theory of the Riemann Zeta-function*, 2nd ed., Oxford University Press, 1986. Read at text.', ['Titchmarsh'], rows)
    fa = find_rows('- Q. Nobody, *A planted work*, arXiv:2006.07088 (2020). Read whole.', ['Nobody'], rows)
    fz = find_rows('- Q. Zzyzx, *A planted work*, Planted J. 1 (1901), 1-2. Read whole.', ['Zzyzx'], rows)
    fy = find_rows('- H. Davenport and H. Heilbronn, *Another planted work*, 1901. Read whole.', ['Davenport', 'Heilbronn'], rows)
    case(fr and fa and not fz and not fy, '(7) a work an earlier bank holds found by its authors and year (%s) and by its arXiv number (%s) ; PLANTED a '
         'work none holds not found, and its authors with another year not found' % (', '.join('%s:%s' % (b, r) for b, r, _h in fr) or 'NONE',
                                                                                    ', '.join('%s:%s' % (b, r) for b, r, _h in fa) or 'NONE'))
    # ### the kept tool, twice: with the authors as kept (governing), then with (6) (beside)
    G = kept_run(False)
    B = kept_run(True)
    # ### by part 3 :22, the authors read by (6); and the entries beside
    PP = __import__('%s_worklist' % ACT).PP
    eds = json.load(open(os.path.join(D, '%s_editions.json' % ACT), encoding='utf-8'))['papers']
    bib = subprocess.run(['git', '-C', PP, 'show', 'HEAD:BIBLIOGRAPHY.md'], capture_output=True).stdout.decode('utf-8').split(NL)
    S22, SE = [], []
    n_not = n_read = n_found = n_stand = n_none = 0
    RC.authors = authors_over
    try:
        for e, m_ in zip(eds, mp):
            t = subprocess.run(['git', '-C', PP, 'show', 'HEAD:' + e['edition']], capture_output=True).stdout.decode('utf-8')
            _i0, R = RC.references(t)
            asg, _h, _c, _amb = ORIG['assign']([k for k, _t in m_['entries']], R)
            byln = {r['ln']: r for r in R}
            for k, ln in sorted(asg.items(), key=lambda x: x[1]):
                kw = [w for w in RC.WORD.findall(k) if w[:1].isupper()]
                if kw and not any(w in byln[ln]['authors'] for w in kw):
                    SE.append('  %s :%d | THE ENTRY %s | THE LINE: %s | its authors read by (6): %s' % (
                        m_['label'], ln, k, RC.opening(byln[ln]['line'], 10), byln[ln]['authors']))
            rest = [r for r in R if r['ln'] not in set(asg.values())]
            n_not += len(rest)
            if not rest:
                continue
            S22.append('  %s (%s): lines no laid map holds %d' % (m_['label'], e['edition'], len(rest)))
            for r in rest:
                k, _x = RC.kind_of(r['stmt'])
                op = RC.opening(r['line'], 10)
                if not k.startswith('READ'):
                    S22.append('    :%d %s | %s | NO ROW OWED BY :22' % (r['ln'], op, k))
                    continue
                n_read += 1
                f = find_rows(r['line'], r['authors'], rows)
                if f:
                    n_found += 1
                    sts = [banks.row(b, rid) for b, rid, _h in f]
                    n_stand += any(s[0] for s in sts)
                    S22.append('    :%d %s | %s | authors %s | A ROW FOUND: %s' % (r['ln'], op, k, r['authors'], ' ; '.join(
                        '%s:%s %s, %s' % (b, rid, h, 'STANDS BY THE KEPT RULE' if s[0] else 'DOES NOT STAND BY THE KEPT RULE (' + s[1] + ')')
                        for (b, rid, h), s in zip(f, sts))))
                else:
                    n_none += 1
                    bl = [i for i, l in enumerate(bib, 1) if r['authors'] and all(re.search(r'(?<![\w])%s(?![\w])' % re.escape(a), l) for a in r['authors'])]
                    S22.append('    :%d %s | %s | authors %s | NO ROW FOUND -- AN ITEM AT ITS PAPER`S GATE (:22) ; BESIDE: BIBLIOGRAPHY.md %s' % (
                        r['ln'], op, k, r['authors'], ', '.join(':%d' % i for i in bl[:6]) or 'none'))
    finally:
        RC.authors = ORIG['authors']
    for nm, X in (('THE GOVERNING RUN (the authors as kept)', G), ('THE RUN BESIDE (the authors of (6))', B)):
        case(len(X['kv']) == 1 and not X['other'] and X['notmap'] is not None and X['notmap'] == n_not == X['acc_lines'],
             'THE KEPT TOOL, %s: its verdict one line ; its controls otherwise than wanted %d, each its count control of a paper whose lines no '
             'laid map holds alone (%d lines), none other (%s) ; its NOT IN THE MAP %s equal to the lines :22 reads, %d' % (
                 nm, len(X['bad']), X['acc_lines'], '; '.join(X['other']) or 'none', X['notmap'], n_not))
    # ### the rows the run beside changes
    CH, WK = [], []
    for lab, rg in G['res'].items():
        rb = B['res'].get(lab)
        if rb is None:
            CH.append('  %s: NOT IN THE RUN BESIDE' % lab)
            continue
        gb = {r['ln']: r for r in rb['rows']}
        for r in rg['rows']:
            x = gb.get(r['ln'])
            if x is None or (x['verdict'], x['reasons']) != (r['verdict'], r['reasons']):
                CH.append('  %s :%d %s | GOVERNING %s%s | BESIDE %s%s' % (
                    lab, r['ln'], r['open'], r['verdict'], (' -- ' + ' ; '.join(r['reasons'])) if r['reasons'] else '',
                    x['verdict'] if x else 'NO ROW', (' -- ' + ' ; '.join(x['reasons'])) if x and x['reasons'] else ''))
        WK.append('  %s: BODY WORKS WITH NO REFERENCE LINE %d, BESIDE %d ; LINES THE BODY DOES NOT NAME %d, BESIDE %d' % (
            lab, sum(1 for w in rg['works'] if w[4]), sum(1 for w in rb['works'] if w[4]), len(rg['unnamed']), len(rb['unnamed'])))
    good = sum(1 for ok, _w in ctl if ok)
    gl, pu = sorted(set(G['glosses'])), sorted(set(G['purposes']))
    cr = sorted(set(G['carriers']))
    W = ['%s -- (R389)(8) WITH (7)(a): tools/refcompare.py, AS b778 KEPT IT, FOR THE EIGHT EDITIONS, READING PART 3`S [MAP] OVER THOSE OF '
         '(R387) AND (R388), THEN THE LINES NO MAP HOLDS BY PART 3 :22, by tools/b779_refcompare.py %s (%s)' % (ACT, mode, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())), '',
         '### This tool gives the kept tool the readings its head names, each printed and tried by a planted control below; tools/refcompare.py is',
         '### not edited, its verdict rules and controls as kept. Its print follows whole, from the run with the authors as kept; its head names',
         '### (R387)(7), the clause it was written under.', '',
         '## (1)-(3) THE MAPS LAID: edition | the label given | the version given | entries | the lines laid, earliest first']
    for ed, st_, v_, n_, layers, _o in table:
        W.append('  %s | %s | %s | %d | %s' % (ed, st_, v_, n_, ' ; '.join(layers) or 'NO LINE'))
    W += ['', '## (5) THE CARRIERS` GLOSSES SET ASIDE (%d): the carrier read | the gloss' % len(gl)] + ['  %s | %s' % g for g in gl]
    W += ['', '## (5) THE PURPOSE CLAUSES READ AS TWO CARRIERS (%d): the first | the second | the purpose set aside' % len(pu)] + ['  %s | %s | %s' % p for p in pu]
    W += ['', '## (5) THE CARRIERS NO MAP ENTRY HOLDS, READ AMONG THE PAPER`S LINES WITH THE AUTHORS AS KEPT (%d): paper | the carrier | the lines its '
          'words name' % len(cr)] + ['  %s | %s | %s' % (a, c, ', '.join(':%d' % i for i in x) or 'NONE') for a, c, x in cr]
    W += ['', '## (6) THE RUN BESIDE, WITH THE AUTHORS OF A LINE WITH NO ITALIC TITLE READ BY (6): its verdict line, then each row whose verdict or reasons '
          'it changes (%d), then each paper`s body counts' % len(CH)] + ['  ' + (B['kv'][0] if B['kv'] else 'NO VERDICT LINE')] + CH + WK
    W += ['  its controls otherwise than wanted: %s' % (' | '.join(B['bad']) or 'none')]
    W += ['', '## BESIDE, OUTSIDE EVERY VERDICT: THE MAP ENTRIES GIVEN A LINE WHOSE AUTHORS, READ BY (6), HOLD NONE OF THE ENTRY`S CAPITALISED WORDS (%d)' % len(SE)] + SE
    W += ['', '## (7) BY PART 3 :22: THE LINES NO LAID MAP HOLDS %d ; SAYING THEY WERE READ %d ; A ROW FOUND %d (A ROW STANDING BY THE KEPT RULE %d) ; NO ROW '
          'FOUND %d, EACH AN ITEM AT ITS PAPER`S GATE ; the earlier banks read: %s' % (n_not, n_read, n_found, n_stand, n_none, ', '.join(read))] + S22
    W += ['', '## THIS TOOL`S CONTROLS'] + ['  %s %s' % ('AS WANTED' if ok else 'NOT AS WANTED', w) for ok, w in ctl]
    W += ['', '## THE KEPT TOOL`S PRINT, WHOLE, THE GOVERNING RUN (its exit: %s)' % ('0' if G['code'] == 0 else 'REFUSED, ' + str(G['code'])), G['kept'], '',
          '### ### **b779 REFCOMPARE: THE MAPS LAID FOR 8 EDITIONS ; GLOSSES SET ASIDE %d ; PURPOSE CLAUSES %d ; CARRIERS READ AMONG THE LINES %d ; '
          'THE KEPT TOOL, GOVERNING: %s ; BESIDE, WITH THE AUTHORS OF (6): AGREES %s, DIFFERS %s, ROWS CHANGED %d ; ENTRIES WHOSE LINE`S AUTHORS NAME NONE '
          'OF THEIR WORDS %d ; BY PART 3 :22: LINES NO MAP HOLDS %d, SAYING READ %d, A ROW FOUND %d, STANDING %d, NO ROW FOUND %d ; THIS TOOL`S CONTROLS '
          '%d OF %d AS WANTED ; %s.**'
          % (len(gl), len(pu), len(cr), (G['kv'][0].replace('### ### **', '').rstrip('*').rstrip('.').replace(' ; DRY', '')) if G['kv'] else 'NO VERDICT',
             B['agrees'], B['differs'], len(CH), len(SE), n_not, n_read, n_found, n_stand, n_none, good, len(ctl), 'WRITTEN' if mode == 'write' else 'DRY')]
    text = NL.join(W)
    print(HM.mask(text))
    if good != len(ctl):
        sys.exit('### A CONTROL NOT AS WANTED -- NOTHING WRITTEN')
    if mode != 'write':
        return 0
    if HM.count(text):
        sys.exit('### A HOST FORM IN THE BANK -- NOTHING WRITTEN')
    import b779_keys as KT
    I = KT.ids()
    if not I or sum(text.lower().count(i.lower()) for i in I):
        sys.exit('### AN IDENTIFIER IN THE BANK, OR NONE READ -- NOTHING WRITTEN')
    with open(BANK, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(text + NL)
    print('written data/b779_refcompare.txt (%d bytes, sha256 %s) ; identifiers read %d, in the bank 0 ; host forms 0' % (
        len((text + NL).encode('utf-8')), sha(text + NL)[:16], len(I)))
    return 0


def main(argv):
    if len(argv) != 2 or argv[1] not in ('dry', 'write'):
        sys.exit(__doc__)
    return run(argv[1])


if __name__ == '__main__':
    sys.exit(main(sys.argv))
