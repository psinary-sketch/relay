# -*- coding: utf-8 -*-
"""b838 (R448)(6): THE READ OF THE AXIOMS, run only when the closure is built. The axioms of the project's main theorem by the name
OPEN_TRAILS :13065 gives (Zeta23.thmB₀_mult, Zeta23/FinalMult.lean :350 at the clone's commit) printed whole from this build, by
`#print axioms` in a file in the seat's scratch run with `lake env lean` in the clone (no file of the clone written or edited), every
call at LEAN_NUM_THREADS=1 ([W18]), the floor of 2,560 MB read each 2 s under the call and the call stopped by its own process id where
it is reached ((4)(c)); then set name by name beside the recorded run b628 cited, AUDIT.md :80 at 3635e748, read from the clone's own
history. The bank, data/b838_zeta23_axioms.txt, says the print is of the build this act and b837 made from source, with the clone's
commit, the toolchain and the count of modules built at each act (from the banks named). No folder printed or banked.

  python -X utf8 -I -u tools/b838_axioms.py dry     prints what it would bank (and runs the read)
  python -X utf8 -I -u tools/b838_axioms.py write   banks it, mode x (refused where the bank stands)
"""
import ctypes, io, json, os, re, subprocess, sys, time
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
HERE = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(HERE)
SP = os.path.join(__import__('tempfile').gettempdir(), 'claude', '0fa2f3b7e932577a', 'dc0da2e3-7505-4125-9869-d1d10349e350', 'scratchpad').replace(chr(92), '/')
BANK = os.path.join(RELAY, 'data', 'b838_zeta23_axioms.txt')
NAME = 'Zeta23.thmB₀_mult'
MODULE = 'Zeta23.FinalMult'
COMMIT = '3635e748'
FLOOR = 2560
k32 = ctypes.windll.kernel32


class MS(ctypes.Structure):
    _fields_ = [('dwLength', ctypes.c_ulong), ('dwMemoryLoad', ctypes.c_ulong)] + [(n, ctypes.c_ulonglong) for n in
                ('tp', 'ap', 'tpf', 'apf', 'tv', 'av', 'aev')]


def free_mb():
    m = MS(); m.dwLength = ctypes.sizeof(MS); k32.GlobalMemoryStatusEx(ctypes.byref(m))
    return m.ap >> 20


C = io.open(os.path.join(SP, 'zclone838.txt'), encoding='utf-8').read().strip()


def mask(s):
    for f in (C, C.replace('\\', '/'), SP, SP.replace('/', '\\')):
        s = s.replace(f, '<folder>')
    return s


def git(*a):
    r = subprocess.run(['git', '-C', C] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace')
    return r.stdout


def names(s):
    return [x.strip() for x in s.split(',') if x.strip()]


def main(mode):
    head = git('rev-parse', 'HEAD').strip()
    assert head.startswith(COMMIT), 'THE CLONE IS AT ANOTHER COMMIT: %s' % head[:8]
    tool = io.open(os.path.join(C, 'lean-toolchain'), encoding='utf-8').read().strip()
    olean = os.path.join(C, '.lake', 'build', 'lib', 'lean', *MODULE.split('.')) + '.olean'
    assert os.path.exists(olean), 'THE CLOSURE IS NOT BUILT: %s has no .olean' % MODULE
    audit = git('show', COMMIT + ':AUDIT.md').split('\n')[79]
    m = re.search(r"'%s' depends on axioms: \[(.*)\]" % re.escape(NAME), audit)
    assert m, 'AUDIT.md :80 does not name %s' % NAME
    rec = names(m.group(1))
    # the build's counts, from the driver's records and the banks named
    R = [json.loads(l) for l in io.open(os.path.join(SP, 'zbuild838.jsonl'), encoding='utf-8') if l.strip()]
    built838 = sorted(set(d['module'] for d in R if d.get('status') == 'BUILT'))
    low = sorted(set(d['module'] for d in R if d.get('status') == 'BUILT' and d.get('floor') == 1024))
    # the read
    q = os.path.join(SP, 'axq838.lean')
    with io.open(q, 'w', encoding='utf-8', newline='\n') as f:
        f.write('import %s\n#print axioms %s\n' % (MODULE, NAME))
    env = dict(os.environ); env['LEAN_NUM_THREADS'] = '1'
    out = os.path.join(SP, 'axout838.txt')
    t0 = time.time(); start = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()); f0 = free_mb(); least = f0; stopped = False
    with io.open(out, 'w', encoding='utf-8') as o:
        p = subprocess.Popen(['lake', 'env', 'lean', q], cwd=C, stdout=o, stderr=subprocess.STDOUT, env=env, creationflags=0x08000000)
        while p.poll() is None:
            fr = free_mb(); least = min(least, fr)
            if fr <= FLOOR:
                subprocess.run(['taskkill', '/PID', str(p.pid), '/T', '/F'], capture_output=True)
                stopped = True
                break
            if time.time() - t0 > 900:
                subprocess.run(['taskkill', '/PID', str(p.pid), '/T', '/F'], capture_output=True)
                stopped = True
                break
            time.sleep(2)
        p.wait()
    secs = int(time.time() - t0)
    text = mask(io.open(out, encoding='utf-8', errors='replace').read())
    m2 = re.search(r"'%s' depends on axioms: \[(.*?)\]" % re.escape(NAME), text, re.S)
    got = names(m2.group(1).replace('\n', ' ')) if m2 else None
    rows = []
    if got is not None:
        for n in sorted(set(rec) | set(got)):
            rows.append('  %-20s this build %-6s the recorded run %-6s %s' % (n, 'YES' if n in got else 'NO', 'YES' if n in rec else 'NO',
                        'SAME' if (n in got) == (n in rec) else '### DIFFERS'))
    verdict = ('NOT READ (the call stopped)' if stopped else 'NOT READ (no line naming the theorem)') if got is None else (
        'EQUAL' if sorted(got) == sorted(rec) else 'OTHER')
    L = ['b838 -- (R448)(6): THE READ OF THE AXIOMS OF THE MAIN THEOREM OF THE OUTSIDE PROJECT zeta23, IN THE BUILD THIS ACT AND b837 MADE',
         'FROM SOURCE, BESIDE THE RECORDED RUN b628 CITED. Written by tools/b838_axioms.py; no folder named.',
         '',
         'THE THEOREM: %s (Zeta23/FinalMult.lean :350 at the clone`s commit; the name OPEN_TRAILS :13065 gives), module %s.' % (NAME, MODULE),
         'THE CLONE`S COMMIT: %s (the commit OPEN_TRAILS :13065 names, 3635e748); no tracked file of the clone written or edited.' % head,
         'THE TOOLCHAIN: %s (the clone`s lean-toolchain).' % tool,
         'THE MODULES BUILT AT EACH ACT, of the 135 in the closure of %s: 4 before b837 (135 in the closure less the 131 b837`s bank' % MODULE,
         '  counts as to build since b628); 19 at b837 (relay data/b837_zeta23_build.txt); %d at b838 (relay data/b838_zeta23_build.txt,' % len(built838),
         '  %d of them at the lowered floor of 1,024 MB by (5) and [W18]); in all %d of 135.' % (len(low), 4 + 19 + len(built838)),
         'THE READ: `#print axioms %s` after `import %s`, a file in the seat`s scratch, run by `lake env lean` in the clone,' % (NAME, MODULE),
         '  LEAN_NUM_THREADS=1, begun %s, %d s, free at start %d MB, least free %d MB, the floor of 2,560 MB %s.' % (
             start, secs, f0, least, 'REACHED, THE CALL STOPPED BY ITS PROCESS ID' if stopped else 'not reached'),
         '',
         'THIS BUILD PRINTS, WHOLE:',
         ] + ['  ' + x for x in text.strip().split('\n')] + [
         '',
         'THE RECORDED RUN, AUDIT.md :80 AT 3635e748, WHOLE:',
         '  ' + audit.strip(),
         '',
         'NAME BY NAME:',
         ] + (rows or ['  NONE: the build printed no line naming the theorem']) + [
         '',
         '### THE AXIOMS OF %s IN THIS BUILD AND IN THE RECORDED RUN: %s' % (NAME, verdict),
         ]
    t = '\n'.join(L) + '\n'
    for bad in ('Users', 'AppData', 'ECHOCH', 'zeta23-b628'):
        assert bad not in t, 'a folder in the text'
    print(t)
    if mode == 'write':
        with io.open(BANK, 'x', encoding='utf-8', newline='\n') as f:
            f.write(t)
        print('WRITTEN data/b838_zeta23_axioms.txt')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'dry')
