# -*- coding: utf-8 -*-
"""standing/v1390.py -- THE CONTROLS OF tools/standing/ v1.39.0, (R382)(4) [S1], THE ACT'S NUMBER AS AN ARGUMENT (b772). Written by the
Write tool; committed before it runs ((R382) N2, N3).

[S1]'s control, in the ruling's words: "each rebuilt tool run at --act b771 against b771's banks gives b771's banked output, compared by
digest". Each of the four standing tools (tools/standing/fold/<tool>.tpl, served by fold.py) runs at --act b771 in a snapshot of the relay
(tools/standing/snapshot.py: a clone sharing the relay's objects, outside every repository) at the commit b771 committed the tool's bank
in, its HEAD set back to that commit's parent where the tool read the staged set, the bank itself removed before the run, the clock fixed to
the bank's own stamp (and the run's seconds to its own count); the bank the rebuilt tool writes (or prints, for the scan before a commit)
is compared by sha256 with the bank's blob at that commit. The rebuilt fold.py, legacy.py, the four templates and this file are laid over
the snapshot's tree; nothing else of it moves. The relay's HEAD, refs, index and status are read before and after every case (N4).

  O1 THE PROBE-PATH TOOL  data/b771_pathrefusal.txt at 624caacc, the snapshot at its parent e6961fbe (the index of 42532 paths it read)
  O2 THE CARRY            data/b771_carry_lockgate.txt at aac58df2 (`carry lockgate`, 09:31:30Z), HEAD at its parent, the carried tool
                          and the bank removed
  O3 THE LOCK GATE        data/b771_lockgate.json and data/b771_lockgate_notes.txt at b9834543 (16:15:08Z), HEAD at its parent, both removed
  O4 THE ADDRESS SCAN     the last run of data/b771_address_scan_commits.txt at 1359e18d, the scan before relay d7a433b5 (23:46:39Z), HEAD
                          at d7a433b5's parent, the papers' repository and the kernel read live (unmoved since: the papers at 7124aef2),
                          the act's untracked banks copied in as the relay holds them, the overlay staged in the snapshot's own index
  T  THE TEMPLATES        each template rendered at b771: its code (comments and docstrings blanked) equal to b771's copy's, but the
                          lines a template sets by code (the carry's two further pairs, the lock gate's component), each listed
  D  THE DIVISION         tools/standing/fold/arms.py equal to `actfile.py arms b770 b771`; each of the seven folded tools rendered at
                          b771 and at b770 from the divided module (its act file and the arms) equal by sha256 to its render from the
                          whole module; the block of data/b772_ferry.txt read (ten keys), b771's ferry holding none; b772's act file from
                          its block rendering the seven
  P  THE PLANTS           a digest compared after one byte appended reads NOT EQUAL; an arm altered by one line moves its tool's render
                          at b771; a template's code line altered reads in T

  python -X utf8 -u tools/standing/v1390.py run <O1|O2|O3|O4|T|D|P>   one control; its row written to data/b772_s1_controls.json
  python -X utf8 -u tools/standing/v1390.py bank                       data/b772_s1_controls.txt from the rows, each AS WANTED or not
  python -X utf8 -u tools/standing/v1390.py case <tool> <act> <stamp> <seconds> [args]   inside a snapshot: one run, the clock fixed
"""
import calendar
import contextlib
import difflib
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
T = os.path.dirname(HERE)
ROOT = os.path.dirname(T)
D = os.path.join(ROOT, 'data')
NL = '\n'
ACT = 'b772'
ROWS = os.path.join(D, '%s_s1_controls.json' % ACT)
BANK = os.path.join(D, '%s_s1_controls.txt' % ACT)
FOUR = ('address_scan', 'carry', 'lockgate', 'prepaths')
OVERLAY = ['tools/standing/fold.py', 'tools/standing/legacy.py', 'tools/standing/v1390.py'] + ['tools/standing/fold/%s.tpl' % t for t in FOUR]
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode('utf-8')).hexdigest()


def git_blob(rev, path):
    r = subprocess.run(['git', '-C', ROOT, 'show', '%s:%s' % (rev, path)], capture_output=True)
    if r.returncode != 0:
        raise SystemExit('### NO BLOB %s:%s -- NOTHING COMPARED' % (rev, path))
    return r.stdout


# ================================================================ inside a snapshot: one run of a rebuilt tool, the clock fixed
class FakeTime(object):
    """the module's `time` with its clock fixed: gmtime() and strftime() at the stamp; time() at the stamp, then the stamp and the run's
    seconds (a run reading time() twice counts its own seconds as banked)."""

    def __init__(self, stamp, seconds):
        self.t0 = calendar.timegm(time.strptime(stamp, '%Y-%m-%dT%H:%M:%SZ'))
        self.seconds, self.calls = seconds, 0

    def time(self):
        v = self.t0 + (self.seconds if self.calls else 0)
        self.calls += 1
        return float(v)

    def gmtime(self, s=None):
        return time.gmtime(self.t0 if s is None else s)

    def strftime(self, fmt, st=None):
        return time.strftime(fmt, st if st is not None else time.gmtime(self.t0))

    def __getattr__(self, n):
        return getattr(time, n)


def case(argv):
    tool, act, stamp, seconds, args = argv[0], argv[1], argv[2], int(argv[3]), argv[4:]
    os.chdir(ROOT)
    sys.path.insert(0, HERE)
    sys.path.insert(0, T)
    import fold as F
    F.install()
    if tool == 'lockgate':
        import run_clock
        run_clock.stamp = lambda: stamp
    buf = io.StringIO()
    code = 0
    with contextlib.redirect_stdout(buf):
        try:
            mod = F.load(act, tool)
            if hasattr(mod, 'time'):
                mod.time = FakeTime(stamp, seconds)
            if tool == 'prepaths':
                sys.argv = [mod.__file__] + args
                mod.main()
            elif tool == 'carry':
                mod.carry(*args)
            elif tool == 'lockgate':
                code = mod.main(args)
            elif tool == 'address_scan':
                mod.scan(*args)
        except SystemExit as e:
            code = e.code if isinstance(e.code, int) else 1
            print(str(e.code))
    with open(os.path.join(ROOT, 'v1390_case_out.txt'), 'wb') as fh:
        fh.write(buf.getvalue().encode('utf-8'))
    print('CASE %s %s EXIT %s ; STDOUT %d BYTES' % (tool, act, code, len(buf.getvalue())))
    return 0


# ================================================================ the driver: snapshots, the cases, the rows
def lay(root):
    for rel in OVERLAY:
        dst = os.path.join(root, *rel.split('/'))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(os.path.join(ROOT, *rel.split('/')), dst)


def rm(root, rels):
    for rel in rels:
        p = os.path.join(root, *rel.split('/'))
        if os.path.exists(p):
            os.remove(p)


def run_in(root, tool, stamp, seconds, args):
    r = subprocess.run([sys.executable, '-X', 'utf8', '-u', os.path.join(root, 'tools', 'standing', 'v1390.py'), 'case', tool, 'b771', stamp,
                        str(seconds)] + args, capture_output=True, encoding='utf-8', errors='replace', cwd=root, timeout=540)
    tail = [l for l in (r.stdout or '').split(NL) if l.startswith('CASE ')]
    err = [l for l in (r.stderr or '').replace('\r', '').split(NL) if l.strip()]
    out = open(os.path.join(root, 'v1390_case_out.txt'), 'rb').read() if os.path.exists(os.path.join(root, 'v1390_case_out.txt')) else b''
    return (tail[-1] if tail else 'CASE NO FOOT, exit %d' % r.returncode), err[-3:], out


def snapshot_case(name, rev, parent_head, remove, tool, stamp, seconds, args, targets, untracked=False, scan_block=None):
    """targets: [(path in the snapshot, (rev, bank path))] compared by sha256; scan_block: (rev, bank path) whose last block is compared
    with the run's stdout."""
    import snapshot as S
    before = S.relay_state()
    t0 = time.time()
    root = S.make(rev, parent_head)
    rows = []
    try:
        lay(root)
        rm(root, remove)
        if untracked:
            r = subprocess.run(['git', '-C', ROOT, 'ls-files', '--others', '--exclude-standard', '--', 'data/'], capture_output=True, encoding='utf-8', errors='replace')
            names = [x for x in r.stdout.split(NL) if x.strip() and x.split('/')[-1].startswith('b771_')]
            for rel in names:
                shutil.copy2(os.path.join(ROOT, *rel.split('/')), os.path.join(root, *rel.split('/')))
            S.stage(root, OVERLAY)
            rows.append(('the act`s untracked banks copied in', len(names)))
        foot, err, out = run_in(root, tool, stamp, seconds, args)
        rows.append(('the run', foot))
        if err:
            rows.append(('its stderr, last lines', ' | '.join(e[:120] for e in err)))
        cmp_ = []
        for spath, (brev, bpath) in targets:
            p = os.path.join(root, *spath.split('/'))
            got = open(p, 'rb').read() if os.path.exists(p) else None
            want = git_blob(brev, bpath)
            # ### v1.39.4: the run's bank compared as git stores it under the relay's core.autocrlf (CRLF to LF), the committed blob being
            # ### b771's banked output; the raw bytes' equality printed beside it
            gotn = got.replace(b'\r\n', b'\n') if got is not None else None
            cmp_.append((bpath, brev, sha(want)[:16], sha(gotn)[:16] if got is not None else 'NOT WRITTEN', gotn == want))
            if got is not None and got != gotn:
                rows.append(('%s written with CRLF line ends, compared as stored' % bpath, True))
        if scan_block:
            brev, bpath = scan_block
            bank = git_blob(brev, bpath).decode('utf-8').replace('\r', '')
            heads = [m.end() for m in re.finditer(r'(?m)^## THE SCAN BEFORE THE COMMIT, [^\n]*\n', bank)]
            want = bank[heads[-1]:].rstrip('\n').encode('utf-8')
            got = out.decode('utf-8').replace('\r', '').rstrip('\n').encode('utf-8')
            cmp_.append(('%s, its last run' % bpath, brev, sha(want)[:16], sha(got)[:16], got == want))
            if got != want:
                gl, wl = got.decode('utf-8').split(NL), want.decode('utf-8').split(NL)
                rows.append(('the first line differing', next(('%d: run %r ; bank %r' % (i + 1, a[:90], b[:90]) for i, (a, b) in enumerate(zip(gl, wl)) if a != b), 'lengths %d, %d' % (len(gl), len(wl)))))
        for bpath, brev, w, g, ok in cmp_:
            if not ok and g != 'NOT WRITTEN':
                p = [sp for sp, (r_, b_) in targets if b_ == bpath]
                if p:
                    gl = open(os.path.join(root, *p[0].split('/')), encoding='utf-8', errors='replace').read().split(NL)
                    wl = git_blob(brev, bpath).decode('utf-8', 'replace').split(NL)
                    rows.append(('the first line differing in %s' % bpath, next(('%d: run %r ; bank %r' % (i + 1, a[:90], b[:90]) for i, (a, b) in enumerate(zip(gl, wl)) if a != b), 'lengths %d, %d' % (len(gl), len(wl)))))
    finally:
        removed = S.close(root)
    after = S.relay_state()
    ok = all(c[4] for c in cmp_) and before == after and removed
    return {'name': name, 'rev': rev, 'parent_head': parent_head, 'tool': tool, 'stamp': stamp, 'compared': cmp_, 'rows': rows,
            'relay_unmoved': before == after, 'snapshot_removed': removed, 'seconds': int(time.time() - t0), 'as_wanted': ok}


def O1():
    return snapshot_case('O1 THE PROBE-PATH TOOL', 'e6961fbe', False, [], 'prepaths', '2026-11-28T08:47:31Z', 0, ['--bank'],
                         [('data/b771_pathrefusal.txt', ('624caacc', 'data/b771_pathrefusal.txt'))])


def O2():
    return snapshot_case('O2 THE CARRY', 'aac58df2', True, ['tools/b771_lockgate.py', 'data/b771_carry_lockgate.txt'], 'carry',
                         '2026-11-28T09:31:30Z', 0, ['lockgate'], [('data/b771_carry_lockgate.txt', ('aac58df2', 'data/b771_carry_lockgate.txt'))])


def O3():
    # ### v1.39.5 (O3 at 04:11:34Z and 04:15:37Z, the face 6fdd7535 against a8d2317b; scratch face772.py, 04:15:59Z): the lock commit
    # ### b9834543 wrote the face's lock lines, the step row and the scan bank beside the gate's two banks, so the gate's state at 16:15:08Z is
    # ### the tree of its parent 853c725d (the face there a8d2317b, the gate's banks absent); the two banks compared with b9834543's blobs
    return snapshot_case('O3 THE LOCK GATE', '853c725d', False, ['data/b771_lockgate.json', 'data/b771_lockgate_notes.txt'], 'lockgate',
                         '2026-11-28T16:15:08Z', 0, ['b771', 'data/b771_registration_2026-11-28.txt'],
                         [('data/b771_lockgate.json', ('b9834543', 'data/b771_lockgate.json')),
                          ('data/b771_lockgate_notes.txt', ('b9834543', 'data/b771_lockgate_notes.txt'))])


def O4():
    bank = git_blob('1359e18d', 'data/b771_address_scan_commits.txt').decode('utf-8').replace('\r', '')
    last = bank[[m.end() for m in re.finditer(r'(?m)^## THE SCAN BEFORE THE COMMIT, [^\n]*\n', bank)][-1]:]
    stamp = re.search(r'\((\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\)', last.split(NL)[0]).group(1)
    secs = int(re.search(r'; (\d+) s\.\*\*', last).group(1))
    return snapshot_case('O4 THE ADDRESS SCAN', 'd7a433b5', True, [], 'address_scan', stamp, secs, [], [], untracked=True,
                         scan_block=('1359e18d', 'data/b771_address_scan_commits.txt'))


SET_BY_CODE = {'carry': re.compile(r"_FOLD|_BEFORE|^SUBS = |^sys\.path\.insert\(0, os\.path\.join\(T, 'standing'\)\)$|^nm = dict\(\(chr\(0x27ea\) \+ k_ \+ chr\(0x27eb\), v_\)|^nm = \{'.ACT.': ACT, '.PREV.': PREV, '.RUL.': rul\[0\] if rul else '', '.PRUL.': "),
               'lockgate': re.compile(r"LOCK_COMPONENT|lock_component|^\s*(import json|with open\(os\.path\.join\(D, 'act_current\.json'\)|ac = json\.load|comps = ac|return \[c\['n'\])"),
               'prepaths': None, 'address_scan': None}


def code_lines(text):
    sys.path.insert(0, HERE)
    import carry as CR
    return [l.rstrip() for l in CR._blank_held(text).split(NL) if l.strip()]


def template_rows(tpl_override=None):
    sys.path.insert(0, HERE)
    import fold as F
    out = []
    for tool in FOUR:
        tpl = tpl_override.get(tool) if tpl_override else None
        text = F.render('b771', tool, {}, {}, tpl=tpl) if tpl is not None else F.render('b771', tool)
        copy = io.open(os.path.join(T, 'b771_%s.py' % tool), encoding='utf-8').read()
        a, b = code_lines(copy), code_lines(text)
        sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
        new_side = [b[j] for t_, i1, i2, j1, j2 in sm.get_opcodes() if t_ != 'equal' for j in range(j1, j2)]
        old_side = [a[i] for t_, i1, i2, j1, j2 in sm.get_opcodes() if t_ != 'equal' for i in range(i1, i2)]
        rx = SET_BY_CODE[tool]
        stray = [l for l in new_side if not (rx and rx.search(l.strip()))]
        stray_old = [l for l in old_side if not (rx and (rx.search(l.strip()) or l.strip().startswith('SUBS = ') or 'COMPONENT 4 UNDER' in l))]
        if tool == 'lockgate':
            stray = [l for l in stray if 'COMPONENT %d UNDER' not in l]
        out.append((tool, len(text.split(NL)), len(a), len(b), len(new_side), len(old_side), stray[:3], stray_old[:3], not stray and not stray_old))
    return out


def T_():
    rows = template_rows()
    return {'name': 'T THE TEMPLATES', 'templates': rows, 'as_wanted': all(r[-1] for r in rows)}


def render_all(act, secs, ovs):
    sys.path.insert(0, HERE)
    import fold as F
    out = {}
    for tool in F.TOOLS:
        try:
            out[tool] = sha(F.render(act, tool, secs, ovs))[:16]
        except Exception as e:  # noqa: BLE001
            out[tool] = 'REFUSED: %s' % str(e)[:100]
    return out


def D_():
    sys.path.insert(0, HERE)
    import fold as F
    import actfile as AF
    arms_now = io.open(F.ARMS_PATH, encoding='utf-8').read()
    arms_again = AF.arms_text(['b770', 'b771'])
    rows, ok = [('arms.py equal to `actfile.py arms b770 b771`', arms_now == arms_again, len(AF.blocks(arms_now)))], arms_now == arms_again
    for act in ('b771', 'b770'):
        whole = io.open(os.path.join(T, 'acts', '%s.py' % act), encoding='utf-8').read()
        own, kept, dropped = AF.divide(act, whole, arms_now)
        w = render_all(act, *F._parse_text(act, whole))
        d = render_all(act, *F._parse(act, own))
        eq = [t for t in F.TOOLS if w[t] == d[t] and not w[t].startswith('REFUSED')]
        refused = [t for t in F.TOOLS if w[t].startswith('REFUSED')]
        rows.append(('%s: blocks in the act file %d, given by the arms %d ; renders equal %d of %d%s' % (
            act, kept, dropped, len(eq), len(F.TOOLS), (' ; the whole module`s render refused for %s (%s)' % (refused, w[refused[0]])) if refused else ''), len(eq) == len(F.TOOLS) - len(refused) and (act != 'b771' or not refused), dropped))
        ok = ok and rows[-1][1]
    blk = AF.read_block(io.open(os.path.join(D, 'b772_ferry.txt'), encoding='utf-8').read())
    blk771 = AF.read_block(io.open(os.path.join(D, 'b771_ferry.txt'), encoding='utf-8').read())
    rows.append(('the block of data/b772_ferry.txt: %s ; data/b771_ferry.txt: %s' % (
        ('%d keys (%s)' % (len(blk), ', '.join(blk))) if blk else 'NONE', 'NONE' if blk771 is None else '%d keys' % len(blk771)), bool(blk) and len(blk) == 10 and blk771 is None, len(blk or {})))
    ok = ok and rows[-1][1]
    text, stubs = AF.new('b772', io.open(os.path.join(D, 'b772_ferry.txt'), encoding='utf-8').read())
    secs, ovs = F._parse('b772', text)
    r = render_all('b772', secs, ovs)
    good = [t for t in F.TOOLS if not r[t].startswith('REFUSED')]
    rows.append(('b772`s file from its block: %d lines, %d blocks, stubs %d, the section `block 1` %s ; the seven rendered %d of %d%s' % (
        text.count(NL), len(AF.blocks(text)), len(stubs), 'present' if ('block', 1) in secs else 'ABSENT', len(good), len(F.TOOLS),
        '' if len(good) == len(F.TOOLS) else ' (%s)' % '; '.join('%s %s' % (t, r[t]) for t in F.TOOLS if t not in good)), ('block', 1) in secs and len(good) == len(F.TOOLS), len(good)))
    ok = ok and rows[-1][1]
    return {'name': 'D THE DIVISION', 'rows': rows, 'as_wanted': ok}


def P_():
    sys.path.insert(0, HERE)
    import fold as F
    import actfile as AF
    rows = []
    b = git_blob('624caacc', 'data/b771_pathrefusal.txt')
    rows.append(('a digest compared after one byte appended', sha(b) == sha(b + b'x'), False))
    arms_now = io.open(F.ARMS_PATH, encoding='utf-8').read()
    bl = AF.blocks(arms_now)
    k, s, e = bl[0]
    planted = arms_now[:e - len(F.END)] + '# ### a planted line (v1390 P)\n' + arms_now[e - len(F.END):]
    whole = io.open(os.path.join(T, 'acts', 'b771.py'), encoding='utf-8').read()
    own, _k, _d = AF.divide('b771', whole, arms_now)
    secs, ovs = F._parse_text('b771', own)
    F.merge_arms('b771', secs, ovs, planted)
    tool = k[1]
    moved = sha(F.render('b771', tool, secs, ovs)) != sha(F.render('b771', tool, *F._parse_text('b771', whole)))
    rows.append(('an arm altered by one line (%s %s) moves %s`s render at b771' % (k[0], k[2], tool), moved, True))
    tpl = io.open(os.path.join(HERE, 'fold', 'prepaths.tpl'), encoding='utf-8').read().replace("ACT = '\u27eaACT\u27eb'", "ACT = '\u27eaACT\u27eb'   ; PLANTED = 1", 1)
    tr = [r for r in template_rows({'prepaths': tpl}) if r[0] == 'prepaths'][0]
    rows.append(('a template`s code line altered (prepaths) reads in T', tr[-1], False))
    return {'name': 'P THE PLANTS', 'rows': rows, 'as_wanted': all(got == want for _w, got, want in rows)}


def run(which):
    fn = {'O1': O1, 'O2': O2, 'O3': O3, 'O4': O4, 'T': T_, 'D': D_, 'P': P_}[which]
    row = fn()
    row['at'] = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    rows = json.load(open(ROWS, encoding='utf-8')) if os.path.exists(ROWS) else {}
    rows[which] = row
    with open(ROWS + '.tmp', 'wb') as fh:
        fh.write(json.dumps(rows, indent=1, ensure_ascii=False).encode('utf-8'))
    os.replace(ROWS + '.tmp', ROWS)
    print(json.dumps(row, indent=1, ensure_ascii=False)[:3000])
    print('### ### **%s : %s**' % (row['name'], 'AS WANTED' if row['as_wanted'] else 'NOT AS WANTED'))
    return 0 if row['as_wanted'] else 1


def bank():
    rows = json.load(open(ROWS, encoding='utf-8'))
    order = ['O1', 'O2', 'O3', 'O4', 'T', 'D', 'P']
    L = ['%s -- THE CONTROLS OF tools/standing/ v1.39.0, (R382)(4) [S1], THE ACT`S NUMBER AS AN ARGUMENT (tools/standing/v1390.py, %s)' % (
        ACT, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())), '',
         '### the ruling`s control: "each rebuilt tool run at --act b771 against b771`s banks gives b771`s banked output, compared by digest";',
         '### each row the control`s name, its run`s time and what it compared; the snapshot named by its role, never by its path.', '']
    for k in order:
        r = rows.get(k)
        if not r:
            L.append('## %s: NOT RUN' % k)
            L.append('')
            continue
        L.append('## %s (run %s): %s' % (r['name'], r['at'], 'AS WANTED' if r['as_wanted'] else 'NOT AS WANTED'))
        if k.startswith('O'):
            L.append('  the snapshot at %s%s ; the tool %s at --act b771, the clock at %s ; the relay unmoved %s ; the snapshot removed %s ; %d s' % (
                r['rev'], ', HEAD at its parent' if r['parent_head'] else '', r['tool'], r['stamp'], r['relay_unmoved'], r['snapshot_removed'], r['seconds']))
            for what, val in r['rows']:
                L.append('  %s: %s' % (what, val))
            for bpath, brev, w, g, ok in r['compared']:
                L.append('  %s at %s: banked %s ; rebuilt %s ; %s' % (bpath, brev, w, g, 'EQUAL' if ok else 'NOT EQUAL'))
        elif k == 'T':
            for tool, n, la, lb, nn, no, stray, stray_old, ok in r['templates']:
                L.append('  %-12s rendered at b771 %d lines ; code lines copy %d, template %d ; differing new %d, old %d ; outside the set-by-code lines %s' % (
                    tool, n, la, lb, nn, no, 'NONE' if ok else '%s / %s' % (stray, stray_old)))
        else:
            for what, got, want in r['rows']:
                L.append('  %s: %s' % (what, got))
        L.append('')
    n_ok = sum(1 for k in order if rows.get(k, {}).get('as_wanted'))
    L.append('### ### **[S1]`S CONTROLS : %d OF %d AS WANTED%s.**' % (n_ok, len(order), '' if n_ok == len(order) else ' -- THE SLICE NOT CARRIED UNTIL EACH READS AS WANTED'))
    with open(BANK + '.tmp', 'wb') as fh:
        fh.write((NL.join(L) + NL).encode('utf-8'))
    os.replace(BANK + '.tmp', BANK)
    print(NL.join(L))
    return 0


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['case']:
        sys.exit(case(a[1:]))
    if a[:1] == ['run'] and len(a) > 1:
        sys.exit(run(a[1]))
    if a[:1] == ['bank']:
        sys.exit(bank())
    print(__doc__)
    sys.exit(2)
