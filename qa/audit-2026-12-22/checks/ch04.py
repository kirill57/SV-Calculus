"""Checks for every new number, formula, and answer in Chapter 4 (Section 4.4 excluded).

Run from the project root: python qa/audit-2026-12-22/checks/ch04.py
"""
from fractions import Fraction as F
from math import comb, isclose, sqrt

import sympy as sp

x, h, a, b, t, r, d, u, s = sp.symbols("x h a b t r d u s", real=True)


def near(value, claim, tol):
    assert abs(float(value) - claim) <= tol, (float(value), claim)


def rate(f, p, q):
    return (f(q) - f(p)) / (q - p)


def quotient(expr, var, point):
    """Simplified difference quotient of expr at point with step h."""
    return sp.simplify(sp.expand(expr.subs(var, point + h) - expr.subs(var, point)) / h)


sq = lambda z: F(z) ** 2

# ---------------------------------------------------------------- Section 4.1
# checkpoint-4-1-order-of-endpoints
assert F(1 - 10, 4 - 1) == -3 and F(10 - 1, 1 - 4) == -3 and F(10 - 1, 4 - 1) == 3
# ex-sec-4-1-average-rate-of-change-1: rates 7, 5, 9
assert (rate(sq, 2, 5), rate(sq, 2, 3), rate(sq, 4, 5)) == (7, 5, 9)
# checkpoint-4-1-secant-not-local
small = [rate(sq, k, k + 1) for k in range(1, 5)]
assert rate(sq, 1, 5) == 6 and small == [3, 5, 7, 9] and sum(small) / 4 == 6
# checkpoint-4-1-parallel-chords
assert sp.cancel((b**2 - a**2) / (b - a)) == a + b
assert all(rate(sq, p, q) == 6 for p, q in [(0, 6), (1, 5), (2, 4)])
# ex-sec-4-1-average-rate-of-change-2: 7, 5, 4.1
assert rate(sq, 2, F(21, 10)) == F(41, 10)
# runner: average speed 200/20
assert F(200, 20) == 10
# checkpoint-4-1-displacement-not-distance
near(F(0 - 25, 42 - 20), -1.14, 0.005)
near(F(25, 65), 0.38, 0.005)
near(F(100, 88), 1.14, 0.005)
# checkpoint-4-1-combining-rates
coffee = {0: 90, 5: 73, 10: 60, 15: 51, 20: 44, 25: 39}
assert F(coffee[5] - coffee[0], 5) == F(-34, 10) and F(coffee[25] - coffee[5], 20) == F(-17, 10)
assert 5 * F(-34, 10) + 20 * F(-17, 10) == -51 and F(-51, 25) == F(-204, 100) == F(39 - 90, 25)
assert (F(-34, 10) + F(-17, 10)) / 2 == F(-255, 100) and F(-34, 10) + F(-17, 10) == F(-51, 10)
# aside-4-1-keeling-curve
assert F(326 - 317, 10) == F(9, 10) and F(414 - 390, 10) == F(24, 10)
assert (F(24, 10) - F(9, 10)) / (2015 - 1965) == F(3, 100)
# checkpoint-4-1-units-and-interval
T = {0: F(15), 5: F(-175, 10), 11: F(-565, 10), 20: F(-565, 10)}
assert (T[5] - T[0]) / 5 == F(-65, 10) and (T[11] - T[5]) / 6 == F(-65, 10) and T[20] == T[11]
assert T[5] + 3 * F(-65, 10) == -37

# ---------------------------------------------------------------- Section 4.2
# checkpoint-4-2-instant-as-limit
q = quotient((10 - t) ** 2, t, 4)
assert sp.simplify(q - (-12 + h)) == 0
assert [round(float(q.subs(h, v)), 4) for v in (0.1, 0.01, -0.01)] == [-11.9, -11.99, -12.01]
# ex-sec-4-2-instantaneous-rate-of-change-2: numerical check
assert F(201, 100) ** 3 == F(8120601, 1000000)
assert (F(201, 100) ** 3 - 8) / F(1, 100) == F(120601, 10000)
# checkpoint-4-2-two-limit-forms
assert sp.cancel((x**3 - 8) / (x - 2)) == x**2 + 2 * x + 4
assert sp.expand((x**2 + 2 * x + 4).subs(x, 2 + h)) == sp.expand(12 + 6 * h + h**2)
assert sp.limit((x**3 - 8) / (x - 2), x, 2) == 12
# ex-4-2-falling-stone
q = quotient(sp.Rational(49, 10) * t**2, t, 2)
assert sp.simplify(q - (sp.Rational(196, 10) + sp.Rational(49, 10) * h)) == 0
near(19.6 * 3.6, 70.6, 0.05)
assert isclose(4.9 * 4 / 2, 19.6 / 2)
# checkpoint-4-2-expand-the-square
assert sp.simplify(quotient(3 * x**2, x, 1) - (6 + 3 * h)) == 0
# figure text: secant slopes 4+h for h=1, 0.5, 0.2
assert [rate(sq, 2, 2 + v) for v in (F(1), F(1, 2), F(1, 5))] == [5, F(9, 2), F(21, 5)]
# aside-4-2-string-art: tangent line, crossing at a/2, right angle at the pin (0,1/4)
tangent = 2 * a * x - a**2
assert sp.simplify(tangent - (a**2 + 2 * a * (x - a))) == 0
assert sp.solve(sp.Eq(tangent, 0), x) == [a / 2]
pin_slope = (0 - sp.Rational(1, 4)) / (a / 2 - 0)
assert sp.simplify(pin_slope + 1 / (2 * a)) == 0 and sp.simplify(pin_slope * 2 * a) == -1
assert len([-2 + 0.2 * k for k in range(21)]) == 21 and isclose(3.2 * 1.6 - 2.56, 1.6**2)
# checkpoint-4-2-tangent-not-just-touching
assert sp.simplify(quotient(x**3, x, 1) - (3 + 3 * h + h**2)) == 0
assert sp.factor(x**3 - (3 * x - 2)) == (x - 1) ** 2 * (x + 2) and 3 * (-2) - 2 == -8 == (-2) ** 3
# checkpoint-4-2-corner-no-derivative
assert sp.simplify(quotient(x**2, x, 1) - (2 + h)) == 0
assert sp.simplify(((1 + h) - 1) / h) == 1 and sp.simplify((2 * (1 + h) - 1 - 1) / h) == 2

# ---------------------------------------------------------------- Section 4.3
# checkpoint-4-3-smaller-domain
dist = lambda z: abs(z) + abs(z - 6)
assert all(dist(z) == -2 * z + 6 for z in (-5, -1)) and all(dist(z) == 6 for z in (1, 3, 5))
assert all(dist(z) == 2 * z - 6 for z in (7, 11))
# checkpoint-4-3-parallel-tangent
assert F(25 - 1, 4) == 6 and F(64 - 4, 10) == 6 and F(-2 + 8, 2) == 3 == F(1 + 5, 2)
# aside-4-3-two-notations
assert 1000 * F(1, 4) == 250 and divmod(250, 60) == (4, 10)
# checkpoint-4-3-derivative-is-a-function
f = x**2 - 3 * x
assert sp.expand(f.subs(x, x + h) - f) == sp.expand(2 * x * h + h**2 - 3 * h)
assert f.subs(x, 4) == 4 and sp.diff(f, x).subs(x, 4) == 5 and f.subs(x, sp.Rational(3, 2)) == sp.Rational(-9, 4)
# checkpoint-4-3-reading-slopes
arch = 3 - (x - 2) ** 2 / 2
assert [arch.subs(x, k) for k in (0, 2, 4)] == [1, 3, 1] and sp.expand(sp.diff(arch, x) - (2 - x)) == 0
assert F(3 - 1, 6 - 4) == 1
# checkpoint-4-3-falling-derivative
assert sp.diff(-x**2, x) == -2 * x
# checkpoint-4-3-forgets-constants
assert (x**3 - 7).subs(x, 2) == 1 and sp.diff(x**3 - 7, x) == 3 * x**2

# ---------------------------------------------------------------- Section 4.5
# checkpoint-4-5-diff-implies-cont
assert F(6, 100) == 6 * F(1, 100) and 1 / F(1, 100) == 100 and 1 / F(1, 10000) == 10000
# checkpoint-4-5-smooth-glue
assert sp.diff(x**2, x).subs(x, 3) == 6 and 3 * 6 - 9 == 9
# checkpoint-4-5-converse-false
D = lambda z: abs(z - round(z)) if 2 * z % 2 != 1 else F(1, 2)
assert [D(F(23, 10)), D(F(5, 2)), D(F(27, 10)), D(F(31, 10))] == [F(3, 10), F(1, 2), F(3, 10), F(1, 10)]
# aside-4-5-blancmange: T(1/2^n) = n/2^n, so the quotient at 0 is n
for n in range(1, 12):
    step = F(1, 2**n)
    terms = [D(2**k * step) / 2**k for k in range(n + 6)]
    assert terms[:n] == [step] * n and not any(terms[n:]) and sum(terms) / step == n
# aside-4-5-blancmange: tail after n terms at most 1/2^n
for n in range(1, 8):
    assert sum(F(1, 2 ** (k + 1)) for k in range(n, 60)) < F(1, 2**n)
# aside-4-5-extra-meter-of-rope
near(sqrt(50.5**2 - 50**2), 7.1, 0.05)
assert isclose(50.5**2 - 50**2, 50.25)
S = sp.symbols("S", positive=True)
assert sp.expand((50 + S) ** 2 - 2500 - (100 * S + S**2)) == 0
assert sp.simplify((100 * S + S**2) / S**2 - (100 / S + 1)) == 0
assert isclose(100 * 0.005 + 0.005**2, 0.500025)
near(sqrt(0.500025), 0.71, 0.005)
near(sqrt(100 * 0.0005 + 0.0005**2), 0.22, 0.005)  # closing question: one millimeter gives 22 cm
# checkpoint-4-5-ways-to-fail
H = sp.symbols("H", positive=True)
assert (3 * H + abs(H)) / H == 4 and sp.simplify((3 * (-H) + abs(-H)) / (-H)) == 2
assert sp.simplify(sp.sqrt(H) / H - 1 / sp.sqrt(H)) == 0
assert sp.simplify(sp.sqrt(H) / (-H) + 1 / sp.sqrt(H)) == 0
assert sp.simplify(H ** sp.Rational(1, 5) / H - 1 / H ** sp.Rational(4, 5)) == 0
assert sp.simplify(-H * H / (-H)) == H
# checkpoint-4-5-endpoints
assert sp.limit(sp.sqrt(H) / H, H, 0, "+") == sp.oo and sp.limit(H * sp.sqrt(H) / H, H, 0, "+") == 0

# ---------------------------------------------------------------- Section 4.6
# checkpoint-4-6-constant-and-identity
assert sp.simplify(quotient(4 + sp.Rational(5, 2) * x, x, x)) == sp.Rational(5, 2)
# aside-4-6-pascal-triangle
assert F(101, 100) ** 5 == F(10510100501, 10**10)
assert [comb(5, k) for k in range(6)] == [1, 5, 10, 10, 5, 1]
assert [[comb(n, k) for k in range(n + 1)] for n in range(5)] == [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
assert 1001**6 == 1006015020015006001  # closing question
# checkpoint-4-6-power-rule-pattern
terms = [(2 + h) ** (4 - k) * 2**k for k in range(5)]
assert sp.expand(sum(terms) - ((2 + h) ** 5 - 32) / h).simplify() == 0
assert all(term.subs(h, 0) == 16 for term in terms) and 5 * 2**4 == 80
# checkpoint-4-6-linearity-of-first-rules
assert 4 * 3 - 5 * (-1) == 17
# ex-4-6-marginal-cost
C = lambda n: 500 + 8 * n + F(2, 100) * n * n
assert 8 + F(4, 100) * 100 == 12 and C(101) - C(100) == F(1202, 100)
# ex-sec-4-6-first-derivative-formulas-6: check at 1.1
p = lambda z: z**4 - 3 * z**2 + 2
assert p(F(11, 10)) == F(-1659, 10000) and -2 * F(11, 10) + 2 == F(-2, 10)
# aside-4-6-hidden-aim-of-a-cubic
f = x * (x - 2) * (x - 5)
assert sp.expand(f - (x**3 - 7 * x**2 + 10 * x)) == 0
line = lambda c: sp.expand(f.subs(x, c) + sp.diff(f, x).subs(x, c) * (x - c))
assert line(1) == 5 - x and line(sp.Rational(7, 2)) == -sp.Rational(9, 4) * x
g = (x**2 - d**2) * (x - r)
assert sp.expand(g.subs(x, 0) - d**2 * r) == 0 and sp.expand(sp.diff(g, x).subs(x, 0) + d**2) == 0
assert sp.expand(g - (x**3 - r * x**2 - d**2 * x + d**2 * r)) == 0
# checkpoint-4-6-tangents-through-a-point
assert sorted(sp.solve(sp.Eq(-3, 2 * a - a**2), a)) == [-1, 3]
assert 6 * 1 - 9 == -3 == -2 * 1 - 1 and 6 * 3 - 9 == 9 and -2 * (-1) - 1 == 1
# checkpoint-4-6-differentiate-then-evaluate
assert sp.diff(x**3 + x, x).subs(x, 2) == 13 and (x**3 + x).subs(x, 2) == 10
# checkpoint-4-6-expand-first
assert sp.expand(sp.diff((2 * x + 1) ** 2, x) - 4 * (2 * x + 1)) == 0

# ---------------------------------------------------------------- Section 4.7
# checkpoint-4-7-velocity-and-acceleration
pos = 2 * t**3 - 15 * t**2 + 24 * t
v, acc = sp.expand(sp.diff(pos, t)), sp.expand(sp.diff(pos, t, 2))
assert v == 6 * t**2 - 30 * t + 24 and acc == 12 * t - 30
assert v.subs(t, 2) == -12 and acc.subs(t, 2) == -6 and v.subs(t, 2) ** 2 == 144
# checkpoint-4-7-speed-versus-velocity
pos = lambda z: 6 * z - z * z
assert (pos(0), pos(3), pos(8)) == (0, 9, -16) and F(9 + 25, 8) == F(425, 100) and F(-16, 8) == -2
assert sorted(z for z in sp.solveset(sp.Eq(sp.Abs(6 - 2 * t), 4), t, sp.Interval(0, 8))) == [1, 5]
# aside-4-7-hammer-and-feather
near(sqrt(3.2 / 1.62), 1.4, 0.05)
near(sqrt(3.2 / 9.8), 0.57, 0.005)
near(1.62 * sqrt(3.2 / 1.62), 2.3, 0.05)
near(9.8 * sqrt(3.2 / 9.8), 5.6, 0.05)
# checkpoint-4-7-braking-train
assert 40 * 3.6 == 144 and 40 - F(1, 2) * 80 == 0 and 40 * 80 - F(1, 4) * 80**2 == 1600
assert 20 - F(1, 2) * 40 == 0 and 20 * 40 - F(1, 4) * 40**2 == 400
# aside-4-7-hang-time
ball = lambda z: 64 * z - 16 * z * z
assert ball(1) == ball(3) == 48 == 64 * 3 // 4 and ball(2) == 64
near(2 * sqrt(1.6 / 9.8), 0.81, 0.005)
near(sqrt(1.6 / 9.8), 0.40, 0.005)
near(sqrt(2 * 0.2 / 9.8), 0.5 * sqrt(1.6 / 9.8), 1e-12)
near(1 / sqrt(2), 0.71, 0.005)  # closing question: share of the flight above half height
# tower paragraph
near(sqrt(100 / 4.9), 4.52, 0.005)
near(9.8 * sqrt(100 / 4.9), 44.3, 0.05)
# checkpoint-4-7-signs-and-speeding-up
vel = t**2 - 4 * t + 3
assert sp.factor(vel) == (t - 3) * (t - 1) and sp.diff(vel, t) == 2 * t - 4
mids = [F(1, 2), F(3, 2), F(5, 2), 4]
signs = [(sp.sign(vel.subs(t, m)), sp.sign((2 * t - 4).subs(t, m))) for m in mids]
assert signs == [(1, -1), (-1, -1), (-1, 1), (1, 1)]

# ---------------------------------------------------------------- Section 4.8
# checkpoint-4-8-derivative-not-continuous
for n in range(1, 6):
    near(sp.sin(2 * sp.pi * n), 0, 1e-12)
    near(sp.sin(2 * sp.pi * n + sp.pi / 2), 1, 1e-12)
wprime = sp.diff(x**3 * sp.sin(1 / x), x)
assert sp.simplify(wprime - (3 * x**2 * sp.sin(1 / x) - x * sp.cos(1 / x))) == 0
# aside-4-8-darboux
assert 1 - 3 == -2 and 5 - 3 == 2
# sampled segment slope, and checkpoint-4-8-picture-is-not-proof
K = lambda z: abs(z - F(3, 100))
assert rate(K, F(0), F(1, 10)) == F(4, 10)
assert K(F(31, 1000)) == K(F(29, 1000)) == F(1, 1000)

# ---------------------------------------------------------------- Section 4.9
# checkpoint-4-9-one-idea-several-meanings
assert sp.limit(((2 + h) ** 3 - 8) / h, h, 0) == 12 and 12 * F(201, 100) - 16 == F(812, 100)
# checkpoint-4-9-local-and-stronger-than-continuous
assert sp.expand(((2 + h - 2) ** 3 - 0) / h) == h**2
# project, step 6: effect of a 0.2 m difference error
assert F(2, 10) / 1 == F(1, 5) and F(2, 10) / F(1, 100) == 20
# checkpoint-4-9-definition-not-enough
assert sp.expand(sp.diff((x + 1) ** 3, x) - 3 * (x + 1) ** 2) == 0
assert sp.expand(sp.diff((x + 1) ** 20, x) - 20 * (x + 1) ** 19) == 0
assert len(sp.Poly(sp.expand((x + 1) ** 20), x).coeffs()) == 21

print("ch04: all checks passed")
