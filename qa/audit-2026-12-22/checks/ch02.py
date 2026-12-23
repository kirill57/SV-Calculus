"""Numerical and algebraic checks for the revised Chapter 2."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, cos, dist, isclose, log10, log2, pi, radians, sin, sqrt, tan

import sympy as sp

x, y, h, k, t = sp.symbols("x y h k t", real=True)


def near(value, target, tol):
    return abs(value - target) <= tol


def same(a, b):
    return sp.simplify(sp.sympify(a) - sp.sympify(b)) == 0


# ---------------------------------------------------------------- 2.1
# checkpoint-2-1-numbers-as-points-and-distances
assert 3 - (-4) == 7 and F(-4 + 3, 2) == F(-1, 2) and 3 - F(-1, 2) == F(7, 2)
# checkpoint-2-1-largest-number-below-one
assert (F(99, 100) + 1) / 2 == F(995, 1000)
# checkpoint-2-1-punctured-interval
for step, value in ((F(-1, 20), F(395, 100)), (F(1, 20), F(405, 100))):
    assert ((2 + step) ** 2 - 4) / step == value
# checkpoint-2-1-absolute-value-as-distance
assert sp.solveset(sp.Abs(x + 3) < 2, x, sp.S.Reals) == sp.Interval.open(-5, -1)
assert abs(2 + 3) == 5 and abs(-10 + 3) == 7
# checkpoint-2-1-tolerance-from-endpoints
lo, hi = F(792, 100), F(804, 100)
assert (lo + hi) / 2 == F(798, 100) and (hi - lo) / 2 == F(6, 100)
# examples 7 and 8: sample steps
assert ((2 + F(5, 1000)) ** 2 - 4) / F(5, 1000) == F(4005, 1000)
assert ((2 + F(1, 1000)) ** 3 - 8) / F(1, 1000) == F(12006001, 10**6)
assert near(0.01 / 7, 0.00143, 5e-6)
# checkpoint-2-1-inequalities-control-error
assert same(sp.expand(((1 + h) ** 3 - 1) / h), 3 + 3 * h + h**2)
assert ((1 + F(2, 1000)) ** 3 - 1) / F(2, 1000) == F(3006004, 10**6)
assert F(1, 100) / 4 == F(25, 10000)
# aside-2-1-twenty-questions
assert 2**20 == 1024 * 1024 == 1048576 > 10**6
assert F(1, 4) + F(1, 16) + F(1, 64) + F(1, 256) == F(85, 256) and 85 / 256 == 0.33203125
left, answers = F(0), []
for n in range(1, 9):
    yes = F(1, 3) >= left + F(1, 2**n)
    answers.append(int(yes))
    left += F(1, 2**n) if yes else 0
assert answers == [0, 1] * 4 and left == F(85, 256) and left < F(1, 3) < left + F(1, 256)
assert 2**30 == 1073741824 > 10**9

# ---------------------------------------------------------------- 2.2
# trapping sqrt(2)
assert F(141, 100) ** 2 == F(19881, 10000) and F(142, 100) ** 2 == F(20164, 10000)
assert F(1414, 1000) ** 2 == F(1999396, 10**6) and F(1415, 1000) ** 2 == F(2002225, 10**6)
# checkpoint-2-2-many-numbers-not-no-gaps
assert F(7, 5) ** 2 == F(196, 100) and near((10 / 7) ** 2, 2.041, 5e-4)
assert F(7 + 10, 5 + 7) == F(17, 12) and F(17, 12) ** 2 == 2 + F(1, 144)
assert F(7, 5) < F(17, 12) < F(10, 7) and near(17 / 12, 1.4167, 5e-5) and near(10 / 7, 1.4286, 5e-5)
assert abs(17 / 12 - sqrt(2)) < min(abs(1.4 - sqrt(2)), abs(10 / 7 - sqrt(2)))
# checkpoint-2-2-test-the-proof
assert 2**2 == 4 * 1**2 and 2 == 2 * 1
# aside-2-2-paper-sizes
assert F(297, 210) == F(99, 70) and 99**2 == 9801 and 2 * 70**2 == 9800 and F(80, 16) == 5
# rational counterexample: decreasing rational upper bounds
bounds = [F(142, 100), F(1415, 1000), F(14143, 10000)]
assert bounds == sorted(bounds, reverse=True) and all(b**2 > 2 for b in bounds)
# checkpoint-2-2-maximum-versus-supremum
assert [1 - F(1, 2**n) for n in range(1, 5)] == [F(1, 2), F(3, 4), F(7, 8), F(15, 16)]
# checkpoint-2-2-nested-intervals
traps = [(F(14, 10), F(15, 10)), (F(141, 100), F(142, 100)), (F(1414, 1000), F(1415, 1000)),
         (F(14142, 10**4), F(14143, 10**4)), (F(141421, 10**5), F(141422, 10**5))]
assert all(a * a < 2 < b * b for a, b in traps)
first_out = lambda q: next(i for i, (a, b) in enumerate(traps) if not a <= q <= b)
assert first_out(F(17, 12)) == 2 and first_out(F(99, 70)) == 4
# checkpoint-2-2-open-intervals-lose-the-point
assert not (0 < F(1, 100) < F(1, 100)) and 0 < F(1, 100) < F(1, 99)
# aside-2-2-cantor-dust
assert near((2 / 3) ** 20, 0.0003, 5e-6)
assert F(1, 4) == F(3, 4) * F(1, 3) == F(2, 9) + F(1, 4) * F(1, 9)
assert [F(2, 3) ** n for n in range(5)] == [1, F(2, 3), F(4, 9), F(8, 27), F(16, 81)]
# checkpoint-2-2-why-calculus-needs-reals
assert 1.375**2 == 1.890625 and 1.4375**2 == 2.06640625 and 1.4375 - 1.375 == 1 / 16
assert F(1, 2**9) > F(1, 1000) > F(1, 2**10)

# ---------------------------------------------------------------- 2.3
# checkpoint-2-3-function-is-assignment-plus-domain
assert sp.imageset(sp.Lambda(x, x**2), sp.Interval(-2, 1)) == sp.Interval(0, 4)
# checkpoint-2-3-four-ways-to-give-a-function
assert F(75 + 69, 2) == 72
# aside-2-3-genetic-code: the standard code, first base slowest, order UCAG
code = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
codons = [a + b + c for a in "UCAG" for b in "UCAG" for c in "UCAG"]
table = dict(zip(codons, code))
assert len(table) == 64 and len(set(code)) == 21 and code.count("L") == 6
assert (table["UUA"], table["CUG"], table["UGG"], table["UAA"]) == ("L", "L", "W", "*")
# checkpoint-2-3-sideways-parabola
assert set(sp.solve(y**2 - 4, y)) == {-2, 2}
# checkpoint-2-3-natural-domain
dom = sp.calculus.util.continuous_domain
assert dom(sp.sqrt(x + 2) / (x - 3), x, sp.S.Reals) == sp.Union(sp.Interval.Ropen(-2, 3), sp.Interval.open(3, sp.oo))
assert dom(1 / sp.sqrt(5 - x), x, sp.S.Reals) == sp.Interval.open(-sp.oo, 5)
# checkpoint-2-3-piecewise-one-output
assert 1**2 == 2 * 1 - 1 == 1 and 2 * 1 + 1 == 3


# checkpoint-2-3-tax-brackets
def tax(v):
    return F(v, 10) if v <= 10000 else 1000 + F(v - 10000, 5)


assert tax(9000) == 900 and tax(15000) == 2000 and tax(25000) == 4000
assert tax(20000) == 3000 == F(15, 100) * 20000
assert [v for v in range(100, 60001, 100) if tax(v) == F(15, 100) * v] == [20000]


# aside-2-3-collatz
def orbit(n):
    out = [n]
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        out.append(n)
    return out


assert orbit(7) == [7, 22, 11, 34, 17, 52, 26, 13, 40, 20, 10, 5, 16, 8, 4, 2, 1] and len(orbit(7)) - 1 == 16
assert len(orbit(27)) - 1 == 111 and max(orbit(27)) == 9232
assert orbit(9)[3] == 7 and near(2**71 / 1e21, 2.4, 0.05)
# checkpoint-2-3-difference-quotient-two-inputs
assert same((1 / (1 + h) - 1) / h, -1 / (1 + h)) and F(1, 2) - 1 == F(-1, 2)

# ---------------------------------------------------------------- 2.4
# checkpoint-2-4-vertical-versus-horizontal-scaling, with a model arch
arch = lambda v: 2 * v * (6 - v) / 9
assert arch(3) == 2 and arch(0) == arch(6) == 0 and 3 * 2 == 6 and arch(18 / 3) == 0
# aside-2-4-one-parabola and its closing question about cubics
assert same(k * (x / k) ** 2, x**2 / k) and same(k * (x / k) ** 3, x**3 / k**2)
# example 2: sin(2x) first reaches its top at pi/4
assert isclose(sin(2 * pi / 4), 1)
# example 3
assert 2 * (0 - 3) ** 2 == 18 and same(2 * (x**2 - 3), 2 * x**2 - 6)
# checkpoint-2-4-find-the-slip
assert sp.solve(2 * x - 6, x) == [3] and same(2 * (x - 3), 2 * x - 6)
# checkpoint-2-4-even-odd-symmetry
f = lambda v: v**2 - 2 * v
assert f(3) == 3 and same(f(-x), x**2 + 2 * x) and (-3) ** 2 + 2 * (-3) == 3 and -((-3) ** 2) - 2 * (-3) == -3
# checkpoint-2-4-odd-power-odd-function: center of symmetry (0, 1)
c = lambda v: v**3 + 1
assert c(1) == 2 and c(-1) == 0 and same(c(x) + c(-x), 2)
# example 6 and checkpoint-2-4-reading-a-graph
assert F(1, 5) * 4 * 1 * (-1) == F(-4, 5)
q = lambda v: v * (v - 2) ** 2
assert (q(-1), q(1), q(3)) == (-9, 1, 3)
# checkpoint-2-4-graph-suggests-not-proves
assert F(500, 20) == 25 and 25 * F(2, 1000) == F(5, 100) and 5 * F(2, 1000) == F(1, 100)

# ---------------------------------------------------------------- 2.5
# example 2
assert (3 + 1) * (5 - 2) == 12 == 15 - 1 - 2
# checkpoint-2-5-domain-of-a-quotient
assert dom(sp.sqrt(x + 1) / (x**2 - 4), x, sp.S.Reals) == sp.Union(sp.Interval.Ropen(-1, 2), sp.Interval.open(2, sp.oo))
assert F(2, 9 - 4) == F(2, 5)
# checkpoint-2-5-cancellation-hides-missing-input
g = lambda v: (v * v + v - 6) / (v - 2)
assert g(F(199, 100)) == F(499, 100) and g(F(201, 100)) == F(501, 100)
# checkpoint-2-5-composition-order
assert same(sp.Rational(9, 10) * (x - 20), sp.Rational(9, 10) * x - 18) and 90 - 20 == 70 and F(9, 10) * 80 == 72
# checkpoint-2-5-domain-of-a-composition
assert sp.solve(sp.sqrt(x) - 3, x) == [9]
# checkpoint-2-5-inverse-undoes-not-reciprocal
assert 60 * 1.5 == 90 and 60 * 90 == 5400
# aside-2-5-three-trips-home
trip = lambda v: 1 / (1 - v)
quarter = lambda v: (1 + v) / (1 - v)
assert [trip(F(2)), trip(F(-1)), trip(F(1, 2))] == [-1, F(1, 2), 2]
assert [trip(F(5)), trip(F(-1, 4)), trip(F(4, 5))] == [F(-1, 4), F(4, 5), 5]
assert same(trip(trip(x)), (x - 1) / x) and same(trip(trip(trip(x))), x)
assert [quarter(F(2)), quarter(F(-3)), quarter(F(-1, 2)), quarter(F(1, 3))] == [-3, F(-1, 2), F(1, 3), 2]
assert isclose(tan(0.3 + pi / 4), quarter(tan(0.3)))
# checkpoint-2-5-one-to-one-for-inverse
p = lambda v: (v - 2) ** 2 + 1
assert p(0) == p(4) == 5 and 2 + sqrt(5 - 1) == 4
# ex-sec-2-5-combining-functions-12
num = lambda word: [ord(ch) - 65 for ch in word]
assert num("SUM") == [18, 20, 12] and [3 * n % 26 for n in num("SUM")] == num("CIK") == [2, 8, 10]
assert [9 * n % 26 for n in num("CIK")] == num("SUM") and 27 % 26 == 1
assert len({3 * n % 26 for n in range(26)}) == 26 and 2 * 13 % 26 == 0

# ---------------------------------------------------------------- 2.6
# example 2: the scales agree at -40
assert F(9, 5) * -40 + 32 == -40
# checkpoint-2-6-linear-signature
assert near((199 - 101) / 10, 9.8, 1e-12) and near(101 + 9.8 * 35, 444, 1e-9) and near(101 / 9.8, 10.3, 0.05)
# checkpoint-2-6-leading-term
lead = lambda v: 2 * v**5 - 10 * v**2 + 3
assert lead(1) == -5 and lead(10) == 199003 and near(997 / 200000, 0.005, 1e-4)
# example 7
assert 5 + 100 / 50 == 7 and 5 + 100 / 1000 == 5.1
# vertical asymptote paragraph
assert 1 / (F(201, 100) - 2) == 100 and 1 / (F(199, 100) - 2) == -100
# checkpoint-2-6-hole-versus-asymptote
r = lambda v: (v - 3) / (v * v - 9)
assert near(float(r(F(301, 100))), 0.166, 5e-4) and r(F(-299, 100)) == 100 and r(F(-301, 100)) == -100
# example 11: slopes from the origin on the square root graph
assert isclose(1 / sqrt(0.01), 10) and isclose(1 / sqrt(0.0001), 100)
# checkpoint-2-6-distance-function
assert sqrt(4**2 + 9) == 5 and sqrt(9) == 3
# checkpoint-2-6-why-radians-matter
assert near(0.35 * 3, 1.05, 1e-12) and near(sin(0.1), 0.0998, 5e-5) and near(sin(radians(0.1)), 0.0017, 5e-5)
# checkpoint-2-6-exponential-versus-linear
assert near(1.1**10, 2.594, 5e-4)
# aside-2-6-piano
assert near(2 ** (1 / 12), 1.0595, 5e-5) and near(2 ** (7 / 12), 1.4983, 5e-5) and 2 ** (7 / 12) < 1.5
assert near(1.5**12, 129.7, 0.05) and 2**7 == 128
# example 15
assert near(log2(11), 3.459, 5e-4)
# checkpoint-2-6-logarithm-as-inverse
assert 2**5 == 32 and F(2) ** -3 == F(1, 8) and F(10) ** -3 == F(1, 1000)
# checkpoint-2-6-ph-scale
assert isclose(-log10(0.01), 2) and F(1, 100) / F(1, 10**5) == 1000 and near(log10(2), 0.30, 0.005)
# aside-2-6-benford
powers = [2**n for n in range(1000)]
assert sum(str(v)[0] == "1" for v in powers) == 301 and len(str(2**999)) == 301
assert near(999 * log10(2), 300.7, 0.05) and near(1000 / 9, 111, 0.2)
assert near(log10(2), 0.301, 5e-4) and near(log10(10 / 9), 0.046, 5e-4)
assert isclose(sum(log10(1 + 1 / d) for d in range(1, 10)), 1)

# ---------------------------------------------------------------- 2.7
# example 1 and checkpoint-2-7-model-is-a-story
assert 25 + F(5, 100) * 120 == 31
assert F(82 - 100, 3) == -6 and F(100, 6) == 16 + F(2, 3) and 100 - 6 * 20 == -20 and 100 - 6 * 5 == 70
# example 3 (tanks)
assert F(11, 10) ** 3 == F(1331, 1000)
# aside-2-7-giants-bones: area must grow like k^3, so diameter like k^(3/2)
assert 4**1.5 == 8 and 8**2 == 4**3
# checkpoint-2-7-units-pick-the-formula, units as (meters, seconds) exponents
L, G = (1, 0), (1, -2)
unit = lambda a, b, p: tuple(F(u * a + v * b) * p for u, v in zip(L, G))
assert unit(1, -1, F(1, 2)) == (0, 1) and unit(-1, 1, F(1, 2)) == (0, -1)
assert unit(1, -1, 1) == (0, 2) and unit(1, 1, F(1, 2)) == (1, -1)
# checkpoint-2-7-power-law-scaling
assert F(15, 10) ** 2 == F(9, 4) and F(9, 4) * 9 == F(2025, 100) and 3**3 == 27 and 4**1.5 == 8
# example 5
assert near(0.5 ** (30 / 8), 0.074, 5e-4) and F(1, 16) == F(625, 10000)
# checkpoint-2-7-three-doublings, including the wrong choices
assert 2 ** (15 / 5) == 8 and 1 + 35 / 5 == 8 and 2 ** (40 / 5) == 256
# aside-2-7-paper-to-the-moon
km = lambda n: 0.1 * 2**n / 1e6
assert km(41) < 384000 < km(42) and near(km(42), 440000, 500) and near(km(30), 107, 0.5)
assert near(0.1 * 2**20 / 1000, 105, 0.2) and near(0.1 * 2**10 / 10, 10, 0.3)
assert km(50) < 150e6 < km(51) and near(440000 * 2**9 / 1e6, 225, 0.5)
# figure text: the exponential overtakes 4 + 4t shortly before t = 4
cross = float(sp.nsolve(1 + t - sp.Float(1.5) ** t, t, 3.9))
assert 3.9 < cross < 4 and near(4 * 1.5**5, 30, 0.5)
# paragraphs "Where exponential growth ends"
assert near(100 * 1.5**100 / 1e19, 4, 0.1) and near(100 * 1.5**100 * 1e-12 / 1e6, 40, 1)
# checkpoint-2-7-linear-versus-exponential
A, B, C = (lambda v: 4 * v - 1), (lambda v: 3 * 2 ** (v - 1)), (lambda v: 3 * v * v)
assert [A(v) for v in range(1, 5)] == [3, 7, 11, 15] and [B(v) for v in range(1, 5)] == [3, 6, 12, 24]
assert [C(v) for v in range(1, 5)] == [3, 12, 27, 48] and (A(10), B(10), C(10)) == (39, 1536, 300)
# example 8
assert near(20 + 18 * sin(pi * 7.5 / 15), 38, 1e-12)
# checkpoint-2-7-harbor-tide
D = lambda v: 3.2 + 2 * cos(2 * pi * v / 12.4)
assert isclose(D(0), 5.2) and isclose(D(6.2), 1.2) and isclose(D(12.4 / 3), 2.2)
assert near(2 * pi / 12.4, 0.507, 5e-4) and near(12.4 / 3, 4.1, 0.05)
# ex-sec-2-7-models-before-calculus-12
ys = [sp.Rational(v, 10) for v in (20, 41, 59, 82, 98)]
quartic = sp.interpolate(list(zip(range(5), ys)), x)
assert [v - (2 + 2 * i) for i, v in enumerate(ys)] == [0, sp.Rational(1, 10), sp.Rational(-1, 10), sp.Rational(1, 5), sp.Rational(-1, 5)]
assert sp.degree(quartic, x) == 4 and quartic.subs(x, 6) == sp.Rational(-39, 10)
# checkpoint-2-7-residuals-not-exact-fit
data = [10, 14, 20, 28]
assert [v - (9 + 6 * i) for i, v in enumerate(data)] == [1, -1, -1, 1]
assert [10 + 3 * i + i * i for i in range(4)] == data and 9 + 36 == 45 and 10 + 18 + 36 == 64

# ---------------------------------------------------------------- 2.8
# example 1 and checkpoint-2-8-windows-can-lie
assert near(sqrt(6), 2.45, 5e-3)
w = lambda v: v**3 - 100 * v
assert (w(5), w(6), w(7)) == (-375, -384, -357) and w(10) == w(-10) == 0
assert min(w(v / 1000) for v in range(12001)) > -450
# checkpoint-2-8-sampling-can-miss
s = lambda v: sin(100 * pi * v)
assert all(near(s(0.005 * i), e, 1e-9) for i, e in enumerate((0, 1, 0, -1, 0)))
assert all(near(s(0.005 + 0.02 * i), 1, 1e-9) for i in range(50))
# aside-2-8-wagon-wheel
assert F(23, 24) * 360 == 345 and 24 * 15 == 360
assert all(near(sin(2 * pi * 23 * i / 24), -sin(2 * pi * i / 24), 1e-9) for i in range(48))
assert 2 < 44100 / 20000 < 2.5
# checkpoint-2-8-touch-or-miss
assert same((x - 1) ** 2 + sp.Rational(1, 10**4), x**2 - 2 * x + sp.Rational(10001, 10**4))
# example 5
cubic = lambda v: v**3 - v - 1
assert cubic(F(13, 10)) == F(-103, 1000) and cubic(F(14, 10)) == F(344, 1000)
# checkpoint-2-8-evidence-versus-proof
other = lambda v: v * v + v * (v - 1) * (v - 2)
assert [other(v) for v in range(4)] == [0, 1, 4, 15] and same((x + 1) ** 2 - (x - 1) ** 2, 4 * x)
# aside-2-8-circle-regions: formula, Pascal row, and the drawn 6-point figure
regions = lambda n: 1 + comb(n, 2) + comb(n, 4)
assert [regions(n) for n in range(1, 8)] == [1, 2, 4, 8, 16, 31, 57]
assert all(regions(n) == sum(comb(n - 1, j) for j in range(5)) for n in range(1, 30))
assert (comb(6, 2), comb(6, 4), comb(5, 2), comb(5, 4), comb(7, 2), comb(7, 4)) == (15, 15, 10, 5, 21, 35)


def crossing(a, b, c, d):
    pt = [(cos(radians(v)), sin(radians(v))) for v in (a, b, c, d)]
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = pt[0], pt[2], pt[1], pt[3]
    den = (x2 - x1) * (y4 - y3) - (y2 - y1) * (x4 - x3)
    u = ((x3 - x1) * (y4 - y3) - (y3 - y1) * (x4 - x3)) / den
    return x1 + u * (x2 - x1), y1 + u * (y2 - y1)


points = [crossing(*four) for four in combinations((45, 97, 163, 214, 279, 333), 4)]
assert len(points) == 15 and min(dist(a, b) for a, b in combinations(points, 2)) > 0.05
# example 7: the table in double precision
quotient = lambda v: (sqrt(1 + v) - 1) / v
stable = lambda v: 1 / (sqrt(1 + v) + 1)
assert [f"{quotient(10.0**-e):.8f}" for e in (4, 8, 12, 16)] == ["0.49998750", "0.50000000", "0.50004445", "0.00000000"]
assert [f"{stable(10.0**-e):.8f}" for e in (4, 8, 12, 16)] == ["0.49998750", "0.50000000", "0.50000000", "0.50000000"]
assert sp.sqrt(1 + sp.Rational(1, 10**12)) - 1 < sp.Rational(1, 10**12)
# checkpoint-2-8-roundoff-near-cancellation
assert f"{sqrt(1.0001):.3f}" == "1.000" and 1.00004999 < sqrt(1.0001) < 1.00005 and near(stable(1e-4), 0.4999875, 1e-8)

# ---------------------------------------------------------------- 2.9
# checkpoint-2-9-closeness-needs-completeness
trunc = [3, 3.1, 3.14, 3.141, 3.1415]
assert all(0 < pi - v < 10.0**-n for n, v in enumerate(trunc)) and near(pi - 3.141, 0.00059, 5e-6)
# checkpoint-2-9-function-versus-formula
assert sqrt((-3) ** 2) == 3 and (-3) ** 2 / -3 == -3
# checkpoint-2-9-graph-is-evidence
v29 = lambda v: v**2 - F(v**3, 100)
assert v29(200) == -40000 and v29(100) == 0 and all(v29(v) > 0 for v in range(-10, 11) if v)
# checkpoint-2-9-shape-of-a-limit
err29 = lambda v: abs(-1 / (1 + v) + 1)
steps29 = [F(k, 1000) for k in range(-499, 500) if k]
assert all(err29(v) == abs(v) / abs(1 + v) < 2 * abs(v) for v in steps29)
assert all(err29(v) < F(1, 100) for v in steps29 if abs(v) < F(5, 1000))

print("ch02: all checks passed")
