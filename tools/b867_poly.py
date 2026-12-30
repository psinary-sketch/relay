# -*- coding: utf-8 -*-
"""tools/b867_poly.py -- b867, (R477)(5)(d), FOR ITS PART (i) AT CT-F2 AND CT-F4: THE SEAT'S OWN COMPUTATION OF THE POLYNOMIALS.

(5)(d): "THE SEAT'S OWN COMPUTATION, by a tool of this act committed before its run, which expands the logarithm of v P + (1 − v) Q as a
series in two variables with v a symbol, in exact rational arithmetic, to total degree 5, and prints the coefficients at the patterns (1),
(1,1), (2,1), (3,1) and (4,1) as polynomials in v beside the keys' own: 3v − 1; 9v(1 − v); 9v(1 − v)(2 − 3v); −27v(v − 1)²(3v − 1);
9v(1 − v)(c³ − 2c) with c = 2 − 3v. It prints SAME or DIFFERS for each, and for the sign of the fourth on v above 1/3 other than 1 it prints
the factors. The tool reads no bank of zeros and computes nothing at a zero." And for the closing paragraph of CT-F4: "the same tool's
polynomial at the pattern (2)", set beside β_v(2) = −(9v² − 12v + 1)/2 (data/b867_keys.txt, CT-F4's NEW).

P = (1 − x)^(−2) (1 − y)^(−2) and Q = (1 + x + x²)^(−1) (1 + y + y²)^(−1), x and y standing for p₁^(−s) and p₂^(−s) at two split primes, the
local factors of ζ_K and of L(s, ψ) there; the coefficient at the pattern (a, b) is the coefficient of x^a y^b in log(v P + (1 − v) Q).
Each series is truncated at total degree 5; each coefficient is a polynomial in v with Fraction coefficients; no float is used. The
patterns are read at (a, b) and at (b, a), which the symmetry of P and Q makes equal (printed). A second reading, independent of the
symbolic one: each pattern's coefficient computed at forty rational v by the same series with v a number, set beside the key's
polynomial at the same v (a polynomial of degree at most 5 being fixed by six values). CT-F4 is struck by the author after the opening
(data/b867_amendments.json row 2), and the author's word lets this check be run and banked; no key of the Control is applied.

Writes data/b867_poly.txt (new, mode x) with `write`; `dry` prints alone.
  python -X utf8 -u tools/b867_poly.py dry|write
"""
import hashlib
import io
import os
import sys
from fractions import Fraction as Fr

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'data', 'b867_poly.txt')
DEG = 5
NL = '\n'


# ### polynomials in v: tuples of Fractions, index the power of v, trailing zeros trimmed
def pn(c):
    c = list(c)
    while c and c[-1] == 0:
        c.pop()
    return tuple(c)


def padd(a, b):
    n = max(len(a), len(b))
    return pn([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)])


def pmul(a, b):
    if not a or not b:
        return ()
    r = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return pn(r)


def pscale(a, s):
    return pn([x * s for x in a])


def peval(a, v):
    return sum((c * v ** i for i, c in enumerate(a)), Fr(0))


def pshow(a):
    if not a:
        return '0'
    t = []
    for i in range(len(a) - 1, -1, -1):
        c = a[i]
        if c == 0:
            continue
        m = '' if i == 0 else ('v' if i == 1 else 'v^%d' % i)
        cs = str(abs(c))
        if m and abs(c) == 1:
            cs = ''
        t.append(('- ' if c < 0 else '+ ') + cs + ('' if not m else ('*' if cs else '') + m))
    s = ' '.join(t)
    return s[2:] if s.startswith('+ ') else '-' + s[2:]


V = (Fr(0), Fr(1))
ONE = (Fr(1),)


# ### series in x, y truncated at total degree DEG: dict (i, j) -> polynomial in v
def sadd(a, b):
    r = dict(a)
    for k, c in b.items():
        r[k] = padd(r.get(k, ()), c)
    return dict((k, c) for k, c in r.items() if c)


def smul(a, b):
    r = {}
    for (i, j), c in a.items():
        for (k, l), d in b.items():
            if i + j + k + l <= DEG:
                r[(i + k, j + l)] = padd(r.get((i + k, j + l), ()), pmul(c, d))
    return dict((k, c) for k, c in r.items() if c)


def sscale(a, p):
    return dict((k, pmul(c, p)) for k, c in a.items() if pmul(c, p))


def one_var(coeffs, which):
    """a series in one variable (list of Fractions, index the power) as a series in x (which 0) or y (which 1)"""
    return dict((((n, 0) if which == 0 else (0, n)), (Fr(c),)) for n, c in enumerate(coeffs) if n <= DEG and c != 0)


def inv1(c):
    """1/(c0 + c1 t + ...) as a list to degree DEG, c0 = 1"""
    assert c[0] == 1
    r = [Fr(1)] + [Fr(0)] * DEG
    for n in range(1, DEG + 1):
        r[n] = -sum((Fr(c[k]) if k < len(c) else Fr(0)) * r[n - k] for k in range(1, n + 1))
    return r


def series_log(F):
    """log F for F with constant term 1, to total degree DEG: sum over k of (-1)^(k+1) (F - 1)^k / k"""
    G = dict((k, c) for k, c in F.items() if k != (0, 0))
    assert F.get((0, 0)) == ONE, F.get((0, 0))
    out, pw = {}, {(0, 0): ONE}
    for k in range(1, DEG + 1):
        pw = smul(pw, G)
        out = sadd(out, sscale(pw, (Fr((-1) ** (k + 1), k),)))
    return out


p_one = inv1([1, -2, 1])          # (1 - t)^(-2)
q_one = inv1([1, 1, 1])           # (1 + t + t^2)^(-1)
P = smul(one_var(p_one, 0), one_var(p_one, 1))
Q = smul(one_var(q_one, 0), one_var(q_one, 1))
F = sadd(sscale(P, V), sscale(Q, padd(ONE, pscale(V, -1))))
LOG = series_log(F)

# ### the keys' polynomials (data/b867_keys.txt, CT-F2's and CT-F4's NEW), written out in v
c = padd((Fr(2),), pscale(V, -3))                                   # c = 2 - 3v
v1mv = pmul(V, padd(ONE, pscale(V, -1)))                             # v(1 - v)
KEYS = [
    ('(1)', (1, 0), '3v − 1', padd(pscale(V, 3), (Fr(-1),))),
    ('(1,1)', (1, 1), '9v(1 − v)', pscale(v1mv, 9)),
    ('(2,1)', (2, 1), '9v(1 − v)(2 − 3v)', pmul(pscale(v1mv, 9), c)),
    ('(3,1)', (3, 1), '−27v(v − 1)²(3v − 1)', pmul(pmul(pscale(V, -27), pmul(padd(V, (Fr(-1),)), padd(V, (Fr(-1),)))), padd(pscale(V, 3), (Fr(-1),)))),
    ('(4,1)', (4, 1), '9v(1 − v)(c³ − 2c), c = 2 − 3v', pmul(pscale(v1mv, 9), padd(pmul(c, pmul(c, c)), pscale(c, -2)))),
    ('(2)', (2, 0), 'β_v(2) = −(9v² − 12v + 1)/2', pscale((Fr(1), Fr(-12), Fr(9)), Fr(-1, 2))),
]

L = []
out = L.append
out('b867 -- (R477)(5)(d), ITS PART (i) AT CT-F2 AND CT-F4: THE POLYNOMIALS OF THE PROOF COMPUTED AGAIN BY THE SEAT (tools/b867_poly.py, committed before its run)')
out('')
out('### log(v P + (1 − v) Q), P = (1 − x)^(−2)(1 − y)^(−2), Q = (1 + x + x²)^(−1)(1 + y + y²)^(−1), expanded in x and y to total degree %d with v a symbol,' % DEG)
out('### exact rational arithmetic (fractions.Fraction), no float; the coefficient at the pattern (a,b) is that of x^a y^b. No bank of zeros read, nothing computed at a zero.')
out('### CT-F4 is struck by the author after the opening (data/b867_amendments.json row 2); the word lets this check be run and banked; no key of the Control is applied.')
out('### the series: %d monomials of total degree 1 to %d with a coefficient not zero' % (len(LOG), DEG))
out('')
out('## THE SYMBOLIC READING, each pattern beside the key`s polynomial')
same = 0
for lab, (a, b), words, kp in KEYS:
    got = LOG.get((a, b), ())
    sym = LOG.get((b, a), ())
    ok = got == kp
    same += ok
    out('  %-6s the series: %s' % (lab, pshow(got)))
    out('         the key`s %s, expanded: %s' % (words, pshow(kp)))
    out('         at (%d,%d) and at (%d,%d) %s ; %s' % (a, b, b, a, 'EQUAL' if got == sym else 'NOT EQUAL', 'SAME' if ok else 'DIFFERS'))
out('')
out('## THE SIGN OF THE FOURTH, (3,1), ON v ABOVE 1/3 OTHER THAN 1: the factors')
k4 = KEYS[3][3]
out('  −27v(v − 1)²(3v − 1) = (−27) · v · (v − 1)² · (3v − 1): for v > 1/3, v ≠ 1: v > 0 ; (v − 1)² > 0 ; 3v − 1 > 0 ; so the product has the sign of −27, NEGATIVE')
out('  at v = 1/3 and at v = 1 it is 0 (the factor 3v − 1, the factor (v − 1)²): %s, %s' % (peval(k4, Fr(1, 3)), peval(k4, Fr(1))))
probe = [Fr(n, 7) for n in range(3, 30) if Fr(n, 7) > Fr(1, 3) and Fr(n, 7) != 1]
out('  read at %d rational v in (1/3, 30/7) other than 1, each value of the series` (3,1): negative at %d of %d' % (
    len(probe), sum(1 for v in probe if peval(LOG.get((3, 1), ()), v) < 0), len(probe)))
out('  the first, (1), 3v − 1, on v below 1/3: negative (its one root at 1/3, its slope 3); at v = 1, (1) = %s and every coefficient of the series is %s' % (
    peval(LOG.get((1, 0), ()), Fr(1)), 'AT LEAST 0' if all(peval(cc, Fr(1)) >= 0 for cc in LOG.values()) else 'NOT ALL AT LEAST 0'))
out('')
out('## THE SECOND READING, AT FORTY RATIONAL v (each side a number there, the series` polynomial and the key`s)')
pts = [Fr(n, 13) - 1 for n in range(40)]
agree = 0
for lab, (a, b), words, kp in KEYS:
    g = LOG.get((a, b), ())
    n_ok = sum(1 for v in pts if peval(g, v) == peval(kp, v))
    agree += n_ok == len(pts)
    out('  %-6s %d of %d values equal' % (lab, n_ok, len(pts)))
out('')
TXT_BODY = NL.join(L)
out('### ### **THE POLYNOMIALS OF (5)(d): %d PATTERNS ; SAME %d ; DIFFERS %d ; THE FORTY VALUES EQUAL AT %d OF %d ; THE FOURTH NEGATIVE ON v > 1/3, v ≠ 1, BY ITS FACTORS ; '
    'EXACT ARITHMETIC, NO FLOAT, NO BANK OF ZEROS READ.**' % (len(KEYS), same, len(KEYS) - same, agree, len(KEYS)))
TXT = NL.join(L) + NL
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
print(TXT)
if sys.argv[1:] == ['write']:
    with io.open(OUT, 'x', encoding='utf-8', newline='\n') as fh:
        fh.write(TXT)
    b = open(OUT, 'rb').read()
    print('written data/b867_poly.txt %d bytes sha256 %s, read back %s' % (len(b), hashlib.sha256(b).hexdigest()[:16], 'EQUAL' if b == TXT.encode('utf-8') else 'DIFFERS'))
elif sys.argv[1:] != ['dry']:
    sys.exit('usage: dry|write')
