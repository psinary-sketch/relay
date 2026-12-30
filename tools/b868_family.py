# WHICH MEMBERS OF THE FAMILY OF AN IMAGINARY QUADRATIC FIELD'S IDEAL CLASSES HAVE NO NEGATIVE COEFFICIENT BELOW THE
# PRINCIPAL FORM'S. The navigator's routine, part 2 of the delivery of (R478), workspace grade, 30 December 2026.
# The Python standard library alone. Every number is a whole number or a Fraction; no floating point is used.
#
# THE OBJECTS. K an imaginary quadratic field of fundamental discriminant D < -4 (two units), C its class group. For a
# class A, zeta_A(s) is the sum of N(a)^-s over the integral ideals a of class A. THE FAMILY is
#        F_u = zeta_1 + SUM over the classes A other than the principal one of u_A zeta_A,     u_A = u_(A^-1) real.
# u = 0 is the principal form's function (its Epstein zeta function divided by 2); u = 1 at every class is zeta_K.
# One parameter stands for each CLASS PAIR, a class with its inverse. b_u(n) are the coefficients of log F_u, polynomials
# in u with rational coefficients. n0 is the least n with b_0(n) < 0.
# THE STATEMENT AT A FIELD: the members with b_u(n) >= 0 at every n below n0 are exactly u = 0 and u = 1.
#
# HOW A FIELD IS DECIDED.
#   (A) n0 and the b_u(n) below it. log F_u - log zeta_K is carried by the n all of whose primes have their prime ideals
#       outside the principal class, and log zeta_K has no negative coefficient, so those n hold every negative
#       coefficient. b_u(n) depends on n through its PATTERN alone (for each prime of n: its class pair, split or
#       ramified, its exponent), so one polynomial is computed for each pattern met, by
#              Omega(n) a(n) = SUM over d | n, d > 1, of a(n/d) Omega(d) b(d),
#       a(n) = N_1(n) + SUM u_i N_i(n), N_i(n) the number of ideals of norm n in the classes of pair i.
#       TWO ROUTES give a(n), and the routine sets one against the other wherever both run:
#       BY COUNTING: N_i(n) = m_i r_i(n) / 2, r_i the count of representations of n by the form of class pair i and m_i
#       the number of classes in the pair; every n up to n0 with its primes outside the principal class is visited.
#       This route needs the counts up to n0 and is run where n0 is at most COUNT_TO.
#       BY PATTERNS: a split prime p with ideals of classes c and c^-1 has the ideals P^j P'^(e-j) of norm p^e, of the
#       classes c^(2j-e); a ramified one has the one ideal of class c^e; N_A(n) is the coefficient of A in the product
#       of these over the primes of n, taken in the group ring of the class group, whose table is made by composition
#       of forms and checked. The least n with a given pattern puts the largest exponents on the least primes of each
#       label, so the patterns are visited in the order of their least n, and n0 is the least of these at which b_0 is
#       negative. The classes of the primes are read from the counts of representations up to LABEL_TO, and the routine
#       checks that no pattern below the bound it has reached needs a prime beyond LABEL_TO.
#   (B) both points survive: every polynomial is >= 0 at u = 0 and at u = 1.
#   (B') at a prime of a class pair b_u is a positive multiple of that u_i, so u_i < 0 is excluded there; a class pair
#       with no prime below n0 keeps both signs in what follows.
#   (C) a ball: the sum of the polynomials of degree 2 is c0 + L.u - u'Qu with Q - mu positive definite (exact pivots),
#       so every member with |u| >= R has a negative coefficient.
#   (D) the two points: on the box of half-width r about each point p, each polynomial P that vanishes at p satisfies
#       P(u) = grad P(xi).(u - p) for a xi in the box (the mean value theorem). The directions of u - p are cut into
#       pieces; on each piece one P has its upper bound of grad P.(u - p) negative at the piece's corners, hence on the
#       piece. So every other point of the box has a negative coefficient.
#   (E) every other dyadic box of the region left by (B') and (C) has a polynomial whose exact upper bound on the box is
#       negative.
# THE SUMS OVER SUBGROUPS. For a subgroup H of C the member u = 1 on the classes of H and 0 elsewhere is the sum of
# zeta_A over A in H: H = 1 gives u = 0 and H = C gives u = 1. It is the mean of L(s, chi) over the class characters
# trivial on H, and the primes whose ideals lie in H carry no negative coefficient of it. Each is evaluated exactly
# ahead of every other step: its least index below n0 with a negative coefficient, or none. One with none is a third member,
# and steps (D) and (E) then treat it as a point of its own beside the two.
# VERDICTS:
#   THE TWO MEMBERS AND NO OTHER, EXACT
#   THE TWO MEMBERS AND SUMS OVER SUBGROUPS, EXACT (the subgroups printed; every other member has a negative coefficient)
#   A SUM OVER A SUBGROUP HAS NO NEGATIVE COEFFICIENT BELOW n0, EXACT; THE REST NOT DECIDED
#   A MEMBER THAT IS NO SUM OVER A SUBGROUP, with a rational u at which every b_u(n) below n0 is >= 0, checked exactly
#   NOT DECIDED, with the step that did not go through.
#
# USE:   python3 -I <this file> controls
#        python3 -I <this file> D [D ...]
#        python3 -I <this file> rows D [D ...]    one row of JSON a field, for a bank
#        python3 -I <this file> poly D n          the polynomial b_u(n) at one index
#        python3 -I <this file> list H BOUND      the fundamental D > -BOUND of class number H
import sys, math, itertools, time
from array import array
from fractions import Fraction as Fr
from math import lcm

# ---------------------------------------------------------------- the field
def is_fundamental(D):
    if D % 4 == 1: return all(D % (p * p) for p in range(3, int(abs(D) ** .5) + 2, 2))
    if D % 4 == 0:
        m = D // 4
        return m % 4 in (2, 3) and all(m % (p * p) for p in range(2, int(abs(m) ** .5) + 2))
    return False

def reduced_forms(D):
    out = []; a = 1
    while 3 * a * a <= -D:
        for b in range(-a + 1, a + 1):
            if (b * b - D) % (4 * a): continue
            c = (b * b - D) // (4 * a)
            if c < a: continue
            if a == c and b < 0: continue
            if math.gcd(math.gcd(a, abs(b)), c) != 1: continue
            out.append((a, b, c))
        a += 1
    return out

def class_pairs(D):
    """the classes up to inversion, the principal class at the head: [(reduced form, number of classes in the pair)]"""
    fs = reduced_forms(D); seen = set(); orb = []
    for f in fs:
        if f in seen: continue
        a, b, c = f; g = (a, -b, c)
        if g in fs and g != f: seen.add(f); seen.add(g); orb.append((f, 2))
        else: seen.add(f); orb.append((f, 1))
    orb.sort(key=lambda t: (t[0][0] != 1, t[0]))
    assert orb[0][0][0] == 1 and orb[0][1] == 1
    return orb

def kron(D, p):
    if p == 2: return 0 if D % 2 == 0 else (1 if D % 8 in (1, 7) else -1)
    if D % p == 0: return 0
    return 1 if pow(D % p, (p - 1) // 2, p) == 1 else -1

def rep_counts(f, N):
    """r[n] = number of (x, y) with f(x, y) = n, n <= N"""
    a, b, c = f; D = b * b - 4 * a * c
    r = array('i', [0]) * (N + 1)
    for y in range(0, math.isqrt(4 * a * N // (-D)) + 2):
        disc = b * b * y * y - 4 * a * (c * y * y - N)
        if disc < 0: continue
        s = math.isqrt(disc); w = 1 if y == 0 else 2
        for x in range((-b * y - s) // (2 * a) - 1, (-b * y + s) // (2 * a) + 2):
            v = a * x * x + b * x * y + c * y * y
            if 0 < v <= N: r[v] += w
    return r

def primes_upto(N):
    s = bytearray([1]) * (N + 1); s[0] = s[1] = 0
    for p in range(2, math.isqrt(N) + 1):
        if s[p]: s[p * p::p] = bytearray(len(range(p * p, N + 1, p)))
    return [p for p in range(2, N + 1) if s[p]]

def gen_M(primes, N):
    """the n <= N all of whose primes are in the list, each with its factorisation, in increasing order"""
    out = []
    def rec(i, n, fac):
        out.append((n, tuple(fac)))
        for j in range(i, len(primes)):
            p = primes[j]
            if n * p > N: break
            m = n * p; e = 1
            while m <= N:
                rec(j + 1, m, fac + [(p, e)]); m *= p; e += 1
    rec(0, 1, [])
    out.sort()
    return out

# ---------------------------------------------------------------- the class group by composition of forms
def xgcd(a, b):
    x0, y0, x1, y1 = 1, 0, 0, 1
    while b:
        q = a // b; a, b = b, a - q * b; x0, x1 = x1, x0 - q * x1; y0, y1 = y1, y0 - q * y1
    return (a, x0, y0) if a >= 0 else (-a, -x0, -y0)

def reduce_form(a, b, c, D):
    while True:
        b = b % (2 * a)
        if b > a: b -= 2 * a
        c = (b * b - D) // (4 * a)
        if a > c: a, b, c = c, -b, a; continue
        if a == c and b < 0: b = -b
        return (a, b, c)

def compose(f1, f2, D):
    """Dirichlet's composition of two primitive forms of discriminant D, reduced"""
    if f1[0] > f2[0]: f1, f2 = f2, f1
    a1, b1, c1 = f1; a2, b2, c2 = f2
    s = (b1 + b2) // 2; n = b2 - s
    if a2 % a1 == 0: y1 = 0; d = a1
    else: d, u, v = xgcd(a2, a1); y1 = u
    if s % d == 0: y2 = -1; x2 = 0; d1 = d
    else: d1, u, v = xgcd(s, d); x2 = u; y2 = -v
    v1 = a1 // d1; v2 = a2 // d1; r = (y1 * y2 * n - x2 * c2) % v1
    b3 = b2 + 2 * v2 * r; a3 = v1 * v2
    assert (b3 * b3 - D) % (4 * a3) == 0
    return reduce_form(a3, b3, (b3 * b3 - D) // (4 * a3), D)

def class_group(D):
    """the reduced forms, the table of composition and the principal class; the group laws are checked, not assumed"""
    fs = reduced_forms(D); idx = {f: i for i, f in enumerate(fs)}; h = len(fs)
    T = [[idx[compose(fs[i], fs[j], D)] for j in range(h)] for i in range(h)]
    e = next(i for i, f in enumerate(fs) if f[0] == 1)
    assert all(T[e][i] == i for i in range(h)), 'the principal form is not the identity'
    assert all(sorted(row) == list(range(h)) for row in T), 'a row of the table is no permutation'
    assert all(T[i][j] == T[j][i] for i in range(h) for j in range(h)), 'the table is not symmetric'
    assert all(T[T[i][j]][l] == T[i][T[j][l]] for i in range(h) for j in range(h) for l in range(h)), 'the table is not associative'
    assert all(T[i][idx[reduce_form(fs[i][0], -fs[i][1], fs[i][2], D)]] == e for i in range(h)), 'the opposite form is not the inverse'
    return fs, T, e

def subgroups(T, e):
    h = len(T); S = set()
    for size in range(0, 4):
        for gens in itertools.combinations(range(h), size):
            H = {e} | set(gens)
            while True:
                H2 = H | {T[i][j] for i in H for j in H}
                if H2 == H: break
                H = H2
            S.add(frozenset(H))
    return sorted(S, key=lambda H: (len(H), sorted(H)))

def group_name(T, e):
    h = len(T)
    def order(i):
        x = i; o = 1
        while x != e: x = T[x][i]; o += 1
        return o
    orders = sorted(order(i) for i in range(h))
    return 'cyclic of order %d' % h if orders[-1] == h else 'not cyclic, of order %d with element orders %s' % (h, sorted(set(orders)))

# ---------------------------------------------------------------- polynomials in u as {monomial: number}
def padd(a, b, s=1):
    out = dict(a)
    for m, c in b.items():
        v = out.get(m, 0) + s * c
        if v: out[m] = v
        else: out.pop(m, None)
    return out

def pmul(a, b):
    out = {}
    for m1, c1 in a.items():
        for m2, c2 in b.items():
            m = tuple(x + y for x, y in zip(m1, m2)); v = out.get(m, 0) + c1 * c2
            if v: out[m] = v
            else: out.pop(m, None)
    return out

def pscale(a, s): return {m: c * s for m, c in a.items()} if s else {}

COUNT_TO = 4_000_000          # the counting route is run where n0 is at most this
LABEL_TO = 200_000            # the classes of the primes are read from the counts of representations up to this

def polys_by_counting(D, Nstart=4000, Nmax=16_384_000):
    """BY COUNTING: n0, b_0(n0), and the distinct b_u(n), n < n0, each with the least n that carries it, as {monomial: integer}"""
    orb = class_pairs(D); k = len(orb) - 1
    zero_m = tuple([0] * k); unit = [tuple(1 if j == i else 0 for j in range(k)) for i in range(k)]
    N = Nstart
    while True:
        reps = [rep_counts(f, N) for f, m in orb]
        label = {}
        for p in primes_upto(N):
            chi = kron(D, p)
            if chi == -1 or reps[0][p] > 0: continue
            cls = [i for i in range(1, k + 1) if reps[i][p] > 0]; assert len(cls) == 1, (D, p, cls)
            label[p] = (cls[0], 2 if chi == 1 else 1)
        M = gen_M(sorted(label), N)
        def a_of(n):
            t = {}
            if reps[0][n]: t[zero_m] = Fr(reps[0][n], 2)
            for i in range(1, k + 1):
                if reps[i][n]: t[unit[i - 1]] = Fr(orb[i][1] * reps[i][n], 2)
            return t
        cache = {}; least_n = {}; n0 = None; value = None
        for n, fac in M:
            if n == 1: continue
            key = tuple(sorted((label[p], e) for p, e in fac))
            if key not in cache:
                Om = sum(e for p, e in fac)
                s = pscale(a_of(n), Om)
                ds = [(1, ())]
                for p, e in fac: ds = [(d * p ** j, kk + (((label[p], j),) if j else ())) for d, kk in ds for j in range(e + 1)]
                for d, kk in ds:
                    if d == 1 or d == n: continue
                    bd = cache[tuple(sorted(kk))]
                    if bd: s = padd(s, pmul(a_of(n // d), bd), -sum(j for _, j in kk))
                cache[key] = pscale(s, Fr(1, Om)); least_n[key] = n
            c0 = cache[key].get(zero_m, 0)
            if c0 < 0: n0 = n; value = c0; break
        if n0 is not None: break
        if N >= Nmax: return dict(k=k, orb=orb, n0=None, searched_to=N)
        N *= 8
    out = {}
    for key, pol in cache.items():
        if least_n[key] >= n0 or not pol: continue
        if set(pol) == {zero_m}:
            assert pol[zero_m] > 0; continue
        den = lcm(*[Fr(c).denominator for c in pol.values()])
        kk = tuple(sorted((m, int(c * den)) for m, c in pol.items()))
        if kk not in out or least_n[key] < out[kk]: out[kk] = least_n[key]
    least_prime = {}
    for p in sorted(label): least_prime.setdefault(label[p][0], (p, 'split' if label[p][1] == 2 else 'ramified'))
    return dict(k=k, orb=orb, n0=n0, value=value, polys=[(dict(kk), n) for kk, n in sorted(out.items(), key=lambda t: t[1])],
                least_prime=least_prime, patterns=len(cache), searched_to=N)

def polys_by_patterns(D, Xmax=10 ** 30):
    """BY PATTERNS: the same three, from the classes of the primes and the group ring of the class group"""
    orb = class_pairs(D); k = len(orb) - 1
    zero_m = tuple([0] * k); unit = [tuple(1 if j == i else 0 for j in range(k)) for i in range(k)]
    fs, T, e = class_group(D); idx = {f: i for i, f in enumerate(fs)}; h = len(fs)
    inv = [next(j for j in range(h) if T[i][j] == e) for i in range(h)]
    cls = [idx[f] for f, m in orb]                                 # one class of each pair
    pair_of = {}
    for i in range(1, k + 1): pair_of[cls[i]] = i; pair_of[inv[cls[i]]] = i
    assert -D < LABEL_TO
    reps = [rep_counts(f, LABEL_TO) for f, m in orb]
    lists = {}
    for p in primes_upto(LABEL_TO):
        chi = kron(D, p)
        if chi == -1 or reps[0][p] > 0: continue
        c = [i for i in range(1, k + 1) if reps[i][p] > 0]; assert len(c) == 1, (D, p, c)
        lists.setdefault((c[0], 2 if chi == 1 else 1), []).append(p)
    del reps
    labs = sorted(lists)
    # the bound to which the patterns found are all the patterns: beyond it a pattern could need a prime above LABEL_TO
    reach = Xmax
    for i in range(1, k + 1):
        ps = lists.get((i, 2), []); prod = LABEL_TO
        for p in ps:
            prod *= p
            if prod > Xmax: break
        reach = min(reach, prod)
    def power(c, m):
        if m < 0: c = inv[c]; m = -m
        x = e
        for _ in range(m): x = T[x][c]
        return x
    acache = {}
    def a_of(key):
        if key not in acache:
            g = [0] * h; g[e] = 1
            for (i, kind), ex in key:
                terms = [power(cls[i], 2 * j - ex) for j in range(ex + 1)] if kind == 2 else [power(cls[i], ex)]
                g2 = [0] * h
                for x in range(h):
                    if g[x]:
                        for t in terms: g2[T[x][t]] += g[x]
                g = g2
            t = {}
            if g[e]: t[zero_m] = Fr(g[e])
            for x in range(h):
                if x != e and g[x]: m = unit[pair_of[x] - 1]; t[m] = t.get(m, 0) + Fr(g[x])
            acache[key] = t
        return acache[key]
    cache = {}
    def b_of(key):
        if key not in cache:
            Om = sum(ex for lab, ex in key); s = pscale(a_of(key), Om)
            for choice in itertools.product(*[range(ex + 1) for lab, ex in key]):
                d = tuple(sorted((lab, j) for (lab, ex), j in zip(key, choice) if j))
                q = tuple(sorted((lab, ex - j) for (lab, ex), j in zip(key, choice) if ex - j))
                if not d or not q: continue
                bd = b_of(d)
                if bd: s = padd(s, pmul(a_of(q), bd), -sum(j for lab, j in d))
            cache[key] = pscale(s, Fr(1, Om))
        return cache[key]
    def least_n_of(key):
        n = 1; by = {}
        for lab, ex in key: by.setdefault(lab, []).append(ex)
        for lab, exs in by.items():
            for p, ex in zip(lists[lab], sorted(exs, reverse=True)): n *= p ** ex
        return n
    def canonical(X):
        """the n <= X that are the least of their pattern, each with the pattern"""
        out = []
        def rec(li, n, key):
            if li == len(labs): out.append((n, tuple(sorted(key)))); return
            lab = labs[li]; ps = lists[lab]
            def within(j, n, key, emax):
                rec(li + 1, n, key)
                if j < len(ps):
                    m = n; ex = 0
                    while emax is None or ex < emax:
                        m *= ps[j]; ex += 1
                        if m > X: break
                        within(j + 1, m, key + [(lab, ex)], ex)
            within(0, n, key, None)
        rec(0, 1, [])
        out.sort()
        return out
    X = 4000; n0 = None; value = None
    while True:
        X = min(X, reach)
        for n, key in canonical(X):
            if n == 1: continue
            c0 = b_of(key).get(zero_m, 0)
            if c0 < 0: n0 = n; value = c0; break
        if n0 is not None or X >= reach: break
        X *= 8
    if n0 is None: return dict(k=k, orb=orb, n0=None, searched_to=X)
    out = {}; met = 0
    for key, pol in cache.items():
        n = least_n_of(key)
        if n <= n0: met += 1
        if n >= n0 or not pol: continue
        if set(pol) == {zero_m}:
            assert pol[zero_m] > 0; continue
        den = lcm(*[Fr(c).denominator for c in pol.values()])
        kk = tuple(sorted((m, int(c * den)) for m, c in pol.items()))
        if kk not in out or n < out[kk]: out[kk] = n
    least_prime = {}
    for (i, kind), ps in sorted(lists.items(), key=lambda t: t[1][0]): least_prime.setdefault(i, (ps[0], 'split' if kind == 2 else 'ramified'))
    return dict(k=k, orb=orb, n0=n0, value=value, polys=[(dict(kk), n) for kk, n in sorted(out.items(), key=lambda t: t[1])],
                least_prime=least_prime, patterns=met, searched_to=X)

def polys_below_n0(D, count_to=None):
    """step (A): by patterns, and by counting as well where n0 is at most count_to; the two must give the same n0, the
       same value there and the same polynomials with the same least indices"""
    count_to = COUNT_TO if count_to is None else count_to
    A = polys_by_patterns(D)
    if A['n0'] is None: A['routes'] = 'BY PATTERNS, no negative coefficient of the principal form found'; return A
    if A['n0'] > count_to: A['routes'] = 'BY PATTERNS ALONE, n0 being above the bound of the counting route'; return A
    B = polys_by_counting(D, Nstart=A['n0'], Nmax=A['n0'])
    same = (B['n0'], B.get('value'), B.get('polys'), B.get('patterns')) == (A['n0'], A['value'], A['polys'], A['patterns'])
    A['routes'] = 'BY PATTERNS AND BY COUNTING, EQUAL' if same else 'BY PATTERNS AND BY COUNTING, NOT EQUAL'
    return A

# ---------------------------------------------------------------- exact bounds on boxes of any sign
def powranges(lo, hi, dmax):
    out = [(1, 1)]
    for a in range(1, dmax + 1):
        if lo >= 0: out.append((lo ** a, hi ** a))
        elif hi <= 0: out.append((hi ** a, lo ** a) if a % 2 == 0 else (lo ** a, hi ** a))
        else: out.append((0, max(lo ** a, hi ** a)) if a % 2 == 0 else (lo ** a, hi ** a))
    return out

def rng(poly, PR):
    L = 0; H = 0
    for mon, c in poly.items():
        l = 1; h = 1
        for i, a in enumerate(mon):
            if a:
                x, y = PR[i][a]; c4 = (l * x, l * y, h * x, h * y); l = min(c4); h = max(c4)
        if c > 0: L += c * l; H += c * h
        else: L += c * h; H += c * l
    return L, H

def grad(poly, k):
    gs = [{} for _ in range(k)]
    for mon, c in poly.items():
        for i in range(k):
            if mon[i] > 0:
                m2 = tuple(a - 1 if j == i else a for j, a in enumerate(mon)); gs[i][m2] = gs[i].get(m2, 0) + c * mon[i]
    return gs

def val(poly, p):
    s = 0
    for mon, c in poly.items():
        t = c
        for i, a in enumerate(mon):
            if a: t *= p[i] ** a
        s += t
    return s

def directions_covered(C, k, maxdepth=40):
    """every w >= 0 other than 0 has a row c of C with c.w < 0: the simplex of directions is cut until each piece has
       one row negative at all its corners (then negative on the piece, the row being linear)."""
    C = list(C)
    stack = [([tuple(Fr(1) if j == i else Fr(0) for j in range(k)) for i in range(k)], 0)]
    while stack:
        V, d = stack.pop(); hit = False
        for idx, c in enumerate(C):
            if all(sum(c[j] * v[j] for j in range(k)) < 0 for v in V):
                hit = True
                if idx: C.insert(0, C.pop(idx))
                break
        if hit: continue
        if d >= maxdepth or len(V) == 1: return False
        best = None
        for i in range(len(V)):
            for j in range(i + 1, len(V)):
                dist = sum((V[i][t] - V[j][t]) ** 2 for t in range(k))
                if best is None or dist > best[0]: best = (dist, i, j)
        _, i, j = best; mid = tuple((V[i][t] + V[j][t]) / 2 for t in range(k))
        stack.append(([mid if t == i else V[t] for t in range(len(V))], d + 1))
        stack.append(([mid if t == j else V[t] for t in range(len(V))], d + 1))
    return True

def point_isolated(polys, k, p, lo, hi, signs, dmax):
    """step (D) at the point p on the box [lo, hi]; signs: for each coordinate the signs u_i - p_i takes in the box"""
    PR = [powranges(lo[i], hi[i], dmax) for i in range(k)]
    G = [[rng(g, PR) for g in grad(P, k)] for P, n in polys if val(P, p) == 0]
    for s in itertools.product(*signs):
        C = [[(gi[1] if s[i] > 0 else -gi[0]) for i, gi in enumerate(g)] for g in G]   # the upper bound of g.(u - p) is C.|u - p| on this pattern of signs
        if not directions_covered(C, k): return False
    return True

def positive_definite(Q):
    A = [row[:] for row in Q]; n = len(A)
    for i in range(n):
        if A[i][i] <= 0: return False
        for j in range(i + 1, n):
            f = A[j][i] / A[i][i]
            for t in range(i, n): A[j][t] -= f * A[i][t]
    return True

def find_third(polys, k, specials, nonneg):
    """a search for a member other than the points named: rational points at offsets 1/2^j about each of them and on a
       grid of step 1/8 in [-2, 2]^k (from 0 where the sign is known). A point is returned after the exact check and not before."""
    def cands():
        for p in specials:
            for j in range(2, 9):
                for s in itertools.product((-1, 0, 1), repeat=k):
                    if any(s): yield tuple(p[i] + Fr(s[i], 2 ** j) for i in range(k))
        yield from itertools.product(*[[Fr(i, 8) for i in range(0 if nonneg[c] else -16, 17)] for c in range(k)])
    for pt in cands():
        if pt not in specials and all(val(P, pt) >= 0 for P, n in polys): return pt
    return None

def subgroup_sums(D, A=None, polys=None):
    """each subgroup other than 1 and C: its classes, its member u, and the least n below n0 at which the sum over it
       has a negative coefficient (None if it has none)"""
    A = A or polys_below_n0(D); polys = A['polys'] if polys is None else polys
    fs, T, e = class_group(D); idx = {f: i for i, f in enumerate(fs)}; k = A['k']
    out = []
    for H in subgroups(T, e):
        if len(H) in (1, len(fs)): continue
        u = tuple(Fr(1) if idx[A['orb'][i + 1][0]] in H else Fr(0) for i in range(k))
        neg = [n for P, n in polys if val(P, u) < 0]
        out.append(dict(order=len(H), classes=[fs[i] for i in sorted(H)], u=u, least_negative_index=min(neg) if neg else None))
    return out, group_name(T, e)

def decide(D, maxdepth=13, rs=(4, 5, 6, 7), cut=None, count_to=None):
    """cut: for a planted error alone, keep the polynomials whose least index is below cut"""
    t0 = time.time()
    A = polys_below_n0(D, count_to=count_to)
    k = A['k']; out = dict(D=D, class_number=len(reduced_forms(D)), parameters=k, n0=A['n0'], routes=A['routes'])
    if A['n0'] is None:
        out['verdict'] = 'NOT DECIDED: no negative coefficient of the principal form found to %d' % A['searched_to']; return out
    if A['routes'].endswith('NOT EQUAL'):
        out['verdict'] = 'NOT DECIDED: the two routes to the coefficients differ; the routine is wrong'; return out
    polys = A['polys'] if cut is None else [(P, n) for P, n in A['polys'] if n < cut]
    subs, gname = subgroup_sums(D, A, polys)
    out.update(value=A['value'], group=gname, polynomials=len(polys), patterns=A['patterns'], least_prime_of_each_class_pair=A['least_prime'],
               subgroup_sums=[dict(order=s['order'], classes=s['classes'], u=tuple(str(x) for x in s['u']), least_negative_index=s['least_negative_index']) for s in subs])
    dmax = max(max(sum(mon) for mon in P) for P, n in polys)
    zero = tuple([Fr(0)] * k); one = tuple([Fr(1)] * k)
    if not (all(val(P, zero) >= 0 for P, n in polys) and all(val(P, one) >= 0 for P, n in polys)):
        out['verdict'] = 'NOT DECIDED: one of the two points does not survive; the routine is wrong'; return out
    extra = [s for s in subs if s['least_negative_index'] is None]
    specials = [zero, one] + [s['u'] for s in extra]
    said = '; '.join('the subgroup of order %d with the classes %s' % (s['order'], s['classes']) for s in extra)
    unit = lambda i: tuple(1 if j == i else 0 for j in range(k))
    nonneg = [any(set(P) == {unit(i)} and P[unit(i)] > 0 for P, n in polys) for i in range(k)]
    out['class_pairs_with_a_prime_below_n0'] = sum(nonneg)
    def unclosed(text):
        pt = find_third(polys, k, specials, nonneg)
        if pt: out['verdict'] = 'A MEMBER THAT IS NO SUM OVER A SUBGROUP: u = (%s) has no negative coefficient below n0 (exact)' % ', '.join(str(x) for x in pt)
        elif extra: out['verdict'] = 'A SUM OVER A SUBGROUP HAS NO NEGATIVE COEFFICIENT BELOW n0, EXACT (%s); THE REST NOT DECIDED: %s' % (said, text)
        else: out['verdict'] = 'NOT DECIDED: ' + text
        out['seconds'] = round(time.time() - t0, 1); return out
    g = {}
    for P, n in polys:
        if max(sum(mon) for mon in P) == 2:
            for kk, c in P.items(): g[kk] = g.get(kk, 0) + Fr(c)
    Q = [[Fr(0)] * k for _ in range(k)]
    for mon, c in g.items():
        if sum(mon) == 2:
            idx = [i for i, a in enumerate(mon) for _ in range(a)]
            if idx[0] == idx[1]: Q[idx[0]][idx[0]] -= c
            else: Q[idx[0]][idx[1]] -= c / 2; Q[idx[1]][idx[0]] -= c / 2
    R = None
    for j in range(-3, 13):                                    # the largest mu = 2^-j with Q - mu positive definite
        mu = Fr(1, 2 ** j) if j >= 0 else Fr(2 ** (-j))
        if positive_definite([[Q[a][b] - (mu if a == b else 0) for b in range(k)] for a in range(k)]):
            L1 = sum(abs(g.get(unit(i), 0)) for i in range(k)); c0 = g.get(tuple([0] * k), Fr(0)); R = Fr(2)
            while not (mu * R * R - L1 * R - c0 > 0 and 2 * mu * R - L1 > 0): R *= 2
            break
    if R is None: return unclosed('step (C), the polynomials of degree 2 below n0 give no ball')
    out['R'] = str(R)
    for m in rs:
        r = Fr(1, 2 ** m); boxes_of = []; ok = True
        for p in specials:
            at0 = [nonneg[i] and p[i] == 0 for i in range(k)]
            lo = tuple(p[i] if at0[i] else p[i] - r for i in range(k)); hi = tuple(p[i] + r for i in range(k))
            if not point_isolated(polys, k, p, lo, hi, [(1,) if at0[i] else (1, -1) for i in range(k)], dmax): ok = False; break
            boxes_of.append((lo, hi))
        if not ok: continue
        order = list(range(len(polys))); boxes = 0; left = []
        inside = lambda lo, hi: any(all(lo[i] >= b[0][i] and hi[i] <= b[1][i] for i in range(k)) for b in boxes_of)
        stack = [(tuple(Fr(0) if nonneg[i] else -R for i in range(k)), tuple([R] * k), 0)]
        while stack:
            lo, hi, d = stack.pop(); boxes += 1
            if inside(lo, hi): continue
            PR = [powranges(lo[i], hi[i], dmax) for i in range(k)]; hit = False
            for j, ix in enumerate(order):
                if rng(polys[ix][0], PR)[1] < 0:
                    hit = True
                    if j > 0: order.insert(0, order.pop(j))
                    break
            if hit: continue
            if d >= maxdepth: left.append((lo, hi)); continue
            mids = [(lo[i] + hi[i]) / 2 for i in range(k)]
            for ch in itertools.product((0, 1), repeat=k):
                stack.append((tuple(lo[i] if c == 0 else mids[i] for i, c in enumerate(ch)),
                              tuple(mids[i] if c == 0 else hi[i] for i, c in enumerate(ch)), d + 1))
        out.update(r=str(r), boxes=boxes, boxes_left=len(left))
        if not left:
            out['verdict'] = 'THE TWO MEMBERS AND NO OTHER, EXACT' if not extra else 'THE TWO MEMBERS AND SUMS OVER SUBGROUPS, EXACT: ' + said
            out['seconds'] = round(time.time() - t0, 1); return out
    return unclosed('steps (D) and (E) did not close at the half-widths and the depth tried')

def least_negative_index_of(D, u):
    """the least n below n0 at which the member u has a negative coefficient (None if it has none), and n0"""
    A = polys_below_n0(D); pt = tuple(Fr(x) for x in u)
    hits = [n for P, n in A['polys'] if val(P, pt) < 0]
    return (min(hits) if hits else None), A['n0']

def row(D, **kw):
    """the verdict at one field as a row a bank can hold: whole numbers and strings alone"""
    o = decide(D, **kw); n0 = o.get('n0'); fac = []
    if n0:
        m = n0; p = 2
        while p * p <= m:
            e = 0
            while m % p == 0: m //= p; e += 1
            if e: fac.append([p, e])
            p += 1
        if m > 1: fac.append([m, 1])
    o['n0_factorisation'] = fac
    if 'value' in o: o['value'] = str(o['value'])
    if 'least_prime_of_each_class_pair' in o: o['least_prime_of_each_class_pair'] = {str(k): list(v) for k, v in o['least_prime_of_each_class_pair'].items()}
    for s in o.get('subgroup_sums', []): s['classes'] = [list(f) for f in s['classes']]; s['u'] = list(s['u'])
    return o

def poly_at(D, n):
    """b_u(n) itself, a polynomial in u with rational coefficients, by the same rule over the divisors of n"""
    orb = class_pairs(D); k = len(orb) - 1
    zero_m = tuple([0] * k); unit = [tuple(1 if j == i else 0 for j in range(k)) for i in range(k)]
    reps = [rep_counts(f, n) for f, m in orb]
    def a_of(d):
        t = {}
        if reps[0][d]: t[zero_m] = Fr(reps[0][d], 2)
        for i in range(1, k + 1):
            if reps[i][d]: t[unit[i - 1]] = Fr(orb[i][1] * reps[i][d], 2)
        return t
    def Om(d):
        c = 0; p = 2
        while p * p <= d:
            while d % p == 0: d //= p; c += 1
            p += 1
        return c + (1 if d > 1 else 0)
    divs = [d for d in range(2, n + 1) if n % d == 0]; b = {}
    for d in divs:
        s = pscale(a_of(d), Om(d))
        for e in divs:
            if e < d and d % e == 0 and b[e]: s = padd(s, pmul(a_of(d // e), b[e]), -Om(e))
        b[d] = pscale(s, Fr(1, Om(d)))
    return b[n]

def show(poly):
    """a polynomial as text, the terms by degree"""
    if not poly: return '0'
    out = []
    for mon, c in sorted(poly.items(), key=lambda t: (-sum(t[0]), t[0])):
        v = '*'.join(('u%d' % (i + 1)) + ('^%d' % a if a > 1 else '') for i, a in enumerate(mon) if a)
        out.append('(%s)' % c + ('*' + v if v else ''))
    return ' + '.join(out)

def controls():
    for D, want in ((-23, (48, Fr(-2))), (-15, (24, Fr(-2))), (-24, (36, Fr(-1, 2))), (-20, (36, Fr(-2))), (-31, (80, Fr(-2))),
                    (-39, (120, Fr(-2))), (-47, (168, Fr(-2))), (-55, (224, Fr(-2)))):
        A = polys_below_n0(D); print("n0 and its value at", D, ":", A['n0'], A['value'], "| the record:", want[0], want[1], "| EQUAL", (A['n0'], A['value']) == want, "|", A['routes'])
    for D in (-23, -31, -15, -24):
        print("a field of the two written proofs,", D, ":", decide(D)['verdict'])
    for D, cut in ((-15, 12), (-23, 24), (-47, 48), (-39, 40), (-84, 36)):
        print("a plant, the coefficients kept below", cut, "at", D, ":", decide(D, maxdepth=9, cut=cut)['verdict'])
    A = polys_by_patterns(-23); B = polys_by_counting(-23, Nstart=A['n0'], Nmax=A['n0']); B['polys'] = B['polys'][:-1]
    print("a plant, one polynomial of the counting route dropped at -23 : the two routes EQUAL", (B['n0'], B['value'], B['polys']) == (A['n0'], A['value'], A['polys']))

if __name__ == '__main__':
    args = sys.argv[1:]
    if not args or args[0] == 'controls': controls()
    elif args[0] == 'list':
        H, B = int(args[1]), int(args[2])
        L = [D for D in range(-5, -B, -1) if is_fundamental(D) and len(reduced_forms(D)) == H]
        print(len(L), L)
    elif args[0] == 'poly':
        print(show(poly_at(int(args[1]), int(args[2]))))
    elif args[0] == 'rows':
        import json
        for a in args[1:]: print(json.dumps(row(int(a)), sort_keys=True), flush=True)
    else:
        for a in args: print(decide(int(a)), flush=True)
