"""Checks for every new number, formula, and answer in Appendices A, B, and C.

Run from the project root: python qa/audit-2026-12-22/checks/appABC.py
"""
from fractions import Fraction as F
from itertools import product
from math import acos, asin, atan, atan2, cos, degrees, isclose, pi, prod, radians, sin, sqrt, tan

import sympy as sp

x, y, h, a, b, c, m, n, t, u = sp.symbols("x y h a b c m n t u", real=True)
k, N = sp.symbols("k N", integer=True, positive=True)


def zero(expr):
    assert sp.simplify(sp.expand(expr)) == 0, expr


def near(value, claim, tol):
    assert abs(float(value) - claim) <= tol, (float(value), claim)


# ---------------------------------------------------------------- A.1
# checkpoint-a-1-count-the-solutions
assert set(sp.solve(x**3 - 4 * x, x)) == {0, 2, -2}
# ex 7: numerical value of the difference quotient at h = 0.1
assert F(441, 100) - 4 == F(41, 100) and (F(441, 100) - 4) / F(1, 10) == F(41, 10)
# ex 8 and 9: completed squares and the check of the minimum
zero(x**2 - 6 * x + 10 - ((x - 3) ** 2 + 1))
zero(2 * x**2 + 8 * x - 5 - (2 * (x + 2) ** 2 - 13))
assert 2 * (-2) ** 2 + 8 * (-2) - 5 == -13
# aside-a-1-completing-a-real-square, and its closing question (corner 9, x = 2)
assert 39 + 25 == 64 and 3**2 + 10 * 3 == 39 and (-13) ** 2 + 10 * (-13) == 39
assert set(sp.solve(x**2 + 6 * x - 16, x)) == {2, -8} and 16 + 9 == 25
# checkpoint-a-1-minus-sign-in-front
zero(5 + 4 * x - x**2 - (9 - (x - 2) ** 2))
assert 5 + 8 - 4 == 9
# derivation of the quadratic formula, and the decimals in ex 10
zero(b**2 / (4 * a**2) - c / a - (b**2 - 4 * a * c) / (4 * a**2))
near((-4 + sqrt(26)) / 2, 0.55, 0.005)
near((-4 - sqrt(26)) / 2, -4.55, 0.005)

# ---------------------------------------------------------------- A.2
# note on canceling: values at x = 3
assert F(9 - 1, 3 - 1) == 4 and F(9, 3) == 3
# ex 2: check at x = 1
assert 2 + F(3, 2) == F(7, 2) == F(5 + 2, 2)
# aside-a-2-harmonic-mean: hoses of 3 and 6 hours, the gap, the ceiling 2a
assert F(1, 3) + F(1, 6) == F(1, 2) and 2 / (F(1, 3) + F(1, 6)) == 4
zero((a + b) / 2 - 2 * a * b / (a + b) - (a - b) ** 2 / (2 * (a + b)))
assert F(3**2, 2 * 9) == F(9, 2) - 4
zero(2 * a - 2 * a * b / (a + b) - 2 * a**2 / (a + b))
# closing question: averages 9 and 8 of 12 and 6 (fourth 4:3, fifth 3:2), product ab
assert F(12 + 6, 2) == 9 and F(2 * 12 * 6, 18) == 8 and 9 * 8 == 12 * 6
assert F(12, 9) == F(4, 3) and F(12, 8) == F(3, 2)
zero((a + b) / 2 * (2 * a * b / (a + b)) - a * b)
# checkpoint-a-2-split-a-fraction: values quoted in the feedback, and all false claims fail at x = 2
zero((x**2 + 6) / x - (x + 6 / x))
assert F(1, 7) != 1 + F(1, 6) and 1 + F(1, 6) == F(7, 6) and F(7, 7) == 1
assert F(10, 2) == 5 and 2 + 6 == 8
assert F(2, 10) != F(1, 2) + F(2, 6) and F(10, 8) != 3 and F(10, 2) != 8
# checkpoint-a-2-difference-of-reciprocals
q = (3 / (2 + h) - sp.Rational(3, 2)) / h
zero(q + 3 / (2 * (2 + h)))
assert q.subs(h, 1) == -sp.Rational(1, 2) and sp.limit(q, h, 0) == -sp.Rational(3, 4)
# ex 4: value of the limit
assert sp.limit((sp.sqrt(x + 1) - 1) / x, x, 0) == sp.Rational(1, 2)

# ---------------------------------------------------------------- A.3
# powers in the text
assert sp.Rational(8) ** sp.Rational(2, 3) == 4 and sp.Rational(4) ** sp.Rational(-3, 2) == sp.Rational(1, 8)
assert 25 - 13 == 2 * 2 * 3
# checkpoint-a-3-sums-of-powers
p = sp.symbols("p", positive=True)
zero((p**2 + 3) / sp.sqrt(p) - (p ** sp.Rational(3, 2) + 3 * p ** sp.Rational(-1, 2)))
zero(5 / (2 * p**3) - sp.Rational(5, 2) * p**-3)
# checkpoint-a-3-root-of-a-square
assert sqrt(9 * (-2) ** 2) == 6 == -3 * (-2) and 9 * abs(-2) == 18 and 3 * (-2) == -6

# ---------------------------------------------------------------- A.4
# aside-a-4-rectangle-and-square
zero((10 + t) * (10 - t) - (100 - t**2))
assert 13 * 7 == 91 and 100 - 91 == 9 == 3**2
zero(((a + b) / 2) ** 2 - a * b - ((a - b) / 2) ** 2)
# checkpoint-a-4-denominator-with-unknown-sign
assert sp.solveset(3 / x < 1, x, sp.S.Reals) == sp.Union(sp.Interval.open(-sp.oo, 0), sp.Interval.open(3, sp.oo))
# translation of |x - a| >= r, tested on the practice inequality |4x - 1| >= 7
for z in [F(i, 8) for i in range(-40, 41)]:
    assert (abs(4 * z - 1) >= 7) == (z <= F(-3, 2) or z >= 2)
# triangle inequality example
assert abs(5 - 3) == 2 and abs(5) + abs(-3) == 8
# checkpoint-a-4-thermometer-tolerance
assert F(18, 10) * 37 + 32 == F(986, 10) and F(9, 10) / F(18, 10) == F(1, 2)

# ---------------------------------------------------------------- A.5
# ex 3 listing, aside-a-5-handshakes (closing question: 12 players)
assert [3 * i - 2 for i in range(1, 6)] == [1, 4, 7, 10, 13] and sum([1, 4, 7, 10, 13]) == 35
assert sum(range(10)) == 45 == 10 * 9 // 2 and 30 * 29 // 2 == 435 and 12 * 11 // 2 == 66
near(1 - prod((365 - i) / 365 for i in range(30)), 0.706, 0.001)
# checkpoint-a-5-sums-from-three-to-ten
assert sum(5 for _ in range(3, 11)) == 40 and sum(range(3, 11)) == 52
# checkpoint-a-5-what-comes-outside
zero(sp.summation(6 * k / N**2, (k, 1, N)) - 3 * (N + 1) / N)
assert F(6, 4) + F(12, 4) == F(9, 2) == F(3 * 3, 2) and F(9, 2) != 3 * 2 * 3
# Riemann sum rewrite
zero(4 * (n + 1) * (2 * n + 1) / (3 * n**2) - sp.Rational(4, 3) * (1 + 1 / n) * (2 + 1 / n))
# A.6: value added to the first sigma answer
assert sum(i**2 + 1 for i in range(1, 6)) == 60

# ---------------------------------------------------------------- B.1
# checkpoint-b-1-where-the-line-lands
assert sp.solve(sp.Eq(0 + 2, -4 * (x - 3)), x) == [sp.Rational(5, 2)]
# ex 3 and ex 5 checks
assert F(3, 2) * 2 - 4 == -1 and -F(3, 2) * 5 + F(11, 2) == -2
# aside-b-1-turn-the-slope-triangle: product, square with corners, possible areas 6 to 10
zero(b / a * (a / -b) + 1)
P, Q = sp.Point(1, 2), sp.Point(4, 3)
R, T = sp.Point(0, 5), sp.Point(3, 6)
assert P + sp.Point(-1, 3) == R and Q + sp.Point(-1, 3) == T
sides = [P.distance(Q), Q.distance(T), T.distance(R), R.distance(P)]
assert set(sides) == {sp.sqrt(10)} and P.distance(T) == Q.distance(R)
areas = {i * i + j * j for i, j in product(range(5), repeat=2)}
assert [v for v in range(1, 11) if v in areas] == [1, 2, 4, 5, 8, 9, 10]
# checkpoint-b-1-perpendicular-to-general-form
assert F(-2, 5) * F(5, 2) == -1 and F(-2, 5) * F(-5, 2) == 1 and F(-2, 5) * F(2, 5) == F(-4, 25)

# ---------------------------------------------------------------- B.2
# ex 2 check point (8, -2)
assert 8**2 + (-2) ** 2 - 6 * 8 + 4 * (-2) - 12 == 0
# checkpoint-b-2-circle-or-empty
zero(x**2 + y**2 - 4 * x + 6 * y + 20 - ((x - 2) ** 2 + (y + 3) ** 2 + 7))
# checkpoint-b-2-semicircle-in-disguise
zero(6 * x - x**2 - (9 - (x - 3) ** 2))
assert sp.solveset(6 * x - x**2 >= 0, x, sp.S.Reals) == sp.Interval(0, 6)
assert sp.pi * 3**2 / 2 == sp.Rational(9, 2) * sp.pi

# ---------------------------------------------------------------- B.3
# ex 3: the point (4, 2) is 4 from the focus (0, 2) and 4 from y = -2
assert 4**2 == 8 * 2 and sqrt(4**2 + 0) == 4 == 2 - (-2)
# checkpoint-b-3-divide-before-reading
assert set(sp.solve(4 * x**2 - 36, x)) == {3, -3} and 6 * 4 == 24
# hyperbola and asymptotes have no common point
zero((x**2 / 9 - (sp.Rational(2, 3) * x) ** 2 / 4))
# the curve approaches the asymptote: factored form and heights at x = 30
zero((x / 3 - y / 2) * (x / 3 + y / 2) - (x**2 / 9 - y**2 / 4))
near(2 / 3 * sqrt(891), 19.90, 0.005)
assert 30**2 - 9 == 891 and F(2, 3) * 30 == 20
# aside-b-3-conics-from-a-flashlight
zero((1 - m**2) * x**2 - 2 * m * x + y**2 - 1 - (x**2 + y**2 - (1 + m * x) ** 2))
near(4 / 3 + 2 / 3, 2.0, 1e-12)  # right end of the drawn ellipse, m = 1/2
assert (1 - F(1, 4)) * 2**2 - 2 == 1 and isclose(1 / sqrt(1 - 0.25), 1.1547, abs_tol=1e-4)
for deg_ in (60, 90, 150, 180, 260):  # hyperbola branch in the figure, m = 3/2
    w = radians(deg_)
    r = 1 / (1 - 1.5 * cos(w))
    X, Y = r * cos(w), r * sin(w)
    assert r > 0 and isclose(X**2 + Y**2, (1 + 1.5 * X) ** 2, rel_tol=1e-9)
# checkpoint-b-3-name-the-conic
zero(y**2 - 4 * x**2 + 8 * x - 8 - 4 * (y**2 / 4 - (x - 1) ** 2 - 1))
# ex 7: semi-axes 1 and 2
zero(4 * x**2 + y**2 - 16 * x + 6 * y + 21 - 4 * ((x - 2) ** 2 + (y + 3) ** 2 / 4 - 1))

# ---------------------------------------------------------------- B.4
# aside-b-4-square-circle; closing question: king moves also give ratio 4
taxi = lambda p, q: abs(p[0] - q[0]) + abs(p[1] - q[1])
king = lambda p, q: max(abs(p[0] - q[0]), abs(p[1] - q[1]))
D = [(1, 0), (0, 1), (-1, 0), (0, -1)]
S = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
assert F(sum(taxi(D[i], D[(i + 1) % 4]) for i in range(4)), 2) == 4
assert F(sum(king(S[i], S[(i + 1) % 4]) for i in range(4)), 2) == 4
# checkpoint-b-4-subtract-a-negative
assert sqrt((2 - -1) ** 2 + (-2 - 2) ** 2) == 5 and sqrt((2 + -1) ** 2 + (-2 + 2) ** 2) == 1
# midpoint and bisector checks
assert sqrt((1 - -2) ** 2 + (-1 - 3) ** 2) == 5 and 2 * 2 + 1 == 5 and -2 * F(2, 4) == -1
# checkpoint-b-4-nearest-point-on-a-curve
zero((x - 3) ** 2 + x - ((x - sp.Rational(5, 2)) ** 2 + sp.Rational(11, 4)))
near(sqrt(11) / 2, 1.66, 0.005)
near(sqrt(3), 1.73, 0.005)

# ---------------------------------------------------------------- B.5
# checkpoint-b-5-order-of-two-changes
zero(-(x**2 + 1) - (-(x**2) - 1))
# checkpoint-b-5-daily-temperature-wave
T_ = lambda s: 36.8 + 0.4 * cos(pi / 12 * (s - 17))
near(T_(17), 37.2, 1e-9)
near(T_(5), 36.4, 1e-9)
assert all(isclose(T_(s), T_(s + 24)) for s in range(24)) and pi / 12 * (5 - 17) == -pi

# ---------------------------------------------------------------- C.1
# aside-c-1-why-360; closing question: 400 has 15 divisors, thirds and sixths fail
assert sp.divisor_count(360) == 24 and sp.divisor_count(400) == 15 and 400 == 2**4 * 5**2
assert all(360 % d == 0 for d in (2, 3, 4, 5, 6, 8, 9, 10, 12)) and 400 % 3 and 400 % 6
near(degrees(1), 57.3, 0.05)
near(2 * pi, 6.28, 0.005)
# ex 3: 4 pi is a third of the circumference 12 pi
assert F(4, 12) == F(1, 3)
# checkpoint-c-1-distance-along-a-meridian
near(pi / 18, 0.1745, 5e-5)
near(6371 * pi / 18, 1112, 0.5)
near(2 * pi * 6371, 40000, 50)
# checkpoint-c-1-sine-of-three
near(sin(3), 0.1411, 5e-5)
near(sin(radians(3)), 0.05, 0.005)
near(pi - 3, 0.14, 0.005)

# ---------------------------------------------------------------- C.2
# checkpoint-c-2-root-of-sine-squared
assert sin(3 * pi / 2) == -1 and isclose(sqrt(1 - cos(3 * pi / 2) ** 2), 1)
# checkpoint-c-2-conjugate-of-one-minus-sine
for v in (0.3, 1.1, 2.5, 4.0):
    assert isclose(1 / (1 - sin(v)), 1 / cos(v) ** 2 + tan(v) / cos(v))
s6 = sp.pi / 6
assert 1 / (1 - sp.sin(s6)) == 2 and sp.sec(s6) ** 2 == sp.Rational(4, 3)
zero(sp.sec(s6) * sp.tan(s6) - sp.Rational(2, 3))

# ---------------------------------------------------------------- C.3
# derivation of the sine addition formula
zero(sp.expand_trig(sp.cos(sp.pi / 2 - a) * sp.cos(b) + sp.sin(sp.pi / 2 - a) * sp.sin(b) - sp.sin(a + b)))
near(sin(5 * pi / 12), 0.966, 0.0005)
# checkpoint-c-3-largest-value-of-a-sum
zero(sp.expand_trig(sp.sqrt(2) * sp.sin(x + sp.pi / 4)) - sp.sin(x) - sp.cos(x))
near(max(sin(i / 1000) + cos(i / 1000) for i in range(6284)), sqrt(2), 1e-6)
# half-angle identities and checkpoint-c-3-double-the-whole-angle
for v in (0.2, 0.9, 2.2, 5.1):
    assert isclose(sin(v / 2) ** 2, (1 - cos(v)) / 2) and isclose(cos(v / 2) ** 2, (1 + cos(v)) / 2)
    assert isclose(cos(3 * v) ** 2, (1 + cos(6 * v)) / 2)
    assert isclose(sin(3 * v) ** 2, (1 - cos(6 * v)) / 2)
assert abs(cos(3 * pi / 6)) < 1e-12 and abs(1 + cos(6 * pi / 6)) < 1e-12
# aside-c-3-tuning-by-beats, tones 440 and 442, figure tones 10 and 12; closing question: 0.25 per second
for v in (0.0131, 0.27, 0.618, 1.9):
    for f1, f2 in ((440, 442), (10, 12)):
        left = sin(2 * pi * f1 * v) + sin(2 * pi * f2 * v)
        right = 2 * cos(2 * pi * v) * sin(2 * pi * (f1 + f2) / 2 * v)
        assert isclose(left, right, abs_tol=1e-9)

# ---------------------------------------------------------------- C.4
# checkpoint-c-4-wheelchair-ramp
near(atan(1 / 12), 0.0831, 5e-5)
near(degrees(atan(1 / 12)), 4.8, 0.05)
near(1 / 12, 0.0833, 5e-5)
near(sqrt(7.2**2 + 0.6**2), 7.22, 0.006)
near(100 * (sqrt(7.2**2 + 0.6**2) - 7.2), 2.5, 0.01)
# checkpoint-c-4-back-into-the-range
near(acos(cos(5 * pi / 4)), 3 * pi / 4, 1e-12)
assert isclose(cos(-3 * pi / 4), cos(5 * pi / 4)) and cos(pi / 4) > 0
# ex 3 check at x = 1/2
near(cos(asin(0.5)), sqrt(3) / 2, 1e-12)

# ---------------------------------------------------------------- C.5
# checkpoint-c-5-count-the-solutions
roots = sorted([(pi / 6 + 2 * pi * j) / 3 for j in range(3)] + [(5 * pi / 6 + 2 * pi * j) / 3 for j in range(3)])
for r, num in zip(roots, (1, 5, 13, 17, 25, 29)):
    near(r, num * pi / 18, 1e-12)
    near(sin(3 * r), 0.5, 1e-12)
grid = [sin(3 * i * 2 * pi / 99991) - 0.5 for i in range(99992)]
assert sum(grid[i] * grid[i + 1] < 0 for i in range(99991)) == 6
# checkpoint-c-5-cosine-of-double-angle
sol = sp.solveset(sp.cos(2 * x) - sp.cos(x), x, sp.Interval.Ropen(0, 2 * sp.pi))
assert sol == sp.FiniteSet(0, 2 * sp.pi / 3, 4 * sp.pi / 3)
zero(2 * c**2 - c - 1 - (2 * c + 1) * (c - 1))

print("appABC: all checks passed")
