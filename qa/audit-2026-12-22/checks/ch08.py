"""Numerical and algebraic checks for the revised Chapter 8."""
from fractions import Fraction as F
from itertools import product
from math import ceil, gcd, pi, sin, sqrt

import mpmath as mp
import sympy as sp

x, n, r, s, h = sp.symbols("x n r s h", positive=True)
i, k = sp.symbols("i k", integer=True, positive=True)


def near(value, target, tol):
    return abs(value - target) <= tol


def left(f, a, b, m):
    w = F(b - a) / m
    return sum(f(a + j * w) for j in range(m)) * w


def right(f, a, b, m):
    w = F(b - a) / m
    return sum(f(a + j * w) for j in range(1, m + 1)) * w


def mid(f, a, b, m):
    w = F(b - a) / m
    return sum(f(a + (j + F(1, 2)) * w) for j in range(m)) * w


def sq(t):
    return t * t


# ---------------------------------------------------------------- 8.1
# ex 1 and ex 2 (train, cyclist with average check)
assert 12 + 50 * F(5, 2) == 137
assert 12 * F(1, 2) + 18 + 10 * F(1, 2) == 29 and F(29, 2) == F("14.5")
# checkpoint-8-1-rectangle-as-displacement: 12 km/h for 30 min
assert 12 * 30 == 360 and 12 * F(30, 60) == 6
# checkpoint-8-1-recover-a-velocity
assert (156 - 45 * 2) / F(3, 2) == 44 and F(156, 4) == 39
# sampled speeds in the text: left, midpoint, right
assert F(20 + 28 + 34 + 38, 2) == 60 and F(24 + 31 + 36 + 39, 2) == 65 and F(28 + 34 + 38 + 40, 2) == 70
# checkpoint-8-1-rectangular-estimation: braking train
v = [30, 22, 12, 0]
assert 4 * sum(v[:-1]) == 256 and 4 * sum(v[1:]) == 136 and 256 - 136 == 4 * 30
# aside-8-1-first-velocity-graph: 48 m, and the closing question (trapezoid, 64 m)
assert F(1, 2) * 8 * 12 == 48 == 6 * 8 and F(4 + 12, 2) * 8 == 64
# checkpoint-8-1-signed-versus-total, including the wrong choice 50
assert 6 * 10 - 4 * 15 == 0 and 6 * 10 + 4 * 15 == 120 and (6 - 4) * 25 == 50

# ---------------------------------------------------------------- 8.2
# text table for x^2 on [0,2]
assert [left(sq, 0, 2, m) for m in (4, 8, 16)] == [F("1.75"), F("2.1875"), F("2.421875")]
assert [right(sq, 0, 2, m) for m in (4, 8, 16)] == [F("3.75"), F("3.1875"), F("2.921875")]
assert mid(sq, 0, 2, 4) == F("2.625")
# checkpoint-8-2-thin-rectangles: 4 - x^2
assert left(lambda t: 4 - t * t, 0, 2, 2) == 7 and left(lambda t: 4 - t * t, 0, 2, 4) == F("6.25")
assert sp.integrate(4 - x**2, (x, 0, 2)) == sp.Rational(16, 3)
# checkpoint-8-2-sample-choice: 1/x on [1,2]
inv = lambda t: 1 / F(t)
assert near(float(left(inv, 1, 2, 2)), 0.8333, 5e-5) and near(float(right(inv, 1, 2, 2)), 0.5833, 5e-5)
assert near(float(mid(inv, 1, 2, 2)), 0.6857, 5e-5) and near(float(mp.log(2)), 0.6931, 5e-5)
assert near(0.6931 - 0.6857, 0.007, 5e-4)
# checkpoint-8-2-left-equals-right: x^2 on [-1,1]
assert left(sq, -1, 1, 2) == 1 == right(sq, -1, 1, 2) and sp.integrate(x**2, (x, -1, 1)) < 1
# checkpoint-8-2-squeezing-idea: x^2 on [1,2]
assert (left(sq, 1, 2, 1), right(sq, 1, 2, 1)) == (1, 4)
assert (left(sq, 1, 2, 2), right(sq, 1, 2, 2)) == (F("1.625"), F("3.125"))
assert F("1.625") < 2 < 2.5 < F("3.125") < F("3.2")
assert F("1.625") < F(7, 3) < F("3.125") and sp.integrate(x**2, (x, 1, 2)) == sp.Rational(7, 3)
# checkpoint-8-2-gap-formula: 200, and the wrong choices 100 and 240
assert F(2, 200) * 5 == F("0.05") and F(2, 199) * 5 > F("0.05")
assert F(1, 100) * 5 == F("0.05") and F(2, 240) * 6 == F("0.05")
# checkpoint-8-2-area-as-limit: 3x on [0,1]
for m in (3, 10, 100):
    assert right(lambda t: 3 * t, 0, 1, m) == F(3 * (m + 1), 2 * m)
assert F(33, 20) == F("1.65") and F(303, 200) == F("1.515")
# aside-8-2-archimedes-triangles: triangle area d^3, folding identity, 4/3, and 8/3
u, d = sp.symbols("u d", positive=True)
p1, p2, p3 = [(q, 1 - q**2) for q in (u - d, u, u + d)]
area = sp.Matrix([[p2[0] - p1[0], p2[1] - p1[1]], [p3[0] - p1[0], p3[1] - p1[1]]]).det() / 2
assert sp.simplify(sp.Abs(sp.expand(area)) - d**3) == 0
for m in range(6):
    assert sum(F(1, 4**j) for j in range(m + 1)) + F(1, 3 * 4**m) == F(4, 3)
assert sp.integrate(1 - x**2, (x, -1, 1)) == sp.Rational(4, 3) and 8 * F(1, 3) == F(8, 3)
assert F("2.421875") < F(8, 3) < F("2.921875")

# ---------------------------------------------------------------- 8.3
# checkpoint-8-3-dummy-index
assert sum((j + 1) ** 2 for j in range(5)) == 55 == sum(j * j for j in range(1, 6))
assert sum(j * j for j in range(5)) == 30 and sum(j * j for j in range(2, 7)) == 90
# checkpoint-8-3-sigma-is-a-name
assert left(inv, 1, 3, 4) == F(77, 60) and near(77 / 60, 1.283, 5e-4)
# ex 5 and ex 6 with their checks
assert 50 * 101 == 5050 == sum(range(1, 101))
assert (3 * 1 + 2) + (3 * 2 + 2) == 13 == F(3 * 4 + 7 * 2, 2)
# checkpoint-8-3-theater-seats
assert sum(2 * j + 12 for j in range(1, 21)) == 660 and 14 + 52 == 66 and 2 * 20 + 12 == 52
# checkpoint-8-3-sum-rules-survive
a, b = (1, 2, 3), (4, 0, -1)
assert [2 * p + q for p, q in zip(a, b)] == [6, 4, 5] and sum((6, 4, 5)) == 2 * sum(a) + sum(b) == 15
assert sum(p * q for p, q in zip(a, b)) == 1 and sum(a) * sum(b) == 18
# checkpoint-8-3-tournament
assert sum(F(64, 2**j) for j in range(7)) == 127
# derivation of the sum of squares, intermediate line
lhs = (n + 1) ** 3 - (n + 1) - 3 * n * (n + 1) / 2
assert sp.expand(lhs - (n + 1) * (n**2 + 2 * n - 3 * n / 2)) == 0
assert sp.expand(lhs - n * (n + 1) * (2 * n + 1) / 2) == 0
# aside-8-3-square-of-cubes, with 5^3 = 21+23+25+27+29
T = lambda m: m * (m + 1) // 2
assert all(T(m) ** 2 - T(m - 1) ** 2 == m**3 and T(m) + T(m - 1) == m * m for m in range(1, 30))
odd = [2 * j - 1 for j in range(1, 60)]
assert all(sum(odd[T(m - 1):T(m)]) == m**3 for m in range(1, 9))
assert odd[1:3] == [3, 5] and odd[3:6] == [7, 9, 11] and odd[10:15] == [21, 23, 25, 27, 29]
# ex 9 check at n = 1; ex 12 left and right sums
assert 4 - 3 + 2 == 3
assert all(right(sq, 0, 2, m) - left(sq, 0, 2, m) == F(8, m) for m in (5, 16))
assert all(right(sq, 0, 2, m) == F(4, 3) * (2 + F(3, m) + F(1, m * m)) for m in (5, 16))
# checkpoint-8-3-rectangular-sum-becomes-integral
assert all(right(lambda t: 5 + t, 0, 2, m) == 12 + F(2, m) == right(lambda t: t, 5, 7, m) for m in (3, 10))

# ---------------------------------------------------------------- 8.4
# checkpoint-8-4-partitions-and-samples
P, S = [0, 1, F(3, 2), 3, 4], [F(1, 2), 1, 2, 4]
assert all(P[j] <= S[j] <= P[j + 1] for j in range(4))
assert sum(S[j] ** 2 * (P[j + 1] - P[j]) for j in range(4)) == F("22.75")
assert max(P[j + 1] - P[j] for j in range(4)) == F(3, 2)
# ex 1
assert right(lambda t: 1 + t * t, 0, 2, 4) == F(23, 4)
# checkpoint-8-4-same-integral: the four choices really differ
I0 = sp.integrate(sp.sqrt(x), (x, 1, 4))
assert I0 == sp.Rational(14, 3) and sp.integrate(sp.sqrt(x), (x, 0, 3)) < I0
assert sp.simplify(sp.integrate(sp.sqrt(x + 1), (x, 0, 3)) - I0) == 0
# checkpoint-8-4-common-limit: one half left uncut
half = lambda m: right(lambda t: t, 0, F(1, 2), m) + F(1, 2)
assert half(1000) == F(1, 8) * (1 + F(1, 1000)) + F(1, 2) and F(1, 8) + F(1, 2) == F(5, 8)
# checkpoint-8-4-cube-from-definition
assert all(right(lambda t: t**3, 0, 1, m) == F(1, 4) * (1 + F(1, m)) ** 2 for m in (2, 7))
# aside-8-4-fermat-partition: finite sum formula, limits, sample values, p = 1/2
for p in (1, 2, 5):
    rr, m = F(9, 10), 7
    cuts = [rr**j for j in range(m + 1)] + [F(0)]
    direct = sum(cuts[j] ** p * (cuts[j] - cuts[j + 1]) for j in range(m + 1))
    formula = (1 - rr) * (1 - rr ** (m * (p + 1))) / (1 - rr ** (p + 1)) + rr ** (m * (p + 1))
    assert direct == formula
    assert (1 - rr) / (1 - rr ** (p + 1)) == 1 / sum(rr**j for j in range(p + 1))
assert near(1 / 2.71, 0.369, 5e-4) and near(1 / (1 + 0.99 + 0.99**2), 0.337, 5e-4)
assert near(1 + 0.99 + 0.99**2, 2.9701, 1e-9)
assert sp.limit((1 - s**2) / (1 - s**3), s, 1) == sp.Rational(2, 3) == sp.integrate(sp.sqrt(x), (x, 0, 1))
# checkpoint-8-4-sample-should-not-matter
L4 = 1 + sqrt(2) + sqrt(3)
assert near(L4, 4.15, 0.005) and near(L4 + 2, 6.15, 0.005) and F(8, 1000) == F("0.008")
# checkpoint-8-4-integrability-is-strong
assert (3 * 2, 1 * 2, 3 * 1 + 1 * 1) == (6, 2, 4)

# ---------------------------------------------------------------- 8.5
# checkpoint-8-5-signed-accumulation
assert near(2 * pi - 6, 0.283, 5e-4) and near(2 * pi + 6, 12.283, 5e-4)
# checkpoint-8-5-two-reasons-for-zero: tank
t = sp.symbols("t", real=True)
assert sp.integrate(t - 3, (t, 0, 3)) == sp.Rational(-9, 2) and 20 - F(9, 2) == F("15.5")
assert sp.integrate(t - 3, (t, 0, 6)) == 0 and sp.integrate(sp.Abs(t - 3), (t, 0, 6)) == 9
# checkpoint-8-5-displacement-versus-distance
assert sp.integrate(4 - 2 * t, (t, 0, 5)) == -5 and sp.integrate(sp.Abs(4 - 2 * t), (t, 0, 5)) == 13
assert sp.integrate(4 - 2 * t, (t, 0, 2)) == 4
# ex-sec-8-5-forest-carbon-day
day = sp.integrate(-t / 3, (t, 0, 6)) + sp.integrate(-(12 - t) / 3, (t, 6, 12))
assert day == -12 and near(-12 + 0.4 * 12, -7.2, 1e-9) and near(12 + 4.8, 16.8, 1e-9)
assert near(7.2 * 12 / 44, 2, 0.05)
# checkpoint-8-5-net-versus-total
assert (4 - 7, 4 + 7) == (-3, 11)
# aside-8-5-random-walk: mean square is n
for m in range(1, 9):
    outcomes = [sum(e) ** 2 for e in product((1, -1), repeat=m)]
    assert F(sum(outcomes), len(outcomes)) == m
assert sqrt(10000) == 100

# ---------------------------------------------------------------- 8.6
# checkpoint-8-6-linearity-from-sums
assert 3 * 5 - 4 * (-2) + 2 * 3 == 29 and sp.integrate(x**2, (x, 0, 2)) == sp.Rational(8, 3) != 4
# ex 2 trapezoid check; ex 3 numbers
assert F(1, 2) * (3 + 11) * 4 == 28 and 7 - 10 == -3
# checkpoint-8-6-additivity-and-orientation
assert (12 - 5, 12 - 5 - 4) == (7, 3)
# checkpoint-8-6-bound-and-split
I1 = mp.quad(lambda q: mp.sqrt(1 + q**3), [0, 1, 2])
assert near(I1, 3.241, 5e-4) and 1 + sqrt(2) < I1 < 3 + sqrt(2)
assert near(1 + sqrt(2), 2.41, 5e-3) and near(3 + sqrt(2), 4.41, 5e-3)
# checkpoint-8-6-average-value: 10:40 and 17:20
assert F(1, 2) * 28 * 8 == 112 and F(1, 2) * 34 * 4 == 68 and F(180, 12) == 15
assert 6 * 60 + F(15 - 8) / F(3, 2) * 60 == 10 * 60 + 40 and 14 * 60 + F(20 - 15) / F(3, 2) * 60 == 17 * 60 + 20
# aside-8-6-what-120-volts-means, with the answer for 230 V (about 325 V)
assert near(120 * sqrt(2), 170, 0.5) and near(230 * sqrt(2), 325, 0.5)
assert sp.integrate(sp.sin(t) ** 2, (t, 0, 2 * sp.pi)) / (2 * sp.pi) == sp.Rational(1, 2)
# checkpoint-8-6-symmetry
assert sp.integrate(t**2 * sp.sin(t), (t, -3, 3)) == 0 and sp.integrate(t**3 + 1, (t, -3, 3)) == 6
assert sp.integrate(sp.Abs(t), (t, -3, 3)) == 9 and sp.integrate(t**5, (t, -2, 3)) == sp.integrate(t**5, (t, 2, 3)) > 0
# checkpoint-8-6-half-disk-in-disguise
assert near(mp.quad(lambda q: (q**3 + 2) * mp.sqrt(9 - q**2), [-3, 0, 3]), 9 * mp.pi, 1e-9)
# ex 11
assert sp.integrate(t**2 + 3, (t, -2, 2)) == sp.Rational(52, 3) and near(52 / 3, 17.3, 0.05)

# ---------------------------------------------------------------- 8.7
# checkpoint-8-7-upper-lower-test
low = 0 + 0 + 1
up = 1 + 1 + 4
assert (low, up, up - low) == (1, 6, 5)
low2, up2 = F(1, 2) * 1 + F(1, 2) * F(9, 4), 2 + F(1, 2) * F(9, 4) + F(1, 2) * 4
assert (low2, up2, up2 - low2) == (F("1.625"), F("5.125"), F("3.5"))
# checkpoint-8-7-continuous-are-integrable
assert near(100 * pi**2, 986.96, 5e-3) and ceil(100 * pi**2) == 987 and pi**2 / 987 < 0.01
xs = [j * pi / 50 for j in range(51)]
gap = sum((max(sin(xs[j]), sin(xs[j + 1]), 1 if xs[j] <= pi / 2 <= xs[j + 1] else 0)
           - min(sin(xs[j]), sin(xs[j + 1]))) * pi / 50 for j in range(50))
assert gap <= pi**2 / 50
# ex 6
assert F(1, 2) + F(7, 2) == 4
# checkpoint-8-7-jumps-and-finitely-many-values
dl = F(1, 3001)
assert (2 - dl) + dl + 12 == 14 and (2 - dl) + 4 * dl + 12 == 14 + 3 * dl and 3 * dl < F("0.001")
# checkpoint-8-7-bounded-not-enough: right sums of y = x stay at or above 1/2
assert all(right(lambda q: q, 0, 1, m) >= F(1, 2) for m in range(1, 40))
# aside-8-7-raindrops-on-a-ruler: 7 points above 0.2, 29 above 0.1
count = lambda level: sum(1 for q in range(1, 100) for p in range(q + 1) if gcd(p, q) == 1 and F(1, q) > level)
assert count(F(1, 5)) == 7 and count(F(1, 10)) == 29
assert near(0.01 + 0.2, 0.21, 1e-12)

# ---------------------------------------------------------------- 8.8
# table of estimates for 1 + x^2 on [0,2]
f = lambda q: 1 + q * q
table = {4: (3.75, 5.75, 4.625, 4.75), 8: (4.1875, 5.1875, 4.65625, 4.6875),
         16: (4.421875, 4.921875, 4.664063, 4.671875), 32: (4.542969, 4.792969, 4.666016, 4.667969)}
for m, row in table.items():
    lft, rgt = left(f, 0, 2, m), right(f, 0, 2, m)
    for value, printed in zip((lft, rgt, mid(f, 0, 2, m), (lft + rgt) / 2), row):
        assert near(float(value), printed, 5.1e-7)
# checkpoint-8-8-integral-as-limit-of-sums
q4 = sum(sqrt(4 - (j / 2) ** 2) / 2 for j in range(1, 5))
assert near(q4, 2.50, 0.005) and near(mp.quad(lambda q: mp.sqrt(4 - q * q), [0, 2]), mp.pi, 1e-9)
# checkpoint-8-8-signed-versus-total
assert (2 * 6, -3 * 5, F(3, 2) * 4) == (12, -15, 6) and 12 - 15 + 6 == 3 and 12 + 15 + 6 == 33
assert 18 * F("0.20") - 15 * F("0.05") == F("2.85") and 3 * F("0.20") == F("0.60")
# checkpoint-8-8-properties-from-sums: test with an explicit even function a + b x^2
A, B = sp.symbols("A B")
sol = sp.solve([sp.integrate(A + B * t**2, (t, 0, 4)) - 6, sp.integrate(A + B * t**2, (t, 0, 1)) - 2], [A, B])
g = (A + B * t**2).subs(sol)
assert [sp.integrate(g, (t, *lim)) for lim in ((1, 4), (-4, 4), (-1, 4))] == [4, 12, 8]
assert sp.integrate(2 * g - t**3 + 1, (t, -4, 4)) == 32 and F(12, 8) == F("1.5")
# checkpoint-8-8-when-is-accumulation-largest
assert sp.expand(sp.integrate(6 - 2 * t, (t, 0, x)) - (6 * x - x**2)) == 0 and 6 * 3 - 9 == 9

print("ch08: all checks passed")
