"""tools/b837_statements.py -- b837, (R447)(4)(e): THE FIVE STATEMENTS PRINTED WHOLE IN THE CRITERION PAPER.

(R447)(4)(e), by the author's word [W16]: after the composition of the criterion paper has agreed with part 2's digest by (a), and before its
edition is written, this reader (a tool of this act, committed before its run) sets one table into the composition, after the last row of
the Correspondence and before the heading of the Placement, under the heading "### The statements, printed whole" and one line: "Each
statement is copied from the kernel at the tag of its row, from the declaration's opening word to the sign that opens its proof." One part a
statement, in the order of the paper's rows: the row's label, the declaration's name, its file and line at the tag, and the statement as the
file holds it, in a fenced block, no character changed. The five: classK, h2_sign_iff_rh, controlFailureExists,
fam_criterion_of_represents_one, psi_criterion, each found by the row of the criterion paper that names it in its declaration cell; a name
no row names is not printed and is said in one line; a statement holding a figure (15) forbids is not printed, and its part says so.

THE READING OF "to the sign that opens its proof": the statement runs from the first character of the declaration's line at the row's cited
line (its opening word, def or theorem) through the first ":=" after it, that sign included, every character between as the file holds it;
what follows the sign on its line (" by" at two of the five) is the proof's and is not copied. For classK, a definition, the first ":="
opens its body, so its part holds the declaration's head alone; the reading is entered as an event of the act.

THE CONTROL ((4)(e)), run and printed before the table is set: the composition with the table is written to a scratch file outside every
repository and read back; the block of one of the five (the longest, fam_criterion_of_represents_one) is taken from what was read and set
beside the kernel file's text at the tag, character for character; a planted block with one character changed reads DIFFERS. The `check`
mode reads all five blocks back from the edition once it is written.

Modes: `dry` prints and writes nothing; `bank` writes data/b837_statements.txt and data/b837_statements.json (each refused if it stands);
`check` reads the written edition and writes data/b837_statements_check.txt. edition_text(composition) is the function tools/b837_keys.py
calls at its write: it returns the composition with the table, and the keys tool holds it to the bank's digest.
"""
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import time

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, 'standing'))
import b837_keys as K   # noqa: E402

ACT = 'b837'
CRIT = 'day1/WEIL_POSITIVITY_IS_EQUIVALENT_TO_THE_RIEMANN_HYPOTHESIS_v3_13.md'
EF_DIR = 'D:/SIDE-explicit-formula'
KNAME = 'SIDE-explicit-formula'
TAG, TAG_COMMIT = 'v0.63', '4a5ce55796b9203c29f73a484268dbfb09c5cd25'
FIVE = ('classK', 'h2_sign_iff_rh', 'controlFailureExists', 'fam_criterion_of_represents_one', 'psi_criterion')
CONTROL_NAME = 'fam_criterion_of_represents_one'
HEADING = '### The statements, printed whole'
LINE = "Each statement is copied from the kernel at the tag of its row, from the declaration's opening word to the sign that opens its proof."
OPENERS = ('def', 'theorem', 'lemma', 'abbrev', 'noncomputable', 'instance', 'structure', 'private', 'protected')
FIG = re.compile(r'(?<![\w.])\d+\.\d{5,}')   # ### (15): no figure of more than four places
BANK, BJSON, CBANK = os.path.join(D, 'b837_statements.txt'), os.path.join(D, 'b837_statements.json'), os.path.join(D, 'b837_statements_check.txt')
NL = '\n'


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def die(m):
    sys.exit('### NOT AS READ: %s -- NOTHING WRITTEN' % m)


def kfile(path):
    r = subprocess.run(['git', '-C', EF_DIR, 'show', '%s:%s' % (TAG, path)], capture_output=True)
    if r.returncode:
        return None
    return r.stdout.decode('utf-8')


def composition():
    """The criterion paper composed with every key by tools/b837_keys.py, held to part 2's size and sha256."""
    pt = open(K.PART2, 'rb').read().decode('utf-8')
    eds, _h, keys, _l = K.parse(pt)
    e = [x for x in eds if x['src'] == CRIT]
    if len(e) != 1:
        die('part 2 names the criterion paper %d times' % len(e))
    e = e[0]
    sb = K.blob(CRIT)
    if sb is None or len(sb) != e['src_bytes'] or sha(sb) != e['src_sha']:
        die('the criterion paper`s source at HEAD is not part 2`s')
    full, rows = K.compose(sb.decode('utf-8'), [k for k in keys if k['paper'] == CRIT])
    fb = full.encode('utf-8')
    ok = sha(fb) == e['new_sha'] and len(fb) == e['new_bytes'] and all(x['verdict'] == 'APPLIED' for x in rows)
    return full, e, ok


def cells(l):
    return [c.strip() for c in l.strip().strip('|').split('|')]


def corr_rows(L):
    a = [i for i, l in enumerate(L) if l.strip() == '## Correspondence']
    b = [i for i, l in enumerate(L) if l.strip() == '## Placement']
    if len(a) != 1 or len(b) != 1 or not a[0] < b[0]:
        die('the Correspondence and the Placement headings (%d, %d)' % (len(a), len(b)))
    return a[0], b[0], [(i, cells(L[i])) for i in range(a[0], b[0]) if L[i].startswith('| ')]


def statement(text, ln, name):
    """From the first character of line ln through the first ':=' after it, that sign included."""
    if text is None:
        return None, 'the file absent at the tag'
    L = text.split(NL)
    if not 1 <= ln <= len(L):
        return None, 'the line beyond the file'
    first = L[ln - 1]
    w = first.split()
    if not w or w[0] not in OPENERS or not re.search(r'\b%s\b' % re.escape(name), first):
        return None, 'the cited line is not the declaration of %s (%r)' % (name, first[:80])
    start = sum(len(x) + 1 for x in L[:ln - 1])
    j = text.find(':=', start)
    if j < 0:
        return None, 'no sign after the declaration'
    return text[start:j + 2], None


def parts(full):
    L = full.split(NL)
    a, p, rows = corr_rows(L)
    out, found = [], set()
    for i, c in rows:
        if len(c) < 5:
            continue
        names = re.findall(r'`([^`]+)`', c[2])
        for n_i, nm in enumerate(names):
            last = nm.split('.')[-1]
            if last not in FIVE or last in found:
                continue
            m = re.match(r'`([^`]+)`\s*((?::\d+(?:,\s*)?)+)', c[4])
            tag = c[3]
            lines = [int(x) for x in re.findall(r':(\d+)', m.group(2))] if m else []
            r = dict(name=last, label=c[0], decl=nm, row_line=i + 1, tag=tag, file=m.group(1) if m else None,
                     line=lines[n_i] if len(lines) > n_i else (lines[0] if len(lines) == 1 and len(names) == 1 else None))
            if tag != '%s %s' % (KNAME, TAG) or not r['file'] or not r['line']:
                r['why'] = 'the row cites %r, %r' % (tag, c[4][:80])
                r['block'] = None
            else:
                r['block'], r['why'] = statement(kfile(r['file']), r['line'], last)
            if r['block'] is not None and FIG.search(r['block']):
                r['why'], r['figure'] = 'a figure (15) forbids', True
            found.add(last)
            out.append(r)
    missing = [n for n in FIVE if n not in found]
    return L, p, out, missing


def table(out, missing):
    T_ = [HEADING, '', LINE, '']
    for r in out:
        head = '**%s** · `%s` · `%s` :%d, %s %s' % (r['label'], r['decl'], r['file'], r['line'], KNAME, TAG)
        if r.get('figure'):
            T_ += [head, '', 'Not printed: the statement holds a figure that may not be printed here.', '']
        elif r['block'] is None:
            T_ += [head, '', 'Not printed: %s.' % r['why'], '']
        else:
            T_ += [head, '', '```lean', r['block'], '```', '']
    for n in missing:
        T_ += ['`%s` is named by no row of this paper and is not printed.' % n, '']
    return T_


def edition_text(full):
    L, p, out, missing = parts(full)
    if not (L[p - 1] == '' and L[p - 2].startswith('| ')):
        die('the line before the Placement is not a blank after the last row')
    return NL.join(L[:p] + table(out, missing) + L[p:]), out, missing


def block_from(text, r):
    """The fenced block of part r read back from a text: the lines between ```lean and ``` after r's head."""
    head = '**%s** · `%s` · `%s` :%d' % (r['label'], r['decl'], r['file'], r['line'])
    i = text.find(head)
    if i < 0:
        return None
    a = text.find('```lean\n', i)
    b = text.find('\n```\n', a + 8)
    return text[a + 8:b] if a >= 0 and b >= 0 else None


def kernel_span(r):
    t = kfile(r['file'])
    L = t.split(NL)
    start = sum(len(x) + 1 for x in L[:r['line'] - 1])
    return t[start:t.find(':=', start) + 2]


def run(mode):
    t0 = utc()
    tc = subprocess.run(['git', '-C', EF_DIR, 'rev-parse', TAG + '^{commit}'], capture_output=True, text=True).stdout.strip()
    pp_head = K.E.git(K.PP, 'rev-parse', 'HEAD').strip()
    W = ['%s -- (R447)(4)(e): THE FIVE STATEMENTS PRINTED WHOLE IN THE CRITERION PAPER, read %s by tools/b837_statements.py %s; the papers` '
         'repository at HEAD %s; %s at %s %s' % (ACT, t0, mode, pp_head[:8], KNAME, TAG, tc[:8]), '']
    ctl = []
    ctl.append(('the tag %s at its commit %s (read %s)' % (TAG, TAG_COMMIT[:8], tc[:8]), tc == TAG_COMMIT))
    full, e, ok = composition()
    fb = full.encode('utf-8')
    ctl.append(('(a): the criterion paper`s composition with every key at part 2`s size and sha256 (%d bytes, %s ; part 2 %d, %s)' % (
        len(fb), sha(fb)[:16], e['new_bytes'], e['new_sha'][:16]), ok))
    if not ok:
        print(NL.join(W + ['  %-150s %s' % (w, 'AS WANTED' if c else 'NOT AS WANTED') for w, c in ctl]))
        die('the composition differs from part 2: no table set')
    ed, out, missing = edition_text(full)
    eb = ed.encode('utf-8')
    W += ['## THE PARTS, in the order of the paper`s rows: label | declaration | file :line at %s %s | the row`s line in the composition | printed' % (KNAME, TAG)]
    for r in out:
        W.append('  %s | %s | %s :%s | :%d | %s' % (r['label'], r['decl'], r['file'], r['line'], r['row_line'],
                                                  'PRINTED' if r['block'] is not None and not r.get('figure') else 'NOT PRINTED: %s' % r['why']))
    for n in missing:
        W.append('  %s | NAMED BY NO ROW: not printed, said in one line' % n)
    W += ['', '## EACH STATEMENT BESIDE THE LINES OF THE FILE IT WAS COPIED FROM (the file at %s %s, its lines numbered; the statement as printed)' % (KNAME, TAG)]
    for r in out:
        if r['block'] is None:
            continue
        kt = kfile(r['file']).split(NL)
        n = r['block'].count(NL) + 1
        W += ['', '### %s `%s`, %s :%d to :%d' % (r['label'], r['decl'], r['file'], r['line'], r['line'] + n - 1)]
        W += ['  file :%d | %s' % (r['line'] + j, kt[r['line'] - 1 + j]) for j in range(n)]
        W += ['  printed  | %s' % x for x in r['block'].split(NL)]
        ctl.append(('%s: the statement equals the file`s text at the tag from its line to its first sign, character for character (%d characters)' % (
            r['name'], len(r['block'])), r['block'] == kernel_span(r)))
    ctl.append(('the five found by the paper`s rows: %d of 5 (named by no row: %s)' % (len(out), ', '.join(missing) or 'none'), len(out) + len(missing) == 5))
    ctl.append(('no statement holds a figure (15) forbids: %d held' % sum(1 for r in out if r.get('figure')), not any(r.get('figure') for r in out)))
    # ### THE CONTROL, before the table is set: the composition with the table written to a scratch file outside every repository, read back
    cr = [r for r in out if r['name'] == CONTROL_NAME and r['block'] is not None]
    fd, tmp = tempfile.mkstemp(prefix='b837_stmt_', suffix='.md')
    os.close(fd)
    try:
        with open(tmp, 'wb') as f:
            f.write(eb)
        back = open(tmp, 'rb').read().decode('utf-8')
    finally:
        os.remove(tmp)
    rb = block_from(back, cr[0]) if cr else None
    ks = kernel_span(cr[0]) if cr else None
    ctl.append(('THE CONTROL ((4)(e)), before the table is set: %s`s block read back from the composition with the table, written to a scratch file '
                'outside every repository, equals the file`s text at the tag, character for character (%s characters ; the file`s %s)' % (
                    CONTROL_NAME, len(rb) if rb else '-', len(ks) if ks else '-'), bool(rb) and rb == ks))
    pl = back.replace(ks, ks[:-3] + ('X' if ks[-3] != 'X' else 'Y') + ks[-2:], 1) if ks else ''
    prb = block_from(pl, cr[0]) if cr else None
    ctl.append(('PLANTED: the same block with one character changed reads DIFFERS (%s)' % (prb != ks), bool(cr) and prb is not None and prb != ks))
    ctl.append(('the edition`s text less the table equals the composition (the table the one change)', ed.replace(NL.join(table(out, missing)) + NL, '', 1) == full))
    # ### counted in lines of the joined table (a part's block holds several lines; the dry of 17:44:59Z counted its items and read NOT AS WANTED)
    TL = NL.join(table(out, missing)).split(NL)
    EL = ed.split(NL)
    hi = EL.index(HEADING)
    ctl.append(('the table set after the last row of the Correspondence and before the heading of the Placement (the table`s %d lines, :%d to :%d of the edition)' % (
        len(TL), hi + 1, hi + len(TL)), EL[hi - 2].startswith('| ') and EL[hi - 1] == '' and EL[hi:hi + len(TL)] == TL and EL[hi + len(TL)] == '## Placement'))
    W += ['', '## THE TABLE AS SET (its lines, between the Correspondence`s last row and the Placement`s heading)']
    W += ['  | %s' % x for x in TL]
    W += ['', '## THE CONTROLS']
    W += ['  %-170s %s' % (w, 'AS WANTED' if c else 'NOT AS WANTED') for w, c in ctl]
    allok = all(c for _w, c in ctl)
    W += ['', '### ### **THE CRITERION PAPER %s -> %s: THE COMPOSITION %d bytes, sha256 %s (PART 2`S) ; THE EDITION WITH THE TABLE %d bytes, sha256 %s ; '
          'STATEMENTS PRINTED %d OF 5 ; NOT PRINTED %d ; NAMED BY NO ROW %d ; CONTROLS %d OF %d AS WANTED ; %s.**' % (
              CRIT, e['new'], len(fb), sha(fb)[:16], len(eb), sha(eb)[:16], sum(1 for r in out if r['block'] is not None and not r.get('figure')),
              sum(1 for r in out if r['block'] is None or r.get('figure')), len(missing), sum(1 for _w, c in ctl if c), len(ctl),
              ('BANKED' if mode == 'bank' else 'DRY, NOTHING WRITTEN') if allok else 'HELD')]
    print(NL.join(W))
    if mode == 'dry' or not allok:
        return 0 if allok else 1
    for p_ in (BANK, BJSON):
        if os.path.exists(p_):
            die('%s STANDS ALREADY' % os.path.basename(p_))
    with open(BANK, 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(W) + NL)
    J = dict(act=ACT, at=utc(), pp_head=pp_head, tag=TAG, tag_commit=tc, source=CRIT, edition=e['new'],
             comp_bytes=len(fb), comp_sha=sha(fb), edition_bytes=len(eb), edition_sha=sha(eb),
             parts=[dict((k, v) for k, v in r.items()) for r in out], missing=missing, controls=[[w, c] for w, c in ctl])
    with open(BJSON, 'x', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(J, ensure_ascii=False, indent=1) + NL)
    print('banked data/b837_statements.txt and .json')
    return 0


def check():
    J = json.load(io.open(BJSON, encoding='utf-8'))
    p_ = os.path.join(K.PP, *J['edition'].split('/'))
    eb = open(p_, 'rb').read()
    text = eb.decode('utf-8')
    W = ['%s -- (R447)(4)(e): THE FIVE BLOCKS READ BACK FROM THE WRITTEN EDITION %s, read %s by tools/b837_statements.py check' % (ACT, J['edition'], utc()), '']
    ctl = [('the edition at the bank`s size and sha256 (%d bytes, %s ; the bank %d, %s)' % (len(eb), sha(eb)[:16], J['edition_bytes'], J['edition_sha'][:16]),
            len(eb) == J['edition_bytes'] and sha(eb) == J['edition_sha'])]
    for r in J['parts']:
        if r['block'] is None:
            continue
        rb, ks = block_from(text, r), kernel_span(r)
        ctl.append(('%s: the block read back from the edition equals the file`s text at %s, character for character (%d characters)' % (r['name'], TAG, len(ks)), rb == ks))
    W += ['  %-170s %s' % (w, 'AS WANTED' if c else 'NOT AS WANTED') for w, c in ctl]
    W += ['', '### ### **THE COMPOSITION %s ; THE EDITION %s ; BLOCKS READ BACK EQUAL %d OF %d ; CONTROLS %d OF %d AS WANTED.**' % (
        J['comp_sha'][:16], J['edition_sha'][:16], sum(1 for w, c in ctl[1:] if c), len(ctl) - 1, sum(1 for _w, c in ctl if c), len(ctl))]
    print(NL.join(W))
    if os.path.exists(CBANK):
        die('%s STANDS ALREADY' % os.path.basename(CBANK))
    with open(CBANK, 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(W) + NL)
    return 0 if all(c for _w, c in ctl) else 1


def main(argv):
    if argv in (['dry'], ['bank']):
        return run(argv[0])
    if argv == ['check']:
        return check()
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
