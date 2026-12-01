# -*- coding: utf-8 -*-
"""standing/v1400.py -- THE CONTROLS OF v1.40.0 ((R384)(10)(d) as the author's word of 2026-12-01 amends it, (1) and (2), data/b774_amendments.json
row 1; and b774 defect (a), the ruling delivered as a file), in v1341.py's form: each instance read through the route as it stood at BASE
(relay 672b6ec4, b774's opening row, tools/standing/ at v1.39.21, read from its blobs) and through the repaired route on disk; AS WANTED
where the old route fails the instance and the new passes it; a GUARD where no old route can fail. THE COMPILE CONTROL RUNS FIRST. The
free memory is printed before each control. The planted folders stand under the state folder on the data volume and are removed by their
own absolute path after each control; no write reaches the relay, PLACE-papers or a kernel. Written at b774 by the Write tool; no identifier
of the author is read into any string here.

  (moves)     tools/standing/legacy.py moves(): the ruling's moves read from data/<act>_amendments.json -- the row carrying `moves`, its
              `deposits` and `stands_in`; nothing moved where the act deposits or no row carries them; a key outside MOVE_KEYS refused.
  (seal)      tools/standing/close.py prev_missing() at the seal (:463 at BASE): the planted act that deposits nothing, its pass in the previous
              act's mode moved, is sealed without the run; the planted act that deposits, its banks the same, still refuses.
  (order)     tools/act_close.py close_refuses(): the planted act that deposits nothing closes past the moved steps [20] and [23], the read
              that stands in for [20] required in its place and step [20] itself refused as moved; the planted act that deposits still refuses.
  (delivery)  tools/standing/chain.py act_sessions() and word_line(), and tools/standing/fold/citation.tpl's ferry reader: a ruling delivered
              as a file, the author's word opening with the act's anchor and naming the opening of the ferry bank's sha256, read as the
              delivery; a word naming another digest refused; a pasted delivery read as before; the live act's sessions printed.
  (version)   tools/standing/VERSION moved to v1.40.0.

  python -X utf8 -u tools/standing/v1400.py control [moves|seal|order|delivery|version ...] [--bank]
"""
import hashlib
import io
import json
import os
import sys
import tempfile
import time
import types

S = os.path.dirname(os.path.abspath(__file__))
T = os.path.dirname(S)
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
NL = '\n'
BASE = '672b6ec4'   # ### b774's opening row: tools/standing/ at v1.39.21, the routes before this repair
for p_ in (T, S):
    if p_ not in sys.path:
        sys.path.insert(0, p_)
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

import act as A                 # noqa: E402
import compilecontrol as CC     # noqa: E402
import figbank as FB            # noqa: E402
import statedir as SD           # noqa: E402
import v1340 as V               # noqa: E402  (show, free_line, remove_tree)


def show(rel):
    return V.show(BASE, rel)


def at_base(rel, name, path):
    """the module `rel` as it stood at BASE, executed from its blob with its __file__ the file on disk (so its folders resolve as the live
    module's), or None where BASE holds no such blob."""
    src = show(rel)
    if not src:
        return None
    m = types.ModuleType(name)
    m.__file__ = path
    exec(compile(src, '%s@%s' % (rel, BASE), 'exec'), m.__dict__)
    return m


def case(L, cls, what, old_, new, old_fails, new_passes):
    ok = bool(old_fails) and bool(new_passes)
    L += ['  (%s) %s' % (cls, what), '      BEFORE (v1.39.21): %s -> %s' % (old_, 'FAILS' if old_fails else 'DOES NOT FAIL'),
          '      AFTER  (v1.40.0): %s -> %s' % (new, 'PASSES' if new_passes else 'DOES NOT PASS'), '      %s' % ('AS WANTED' if ok else 'NOT AS WANTED')]
    return ok


def guard(L, cls, what, new, holds):
    L += ['  (%s) GUARD, NO FAILING SIDE: %s' % (cls, what), '      AFTER  (v1.40.0): %s -> %s' % (new, 'HOLDS' if holds else 'DOES NOT HOLD'),
          '      %s' % ('AS WANTED' if holds else 'NOT AS WANTED')]
    return bool(holds)


def _tmp(prefix):
    sc = os.path.abspath(SD.STATE)
    return sc, os.path.abspath(tempfile.mkdtemp(prefix=prefix, dir=sc))


def _drop(sc, root, prefix):
    if os.path.commonpath([sc, root]) == sc and os.path.basename(root).startswith(prefix) and root != sc:
        V.remove_tree(root)
    return not os.path.exists(root)


def _w(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(text)


def _amend(dd, act, deposits, moves_, stands_in=None):
    _w(os.path.join(dd, '%s_amendments.json' % act), json.dumps(dict(rows=[dict(at='2026-01-01T00:00:00Z', clause='a planted word', words='planted', widens=[],
                                                                                   narrows=[]), dict(at='2026-01-02T00:00:00Z', clause='a planted move',
                                                                                                     words='planted', widens=[], narrows=[], deposits=deposits,
                                                                                                     moves=moves_, stands_in=stands_in or {})]), indent=1))


FOUR = ['prev', 'postpush', 'mirror', 'project_set']


# ================================================================================ (moves)
def control_moves():
    L, g, n = ['### (moves) (R384)(10)(d) AS AMENDED (1): THE RULING`S MOVES READ THROUGH tools/standing/legacy.py'], 0, 0
    import legacy as LG
    old = at_base('tools/standing/legacy.py', 'legacy_v13921', os.path.join(S, 'legacy.py'))
    sc, root = _tmp('v1400m_')
    try:
        dd = os.path.join(root, 'data')
        _amend(dd, 'b998', False, FOUR, {'postpush': 'data/b998_remote_heads.txt'})
        _amend(dd, 'b997', True, FOUR)
        _amend(dd, 'b996', False, ['prev', 'elsewhere'])
        mv = LG.moves('b998', dd)
        n += 1
        g += case(L, 'moves', 'a planted act depositing nothing, its row 2 moving the four runs with a read standing in for the post-push suite',
                  'legacy.moves at BASE: %s' % ('ABSENT' if not hasattr(old, 'moves') else 'PRESENT'), 'moves %s ; deposits %s ; stands_in %s ; row %s' % (
                      mv['moves'], mv['deposits'], mv['stands_in'], mv['row']),
                  not hasattr(old, 'moves'), mv['moves'] == tuple(FOUR) and mv['deposits'] is False and mv['row'] == 2 and 'postpush' in mv['stands_in'])
        m7 = LG.moves('b997', dd)
        n += 1
        g += guard(L, 'moves', 'a planted act that deposits, its row naming the same four: nothing moved', 'moves %s ; deposits %s' % (m7['moves'], m7['deposits']),
                   m7['moves'] == () and m7['deposits'] is True)
        m0 = LG.moves('b995', dd)
        n += 1
        g += guard(L, 'moves', 'a planted act with no amendments bank: nothing moved', 'moves %s ; deposits %s ; row %s' % (m0['moves'], m0['deposits'], m0['row']),
                   m0['moves'] == () and m0['deposits'] is True and m0['row'] is None)
        try:
            LG.moves('b996', dd)
            r6 = 'READ'
        except SystemExit as e:
            r6 = str(e)[:110]
        n += 1
        g += guard(L, 'moves', 'a planted row moving a run outside MOVE_KEYS refuses', r6, r6.startswith('### THE MOVES OF'))
        live = LG.moves(A.current().get('act'))
        n += 1
        g += guard(L, 'moves', 'the live act`s moves, data/%s_amendments.json' % A.current().get('act'), 'moves %s ; deposits %s ; stands_in %s ; row %s' % (
            live['moves'], live['deposits'], live['stands_in'], live['row']), True)
    finally:
        gone = _drop(sc, root, 'v1400m_')
    n += 1
    g += guard(L, 'moves', 'the planted folder removed by its own absolute path', 'removed %s' % gone, gone)
    return L, g, n


# ================================================================================ (seal)
OLD_463 = "missing = [q for q in aparts if A.jl('%s_prevrun_exercise_%s.json' % (act, q)).get('mode') != 'prev']"


def control_seal():
    L, g, n = ['### (seal) (R384)(10)(d) AS AMENDED (1): THE SEAL SETS THE PASS IN THE PREVIOUS ACT`S MODE ASIDE FOR AN ACT THAT DEPOSITS NOTHING'], 0, 0
    import close as CL
    base_src = show('tools/standing/close.py') or ''
    at463 = base_src.split(NL)[462] if len(base_src.split(NL)) > 462 else ''
    n += 1
    g += guard(L, 'seal', 'tools/standing/close.py :463 at BASE is the read the repair replaces', at463.strip()[:120], at463.strip() == OLD_463)
    sc, root = _tmp('v1400s_')
    try:
        dd = os.path.join(root, 'data')
        _amend(dd, 'b998', False, FOUR, {'postpush': 'data/b998_remote_heads.txt'})
        _amend(dd, 'b997', True, FOUR)
        aparts = ['act', 'standing-a1']

        def jl(name):
            p = os.path.join(dd, name)
            return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}
        old_missing = lambda act: [q for q in aparts if jl('%s_prevrun_exercise_%s.json' % (act, q)).get('mode') != 'prev']   # noqa: E731  (:463 at BASE)
        m8, l8 = CL.prev_missing('b998', aparts, jl=jl, dd=dd)
        n += 1
        g += case(L, 'seal', 'a planted act depositing nothing, the pass moved, no part run on the previous act`s banks: the seal`s read of the parts',
                  ':463 at BASE: missing %s -> the seal refuses' % old_missing('b998'), 'prev_missing: missing %s ; %s' % (m8, (l8 or [''])[0].strip()[:150]),
                  bool(old_missing('b998')), m8 == [] and len(l8) == 1 and 'SET ASIDE' in l8[0])
        m7, l7 = CL.prev_missing('b997', aparts, jl=jl, dd=dd)
        n += 1
        g += guard(L, 'seal', 'a planted act that deposits, its banks the same: the seal still refuses on the parts not run', 'missing %s ; lines %d' % (m7, len(l7)),
                   m7 == aparts and l7 == [] and m7 == old_missing('b997'))
        for q in aparts:
            _w(os.path.join(dd, 'b997_prevrun_exercise_%s.json' % q), json.dumps(dict(mode='prev')))
        m7b, _l = CL.prev_missing('b997', aparts, jl=jl, dd=dd)
        n += 1
        g += guard(L, 'seal', 'the depositing act with each part run in the previous act`s mode: none missing, as before', 'missing %s' % m7b, m7b == [] == old_missing('b997'))
    finally:
        gone = _drop(sc, root, 'v1400s_')
    n += 1
    g += guard(L, 'seal', 'the planted folder removed by its own absolute path', 'removed %s' % gone, gone)
    new_src = io.open(os.path.join(S, 'close.py'), encoding='utf-8').read().replace('\r', '')
    n += 1
    g += guard(L, 'seal', 'seal_write reads the parts through prev_missing on disk, the read of :463 at BASE gone', 'prev_missing called %s ; the old read %s' % (
        'missing, set_aside = prev_missing(act, aparts)' in new_src, 'PRESENT' if OLD_463 in new_src else 'ABSENT'),
        'missing, set_aside = prev_missing(act, aparts)' in new_src and OLD_463 not in new_src)
    return L, g, n


# ================================================================================ (order)
def _plant_close(dd, act, skip):
    import act_close as AC
    for k, _w_, e in AC.close_steps():
        p = AC._evidence(e, act, dd)
        if p and k not in skip:
            _w(p, json.dumps(dict(ready=True)) if p.endswith('.json') else 'planted\n')


def control_order():
    L, g, n = ['### (order) (R384)(10)(d) AS AMENDED (1) AND (2): THE CLOSE ORDER SETS THE MOVED STEPS ASIDE FOR AN ACT THAT DEPOSITS NOTHING'], 0, 0
    import act_close as AC
    old = at_base('tools/act_close.py', 'act_close_v13921', os.path.join(T, 'act_close.py'))
    sc, root = _tmp('v1400o_')
    try:
        dd = os.path.join(root, 'data')
        for act in ('b998', 'b997'):
            _plant_close(dd, act, (20, 23))
        _w(os.path.join(dd, 'b998_remote_heads.txt'), 'planted: each remote`s head read after the pushes, equal to the pushed commits\n')
        _amend(dd, 'b998', False, FOUR, {'postpush': 'data/b998_remote_heads.txt'})
        _amend(dd, 'b997', True, FOUR)
        o25, n25 = old.close_refuses('b998', 25, dd=dd), AC.close_refuses('b998', 25, dd=dd)
        n += 1
        g += case(L, 'order', 'a planted act depositing nothing: every bank of [1] to [22] but [20], the read standing in for [20], no mirror [23]; step [25] asked',
                  (o25 or 'MAY RUN')[:150], (n25 or 'MAY RUN')[:150], o25.startswith('### THE CLOSE IN ONE ORDER') and 'STEP [20]' in o25, n25 == '')
        n20 = AC.close_refuses('b998', 20, dd=dd)
        n += 1
        g += guard(L, 'order', 'the moved step [20] itself, asked: refused as moved, the read standing in named', n20[:200],
                   'MOVED TO THE DEPOSIT ACT' in n20 and 'b998_remote_heads.txt STANDS IN ITS PLACE' in n20)
        n23 = AC.close_refuses('b998', 23, dd=dd)
        n += 1
        g += guard(L, 'order', 'the moved step [23] itself, asked: refused as moved, nothing standing in', n23[:200],
                   'MOVED TO THE DEPOSIT ACT' in n23 and 'NOTHING STANDS IN ITS PLACE' in n23)
        o7, n7 = old.close_refuses('b997', 25, dd=dd), AC.close_refuses('b997', 25, dd=dd)
        n += 1
        g += guard(L, 'order', 'a planted act that deposits, its banks the same: step [25] still refused on [20], as at BASE', (n7 or 'MAY RUN')[:160],
                   n7.startswith('### THE CLOSE IN ONE ORDER') and 'STEP [20]' in n7 and n7 == o7)
        os.remove(os.path.join(dd, 'b998_remote_heads.txt'))
        n25b = AC.close_refuses('b998', 25, dd=dd)
        n += 1
        g += guard(L, 'order', 'the act depositing nothing with the read standing in for [20] absent: step [25] refused on that read', (n25b or 'MAY RUN')[:180],
                   'STEP [20]' in n25b and 'b998_remote_heads.txt' in n25b)
    finally:
        gone = _drop(sc, root, 'v1400o_')
    n += 1
    g += guard(L, 'order', 'the planted folder removed by its own absolute path', 'removed %s' % gone, gone)
    return L, g, n


# ================================================================================ (delivery) b774 defect (a)
ANCHOR = 'The planted word delivers the ruling'
PLANT = ('44444444-0000-4000-8000-000000000004', '55555555-0000-4000-8000-000000000005')


def _plant_delivery(root, word_digest, pasted=False):
    proj, relay = os.path.join(root, 'proj'), os.path.join(root, 'relay')
    ferry = 'RULING (RX) BEGIN\nthe planted ruling\nRULING (RX) END\nFERRY BEGIN\nthe planted ferry\nFERRY END\n'
    _w(os.path.join(relay, 'data', 'b998_ferry.txt'), ferry)
    dg = hashlib.sha256(ferry.encode('utf-8')).hexdigest()[:16]
    text = ('%s and four files, part 1 named by its size and the opening of its sha256, %s.' % (ANCHOR, word_digest if word_digest else dg)) if not pasted else (
        '%s\n%s' % (ANCHOR, ferry.rstrip('\n')))
    rows = ({'type': 'user', 'uuid': 'v1', 'parentUuid': None, 'timestamp': '2026-01-01T00:00:01Z', 'message': {'role': 'user', 'content': text}},
            {'type': 'assistant', 'uuid': 'v2', 'parentUuid': 'v1', 'timestamp': '2026-01-01T00:00:02Z', 'message': {'role': 'assistant', 'content': []}})
    _w(os.path.join(proj, PLANT[0] + '.jsonl'), NL.join(json.dumps(o) for o in rows) + NL)
    cur = dict(act='b998', anchor=ANCHOR, tail='FERRY END', ferry='data/b998_ferry.txt', session=PLANT[0], prev_session=PLANT[1])
    _w(os.path.join(relay, 'data', 'act_current.json'), json.dumps(cur))
    _w(os.path.join(relay, 'tools', 'b998_worklist.py'), "SESSION_ID = '%s'\nSESSIONS_AFTER = ()\n" % PLANT[0])
    return proj, relay, cur, dg


def _sessions(mod, relay, proj, cur):
    try:
        return mod.act_sessions(relay=relay, proj=proj, cur=cur), ''
    except SystemExit as e:
        return None, str(e)[:110]


class _C(object):
    """a planted b677 module: its reader refuses as b677's does where no user text is a delivery, or returns the pasted text it holds."""
    def __init__(self, pasted_text=None):
        self.pasted_text = pasted_text

    def ferry_text(self):
        if self.pasted_text is None:
            raise SystemExit('### NO USER TEXT OF THE ACT`S SESSIONS IS A DELIVERY -- NOTHING WRITTEN')
        return self.pasted_text


_K = types.SimpleNamespace(RULING_ANCHOR='RULING (RX) BEGIN', TAIL='FERRY END')


def _reader(mod, C, relay, proj):
    if not hasattr(mod, 'ferry_reader'):
        return None, 'ferry_reader ABSENT'
    try:
        return mod.ferry_reader(C, _K, relay, proj)(), ''
    except SystemExit as e:
        return None, str(e)[:110]


def control_delivery():
    L, g, n = ['### (delivery) b774 DEFECT (a): THE RULING DELIVERED AS A FILE, READ AS THE DELIVERY'], 0, 0
    import chain as CH
    old = at_base('tools/standing/chain.py', 'chain_v13921', os.path.join(S, 'chain.py'))
    for k, (label, wd, pasted) in enumerate((('the word naming the bank`s digest', None, False), ('a word naming another digest', '0123456789abcdef', False),
                                              ('a pasted delivery', None, True))):
        sc, root = _tmp('v1400d_')
        try:
            proj, relay, cur, dg = _plant_delivery(root, wd, pasted)
            so, eo = _sessions(old, relay, proj, cur)
            sn, en = _sessions(CH, relay, proj, cur)
            want = 'RULING (RX) BEGIN\nthe planted ruling\nRULING (RX) END\nFERRY BEGIN\nthe planted ferry\nFERRY END'
            if k == 0:
                n += 1
                g += case(L, 'delivery', 'a planted session whose one user text is the author`s word opening with the anchor and naming %s, the bank`s digest' % dg,
                          'act_sessions at BASE: %s' % (so or eo), 'act_sessions: %s' % (sn or en), so is None and eo.startswith('### NO DELIVERY'),
                          sn == [(PLANT[0], 1)] and CH.word_line(CH.path_of(PLANT[0], proj), ANCHOR, dg) == 1)
                ro, eo2 = _reader(old, _C(), relay, proj)
                rn, en2 = _reader(CH, _C(), relay, proj)
                n += 1
                g += case(L, 'delivery', 'the citation tool`s ferry reader over the same session, b677`s reader refusing (no user text a delivery)',
                          'BASE: %s' % (eo2 or 'READ'), 'ferry_reader: %s' % (('%d characters, from %r to %r' % (len(rn), rn[:17], rn[-9:])) if rn else en2),
                          ro is None, rn == want)
            elif k == 1:
                n += 1
                g += guard(L, 'delivery', 'a planted word naming another digest than the bank`s (%s): refused, as at BASE' % dg, sn or en,
                           sn is None and en.startswith('### NO DELIVERY') and so is None)
                rn, en2 = _reader(CH, _C(), relay, proj)
                n += 1
                g += guard(L, 'delivery', 'the ferry reader over the word naming another digest: refused', rn or en2, rn is None and en2.startswith('### NO DELIVERY'))
            else:
                n += 1
                g += guard(L, 'delivery', 'a planted pasted delivery (the anchor, then the ferry`s closing marker alone on a later line): read as at BASE', '%s ; BASE %s' % (
                    sn or en, so or eo), sn == so == [(PLANT[0], 1)])
                rn, en2 = _reader(CH, _C('the pasted text'), relay, proj)
                n += 1
                g += guard(L, 'delivery', 'the ferry reader where b677`s reader finds a pasted delivery: that text taken, the bank not read', rn or en2, rn == 'the pasted text')
        finally:
            gone = _drop(sc, root, 'v1400d_')
        n += 1
        g += guard(L, 'delivery', 'the planted folder of %s removed by its own absolute path' % label, 'removed %s' % gone, gone)
    t_old, t_new = show('tools/standing/fold/citation.tpl') or '', io.open(os.path.join(S, 'fold', 'citation.tpl'), encoding='utf-8').read().replace('\r', '')
    INSTALL = 'C.ferry_text = _CHN.ferry_reader(C, K, ROOT)'
    lo_, ln_ = t_old.split(NL), t_new.split(NL)
    at_new = [i + 1 for i, l in enumerate(ln_) if INSTALL in l]
    moved_lines = [i + 1 for i, (a, b) in enumerate(zip(lo_, ln_)) if a != b]
    n += 1
    g += case(L, 'delivery', 'tools/standing/fold/citation.tpl installs the reader on its line :48, no line of the template moved (the acts before b735 key their overrides by line)',
              'at BASE: installed %s ; lines %d' % (INSTALL in t_old, len(lo_)), 'on disk: installed at %s ; lines %d ; lines differing %s' % (at_new, len(ln_), moved_lines),
              INSTALL not in t_old, at_new == [48] and len(ln_) == len(lo_) and moved_lines == [48])
    cur = A.current()
    try:
        live, el = CH.act_sessions(), ''
    except SystemExit as e:
        live, el = None, str(e)[:110]
    try:
        lo = old.act_sessions()
        eo = ''
    except SystemExit as e:
        lo, eo = None, str(e)[:110]
    n += 1
    g += case(L, 'delivery', 'the live act %s, its ruling delivered as a file by the word at its anchor (data/act_current.json)' % cur.get('act'),
              'act_sessions at BASE: %s' % (lo or eo), 'act_sessions: %s ; the bank`s digest %s' % (
                  ', '.join('%s from :%d' % (s[:8], a) for s, a in live) if live else el, CH.ferry_digest(cur)),
              lo is None and eo.startswith('### NO DELIVERY'), bool(live) and live[0][1] > 1)
    return L, g, n


# ================================================================================ (version)
def control_version():
    L, g, n = ['### (version): THE STANDING VERSION PRINTED'], 0, 0
    ver = io.open(os.path.join(S, 'VERSION'), encoding='utf-8').read().strip()
    o = (show('tools/standing/VERSION') or '').strip()
    n += 1
    g += case(L, 'version', 'tools/standing/VERSION', o, ver, o == 'v1.39.21', ver == 'v1.40.0')
    return L, g, n


CONTROLS = dict(moves=control_moves, seal=control_seal, order=control_order, delivery=control_delivery, version=control_version)
ORDER = ('moves', 'seal', 'order', 'delivery', 'version')


def main(argv):
    if not argv or argv[0] != 'control':
        sys.exit(__doc__)
    names = [a for a in ORDER if a in argv[1:]] or list(ORDER)
    act = A.current().get('act')
    out = ['%s -- THE CONTROLS OF tools/standing/ v1.40.0, (R384)(10)(d) AS THE AUTHOR`S WORD OF 2026-12-01 AMENDS IT AND b774 DEFECT (a) (%s)' % (
        act, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())), '', '## THE CONTROLS',
        '  the bank is its controls: the compile control first, then each repair`s instances through both routes; the free memory read before each; '
        'written through tools/standing/figbank.py', '',
        '### THE COMPILE CONTROL, BEFORE ANY FIGURE ((R345)(2)(i), carried):'] + CC.lines(CC.check(act)) + [
        '', '### each case through both routes, the route before read from %s' % BASE, '']
    tg = tn = 0
    per = []
    for k in names:
        out.append(V.free_line())
        try:
            L, g, c = CONTROLS[k]()
        except (Exception, SystemExit) as e:  # noqa: BLE001
            L, g, c = ['### (%s) THE CONTROL RAISED %s: %s -- NOT AS WANTED' % (k, type(e).__name__, e)], 0, 1
        out += L + ['']
        tg, tn = tg + g, tn + c
        per.append('(%s) %d of %d' % (k, g, c))
    out.append('### per repair: %s' % ' ; '.join(per))
    out.append('### ### **v1.40.0: CONTROLS %s ; CASES %d ; AS WANTED %d ; %s.**' % (', '.join('(%s)' % k for k in names), tn, tg, 'ALL AS WANTED' if tg == tn else 'NOT ALL AS WANTED'))
    print(NL.join(out))
    if '--bank' in argv:
        r = FB.write(os.path.join(D, '%s_standing_v1400.txt' % act), NL.join(out))
        print('written data/%s_standing_v1400.txt (figbank: %s)' % (act, r['why']))
    return 0 if tg == tn else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
