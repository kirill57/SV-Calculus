"""Numerical and algebraic checks for the revised Chapter 9."""
from math import cos, e, exp, isclose, log, pi, sin, sqrt

import mpmath as mp
import sympy as sp

x, t, u, b, h = sp.symbols("x t u b h", real=True)
p = sp.symbols("p", positive=True)
R = sp.Rational


def near(value, target, tol):
    return abs(value - target) <= tol


def integral(f, var, lo, hi):
    return sp.simplify(sp.integrate(f, (var, lo, hi)))


def same(a, c):
    return sp.simplify(a - c) == 0


# ---------------------------------------------------------------- 9.1
# checkpoint-9-1-moving-endpoint: displacement and odometer
v = 4 - 2 * t
assert [integral(v, t, 0, k) for k in (1, 2, 4)] == [3, 4, 0]
assert [sum(abs(integral(v, t, lo, hi)) for lo, hi in parts) for parts in
        ([(0, 1)], [(0, 2)], [(0, 2), (2, 4)])] == [3, 4, 8]
# ex-sec-9-1-1: bounds for the accumulation of t^2 from 1
assert 1 <= integral(t**2, t, 1, 2) <= 4 and 4 <= integral(t**2, t, 2, 3) <= 9
# checkpoint-9-1-dummy-variable: the fixed-height distractor
assert same(integral(x**2, t, 1, x), x**2 * (x - 1))
# checkpoint-9-1-orientation: f=1 from 2 back to 0
assert integral(sp.Integer(1), t, 2, 0) == -2
# checkpoint-9-1-starting-point
B = integral(2 + t, t, 2, x)
assert same(B, 2 * x + x**2 / 2 - 6) and B.subs(x, 2) == 0 and B.subs(x, 0) == -6
# aside-9-1-area-under-reciprocal: scaling law and the closing question
assert same(sp.log(p * 3) - sp.log(p), sp.log(3))
assert near(log(2), 0.693, 5e-4) and near(log(3), 1.099, 5e-4)
assert near(2 * 0.693 + 1.099, 2.485, 1e-9) and near(log(12), 2.485, 5e-4)
# checkpoint-9-1-new-strip
g = lambda s: sqrt(1 + s**3)
assert g(2) == 3 and near(g(2.1), 3.203, 5e-4)
assert 0.3 < mp.quad(g, [2, 2.1]) < 0.3203
# the difference quotient of 2x+x^2/2
A = 2 * x + x**2 / 2
assert same((A.subs(x, x + h) - A) / h, 2 + x + h / 2)
# checkpoint-9-1-read-from-graph: heights (0,2),(2,2),(4,-2),(6,-2)
f_graph = lambda s: 2 if s <= 2 else (2 - 2 * (s - 2) if s <= 4 else -2)
graph = lambda s: float(mp.quad(f_graph, [0] + [k for k in (2, 3, 4) if k < s] + [s]))
assert all(isclose(graph(s), a, abs_tol=1e-9) for s, a in ((2, 4), (3, 5), (4, 4), (6, 0)))
assert f_graph(1) == 2 and f_graph(5) == -2 and f_graph(3) == 0

# ---------------------------------------------------------------- 9.2
# checkpoint-9-2-ftc-undo
assert R(10 * 3, 1 + 9) == 3
# checkpoint-9-2-continuity: pump switching from 2 to 5 at t=3
pump = lambda s: 2 * min(s, 3) + 5 * max(s - 3, 0)
assert pump(3) == 6 and isclose(pump(2.9), 5.8) and isclose(pump(3.1), 6.5)
assert isclose((pump(3) - pump(2.9)) / 0.1, 2) and isclose((pump(3.1) - pump(3)) / 0.1, 5)
# checkpoint-9-2-strip-tolerance
assert same(integral(2 * t + 1, t, 3, 3 + h) / h, 7 + h) and isclose(2 * 0.005, 0.01)
# ex: G(x)=int_2^x sqrt(1+t^4) dt
assert near(sqrt(17), 4.12, 5e-3) and near(0.1 * sqrt(17), 0.41, 5e-3)
# the integrand increases, so the tangent estimate lies just below the true value 0.432
assert 0.1 * sqrt(17) < mp.quad(lambda s: sqrt(1 + s**4), [2, 2.1]) < 0.1 * sqrt(1 + 2.1**4)
# ex: H with upper limit x^2 and the choice question with x^3 (numerical derivatives at 0.8)
d = lambda F, a: mp.diff(F, a)
assert near(d(lambda a: mp.quad(lambda s: mp.cos(s**3), [0, a**2]), 0.8), 1.6 * cos(0.8**6), 1e-6)
assert near(d(lambda a: mp.quad(lambda s: mp.cos(s**2), [0, a**3]), 0.8), 3 * 0.64 * cos(0.8**6), 1e-6)
assert same(sp.diff(sp.cos(x**6), x), -6 * x**5 * sp.sin(x**6))
# ex: two moving limits
P = sp.integrate(1 + t**2, (t, sp.sin(x), x**2))
Pp = 2 * x * (1 + x**4) - (1 + sp.sin(x)**2) * sp.cos(x)
assert same(sp.diff(P, x), Pp) and P.subs(x, 0) == 0 and Pp.subs(x, 0) == -1
# checkpoint-9-2-left-to-pump
W = integral(60 - 4 * t, t, x, 10)
assert sp.diff(W, x).subs(x, 4) == -44 and W.subs(x, 0) == 400 and R(60 + 20, 2) * 10 == 400
# checkpoint-9-2-shape-without-formula
assert same(sp.diff(sp.exp(-x**2), x), -2 * x * sp.exp(-x**2))
# aside-9-2-euler-spiral: dots at s=1,2 and the question s^2=pi/2
spiral = lambda s: (float(mp.quad(lambda w: mp.cos(w**2), [0, s])),
                    float(mp.quad(lambda w: mp.sin(w**2), [0, s])))
assert near(spiral(1)[0], 0.905, 5e-4) and near(spiral(1)[1], 0.310, 5e-4)
assert near(spiral(2)[0], 0.461, 5e-4) and near(spiral(2)[1], 0.805, 5e-4)
assert near(sqrt(pi / 2), 1.25, 5e-3)

# ---------------------------------------------------------------- 9.3
# trapezoid example and checkpoint-9-3-endpoint-subtraction
assert integral(2 * x + 3, x, 1, 4) == 24 and integral(2 * x + 3, x, 2, 5) == 30
assert R(7 + 13, 2) * 3 == 30
# checkpoint-9-3-sine-arch
assert integral(sp.sin(x), x, 0, sp.pi) == 2 and near(2 / pi, 0.64, 5e-3)
# aside-9-3-archimedes-two-lines: 4/3 in general, 8/5 for x^4
bp, hp = sp.symbols("b h", positive=True)
assert integral(1 - x**2, x, -1, 1) == R(4, 3) and integral(1 - x**4, x, -1, 1) == R(8, 5)
assert same(integral(hp * (1 - x**2 / bp**2), x, -bp, bp), R(4, 3) * bp * hp)
# checkpoint-9-3-interval-hypothesis: valid value and three false subtractions
assert integral(1 / x**2, x, 1, 3) == R(2, 3)
assert -R(1, 2) - 1 == -R(3, 2) and sp.tan(sp.pi) - sp.tan(0) == 0
# temperature example
T = 6 * t - t**2
assert T.subs(t, 5) == 5 and T.subs(t, 3) == 9 and T.subs(t, 5) - T.subs(t, 3) == -4
# checkpoint-9-3-net-change
V = 20 + 12 * t - t**3
assert V.subs(t, 3) == 29 and V.subs(t, 2) == 36 and 36 - 20 == 16 and 36 - 29 == 7
# particle example: signed areas +4, -4, +4
s = t**3 - 6 * t**2 + 9 * t
assert [s.subs(t, k) for k in (0, 1, 3, 4)] == [0, 4, 0, 4]
# checkpoint-9-3-displacement-distance
s = t**3 - 3 * t**2
assert [s.subs(t, k) for k in (0, 2, 4)] == [0, -4, 16] and 4 + 20 == 24 and 24 - 16 == 8
# energy and marginal cost examples
assert isclose(0.5 * 4 + 0.05 * 16, 2.8) and isclose(0.7 * 4, 2.8)
assert integral(5 + x / 50, x, 100, 160) == 456 and isclose(60 * 7.6, 456)
assert isclose(5 + 0.02 * 100, 7) and isclose(5 + 0.02 * 160, 8.2)
# checkpoint-9-3-growth-rate-units
assert isclose(14 / 5, 2.8)

# ---------------------------------------------------------------- 9.4
# checkpoint-9-4-family
assert same(sp.diff(sp.sin(x)**2, x), sp.diff(-sp.cos(x)**2, x))
assert same(sp.sin(x)**2 + sp.cos(x)**2, 1)
# checkpoint-9-4-interval-constant
assert sp.log(1) == 0 and sp.log(-(-1)) + 5 == 5
assert same(sp.diff(sp.log(-x) + 5, x), 1 / x)
# initial value examples
assert (3 * t**2 - 4 * t + 11).subs(t, 1) == 10
# ex-sec-9-4-skid-marks
v0 = sp.symbols("v0", positive=True)
assert same((v0 * t - R(7, 2) * t**2).subs(t, v0 / 7), v0**2 / 14)
speed = sqrt(700)
assert near(speed, 26.5, 0.05) and near(3.6 * speed, 95, 0.5) and near(speed / 7, 3.8, 0.05)
assert near(speed / 2, 13.2, 0.05) and near(13.2 * 3.8, 50, 0.5)
# checkpoint-9-4-initial-value
depth = lambda s: 0.4 * s**1.5 + 6.8
assert isclose(depth(4), 10) and isclose(depth(9), 17.6) and isclose(depth(0), 6.8)
assert same(sp.diff(R(2, 5) * p**R(3, 2), p), R(3, 5) * sp.sqrt(p))
# checkpoint-9-4-power-rule: the answer and the derivatives of the distractors
assert same(sp.diff(-1 / (2 * x**2), x), x**-3) and same(sp.diff(x**-3, x), -3 / x**4)
assert same(sp.diff(sp.log(p**3), p), 3 / p)
# definite example with average height check
assert integral(2 * sp.sin(x) + sp.cos(x), x, 0, sp.pi / 2) == 3
assert near(3 / (pi / 2), 1.91, 5e-3) and 2 < sqrt(5) < 2.24
# checkpoint-9-4-definite-versus-indefinite
assert integral(4 * x - 3, x, 1, 3) == 10
# checkpoint-9-4-rewrite-first
assert same(sp.diff(p - 3 / p, p), (p**2 + 3) / p**2)
assert same(sp.diff(R(2, 5) * p**R(5, 2) - R(2, 3) * p**R(3, 2), p), sp.sqrt(p) * (p - 1))
# checkpoint-9-4-existence-versus-formula
assert near(sin(pi / 2) - sin(0), 1, 1e-15)
assert near(mp.quad(lambda w: mp.cos(w**2), [0, 0.1]), 0.099999, 5e-9)

# ---------------------------------------------------------------- 9.5
# checkpoint-9-5-oriented-dx
assert 2 * (-7) + (1 - 4) == -17 and (1 - 4) / 6 == -0.5
# rod example
assert integral(2 + x, x, 1, 4) == R(27, 2) and 4.5 * 3 == 13.5
# checkpoint-9-5-integrand-unit
assert isclose((0.4 + 0.1 * 5) * 0.01, 0.009) and integral(R(2, 5) + x / 10, x, 0, 10) == 9
# sqrt example, both ways
assert integral(2 * u**2, u, 0, 2) == R(16, 3) and R(2, 3) * 8 == R(16, 3)
# checkpoint-9-5-substitution-stretch, tested with f(x)=5x/9, whose integral over [0,6] is 10
assert integral(5 * x / 9, x, 0, 6) == 10 and integral(5 * (3 * u) / 9, u, 0, 2) == R(10, 3)
# ex-sec-9-5-square-root-inner-function
G = R(1, 3) * (x**2 + 16)**R(3, 2)
assert same(sp.diff(G, x), x * sp.sqrt(x**2 + 16)) and G.subs(x, 3) - G.subs(x, 0) == R(61, 3)
assert near(61 / 3, 20.3, 0.05) and 3 * 15 / 2 == 22.5
f = x * sp.sqrt(x**2 + 16)
assert all(sp.diff(f, x, 2).subs(x, k) >= 0 for k in (0, 1, 2, 3))
# checkpoint-9-5-inner-function
assert integral(u**-2, u, 1, 2) == R(1, 2)
assert same(sp.diff(-1 / (1 + sp.sin(x)), x), sp.cos(x) / (1 + sp.sin(x))**2)
# ex-sec-9-5-drug-elimination
assert near(100 * (1 - exp(-1)), 63.2, 0.05) and near(20 / e, 7.4, 0.05)
assert near(mp.quad(lambda s: 20 * mp.exp(-0.2 * s), [0, 5]), 63.212, 1e-3)
assert near(5 * 7.4, 37, 1e-9) and 5 * 20 == 100
# checkpoint-9-5-inner-constant: derivatives of the four choices
assert [sp.diff(c * sp.sin(3 * x), x) / sp.cos(3 * x) for c in (R(1, 3), 3, 1, -R(1, 3))] == [1, 9, 3, -1]
# aside-9-5-ellipse-area with a=3, b=2
assert near(2 * mp.quad(lambda s: 2 * mp.sqrt(1 - s**2 / 9), [-3, 0, 3]), 6 * pi, 1e-6)
# exact differential example and checkpoint-9-5-dF-net-change
assert integral(3 * x**2 - 2, x, 1, 4) == 57
assert same(sp.diff(x * sp.sin(x), x), sp.sin(x) + x * sp.cos(x))
assert integral(sp.sin(x) + x * sp.cos(x), x, 0, sp.pi / 2) == sp.pi / 2
# checkpoint-9-5-illegal-factor
assert same(sp.diff(sp.sin(x**2) / (2 * x), x), sp.cos(x**2) - sp.sin(x**2) / (2 * x**2))

# ---------------------------------------------------------------- 9.6
# checkpoint-9-6-jump-corner: step from -1 to 1 accumulates to |x|, cosine to sin
assert integral(sp.Integer(1), t, 0, 2) == 2 and -integral(sp.Integer(-1), t, -2, 0) == 2
assert same(sp.integrate(sp.cos(t), (t, 0, x)), sp.sin(x)) and sp.cos(0) == 1
# old and new limits for 2x cos(x^2) on [1,2]
assert near(sin(4) - sin(1), -1.60, 5e-3) and near(sin(2) - sin(1), 0.07, 5e-3)
# reversed-limit example
assert same(sp.integrate(2 * x * sp.exp(1 - x**2), (x, 0, 1)), sp.E - 1)
# checkpoint-9-6-new-limits
assert integral(x**2 * (1 + x**3)**3, x, 0, 1) == R(5, 4) == R(1, 3) * R(16 - 1, 4)
# aside-9-6-own-negative: value, sample points, and the valid flip
assert integral(1 / (1 + x**2), x, -1, 1) == sp.pi / 2 and near(pi / 2, 1.571, 5e-4)
assert isclose(1 / -0.1, -10) and isclose(1 / -0.01, -100) and isclose(1 / 0.01, 100)
arctan_part = lambda lo, hi: sp.atan(hi) - sp.atan(lo)
assert near(float(arctan_part(1, 2) - arctan_part(R(1, 2), 1)), 0, 1e-12)
# checkpoint-9-6-not-multiplication
assert same(sp.diff(x * sp.sin(x) + sp.cos(x), x), x * sp.cos(x))
assert same(sp.diff(x**2 / 2 * sp.sin(x), x), x * sp.sin(x) + x**2 / 2 * sp.cos(x))
# checkpoint-9-6-signed-area
assert integral(x**2 - 3, x, 0, 3) == 0
area = integral(3 - x**2, x, 0, sp.sqrt(3)) + integral(x**2 - 3, x, sp.sqrt(3), 3)
assert same(area, 4 * sp.sqrt(3)) and near(4 * sqrt(3), 6.93, 5e-3)

# ---------------------------------------------------------------- 9.7
# checkpoint-9-7-two-directions
F = x**3 + 5
G = sp.integrate(F.subs(x, t), (t, 1, x))
assert same(G, x**4 / 4 + 5 * x - R(21, 4)) and same(sp.diff(G, x), F)
assert same(sp.integrate(3 * t**2, (t, 1, x)), x**3 - 1) and F.subs(x, 1) == 6
# checkpoint-9-7-substitution-orientation
assert integral(x * (2 - x)**5, x, 0, 2) == R(64, 21) == integral((2 - u) * u**5, u, 0, 2)
assert R(64, 3) - R(128, 7) == R(64, 21) and near(64 / 21, 3.05, 5e-3)
# checkpoint-9-7-three-meanings
assert integral(2 * t, t, 0, 3) == 9 and same(sp.integrate(2 * t, (t, 0, x)), x**2)
# aside-9-7-phone-drift
drift = lambda s, a=0.01: a * s**2 / 2
assert isclose(drift(60), 18) and isclose(drift(3600), 64800) and near(9.8 / 0.01, 1000, 25)
assert isclose(drift(600, 0.0001), 18)
# project-reconstruct-function-from-rate: figure data, first trapezoid, and totals
rate = [2.0, 2.8, 3.4, 3.0, 2.2, 1.6, 1.2, 0.8, 0.5]
assert max(rate) == rate[2] == 3.4 and rate[-1] == 0.5 and rate[2:] == sorted(rate[2:], reverse=True)
assert isclose((rate[0] + rate[1]) / 2, 2.4) and isclose(12 + 2.4, 14.4)
assert isclose(sum((a + c) / 2 for a, c in zip(rate, rate[1:])), 16.25)
Q = 12 + sp.integrate(2 + sp.sin(sp.pi * t / 4), (t, 0, x))
assert same(Q, 12 + 2 * x + 4 / sp.pi * (1 - sp.cos(sp.pi * x / 4))) and Q.subs(x, 8) == 28

print("ch09: all checks passed")
