# THE POLYNOMIALS OF THE TWO PROOFS AND THE LEAST INDEX MEMBER BY MEMBER, SET BESIDE THE ROUTINE'S OWN.
# Part 3 of the delivery of (R479), the navigator's, workspace grade, 30 December 2026. The Python standard library alone.
# Every number is a whole number or a Fraction; no floating point is used. It reads no bank and writes no file: it prints.
#
# WHAT IT DOES. The keys of (R479) write, in The Control at Discriminant -23, polynomials in the one weight u at class
# numbers 2 and 3, and where the least index with a negative coefficient falls for each real u at -23. This file states
# each of those as the keys state it and sets it beside what the routine of (R478), committed as tools/b868_family.py,
# returns for the same index by its own rule over the divisors (poly_at) and over the indices below n0
# (least_negative_index_of). It prints SAME or DIFFERS, AS WANTED or NOT AS WANTED, a line each, and a foot.
#
# USE:   python3 -I <this file> [PATH OF THE ROUTINE]
#        with no path the routine is read from b868_family.py beside this file.
import sys, os, importlib.util
from fractions import Fraction as Fr

here = os.path.dirname(os.path.abspath(__file__))
path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, 'b868_family.py')
spec = importlib.util.spec_from_file_location('family', path); fam = importlib.util.module_from_spec(spec); spec.loader.exec_module(fam)

# ---------------------------------------------------------------- polynomials in one weight, as lists of coefficients
def P(*c): return [Fr(x) for x in c]                       # P(a0, a1, a2) = a0 + a1 u + a2 u^2
def mul(a, b):
    r = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] += x * y
    return r
def prod(*fs):
    r = P(1)
    for f in fs: r = mul(r, f)
    return r
def scale(a, s): return [x * Fr(s) for x in a]
def trim(a):
    a = list(a)
    while a and a[-1] == 0: a.pop()
    return a
def of_routine(poly):                                      # the routine's {exponent tuple: coefficient} in one weight
    n = max([m[0] for m in poly] + [0]); r = [Fr(0)] * (n + 1)
    for m, c in poly.items():
        assert len(m) == 1, 'more than one weight'; r[m[0]] += c
    return trim(r)
def text(a):
    a = trim(a)
    if not a: return '0'
    return ' + '.join('(%s)' % c + ('' if i == 0 else '*u' if i == 1 else '*u^%d' % i) for i, c in reversed(list(enumerate(a))) if c)

u = P(0, 1); one_minus_u = P(1, -1); one_plus_2u = P(1, 2); one_minus_2u = P(1, -2); one_minus_4u = P(1, -4); u_minus_1 = P(-1, 1)
B = {  # the patterns of class number 3 as the keys write them
 (1,):      scale(u, 2),                                                        # 2u
 (2,):      P(1, 2, -2),                                                        # 1 + 2u - 2u^2
 (4,):      scale(P(-1, 4, 4, -16, 8), Fr(-1, 2)),                              # -(8u^4 - 16u^3 + 4u^2 + 4u - 1)/2
 (1, 1):    scale(prod(one_minus_u, one_plus_2u), 2),                           # 2(1 - u)(1 + 2u)
 (2, 1):    scale(prod(one_minus_u, one_plus_2u, one_minus_2u), 2),             # 2(1 - u)(1 + 2u)(1 - 2u)
 (3, 1):    scale(prod(u, one_plus_2u, u_minus_1, u_minus_1), -8),              # -8u(2u + 1)(u - 1)^2
 (4, 1):    scale(prod(one_minus_u, one_plus_2u, one_minus_2u, P(-1, -4, 4)), 2),   # 2(1 - u)(1 + 2u)(1 - 2u)(4u^2 - 4u - 1)
 (1, 1, 1): scale(prod(one_minus_u, one_plus_2u, one_minus_4u), 2),             # 2(1 - u)(1 + 2u)(1 - 4u)
}
ok = bad = 0
def line(tag, same, body):
    global ok, bad
    ok += 1 if same else 0; bad += 0 if same else 1
    print('  %s -- %s ; %s' % (tag, 'SAME' if same else 'DIFFERS', body))

def primes_from(D, want, principal):
    """the least primes p with chi_D(p) not -1 whose prime ideals are, or are not, principal; with e = 2 split, 1 ramified"""
    f0 = fam.class_pairs(D)[0][0]; out = []; N = 64
    while len(out) < want:
        N *= 4; r0 = fam.rep_counts(f0, N); out = []
        for p in fam.primes_upto(N):
            k = fam.kron(D, p)
            if k == -1: continue
            if (r0[p] > 0) == principal: out.append((p, 2 if k == 1 else 1))
            if len(out) == want: break
    return out

H3 = [-23, -31, -59, -83, -107, -139, -211, -283, -307, -331, -379, -499, -547, -643, -883, -907]
H2 = [-15, -20, -24, -35, -40, -51, -52, -88, -91, -115, -123, -148, -187, -232, -235, -267, -403, -427]

print('## (P-1) CLASS NUMBER 3, AT EACH OF THE SIXTEEN FIELDS: the polynomial of each pattern at the least integer that carries it')
for D in H3:
    assert len(fam.reduced_forms(D)) == 3, D
    (p1, _), (p2, _), (p3, _) = primes_from(D, 3, False)
    n0 = fam.polys_below_n0(D)['n0']; law = min(p1 ** 4 * p2, p1 * p1 * p2 * p3)
    at = {(1,): p1, (2,): p1 ** 2, (4,): p1 ** 4, (1, 1): p1 * p2, (2, 1): p1 * p1 * p2, (3, 1): p1 ** 3 * p2, (4, 1): p1 ** 4 * p2, (1, 1, 1): p1 * p2 * p3}
    res = {k: of_routine(fam.poly_at(D, n)) == trim(B[k]) for k, n in at.items()}
    line('%d: p1 %d, p2 %d, p3 %d ; n0 %d' % (D, p1, p2, p3, n0), all(res.values()) and n0 == law and p1 ** 3 * p2 < n0,
         'the eight patterns %s ; n0 the law`s %s ; p1^3 p2 = %d below n0 %s' % (' '.join('%s:%s' % (''.join(map(str, k)), 'S' if v else 'D') for k, v in res.items()), n0 == law, p1 ** 3 * p2, p1 ** 3 * p2 < n0))
print('  as the keys write them, by the patterns: ' + ' ; '.join('%s: %s' % (','.join(map(str, k)), text(v)) for k, v in B.items()))

print('## (P-2) CLASS NUMBER 2, AT EACH OF THE EIGHTEEN FIELDS: the three polynomials, the two coefficients of the principal form`s member and the bounds on n0')
for D in H2:
    assert len(fam.reduced_forms(D)) == 2, D
    (q1, e1), (q2, e2) = primes_from(D, 2, False)
    n0 = fam.polys_below_n0(D)['n0']
    w = {'q1': scale(u, e1), 'q1q2': scale(P(1, 0, -1), e1 * e2), 'q1^2q2': scale(P(0, -1, 0, 1), e1 * e1 * e2)}
    got = {'q1': of_routine(fam.poly_at(D, q1)), 'q1q2': of_routine(fam.poly_at(D, q1 * q2)), 'q1^2q2': of_routine(fam.poly_at(D, q1 * q1 * q2))}
    three = all(got[k] == trim(w[k]) for k in w)
    c31 = fam.val(fam.poly_at(D, q1 ** 3 * q2), (Fr(0),)); c22 = fam.val(fam.poly_at(D, q1 * q1 * q2 * q2), (Fr(0),))
    two = c31 == Fr(e1 * e2 * (1 - e1 * e1), 3) and c22 == Fr(-e1 * e1 * e2 * e2, 2)
    bounds = q1 * q1 * q2 < q1 ** 3 * q2 <= n0 <= q1 * q1 * q2 * q2 and (e1 == 1 or n0 == q1 ** 3 * q2)
    line('%d: q1 %d (e1 %d), q2 %d (e2 %d) ; n0 %d' % (D, q1, e1, q2, e2, n0), three and two and bounds,
         'the three polynomials %s ; at u = 0 the coefficient at q1^3 q2 %s and at q1^2 q2^2 %s, as e1 e2 (1 - e1^2)/3 and -e1^2 e2^2/2 %s ; q1^2 q2 < q1^3 q2 <= n0 <= q1^2 q2^2, and n0 = q1^3 q2 where q1 splits %s' % (three, c31, c22, two, bounds))

print('## (P-3) AT -23, THE LEAST INDEX WITH A NEGATIVE COEFFICIENT, MEMBER BY MEMBER, at a rational u of each stretch and beside each end')
W = [('-3', 2), ('-1/2', 2), ('-1/1000', 2), ('0', None), ('1/1000', 24), ('6/25', 24), ('2411/10000', 24), ('2412/10000', 16), ('1/4', 16), ('1/2', 16),
     ('501/1000', 12), ('3/4', 12), ('999/1000', 12), ('1', None), ('1001/1000', 6), ('13/10', 6), ('1366/1000', 6), ('1367/1000', 4), ('2', 4), ('10', 4)]
for s, want in W:
    got, n0 = fam.least_negative_index_of(-23, (Fr(s),))
    line('u = %s' % s, got == want and n0 == 48, 'the least index below n0 = %d with a negative coefficient: %s ; wanted %s' % (n0, got, want))
b48 = fam.val(fam.poly_at(-23, 48), (Fr(0),)); line('u = 0 at n0', b48 == -2, 'b_0(48) = %s ; wanted -2' % b48)

print('## (P-4) THE TWO ENDS THAT ARE NOT RATIONAL, in exact arithmetic over the rationals with the square roots of 2 and 3 adjoined')
class Q23:                                                 # a + b sqrt2 + c sqrt3 + d sqrt6
    def __init__(s, a=0, b=0, c=0, d=0): s.v = (Fr(a), Fr(b), Fr(c), Fr(d))
    def __add__(s, o): return Q23(*[x + y for x, y in zip(s.v, o.v)])
    def __mul__(s, o):
        a, b, c, d = s.v; e, f, g, h = o.v
        return Q23(a * e + 2 * b * f + 3 * c * g + 6 * d * h, a * f + b * e + 3 * c * h + 3 * d * g, a * g + c * e + 2 * b * h + 2 * d * f, a * h + d * e + b * g + c * f)
    def zero(s): return all(x == 0 for x in s.v)
def at(poly, x):
    r = Q23()
    for c in reversed(poly): r = r * x + Q23(c)
    return r
u0 = Q23(Fr(1, 2), Fr(1, 4), 0, Fr(-1, 4)); u1 = Q23(Fr(1, 2), 0, Fr(1, 2), 0)
line('u0 = (2 + sqrt2 - sqrt6)/4', at(B[(4,)], u0).zero() and Fr(2411, 10000) < Fr(24118, 100000) < Fr(2412, 10000) and fam.val(fam.poly_at(-23, 16), (Fr(2411, 10000),)) > 0 > fam.val(fam.poly_at(-23, 16), (Fr(2412, 10000),)),
     'a root of the polynomial of the pattern (4), exactly ; that polynomial positive at 2411/10000 and negative at 2412/10000')
line('(1 + sqrt3)/2', at(B[(2,)], u1).zero() and fam.val(fam.poly_at(-23, 4), (Fr(1366, 1000),)) > 0 > fam.val(fam.poly_at(-23, 4), (Fr(1367, 1000),)),
     'a root of the polynomial of the pattern (2), exactly ; that polynomial positive at 1366/1000 and negative at 1367/1000')

print('### ### **THE POLYNOMIALS AND THE LEAST INDEX: LINES %d ; SAME %d ; DIFFERS %d ; %s.**' % (ok + bad, ok, bad, 'AS WANTED' if bad == 0 else 'NOT AS WANTED'))
