# -*- coding: utf-8 -*-
"""b838 (R448)(4), (5), (2)(fa) and the author's word [W18] (data/b838_author_words.txt): THE SERIAL BUILD of the outside project's
closure continued alone, in its own clone (the clone's folder read from the seat's scratch file zclone838.txt and printed nowhere).

THE RULES, each from the words named and no other ((2)(fa)):
  R1 (4)(b): the modules of the closure not yet built (no .olean) are built one module a call (`lake build <module>`), in dependency order,
     each call detached (no console window), no two at once; the driver is one process making one call at a time.
  R2 [W18]: every call is made with LEAN_NUM_THREADS=1 in its environment, the rest of the environment as the host gives it.
  R3 (4)(c): the floor in force for a call at the floor of 2,560 MB is 2,560 MB of free memory, read as b837's driver read it
     (GlobalMemoryStatusEx, ullAvailPhys) every 2 s of the call (at least once in each 5 s); a reading at or under the floor stops the call by
     its own process id (taskkill /T /F /PID <pid>, its tree).
  R4 (4)(d) with [W18]: a module stopped at the floor of 2,560 MB is not tried again at that floor; it takes the rule of (5) once. The named
     module Zeta23.Taper.Norms takes the same order by [W18]: once at 2,560 MB, then the one attempt at 1,024 MB only where that call is
     stopped at 2,560 MB. The driver in `run` ends at such a stop, recording LOWERED ATTEMPT OWED, so that the seat prints the line of (5)(c).
  R5 (5)(a)-(c): the attempt at the lowered floor (`lowered <module>`) is one call at a floor of 1,024 MB; before it the driver reads free
     memory once a minute and begins the call at the first reading of at least 5,000 MB; where 30 minutes pass with no such reading it records
     NO READING OF 5,000 MB IN 30 MINUTES and makes no call, the question of (5)(c) being the seat's. `lowered <module> --now` (the author's
     answer "begin the attempt at the free memory now read") begins the call at once.
  R6 (5)(b): a module stopped at the lowered floor is not tried again at this act, at that floor or a lower one.
  R7 (5)(d): the named module stopped at the lowered floor, or a second module stopped there, ends the build at that call: BUILD ENDED is
     recorded with the module named, no further call is started, the modules built are kept. A first module other than the named one stopped
     at the lowered floor stays unbuilt, and no module whose imports reach it is called (a `lake build` of it would build the stopped module
     again, against R6); each such module is recorded SKIPPED.
  R8 (5)(e): a call begun (CALL BEGUN recorded) with no end recorded, the driver or the host having ended it, is counted at the driver's next
     start as stopped at the lowered floor (STOPPED, (5)(e)), and R6 and R7 read it so.
  R9 (3)(c), (2)(ae): a file zstop838.flag in the seat's scratch halts the driver between calls and in the wait of R5 (the hour at which the
     close must begin; a stop of the act).
Read at the seat's choice, not a rule of (4) or (5): a call at the floor of 2,560 MB begins at the first reading above that floor (a reading
under it would stop the call at its first poll); the wait, where there is one, is recorded as an event. A call that exits non-zero without a
stop (a failure of the source, which (4) and (5) do not name) halts the driver with the module named, the seat entering it as an event.

Records: one JSON line each to the seat's scratch zbuild838.jsonl. Prints and writes no folder. The control mode (`control`) runs the two
controls of (2)(fa) on planted readings with no module built, into scratch zcontrol838.jsonl, and prints AS WANTED or NOT.
Usage: b838_zeta23_driver.py run | lowered <module> [--now] | plan | control"""
import ctypes, io, json, os, re, subprocess, sys, time

SP = os.path.join(__import__('tempfile').gettempdir(), 'claude', '0fa2f3b7e932577a', 'dc0da2e3-7505-4125-9869-d1d10349e350', 'scratchpad').replace(chr(92), '/')
ROOT = 'Zeta23.FinalMult'
NAMED = 'Zeta23.Taper.Norms'
FLOOR, LOW, START_LOW = 2560, 1024, 5000
POLL_S, MINUTE_S, WAIT_LOW_S = 2, 60, 30 * 60
LNT = '1'
LOG = os.path.join(SP, 'zbuild838.jsonl')
STOP_FLAG = os.path.join(SP, 'zstop838.flag')


class MS(ctypes.Structure):
    _fields_ = [('dwLength', ctypes.c_ulong), ('dwMemoryLoad', ctypes.c_ulong), ('ullTotalPhys', ctypes.c_ulonglong), ('ullAvailPhys', ctypes.c_ulonglong),
                ('ullTotalPageFile', ctypes.c_ulonglong), ('ullAvailPageFile', ctypes.c_ulonglong), ('ullTotalVirtual', ctypes.c_ulonglong),
                ('ullAvailVirtual', ctypes.c_ulonglong), ('ullAvailExtendedVirtual', ctypes.c_ulonglong)]


def free_mb():
    m = MS(); m.dwLength = ctypes.sizeof(MS); ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
    return m.ullAvailPhys >> 20


def now():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


class Driver:
    def __init__(self, log=LOG, clone=None, free=free_mb, spawn=None, sleep=time.sleep, stop_flag=STOP_FLAG):
        self.log, self.free, self.sleep, self.stop_flag = log, free, sleep, stop_flag
        self.C = clone if clone is not None else io.open(os.path.join(SP, 'zclone838.txt'), encoding='utf-8').read().strip()
        self.spawn = spawn or self._spawn

    # ---- records
    def rec(self, d):
        with io.open(self.log, 'a', encoding='utf-8') as fh:
            fh.write(json.dumps(d) + '\n')

    def recs(self):
        if not os.path.exists(self.log):
            return []
        return [json.loads(l) for l in io.open(self.log, encoding='utf-8') if l.strip()]

    # ---- the closure, read from the clone's sources (read only)
    def path(self, m):
        return os.path.join(self.C, *m.split('.')) + '.lean'

    def graph(self):
        imp, order, seen = {}, [], set()

        def deps(m):
            if m not in imp:
                t = io.open(self.path(m), encoding='utf-8').read()
                ds = re.findall(r'(?m)^(?:public\s+)?(?:meta\s+)?import\s+(?:all\s+)?(\S+)', t)
                imp[m] = [d for d in ds if d.startswith('Zeta23') and os.path.exists(self.path(d))]
            return imp[m]

        def visit(m):
            if m in seen:
                return
            seen.add(m)
            for d in deps(m):
                visit(d)
            order.append(m)
        visit(ROOT)
        return order, imp

    def olean(self, m):
        return os.path.exists(os.path.join(self.C, '.lake', 'build', 'lib', 'lean', *m.split('.')) + '.olean')

    # ---- the state read from the records (R6, R7, R8)
    def state(self):
        R = self.recs()
        begun = {}
        for d in R:
            if d.get('event') == 'CALL BEGUN':
                begun[d['module'], d['floor']] = d
            elif 'status' in d and 'module' in d and 'floor' in d:
                begun.pop((d['module'], d['floor']), None)
        for (m, fl), d in list(begun.items()):     # R8: a call begun with no end
            self.rec(dict(module=m, floor=fl, kind=d.get('kind'), start=d['at'], seconds=None, exit=None, least_free_mb=None, free_at_start_mb=d.get('free_mb'),
                          status='STOPPED, (5)(e)', lean_num_threads=LNT, pid=d.get('pid'), note='the call begun with no end recorded; counted as stopped at the lowered floor by (5)(e)'))
        R = self.recs()
        st = dict(stopped_floor=set(), stopped_low=[], low_tried=set(), built=set(), ended=None)
        for d in R:
            if d.get('event') == 'BUILD ENDED':
                st['ended'] = d.get('module')
            if 'status' not in d or 'module' not in d:
                continue
            if d['status'] == 'BUILT':
                st['built'].add(d['module'])
            if d.get('floor') == FLOOR and d['status'] == 'STOPPED AT THE FLOOR':
                st['stopped_floor'].add(d['module'])
            if d.get('floor') == LOW or d['status'] == 'STOPPED, (5)(e)':
                st['low_tried'].add(d['module'])
                if d['status'] in ('STOPPED AT THE LOWERED FLOOR', 'STOPPED, (5)(e)') and d['module'] not in st['stopped_low']:
                    st['stopped_low'].append(d['module'])
        return st

    def ends(self, st):   # R7
        if NAMED in st['stopped_low']:
            return NAMED
        if len(st['stopped_low']) >= 2:
            return st['stopped_low'][1]
        return None

    def flagged(self):
        return os.path.exists(self.stop_flag)

    # ---- one call
    def _spawn(self, m):
        env = dict(os.environ)
        env['LEAN_NUM_THREADS'] = LNT
        out = io.open(os.path.join(SP, 'zlog838_%s.txt' % m.replace('.', '_')), 'a', encoding='utf-8', errors='replace')
        p = subprocess.Popen(['lake', 'build', m], cwd=self.C, stdout=out, stderr=subprocess.STDOUT, env=env, creationflags=0x08000000)
        return p, out

    def kill(self, pid):
        return subprocess.run(['taskkill', '/T', '/F', '/PID', str(pid)], capture_output=True).returncode

    def call(self, m, floor, kind):
        t0, f0 = time.time(), self.free()
        p, out = self.spawn(m)
        self.rec(dict(event='CALL BEGUN', at=now(), module=m, floor=floor, kind=kind, free_mb=f0, pid=p.pid, lean_num_threads=LNT))
        least, stopped, killrc = f0, False, None
        while p.poll() is None:
            f = self.free()
            least = min(least, f)
            if f <= floor:                      # R3, R5: at or under the floor in force
                killrc = self.kill(p.pid)
                stopped = True
                p.wait()
                break
            self.sleep(POLL_S)
        if out is not None:
            out.close()
        sec = round(time.time() - t0)
        if stopped:
            status = 'STOPPED AT THE FLOOR' if floor == FLOOR else 'STOPPED AT THE LOWERED FLOOR'
        else:
            status = 'BUILT' if p.returncode == 0 and self.olean(m) else 'FAILED'
        d = dict(module=m, floor=floor, kind=kind, start=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t0)), seconds=sec, exit=p.returncode,
                 least_free_mb=least, free_at_start_mb=f0, status=status, lean_num_threads=LNT, pid=p.pid)
        if stopped:
            d['stop'] = 'stopped by its own process id %d (taskkill exit %s) at a reading of %d MB, the floor in force %d MB' % (p.pid, killrc, least, floor)
        self.rec(d)
        return status

    # ---- run (R1-R4, R7, R9)
    def run(self):
        order, imp = self.graph()
        st = self.state()
        e = st['ended'] or self.ends(st)
        if e:
            if not st['ended']:
                self.rec(dict(event='BUILD ENDED', at=now(), module=e, reason='(5)(d): stopped at the lowered floor'))
            return 'ENDED'
        owed = sorted(st['stopped_floor'] - st['low_tried'])
        if owed:
            self.rec(dict(event='LOWERED ATTEMPT OWED', at=now(), module=owed[0]))
            return 'OWED'
        blocked = set(st['stopped_low'])
        todo = [m for m in order if not self.olean(m)]
        self.rec(dict(event='DRIVER START', at=now(), mode='run', modules=len(order), built=len(order) - len(todo), todo=len(todo), free_mb=self.free(), lean_num_threads=LNT))
        for m in order:
            if self.olean(m):
                continue
            if any(d in blocked for d in imp.get(m, [])):
                blocked.add(m)
                self.rec(dict(event='SKIPPED', at=now(), module=m, reason='an import stopped at the lowered floor, not built again ((5)(b))'))
                continue
            if self.flagged():
                self.rec(dict(event='DRIVER HALTED BY THE FLAG', at=now(), before=m))
                return 'FLAG'
            if m in st['stopped_floor']:
                continue
            if self.free() <= FLOOR:
                self.rec(dict(event='WAITING FOR A READING ABOVE THE FLOOR', at=now(), module=m, free_mb=self.free()))
                while self.free() <= FLOOR:
                    if self.flagged():
                        self.rec(dict(event='DRIVER HALTED BY THE FLAG', at=now(), before=m))
                        return 'FLAG'
                    self.sleep(10)
            s = self.call(m, FLOOR, 'at the floor of 2,560 MB')
            if s == 'STOPPED AT THE FLOOR':
                self.rec(dict(event='LOWERED ATTEMPT OWED', at=now(), module=m))
                return 'OWED'
            if s != 'BUILT':
                self.rec(dict(event='DRIVER HALTED', at=now(), module=m, status=s))
                return 'HALTED'
        left = [m for m in order if not self.olean(m)]
        if left:
            self.rec(dict(event='DRIVER DONE, THE CLOSURE NOT BUILT', at=now(), left=len(left), free_mb=self.free()))
            return 'NOT BUILT'
        self.rec(dict(event='DRIVER DONE, THE CLOSURE BUILT', at=now(), modules=len(order), free_mb=self.free()))
        return 'BUILT'

    # ---- the one attempt at the lowered floor (R5-R7)
    def lowered(self, m, at_once=False):
        st = self.state()
        if st['ended'] or self.ends(st):
            return 'ENDED'
        if m in st['low_tried']:
            self.rec(dict(event='REFUSED: THE LOWERED ATTEMPT MADE ALREADY', at=now(), module=m))
            return 'REFUSED'
        if m not in st['stopped_floor']:
            self.rec(dict(event='REFUSED: NOT STOPPED AT THE FLOOR OF 2,560 MB AT THIS ACT', at=now(), module=m))
            return 'REFUSED'
        t0 = time.time()
        f = self.free()
        self.rec(dict(event='THE WAIT FOR 5,000 MB FREE', at=now(), module=m, free_mb=f, at_once=at_once))
        while not at_once and f < START_LOW:
            if self.flagged():
                self.rec(dict(event='DRIVER HALTED BY THE FLAG', at=now(), before=m))
                return 'FLAG'
            if time.time() - t0 >= WAIT_LOW_S:
                self.rec(dict(event='NO READING OF 5,000 MB IN 30 MINUTES', at=now(), module=m, free_mb=f))
                return 'NO READING'
            self.sleep(MINUTE_S)
            f = self.free()
            self.rec(dict(event='READING', at=now(), module=m, free_mb=f))
        self.rec(dict(event='THE WAIT ENDED', at=now(), module=m, free_mb=f, seconds=round(time.time() - t0)))
        s = self.call(m, LOW, 'the one attempt at the lowered floor of 1,024 MB')
        if s == 'STOPPED AT THE LOWERED FLOOR':
            e = self.ends(self.state())
            if e:
                self.rec(dict(event='BUILD ENDED', at=now(), module=e, reason='(5)(d): stopped at the lowered floor'))
                return 'ENDED'
        return s


# ---- the two controls of (2)(fa), on planted readings, no module built
def control():
    import tempfile
    T = tempfile.mkdtemp(prefix='zctl838_')
    results = []

    class P:   # a planted call: a sleeping python process, its own pid
        def __init__(self):
            self.p = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)'], creationflags=0x08000000)
            self.pid = self.p.pid

        def poll(self):
            return self.p.poll()

        def wait(self):
            return self.p.wait()

        @property
        def returncode(self):
            return self.p.returncode

    # control 1: a planted reading under the floor in force stops the planted call by its own process id and writes the stop's line
    readings = iter([4000, 3900, 2400] + [2400] * 100)
    log1 = os.path.join(T, 'c1.jsonl')
    held = {}

    def spawn1(m):
        held['p'] = P()
        return held['p'], None
    D1 = Driver(log=log1, clone=T, free=lambda: next(readings), spawn=spawn1, sleep=lambda s: None, stop_flag=os.path.join(T, 'none.flag'))
    s1 = D1.call('Planted.Module', FLOOR, 'control 1')
    dead = held['p'].p.poll() is not None
    line = [d for d in D1.recs() if d.get('status')][-1]
    ok1 = s1 == 'STOPPED AT THE FLOOR' and dead and line['pid'] == held['p'].pid and 'stopped by its own process id %d' % held['p'].pid in line.get('stop', '')
    results.append(('control 1: a planted reading of 2,400 MB under the floor of 2,560 MB stops the planted call by its own process id and writes the stop`s line',
                    ok1, dict(status=s1, process_ended=dead, pid=line['pid'], stop=line.get('stop'))))
    # control 2: a planted second stop at the lowered floor ends the build with the module named and starts no further call
    for name, planted, want in (('the named module stopped at the lowered floor', [NAMED], NAMED),
                                ('a second module stopped at the lowered floor', ['Planted.A', 'Planted.B'], 'Planted.B')):
        log2 = os.path.join(T, 'c2_%d.jsonl' % len(planted))
        with io.open(log2, 'w', encoding='utf-8') as fh:
            for m in planted:
                fh.write(json.dumps(dict(module=m, floor=FLOOR, status='STOPPED AT THE FLOOR')) + '\n')
                fh.write(json.dumps(dict(module=m, floor=LOW, status='STOPPED AT THE LOWERED FLOOR')) + '\n')
        calls = []
        D2 = Driver(log=log2, clone=T, free=lambda: 6000, spawn=lambda m: calls.append(m) or (_ for _ in ()).throw(RuntimeError('a call started')),
                    sleep=lambda s: None, stop_flag=os.path.join(T, 'none.flag'))
        D2.graph = lambda: (['Planted.A', 'Planted.B', NAMED, 'Planted.C'], {})
        D2.olean = lambda m: False
        r = D2.run()
        ended = [d for d in D2.recs() if d.get('event') == 'BUILD ENDED']
        ok2 = r == 'ENDED' and not calls and len(ended) == 1 and ended[0]['module'] == want
        results.append(('control 2 (%s): the build ends with %s named and no further call started' % (name, want), ok2, dict(result=r, calls=calls, ended=[e['module'] for e in ended])))
    ok = all(r[1] for r in results)
    with io.open(os.path.join(SP, 'zcontrol838.jsonl'), 'w', encoding='utf-8') as fh:
        for r in results:
            fh.write(json.dumps(dict(control=r[0], as_wanted=r[1], read=r[2])) + '\n')
    for r in results:
        print('%s -- %s ; %s' % (r[0], 'AS WANTED' if r[1] else 'NOT AS WANTED', r[2]))
    print('### ### **THE TWO CONTROLS OF (2)(fa): %s ; NO MODULE BUILT, NO LAKE CALL MADE.**' % ('AS WANTED' if ok else 'NOT AS WANTED'))
    return ok


def plan():
    D = Driver()
    order, imp = D.graph()
    todo = [m for m in order if not D.olean(m)]
    print('the closure of %s: %d modules ; built (an .olean) %d ; to build %d ; the first to build %s ; the named module to build %s' % (
        ROOT, len(order), len(order) - len(todo), len(todo), todo[:1], NAMED in todo))
    print('free %d MB ; LEAN_NUM_THREADS for each call %s' % (free_mb(), LNT))


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['control']:
        sys.exit(0 if control() else 1)
    elif a[:1] == ['plan']:
        plan()
    elif a[:1] == ['run']:
        print(Driver().run())
    elif a[:1] == ['lowered'] and len(a) >= 2:
        print(Driver().lowered(a[1], at_once='--now' in a))
    else:
        sys.exit(__doc__)
