"""Numerical and algebraic checks for the revised Chapter 1."""
from fractions import Fraction as F
from itertools import product
from math import isclose, isqrt, pi, sin

import sympy as sp


def near(value, target, tol):
    return abs(value - target) <= tol


# ---------------------------------------------------------------- 1.1
# checkpoint-1-1-distance-as-memory: half-hour changes for Driver B
b = [0, 10, 40, 40, 100]
assert [y - x for x, y in zip(b, b[1:])] == [10, 30, 0, 60]
# ex-sec-1-1-average-from-clock-times
assert 52422 - 52310 == 112 and F(112) / F(7, 4) == 64
# aside-1-1-two-photographs
assert F(10) / F(8, 60) == 75 and 70 * F(2, 15) == F(28, 3) and near(28 / 3, 9.33, 0.005)
# checkpoint-1-1-units-as-instructions
assert 12 * 5 == 60 and F(90, 6) == 15 and isclose(12 / 5, 2.4)
# ex-sec-1-1-bolt-splits
splits = [2.89, 1.75, 1.67, 1.61, 1.66]
assert isclose(sum(splits), 9.58)
assert [round(20 / s, 2) for s in splits] == [6.92, 11.43, 11.98, 12.42, 12.05]
assert near(100 / 9.58, 10.44, 0.005)
assert near(20 / 1.61 * 3.6, 44.7, 0.05) and near(20 / 1.61 * 3600 / 1609.344, 27.8, 0.05)
# checkpoint-1-1-distance-to-velocity
for d, h, v in [(F("106.2"), F("0.1"), 62), (F("100.602"), F("0.01"), F("60.2")),
                (F("100.06002"), F("0.001"), F("60.02"))]:
    assert (d - 100) / h == v
# ex-sec-1-1-heartbeats-in-a-day
assert 60 * 480 == 28800 and 80 * 960 == 76800 and 28800 + 76800 == 105600
assert near(105600 / 1440, 73.3, 0.05)
# checkpoint-1-1-velocity-to-distance
assert 45 * F(1, 3) + 0 * F(1, 6) + 66 * F(1, 2) == 48
assert F("18246.3") + 48 == F("18294.3") and F(45 + 0 + 66, 3) == 37
# checkpoint-1-1-two-questions-inverse
assert 12000 + 50 * 3 == 12150 and 40000 + 150 == 40150 and F(12150 - 12000, 3) == 50

# ---------------------------------------------------------------- 1.2
# checkpoint-1-2-graphs-of-constant-velocity
assert 15 * 2 - 12 * 2 == 6
# checkpoint-1-2-slope-is-velocity
m = F(21 - 9, 25 - 10)
assert m == F(4, 5) and m * 60 == 48 and 9 - m * 10 == 1 and F(21, 25) == F("0.84")
# aside-1-2-rope-around-earth
assert near(1 / (2 * pi), 0.159, 0.0005)
# checkpoint-1-2-area-is-distance
assert 20 * (8 - 3) == 100 and 20 * 8 == 160 and F(20, 5) == 4
# ex-sec-1-2-lightning
assert 343 * 6 == 2058 and near(0.343, 1 / 3, 0.011)
# checkpoint-1-2-echo
assert 343 * 1.5 == 514.5 and near(514.5 / 2, 257, 0.5)
# checkpoint-1-2-inverse-clues
assert [45 - 10, 80 - 45, 120 - 80] == [35, 35, 40] and 10 + 35 * 3 == 115
# checkpoint-1-2-why-constant-matters
assert 30 * F(1, 4) == F("7.5") and 70 * F(3, 4) == F("52.5")
assert F("7.5") + F("52.5") == 60 and 60 * F(1, 4) == 15

# ---------------------------------------------------------------- 1.3
# checkpoint-1-3-signed-velocity: all heights compatible with the speeds
assert {40 + x * 12 + y * 24 for x, y in product((1, -1), repeat=2)} == {76, 28, 52, 4}
# average velocity and average speed of the 80 out, 30 back trip
assert near(50 / 3, 16.7, 0.05) and near(110 / 3, 36.7, 0.05)
# checkpoint-1-3-displacement-versus-distance
assert sum(25 * (-1) ** k for k in range(8)) == 0 and 8 * 25 == 200 and 200 / 4 == 50
assert all(sum(25 * (-1) ** k for k in range(n)) == 25 for n in (1, 3, 5, 7))
# aside-1-3-fly-between-trains: first legs, ratio, total distance, displacement
gap, legs = F(100), []
for _ in range(40):
    t = gap / 125
    legs.append(75 * t)
    gap -= 100 * t
assert legs[:4] == [60, 12, F("2.4"), F("0.48")]
assert near(float(sum(legs)), 75, 1e-12)
assert near(float(sum((-1) ** k * x for k, x in enumerate(legs))), 50, 1e-12)
# checkpoint-1-3-area-below-axis
assert 20 * 3 + (-15) * 2 == 30 and 20 * 3 + 15 * 2 == 90 and 20 * 3 + (-15) * 5 == -15
# checkpoint-1-3-robot-returns
assert F(3 * 10, 2) == 15 and 10 + 5 + 15 == 30 and 3 * 10 + 2 * 15 == 60
# checkpoint-1-3-shape-from-signs
assert 4 + 3 * 2 - 1 * 2 == 8 and 4 + 1 * 2 - 3 * 2 == 0

# ---------------------------------------------------------------- 1.4
# ex-sec-1-4-half-hour-steps
s = [0, 18, 45, 45, 30]
d = [y - x for x, y in zip(s, s[1:])]
assert d == [18, 27, 0, -15] and [x / 0.5 for x in d] == [36, 54, 0, -30] and sum(d) == 30
# checkpoint-1-4-finite-differences
s = [5, 8, 6, 10, 16]
assert [y - x for x, y in zip(s, s[1:])] == [3, -2, 4, 6] and 3 - 2 + 4 + 6 == 11
# checkpoint-1-4-telescoping: one misread entry
s = [0, 2, 6, 17, 4, 9]
d = [y - x for x, y in zip(s, s[1:])]
assert d == [2, 4, 11, -13, 5] and sum(d) == 9
# checkpoint-1-4-collapsing-fractions
j = sp.symbols("j", positive=True)
assert sp.simplify(1 / j - 1 / (j + 1) - 1 / (j * (j + 1))) == 0
assert sum(F(1, k * (k + 1)) for k in range(1, 100)) == F(99, 100)
# checkpoint-1-4-change-one-step
pos = [0]
for v in (2, 4, 3, -3, 5):
    pos.append(pos[-1] + v)
assert pos == [0, 2, 6, 9, 6, 11]
# checkpoint-1-4-unequal-steps
pos = [6]
for v, dt in ((4, 2), (-1, 5), (3, 3)):
    pos.append(pos[-1] + v * dt)
assert pos == [6, 14, 9, 18] and 8 - 5 + 9 == 12


# ex-sec-1-4-tax-brackets
def tax(income):
    return (F(1, 10) * min(income, 10000) + F(1, 5) * max(0, min(income, 40000) - 10000)
            + F(3, 10) * max(0, income - 40000))


assert tax(50000) == 10000 and F(tax(50000), 50000) == F(1, 5)
assert tax(51000) - tax(50000) == 300 and 51000 - tax(51000) == 40700
# aside-1-4-galileo-odd-numbers
fall = [F("4.9") * n * n for n in range(5)]
assert [y - x for x, y in zip(fall, fall[1:])] == [F("4.9"), F("14.7"), F("24.5"), F("34.3")]
assert 10 * 5 ** 2 == 250
# aside-1-4-its-own-difference
assert all(2 ** k - 2 ** (k - 1) == 2 ** (k - 1) for k in range(1, 30))
assert sum(2 ** k for k in range(64)) == 2 ** 64 - 1 and near((2 ** 64 - 1) / 1e18, 18, 0.5)
assert sum(2 ** k for k in range(63)) == 2 ** 63 - 1
# checkpoint-1-4-two-directions-before-limits
assert 2 * 3 + 5 * 1 == 11

# ---------------------------------------------------------------- 1.5
# checkpoint-1-5-shrinking-average
q = lambda f, a, h: (f(a + h) - f(a)) / h
square = lambda t: t * t
assert [q(square, F(3), h) for h in (F(1), F("0.1"), F("-0.1"))] == [7, F("6.1"), F("5.9")]
# the corner of Section 1.3: one-sided averages 40 and -30
s13 = lambda t: 40 * t if t <= 2 else 80 - 30 * (t - 2)
assert (s13(F(2)) - s13(F("1.9"))) / F("0.1") == 40 and q(s13, F(2), F("0.1")) == -30
# checkpoint-1-5-bounce
y = lambda t: 5 * (1 - t) if t <= 1 else 4 * (t - 1)
assert (y(F(1)) - y(F("0.9"))) / F("0.1") == -5 and q(y, F(1), F("0.1")) == 4
# checkpoint-1-5-gap-to-tangent
gap = lambda t: t * t - (4 * t - 4)
assert gap(3) == 1 and gap(F("2.1")) == F("0.01") == gap(F("1.9"))
t = sp.symbols("t")
assert sp.expand((t - 2) ** 2 - (t ** 2 - (4 * t - 4))) == 0


# left, right, and midpoint sums; R_n - L_n = 8/n; the printed table
def sums(f, a, b, n):
    w = F(b - a, n)
    return (w * sum(f(a + k * w) for k in range(n)), w * sum(f(a + (k + F(1, 2)) * w) for k in range(n)),
            w * sum(f(a + (k + 1) * w) for k in range(n)))


table = {4: ("1.75", "2.625", "3.75"), 8: ("2.1875", "2.65625", "3.1875"),
         16: ("2.421875", "2.6640625", "2.921875")}
for n, row in table.items():
    low, mid, high = sums(square, 0, 2, n)
    assert (low, mid, high) == tuple(map(F, row)) and high - low == F(8, n) and low < F(8, 3) < high
# ex-sec-1-5-on-ramp
assert 2 * (0 + 9 + 16) == 50 and 2 * (9 + 16 + 21) == 92 and 92 - 50 == 2 * 21
# checkpoint-1-5-known-triangle
double = lambda t: 2 * t
low, _, high = sums(double, 0, 3, 3)
assert (low, high) == (6, 12)
low, _, high = sums(double, 0, 3, 6)
assert (low, high) == (F("7.5"), F("10.5")) and F(1, 2) * 3 * 6 == 9 == (low + high) / 2
assert (F("1.75") + F("3.75")) / 2 == F("2.75") > F(8, 3)
# aside-1-5-zeno
assert all(sum(F(1, 2 ** k) for k in range(1, n + 1)) == 1 - F(1, 2 ** n) for n in range(1, 20))
assert 2 ** 10 == 1024
# checkpoint-1-5-why-limits
assert F(8, 800) == F("0.01") and F(8, 8000) == F("0.001") and F(8, 7999) > F("0.001")
assert F("2.67") - F(8, 3) == F(1, 300) and F(8, 2400) == F(1, 300)

# ---------------------------------------------------------------- 1.6
# aside-1-6-sine-button
p5 = 0.5 - 0.5 ** 3 / 6 + 0.5 ** 5 / 120
assert round(p5, 6) == 0.479427 and round(sin(0.5), 6) == 0.479426
assert abs(p5 - sin(0.5)) < 2e-6 and near(abs(p5 - 0.5 ** 7 / 5040 - sin(0.5)), 5e-9, 0.5e-9)
# checkpoint-1-6-local-prediction
assert 4 + 4 * F("0.05") == F("4.2") and F("2.05") ** 2 == F("4.2025") and 3 ** 2 - (4 + 4) == 1
# checkpoint-1-6-growth-law
assert F("0.03") * 2000 == 60 and F("0.03") * 4000 == 120
# ex-sec-1-6-coffee-steps
T1 = 90 - F("0.05") * 70
T2 = T1 - F("0.05") * (T1 - 20)
assert T1 == F("86.5") and T1 - T2 == F("3.325") and T2 == F("83.175")
assert near(20 + 70 * float(sp.exp(-0.1)), 83.3, 0.05)
# checkpoint-1-6-nearness
assert 2 ** 9 < 1000 < 2 ** 10 and isclose(1.1 - 0.5, 0.6)

# ---------------------------------------------------------------- 1.7
# read-a-trip project
parts = [30 * 1, 50 * F(3, 2), 0, -20 * F(3, 2), 40]
assert sum(parts) == 115 and sum(map(abs, parts)) == 175
assert near(115 / 6, 19.2, 0.05) and near(175 / 6, 29.2, 0.05)
# checkpoint-1-7-same-displacement-different-trips
assert 130 - 30 == 100 and 130 + 30 == 160 and 32.5 * 4 == 130 == 65 * 2 and 4 + 1 == 2 + 2 + 1
# checkpoint-1-7-cannonballs: only 1 and 24 layers give squares (searched to 10^5)
pyr = lambda n: n * (n + 1) * (2 * n + 1) // 6
assert pyr(3) == 14 and pyr(4) == 30 and pyr(24) == 4900 == 70 ** 2
assert [n for n in range(1, 100001) if isqrt(pyr(n)) ** 2 == pyr(n)] == [1, 24]
# aside-1-7-difference-engine
p = [x * x + x + 41 for x in range(41)]
d1 = [y - x for x, y in zip(p, p[1:])]
assert p[:7] == [41, 43, 47, 53, 61, 71, 83] and d1[:6] == [2, 4, 6, 8, 10, 12]
assert {y - x for x, y in zip(d1, d1[1:])} == {2}
assert all(sp.isprime(v) for v in p[:40]) and p[40] == 41 ** 2
# checkpoint-1-7-limit-as-promise
h = sp.symbols("h", nonzero=True)
assert sp.simplify((5 * (1 + h) ** 2 - 5) / h - (10 + 5 * h)) == 0
assert 5 * F("0.002") == F("0.01") and [5 * x for x in (F("0.1"), F("0.01"), F("0.001"))] == [
    F("0.5"), F("0.05"), F("0.005")]

print("ch01: all checks passed")
