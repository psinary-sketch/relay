"""tools/b842_statements.py -- b842, (R452)(4)(f): TWO STATEMENTS OF THE CRITERION PAPER PRINTED WHOLE.

b837's reader of statements (tools/b837_statements.py) under this act's name ((R452)(2)(fl): "and b837's reader of statements, for (4)(f)"),
its form kept -- the composition read from part 2 by the keys tool, the kernel file read at the tag of the row by `git show`, no character
of a statement changed, a block holding a figure (15) forbids not printed, a control run and printed before a block is set, edition_text()
the function the keys tool calls at its write and holds to this bank's digest -- and set to (4)(f)'s task, which is not b837's table but two
blocks in it:

(R452)(4)(f): "After the composition of the criterion paper has agreed with part 2's digest by (a), and before its edition is written, b837's
reader of statements, under this act's name and committed before its run, sets into the composition: in the block of C1, the definition
whole, from its opening word to the last line of its body, as SIDEExplicitFormula/H2Sign.lean holds it from :24 at the tag of the row; and
after the block of C13, one block more, the definition `ControlFailureExists` whole as SIDEExplicitFormula/ControlFailureExists.lean holds
it from :23 at that tag, under one line that says the theorem above states this definition. The line under the table's heading gains one
sentence: "A definition is copied whole." No character of a statement is changed and no word of the navigator's stands in a block."

THE READING OF "the last line of its body" (this reader's own rule): from the declaration's line at the cited line, every line after it up to
the first blank line, that blank not taken; the rule finds the close only where the next line that is not blank opens a doc comment, a
declaration, an `end`, or is the file's end; else it prints the lines it read, sets nothing for that statement, and the closing carries it.
The tag: each row's cell, SIDE-explicit-formula v0.63, read from the composition's own rows C1 and C13.

THE CONTROL, run and printed before a block is set: the composition with the two blocks is written to a scratch file outside every repository
and read back; each of the two blocks is taken from what was read and set beside the kernel file's lines at the tag, character for
character; a planted block with one character changed reads DIFFERS. The `check` mode reads both blocks back from the edition once written.

Modes: `dry` prints and writes nothing; `bank` writes data/b842_statements.txt and data/b842_statements.json (each refused if it stands);
`check` reads the written edition and writes data/b842_statements_check.txt.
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
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b842_keys as K   # noqa: E402
import b842_worklist as WL   # noqa: E402

ACT = 'b842'
CRIT = 'day1/WEIL_POSITIVITY_IS_EQUIVALENT_TO_THE_RIEMANN_HYPOTHESIS_v3_15.md'
EDITION = 'day1/WEIL_POSITIVITY_IS_EQUIVALENT_TO_THE_RIEMANN_HYPOTHESIS_v3_16.md'
EF_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(WL.PP))), 'SIDE-explicit-formula')
KNAME = 'SIDE-explicit-formula'
TAG = 'v0.63'
HEADING = '### The statements, printed whole'
LINE = "Each statement is copied from the kernel at the tag of its row, from the declaration's opening word to the sign that opens its proof."
ADDED = 'A definition is copied whole.'
C1 = dict(label='C1', decl='B321.classK', name='classK', file='SIDEExplicitFormula/H2Sign.lean', line=24)
CFE = dict(label='C13', decl='B321.ControlFailureExists', name='ControlFailureExists', file='SIDEExplicitFormula/ControlFailureExists.lean', line=23)
UNDER = ('The theorem above states this definition, `B321.ControlFailureExists`, copied whole from `SIDEExplicitFormula/ControlFailureExists.lean` '
         ':23, SIDE-explicit-formula v0.63.')
CLOSERS = ('/--', '/-', 'def ', 'theorem ', 'lemma ', 'abbrev ', 'noncomputable ', 'instance ', 'structure ', 'private ', 'protected ', 'end ', 'end', 'namespace ', 'section ', '@[')
FIG = re.compile(r'(?<![\w.])\d+\.\d{5,}')   # ### (15): no figure of more than four places
BANK, BJSON, CBANK = os.path.join(D, 'b842_statements.txt'), os.path.join(D, 'b842_statements.json'), os.path.join(D, 'b842_statements_check.txt')
NL = '\n'


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def die(m):
    sys.exit('### NOT AS READ: %s -- NOTHING WRITTEN' % m)


def kfile(path):
    r = subprocess.run(['git', '-C', EF_DIR, 'show', '%s:%s' % (TAG, path)], capture_output=True)
    return None if r.returncode else r.stdout.decode('utf-8')


def tag_commit():
    r = subprocess.run(['git', '-C', EF_DIR, 'rev-parse', '%s^{commit}' % TAG], capture_output=True, text=True)
    return r.stdout.strip()


def composition():
    """The criterion paper composed with every key by tools/b842_keys.py, held to part 2's size and sha256."""
    pt = open(K.PART2, 'rb').read().decode('utf-8')
    eds, _h, keys, _l = K.parse(pt)
    e = [x for x in eds if x['src'] == CRIT]
    if len(e) != 1:
        die('part 2 names the criterion paper %d times' % len(e))
    e = e[0]
    if e['new'] != EDITION:
        die('part 2`s edition of the criterion paper is not %s' % EDITION)
    sb = K.blob(CRIT)
    if sb is None or len(sb) != e['src_bytes'] or sha(sb) != e['src_sha']:
        die('the criterion paper`s source at HEAD is not part 2`s')
    full, rows = K.compose(sb.decode('utf-8'), [k for k in keys if k['paper'] == CRIT])
    fb = full.encode('utf-8')
    ok = sha(fb) == e['new_sha'] and len(fb) == e['new_bytes'] and all(x['verdict'] == 'APPLIED' for x in rows)
    return full, e, ok


def whole(text, ln, name):
    """(lines, None) or (lines read, why): the declaration at ln through the last line before the first blank line, by the rule above"""
    if text is None:
        return None, 'the file absent at the tag'
    L = text.split(NL)
    if not 1 <= ln <= len(L):
        return None, 'the line beyond the file'
    first = L[ln - 1]
    if not first.startswith('def ') or not re.match(r'def %s\b' % re.escape(name), first):
        return None, 'the cited line is not the definition of %s (%r)' % (name, first[:80])
    j = ln
    while j < len(L) and L[j].strip() != '':
        j += 1
    body = L[ln - 1:j]
    k = j
    while k < len(L) and L[k].strip() == '':
        k += 1
    nxt = L[k].strip() if k < len(L) else ''
    if not (k >= len(L) or nxt == '' or any(nxt.startswith(c) or nxt == c.strip() for c in CLOSERS)):
        return body, 'the close of the body not found by the rule: the next line not blank opens none of the forms (%r)' % nxt[:60]
    return body, None


def head_of(L, label, decl):
    h = [i for i, l in enumerate(L) if l.startswith('**%s** · `%s` · ' % (label, decl))]
    return h


def edition_text(full):
    """(text, parts): the composition with the two blocks set; dies where the table is not as read at step zero."""
    L = full.split(NL)
    hs = [i for i, l in enumerate(L) if l == HEADING]
    if len(hs) != 1 or L[hs[0] + 2] != LINE:
        die('the table`s heading and its line (%d headings)' % len(hs))
    parts = []
    out = list(L)
    # ### the line under the heading gains one sentence
    out[hs[0] + 2] = LINE + ' ' + ADDED
    # ### C1: its block's one line replaced by the definition whole
    h1 = head_of(out, 'C1', C1['decl'])
    if len(h1) != 1 or out[h1[0] + 2] != '```lean' or out[h1[0] + 3] != 'def classK (k : ℝ → ℂ) : Prop :=' or out[h1[0] + 4] != '```':
        die('the block of C1 as read at step zero (%d heads)' % len(h1))
    b1, why1 = whole(kfile(C1['file']), C1['line'], C1['name'])
    p1 = dict(C1, block=b1, why=why1, figure=bool(b1 and FIG.search(NL.join(b1))))
    parts.append(p1)
    if why1 is None and not p1['figure']:
        out[h1[0] + 3:h1[0] + 4] = b1
    # ### C13: one block more after its block, under the line
    h13 = head_of(out, 'C13', 'Window.controlFailureExists')
    if len(h13) != 1 or out[h13[0] + 2] != '```lean' or out[h13[0] + 4] != '```' or out[h13[0] + 5] != '':
        die('the block of C13 as read at step zero (%d heads)' % len(h13))
    b2, why2 = whole(kfile(CFE['file']), CFE['line'], CFE['name'])
    p2 = dict(CFE, block=b2, why=why2, figure=bool(b2 and FIG.search(NL.join(b2))))
    parts.append(p2)
    at = h13[0] + 6
    if why2 is None and not p2['figure']:
        out[at:at] = [UNDER, '', '```lean'] + b2 + ['```', '']
    elif p2['figure']:
        out[at:at] = [UNDER, '', 'Not printed: the definition holds a figure that may not be printed here.', '']
    return NL.join(out), parts


def block_after(text, marker, nth_fence=1):
    """the lines of the fenced lean block after the first line equal to or opening with marker"""
    L = text.split(NL)
    i = [k for k, l in enumerate(L) if l.startswith(marker)]
    if len(i) != 1:
        return None
    a = [k for k in range(i[0], len(L)) if L[k] == '```lean'][:1]
    if not a:
        return None
    b = [k for k in range(a[0] + 1, len(L)) if L[k] == '```'][:1]
    return L[a[0] + 1:b[0]] if b else None


def kernel_lines(p):
    t = kfile(p['file']).split(NL)
    return t[p['line'] - 1:p['line'] - 1 + len(p['block'])]


def run(mode):
    t0 = utc()
    full, e, ok = composition()
    if not ok:
        die('the criterion paper`s composition is not at part 2`s digest')
    tc = tag_commit()
    text, parts = edition_text(full)
    tb = text.encode('utf-8')
    ctl = []
    # ### THE CONTROL: written outside every repository, read back, each block beside the kernel's lines
    fd, tmp = tempfile.mkstemp(suffix='.md')
    os.close(fd)
    with open(tmp, 'wb') as f:
        f.write(tb)
    back = open(tmp, 'rb').read().decode('utf-8')
    os.remove(tmp)
    r1 = block_after(back, '**C1** · `B321.classK` · ')
    r2 = block_after(back, UNDER)
    k1, k2 = kernel_lines(parts[0]), kernel_lines(parts[1])
    ctl.append(('THE CONTROL: the block of C1 read back from the scratch edition equals SIDEExplicitFormula/H2Sign.lean :24 to :%d at %s, character for character' % (23 + len(k1), TAG), r1 == k1))
    ctl.append(('THE CONTROL: the block after C13 read back from the scratch edition equals SIDEExplicitFormula/ControlFailureExists.lean :23 to :%d at %s, character for character' % (22 + len(k2), TAG), r2 == k2))
    planted = list(k1)
    planted[-1] = planted[-1][:-1] + ('x' if planted[-1][-1:] != 'x' else 'y')
    ctl.append(('PLANTED: a block with one character changed reads DIFFERS', planted != k1))
    ctl.append(('the tag %s of the rows C1 and C13 in the composition, the kernel`s tag at %s' % (TAG, tc[:8]),
                all(('| %s |' % lab) in full and '%s %s' % (KNAME, TAG) in [c.strip() for c in l.split('|')] for lab in ('C1', 'C13') for l in full.split(NL) if l.startswith('| %s |' % lab))))
    def undo(s):
        s = s.replace(LINE + ' ' + ADDED, LINE, 1)
        s = s.replace(NL.join(k1), k1[0], 1)
        return s.replace(NL.join([UNDER, '', '```lean'] + k2 + ['```', '']) + NL, '', 1)
    ctl.append(('the line under the heading gains the one sentence, and nothing else of the composition changes: the three changes undone give it back byte for byte',
                text.count(ADDED) == 1 and undo(text) == full))
    ctl.append(('PLANTED: one character changed outside the blocks (the heading Placement) is found by the undoing',
                text.count('\n## Placement\n') == 1 and undo(text.replace('\n## Placement\n', '\n## Placemen\n', 1)) != full))
    ctl.append(('no figure (15) forbids in either block', not any(p['figure'] for p in parts)))
    ctl.append(('the close of each body found by the reader`s rule', all(p['why'] is None for p in parts)))
    rr = whole('def f : Prop :=\n  x\n\nfoo bar\n', 1, 'f')   # ### b842 mend: the plant had no blank line, so its body ran to the file's end (dry 23:44:58Z)
    ctl.append(('PLANTED: a body whose next line opens no declaration is not set (its lines printed)', rr[1] is not None))
    good = all(c for _w, c in ctl)
    nset = sum(1 for p in parts if p['why'] is None and not p['figure']) if good else 0
    L = ['%s -- (R452)(4)(f): TWO STATEMENTS OF THE CRITERION PAPER PRINTED WHOLE, %s (%s ; tools/b842_statements.py)' % (ACT, mode, t0), '',
         '### the composition of %s by part 2`s keys: %d bytes, sha256 %s, equal to part 2 (a) ; the edition %s with the two blocks: %d bytes, sha256 %s'
         % (CRIT, len(full.encode('utf-8')), sha(full.encode('utf-8'))[:16], EDITION, len(tb), sha(tb)[:16]),
         '### the kernel %s at %s (%s) ; no character of a statement changed ; no word of the navigator`s in a block' % (KNAME, TAG, tc[:8]), '']
    for p in parts:
        L.append('## %s, `%s`, `%s` :%d at %s: %s' % (p['label'], p['decl'], p['file'], p['line'], TAG,
                                                    'SET' if p['why'] is None and not p['figure'] else 'NOT SET: %s' % (p['why'] or 'a figure (15) forbids')))
        for i, l in enumerate(p['block'] or []):
            L.append('  :%d  %s' % (p['line'] + i, l))
        L.append('')
    L += ['## THE CONTROLS, run before a block is set'] + ['  %-170s %s' % (w, 'AS WANTED' if c else 'NOT AS WANTED') for w, c in ctl]
    L += ['', '### ### **STATEMENTS SET %d OF 2 ; THE CONTROL %s ; THE COMPOSITION %d BYTES %s ; THE EDITION %d BYTES %s ; %s.**' % (
        nset, 'EQUAL' if good else 'NOT AS WANTED', len(full.encode('utf-8')), sha(full.encode('utf-8'))[:16], len(tb), sha(tb)[:16],
        'BANKED' if mode == 'bank' and good else ('DRY' if good else 'HELD'))]
    print(NL.join(L))
    if mode != 'bank' or not good:
        return 0 if good else 1
    for p in (BANK, BJSON):
        if os.path.exists(p):
            die('%s stands already' % os.path.basename(p))
    with open(BANK, 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(L) + NL)
    with open(BJSON, 'x', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(dict(act=ACT, at=utc(), crit=CRIT, edition=EDITION, comp_sha=sha(full.encode('utf-8')), comp_bytes=len(full.encode('utf-8')),
                                edition_sha=sha(tb), edition_bytes=len(tb), tag=TAG, tag_commit=tc, set=nset,
                                parts=[dict(label=p['label'], decl=p['decl'], file=p['file'], line=p['line'], lines=len(p['block'] or []), set=p['why'] is None and not p['figure'])
                                       for p in parts], controls=[[w, c] for w, c in ctl]), ensure_ascii=False, indent=1) + NL)
    print('written data/b842_statements.txt and .json')
    return 0


def check():
    J = json.load(open(BJSON, encoding='utf-8'))
    p = os.path.join(WL.PP, *EDITION.split('/'))
    b = open(p, 'rb').read()
    t = b.decode('utf-8')
    full, e, ok = composition()
    _text, parts = edition_text(full)
    r1, r2 = block_after(t, '**C1** · `B321.classK` · '), block_after(t, UNDER)
    k1, k2 = kernel_lines(parts[0]), kernel_lines(parts[1])
    rows = [('the edition at the bank`s digest (%d bytes, %s)' % (J['edition_bytes'], J['edition_sha'][:16]), sha(b) == J['edition_sha'] and len(b) == J['edition_bytes']),
            ('the block of C1 read back from the edition equals the kernel`s lines at %s' % TAG, r1 == k1),
            ('the block after C13 read back from the edition equals the kernel`s lines at %s' % TAG, r2 == k2)]
    L = ['%s -- (R452)(4)(f): THE TWO BLOCKS READ BACK FROM THE WRITTEN EDITION %s (%s)' % (ACT, EDITION, utc()), '']
    L += ['  %-150s %s' % (w, 'EQUAL' if c else 'DIFFERS') for w, c in rows]
    L += ['', '### ### **THE TWO BLOCKS READ BACK FROM THE EDITION: %s.**' % ('EQUAL' if all(c for _w, c in rows) else 'NOT EQUAL')]
    with open(CBANK, 'x', encoding='utf-8', newline='\n') as f:
        f.write(NL.join(L) + NL)
    print(NL.join(L))
    return 0 if all(c for _w, c in rows) else 1


def main(argv):
    if argv in (['dry'], ['bank']):
        return run(argv[0])
    if argv == ['check']:
        return check()
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
