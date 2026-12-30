# -*- coding: utf-8 -*-
"""tools/b868_fields.py -- b868, (R478)(17)(b) to (f): THE FIELDS TOOL. It calls the routine (tools/b868_family.py, part 2 of the delivery,
committed with no line changed) by import, as it stands, and writes only this act's banks and unit files, each foot in the form
tools/b868_ledgerlines.py fixes (imported, one source with the close tool).

  python -X utf8 -u tools/b868_fields.py dry                 the run dry ((2)(il)): part 3 read, the feet read by their needles, nothing computed
  python -X utf8 -u tools/b868_fields.py search              the syntax-tree search of the routine and of this tool -> data/b868_search.txt
  python -X utf8 -u tools/b868_fields.py controls K-1 .. K-6 one control or more -> data/b868_controls_parts.jsonl (appended, one row each)
  python -X utf8 -u tools/b868_fields.py controls bank       data/b868_controls.txt from the last row of each control
  python -X utf8 -u tools/b868_fields.py forecast [budget]   (17)(d): the 53 fields part 3 marks WHOLE -> the unit files, then
                                                             data/b868_control_fields.txt once all 53 rows stand
  python -X utf8 -u tools/b868_fields.py sets [budget]       (17)(e): the 142 fields of T-4 to T-7 -> the unit files, then data/b868_fields.txt
  python -X utf8 -u tools/b868_fields.py score               (17)(f): data/b868_scores.txt, each sentence cut from the banked block

THE UNIT FILES data/b868_units_h<class number>.jsonl hold a field a row as the routine's route rows prints it (json.dumps(row(D),
sort_keys=True)); each is read before a field is computed, so a field is computed once; a field at which the routine raises is banked with
its error and the next taken ((11) routine_error_at_a_field). A run stops before a new field once its budget in seconds is spent (480 by
default, inside the 600 s limit of one call) or the free memory falls below the hold, and says PAUSED; it is run again to go on.
THE GATES: the four sets are run only after data/b868_controls.txt reads each of K-1 to K-6 AS WANTED and data/b868_control_fields.txt
stands ((17)(c), (d), (11)); the score only after data/b868_fields.txt stands. No value of a function is printed: the signs of K-5 are read
from b711's recursion as b866's members tool reads them, and no figure of them is printed. Nothing is fetched or sent; no process is started.
"""
import ast
import contextlib
import ctypes
import io
import itertools
import json
import os
import re
import sys
import time
from fractions import Fraction as Fr

T = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.dirname(T)
D = os.path.join(RELAY, 'data')
sys.path.insert(0, T)
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import b868_family as FAM        # noqa: E402  ### the routine, as committed
import b868_ledgerlines as LL    # noqa: E402  ### the feet's forms and needles

ACT = 'b868'
NL = '\n'
SELF = os.path.abspath(__file__)
FAMILY = os.path.join(T, 'b868_family.py')
HOLD_MB = 2560
BOUNDS = ((2, 500), (3, 1000), (4, 1600), (5, 2700), (6, 3800), (7, 6000))         # ### (17)(b) THE LISTS
WANT_LISTS = {2: (18, -15, -427), 3: (16, -23, -907), 4: (54, -39, -1555), 5: (25, -47, -2683), 6: (51, -87, -3763), 7: (31, -71, -5923)}
SET_OF = {4: 'T-4', 5: 'T-5', 6: 'T-6', 7: 'T-7'}
TWO = 'THE TWO MEMBERS AND NO OTHER, EXACT'
SUMS = 'THE TWO MEMBERS AND SUMS OVER SUBGROUPS, EXACT'
NOSUM = 'A MEMBER THAT IS NO SUM OVER A SUBGROUP'
SUMNEG = 'A SUM OVER A SUBGROUP HAS NO NEGATIVE COEFFICIENT BELOW n0'
CONTROLS = ('K-1', 'K-2', 'K-3', 'K-4', 'K-5', 'K-6')
K5_FIELDS = (-39, -84, -47, -87, -71)
K5_WEIGHTS = (Fr(0), Fr(1, 2), Fr(1), Fr(3, 2))
MODEL_CUT = 32532


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


# ### the writers: the act's own names alone ##############################################################################

NAME = re.compile(r'^b868_[a-z0-9_]+\.(txt|jsonl)$')


def _name_ok(name):
    if not NAME.match(name):
        sys.exit('### %s IS NO NAME OF THIS ACT`S -- NOTHING WRITTEN' % name)
    return os.path.join(D, name)


def _put(name, text):
    """a bank written once (mode x): a bank that stands is not written again"""
    p = _name_ok(name)
    with io.open(p, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(text)
    print('written data/%s' % name)


def _append(name, line):
    p = _name_ok(name)
    with io.open(p, 'a', encoding='utf-8', newline='\n') as fh:
        fh.write(line + NL)
        fh.flush()


def rd(name):
    p = os.path.join(D, name)
    return io.open(p, encoding='utf-8').read() if os.path.isfile(p) else None


def free_mb():
    class MS(ctypes.Structure):
        _fields_ = [('dwLength', ctypes.c_ulong), ('dwMemoryLoad', ctypes.c_ulong), ('ullTotalPhys', ctypes.c_ulonglong),
                    ('ullAvailPhys', ctypes.c_ulonglong), ('ullTotalPageFile', ctypes.c_ulonglong), ('ullAvailPageFile', ctypes.c_ulonglong),
                    ('ullTotalVirtual', ctypes.c_ulonglong), ('ullAvailVirtual', ctypes.c_ulonglong), ('ullAvailExtendedVirtual', ctypes.c_ulonglong)]
    m = MS()
    m.dwLength = ctypes.sizeof(MS)
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
    return m.ullAvailPhys // (1024 * 1024)


# ### part 3, the lists, the unit files ######################################################################################

def part3():
    """data/b868_seen.txt's rows: {D: dict(h, group, n0, value, sums [(order, index)], mark)}"""
    out = {}
    for ln in rd('b868_seen.txt').split(NL)[3:]:
        if not ln.startswith('-'):
            continue
        c = [x.strip() for x in ln.split(' | ')]
        sums = [] if c[5] == 'none' else [(int(a), int(b)) for a, b in re.findall(r'order (\d+): (\d+)', c[5])]
        out[int(c[0])] = dict(h=int(c[1]), group=c[2], n0=int(c[3]), value=Fr(c[4]), sums=sorted(sums), mark=c[6])
    return out


def lists():
    """the route list of the routine at each bound of (17)(b), as its __main__ computes it (:653 to :655)"""
    return dict((H, [d for d in range(-5, -B, -1) if FAM.is_fundamental(d) and len(FAM.reduced_forms(d)) == H]) for H, B in BOUNDS)


def the_sets(L, P3):
    whole = set(d for d, r in P3.items() if r['mark'] == 'WHOLE')
    return dict((SET_OF[h], sorted([d for d in L[h] if d not in whole], key=abs)) for h in (4, 5, 6, 7))


def units():
    out = {}
    for h in range(2, 8):
        t = rd('b868_units_h%d.jsonl' % h)
        for ln in (t or '').split(NL):
            if ln.strip():
                r = json.loads(ln)
                out[r['D']] = r
    return out


def compute(fields, budget, what):
    """each field not yet in a unit file: the routine's row, appended to its class number's unit file; PAUSED on the budget or the hold"""
    U = units()
    t0 = time.time()
    todo = [(d, h) for d, h in fields if d not in U]
    print('### %s: fields %d ; in the unit files already %d ; to compute %d ; free memory %d MB (hold %d)' % (
        what, len(fields), len(fields) - len(todo), len(todo), free_mb(), HOLD_MB))
    done = 0
    for d, h in todo:
        if time.time() - t0 > budget:
            print('### PAUSED ON THE BUDGET (%d s): computed %d, left %d' % (budget, done, len(todo) - done))
            return False
        fm = free_mb()
        if fm < HOLD_MB:
            print('### PAUSED ON THE HOLD: free memory %d MB below %d ; computed %d, left %d' % (fm, HOLD_MB, done, len(todo) - done))
            return False
        s = time.time()
        try:
            r = FAM.row(d)
        except Exception as ex:    # ### (11) routine_error_at_a_field: banked, and the next field
            r = dict(D=d, error='%s: %s' % (type(ex).__name__, ex), verdict='NOT DECIDED: THE ROUTINE RAISED')
        if r.get('class_number', h) != h:
            r['error'] = 'the class number %s, not %d' % (r.get('class_number'), h)
        _append('b868_units_h%d.jsonl' % h, json.dumps(r, sort_keys=True))
        done += 1
        print('  %d (h %d): %s ; %.1f s' % (d, h, r.get('verdict', '')[:90], time.time() - s))
    print('### ALL %d FIELDS IN THE UNIT FILES' % len(fields))
    return True


def sums_of(r):
    return sorted(((s['order'], s['least_negative_index']) for s in r.get('subgroup_sums', [])),
                  key=lambda t: (t[0], -1 if t[1] is None else t[1]))


def sums_s(ss):
    return ', '.join('order %d: %s' % (o, 'NONE BELOW n0' if i is None else i) for o, i in ss) or 'none'


def fac_s(fac):
    return ' . '.join(('%d^%d' % (p, e)) if e > 1 else '%d' % p for p, e in fac)


def kind(v):
    v = v or ''
    if v == TWO:
        return 'a'
    if v.startswith(SUMS):
        return 'b'
    if v.startswith(NOSUM):
        return 'c'
    return 'd'


# ### dry ################################################################################################################

def dry(*a):
    oks = []

    def case(ok, what):
        oks.append(bool(ok))
        print('  %s  %s' % ('OK  ' if ok else 'FAIL', what))

    P3 = part3()
    W = [d for d, r in P3.items() if r['mark'] == 'WHOLE']
    S = [d for d, r in P3.items() if r['mark'] == 'SUMS']
    byh = dict((h, sum(1 for d in W if P3[d]['h'] == h)) for h in range(2, 8))
    case(len(W) == 53 and len(S) == 44, 'part 3 read: WHOLE %d, SUMS %d' % (len(W), len(S)))
    case(byh == {2: 18, 3: 16, 4: 10, 5: 4, 6: 2, 7: 3}, 'part 3`s WHOLE by class number as [P](5): %s' % byh)
    case(all(P3[d]['h'] == 4 for d in S), 'part 3`s SUMS rows all of class number 4')
    LL.planted(case)
    for name in ('b868_controls.txt', 'b868_control_fields.txt', 'b868_fields.txt', 'b868_scores.txt', 'b868_search.txt'):
        case(rd(name) is None, 'data/%s not yet written' % name)
    U = units()
    case(not U, 'the unit files hold %d rows' % len(U))
    case(callable(FAM.row) and callable(FAM.decide) and callable(FAM.poly_at) and callable(FAM.controls), 'the routine`s routes importable as it stands')
    what = 'PART 3 READ, 53 WHOLE AND 44 SUMS, THE FEET READ BY THEIR NEEDLES, THE UNIT FILES EMPTY, %d OF %d AS WANTED' % (sum(oks), len(oks))
    foot = LL.FOOT_DRY.format(what=what)
    assert len(re.findall(LL.RX_DRY, foot)) == 1
    L = ['%s -- (R478)(2)(il), (17)(b): THE FIELDS TOOL RUN DRY (tools/b868_fields.py, %s)' % (ACT, utc()), '',
         '### nothing of the routine run: part 3 read, the needles of the feet run against planted feet, the banks and unit files read as absent.',
         '### OKS %d OF %d' % (sum(oks), len(oks)), '', foot]
    print(NL.join(L))
    if 'bank' in a:
        _put('b868_fields_dry.txt', NL.join(L) + NL)


# ### search #############################################################################################################

WRITERS = ('_put', '_append', '_name_ok')


def tally(src, skip):
    NET = ('socket', 'urllib', 'http', 'requests', 'ftplib', 'smtplib', 'ssl', 'asyncio', 'xmlrpc', 'webbrowser', 'telnetlib', 'poplib', 'imaplib')
    PROC = ('subprocess', 'system', 'popen', 'Popen', 'spawnl', 'spawnv', 'execv', 'execl', 'startfile', 'check_output', 'call', 'run')
    REMOTE = ('http', '://', 'zenodo', 'remote', 'url', 'push', 'origin', 'github')
    tree = ast.parse(src)
    skipped, inside = set(), set()
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name in skip:
            skipped.update(id(x) for x in ast.walk(node))
        if isinstance(node, ast.FunctionDef) and node.name in WRITERS:
            inside.update(id(x) for x in ast.walk(node))
    net = proc = remote = wout = 0
    hits = []
    for node in ast.walk(tree):
        if id(node) in skipped:
            continue
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            names = [x.name for x in node.names] + ([node.module] if isinstance(node, ast.ImportFrom) and node.module else [])
            for nm in names:
                if nm.split('.')[0] in NET:
                    net += 1
                    hits.append(('NETWORK', node.lineno, nm))
                if nm.split('.')[0] in ('subprocess', 'multiprocessing'):
                    proc += 1
                    hits.append(('PROCESS', node.lineno, nm))
        if isinstance(node, ast.Call):
            f = node.func
            nm = f.attr if isinstance(f, ast.Attribute) else (f.id if isinstance(f, ast.Name) else '')
            base = f.value.id if isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name) else ''
            if base == 'subprocess' or nm == 'Popen' or (base == 'os' and nm in PROC):
                proc += 1
                hits.append(('PROCESS', node.lineno, '%s.%s' % (base, nm)))
            if id(node) not in inside:
                if nm == 'open' and base in ('', 'io', 'os'):
                    mode = ''
                    if len(node.args) > 1 and isinstance(node.args[1], ast.Constant):
                        mode = str(node.args[1].value)
                    for kw in node.keywords:
                        if kw.arg == 'mode' and isinstance(kw.value, ast.Constant):
                            mode = str(kw.value.value)
                    if any(ch in mode for ch in 'wax+'):
                        wout += 1
                        hits.append(('WRITE', node.lineno, 'open(..., %r)' % mode))
                if base in ('os', 'shutil') and nm in ('replace', 'rename', 'remove', 'unlink', 'rmdir', 'makedirs', 'mkdir', 'copy', 'copyfile', 'move', 'rmtree'):
                    wout += 1
                    hits.append(('WRITE', node.lineno, '%s.%s' % (base, nm)))
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            low = node.value.lower()
            for w in REMOTE:
                if w in low:
                    remote += 1
                    hits.append(('REMOTE', node.lineno, w))
                    break
    return net, proc, remote, wout, hits


def search(*a):
    plant = ('import socket\nimport subprocess\ndef f():\n    subprocess.run(["x"])\n    u = "https://zenodo.org"\n'
             '    open("x.txt", "w").write("y")\n    os.remove("z")\n')
    pn, pp, pr, pw, _ph = tally(plant, ())
    plant_ok = pn >= 1 and pp >= 1 and pr >= 1 and pw >= 2
    L = ['%s -- (R478)(2)(il), (17)(b): THE SEARCH OF THE ROUTINE AND OF THE FIELDS TOOL BY THEIR SYNTAX TREES (tools/b868_fields.py, %s)' % (ACT, utc()), '',
         '### the tally walks each file`s tree (the fields tool`s own routines `search` and `tally`, whose words are the needles, set aside); it',
         '### counts imports of a network module or of a process module, calls that start a process, string constants naming a remote, the',
         '### archive or a link, and opens for writing or file moves outside the writers `_put`, `_append` and `_name_ok`, which refuse any name',
         '### but the act`s own. The tools the controls import from the record (b711, b716, b718, b720, b755) are imported unedited and are not',
         '### this act`s; the fields tool calls of them only the routines (17)(c) names.',
         '### THE PLANTED CONTROL: NETWORK %d ; A PROCESS %d ; A REMOTE %d ; A WRITE %d -- %s' % (pn, pp, pr, pw, 'EACH FOUND, AS WANTED' if plant_ok else 'NOT AS WANTED'), '']
    for tool, path, skip in (('tools/b868_family.py', FAMILY, ()), ('tools/b868_fields.py', SELF, ('search', 'tally'))):
        net, proc, remote, wout, hits = tally(io.open(path, encoding='utf-8').read(), skip)
        ok = (net, proc, remote, wout) == (0, 0, 0, 0) and plant_ok
        L += ['## %s' % tool, '  THE HITS: ' + ('; '.join('%s :%d %s' % h for h in hits) if hits else 'NONE'),
              LL.FOOT_SEARCH.format(tool=tool, net=net, proc=proc, remote=remote, wout=wout, verdict='AS WANTED' if ok else 'NOT AS WANTED'), '']
    print(NL.join(L))
    if 'dry' not in a:
        _put('b868_search.txt', NL.join(L))


# ### the controls ((17)(c)) #################################################################################################

_A = {}


def stepA(d):
    if d not in _A:
        _A[d] = FAM.polys_below_n0(d)
    return _A[d]


def rec_n0_b(path, ln_n0, ln_b=None):
    """n0 and b(n0) from a bank's lines: b read where printed, else from c = SUM q log p as the common ratio q/e"""
    L = rd(path).split(NL)
    a = L[ln_n0 - 1]
    m = re.search(r'n0 = (\d+)', a) or re.search(r'least negative n = (\d+)', a)
    n0 = int(m.group(1))
    if ln_b:
        b = Fr(re.search(r'b\(n0\) = c\(n0\)/log n0 = (-?\d+(?:/\d+)?)', L[ln_b - 1]).group(1))
    else:
        terms = [(Fr(q), int(p)) for q, p in re.findall(r'\((-?\d+(?:/\d+)?)\) log (\d+)', a)]
        fac = dict((p, e) for p, e in factorise(n0))
        ratios = set(q / fac[p] for q, p in terms)
        assert len(ratios) == 1 and set(p for _q, p in terms) == set(fac), (path, ln_n0)
        b = ratios.pop()
    return n0, b


def factorise(n):
    out, p = [], 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            out.append((p, e))
        p += 1
    if n > 1:
        out.append((n, 1))
    return out


def k1():
    L = lists()
    P3 = part3()
    out, ok = [], True
    for h, (n, a, b) in sorted(WANT_LISTS.items()):
        x = L[h]
        good = (len(x), x[0], x[-1]) == (n, a, b)
        ok &= good
        out.append('  class number %d to %d: %d fields, the ends %d and %d ; wanted %d, %d and %d -- %s' % (
            h, dict(BOUNDS)[h], len(x), x[0], x[-1], n, a, b, 'EQUAL' if good else 'DIFFERS'))
    t721 = [int(m) for m in re.findall(r'(?m)^  (-\d+) ', NL.join(rd('b721_registrations.txt').split(NL)[30:48]))]
    t753 = [int(m.replace('−', '-')) for m in re.findall(r'(?m)^  ([−-]\d+) ', NL.join(rd('b753_registrations.txt').split(NL)[29:45]))]
    g2, g3 = sorted(L[2], key=abs) == t721, sorted(L[3], key=abs) == t753
    ok &= g2 and g3
    out.append('  the eighteen of class number 2 against data/b721_registrations.txt :31 to :48 (%d read): %s' % (len(t721), 'EQUAL' if g2 else 'DIFFERS'))
    out.append('  the sixteen of class number 3 against data/b753_registrations.txt :30 to :45 (%d read): %s' % (len(t753), 'EQUAL' if g3 else 'DIFFERS'))
    whole = sorted(d for d, r in P3.items() if r['mark'] == 'WHOLE')
    inl = all(d in L[P3[d]['h']] for d in P3)
    ok &= inl
    out.append('  each of part 3`s %d rows in the list of its class number: %s' % (len(P3), inl))
    S = the_sets(L, P3)
    sz = dict((s, len(v)) for s, v in S.items())
    t4 = sorted(S['T-4']) == sorted(d for d, r in P3.items() if r['mark'] == 'SUMS')
    good = sz == LL.SET_SIZE and t4 and len(whole) == 53
    ok &= good
    out.append('  THE FOUR SETS, each list less part 3`s WHOLE fields ([P](7)): %s ; wanted %s ; T-4 equal to part 3`s SUMS rows %s -- %s' % (
        sz, LL.SET_SIZE, t4, 'AS [P](7)' if good else 'NOT AS [P](7)'))
    return ok, out, {}


def k2():
    rec = {}
    for ln in rd('b721_registrations.txt').split(NL)[30:48]:
        m = re.match(r'^  (-\d+)\s+n0 (\d+) = .*?b (-?\d+(?:/\d+)?)\s', ln)
        if m:
            rec[int(m.group(1))] = (int(m.group(2)), Fr(m.group(3)), 'data/b721_registrations.txt')
    rec[-20] = rec_n0_b('b719_coeffs.txt', 16, 17) + ('data/b719_coeffs.txt :16, :17',)
    rec[-35] = rec_n0_b('b720_coeffs.txt', 19, 20) + ('data/b720_coeffs.txt :19, :20',)
    rec[-40] = rec_n0_b('b720_coeffs.txt', 28, 29) + ('data/b720_coeffs.txt :28, :29',)
    W = rd('b755_walk.txt').split('\n## D = ')
    for sec in W[1:]:
        d = int(sec.split(',')[0])
        n0 = int(re.search(r'THE LEAST n WITH c\(n\) < 0: n0 = (\d+)', sec).group(1))
        b = Fr(re.search(r'b\(n0\) = c\(n0\)/log n0 = (-?\d+(?:/\d+)?)', sec).group(1))
        rec[d] = (n0, b, 'data/b755_walk.txt')
    rec[-39] = rec_n0_b('b719_coeffs.txt', 12) + ('data/b719_coeffs.txt :12',)
    rec[-47] = rec_n0_b('b719_coeffs.txt', 24, 25) + ('data/b719_coeffs.txt :24, :25',)
    rec[-55] = rec_n0_b('b722_coeffs.txt', 21, 22) + ('data/b722_coeffs.txt :21, :22',)
    L = lists()
    want = sorted(L[2], key=abs) + sorted(L[3], key=abs) + [-39, -47, -55]
    out, ok = [], set(rec) == set(want)
    out.append('  the record`s rows read: %d ; the fields wanted %d (18 of class number 2, 16 of class number 3, -39, -47, -55) ; the same set %s' % (
        len(rec), len(want), set(rec) == set(want)))
    for d in want:
        if d not in rec:
            out.append('  %d: NO ROW OF THE RECORD READ' % d)
            continue
        A = stepA(d)
        n0, b, src = rec[d]
        good = A['n0'] == n0 and Fr(A['value']) == b
        ok &= good
        out.append('  %d: n0 %s, the value there %s, by %s ; the record %d, %s (%s) -- %s' % (
            d, A['n0'], A['value'], A['routes'], n0, b, src, 'EQUAL' if good else 'DIFFERS'))
    return ok, out, {}


def pair_index(d):
    """each reduced form of the routine's to its class pair's index in the routine's class_pairs (0 the principal)"""
    orb = FAM.class_pairs(d)
    idx = {}
    for i, (f, m) in enumerate(orb):
        a, b, c = f
        idx[f] = i
        idx[FAM.reduce_form(a, -b, c, d)] = i
    return orb, idx


def k3():
    import b718_classgroup as CG
    import b755_coeffs as B755
    import b720_predict as PR
    P3 = part3()
    F19 = sorted([d for d, r in P3.items() if r['mark'] == 'WHOLE' and r['h'] >= 4], key=lambda d: (P3[d]['h'], abs(d)))
    out, ok, sent, nsent = [], len(F19) == 19, 0, 0
    out.append('  the fields: %d of class number 4 to 7 marked WHOLE' % len(F19))
    for d in F19:
        A = stepA(d)
        n0 = A['n0']
        N = min(n0, 4000)
        orb, idx = pair_index(d)
        F, e, Tt, gok = CG.group(d)
        P = CG.primes_upto(N)
        pc = dict((p, CG.prime_class(d, p)) for p in P)
        rb = [B755.counts(f, d, N) for f, m in orb]
        rr = [FAM.rep_counts(f, N) for f, m in orb]
        bad = 0
        for n in range(1, N + 1):
            dist = CG.ideal_classes(d, n, P, Tt, e, pc)
            s = [0] * len(orb)
            for x, cnt in dist.items():
                s[idx[FAM.reduce_form(x[0], x[1], x[2], d)]] += cnt
            w1 = [Fr(m * rb[i][n], 2) for i, (f, m) in enumerate(orb)]
            w2 = [Fr(m * rr[i][n], 2) for i, (f, m) in enumerate(orb)]
            if not (s == w1 == w2):
                bad += 1
        good = bad == 0 and all(gok.values())
        ok &= good
        fs, TT, ee = FAM.class_group(d)
        gname = FAM.group_name(TT, ee)
        line = '  %d (h %d, %s): THE IDEALS OF EACH CLASS at n to %d, by ideal_classes, by the counts routine of b755 and by the routine: differing at %d ; the group`s axioms %s -- %s' % (
            d, P3[d]['h'], gname, N, bad, 'ALL HOLD' if all(gok.values()) else 'NOT ALL', 'EQUAL' if good else 'DIFFERS')
        if not gname.startswith('cyclic'):
            nsent += 1
            out.append(line + ' ; THE MODEL: NOT TAKEN WITH THE CAUSE: the class group not cyclic (tools/b720_predict.py :44)')
            continue
        if n0 > MODEL_CUT:
            nsent += 1
            out.append(line + ' ; THE MODEL: NOT TAKEN WITH THE CAUSE: n0 %d above the model`s cut %d (tools/b720_predict.py :34)' % (n0, MODEL_CUT))
            continue
        S = PR.setup(d)
        pr = PR.predict(S)
        sent += 1
        good = pr.get('n') == n0 and Fr(str(pr.get('b'))) == Fr(A['value'])
        ok &= good
        out.append(line + ' ; THE MODEL: n0 %s, the value there %s ; the routine %d, %s -- %s' % (pr.get('n'), pr.get('b'), n0, A['value'], 'EQUAL' if good else 'DIFFERS'))
    return ok, out, dict(sent=sent, nsent=nsent)


def least_primes(d, want, pred):
    orb = FAM.class_pairs(d)
    N = 4096
    while True:
        r0 = FAM.rep_counts(orb[0][0], N)
        ps = [p for p in FAM.primes_upto(N) if pred(FAM.kron(d, p)) and r0[p] == 0][:want]
        if len(ps) == want:
            return ps
        N *= 4


def k4():
    L = lists()
    out, ok = [], True
    for d in sorted(L[3], key=abs):
        p1, p2 = least_primes(d, 2, lambda k: k == 1)
        n0 = stepA(d)['n0']
        b1 = FAM.poly_at(d, p1)
        b2 = FAM.poly_at(d, p1 ** 3 * p2)
        g = b1 == {(1,): 2} and b2 == {(4,): -16, (3,): 24, (1,): -8} and p1 ** 3 * p2 < n0
        ok &= g
        out.append('  %d (h 3): p1 %d, p2 %d ; b_u(p1) = %s ; b_u(p1^3 p2) = %s ; p1^3 p2 = %d below n0 %d %s -- %s' % (
            d, p1, p2, FAM.show(b1), FAM.show(b2), p1 ** 3 * p2, n0, p1 ** 3 * p2 < n0, 'AS WRITTEN' if g else 'NOT AS WRITTEN'))
    for d in sorted(L[2], key=abs):
        q1, q2 = least_primes(d, 2, lambda k: k != -1)
        e1, e2 = (2 if FAM.kron(d, q1) == 1 else 1), (2 if FAM.kron(d, q2) == 1 else 1)
        n0 = stepA(d)['n0']
        b1, b2, b3 = FAM.poly_at(d, q1), FAM.poly_at(d, q1 * q2), FAM.poly_at(d, q1 * q1 * q2)
        g = (b1 == {(1,): e1} and b2 == {(0,): e1 * e2, (2,): -e1 * e2} and b3 == {(3,): e1 * e1 * e2, (1,): -e1 * e1 * e2}
             and q1 * q1 * q2 < n0)
        ok &= g
        out.append('  %d (h 2): q1 %d (e1 %d), q2 %d (e2 %d) ; b_u(q1) = %s ; b_u(q1 q2) = %s ; b_u(q1^2 q2) = %s ; q1^2 q2 = %d below n0 %d %s -- %s' % (
            d, q1, e1, q2, e2, FAM.show(b1), FAM.show(b2), FAM.show(b3), q1 * q1 * q2, n0, q1 * q1 * q2 < n0, 'AS WRITTEN' if g else 'NOT AS WRITTEN'))
    return ok, out, {}


def k5():
    from flint import fmpq
    import b711_coeffs as C11
    import b755_coeffs as B755
    out, ok = [], True
    for d in K5_FIELDS:
        A = stepA(d)
        n0 = A['n0']
        N = n0 - 1
        spf = C11.spf_table(N)
        orb, idx = pair_index(d)
        k = len(orb) - 1
        forms = FAM.reduced_forms(d)
        r = dict((f, B755.counts(f, d, N)) for f in forms)
        agree = und = neg = 0
        members = list(itertools.product(K5_WEIGHTS, repeat=k))
        bad = []
        for u in members:
            w = [Fr(1)] + list(u)
            b = [fmpq(0)] + [fmpq(0)] * N
            for f in forms:
                wf = w[idx[f]]
                if wf:
                    q = fmpq(wf.numerator, wf.denominator)
                    rf = r[f]
                    for n in range(1, N + 1):
                        if rf[n]:
                            b[n] += q * fmpq(rf[n], 2)
            c = C11.recursion(b, N, spf)
            first = None
            for n in range(2, N + 1):
                if not c[n]:
                    continue
                x = C11.value(c[n])
                if x < 0:
                    first = n
                    break
                if not x > 0:
                    und += 1
            hits = [n for P, n in A['polys'] if FAM.val(P, tuple(u)) < 0]    # ### least_negative_index_of's own reading, at the cached step (A)
            mine = min(hits) if hits else None
            neg += first is not None
            if first == mine:
                agree += 1
            else:
                bad.append('(%s): the recursion %s, the routine %s' % (', '.join(str(x) for x in u), first, mine))
        good = agree == len(members) and und == 0 and 0 < neg < len(members)
        ok &= good
        out.append('  %d: members %d (the weights 0, 1/2, 1, 3/2 at each of %d class pairs), read to n0 - 1 = %d ; the least negative index equal at %d ; members with a negative coefficient below n0 by the recursion %d, with none %d (not vacuous: both kinds met) ; signs undecided %d%s -- %s' % (
            d, len(members), k, N, agree, neg, len(members) - neg, und, (' ; ' + '; '.join(bad[:6])) if bad else '', 'EQUAL' if good else 'DIFFERS'))
    return ok, out, {}


def k6():
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        FAM.controls()
    got = [x for x in buf.getvalue().split(NL) if x.strip()]
    out, ok = ['  THE ROUTE controls, as printed:'] + ['    ' + x for x in got], True
    n0l = [x for x in got if x.startswith('n0 and its value at')]
    g = len(n0l) == 8 and all('EQUAL True' in x and x.endswith('BY PATTERNS AND BY COUNTING, EQUAL') for x in n0l)
    ok &= g
    out.append('  n0 and the value at eight fields beside the record`s, each EQUAL and by both routes: %s' % g)
    pr = [x for x in got if x.startswith('a field of the two written proofs')]
    g = len(pr) == 4 and all(x.endswith(': ' + TWO) for x in pr)
    ok &= g
    out.append('  the verdict at the four fields of the two written proofs, %s: %s' % (TWO, g))
    want = {('-15', '12'): NOSUM, ('-23', '24'): NOSUM, ('-84', '36'): NOSUM, ('-47', '48'): 'NOT DECIDED', ('-39', '40'): SUMS}
    for (dd, cut), w in sorted(want.items()):
        x = [y for y in got if y.startswith('a plant, the coefficients kept below %s at %s :' % (cut, dd))]
        g = len(x) == 1 and x[0].split(' : ', 1)[1].startswith(w)
        ok &= g
        out.append('  the plant below %s at %s: wanted %s -- %s' % (cut, dd, w, 'AS WANTED' if g else 'NOT AS WANTED'))
    x = [y for y in got if y.startswith('a plant, one polynomial of the counting route dropped at -23')]
    g = len(x) == 1 and x[0].endswith('EQUAL False')
    ok &= g
    out.append('  the plant, one polynomial of the counting route dropped at -23, the routes printed not equal: %s' % g)
    v = FAM.decide(-56, cut=135)['verdict']
    g = v.startswith(SUMS) and 'order 2' in v
    ok &= g
    out.append('  the call beside it, decide(-56, cut=135): %s -- %s' % (v, 'AS WANTED' if g else 'NOT AS WANTED'))
    return ok, out, {}


KS = {'K-1': k1, 'K-2': k2, 'K-3': k3, 'K-4': k4, 'K-5': k5, 'K-6': k6}


def controls(*a):
    if 'bank' in a:
        return controls_bank()
    for k in a:
        if k not in KS:
            sys.exit('### %s IS NO CONTROL OF (17)(c)' % k)
    for k in a:
        t0 = time.time()
        try:
            ok, lines, extra = KS[k]()
        except Exception as ex:
            ok, lines, extra = False, ['  THE CONTROL RAISED: %s: %s' % (type(ex).__name__, ex)], {}
        row = dict(k=k, at=utc(), ok=bool(ok), lines=lines, extra=extra, seconds=round(time.time() - t0, 1))
        _append('b868_controls_parts.jsonl', json.dumps(row, sort_keys=True))
        print('## %s -- %s (%.1f s)' % (k, 'AS WANTED' if ok else 'FAILED', time.time() - t0))
        print(NL.join(lines))


def controls_bank():
    rows = {}
    for ln in (rd('b868_controls_parts.jsonl') or '').split(NL):
        if ln.strip():
            r = json.loads(ln)
            rows[r['k']] = r
    miss = [k for k in CONTROLS if k not in rows]
    if miss:
        sys.exit('### NOT EACH CONTROL RUN: %s -- NOTHING WRITTEN' % ', '.join(miss))
    word = dict((k, 'AS WANTED' if rows[k]['ok'] else 'FAILED') for k in CONTROLS)
    x3 = rows['K-3']['extra']
    foot = LL.FOOT_CONTROLS.format(k1=word['K-1'], k2=word['K-2'], k3=word['K-3'], sent=x3.get('sent', 0), nsent=x3.get('nsent', 0),
                                   k4=word['K-4'], k5=word['K-5'], k6=word['K-6'])
    assert len(re.findall(LL.RX_CONTROLS, foot)) == 1
    L = ['%s -- (R478)(17)(c): THE CONTROLS K-1 TO K-6, EACH BEFORE A DATUM OF THE FOUR SETS (tools/b868_fields.py, %s)' % (ACT, utc()), '',
         '### each control`s last run, from data/b868_controls_parts.jsonl; the routine called by import as committed; the record`s tools imported',
         '### unedited and called as they stand; no value of a function printed (K-5`s signs read from b711`s recursion, no figure of them shown).', '']
    for k in CONTROLS:
        r = rows[k]
        L += ['## %s -- %s (run at %s, %s s)' % (k, word[k], r['at'], r['seconds'])] + r['lines'] + ['']
    L.append(foot)
    print(NL.join(L))
    _put('b868_controls.txt', NL.join(L) + NL)


# ### the control of the forecast ((17)(d)) ##################################################################################

def compare(r, p):
    """a row beside part 3's figures: EQUAL or the difference"""
    diff = []
    if r.get('n0') != p['n0']:
        diff.append('n0 %s, part 3 %d' % (r.get('n0'), p['n0']))
    if r.get('value') is None or Fr(r['value']) != p['value']:
        diff.append('the value %s, part 3 %s' % (r.get('value'), p['value']))
    if sums_of(r) != p['sums']:
        diff.append('the sums %s, part 3 %s' % (sums_s(sums_of(r)), sums_s(p['sums'])))
    return 'EQUAL' if not diff else 'DIFFERS: ' + ' ; '.join(diff)


def forecast(*a):
    budget = int(a[0]) if a else 480
    P3 = part3()
    W = sorted([d for d, r in P3.items() if r['mark'] == 'WHOLE'], key=lambda d: (P3[d]['h'], abs(d)))
    if not compute([(d, P3[d]['h']) for d in W], budget, 'THE CONTROL OF THE FORECAST, THE 53 FIELDS MARKED WHOLE'):
        return
    U = units()
    L = ['%s -- (R478)(17)(d): THE CONTROL OF THE FORECAST AT THE 53 FIELDS PART 3 MARKS WHOLE (tools/b868_fields.py, %s)' % (ACT, utc()), '',
         '### each field: the routine`s row (the unit files), the routes of step (A) that ran, its verdict, n0, the value there and each sum',
         '### over a subgroup with its least negative index, set beside part 3`s; then beside [P](5).', '']
    k = rr = 0
    for d in W:
        r, p = U[d], P3[d]
        cmp_ = compare(r, p)
        routes_eq = r.get('routes', '').endswith('EQUAL') and not r.get('routes', '').endswith('NOT EQUAL')
        rr += routes_eq
        good = r.get('verdict') == TWO and cmp_ == 'EQUAL'
        k += good
        L.append('  %d (h %d, %s): %s ; n0 %s = %s ; the value %s ; the sums %s ; the verdict %s ; beside part 3 %s -- %s' % (
            d, p['h'], r.get('group'), r.get('routes'), r.get('n0'), fac_s(r.get('n0_factorisation', [])), r.get('value'),
            sums_s(sums_of(r)), r.get('verdict'), cmp_, 'AS [P](5)' if good else 'NOT AS [P](5)'))
    verdict = 'AS WANTED' if k == len(W) == 53 else 'OUTSIDE'
    foot = LL.FOOT_FORECAST.format(n=len(W), k=k, r=rr, verdict=verdict)
    assert len(re.findall(LL.RX_FORECAST, foot)) == 1
    L += ['', foot]
    print(NL.join(L[-6:]))
    _put('b868_control_fields.txt', NL.join(L) + NL)


# ### the four sets ((17)(e)) ################################################################################################

def gate_sets():
    c = rd('b868_controls.txt')
    m = re.findall(LL.RX_CONTROLS, c or '')
    if len(m) != 1:
        return 'data/b868_controls.txt not written or its foot not found once'
    w = m[0]
    if any(x != 'AS WANTED' for x in (w[0], w[1], w[2], w[5], w[6], w[7])):
        return 'A CONTROL OF THE TOOL FAILED ((11) tool_control_failed=four_sets_not_run)'
    if not re.findall(LL.RX_FORECAST, rd('b868_control_fields.txt') or ''):
        return 'the control of the forecast not banked'
    return None


def sets(*a):
    budget = int(a[0]) if a else 480
    why = gate_sets()
    if why:
        sys.exit('### THE FOUR SETS NOT RUN: %s' % why)
    P3 = part3()
    S = the_sets(lists(), P3)
    order = [(d, int(s[2])) for s in LL.SETS for d in S[s]]
    if not compute(order, budget, 'THE FOUR SETS, 142 FIELDS'):
        return
    U = units()
    L = ['%s -- (R478)(17)(e): THE FOUR SETS T-4 TO T-7, 142 FIELDS, IN INCREASING SIZE OF THE DISCRIMINANT WITHIN EACH SET (tools/b868_fields.py, %s)' % (ACT, utc()), '',
         '### one line a field from its row in the unit files: the discriminant ; the class group ; the routes of step (A) that ran ; n0 with its',
         '### factorisation and the value there ; the least prime of each class pair, split or ramified ; each sum over a subgroup with its order',
         '### and its least negative index ; the count of polynomials ; the radius of (C), the half-width of (D), the boxes of (E) ; the verdict;',
         '### at T-4, beside part 3`s figures. Beside, scored by nothing: the largest of the sums` least negative indices as a fraction of n0.', '']
    feet = []
    for s in LL.SETS:
        L.append('## THE SET %s' % s)
        cnt = dict(a=0, b=0, c=0, d=0)
        other, undec, miss, vals = [], [], [], set()
        o32n = o32m = 0
        for d in S[s]:
            r = U[d]
            v = r.get('verdict', '')
            kd = kind(v)
            cnt[kd] += 1
            if kd in ('b', 'c') or v.startswith(SUMNEG):
                other.append(d)
            if kd == 'd' and not v.startswith(SUMNEG):
                undec.append(d)
            elif kd == 'd':
                undec.append(d)
            if r.get('value') is not None:
                vals.add(Fr(r['value']))
            ss = sums_of(r)
            lp = '; '.join('pair %s: %s %s' % (i, x[0], x[1]) for i, x in sorted(r.get('least_prime_of_each_class_pair', {}).items(), key=lambda t: int(t[0])))
            side = ''
            if s == 'T-4':
                c_ = compare(r, P3[d]) if d in P3 else 'NO ROW OF PART 3'
                if c_ != 'EQUAL':
                    miss.append(d)
                side = ' ; beside part 3 %s' % c_
            idxs = [i for _o, i in ss if i is not None]
            frac = (' ; the largest sum`s index over n0 %s' % Fr(max(idxs), r['n0'])) if idxs and r.get('n0') else ''
            o2 = [i for o, i in ss if o == 2 and i is not None]
            o3 = [i for o, i in ss if o == 3 and i is not None]
            if o2 and o3:
                o32m += 1
                o32n += min(o3) < min(o2)
            L.append('  %d ; %s ; %s ; n0 %s = %s, the value %s ; %s ; the sums %s ; polynomials %s ; R %s, r %s, boxes %s ; %s%s%s%s' % (
                d, r.get('group'), r.get('routes'), r.get('n0'), fac_s(r.get('n0_factorisation', [])), r.get('value'), lp or 'no prime',
                sums_s(ss), r.get('polynomials'), r.get('R'), r.get('r'), r.get('boxes'), v, (' ; THE ERROR ' + r['error']) if r.get('error') else '',
                side, frac))
        lst = lambda x: ', '.join(str(y) for y in x) if x else 'NONE'
        vs = ', '.join(str(x) for x in sorted(vals, reverse=True)) or 'NONE'
        foot = LL.FOOT_SET.format(s=s, n=len(S[s]), a=cnt['a'], b=cnt['b'], c=cnt['c'], d=cnt['d'], other=lst(other), undec=lst(undec),
                                  miss=lst(miss), vals=vs, o32=('%d OF %d' % (o32n, o32m)) if o32m else 'NONE')
        assert len(re.findall(LL.rx_set(s), foot)) == 1, foot
        feet.append(foot)
        L += ['', foot, '']
    print(NL.join(feet))
    _put('b868_fields.txt', NL.join(L) + NL)


# ### the score ((17)(f)) ####################################################################################################

LABELS = ('THE FIVE HELD:', 'ONE OR MORE OF (S-4) TO (S-7) REFUTED AND (S-G) HELD:', '(S-G) REFUTED:', 'ONE OR MORE NOT DECIDED AND NONE REFUTED:',
          'THE CONTROL OUTSIDE:', 'A CONTROL OF THE TOOL FAILED, OR SEEN BEFORE THE REGISTRATION:')


def cut_sentences():
    reg = rd('b868_registrations.txt').split(NL)
    p11 = [x for x in reg if x.startswith('[P](11) THE SENTENCE FOR EACH OUTCOME.')]
    p4 = [x for x in reg if x.startswith('[P](4) THE FALSIFIER')]
    assert len(p11) == 1 and len(p4) == 1
    t = p11[0]
    at = []
    for lab in LABELS:
        assert t.count(lab) == 1, lab
        at.append(t.index(lab))
    assert at == sorted(at)
    cuts = {}
    for i, lab in enumerate(LABELS):
        end = at[i + 1] if i + 1 < len(at) else len(t)
        cuts[lab] = t[at[i]:end].strip()
        assert cuts[lab] in t
    return cuts, p4[0]


def score(*a):
    fb = rd('b868_fields.txt')
    cb = rd('b868_control_fields.txt')
    kb = rd('b868_controls.txt')
    cuts, p4 = cut_sentences()
    U = units()
    P3 = part3()
    L = lists()
    S = the_sets(L, P3)
    cm = re.findall(LL.RX_CONTROLS, kb or '')
    failed = not cm or any(x != 'AS WANTED' for x in (cm[0][0], cm[0][1], cm[0][2], cm[0][5], cm[0][6], cm[0][7]))
    fm = re.findall(LL.RX_FORECAST, cb or '')
    outside = not fm or fm[0][3] != 'AS WANTED'
    st = dict((s, re.findall(LL.rx_set(s), fb or '')) for s in LL.SETS)
    if failed:
        word = dict((x, 'NOT RUN, A CONTROL OF THE TOOL FAILED') for x in LL.STATEMENTS)
        outcome = cuts[LABELS[5]]
    elif outside or not all(len(v) == 1 for v in st.values()):
        word = dict((x, 'NOT SCORED, THE CONTROL OF THE FORECAST OUTSIDE' if outside else 'NOT SCORED, THE SETS NOT BANKED') for x in LL.STATEMENTS)
        outcome = cuts[LABELS[4]]
    else:
        word = {}
        for x, s in zip(LL.STATEMENTS[:4], LL.SETS):
            r = [U[d] for d in S[s]]
            other = [d for d in S[s] if kind(U[d].get('verdict')) in ('b', 'c') or U[d].get('verdict', '').startswith(SUMNEG)]
            undec = [d for d in S[s] if kind(U[d].get('verdict')) == 'd' and not U[d].get('verdict', '').startswith(SUMNEG)]
            miss = st[s][0][7]
            if s == 'T-4' and miss != 'NONE':
                word[x] = 'NOT SCORED, FIGURES OF PART 3 NOT RETURNED AT %s' % miss
            elif other:
                word[x] = 'REFUTED'
            elif undec:
                word[x] = 'NOT DECIDED AT %s' % ', '.join(str(d) for d in undec)
            else:
                word[x] = 'HELD' if all(kind(y.get('verdict')) == 'a' for y in r) else 'NOT DECIDED'
        allf = [d for s in LL.SETS for d in S[s]]
        nosum = [d for d in allf if kind(U[d].get('verdict')) == 'c']
        ok_g = [d for d in allf if kind(U[d].get('verdict')) in ('a', 'b')]
        if nosum:
            word['S-G'] = 'REFUTED'
        elif len(ok_g) == len(allf):
            word['S-G'] = 'HELD'
        else:
            word['S-G'] = 'NOT DECIDED AT %s' % ', '.join(str(d) for d in allf if d not in ok_g)
        ws = [word[x] for x in LL.STATEMENTS]
        if word['S-G'] == 'REFUTED':
            outcome = cuts[LABELS[2]]
        elif 'REFUTED' in ws:
            outcome = cuts[LABELS[1]]
        elif any(w.startswith('NOT DECIDED') for w in ws):
            outcome = cuts[LABELS[3]]
        elif all(w == 'HELD' for w in ws):
            outcome = cuts[LABELS[0]]
        else:
            outcome = cuts[LABELS[4]]
    W = dict((d, U.get(d)) for d, r in P3.items() if r['mark'] == 'WHOLE')
    byc = {}
    for h in range(2, 8):
        fields = list(L[h])
        n_two = sum(1 for d in fields if (U.get(d) or {}).get('verdict') == TWO)
        byc[h] = '%d OF %d' % (n_two, len(fields))
    bc = LL.FOOT_BYCLASS.format(c2=byc[2], c3=byc[3], c4=byc[4], c5=byc[5], c6=byc[6], c7=byc[7])
    assert len(re.findall(LL.RX_BYCLASS, bc)) == 1
    foot = LL.FOOT_SCORE.format(s4=word['S-4'], s5=word['S-5'], s6=word['S-6'], s7=word['S-7'], sg=word['S-G'], outcome=outcome)
    m = re.findall(LL.RX_SCORE, foot)
    assert len(m) == 1 and m[0][5] == outcome, foot
    out = ['%s -- (R478)(17)(f): THE SCORE BY BLOCK [P] AS BANKED, EACH STATEMENT ALONE AND THEN THE OUTCOME (tools/b868_fields.py, %s)' % (ACT, utc()), '',
           '### the rule of [P](4), cut from data/b868_registrations.txt and not typed again:', '  ' + p4, '',
           '### the controls (data/b868_controls.txt): %s ; the control of the forecast (data/b868_control_fields.txt): %s' % (
               'EACH AS WANTED' if not failed else 'A CONTROL FAILED', fm[0][3] if fm else 'NOT BANKED'), '']
    for x, s in zip(LL.STATEMENTS[:4], LL.SETS):
        f = st[s][0] if len(st[s]) == 1 else None
        out.append('  (%s) at the %d fields of %s: %s' % (x, len(S[s]), s, ('the two and no other %s ; the two and sums %s ; a member that is no sum %s ; not decided %s ; another member at %s ; not decided at %s' % (
            f[1], f[2], f[3], f[4], f[5], f[6])) if f else 'THE SET NOT BANKED') + ' -- ' + word[x])
    out.append('  (S-G) at the 142 fields of the four sets -- ' + word['S-G'])
    out += ['', '### the two members alone, by class number, the 53 controls and the 142 of the test together (the unit files):', bc, '',
            '### the outcome`s sentence, cut from [P](11) as banked:', foot]
    print(NL.join(out))
    _put('b868_scores.txt', NL.join(out) + NL)


def main(argv):
    if not argv or argv[0] not in ('dry', 'search', 'controls', 'forecast', 'sets', 'score'):
        sys.exit(__doc__)
    return globals()[argv[0]](*argv[1:])


if __name__ == '__main__':
    main(sys.argv[1:])
