# -*- coding: utf-8 -*-
"""b866_members.py -- (R476)(17)(b) to (f): THE LEAST NEGATIVE COEFFICIENT OF -F'/F ACROSS THE MEMBERS OF THE FAMILY zeta_K + t L(s, psi).

Written for b866 after the registration's commit 083cf682 (relay main read back at 2ca0adfd, 02:21:00Z), and committed before its run.
At a field of discriminant D, Q0 = x^2 + xy + ((1 - D)/4) y^2 is the principal form (b755's `principal`), Q1 the first reduced form of
another class in sorted order (b718's `reduced_forms`), r0(n), r1(n) their counts of representations of n by the counts routine of
tools/b755_coeffs.py (`counts`, b716's enumeration with its box set by the discriminant), called as it stands.
THE MEMBER AT t (t rational, t != -1): f_t(n) = ((1 + t) r0(n) + (2 - t) r1(n)) / (2 (1 + t)), so that f_t(1) = 1; t = 0 is zeta_K and
t = 2 is the zeta function of Q0, halved (b755's b = r/2). THE FAR MEMBER: (r0(n) - r1(n))/2, which is L(s, psi).
THE COEFFICIENTS c_t(n) of -F'/F by tools/b711_coeffs.py's `recursion`, called as it stands: it takes its b as fmpq rationals (:70 to
:91), so no recursion is written here. c_t(n) is zero where its vector is empty (the logarithms of distinct primes independent over the
rationals); otherwise its sign is read as tools/b755_coeffs.py reads it (:165 to :178): b711's `value` as a ball, negative where x < 0,
undecided where not x > 0; the ball precision is set to PREC bits and printed. THE LEAST NEGATIVE INDEX: the least n >= 2 with c_t(n) < 0.
THE GRID G (17)(b): k/1000 for k in -999..4000, k != 0; -1 - k/100 for k in 1..400; the whole numbers 5..100 and -6..-100; the far member:
5591 members, t = 2 among them (k = 2000).
THE BOUND (17)(b): t = 2 and t = 0 read to 3000; every other member to n0 (the index of t = 2), included, and a member with no negative
coefficient to there read on to 3000. THE STAGES: a member is read first to min(60, n0), then to n0, then to 3000, each stage stopping
at its first negative; a stage reads the same recursion to a larger N, so the index found is the least to the bound read.
THE UNIT FILES data/b866_units_m<|D|>.jsonl, a member a row (its t, its least negative index or none, that coefficient's vector, the
bound read, the signs undecided): read before a member is computed, so that no member is computed twice ((R476)(2)(ig)).
WRITES: data/b866_* names alone, through `_put` and `_append`, which refuse any other name. No process is run and nothing leaves this
machine; the tool's own git blob digest is printed in each bank, read from its bytes, for the seat to set beside the commit.

  search   the syntax-tree tally of this file ((17)(b)), its own `search` routine set aside, with a planted control -> data/b866_members_search.txt
  dry      every route's machinery at -23 to n = 60 on nine members, nothing written but data/b866_members_dry.txt
  controls (K-1) to (K-5) of (17)(c) -> data/b866_controls.txt
  control  (17)(d): -23 over G, the control of the forecast [P](5) -> data/b866_control_field.txt
  fields   (17)(e): -31, -59, -83, -107 over G -> data/b866_fields.txt (refused before the control field is banked)
  score    (17)(f): by block [P] as banked, its sentences cut from data/b866_registrations.txt -> data/b866_scores.txt

  python -X utf8 -I -u tools/b866_members.py search|dry|controls|control|fields|score
"""
import ast
import ctypes
import hashlib
import io
import json
import os
import re
import sys
import time

T = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(T)
D = os.path.join(ROOT, 'data')
sys.path.insert(0, T)
NL = '\n'
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

import flint                          # noqa: E402
from flint import fmpq                # noqa: E402
import b711_coeffs as C11             # noqa: E402  ### b711's spf_table, factor, recursion, value, show, unedited
import b716_genus_control as G        # noqa: E402  ### b716's kronecker, unedited
import b718_classgroup as CG          # noqa: E402  ### b718's reduced_forms, kron, primes_upto, unedited
import b755_coeffs as B755            # noqa: E402  ### b755's counts and principal, unedited
import b866_ledgerlines as LL         # noqa: E402  ### the feet's forms, one source with the ledger-lines tool and the close

ACT = 'b866'
SELF = os.path.abspath(__file__)
PREC = 128
flint.ctx.prec = PREC
TOP = 3000
FIRST = 60
HOLD_MB = 2560
CONTROL_D = -23
FIELDS = (-31, -59, -83, -107)
FIVE = (CONTROL_D,) + FIELDS
PAUSE_AT = '2026-12-30T04:34:14Z'     # ### the hour the close must begin (data/b866_price.txt): a run not ended by it pauses ((3)(c))
WALK = 'b755_walk.txt'
REG = 'b866_registrations.txt'
K3_23 = (48, '(-8) log 2 + (-2) log 3')


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


class _MS(ctypes.Structure):
    _fields_ = [('dwLength', ctypes.c_ulong), ('dwMemoryLoad', ctypes.c_ulong), ('ullTotalPhys', ctypes.c_ulonglong),
                ('ullAvailPhys', ctypes.c_ulonglong), ('ullTotalPageFile', ctypes.c_ulonglong), ('ullAvailPageFile', ctypes.c_ulonglong),
                ('ullTotalVirtual', ctypes.c_ulonglong), ('ullAvailVirtual', ctypes.c_ulonglong), ('ullAvailExtendedVirtual', ctypes.c_ulonglong)]


def free_or_exit(what):
    m = _MS()
    m.dwLength = ctypes.sizeof(_MS)
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
    mb = m.ullAvailPhys // 2 ** 20
    print('### FREE MEMORY BEFORE %s: %d MB (the hold %d MB) -- %s' % (what, mb, HOLD_MB, 'MET' if mb >= HOLD_MB else 'NOT MET, NOTHING RUN'))
    if mb < HOLD_MB:
        sys.exit(1)
    return mb


def blob():
    """this file's git blob digest, from its bytes as git would store them (line ends as committed, LF)"""
    b = open(SELF, 'rb').read().replace(b'\r\n', b'\n')
    return hashlib.sha1(b'blob %d\x00' % len(b) + b).hexdigest()[:8]


def rd(name):
    p = os.path.join(D, name)
    return io.open(p, encoding='utf-8').read().replace('\r', '') if os.path.isfile(p) else None


def _name_ok(name):
    if not (name.startswith(ACT + '_') and os.sep not in name and '/' not in name and '..' not in name):
        sys.exit('### A WRITE OUTSIDE THE ACT`S NAMES REFUSED: %r' % name)
    return os.path.join(D, name)


def _put(name, text):
    p = _name_ok(name)
    with open(p + '.tmp', 'wb') as fh:
        fh.write(text.encode('utf-8'))
    os.replace(p + '.tmp', p)


def _append(name, lines):
    p = _name_ok(name)
    with open(p, 'ab') as fh:
        fh.write(''.join(l + NL for l in lines).encode('utf-8'))


# ### THE OBJECTS ###########################################################################################################

def grid():
    """G of (17)(b), each member (key, t) with t an fmpq or None for the far member, in the order of t, the far member last"""
    ts = [fmpq(k, 1000) for k in range(-999, 4001) if k != 0]
    ts += [fmpq(-1) - fmpq(k, 100) for k in range(1, 401)]
    ts += [fmpq(k) for k in range(5, 101)] + [fmpq(-k) for k in range(6, 101)]
    ts.sort()
    return [(str(t), t) for t in ts] + [('far', None)]


def fac_s(n, spf):
    return ' . '.join(('%d^%d' % (p, k)) if k > 1 else '%d' % p for p, k in sorted(C11.factor(n, spf).items()))


class Field(object):
    def __init__(self, D_, N, spf):
        forms = sorted(CG.reduced_forms(D_))
        q0 = B755.principal(D_)
        if len(forms) != 3 or q0 not in forms:
            sys.exit('### %d: reduced forms %s, the principal %s -- NOT THREE WITH THE PRINCIPAL AMONG THEM, NOTHING RUN' % (D_, forms, q0))
        self.D, self.N, self.forms, self.q0 = D_, N, forms, q0
        self.q1 = [f for f in forms if f != q0][0]
        self.r0 = B755.counts(q0, D_, N)
        self.r1 = B755.counts(self.q1, D_, N)
        self.three = []
        for p in CG.primes_upto(N):
            if CG.kron(D_, p) == 1 and self.r0[p] == 0:
                self.three.append(p)
                if len(self.three) == 3:
                    break

    def b(self, t, r0=None):
        """the member's coefficients b[0..N] as fmpq; t None the far member; r0 given in place of the principal form's (the plant of (K-4))"""
        r0 = self.r0 if r0 is None else r0
        r1 = self.r1
        if t is None:
            return [fmpq(0)] + [fmpq(r0[n] - r1[n], 2) for n in range(1, self.N + 1)]
        a, c, d = 1 + t, 2 - t, 2 * (1 + t)
        return [fmpq(0)] + [(a * r0[n] + c * r1[n]) / d for n in range(1, self.N + 1)]


def scan(b, N, spf, start=2):
    """b711's recursion to N; from start, the first n with c(n) < 0 (b755's reading), the signs undecided before it: (n or None, vector, und, c)"""
    c = C11.recursion(b, N, spf)
    und = 0
    for n in range(2, N + 1):
        if not c[n]:
            continue
        x = C11.value(c[n])
        if x < 0:
            return n, c[n], und if n >= start else 0, c
        if not x > 0 and n >= start:
            und += 1
    return None, None, und, c


def read_member(F, t, n0, spf):
    """the staged read of (17)(b): min(60, n0), n0, then 3000; returns the unit row"""
    b = F.b(t)
    stages = sorted(set([min(FIRST, n0), n0, TOP]))
    und, lo = 0, 2
    for N in stages:
        n, v, u, _c = scan(b, N, spf, lo)
        und += u
        if n is not None:
            return dict(n=n, vec=dict((str(p), str(q)) for p, q in sorted(v.items())), bound=N, und=und)
        lo = N + 1
    return dict(n=None, vec=None, bound=TOP, und=und)


def vec_s(vec):
    return ' + '.join('(%s) log %s' % (q, p) for p, q in sorted(vec.items(), key=lambda x: int(x[0]))) if vec else '0'


def walk_rows():
    """b755's walk: {D: (n0, c(n0) as b711 shows it)} from each field's row, the ball after it not read"""
    t = rd(WALK)
    out, cur = {}, None
    for l in t.split(NL):
        m = re.match(r'^## D = (-\d+),', l)
        if m:
            cur = int(m.group(1))
            continue
        m = re.match(r'^  THE LEAST n WITH c\(n\) < 0: n0 = (\d+) = [^;]+ ; c\(n0\) = (.+?) = \[', l)
        if m and cur is not None and cur not in out:
            out[cur] = (int(m.group(1)), m.group(2))
    return out


# ### search ##################################################################################################################

def search(*a):
    """the syntax-tree tally of this file, this routine's own body set aside ((R476)(2)(if)), with a planted control"""
    NET = ('socket', 'urllib', 'http', 'requests', 'ftplib', 'smtplib', 'ssl', 'asyncio', 'xmlrpc', 'webbrowser', 'telnetlib', 'poplib', 'imaplib')
    PROC = ('subprocess', 'system', 'popen', 'Popen', 'spawnl', 'spawnv', 'execv', 'execl', 'startfile', 'check_output', 'call', 'run')
    REMOTE = ('http', '://', 'zenodo', 'remote', 'url', 'push', 'origin', 'github')
    WRITERS = ('_put', '_append', '_name_ok')

    def tally(src, skip):
        tree = ast.parse(src)
        skipped = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef) and node.name in skip:
                for x in ast.walk(node):
                    skipped.add(id(x))
        inside = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef) and node.name in WRITERS:
                for x in ast.walk(node):
                    inside.add(id(x))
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
                    if nm.split('.')[0] == 'subprocess':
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

    src = open(SELF, encoding='utf-8').read()
    net, proc, remote, wout, hits = tally(src, ('search',))
    plant = ('import socket\nimport subprocess\ndef f():\n    subprocess.run(["x"])\n    u = "https://zenodo.org"\n'
             '    open("x.txt", "w").write("y")\n    os.remove("z")\n')
    pn, pp, pr, pw, _ph = tally(plant, ())
    plant_ok = pn >= 1 and pp >= 1 and pr >= 1 and pw >= 2
    ok = (net, proc, remote, wout) == (0, 0, 0, 0) and plant_ok
    L = ['%s -- (R476)(2)(if), (17)(b): THE SEARCH OF THE MEMBERS TOOL BY ITS SYNTAX TREE (tools/b866_members.py, blob %s, %s)' % (ACT, blob(), utc()), '',
         '### the tally walks the tree of this file and sets aside the body of its own routine `search` (data/b865_defects.txt (e)); it counts',
         '### imports of a network module, calls that start a process, string constants naming a remote, the archive or a link, and opens for',
         '### writing or file moves outside the writers `_put`, `_append` and `_name_ok`, which refuse any name but the act`s own.',
         '### THE PLANTED CONTROL: a source with one network import, one process call, one link to the archive, one open for writing and one',
         '### remove, tallied by the same routine: NETWORK %d ; A PROCESS %d ; A REMOTE %d ; A WRITE %d -- %s' % (
             pn, pp, pr, pw, 'EACH FOUND, AS WANTED' if plant_ok else '### NOT AS WANTED'),
         '### THE HITS IN THIS FILE: ' + ('; '.join('%s :%d %s' % h for h in hits) if hits else 'NONE'), '',
         LL.FOOT_SEARCH.format(net=net, proc=proc, remote=remote, wout=wout, verdict='AS WANTED' if ok else 'NOT AS WANTED')]
    print(NL.join(L))
    if 'dry' in a:
        return
    _put('%s_members_search.txt' % ACT, NL.join(L) + NL)
    print('written data/%s_members_search.txt' % ACT)


# ### the controls ###########################################################################################################

def prime_power(n, spf):
    return len(C11.factor(n, spf)) == 1


def k2(F, spf, plant=False):
    """(K-2) at one field to TOP: (r0 + 2 r1)/2 against the divisor sum of the character; t = 0 with no negative coefficient and zero off
    the prime powers; plant: r1 in the place of r0"""
    r0 = F.r1 if plant else F.r0
    b = F.b(fmpq(0), r0=r0)
    dsum = [0] * (F.N + 1)
    for d in range(1, F.N + 1):
        x = G.kronecker(F.D, d)
        if x:
            for m in range(d, F.N + 1, d):
                dsum[m] += x
    bad_id = [n for n in range(1, F.N + 1) if b[n] != dsum[n]]
    c = C11.recursion(b, F.N, spf)
    neg, und, off = [], 0, []
    for n in range(2, F.N + 1):
        if not c[n]:
            continue
        if not prime_power(n, spf):
            off.append(n)
        x = C11.value(c[n])
        if x < 0:
            neg.append(n)
        elif not x > 0:
            und += 1
    ok = not bad_id and not neg and not off and und == 0
    return dict(ok=ok, bad_id=len(bad_id), first_bad=bad_id[:5], neg=len(neg), first_neg=neg[:5], off=len(off), first_off=off[:5], und=und)


def k3(F, spf, want):
    """(K-3) the member at t = 2 to TOP: its least negative index and the coefficient there beside the walk's row; at -23 also c(2), c(3),
    c(24) zero; and its b equal to b755's b = r0/2 at every n"""
    b = F.b(fmpq(2))
    same_b = all(b[n] == fmpq(F.r0[n], 2) for n in range(1, F.N + 1))
    n, v, und, c = scan(b, F.N, spf)
    shown = C11.show(v) if v is not None else 'NONE'
    out = dict(n=n, shown=shown, want=want, und=und, same_b=same_b, ok=same_b and n == want[0] and shown == want[1] and und == 0)
    if F.D == CONTROL_D:
        z = dict((k, C11.show(c[k])) for k in (2, 3, 24))
        out['zeros'] = z
        out['ok'] = out['ok'] and all(x == '0' for x in z.values())
        out['c6'] = C11.show(c[6])
    return out, c


def controls(*a):
    free_or_exit('THE CONTROLS (K-1) TO (K-5) TO n = %d' % TOP)
    t0 = time.time()
    spf = C11.spf_table(TOP)
    one = [fmpq(0)] + [fmpq(1)] * TOP
    cz = C11.recursion(one, TOP, spf)
    bad1 = [n for n in range(2, TOP + 1) if cz[n] != ({next(iter(C11.factor(n, spf))): fmpq(1)} if prime_power(n, spf) else {})]
    W = walk_rows()
    L = ['%s -- (R476)(17)(c): THE CONTROLS (K-1) TO (K-5), EACH BEFORE A DATUM OF THE FOUR FIELDS (tools/b866_members.py, blob %s, %s)' % (ACT, blob(), utc()), '',
         '### ball precision %d bits ; to n = %d ; the walk`s rows read from data/%s, each field`s line THE LEAST n WITH c(n) < 0' % (PREC, TOP, WALK),
         '(K-1) the series with every coefficient 1 returns von Mangoldt`s function at every n <= %d: mismatches %d %s -- %s' % (
             TOP, len(bad1), bad1[:5], 'AS WANTED' if not bad1 else 'FAILED')]
    ok2, ok3, k5 = True, True, None
    for D_ in FIVE:
        F = Field(D_, TOP, spf)
        r2 = k2(F, spf)
        ok2 = ok2 and r2['ok']
        want = K3_23 if D_ == CONTROL_D else W.get(D_, (None, None))
        r3, c = k3(F, spf, want)
        ok3 = ok3 and r3['ok']
        L.append('  %d: Q0 %s, Q1 %s ; the three primes %s' % (D_, B755.form_s(F.q0), B755.form_s(F.q1), ', '.join(str(p) for p in F.three)))
        L.append('  (K-2) %d: (r0 + 2 r1)/2 against the divisor sum of the character, mismatches %d %s ; t = 0: negative coefficients %d %s, '
                 'nonzero off the prime powers %d %s, signs undecided %d -- %s' % (
                     D_, r2['bad_id'], r2['first_bad'], r2['neg'], r2['first_neg'], r2['off'], r2['first_off'], r2['und'],
                     'AS WANTED' if r2['ok'] else 'FAILED'))
        L.append('  (K-3) %d: t = 2, its b equal to b755`s r0/2 at every n %s ; the least negative index %s, c = %s ; the walk`s %s, %s ; signs '
                 'undecided below it %d%s -- %s' % (
                     D_, r3['same_b'], r3['n'], r3['shown'], want[0], want[1], r3['und'],
                     (' ; c(2) %s, c(3) %s, c(24) %s' % (r3['zeros'][2], r3['zeros'][3], r3['zeros'][24])) if 'zeros' in r3 else '',
                     'AS WANTED' if r3['ok'] else 'FAILED'))
        if D_ == CONTROL_D:
            k5 = r3['c6']
            r4 = k2(F, spf, plant=True)
            ok4 = not r4['ok']
            L.append('  (K-4) %d: the plant, r1 in the place of r0: (K-2) reads identity mismatches %d, negatives %d, off the prime powers %d -- %s' % (
                D_, r4['bad_id'], r4['neg'], r4['off'], 'FAILS, AS WANTED' if ok4 else 'HOLDS -- FAILED'))
    ok5 = k5 == '(2) log 2 + (2) log 3'
    L.append('(K-5) -23, t = 2: c(6) = %s, the control paper`s 2 log 6 -- %s' % (k5, 'AS WANTED' if ok5 else 'FAILED'))
    L += ['', '### %d s' % int(time.time() - t0), '']
    w = lambda x: 'AS WANTED' if x else 'FAILED'
    L.append(LL.FOOT_CONTROLS.format(k1=w(not bad1), k2=w(ok2), k3=w(ok3), k4=w(ok4), k5=w(ok5)))
    print(NL.join(L))
    if 'dry' in a:
        return
    _put('%s_controls.txt' % ACT, NL.join(L) + NL)
    print('written data/%s_controls.txt' % ACT)


def controls_ok():
    t = rd('%s_controls.txt' % ACT)
    m = re.findall(LL.RX_CONTROLS, t or '')
    return len(m) == 1 and all(x == 'AS WANTED' for x in m[0]), m


# ### the reads over G #######################################################################################################

def units(D_):
    name = '%s_units_m%d.jsonl' % (ACT, -D_)
    t = rd(name)
    rows = {}
    for l in (t or '').split(NL):
        if l.strip():
            r = json.loads(l)
            rows[r['key']] = r
    return name, rows


def run_field(D_, spf, members, n0, dry=False):
    """each member of `members` read by (17)(b)'s staged bound, from its unit row where one stands; returns {key: row}, paused"""
    F = Field(D_, TOP, spf)
    name, rows = (None, {}) if dry else units(D_)
    have = len(rows)
    buf, paused = [], False
    for key, t in members:
        if key in rows:
            continue
        if utc() >= PAUSE_AT:
            paused = True
            break
        r = read_member(F, t, n0, spf)
        r.update(key=key, t=key)
        rows[key] = r
        buf.append(json.dumps(r, sort_keys=True))
        if len(buf) >= 250 and not dry:
            _append(name, buf)
            buf = []
    if buf and not dry:
        _append(name, buf)
    return F, rows, have, paused


def stretches(members, rows):
    out = []
    for key, t in members:
        if key == 'far' or key not in rows:
            continue
        n = rows[key]['n']
        if out and out[-1][2] == n:
            out[-1][1] = key
            out[-1][3] += 1
        else:
            out.append([key, key, n, 1])
    return out


def _q(s):
    p = s.split('/')
    return fmpq(int(p[0]), int(p[1])) if len(p) == 2 else fmpq(int(p[0]))


def forecast_q(t):
    if t is None or t < -1 or t > 2:
        return 2
    if t == 2:
        return 48
    for lo, hi, n in (('-999/1000', '-197/1000', 4), ('-196/1000', '-1/1000', 6), ('1/1000', '499/1000', 12), ('500/1000', '1023/1000', 16), ('1024/1000', '1999/1000', 24)):
        if _q(lo) <= t <= _q(hi):
            return n
    return None


def field_lines(D_, F, members, rows, n0, spf):
    st = stretches(members, rows)
    L = ['  THE STRETCHES OF t, each with its two ends, its count of members and its least negative index (NONE: no negative to %d):' % TOP]
    for lo, hi, n, k in st:
        L.append('    t from %s to %s (%d members): %s' % (lo, hi, k, ('%d = %s' % (n, fac_s(n, spf))) if n else 'NONE'))
    fr = rows.get('far')
    if fr:
        L.append('    the far member: %s ; c = %s' % (('%d = %s' % (fr['n'], fac_s(fr['n'], spf))) if fr['n'] else 'NONE', vec_s(fr['vec'])))
    others = [(k, t) for k, t in members if k != '2' and k in rows]
    met = sorted(set(rows[k]['n'] for k, t in others if rows[k]['n']))
    met10 = sorted(set(rows[k]['n'] for k, t in others if t is not None and -1 < t < 0 and rows[k]['n']))
    late = [(k, rows[k]) for k, t in others if rows[k]['n'] is None or rows[k]['n'] >= n0]
    und = sum(rows[k]['und'] for k in rows)
    L.append('  THE INDICES MET at the members other than t = 2: %s ; between -1 and 0: %s' % (', '.join(map(str, met)) or 'NONE', ', '.join(map(str, met10)) or 'NONE'))
    L.append('  PRINTED AND SCORED BY NOTHING ((17)(e)): each index met, its exponents at the three primes %s, and its other primes:' % (', '.join(map(str, F.three))))
    for n in met:
        f = C11.factor(n, spf)
        ex = tuple(f.get(p, 0) for p in F.three)
        rest = sorted(p for p in f if p not in F.three)
        L.append('    %d = %s: exponents (%s)%s' % (n, fac_s(n, spf), ','.join(map(str, ex)), (' ; other primes %s' % rest) if rest else ''))
    L.append('  THE MEMBERS OTHER THAN t = 2 WITH NO NEGATIVE COEFFICIENT BELOW n0 = %d: %d' % (n0, len(late)))
    for k, r in late:
        L.append('    t = %s: %s ; read to %d ; c = %s' % (k, ('least negative index %d = %s' % (r['n'], fac_s(r['n'], spf))) if r['n'] else 'NO NEGATIVE COEFFICIENT', r['bound'], vec_s(r['vec'])))
    return L, st, met, met10, late, und


def control(*a):
    ok, m = controls_ok()
    if not ok:
        sys.exit('### THE CONTROLS ARE NOT BANKED AS WANTED (data/%s_controls.txt: %s) -- THE CONTROL FIELD NOT RUN ((11))' % (ACT, m))
    free_or_exit('THE CONTROL FIELD AT -23 OVER G')
    t0 = time.time()
    spf = C11.spf_table(TOP)
    G_ = grid()
    F, rows, have, paused = run_field(CONTROL_D, spf, G_, 48)
    r2 = rows.get('2')
    if r2 is None:
        sys.exit('### THE MEMBER AT t = 2 NOT READ BEFORE THE PAUSE -- THE CONTROL FIELD NOT BANKED; the unit file stands')
    n0 = r2['n']
    body, st, met, met10, late, und = field_lines(CONTROL_D, F, G_, rows, n0, spf)
    miss = [(k, rows[k]['n'], forecast_q(t)) for k, t in G_ if k in rows and rows[k]['n'] != forecast_q(t)]
    want = n0 == 48 and not late and not miss and len(rows) == len(G_) and not paused
    L = ['%s -- (R476)(17)(d): THE CONTROL FIELD AT -23 OVER G, AND THE CONTROL OF THE FORECAST [P](5) (tools/b866_members.py, blob %s, %s)' % (ACT, blob(), utc()), '',
         '### Q0 %s, Q1 %s ; the three primes %s ; ball precision %d bits ; members in G %d, read %d (%d from the unit file data/%s_units_m23.jsonl)%s' % (
             B755.form_s(F.q0), B755.form_s(F.q1), ', '.join(map(str, F.three)), PREC, len(G_), len(rows), have, ACT, ' ; PAUSED AT %s' % PAUSE_AT if paused else ''),
         '  THE MEMBER AT t = 2: n0 = %d = %s ; c = %s' % (n0, fac_s(n0, spf), vec_s(r2['vec']))] + body
    L.append('  THE CONTROL OF THE FORECAST [P](5), member by member: n0 48 %s ; members other than t = 2 at 48 or beyond %d ; members whose index '
             'differs from the forecast %d%s' % (n0 == 48, len(late), len(miss), (' ; the first ' + '; '.join('t = %s index %s forecast %s' % x for x in miss[:10])) if miss else ''))
    L += ['', '### %d s' % int(time.time() - t0), '',
          LL.FOOT_CONTROL.format(n0=n0, count=len(rows), met=', '.join(map(str, met)) or 'NONE', late=len(late), und=und, control='AS WANTED' if want else 'OUTSIDE')]
    print(NL.join(L))
    _put('%s_control_field.txt' % ACT, NL.join(L) + NL)
    print('written data/%s_control_field.txt' % ACT)


def fields(*a):
    ok, m = controls_ok()
    if not ok:
        sys.exit('### THE CONTROLS ARE NOT BANKED AS WANTED -- THE FOUR FIELDS NOT RUN ((11))')
    cf = re.findall(LL.RX_CONTROL, rd('%s_control_field.txt' % ACT) or '')
    if len(cf) != 1:
        sys.exit('### THE CONTROL FIELD IS NOT BANKED (its foot found %d times) -- THE FOUR FIELDS NOT RUN ((3)(e))' % len(cf))
    free_or_exit('THE FOUR FIELDS OVER G')
    t0 = time.time()
    spf = C11.spf_table(TOP)
    G_ = grid()
    W = walk_rows()
    L = ['%s -- (R476)(17)(e): THE FOUR FIELDS OVER G (tools/b866_members.py, blob %s, %s)' % (ACT, blob(), utc()), '',
         '### the control field`s foot as banked: THE CONTROL OF THE FORECAST %s ; ball precision %d bits ; members in G %d' % (cf[0][5], PREC, len(G_))]
    feet = []
    for D_ in FIELDS:
        t1 = time.time()
        F0 = Field(D_, TOP, spf)
        n2, v2, u2, _c = scan(F0.b(fmpq(2)), TOP, spf)
        F, rows, have, paused = run_field(D_, spf, G_, n2)
        body, st, met, met10, late, und = field_lines(D_, F, G_, rows, n2, spf)
        wn, wv = W.get(D_, (None, None))
        row = 'AS THE BANKED ROW' if (n2 == wn and C11.show(v2) == wv) else 'NOT AS THE BANKED ROW, THE WALK`S %s' % wn
        L += ['', '## D = %d: Q0 %s, Q1 %s ; THE THREE PRIMES %s ; members read %d (%d from the unit file)%s ; %d s' % (
            D_, B755.form_s(F.q0), B755.form_s(F.q1), ', '.join(map(str, F.three)), len(rows), have, ' ; PAUSED AT %s' % PAUSE_AT if paused else '', int(time.time() - t1)),
              '  THE MEMBER AT t = 2: n0 = %d = %s ; c = %s ; the walk`s row %s, %s ; signs undecided below it %d' % (n2, fac_s(n2, spf), C11.show(v2), wn, wv, u2)] + body
        feet.append(LL.FOOT_FIELD.format(d=D_, primes=', '.join(map(str, F.three)), n0=n2, row=row, count=len(rows),
                                         met=', '.join(map(str, met)) or 'NONE', met10=', '.join(map(str, met10)) or 'NONE', und=und, late=len(late)))
        if paused:
            L.append('  ### PAUSED: the run not ended by %s ((3)(c)); the unit files stand' % PAUSE_AT)
            break
    L += ['', '### %d s' % int(time.time() - t0), ''] + feet
    print(NL.join(L))
    _put('%s_fields.txt' % ACT, NL.join(L) + NL)
    print('written data/%s_fields.txt' % ACT)


# ### the score ##############################################################################################################

def cut(reg, start, end):
    i = reg.find(start)
    j = reg.find(end, i + len(start)) if end else reg.find(NL, i)
    if i < 0 or j < 0 or reg.count(start) != 1:
        sys.exit('### THE SENTENCE AT %r NOT FOUND ONCE IN THE BANKED BLOCK -- NOT SCORED' % start[:40])
    return reg[i:j].strip()


def score(*a):
    reg = rd(REG)
    cf = re.findall(LL.RX_CONTROL, rd('%s_control_field.txt' % ACT) or '')
    ft = rd('%s_fields.txt' % ACT) or ''
    ok, _m = controls_ok()
    s11 = reg[reg.find('[P](11)'):]
    SENT = dict(held=cut(s11, 'THE FOUR HELD:', ' ONE OR MORE REFUTED:'), refuted=cut(s11, 'ONE OR MORE REFUTED:', ' THE CONTROL OUTSIDE:'),
                outside=cut(s11, 'THE CONTROL OUTSIDE:', ' A SIGN NOT DECIDED'), other=cut(s11, 'A SIGN NOT DECIDED, A CONTROL OF THE TOOL FAILED', NL))
    words, L = [], ['%s -- (R476)(17)(f): THE SCORE, BY BLOCK [P] AS BANKED (data/%s), EACH STATEMENT ALONE AND THEN THE OUTCOME (tools/b866_members.py, blob %s, %s)' % (
        ACT, REG, blob(), utc()), '']
    outside = len(cf) == 1 and cf[0][5] == 'OUTSIDE'
    for D_ in FIELDS:
        m = re.findall(LL.rx_field(D_), ft)
        if not ok:
            w = 'NOT RUN, A CONTROL OF THE TOOL FAILED'
        elif len(cf) != 1:
            w = 'NOT SCORED, THE CONTROL FIELD NOT BANKED'
        elif outside:
            w = 'NOT SCORED, THE CONTROL OUTSIDE'
        elif len(m) != 1:
            w = 'NOT SCORED, THE RUN NOT ENDED'
        elif int(m[0][6]) > 0:
            w = 'NOT SCORED, A SIGN NOT DECIDED (%s)' % m[0][6]
        else:
            w = 'HELD' if int(m[0][7]) == 0 else 'REFUTED'
        words.append(w)
        L.append('  [P](3) at D = %d: %s%s' % (D_, w, (' ; the field`s foot: n0 %s, members read %s, members other than t = 2 with no negative coefficient below n0 %s' % (
            m[0][1], m[0][3], m[0][7])) if len(m) == 1 else ''))
    if all(w == 'HELD' for w in words):
        out = SENT['held']
    elif any(w == 'REFUTED' for w in words):
        out = SENT['refuted']
    elif outside:
        out = SENT['outside']
    else:
        out = SENT['other']
    L += ['', '### THE OUTCOME, cut from the banked block [P](11) (data/%s), not typed again:' % REG, '  ' + out, '',
          LL.FOOT_SCORE.format(s1=words[0], s2=words[1], s3=words[2], s4=words[3], outcome=out)]
    print(NL.join(L))
    _put('%s_scores.txt' % ACT, NL.join(L) + NL)
    print('written data/%s_scores.txt' % ACT)


# ### dry ####################################################################################################################

def dry(*a):
    """every route's machinery at -23 to n = 60 on nine members; nothing of the four fields; nothing written but the dry bank"""
    global TOP
    keep = TOP
    TOP = 60
    try:
        spf = C11.spf_table(TOP)
        G_ = grid()
        pick = [x for x in G_ if x[0] in ('-999/1000', '-1/2', '-1/1000', '1/1000', '1/2', '1', '2', '3', 'far')]
        F, rows, have, paused = run_field(CONTROL_D, spf, pick, 48, dry=True)
        body, st, met, met10, late, und = field_lines(CONTROL_D, F, pick, rows, rows['2']['n'] or 48, spf)
        miss = [(k, rows[k]['n'], forecast_q(t)) for k, t in pick if rows[k]['n'] != forecast_q(t)]
        one = [fmpq(0)] + [fmpq(1)] * TOP
        cz = C11.recursion(one, TOP, spf)
        bad1 = [n for n in range(2, TOP + 1) if cz[n] != ({next(iter(C11.factor(n, spf))): fmpq(1)} if prime_power(n, spf) else {})]
        r2 = k2(F, spf)
        r4 = k2(F, spf, plant=True)
        L = ['%s -- (R476)(2)(if): THE MEMBERS TOOL RUN DRY TO ITS END AT -23 TO n = %d ON NINE MEMBERS (tools/b866_members.py, blob %s, %s)' % (ACT, TOP, blob(), utc()), '',
             '### members in G %d ; the nine read %d ; K-1 to %d mismatches %d ; K-2 at -23 to %d %s ; its plant %s ; the forecast at the nine, differing %d %s' % (
                 len(G_), len(rows), TOP, len(bad1), TOP, 'AS WANTED' if r2['ok'] else 'FAILED', 'FAILS, AS WANTED' if not r4['ok'] else 'HOLDS', len(miss), miss),
             '### the walk`s rows read: %s' % sorted(walk_rows())] + body
        L += ['', LL.FOOT_DRY.format(what='K-1, K-2 AND ITS PLANT, AND THE CONTROL FIELD`S ROUTE AT NINE MEMBERS TO n = %d' % TOP)]
    finally:
        TOP = keep
    print(NL.join(L))
    if 'nowrite' in a:
        return
    _put('%s_members_dry.txt' % ACT, NL.join(L) + NL)
    print('written data/%s_members_dry.txt' % ACT)


if __name__ == '__main__':
    route = sys.argv[1] if len(sys.argv) > 1 else ''
    fn = dict(search=search, dry=dry, controls=controls, control=control, fields=fields, score=score).get(route)
    if fn is None:
        sys.exit('usage: b866_members.py search | dry | controls | control | fields | score')
    fn(*sys.argv[2:])
