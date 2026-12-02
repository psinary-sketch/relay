# -*- coding: utf-8 -*-
"""standing/prevdry.py -- v1.24.0, (R354)(2)(i), b743 events (3), (7): THE PRE-LOCK DRY RUNS PREV MODE. Every part's sources() is exercised in
`--prev` mode before the lock, so an act module that reads its own banks by name (b743's :561 `jl('b743_kernel_bases.json')`, rebound to b742's
absent bank; :575 `K.SITTING_PP[0]` on b742's empty tuple) breaks before the lock and not after it. The checks tool is rendered from the act module
(or from a module text given, a blob read at its commit), run with `--prev --part <p>`, and only sources(NEED[p]) is called: main() is never
called and nothing the suite writes is written (b743's read-only simulation, scratch prevsim743.py, promoted). Each part in its own process, in
the foreground, one per call; the result banked as data/<act>_prevdry_<part>.json with the module's blob, so a module edited after its run is
read as not run. The lock gate (standing/prelock.py gate) reads every part of the act banked OK at the module's present blob, or is NOT CLEAR.
Written at b744 by the Write tool.

v1.38.27, (R378)(8) [K27]: at an act that writes Lean and no paper (tools/standing/cadence.py's kind) the act-root chain's four parts,
standing-b2a to standing-b2d, are not run at the prev-mode dry: `run` sends none of them and banks nothing for it, and the gate (the lock
gate's prev-mode read) prints each HELD and asks no bank of it, its reading held to the parts that run. At an act of the other kind the
four are required as before.

v1.38.28, (R378)(8) [K28], THE PREV-MODE DRY'S SECOND SEND, the form of tools/b767_b2dsend.py: where `run`'s send of a part ends at the
590 s guard of exercise() (:97, its constant unmoved), the route sends that part once more by exercise() under a limit of 900 s, in the
foreground, and banks the result by write_bank() with the first send recorded beside it (first_send, second_send); the pair is one event
and no defect. A second send that ends at 900 s is printed to be lettered and put to the author, and no third is sent. One copy of the run
at a time: its mark, data/<act>_prevdry_<part>.running, is made before the send and removed after it, and a run that finds it sends
nothing (where the harness moves the call to the background at its 600 s, no second copy is sent).

v1.40.2, (R385)(1)(g), b775 (b774 misses (18)): THE RULING'S MOVES. v1.40.0 had the seal (tools/standing/close.py prev_missing) and the
close order (tools/act_close.py) read the author's moves through tools/standing/legacy.py; this dry did not, and at b774 the lock gate read
it NOT CLEAR, six parts unbanked, though the pass in the previous act's mode was moved to the deposit act. Where the ruling's moves name
`prev` for an act that deposits nothing, `run` sends nothing and banks nothing, and the gate prints every part SET ASIDE and reads CLEAR BY
THE MOVE (moved_prev, gate's `dd`); an act that deposits, or whose bank moves nothing, reads as before. tools/standing/prelock.py reads
this gate, so the lock gate reads the move with it.

  python -X utf8 -u tools/standing/prevdry.py run <part>      one part, banked (a part held at the act's kind: nothing sent, nothing banked)
  python -X utf8 -u tools/standing/prevdry.py print           every part's bank read, nothing written
  exercise(act, part, module_text=None)                      the child's verdict, dict(ok, part, err, line, secs)
  gate(act, parts=None, kind=None)                           (clear, lines), the lock gate's reading; kind: cadence.kind_of's dict, planted
"""
import hashlib
import json
import os
import subprocess
import sys
import time

S = os.path.dirname(os.path.abspath(__file__))
T = os.path.dirname(S)
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
NL = '\n'
TAIL = "if __name__ == '__main__':\n    sys.exit(main())"
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')


def _cur():
    with open(os.path.join(D, 'act_current.json'), encoding='utf-8') as f:
        return json.load(f)


def _hmk():
    """v1.38.32, (R380)(8) [K32], b770: THE PREV-MODE PRINT MASKED. tools/standing/hostmask.py beside this file, loaded by its path (no entry
    made on sys.path); the bank this tool writes and the lines it prints pass its mask."""
    import importlib.util
    sp = importlib.util.spec_from_file_location('_prevdry_hostmask', os.path.join(S, 'hostmask.py'))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def module_blob(act, text=None):
    """the act module's git blob id, of the text given or of tools/acts/<act>.py on disk (LF, as git stores it)."""
    if text is None:
        p = os.path.join(T, 'acts', '%s.py' % act)
        if not os.path.exists(p):
            return None
        text = open(p, 'rb').read().decode('utf-8')
    b = text.replace('\r\n', '\n').encode('utf-8')
    return hashlib.sha1(b'blob %d\0' % len(b) + b).hexdigest()


def child(act, part, module_path=None):
    """in the child process: render the checks tool (from module_path's text where given), bind it with `--prev --part <part>`, call sources()."""
    import traceback
    sys.path.insert(0, S)
    sys.path.insert(1, T)
    os.chdir(RELAY)
    import fold as F
    F.install()
    import act_close as AC
    top = 'b%d' % max(int(n[1:].split('_')[0]) for n in os.listdir(D) if n.startswith('b') and n.endswith('_steps.json') and n[1:].split('_')[0].isdigit())
    if act != top:   # ### a past act replayed (a control): the suite's figures read as that act's, as they read when it was open; printed in the verdict
        f0 = AC.act_figures
        AC.act_figures = lambda dd=None, roots_text=None, act=None, _a=act: f0(dd, roots_text, act or _a)
    if module_path:
        secs, ovs = F._parse(act, open(module_path, encoding='utf-8').read())
        text = F.render(act, 'checks', secs, ovs)
    else:
        text = F.render(act, 'checks')
    if text.count(TAIL) != 1:
        print(json.dumps(dict(ok=False, part=part, err='the rendered checks tool carries its main() call %d times, not once' % text.count(TAIL), line=None)))
        return 1
    text = text.replace(TAIL, 'pass')
    fn = os.path.join(T, '%s_checks.py' % act)
    sys.argv = [fn, '--prev', '--part', part, '--quiet']
    g = {'__name__': '__main__', '__file__': fn, '__builtins__': __builtins__, '__fold__': (act, 'checks')}
    lines = text.split(NL)
    t0 = time.time()
    try:
        try:
            exec(compile(text, fn, 'exec'), g)
        except SystemExit as e:   # ### a refusal at the suite's import is a stop before sources(), read as one
            raise RuntimeError('the suite refused at its import: %s' % str(e)[:250])
        if part not in g['NEED']:
            raise KeyError('the part %r is not one of the suite`s parts %s' % (part, sorted(g['NEED'])))
        got = g['sources'](g['NEED'][part])
        out = dict(ok=True, part=part, err=None, line=None, n=len(got))
    except Exception as e:  # noqa: BLE001
        last = None
        for fr, ln in traceback.walk_tb(sys.exc_info()[2]):
            if fr.f_code.co_filename == fn:
                last = ln
        out = dict(ok=False, part=part, err='%s: %s' % (type(e).__name__, str(e)[:300]), line=last, at=(lines[last - 1].strip()[:300] if last else None))
    out['secs'] = round(time.time() - t0, 1)
    out['replayed_as'] = act if act != top else None
    print('PREVDRY ' + json.dumps(out))
    return 0


def exercise(act, part, module_text=None, timeout=590):
    """the part's prev-mode sources() run in a child process; module_text replaces the act module read from disk (a scratch file in the
    system temp, removed after). dict(ok, part, err, line, at, secs, blob)."""
    import tempfile
    mp = None
    if module_text is not None:
        fd, mp = tempfile.mkstemp(suffix='.py', prefix='prevdry_%s_' % act)
        with os.fdopen(fd, 'wb') as f:
            f.write(module_text.encode('utf-8'))
    try:
        r = subprocess.run([sys.executable, '-X', 'utf8', '-u', os.path.abspath(__file__), 'child', act, part] + ([mp] if mp else []),
                           capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=timeout, cwd=RELAY)
        got = [l for l in r.stdout.split(NL) if l.startswith('PREVDRY ')]
        out = json.loads(got[-1][8:]) if got else dict(ok=False, part=part, err='no verdict (exit %d): %s' % (r.returncode, (r.stderr or r.stdout).strip()[-300:]), line=None)
    except subprocess.TimeoutExpired:
        out = dict(ok=False, part=part, err='TIMEOUT after %d s -- THE %d s GUARD HIT: LETTER IT AS A DEFECT WHEN IT HAPPENS ((R358)(3)(x))' % (timeout, timeout), line=None)
    finally:
        if mp:
            os.remove(mp)
    out['blob'] = module_blob(act, module_text)
    return out


def bank_path(act, part):
    return os.path.join(D, '%s_prevdry_%s.json' % (act, part))


# ### v1.38.28, (R378)(8) [K28]: THE SECOND SEND
GUARD = 590          # ### exercise()'s own limit, its constant unmoved (:97)
SECOND_LIMIT = 900
K28_RULE, K28_VERSION = '(R378)(8) [K28]', 'v1.38.28'


def _now():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def guard_hit(out, limit):
    """True where the send ended at its limit: exercise()'s TIMEOUT verdict for that limit."""
    return (not out.get('ok')) and str(out.get('err') or '').startswith('TIMEOUT after %d s' % limit)


def run_mark(act, part):
    """the mark of a run of the part standing (data/<act>_prevdry_<part>.running), made before its send and removed after it."""
    return os.path.join(D, '%s_prevdry_%s.running' % (act, part))


def write_bank(act, part, out):
    out = dict(out, act=act, at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))
    s = json.dumps(_hmk().mask_obj(out), indent=1, ensure_ascii=False) + NL   # ### composed whole before the file opens (b328's zero-byte husk); v1.38.32 [K32]: masked
    p = bank_path(act, part)
    with open(p + '.tmp', 'wb') as f:
        f.write(s.encode('utf-8'))
    os.replace(p + '.tmp', p)
    return p


def _cadence():
    if T not in sys.path:
        sys.path.insert(0, T)
    from standing import cadence as CD
    return CD


def held_parts(act, kind=None):
    """(the parts held at the act's kind, the kind's dict): v1.38.27, (R378)(8) [K27], the four chain parts at LEAN AND NO PAPER, else none;
    v1.38.29, (R379)(8) [K29], at NO PAPER AND NO LEAN likewise (the cadence's HOLD_KINDS)."""
    CD = _cadence()
    kd = kind or CD.kind_of(act, RELAY)
    return (tuple(CD.CHAIN_QUARTERS) if kd['kind'] in CD.HOLD_KINDS else ()), kd


def moved_prev(act, dd=None):
    """v1.40.2, (R385)(1)(g), b775 (b774 misses (18)): THE RULING'S MOVES READ AS v1.40.0 GAVE THEM TO THE SEAL AND THE CLOSE ORDER. Where
    data/<act>_amendments.json (in `dd`, the relay's data folder by default) moves `prev` for an act that deposits nothing
    (tools/standing/legacy.py moves()), the pass in the previous act's mode is moved to the deposit act and this dry is set aside with it, as
    tools/standing/close.py prev_missing sets aside the seal's runs. Returns the moves' row number, or None where `prev` is not moved."""
    if S not in sys.path:
        sys.path.insert(0, S)
    import legacy as LG
    mv = LG.moves(act, dd or D)
    return mv['row'] if 'prev' in mv['moves'] else None


def gate(act, parts=None, kind=None, dd=None):
    """(clear, lines): every part of the act banked, its sources() OK in prev mode, at the act module's present blob; v1.38.27 [K27]: a part
    held at the act's kind printed HELD and asked no bank. v1.40.2, (R385)(1)(g): where the ruling's moves name `prev` for an act that
    deposits nothing (moved_prev above; `dd` a planted data folder for the control, tools/standing/v1402.py), every part is printed SET ASIDE
    and the dry reads CLEAR BY THE MOVE, no bank asked."""
    parts = tuple(parts or _cur().get('parts') or ())
    row = moved_prev(act, dd)
    if row is not None:
        L = ['  THE PRE-LOCK DRY IN PREV MODE ((R354)(2)(i)): the pass in the previous act`s mode MOVED TO THE DEPOSIT ACT by data/%s_amendments.json '
             'row %d, the act depositing nothing (v1.40.2, (R385)(1)(g), read through tools/standing/legacy.py as the seal and the close order read it)' % (act, row)]
        L += ['    %-14s SET ASIDE, NOT RUN: MOVED WITH THE PASS IN THE PREVIOUS ACT`S MODE' % q for q in parts]
        L.append('  ### THE PREV-MODE DRY : CLEAR BY THE MOVE (parts %d set aside ; not clear NONE)' % len(parts))
        return bool(parts), L
    hp, kd = held_parts(act, kind)
    blob = module_blob(act)
    L = ['  THE PRE-LOCK DRY IN PREV MODE ((R354)(2)(i)): every part`s sources() on the previous act`s banks, the act module at %s' % (blob or 'ABSENT')[:8]]
    bad = []
    for q in parts:
        if q in hp:
            L.append('    %-14s HELD, NOT RUN AT THIS ACT`S KIND (%s, %s): %s' % (q, kd.get('rule'), kd.get('kind'), kd.get('why')))
            continue
        p = bank_path(act, q)
        if not os.path.exists(p):
            bad.append(q)
            L.append('    %-14s ### NOT RUN (data/%s_prevdry_%s.json absent)' % (q, act, q))
            continue
        with open(p, encoding='utf-8') as f:
            j = json.load(f)
        if not j.get('ok'):
            bad.append(q)
            L.append('    %-14s ### FAILS: %s at the rendered line %s: %s' % (q, j.get('err'), j.get('line'), j.get('at')))
        elif j.get('blob') != blob:
            bad.append(q)
            L.append('    %-14s ### RUN ON ANOTHER MODULE (%s, now %s): run again' % (q, (j.get('blob') or '')[:8], (blob or '')[:8]))
        else:
            L.append('    %-14s SOURCES OK in %s s (%s)' % (q, j.get('secs'), j.get('at')))
    clear = bool(parts) and not bad
    hq = [q for q in parts if q in hp]
    L.append('  ### THE PREV-MODE DRY : %s (parts %d ; not clear %s%s)' % ('CLEAR' if clear else 'NOT CLEAR', len(parts), bad or 'NONE',
                                                                         ' ; held at the act`s kind %s' % hq if hq else ''))
    return clear, L


def main(argv):
    if argv[:1] == ['child'] and len(argv) >= 3:
        return child(argv[1], argv[2], argv[3] if len(argv) > 3 else None)
    act = _cur()['act']
    if argv[:1] == ['run'] and len(argv) == 2:
        sys.path.insert(0, T)
        hp, kd = held_parts(act)
        if argv[1] in hp:   # ### v1.38.27, (R378)(8) [K27]: nothing sent, nothing banked
            print('  %s %s: HELD, NOT RUN AT THIS ACT`S KIND (%s, %s) -- nothing sent, nothing banked: %s' % (act, argv[1], kd.get('rule'), kd.get('kind'), kd.get('why')))
            return 0
        row = moved_prev(act)
        if row is not None:   # ### v1.40.2, (R385)(1)(g): the pass in the previous act's mode moved to the deposit act -- nothing sent, nothing banked
            print('  %s %s: SET ASIDE, NOT RUN -- the pass in the previous act`s mode MOVED TO THE DEPOSIT ACT by data/%s_amendments.json row %d, '
                  'the act depositing nothing (v1.40.2, (R385)(1)(g)); nothing sent, nothing banked' % (act, argv[1], act, row))
            return 0
        import b703_checks as C3
        fm = C3.free_mb()
        print('  free %s MB, the hold 2560 %s' % (fm, 'MET' if isinstance(fm, int) and fm >= 2560 else '### NOT MET'))
        if not isinstance(fm, int) or fm < 2560:
            return 3
        # ### v1.38.28, (R378)(8) [K28]: one copy of the run at a time, its mark made before the send and removed after it
        mk = run_mark(act, argv[1])
        try:
            with open(mk, 'x', encoding='utf-8', newline='\n') as f:
                f.write(json.dumps(dict(act=act, part=argv[1], pid=os.getpid(), started=_now()), indent=1) + NL)
        except FileExistsError:
            try:
                with open(mk, encoding='utf-8') as f:
                    was = json.load(f)
            except (OSError, ValueError):
                was = {}
            print('### REFUSED: A SEND OF %s STANDS (data/%s, started %s, pid %s) -- NOTHING SENT, NO SECOND COPY (%s): where the harness moved the '
                  'call to the background, wait for its notice; where no process holds it, remove the mark by its absolute path' % (
                      argv[1], os.path.basename(mk), was.get('started'), was.get('pid'), K28_RULE))
            return 5
        try:
            t_first = _now()
            out = exercise(act, argv[1])
            if guard_hit(out, GUARD):   # ### [K28]: the part sent once more by exercise() under 900 s, its result banked by write_bank()
                first = dict(err=out.get('err'), limit=GUARD, started=t_first, ended=_now())
                print('  ### %s %s: THE FIRST SEND ENDED AT THE %d s GUARD (%s) -- THE SECOND SEND, BY exercise() UNDER %d s, IN THE FOREGROUND; '
                      'THE PAIR ONE EVENT, NO DEFECT (%s, tools/standing/prevdry.py %s)' % (act, argv[1], GUARD, first['ended'], SECOND_LIMIT, K28_RULE, K28_VERSION))
                out = exercise(act, argv[1], timeout=SECOND_LIMIT)
                out = dict(out, first_send=first, second_send=dict(limit=SECOND_LIMIT, started=first['ended'], ended=_now(), rule=K28_RULE,
                                                                   version=K28_VERSION))
            p = write_bank(act, argv[1], out)
        finally:
            if os.path.exists(mk):
                os.remove(mk)
        print(_hmk().mask('  %s %s: %s%s (%s s) -> %s' % (act, argv[1], 'SOURCES OK' if out['ok'] else '### FAILS', '' if out['ok'] else ' %s at line %s: %s' % (out.get('err'), out.get('line'), out.get('at')),
                                                         out.get('secs'), os.path.relpath(p, RELAY))))   # ### v1.38.32 [K32]: masked
        if out.get('second_send') and guard_hit(out, SECOND_LIMIT):
            print('  ### %s %s: THE SECOND SEND ENDED AT ITS %d s LIMIT -- LETTER IT AND PUT IT TO THE AUTHOR (%s); NO THIRD SEND' % (
                act, argv[1], SECOND_LIMIT, K28_RULE))
        return 0 if out['ok'] else 1
    if argv[:1] == ['print']:
        clear, L = gate(act)
        print(NL.join(_hmk().mask_lines(L)))   # ### v1.38.32, (R380)(8) [K32]: the prev-mode print masked
        return 0 if clear else 1
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
