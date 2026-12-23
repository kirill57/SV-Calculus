"""Checks for the numbers and formulas added to Chapter 7 in the December 2026 revision."""
import math
from itertools import permutations
from math import acos, asin, atan, cos, degrees, exp, log, pi, radians, sin, sqrt, tan

import sympy as sp
from sympy import Rational as R

x, y, t, h, w, s, d, H, P, K, r, e = sp.symbols("x y t h w s d H P K r e", positive=True)


def close(value, target, tol):
    return abs(float(value) - target) <= tol


def newton(f, df, start, steps):
    out = [start]
    for _ in range(steps):
        out.append(out[-1] - f(out[-1]) / df(out[-1]))
    return out


# ---------------------------------------------------------------- 7.1
# balloon example, size check: radius after one more second
V3 = 36 * pi
V4 = V3 + 24 * pi
assert close((V4 / (4 * pi / 3)) ** (1 / 3), 45 ** (1 / 3), 1e-9) and close(45 ** (1 / 3), 3.56, 0.005) and (V4 / (4 * pi / 3)) ** (1 / 3) - 3 < 2 / 3

# checkpoint-7-1-relation-to-rates
assert close(8 * pi * 3 * 2 / 3, 16 * pi, 1e-12) and close(16 * pi, 50.3, 0.05)

# checkpoint-7-1-differentiate-before-substituting
assert -2 * 8 * 3 / (2 * 6) == -4

# checkpoint-7-1-both-ends-equally-fast
assert close(5 * sqrt(2), 7.07, 0.005) and close(2 * 50, 100, 0)

# aside-7-1-midpoint-of-the-ladder: circle of radius 5, and the quarter-way ellipse
assert sp.expand((x / 2) ** 2 + (y / 2) ** 2 - (x**2 + y**2) / 4) == 0
X, Y = sp.symbols("X Y")
assert sp.expand((4 * X / 3) ** 2 + (4 * Y) ** 2 - R(16, 9) * (X**2 + 9 * Y**2)) == 0  # axes 3 to 1

# aside-7-1-ladder-breaks-sound-barrier
yy = sp.sqrt(100 - (2 * t) ** 2)
assert sp.simplify(sp.diff(yy, t, 2) + 400 / yy**3) == 0
assert close(20 / 1125, 0.018, 0.0005) and close(20 / 1125 * 12, 0.2, 0.02)
assert close(400 / 512, 0.8, 0.02) and 400 / 32 > 12

# checkpoint-7-1-shadow-tip-speed
assert sp.solve(sp.Eq(15 / (x + s), 6 / s), s)[0] == 2 * x / 3 and R(5, 3) * 4 == R(20, 3)

# checkpoint-7-1-half-the-depth
assert close(2 / pi, 0.64, 0.005) and close((2 / pi) / (1 / (2 * pi)), 4, 1e-12)

# ex-sec-7-1-airplane-radar and checkpoint-7-1-radar-overhead
assert sqrt(15**2 - 9**2) == 12 and 15 / 12 * -200 == -250 and 250 * 3.6 == 900
assert 9**2 + 40**2 == 41**2 and close(40 / 41 * -250, -244, 0.5)

# ---------------------------------------------------------------- 7.2
# checkpoint-7-2-translation-first
A = (w + 4) * (600 / w + 6)
assert sp.simplify(A - (624 + 6 * w + 2400 / w)) == 0 and sp.solve(sp.diff(A, w), w) == [20]

# checkpoint-7-2-constraint-one-variable
assert sp.solve([2 * x + y - 200, y - 2 * x], [x, y]) == {x: 50, y: 100}

# checkpoint-7-2-box-from-any-sheet
V = x * (s - 2 * x) ** 2
assert sp.expand(sp.diff(V, x) - (s - 2 * x) * (s - 6 * x)) == 0
assert sp.simplify(V.subs(x, s / 6) - 2 * s**3 / 27) == 0 and R(2 * 12**3, 27) == 128

# checkpoint-7-2-how-wasteful-is-a-tall-can
Vc, Sc = pi * 3.3**2 * 10.2, 2 * pi * 3.3 * (3.3 + 10.2)
rb = (Vc / (2 * pi)) ** (1 / 3)
Sb = 6 * pi * rb**2
assert close(Vc, 349, 0.5) and close(Sc, 279.9, 0.05) and close(rb, 3.82, 0.005) and close(Sb, 274.4, 0.1)
assert close(100 * (Sc / Sb - 1), 2, 0.1) and close(100 * (1 - 3.3 / rb), 14, 0.5)

# ex-sec-7-2-where-to-stand
th = sp.atan(4 / x) - sp.atan(1 / x)
assert sp.simplify(sp.diff(th, x) - 3 * (4 - x**2) / ((x**2 + 16) * (x**2 + 1))) == 0
ang = lambda v: degrees(atan(4 / v) - atan(1 / v))
assert close(radians(ang(2)), 0.644, 0.0005) and close(ang(2), 36.9, 0.05)
assert close(ang(1), 31.0, 0.05) and close(ang(4), 31.0, 0.05)
a, b = sp.symbols("a b", positive=True)
assert sp.expand(a * (x**2 + b**2) - b * (x**2 + a**2) - (a - b) * (x**2 - a * b)) == 0

# checkpoint-7-2-one-wire-two-shapes
Aw = lambda v: v * v / (4 * pi) + (100 - v) ** 2 / 16
xs = 100 * pi / (4 + pi)
assert close(xs, 44.0, 0.05) and close(xs / (2 * pi) - (100 - xs) / 8, 0, 1e-12)
assert Aw(0) == 625 and close(Aw(xs), 350, 0.1) and close(Aw(100), 796, 0.5) and close(Aw(100), 2500 / pi, 1e-9)

# aside-7-2-37-percent-rule: optimum of -x ln x, and the plan on three candidates
f = -x * sp.log(x)
assert sp.solve(sp.diff(f, x), x) == [sp.exp(-1)] and sp.simplify(f.subs(x, sp.exp(-1)) - sp.exp(-1)) == 0


def plan(order):
    for c in order[1:]:
        if c > order[0]:
            return c
    return order[-1]


assert [q for q in permutations((1, 2, 3)) if plan(q) == 3] == [(1, 3, 2), (2, 1, 3), (2, 3, 1)]
n = 100  # "whether there are a hundred candidates or a million"
best = max((k / n) * sum(1 / j for j in range(k, n)) for k in range(1, n))
assert close(best, 0.37, 0.005)

# checkpoint-7-2-domain-is-part-of-problem
Pq = lambda q: -q * q + 40 * q - 300
assert Pq(15) == 75 and Pq(7.5) == -56.25 and max(range(16), key=Pq) == 15 and 40 - 2 * 15 == 10

# ---------------------------------------------------------------- 7.3
# comparisons added to the cube-root, ball and tower examples
assert close(4 + 1 / 48 - 65 ** (1 / 3), 0.0001, 0.00002)
assert close(4 * pi / 3 * (3.02**3 - 27), 2.28, 0.005) and close(36 * pi * 0.02, 2.26, 0.005)
tw = [100 * tan(radians(v)) for v in (79, 80, 81)]
assert [round(v, 1) for v in tw] == [514.5, 567.1, 631.4]
assert close(tw[1] - tw[0], 52.7, 0.06) and close(tw[2] - tw[1], 64.2, 0.06) and close(100 * pi / 180 / cos(radians(80)) ** 2, 57.9, 0.05)
assert (1 / cos(radians(80)) ** 2) / (1 / cos(radians(45)) ** 2) > 16

# checkpoint-7-3-sine-of-31-degrees
assert close(0.5 + sqrt(3) / 2 * pi / 180, 0.5151, 0.00005) and close(sin(radians(31)), 0.5150, 0.00005)
assert close(0.5 + sqrt(3) / 2, 1.3660, 0.00005) and close(0.5 + 0.5 * pi / 180, 0.5087, 0.00005)
assert close(0.5 - sqrt(3) / 2 * pi / 180, 0.4849, 0.00005)

# checkpoint-7-3-local-means-local
assert sp.simplify(1 / (1 - x) - 1 - x - x**2 / (1 - x)) == 0
assert close(0.01 / 0.9, 0.011, 0.0002) and close(0.5 / (0.01 / 0.9), 45, 1e-9) and close(25 * 1.8, 45, 1e-9)

# checkpoint-7-3-derivative-as-multiplier
assert close(1 / (36 * pi), 0.0088, 0.00005) and close(1 / (144 * pi), 0.0022, 0.00005)

# checkpoint-7-3-relative-versus-absolute-error
assert close(100 * 42 / 42195, 0.1, 0.001) and 0.5 / 8 == 0.0625

# checkpoint-7-3-narrower-artery
assert close(0.95**4, 0.8145, 0.00005) and close(0.5**0.25, 0.841, 0.0005)

# aside-7-3-measuring-the-earth
assert close(360 / 7.2, 50, 1e-9) and close(100 * 0.1 / 7.2, 1.4, 0.02)
assert close(250000 * 0.1 / 7.2, 3500, 50) and 360 * 111 == 39960

# checkpoint-7-3-sensitivity
g = d + H**2 / d
assert sp.solve(sp.diff(g, d), d) == [H] and sp.simplify(sp.diff(g, d, 2) - 2 * H**2 / d**3) == 0
assert close(1134 * pi / 180, 19.8, 0.05) and close((100 + 567**2 / 100) * pi / 180, 58, 0.5)

# ---------------------------------------------------------------- 7.4
# x_2 = 577/408 for sqrt 2, and the clay tablet aside
half = lambda v: (v + 2 / v) / 2
assert half(R(3, 2)) == R(17, 12) and half(R(17, 12)) == R(577, 408)
tablet = 1 + R(24, 60) + R(51, 3600) + R(10, 216000)
assert close(tablet, 1.41421296, 1e-8) and 0 < sqrt(2) - float(tablet) < 1e-6


def base60(v, places):
    out = [int(v)]
    v -= int(v)
    for _ in range(places):
        v *= 60
        out.append(int(v))
        v -= int(v)
    return out


assert base60(R(577, 408), 4) == [1, 24, 51, 10, 35] and base60(sp.sqrt(2), 4) == [1, 24, 51, 10, 7]

# checkpoint-7-4-tangent-as-root-finder
assert 3 + R(1, 6) == R(19, 6) and R(19, 6) ** 2 == R(361, 36) and close(R(361, 36), 10.03, 0.003)

# checkpoint-7-4-cube-root-formula
assert sp.simplify(x - (x**3 - 5) / (3 * x**2) - (2 * x**3 + 5) / (3 * x**2)) == 0

# ex-sec-7-4-mars-kepler-equation
E = newton(lambda v: v - 0.0934 * sin(v) - pi / 2, lambda v: 1 - 0.0934 * cos(v), pi / 2, 3)
assert close(E[1], 1.664196, 5e-7) and close(E[2], 1.663793, 5e-7) and round(E[3], 6) == 1.663793
assert round(0.000407 / 1.00871, 6) == 0.000403 and round(1.664196 - 0.000403, 6) == 1.663793
assert close(E[1] - 0.0934 * sin(E[1]) - pi / 2, 0.000407, 1e-6) and close(1 - 0.0934 * cos(E[1]), 1.00871, 5e-6)
assert close(degrees(E[3]), 95.3, 0.05)

# checkpoint-7-4-local-method
assert close(math.log2(1e11), 36.5, 0.05) and 2**37 > 1e11 > 2**36 and 0.1**16 < 1e-12 < 0.1**8

# checkpoint-7-4-divide-by-multiplying
it = [R(1, 10)]
for _ in range(3):
    it.append(it[-1] * (2 - 7 * it[-1]))
assert it[1:3] == [R(13, 100), R(1417, 10000)] and close(it[3], 0.14284777, 1e-12)
assert [1 - 7 * v for v in it] == [R(3, 10), R(9, 100), R(81, 10000), R(6561, 10**8)]

# aside-7-4-fast-inverse-square-root
q = (1 + e) * (3 - (1 + e) ** 2) / 2
assert sp.expand(q - (1 - R(3, 2) * e**2 - e**3 / 2)) == 0 and close(1.5 * 0.035**2, 0.002, 0.0002)

# checkpoint-7-4-failure-modes
c = 1 / sp.sqrt(5)
step = lambda v: sp.simplify(v - (v**3 - v) / (3 * v**2 - 1))
assert sp.simplify(step(c) + c) == 0 and sp.simplify(step(-c) - c) == 0 and 2**10 > 1000 > 2**9

# checkpoint-7-4-stop-safely
assert close(0.2**10 * 1e7, 1.0, 0.03) and close(1e6 * (1.414**2 - 2), -604, 0.01)
assert close(sqrt(2) - 1.414, 0.0002, 0.00002)
k3 = lambda v: v**3 - 2 * v - 5
assert close(k3(2.09), -0.051, 0.0005) and close(k3(2.10), 0.061, 1e-9) and close(k3(2.0946), 0, 0.001)

# ---------------------------------------------------------------- 7.5
# checkpoint-7-5-algae-on-a-pond
assert 60 / 800 == 0.075 and close(0.075 * 2000, 150, 1e-9) and close(log(2.5) / 0.075, 12.2, 0.05)

# checkpoint-7-5-half-life-doubling
assert 200 / 2**3 == 25

# aside-7-5-dating-the-iceman
# Conventional radiocarbon age 4550 BP (Bonani et al. 1994) is defined with mean life 8033 years.
assert close(exp(-4550 / 8033), 0.57, 0.005)
assert close(5730 * log(1 / 0.57) / log(2), 4650, 10) and close(5730 / log(2), 8270, 5)
assert close(8270 * 0.01 / 0.57, 145, 0.5)

# checkpoint-7-5-twenty-years-at-five-percent
assert close(log(2) / 0.05, 13.9, 0.05) and close(exp(1), 2.72, 0.005)

# aside-7-5-rule-of-72
D72 = lambda p: log(2) / log(1 + p / 100)
assert [round(D72(p), 1) for p in (3, 6, 8, 12)] == [23.4, 11.9, 9.0, 6.1] and close(D72(8), 9.006, 0.0005)
assert all(72 % j == 0 for j in (2, 3, 4, 6, 8, 9, 12))

# checkpoint-7-5-last-eleven-cents
assert [round(v, 2) for v in (1000 * 1.05, 1000 * (1 + 0.05 / 12) ** 12, 1000 * exp(0.05))] == [1050, 1051.16, 1051.27]

# checkpoint-7-5-same-law-many-stories
assert 24 - 20 * 0.75**2 == 12.75 and 24 - 20 * 0.75 == 9

# checkpoint-7-5-constant-relative-rate
for fn, rate in ((5 * sp.exp(3 * t), 3), (t**3, 3 / t), (2**t, sp.log(2)), (sp.exp(t) + 1, sp.exp(t) / (sp.exp(t) + 1))):
    assert sp.simplify(sp.diff(fn, t) / fn - rate) == 0

# ---------------------------------------------------------------- 7.6
# checkpoint-7-6-exponential-cannot-last
assert close(math.log2(6e39), 132.1, 0.05) and close(133 * 20 / 60, 44, 0.5)

# checkpoint-7-6-carrying-capacity-factor and checkpoint-7-6-largest-steady-catch
fish = lambda p: 0.5 * p * (1 - p / 4000)
for p, val in ((100, 48.75), (2000, 500), (3900, 48.75), (5000, -625), (3800, 95)):
    assert close(fish(p), val, 1e-9)

# maximum of the logistic rate: K/2 with value rK/4
G = r * P * (1 - P / K)
assert sp.solve(sp.diff(G, P), P) == [K / 2] and sp.simplify(G.subs(P, K / 2) - r * K / 4) == 0


def logistic(tt, cap, start, rate):
    return cap / (1 + (cap - start) / start * exp(-rate * tt))


# checkpoint-7-6-half-the-school
assert close(log(99) / 0.7, 6.6, 0.05) and 0.7 * 1000 * 0.5 == 350
assert close(0.7 * 20 * 0.99, 14, 0.2) and close(350 / (0.7 * 20 * 0.99), 25, 0.3)

# ex-sec-7-6-yeast-in-a-flask
yeast = {0: 9.6, 2: 29.0, 4: 71.1, 6: 174.6, 8: 350.7, 10: 513.3, 12: 594.8, 14: 640.8, 16: 655.9, 18: 661.8}
assert close(663 / 9.6 - 1, 68.1, 0.05) and close(663 / 513.3 - 1, 0.292, 0.0005)
assert close(log(68.1 / 0.292) / 10, 0.545, 0.0005)
model = lambda v: 663 / (1 + 68 * exp(-0.545 * v))
assert close(model(8), 355, 0.5) and close(model(14), 642, 0.5)
assert max(abs(model(v) / m - 1) for v, m in yeast.items()) < 0.085
assert close(log(68) / 0.545, 7.7, 0.05) and close(0.545 * 663 / 4, 90, 0.5)

# aside-7-6-logistic-in-steps
for rr, levels in ((2.8, (0.643, 0.643)), (3.2, (0.513, 0.799))):
    v = 0.2
    for _ in range(400):
        v = rr * v * (1 - v)
    pair = sorted((v, rr * v * (1 - v)))
    assert close(pair[0], levels[0], 0.0005) and close(pair[1], levels[1], 0.0006)
assert sp.simplify(r - 2 * r * (1 - 1 / r) - (2 - r)) == 0

# checkpoint-7-6-early-data-hide-k
day4 = [logistic(4, 1000, 10, 0.5), logistic(4, 10000, 10, 0.5), 10 * exp(2)]
day12 = [logistic(12, 1000, 10, 0.5), logistic(12, 10000, 10, 0.5), 10 * exp(6)]
assert [round(v, 1) for v in day4] == [69.5, 73.4, 73.9] and [round(v) for v in day12] == [803, 2877, 4034]
assert day4[2] / day4[0] - 1 < 0.065

# ---------------------------------------------------------------- 7.7
# checkpoint-7-7-shortest-path-reflection
assert 3 - R(6, 2) == 0 and close(sqrt(80), 8.94, 0.005)
assert close(6 / sqrt(45), 2 / sqrt(5), 1e-12) and close(2 / sqrt(5), 2 / sqrt(2**2 + 1), 1e-12)

# checkpoint-7-7-full-length-mirror: eyes at height c, mirror from c/2 to (c+180)/2
eye = sp.symbols("eye", positive=True)
assert sp.simplify((eye + 180) / 2 - eye / 2) == 90

# checkpoint-7-7-least-time-not-least-distance
T = lambda v, v1, v2: sqrt(v * v + 16) / v1 + sqrt((7 - v) ** 2 + 9) / v2
assert close(7 * sqrt(2), 9.90, 0.005) and close(T(4, 3, 4), 2.946, 0.0005) and close(T(3, 3, 4), 2.917, 0.0005)
assert min((T(j / 1000, 3, 4), j / 1000) for j in range(7001))[1] == 3
assert 1 / 4 - 1 / 3 < 0 and min((T(j / 1000, 4, 3), j / 1000) for j in range(7001))[1] > 4

# aside-7-7-dog-and-snell
run, swim = 6.4, 0.91
yd = 10 / sqrt((run / swim) ** 2 - 1)
Td = lambda v: (15 - v) / run + sqrt(v * v + 100) / swim
assert close(swim / run, 0.142, 0.0005) and close(yd, 1.44, 0.005)
assert close(Td(yd), 13.2, 0.05) and close(sqrt(15**2 + 10**2) / swim, 19.8, 0.05)
assert Td(yd) < Td(yd - 0.1) and Td(yd) < Td(yd + 0.1)

# checkpoint-7-7-light-trapped-in-water
assert close(sin(radians(45)) / 1.33, 0.532, 0.0005) and close(degrees(asin(sin(radians(45)) / 1.33)), 32.1, 0.05)
assert close(1.33 * sin(radians(60)), 1.15, 0.005) and close(degrees(asin(1 / 1.33)), 48.8, 0.06)


# aside-7-7-rainbow: closed form, numerical minimum, spread, colors, and figure coordinates
def turn(alpha, index):
    return 180 + 2 * alpha - 4 * degrees(asin(sin(radians(alpha)) / index))


assert sp.solve(sp.Eq(4 * x, R(16, 9) - (1 - x)), x) == [R(7, 27)]
al = degrees(acos(sqrt(7 / 27)))
be = degrees(asin(0.75 * sin(radians(al))))
assert close(al, 59.4, 0.05) and close(be, 40.2, 0.05) and close(turn(al, 4 / 3), 138, 0.05)
assert min(turn(j / 100, 4 / 3) for j in range(9000)) >= turn(al, 4 / 3) - 1e-9
band = [turn(j / 10, 4 / 3) for j in range(500, 701)]
assert max(band) - min(band) < 3
for index, back in ((1.331, 42.4), (1.343, 40.6)):
    assert close(180 - min(turn(j / 100, index) for j in range(9000)), back, 0.05)
p1 = 180 - al
p2 = p1 - (180 - 2 * be)
p3 = p2 - (180 - 2 * be)
assert close(p1, 120.61, 0.01) and close(p2, 21.02, 0.02) and close(p3, -78.57, 0.03)
hy = 2 * sin(radians(p1))
vx = 2 * cos(radians(p3)) + (hy - 2 * sin(radians(p3))) / tan(radians(180 - turn(al, 4 / 3)))
assert close(hy, 1.7213, 0.001) and close(vx, 4.485, 0.01)

# checkpoint-7-7-path-as-unknown: sin(theta)/v agrees in all layers on the quickest path
from scipy.optimize import minimize

T3 = lambda u: sqrt(u[0] ** 2 + 1) + sqrt((u[1] - u[0]) ** 2 + 1) / 2 + sqrt((6 - u[1]) ** 2 + 1) / 3
u1, u2 = minimize(T3, [2, 4], method="Nelder-Mead", options={"xatol": 1e-10, "fatol": 1e-14}).x
ratios = [u1 / sqrt(u1**2 + 1), (u2 - u1) / sqrt((u2 - u1) ** 2 + 1) / 2, (6 - u2) / sqrt((6 - u2) ** 2 + 1) / 3]
assert max(ratios) - min(ratios) < 1e-5

# ---------------------------------------------------------------- 7.8
# checkpoint-7-8-critical-point-outside-domain
Pc = lambda q: -q * q + 80 * q - 1200
assert [max((Pc(q), q) for q in range(lo, hi + 1)) for lo, hi in ((0, 30), (30, 70), (50, 100))] == [(300, 30), (400, 40), (300, 50)]

# checkpoint-7-8-local-not-absolute
assert sp.expand((x + 1) ** 2 * (x - 2) - (x**3 - 3 * x - 2)) == 0

# checkpoint-7-8-newton-can-fail
cub, dcub = lambda v: v**3 - 4 * v, lambda v: 3 * v * v - 4
assert close(cub(1.1), -3.069, 1e-9) and close(dcub(1.1), -0.37, 1e-9)
assert close(cub(1.5), -2.625, 1e-9) and close(dcub(1.5), 2.75, 1e-9) and close(2 / sqrt(3), 1.155, 0.0005)
left, right = newton(cub, dcub, 1.1, 12), newton(cub, dcub, 1.5, 6)
assert close(left[1], -7.19, 0.006) and close(left[-1], -2, 1e-9)
assert close(right[1], 2.45, 0.005) and close(right[2], 2.10, 0.005) and close(right[3], 2.007, 0.0005) and close(right[-1], 2, 1e-9)

# checkpoint-7-8-nudge-the-start
cyc, dcyc = lambda v: v**3 - 2 * v + 2, lambda v: 3 * v * v - 2
assert sp.simplify(x - (x**3 - 2 * x + 2) / (3 * x**2 - 2) - (2 * x**3 - 2) / (3 * x**2 - 2)) == 0
near, good = newton(cyc, dcyc, 0.1, 40), newton(cyc, dcyc, -2, 6)
assert close(near[1], 1.0142, 0.00005) and close(near[2], 0.0797, 0.00005) and close(near[40], 0, 1e-9)
assert close(good[1], -1.8, 1e-12) and close(good[-1], -1.7693, 0.00005)

# checkpoint-7-8-method-as-good-as-question
Vb = x * (12 - 2 * x) ** 2
assert sp.diff(Vb, x).subs(x, 6) == 0 and Vb.subs(x, 6) == 0 and sp.diff(Vb, x).subs(x, 2) == 0
assert cyc(0.5) == 1.125 and cyc(-2) < 0 < cyc(-1)

# ---------------------------------------------------------------- 7.9
# checkpoint-7-9-build-the-function-first
hb = sp.solve(x**2 + 4 * x * h - 1200, h)[0]
assert sp.simplify(x**2 * hb - x * (1200 - x**2) / 4) == 0

# checkpoint-7-9-same-derivative-different-jobs
assert close(120 * pi, 377, 0.5) and close(2 * 20 * 0.1, 4, 1e-12) and close(log(2) / 0.15, 4.6, 0.05)
assert close(newton(lambda v: exp(v) + v - 5, lambda v: exp(v) + 1, 1.3, 5)[-1], 1.307, 0.0005)
assert sp.solve(sp.diff(x**2 + (20 - x) ** 2, x), x) == [10]

# checkpoint-7-9-model-is-a-promise
rel = lambda p: R(2, 5) * (1 - R(p, 500))
assert rel(50) == R(36, 100) and rel(150) == R(28, 100) and rel(5) == R(396, 1000) and rel(10) == R(392, 1000)

# checkpoint-7-9-three-checks
Vk = sp.pi * (2 * h / 5) ** 2 * h / 3
assert sp.simplify(Vk - 4 * sp.pi * h**3 / 75) == 0 and sp.simplify(sp.diff(Vk, h) - 4 * sp.pi * h**2 / 25) == 0
assert close(-3 / (4 * pi), -0.24, 0.002) and close(Vk.subs(h, 5), 20.9, 0.05)
assert close(Vk.subs(h, 5) / 3, 7, 0.05) and close(5 / 7, 0.7, 0.02)

print("ch07: all checks passed")
