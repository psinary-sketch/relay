# -*- coding: utf-8 -*-
"""b839 (R449)(3)(g): THE READ OF THE AXIOMS OF THE OUTSIDE PROJECT'S MAIN THEOREM, AT STEP ZERO, ALONE, ONE ATTEMPT. b838's tool
(tools/b838_axioms.py) under this act's name, as it ran there: `#print axioms Zeta23.thmB₀_mult` after `import Zeta23.FinalMult`, in a
file in the seat's scratch run with `lake env lean` in the clone at the commit the order names (no file of the clone written or edited),
LEAN_NUM_THREADS=1. Set by (3)(g) and nothing else: the floor for this one call is 1,024 MB (read each 2 s under the call, the call stopped
by its own process id where it is reached); the call begins at the reading that shows at least 5,500 MB free, read once a minute; where 30
minutes pass with no such reading the tool calls nothing, banks nothing and exits 3, so that the seat puts its one question; on the answer
"begin now" it is run again with `now`, the call begun at the reading then taken (the one attempt is the one call); the stop after 900 s
is (3)(g)'s and reads NOT READ. Each reading of the wait and of the call is logged to the seat's scratch (axlog839.txt), no folder in it.
The bank, data/b839_zeta23_axioms.txt, in b838's form, with the outcome in one of (3)(g)'s three sentences. No folder printed or banked.

  python -X utf8 -I -u tools/b839_axioms.py write        waits for 5,500 MB free (30 minutes at most), runs the read once, banks it, mode x
  python -X utf8 -I -u tools/b839_axioms.py write now    begins at the reading taken now (after the author's answer), runs once, banks it
"""
import ctypes, io, json, os, re, subprocess, sys, time
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
HERE = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(HERE)
SP = os.path.join(__import__('tempfile').gettempdir(), 'claude', '0fa2f3b7e932577a', 'dc0da2e3-7505-4125-9869-d1d10349e350', 'scratchpad').replace(chr(92), '/')
BANK = os.path.join(RELAY, 'data', 'b839_zeta23_axioms.txt')
LOG = os.path.join(SP, 'axlog839.txt')
NAME = 'Zeta23.thmB₀_mult'
MODULE = 'Zeta23.FinalMult'
COMMIT = '3635e748'
FLOOR = 1024          # (3)(g): the tool's floor and the seat's hold for this one call, by [W19]
START = 5500          # (3)(g): the call begins at a reading of at least 5,500 MB free
WAIT_S = 30 * 60      # (3)(g): 30 minutes with no such reading, then the one question
STOP_S = 900          # (3)(g), b838's defect (h): the stop after 900 s reads NOT READ
k32 = ctypes.windll.kernel32


class MS(ctypes.Structure):
    _fields_ = [('dwLength', ctypes.c_ulong), ('dwMemoryLoad', ctypes.c_ulong)] + [(n, ctypes.c_ulonglong) for n in
                ('tp', 'ap', 'tpf', 'apf', 'tv', 'av', 'aev')]


def free_mb():
    m = MS(); m.dwLength = ctypes.sizeof(MS); k32.GlobalMemoryStatusEx(ctypes.byref(m))
    return m.ap >> 20


def now():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def log(s):
    with io.open(LOG, 'a', encoding='utf-8', newline='\n') as f:
        f.write('%s %s\n' % (now(), s))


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


def main(mode, begin_now):
    assert mode == 'write', 'the one mode is write: a run is the one attempt'
    assert not os.path.exists(BANK), 'THE BANK STANDS: the read is not made again at this act'
    head = git('rev-parse', 'HEAD').strip()
    assert head.startswith(COMMIT), 'THE CLONE IS AT ANOTHER COMMIT: %s' % head[:8]
    dirty = git('status', '--porcelain', '--untracked-files=no').strip()
    assert not dirty, 'A TRACKED FILE OF THE CLONE IS CHANGED'
    tool = io.open(os.path.join(C, 'lean-toolchain'), encoding='utf-8').read().strip()
    olean = os.path.join(C, '.lake', 'build', 'lib', 'lean', *MODULE.split('.')) + '.olean'
    assert os.path.exists(olean), 'THE CLOSURE IS NOT BUILT: %s has no .olean' % MODULE
    audit = git('show', COMMIT + ':AUDIT.md').split('\n')[79]
    m = re.search(r"'%s' depends on axioms: \[(.*)\]" % re.escape(NAME), audit)
    assert m, 'AUDIT.md :80 does not name %s' % NAME
    rec = names(m.group(1))
    R = [json.loads(l) for l in io.open(os.path.join(SP, 'zbuild838.jsonl'), encoding='utf-8') if l.strip()]
    built838 = sorted(set(d['module'] for d in R if d.get('status') == 'BUILT'))
    low = sorted(set(d['module'] for d in R if d.get('status') == 'BUILT' and d.get('floor') == 1024))
    assert (len(built838), len(low)) == (112, 46), (len(built838), len(low))
    # the wait for 5,500 MB free, read once a minute
    w0 = time.time(); wait_start = now(); readings = []
    log('THE WAIT BEGUN, mode %s' % ('now' if begin_now else 'wait'))
    while True:
        fr = free_mb(); readings.append(fr)
        log('READING %d MB free' % fr)
        if begin_now or fr >= START:
            break
        if time.time() - w0 >= WAIT_S:
            log('### 30 MINUTES WITH NO READING OF %d MB: NOTHING CALLED, NOTHING BANKED' % START)
            print('### THE WAIT: %d readings over %d s from %s, the highest %d MB, none at %d MB: NOTHING CALLED, NOTHING BANKED; the one question of (3)(g) is due' % (
                len(readings), int(time.time() - w0), wait_start, max(readings), START))
            sys.exit(3)
        time.sleep(60)
    waited = int(time.time() - w0)
    # the read, the one call
    q = os.path.join(SP, 'axq839.lean')
    with io.open(q, 'w', encoding='utf-8', newline='\n') as f:
        f.write('import %s\n#print axioms %s\n' % (MODULE, NAME))
    env = dict(os.environ); env['LEAN_NUM_THREADS'] = '1'
    out = os.path.join(SP, 'axout839.txt')
    t0 = time.time(); start = now(); f0 = free_mb(); least = f0; stopped = None
    log('THE CALL BEGUN at %d MB free' % f0)
    with io.open(out, 'w', encoding='utf-8') as o:
        p = subprocess.Popen(['lake', 'env', 'lean', q], cwd=C, stdout=o, stderr=subprocess.STDOUT, env=env, creationflags=0x08000000)
        k = 0
        while p.poll() is None:
            fr = free_mb(); least = min(least, fr)
            if fr <= FLOOR:
                subprocess.run(['taskkill', '/PID', str(p.pid), '/T', '/F'], capture_output=True)
                stopped = 'the floor of 1,024 MB reached'
                break
            if time.time() - t0 > STOP_S:
                subprocess.run(['taskkill', '/PID', str(p.pid), '/T', '/F'], capture_output=True)
                stopped = 'the stop after 900 s'
                break
            k += 1
            if k % 15 == 0:
                log('UNDER THE CALL %d s, %d MB free, least %d MB' % (int(time.time() - t0), fr, least))
            time.sleep(2)
        rc = p.wait()
    secs = int(time.time() - t0)
    log('THE CALL ENDED after %d s, exit %s, least %d MB, %s' % (secs, rc, least, stopped or 'not stopped'))
    text = mask(io.open(out, encoding='utf-8', errors='replace').read())
    m2 = re.search(r"'%s' depends on axioms: \[(.*?)\]" % re.escape(NAME), text, re.S)
    got = names(m2.group(1).replace('\n', ' ')) if m2 else None
    rows = []
    if got is not None:
        for n in sorted(set(rec) | set(got)):
            rows.append('  %-20s this build %-6s the recorded run %-6s %s' % (n, 'YES' if n in got else 'NO', 'YES' if n in rec else 'NO',
                        'SAME' if (n in got) == (n in rec) else '### DIFFERS'))
    if got is None:
        how = ('the call stopped by its process id, %s' % stopped) if stopped else ('the call ended, exit %s, with no line naming the theorem' % rc)
        verdict = 'NOT READ (%s)' % how
        sentence = ('NOT READ: the call %s; the bank says how; the order W-ORD-ZETA23-SERIAL-BUILD stays open with the read named, and no paper '
                    'changes.' % ('was stopped (%s)' % stopped if stopped else 'failed (exit %s, no line naming the theorem)' % rc))
    elif sorted(got) == sorted(rec):
        verdict = 'READ EQUAL'
        sentence = ('READ, THE AXIOMS EQUAL: the axioms of the main theorem in the build made at this laboratory are those the source\'s recorded '
                    'run gives, and the order W-ORD-ZETA23-SERIAL-BUILD is closed.')
    else:
        verdict = 'READ OTHER'
        sentence = ('READ, THE AXIOMS OTHER: both lists are printed whole above, the order W-ORD-ZETA23-SERIAL-BUILD stays open with the difference '
                    'named, no paper changes at this act, and the difference goes to the navigator and the author before any deposit.')
    L = ['b839 -- (R449)(3)(g): THE READ OF THE AXIOMS OF THE MAIN THEOREM OF THE OUTSIDE PROJECT zeta23, IN THE BUILD b837 AND b838 MADE',
         'FROM SOURCE, BESIDE THE RECORDED RUN b628 CITED; AT STEP ZERO, ALONE, ONE ATTEMPT. Written by tools/b839_axioms.py; no folder named.',
         '',
         'THE THEOREM: %s (Zeta23/FinalMult.lean :350 at the clone`s commit; the name OPEN_TRAILS :13065 gives), module %s.' % (NAME, MODULE),
         'THE CLONE`S COMMIT: %s (the commit OPEN_TRAILS :13065 names, 3635e748); no tracked file of the clone written or edited.' % head,
         'THE TOOLCHAIN: %s (the clone`s lean-toolchain).' % tool,
         'THE MODULES BUILT AT EACH ACT, of the 135 in the closure of %s: 4 before b837 (135 in the closure less the 131 b837`s bank' % MODULE,
         '  counts as to build since b628); 19 at b837 (relay data/b837_zeta23_build.txt); %d at b838 (relay data/b838_zeta23_build.txt,' % len(built838),
         '  %d of them at the lowered floor of 1,024 MB); in all %d of 135. No module built at b839.' % (len(low), 4 + 19 + len(built838)),
         'THE WAIT ((3)(g)): begun %s, %d reading(s) once a minute, %s; the call begun after %d s.' % (
             wait_start, len(readings), ('the call begun at the author`s answer at the reading then taken' if begin_now else
                                         'the last at least 5,500 MB free'), waited),
         '  THE READINGS (MB free): %s' % ', '.join(str(x) for x in readings),
         'THE READ: `#print axioms %s` after `import %s`, a file in the seat`s scratch, run by `lake env lean` in the clone,' % (NAME, MODULE),
         '  LEAN_NUM_THREADS=1, the floor and the hold 1,024 MB for this one call ([W19]), begun %s, %d s, exit %s, free at start %d MB,' % (start, secs, rc, f0),
         '  least free %d MB, %s.' % (least, ('STOPPED BY ITS PROCESS ID, ' + stopped) if stopped else 'not stopped'),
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
         'THE SENTENCE OF (3)(g) FOR THIS OUTCOME:',
         '  ' + sentence,
         '',
         '### THE AXIOMS OF %s IN THIS BUILD AND IN THE RECORDED RUN: %s' % (NAME, verdict),
         ]
    t = '\n'.join(L) + '\n'
    for bad in ('Users', 'AppData', 'ECHOCH', 'zeta23-b628'):
        assert bad not in t, 'a folder in the text'
    print(t)
    with io.open(BANK, 'x', encoding='utf-8', newline='\n') as f:
        f.write(t)
    log('WRITTEN data/b839_zeta23_axioms.txt -- %s' % verdict)
    print('WRITTEN data/b839_zeta23_axioms.txt')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '', sys.argv[2:] == ['now'])
