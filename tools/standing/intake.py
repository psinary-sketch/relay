# -*- coding: utf-8 -*-
"""standing/intake.py -- THE INTAKE OF A RULING'S BLOCK ((R382)(4) [S2], tools/standing/ v1.39.6, b772). Written by the Write tool;
committed before it runs ((R382) N2).

One dry run over a ruling's ferry bank, for the step zero of the act that receives it: each mismatch between the ruling and what the tools
match, named. Every needle is the tool's own, imported, so a change of a tool's needle changes this reading:

  THE BLOCK         the ruling's block (BLOCK BEGIN .. BLOCK END, standing.actfile.read_block), each key against the ruling's own text: act
                    against the ferry's ACT line and the act asked; ceiling_hours and last_slice_begun_by_hour against (3)'s figures;
                    paper_served against THE PAPER THIS ACT SERVES; clauses, each "<n> <word>" a clause "(n) " of the ruling and each
                    clause of the ruling named, the place and the holds by the two needles below; expectations against the ferry's
                    (Nk) and back; texts against the ruling's "---- [K]" blocks and the file each names; root_question's parts in the
                    root clause; defaults as key=value pairs (their clauses are [S5]'s). A ruling with no block is read by its text
                    alone: no block arm, and no mismatch for the block's absence.
  THE HOLDS CLAUSE  tools/standing/handoff.py's HOLD (:65): one line of the ferry bank opening "(n) THE DRAFT stands at"
  THE PLACE CLAUSE  handoff.py's PLACE (:61): one line carrying THE ACT'S PLACE, or the act's row of a places bank as handoff reads it
  THE TITLE         the act's TITLE_NEEDLES (standing.armnorm.needles_of) against the title its record composed (data/<act>_findings.json,
                    its `title`), each needle folded in the folded title (armnorm.title_ok's predicate, needle by needle); an unfound
                    needle named with the title's own span where a comma, an apostrophe's form or the case alone parts them. Before the
                    record writes the title the arm reads nothing and says VACUOUS in its verdict.
  THE PATHS         each path the ruling and the ferry name (standing.cites.ferry_paths: OK, NONE, the act's own or a clause's, to be
                    written) and each line cited after a path or after a bare file name of the papers (":n", ":n-:m", "REGISTRY :n")
                    within the file's lines at HEAD (a relay path untracked at HEAD by its working file)

  python -X utf8 -u tools/standing/intake.py dry <act> [<ferry bank>]   prints the reading; writes nothing
  python -X utf8 -u tools/standing/intake.py bank <act>                 the same, written to data/<act>_intake.txt and .json
  python -X utf8 -u tools/standing/intake.py controls [--bank]          (R382)(4) [S2]'s two controls and four plants; with --bank written
                                                                        to data/<act>_s2_controls.txt and .json, <act> data/act_current.json's

The papers' place is read from the orders reader (orders.PP, as handoff.py reads it) and never printed; a path of the papers is printed by
its path in the papers alone.
"""
import io
import json
import os
import re
import subprocess
import sys
import time

S = os.path.dirname(os.path.abspath(__file__))
T = os.path.dirname(S)
ROOT = os.path.dirname(T)
D = os.path.join(ROOT, 'data')
NL = '\n'
for _p in (S, T):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import handoff as H     # noqa: E402  -- HOLD, PLACE, PLACES, PROW: the needles the handoff page reads
import armnorm as AN    # noqa: E402  -- needles_of, fold_article: the entry-title arm's needles and fold
import actfile as AF    # noqa: E402  -- read_block
import cites as CI      # noqa: E402  -- ferry_paths, FERRY_PATH

ACT_LINE = re.compile(r'(?m)^ACT (b\d+) - ')
CLAUSE = re.compile(r'(?m)^\((\d+)\) ')
RUL_SPAN = re.compile(r'(?ms)^RULING \(R\d+\) BEGIN$(.*?)^RULING \(R\d+\) END$')
CEILING = re.compile(r'THE CEILING: (\d+) hours')
BEGUN_BY = re.compile(r'begun by hour (\d+)')
PAPER = re.compile(r'THE PAPER THIS ACT SERVES, by title: (.+?) \(')
EXPECT = re.compile(r'\((N\d+)\) ')
TEXT_HEAD = re.compile(r'(?m)^---- \[([A-Z]\d*)\] (.*)$')
LINES_AFTER = re.compile(r'((?:\s*,?\s*:\d+(?:\s*[-–]\s*:?\d+)?)+)')
LINE_NUM = re.compile(r':(\d+)(?:\s*[-–]\s*:?(\d+))?')
BARE_LINE = re.compile(r'(?<![\w/.-])([A-Z][A-Z0-9_]{2,}) :(\d+)')
WANTED_KEYS = ('act', 'kind', 'ceiling_hours', 'last_slice_begun_by_hour', 'paper_served', 'clauses', 'expectations', 'defaults', 'texts',
               'root_question')


def _git(repo, *a):
    r = subprocess.run(['git', '-C', repo] + list(a), capture_output=True)
    return r.returncode, r.stdout


def _rd(p):
    return io.open(p, encoding='utf-8', errors='replace').read().replace('\r', '') if os.path.exists(p) else None


def _pp():
    return getattr(H.OR, 'PP', None)


def _lines_of(repo, path, working=None):
    """the line count of a file at HEAD (CR set aside), else of its working file where `working` is given; None where neither holds it."""
    rc, out = _git(repo, 'show', 'HEAD:%s' % path)
    if rc == 0:
        t = out.decode('utf-8', 'replace').replace('\r', '')
    elif working and os.path.exists(working):
        t = _rd(working)
    else:
        return None
    return t.count(NL) + (0 if t.endswith(NL) or not t else 1)


def _row(rows, arm, item, state, detail=''):
    rows.append({'arm': arm, 'item': item, 'state': state, 'detail': detail})


# ================================================================ the arms
def arm_block(rows, act, text, blk):
    if blk is None:
        _row(rows, 'BLOCK', 'the block', 'NONE', 'the ruling carries no BLOCK BEGIN .. BLOCK END; read by its text alone')
        return
    rul = RUL_SPAN.search(text)
    rtext = rul.group(1) if rul else text
    clauses = dict((int(m.group(1)), rtext[m.start():(rtext.find(NL, m.start()) if rtext.find(NL, m.start()) >= 0 else len(rtext))])
                   for m in CLAUSE.finditer(rtext))
    ma = ACT_LINE.search(text)
    v = blk.get('act', '')
    ok = v == act and (ma is None or ma.group(1) == v)
    _row(rows, 'BLOCK', 'act', 'OK' if ok else 'MISMATCH', 'block %r ; asked %r ; the ACT line %r' % (v, act, ma.group(1) if ma else None))
    for key, rx, what in (('ceiling_hours', CEILING, '(3)`s THE CEILING'), ('last_slice_begun_by_hour', BEGUN_BY, '(3)`s begun by hour')):
        if key not in blk:
            continue
        m = rx.search(rtext)
        ok = m is not None and m.group(1) == blk[key].strip()
        _row(rows, 'BLOCK', key, 'OK' if ok else 'MISMATCH', 'block %r ; %s %r' % (blk[key], what, m.group(1) if m else None))
    if 'paper_served' in blk:
        m = PAPER.search(text)
        ok = m is not None and m.group(1).strip() == blk['paper_served'].strip()
        _row(rows, 'BLOCK', 'paper_served', 'OK' if ok else 'MISMATCH', 'block %r ; THE PAPER THIS ACT SERVES %r' % (blk['paper_served'], m.group(1) if m else None))
    named = {}
    if 'clauses' in blk:
        for part in [p.strip() for p in blk['clauses'].split(';') if p.strip()]:
            m = re.match(r'^(\d+) (.+)$', part)
            if not m:
                _row(rows, 'BLOCK', 'clauses', 'MISMATCH', 'a part %r is no "<n> <word>"' % part)
                continue
            n, word = int(m.group(1)), m.group(2).strip()
            named[n] = word
            line = clauses.get(n)
            if line is None:
                _row(rows, 'BLOCK', 'clause (%d) %s' % (n, word), 'MISMATCH', 'the ruling carries no clause (%d)' % n)
            elif word == 'holds' and not H.HOLD.search(line):
                _row(rows, 'BLOCK', 'clause (%d) holds' % n, 'MISMATCH', 'clause (%d) is not the line handoff.py`s HOLD reads' % n)
            elif word == 'place' and not H.PLACE.search(line):
                _row(rows, 'BLOCK', 'clause (%d) place' % n, 'MISMATCH', 'clause (%d) is not the line handoff.py`s PLACE reads' % n)
            else:
                _row(rows, 'BLOCK', 'clause (%d) %s' % (n, word), 'OK', line[:70])
        for n in sorted(set(clauses) - set(named)):
            _row(rows, 'BLOCK', 'clause (%d)' % n, 'MISMATCH', 'a clause of the ruling the block does not name: %s' % clauses[n][:70])
    if 'expectations' in blk:
        want = blk['expectations'].split()
        have = []
        for m in EXPECT.finditer(text):
            if m.group(1) not in have:
                have.append(m.group(1))
        ok = want == have
        _row(rows, 'BLOCK', 'expectations', 'OK' if ok else 'MISMATCH', 'block %s ; the ferry %s' % (' '.join(want), ' '.join(have)))
    if 'defaults' in blk:
        for part in [p.strip() for p in blk['defaults'].split(';') if p.strip()]:
            k, sep, v = part.partition('=')
            ok = bool(sep and k.strip() and v.strip())
            _row(rows, 'BLOCK', 'default %s' % k.strip(), 'READ' if ok else 'MISMATCH', part if ok else 'no key=value: %r' % part)
    if 'texts' in blk:
        heads = dict((m.group(1), m.group(2)) for m in TEXT_HEAD.finditer(text))
        for part in [p.strip() for p in blk['texts'].split(';') if p.strip()]:
            m = re.match(r'^([A-Z]\d*) -> ([\w.]+)', part)
            if not m:
                _row(rows, 'BLOCK', 'texts', 'MISMATCH', 'a part %r is no "<K> -> <file>"' % part)
                continue
            k, f = m.group(1), m.group(2)
            hd = heads.get(k)
            closed = ('---- end [%s]' % k) in text
            ok = hd is not None and closed and os.path.splitext(f)[0] in hd
            _row(rows, 'BLOCK', 'text [%s]' % k, 'OK' if ok else 'MISMATCH', 'its head %r ; closed %s ; the file %s named in it %s' % (
                (hd or '')[:60], closed, f, hd is not None and os.path.splitext(f)[0] in hd))
    if 'root_question' in blk:
        rn = [n for n, w in named.items() if w == 'root']
        line = clauses.get(rn[0]) if rn else None
        parts = [re.sub(r'^or ', '', p.strip()) for p in blk['root_question'].split(';') if p.strip()]
        miss = [p for p in parts if line is None or p not in line]
        _row(rows, 'BLOCK', 'root_question', 'OK' if not miss else 'MISMATCH', 'the root clause (%s) ; parts %d ; not in it %s' % (
            rn[0] if rn else 'NONE', len(parts), miss or 'NONE'))
    for k in blk:
        if k not in WANTED_KEYS:
            _row(rows, 'BLOCK', k, 'READ', 'a key no tool of this intake matches: %r' % blk[k][:60])
    if 'kind' in blk:
        _row(rows, 'BLOCK', 'kind', 'READ', blk['kind'])


def arm_holds(rows, act, text):
    hits = [(i, l) for i, l in enumerate(text.split(NL), 1) if H.HOLD.search(l)]
    wide = [i for i, l in enumerate(text.split(NL), 1) if H.HOLD_WIDE.search(l)]
    if len(hits) == 1:
        _row(rows, 'HOLDS', 'the holds clause', 'OK', ':%d %s ; the second shape %d' % (hits[0][0], hits[0][1][:60], len(wide)))
    elif not hits:
        _row(rows, 'HOLDS', 'the holds clause', 'MISMATCH', 'ABSENT: no line opening "(n) THE DRAFT stands at" (handoff.py`s HOLD, :65) ; the second shape %d' % len(wide))
    else:
        _row(rows, 'HOLDS', 'the holds clause', 'MISMATCH', 'read %d times (:%s), one wanted' % (len(hits), ', :'.join(str(i) for i, _l in hits)))


def arm_place(rows, act, text):
    hits = [i for i, l in enumerate(text.split(NL), 1) if H.PLACE.search(l)]
    if len(hits) == 1:
        _row(rows, 'PLACE', 'the place clause', 'OK', ':%d (handoff.py`s PLACE, :61)' % hits[0])
        return
    if not hits:
        pr = []
        for f in sorted(os.listdir(D)):
            if H.PLACES.match('data/' + f):
                for l in (_rd(os.path.join(D, f)) or '').split(NL):
                    m = H.PROW.match(l)
                    if m and m.group(1) == act:
                        pr.append(f)
        if len(pr) == 1:
            _row(rows, 'PLACE', 'the place clause', 'OK', 'none in the ferry; the act`s row of %s' % pr[0])
        else:
            _row(rows, 'PLACE', 'the place clause', 'MISMATCH', 'ABSENT: no line carrying THE ACT`S PLACE (handoff.py`s PLACE, :61) and %d places bank rows' % len(pr))
        return
    _row(rows, 'PLACE', 'the place clause', 'MISMATCH', 'read %d times (:%s), one wanted' % (len(hits), ', :'.join(str(i) for i in hits)))


def _loose(needle, extra):
    core = [c for c in needle if c not in extra]
    cls = '[%s]*' % re.escape(''.join(sorted(extra)))
    return cls.join(re.escape(c) for c in core)


APOS = re.compile("[’'`]")


def cause(needle, title):
    """the title's own span and the cause that parts it from the needle: a comma, an apostrophe's form or the case; else (None, 'not in
    the title')."""
    n, f = AN.fold_article(needle), AN.fold_article(title)
    m = re.search(_loose(n, {','}), f)
    if m:
        return m.group(0), 'a comma: the title reads %r, the needle %r' % (m.group(0)[:80], n[:80])
    na, fa = APOS.sub("'", n), APOS.sub("'", f)
    if na in fa:
        k = fa.find(na)
        return f[k:k + len(n)], 'an apostrophe`s form: the title reads %r, the needle %r' % (f[k:k + len(n)][:80], n[:80])
    if n.lower() in f.lower():
        k = f.lower().find(n.lower())
        return f[k:k + len(n)], 'the case: the title reads %r, the needle %r' % (f[k:k + len(n)][:80], n[:80])
    return None, 'not in the title: the needle %r' % n[:80]


def arm_title(rows, act, needles=None, title=None):
    needles = AN.needles_of(act) if needles is None else tuple(needles)
    if title is None:
        p = os.path.join(D, '%s_findings.json' % act)
        try:
            title = json.load(io.open(p, encoding='utf-8')).get('title') if os.path.exists(p) else None
        except ValueError:
            title = None
    if not title:
        _row(rows, 'TITLE', 'the title', 'VACUOUS', 'no composed title (data/%s_findings.json not written before the record): the act`s %d needles '
             'read against nothing' % (act, len(needles)))
        return
    if not needles:
        _row(rows, 'TITLE', 'the needles', 'MISMATCH', 'the act module carries no TITLE_NEEDLES')
        return
    f = AN.fold_article(title)
    for i, n in enumerate(needles, 1):
        if AN.fold_article(n) in f:
            _row(rows, 'TITLE', 'needle (%d)' % i, 'OK', n[:60])
        else:
            _span, why = cause(n, title)
            _row(rows, 'TITLE', 'needle (%d)' % i, 'MISMATCH', why)


def arm_paths(rows, act, text):
    pp = _pp()
    fp = CI.ferry_paths(text, act, ROOT, pp)
    for p, repo, st in fp:
        _row(rows, 'PATHS', p, 'MISMATCH' if st == 'NONE' else 'OK', '%s ; %s' % (repo, st))
    state = dict((p, (repo, st)) for p, repo, st in fp)
    seen = set()
    for m in CI.FERRY_PATH.finditer(text):
        p = m.group(0)
        la = LINES_AFTER.match(text, m.end())
        if not la:
            continue
        repo, st = state.get(p, ('?', 'NONE'))
        for ln in LINE_NUM.finditer(la.group(1)):
            hi = int(ln.group(2) or ln.group(1))
            key = (p, ln.group(0))
            if key in seen:
                continue
            seen.add(key)
            if repo == 'relay':
                n = _lines_of(ROOT, p, os.path.join(ROOT, *p.split('/')))
            elif pp and repo in ('PLACE-papers', 'both'):
                n = _lines_of(pp, p)
            else:
                n = None
            ok = n is not None and 0 < hi <= n
            _row(rows, 'LINES', '%s %s' % (p, ln.group(0)), 'OK' if ok else 'MISMATCH', 'the file`s lines %s' % (n if n is not None else 'UNREAD'))
    for m in BARE_LINE.finditer(text):
        word, hi = m.group(1), int(m.group(2))
        name = word + '.md'
        n = _lines_of(pp, name) if pp else None
        if n is None and os.path.exists(os.path.join(ROOT, name)):
            n = _lines_of(ROOT, name, os.path.join(ROOT, name))
        if n is None:
            continue   # ### a capital word before ":n" that names no file of either tree is no cite of a file
        ok = 0 < hi <= n
        _row(rows, 'LINES', '%s :%d' % (word, hi), 'OK' if ok else 'MISMATCH', 'the file %s`s lines %d' % (name, n))


# ================================================================ the dry run
def dry(act, text, needles=None, title=None):
    text = text.replace('\r', '')
    rows = []
    blk = AF.read_block(text)
    arm_block(rows, act, text, blk)
    arm_holds(rows, act, text)
    arm_place(rows, act, text)
    arm_title(rows, act, needles, title)
    arm_paths(rows, act, text)
    mis = [r for r in rows if r['state'] == 'MISMATCH']
    vac = [r for r in rows if r['state'] == 'VACUOUS']
    return {'act': act, 'block_keys': list(blk) if blk else None, 'rows': rows, 'mismatches': mis, 'vacuous': vac}


def foot(res):
    rows = res['rows']
    by = lambda arm: [r for r in rows if r['arm'] == arm]   # noqa: E731
    def word(arm):   # ### v1.39.7: each state counted apart, where v1.39.6 printed a READ row as OK (the block's four, 04:40:34Z)
        rs = by(arm)
        if not rs:
            return 'NONE'
        c = dict((s, sum(1 for r in rs if r['state'] == s)) for s in ('OK', 'READ', 'MISMATCH', 'VACUOUS'))
        if c['VACUOUS']:
            return 'VACUOUS'
        return ', '.join('%d %s' % (c[s], w) for s, w in (('OK', 'OK'), ('READ', 'READ'), ('MISMATCH', 'MISMATCHED')) if c[s]) or 'NONE'
    return ('### ### **THE INTAKE OF %s`S RULING: MISMATCHES %d ; THE BLOCK %s ; THE HOLDS %s ; THE PLACE %s ; THE TITLE %s ; THE PATHS %s ; '
            'THE LINES %s.**' % (res['act'], len(res['mismatches']), ('%d KEYS, %s' % (len(res['block_keys']), word('BLOCK'))) if res['block_keys']
                                 else 'NONE', word('HOLDS'), word('PLACE'), word('TITLE'), word('PATHS'), word('LINES')))


def report(res, src):
    L = ['%s -- THE INTAKE OF THE RULING`S BLOCK, (R382)(4) [S2], ONE DRY RUN OVER %s (tools/standing/intake.py, %s)' % (
        res['act'], src, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())), '',
        '### each mismatch between the ruling and what the tools match: the block`s keys, the holds clause (handoff.py`s HOLD), the place',
        '### clause (handoff.py`s PLACE), the title against the act`s TITLE_NEEDLES, each cited path and line; nothing written but this bank.', '']
    arm = None
    for r in res['rows']:
        if r['arm'] != arm:
            arm = r['arm']
            L += ['', '## %s' % arm]
        L.append('  %-9s %s : %s' % (r['state'], r['item'], r['detail']))
    L += ['', '## THE MISMATCHES, NAMED']
    L += ['  (%d) %s / %s: %s' % (i, r['arm'], r['item'], r['detail']) for i, r in enumerate(res['mismatches'], 1)] or ['  NONE']
    if res['vacuous']:
        L += ['  VACUOUS: %s' % '; '.join('%s / %s' % (r['arm'], r['item']) for r in res['vacuous'])]
    L += ['', foot(res), '']
    return NL.join(L)


def ferry_text(act, path=None):
    p = path or os.path.join(D, '%s_ferry.txt' % act)
    t = _rd(p)
    if t is None:
        raise SystemExit('### THE FERRY BANK IS NOT THERE: %s -- NOTHING READ' % os.path.relpath(p, ROOT).replace(os.sep, '/'))
    return t, os.path.relpath(p, ROOT).replace(os.sep, '/')


def _write(rel, text):
    p = os.path.join(ROOT, *rel.split('/'))
    with open(p + '.tmp', 'wb') as fh:
        fh.write(text.encode('utf-8'))
    os.replace(p + '.tmp', p)


# ================================================================ the controls
def controls():
    out = []
    t72, _s72 = ferry_text('b772')
    r = dry('b772', t72)
    ok = not r['mismatches'] and r['block_keys'] is not None and len(r['block_keys']) == 10
    out.append(('C1 (R382)`s block read clean', ok, foot(r), [x['item'] for x in r['vacuous']]))
    t71, _s71 = ferry_text('b771')
    r71 = dry('b771', t71)
    names = [(x['arm'], x['item'], x['detail']) for x in r71['mismatches']]
    want = len(names) == 2 and names[0][0] == 'HOLDS' and 'ABSENT' in names[0][2] and names[1][0] == 'TITLE' and names[1][2].startswith('a comma')
    out.append(('C2 b771`s ferry: its two mismatches named, the holds clause absent and the title`s comma', want, foot(r71),
                ['%s / %s: %s' % n for n in names]))
    # ### the plants, each in memory: the holds line taken out; the ceiling moved; a line cited past its file; b771's needle given the comma
    t_nohold = NL.join(l for l in t72.split(NL) if not H.HOLD.search(l))
    rp = dry('b772', t_nohold)
    got = sorted(set(x['arm'] for x in rp['mismatches']))
    out.append(('P1 (R382) with its holds line taken out: the holds arm and the block`s clause (11) mismatched', got == ['BLOCK', 'HOLDS'] and
                any('ABSENT' in x['detail'] for x in rp['mismatches']), foot(rp), ['%s / %s' % (x['arm'], x['item']) for x in rp['mismatches']]))
    rp = dry('b772', t72.replace('ceiling_hours: 30', 'ceiling_hours: 31'))
    out.append(('P2 the block`s ceiling_hours moved to 31: one mismatch, ceiling_hours', [x['item'] for x in rp['mismatches']] == ['ceiling_hours'],
                foot(rp), ['%s / %s' % (x['arm'], x['item']) for x in rp['mismatches']]))
    rp = dry('b772', t72 + NL + 'A planted cite: data/b771_price.txt :99999.' + NL)
    out.append(('P3 a line cited past its file (data/b771_price.txt :99999): one mismatch, that line', [x['item'] for x in rp['mismatches']] ==
                ['data/b771_price.txt :99999'], foot(rp), ['%s / %s' % (x['arm'], x['item']) for x in rp['mismatches']]))
    nd = list(AN.needles_of('b771'))
    fixed = [n.replace(') and its pending events', '), and its pending events') for n in nd]
    rp = dry('b771', t71, needles=fixed)
    out.append(('P4 b771`s needle (7) given the composer`s comma: the title arm OK, one mismatch left, the holds', [x['arm'] for x in rp['mismatches']] ==
                ['HOLDS'] and fixed != nd, foot(rp), ['%s / %s' % (x['arm'], x['item']) for x in rp['mismatches']]))
    return out


def controls_text(out):
    L = ['%s -- THE CONTROLS OF tools/standing/ v1.39.6, (R382)(4) [S2], THE INTAKE OF A RULING`S BLOCK (tools/standing/intake.py, %s)' % (
        _act_current(), time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())), '',
        '### the ruling`s controls: "this ruling`s block read clean; b771`s ferry read and its two mismatches named (the holds clause absent;',
        '### the title`s comma)"; four plants beside them, each in memory; nothing written but this bank.', '']
    for name, ok, ft, det in out:
        L += ['## %s: %s' % (name, 'AS WANTED' if ok else 'NOT AS WANTED'), '  ' + ft]
        L += ['  %s' % d for d in det] or ['  (none named)']
        L.append('')
    n = sum(1 for o in out if o[1])
    L += ['### ### **[S2]`S CONTROLS : %d OF %d AS WANTED.**' % (n, len(out)), '']
    return NL.join(L), n == len(out)


def _act_current():
    try:
        return json.load(io.open(os.path.join(D, 'act_current.json'), encoding='utf-8'))['act']
    except (OSError, ValueError, KeyError):
        return '?'


def main(argv):
    if argv[:1] == ['dry'] and len(argv) in (2, 3):
        t, src = ferry_text(argv[1], argv[2] if len(argv) == 3 else None)
        res = dry(argv[1], t)
        print(report(res, src))
        return 0
    if argv[:1] == ['bank'] and len(argv) == 2:
        t, src = ferry_text(argv[1])
        res = dry(argv[1], t)
        txt = report(res, src)
        _write('data/%s_intake.txt' % argv[1], txt)
        _write('data/%s_intake.json' % argv[1], json.dumps(res, ensure_ascii=False, indent=1) + NL)
        print(txt)
        print('written data/%s_intake.txt and .json' % argv[1])
        return 0
    if argv[:1] == ['controls'] and argv[1:] in ([], ['--bank']):
        out = controls()
        txt, ok = controls_text(out)
        print(txt)
        if argv[1:] == ['--bank']:
            a = _act_current()
            _write('data/%s_s2_controls.txt' % a, txt)
            _write('data/%s_s2_controls.json' % a, json.dumps([{'name': n, 'as_wanted': o, 'foot': f, 'named': d} for n, o, f, d in out],
                                                              ensure_ascii=False, indent=1) + NL)
            print('written data/%s_s2_controls.txt and .json' % a)
        return 0 if ok else 1
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
