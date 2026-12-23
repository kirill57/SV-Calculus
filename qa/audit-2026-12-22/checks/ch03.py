"""Numerical and algebraic checks for the revised Chapter 3."""
from fractions import Fraction as F
from math import ceil, cos, e, exp, floor, isclose, pi, sin, sqrt, tan

import sympy as sp

x, h, t, n = sp.symbols("x h t n", real=True)


def near(value, target, tol):
    return abs(value - target) <= tol


# ---------------------------------------------------------------- 3.1
# checkpoint-3-1-average-to-instantaneous
assert sp.expand(((3 + h) ** 2 - 9) / h - (6 + h)) == 0
assert [6 + F(v) for v in ("0.1", "0.01", "-0.1")] == [F("6.1"), F("6.01"), F("5.9")]
# checkpoint-3-1-match-the-secants
for slope, icpt, t2 in [(5, -6, 3), (F("4.5"), -5, F("2.5")), (F("4.2"), F("-4.4"), F("2.2"))]:
    assert slope * 2 + icpt == 4 and slope * t2 + icpt == t2 ** 2 and 4 + (t2 - 2) == slope
assert F("2.5") ** 2 == F("6.25") and F("2.2") ** 2 == F("4.84")
# aside-3-1-archimedes-corners-pi
inside = {6: 3.0000, 12: 3.1058, 24: 3.1326, 48: 3.1394, 96: 3.1410}
outside = {6: 3.4641, 12: 3.2154, 24: 3.1597, 48: 3.1461, 96: 3.1427}
for k in inside:
    assert near(k * sin(pi / k), inside[k], 5.01e-5) and near(k * tan(pi / k), outside[k], 5.01e-5)
assert 3 + 10 / 71 < 96 * sin(pi / 96) < pi < 96 * tan(pi / 96) < 3 + 1 / 7
gap = [k * (tan(pi / k) - sin(pi / k)) for k in (6, 12, 24, 48, 96)]
assert all(0.2 < b / a < 0.26 for a, b in zip(gap, gap[1:]))
# checkpoint-3-1-limit-is-a-target
assert F(1, 3) - F(3, 10) == F(1, 30) and F(1, 3) - F(33, 100) == F(1, 300)
assert F(1, 3 * 10 ** 6) < F(1, 10 ** 6) < F(1, 3 * 10 ** 5)
# checkpoint-3-1-nearby-not-at-the-point
assert sp.limit((x + 3) * (x - 2) / (x - 2), x, 2) == 5
# checkpoint-3-1-tables-suggest-not-prove
S = sp.Rational
assert all(sp.sin(sp.pi / q) == 0 for q in (S(1, 10), S(1, 100), S(1, 1000)))
assert all(sp.sin(sp.pi / q) == 1 for q in (S(2, 5), S(2, 41), S(2, 401)))

# ---------------------------------------------------------------- 3.2
# checkpoint-3-2-limit-laws-nearby-pieces
assert 2 * 3 - (-2) ** 2 == 2 and F(3, -2 + 4) == F(3, 2)
# checkpoint-3-2-direct-substitution
assert sp.limit((x ** 2 - 4) / (x + 2), x, 2) == 0 and sp.limit((x ** 2 - 4) / (x - 2), x, 2) == 4
assert F("4.01") / F("0.01") == 401 and F("3.99") / F("-0.01") == -399
assert sp.limit((x ** 2 + x) / (x - 5), x, 2) == -2
# aside-3-2-ghosts-of-departed-quantities, including the closing question (error 6h + h^2)
assert sp.expand(((2 + h) ** 2 - 4) / h) == 4 + h
assert sp.expand(((2 + h) ** 3 - 8) / h) == 12 + 6 * h + h ** 2
# double-precision remark in 3.2: the unsimplified quotient returns 0 at 1e-15
assert (sqrt(4 + 1e-15) - 2) / 1e-15 == 0 and 1 / (sqrt(4 + 1e-15) + 2) == 0.25
# checkpoint-3-2-missing-middle-term
assert (F("3.01") ** 2 - 9) / F("0.01") == F("6.01")
# checkpoint-3-2-rationalize-and-check
assert sp.limit((sp.sqrt(x) - 3) / (x - 9), x, 9) == S(1, 6)
assert near(sqrt(9.1), 3.01662, 5e-6) and near((sqrt(9.1) - 3) / 0.1, 0.1662, 5e-5)
# checkpoint-3-2-squeeze-idea
assert F("0.1") ** 4 == F("0.0001") and 2 * 1 == 1 + 1 and (2 * 3, 3 ** 2 + 1) == (6, 10)

# ---------------------------------------------------------------- 3.3
# checkpoint-3-3-two-sided-needs-agreement
cost = lambda hours: 3 * ceil(hours)
assert (cost(1.999), cost(2), cost(2.001), cost(1.5)) == (6, 6, 9, 6)
# checkpoint-3-3-infinity-is-not-a-number
assert 1 / F("0.001") ** 2 == 10 ** 6 and 1 / F("0.0001") ** 2 == 10 ** 8
# checkpoint-3-3-limits-at-infinity
assert F(90, 89 + 1) == 1 and F(90, 899 + 1) == F("0.1")
# checkpoint-3-3-square-root-sign
assert near(sqrt(401) / -10, -2.002, 5e-4)
assert sp.limit(sp.sqrt(4 * x ** 2 + 1) / x, x, -sp.oo) == -2
# aside-3-3-the-lap-you-can-never-make-up, including the closing question (120 mph)
A = lambda v: 60 * v / (30 + v)
for v, a, tol in [(60, 40, 1e-9), (90, 45, 1e-9), (300, 54.5, .05), (3000, 59.4, .05), (30000, 59.94, .005)]:
    assert near(A(v), a, tol)
assert 2 / (F(1, 40) + F(1, 120)) == 60
# checkpoint-3-3-slant-by-division
assert sp.simplify((2 * x ** 2 + 3 * x) / (x + 1) - (2 * x + 1 - 1 / (x + 1))) == 0
assert F(1, 99 + 1) == F("0.01")
# checkpoint-3-3-hole-versus-vertical-asymptote
f33 = (x ** 2 - x - 2) / (x ** 2 - 4)
assert sp.limit(f33, x, 2) == S(3, 4) and sp.limit(f33, x, sp.oo) == 1
assert sp.limit(f33, x, -2, "-") == sp.oo and sp.limit(f33, x, -2, "+") == -sp.oo

# ---------------------------------------------------------------- 3.4
# checkpoint-3-4-epsilon-challenge
assert [F("6.98") < F(v) < F("7.02") for v in ("6.985", "7.03", "7.0199")] == [True, False, True]
# checkpoint-3-4-delta-as-response
assert 5 * F("0.09") == F("0.45") and 5 * F("0.0005") == F("0.0025") and 5 * F("0.001") == F("0.005")
# checkpoint-3-4-square-plate-tolerance
assert near(sqrt(98), 9.8995, 5e-5) and near(sqrt(102), 10.0995, 5e-5)
assert near(10 - sqrt(98), 0.1005, 5e-5) and near(sqrt(102) - 10, 0.0995, 5e-5)
# checkpoint-3-4-why-punctured
assert 2 * F("0.05") == F("0.1") and abs(-1 - 3) == 4
# checkpoint-3-4-delta-must-not-use-x: the choice min(1, eps/7) on a grid
for eps in (F(20), F(7), F(1), F(1, 50)):
    d = min(F(1), eps / 7)
    assert all(abs((3 + d * F(j, 100)) ** 2 - 9) < eps for j in range(-99, 100))
# aside-3-4-a-game-you-can-always-win
for eps, d, pick, err in [("0.3", "0.1", "2.09", "0.27"), ("0.03", "0.01", "1.991", "0.027"),
                          ("0.000003", "0.000001", "2.0000005", "0.0000015")]:
    assert F(d) == F(eps) / 3 and abs(F(pick) - 2) < F(d) and abs(3 * F(pick) + 1 - 7) == F(err) < F(eps)
assert 1 / (2 * pi * 17 + pi / 2) < 0.01 and 1 / (2 * pi * 17 - pi / 2) < 0.01
assert 1 / (2 * pi * 16 - pi / 2) > 0.01
# checkpoint-3-4-square-root-at-zero
assert F("0.1") ** 2 == F("0.01") and F("0.01") ** 2 == F("0.0001")

# ---------------------------------------------------------------- 3.5
# checkpoint-3-5-continuity-three-conditions
assert sp.limit((x ** 2 - 4) / (x - 2), x, 2) == 4
# checkpoint-3-5-removable-extension
assert sp.limit((x ** 2 + x - 6) / (x - 2), x, 2) == 5
assert sp.limit((sp.sqrt(x + 1) - 1) / x, x, 0) == S(1, 2)
# ex-3-5-tax-brackets
T = lambda inc: F(inc) / 10 if inc <= 10000 else 1000 + F(inc - 10000) / 5
assert T(10000) == 1000 and T(10001) == F("1000.2") and F(20, 100) * 10000 == 2000
assert 10000 - T(10000) == 9000 and 10001 - T(10001) == F("9000.8")
# checkpoint-3-5-composition-inner-limit
assert sp.limit(sp.cos((x ** 2 + sp.pi * x) / x), x, 0) == -1
# checkpoint-3-5-composition-outer-at-target: zeros of x sin(pi/x) at 1/k, nonzero between
assert all(sp.sin(sp.pi * k) == 0 for k in range(1, 6))
assert all(abs(sp.sin(sp.pi * (k + S(1, 2)))) == 1 for k in range(1, 6))
# checkpoint-3-5-composition-inner-jump
assert near(cos(1), 0.540, 5e-4) and cos(-1) == cos(1) and exp(-1) != e
# checkpoint-3-5-algebra-and-composition
assert (sp.sqrt(x + 2) / (x ** 2 - 9)).subs(x, 2) == -S(2, 5)

# ---------------------------------------------------------------- 3.6
# checkpoint-3-6-ivt-existence-not-formula
g36 = lambda v: 2 ** v + v - 5
assert g36(1) == -2 and g36(2) == 1
assert near(2 ** 1.7, 3.249, 5e-4) and near(2 ** 1.75, 3.364, 5e-4)
assert near(g36(1.7), -0.051, 5e-4) and near(g36(1.75), 0.114, 5e-4)
# subsec on bisection: sqrt(2) lies in [1,2] and is irrational
assert 1 < sp.sqrt(2) < 2 and not sp.sqrt(2).is_rational
# checkpoint-3-6-bisection-traps-a-root
assert F(3, 2) ** 2 - 3 == F("-0.75") and F(7, 4) ** 2 - 3 == F("0.0625")
assert near(1.625 ** 2 - 3, -0.359, 5e-4) and 1.625 < sqrt(3) < 1.75 and near(sqrt(3), 1.732, 5e-4)
assert 2 ** 9 < 1000 < 2 ** 10
# checkpoint-3-6-ivt-needs-continuity
assert near(tan(1), 1.557, 5e-4) and near(tan(2), -2.185, 5e-4) and 1 < pi / 2 < 2 < pi
# ex-sec-3-6-two-theorems-about-continuous-functions-4: table and extremes of x^3 - 3x on [-2,2]
cubic = lambda v: v ** 3 - 3 * v
assert [cubic(v) for v in (-2, -1, 0, 1, 2)] == [-2, 2, 0, -2, 2]
assert all(-2 <= cubic(F(j, 100)) <= 2 for j in range(-200, 201))
# cos x = x example
assert near(cos(1), 0.540, 5e-4) and cos(1) - 1 < 0 < cos(0)
# 40 meters of fencing
assert sp.expand(x * (20 - x) - (100 - (x - 10) ** 2)) == 0
# aside-3-6-equal-temperatures-on-the-equator: g(theta + pi) = -g(theta) for a sample periodic T
th = sp.symbols("theta", real=True)
Temp = 25 + 3 * sp.cos(th) + 2 * sp.sin(2 * th) - sp.cos(3 * th)
G = Temp - Temp.subs(th, th + sp.pi)
assert sp.simplify(sp.expand_trig(G + G.subs(th, th + sp.pi))) == 0

# ---------------------------------------------------------------- 3.7
# checkpoint-3-7-infinity-not-a-finite-target
assert 1 / F("0.001") ** 2 == 10 ** 6 and 1 / F("0.0005") ** 2 == 4 * 10 ** 6
# checkpoint-3-7-ivt-no-jump
assert (0 - 3, 8 - 3) == (-3, 5) and near(3 ** (1 / 3), 1.442, 5e-4)
assert (F(1, 0 - 1), F(1, 2 - 1)) == (-1, 1) and (0 - 1) ** 2 == (2 - 1) ** 2 == 1
# aside-3-7-a-shortest-walk-that-does-not-exist
walk = lambda s: s + sqrt(1 + s * s)
assert near(walk(.1), 1.10499, 5e-6) and near(walk(.01), 1.01005, 5e-6) and near(walk(.001), 1.00100, 5e-6)
assert all(1 < walk(s) < 1 + 2 * s for s in (2, 1, .5, .1, .01, .001))
# checkpoint-3-7-evt-hypotheses
assert sp.limit(1 / (1 + x ** 2), x, sp.oo) == 0
assert sp.sin(2 * sp.pi * S(1, 4)) == 1 and sp.sin(2 * sp.pi * S(3, 4)) == -1

# ---------------------------------------------------------------- 3.8
# checkpoint-3-8-sequence-as-function-on-integers
seq = [F(3)]
for _ in range(6):
    seq.append((seq[-1] + 1) / 2)
assert seq[1:5] == [2, F(3, 2), F(5, 4), F(9, 8)]
assert all(v == 1 + F(2, 2 ** k) for k, v in enumerate(seq))
# checkpoint-3-8-epsilon-N-cutoff
assert isclose(1 / sqrt(100), 0.1) and 1 / sqrt(10001) < 0.01 <= 1 / sqrt(10000)
# checkpoint-3-8-which-sequence-converges
assert [int(sp.sin(k * sp.pi / 2)) for k in range(1, 9)] == [1, 0, -1, 0, 1, 0, -1, 0]
assert all(sp.cos(k * sp.pi) == (-1) ** k for k in range(1, 6))
assert sp.simplify(n ** 2 / (n + 1) - n / (1 + 1 / n)) == 0
# checkpoint-3-8-nested-square-roots
r = [sqrt(2)]
for _ in range(20):
    r.append(sqrt(2 + r[-1]))
assert [round(v, 3) for v in r[:4]] == [1.414, 1.848, 1.962, 1.990] and near(r[-1], 2, 1e-10)
assert sp.expand((2 - x) * (1 + x) - (2 + x - x ** 2)) == 0
assert set(sp.solve(x ** 2 - x - 2, x)) == {2, -1}
# checkpoint-3-8-cosine-key
c = [1.0]
for _ in range(80):
    c.append(cos(c[-1]))
assert [round(v, 4) for v in c[:6]] == [1, .5403, .8576, .6543, .7935, .7014]
assert round(c[-1], 6) == 0.739085 and all(round(v, 6) == 0.739085 for v in c[36:])
# aside-3-8-rabbits-and-the-golden-ratio
fib = [1, 1]
while len(fib) < 25:
    fib.append(fib[-1] + fib[-2])
assert fib[:11] == [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
ratio = [F(b, a) for a, b in zip(fib, fib[1:])]
assert [round(float(v), 4) for v in ratio[:8]] == [1, 2, 1.5, 1.6667, 1.6, 1.625, 1.6154, 1.6190]
phi = (1 + sqrt(5)) / 2
assert near(phi, 1.6180, 5e-5) and near(1 / phi, 0.618, 5e-5) and near(phi, 1 + 1 / phi, 1e-12)
assert all(ratio[k + 1] == 1 + 1 / ratio[k] for k in range(20))
err = [float(v) - phi for v in ratio[:12]]
assert all(b * a < 0 and abs(b) <= abs(a) / phi + 1e-12 for a, b in zip(err, err[1:]))
u, v = 2, 7
for _ in range(40):
    u, v = v, u + v
assert near(v / u, phi, 1e-12)
# checkpoint-3-8-series-as-sequence
s = [sum(F(1, 3 ** k) for k in range(1, N + 1)) for N in range(1, 9)]
assert s[:3] == [F(1, 3), F(4, 9), F(13, 27)]
assert all(v == F(1, 2) * (1 - F(1, 3 ** N)) for N, v in enumerate(s, 1))

# ---------------------------------------------------------------- 3.9
# checkpoint-3-9-limit-watches-nearby
f39 = (x ** 2 - 1) / (x ** 2 - 3 * x + 2)
assert sp.limit(f39, x, 0) == -S(1, 2) and sp.limit(f39, x, 1) == -2 and sp.limit(f39, x, sp.oo) == 1
assert sp.limit(f39, x, 2, "-") == -sp.oo and sp.limit(f39, x, 2, "+") == sp.oo
# checkpoint-3-9-decision-guide
assert sp.limit((x ** 2 - 25) / (x - 5), x, 5) == 10 and sp.limit((x ** 2 - 25) / (x + 5), x, 5) == 0
assert sp.limit((2 * x - 1) / (x + 4), x, -sp.oo) == 2 and sp.limit(1 / (x - 4), x, 4, "-") == -sp.oo
assert [(w + abs(w)) / w for w in (.01, -.01)] == [2, 0]
# aside-3-9-the-plastic-number: Padovan list, ratios, and the closing question (114/86 onward)
rho = float(sp.nroots(x ** 3 - x - 1)[0])
assert near(rho, 1.3247, 5e-5)
P = [1, 1, 1]
while len(P) < 45:
    P.append(P[-2] + P[-3])
assert P[:16] == [1, 1, 1, 2, 2, 3, 4, 5, 7, 9, 12, 16, 21, 28, 37, 49]
assert near(28 / 21, 1.3333, 5e-5) and near(37 / 28, 1.3214, 5e-5) and near(49 / 37, 1.3243, 5e-5)
L, R = 1.0, 2.0
for _ in range(8):
    M = (L + R) / 2
    L, R = (L, M) if M ** 3 - M - 1 > 0 else (M, R)
hits = [(P[k + 1], P[k], L < P[k + 1] / P[k] < R) for k in range(len(P) - 1)]
last_miss = max(k for k, item in enumerate(hits) if not item[2])
assert hits[last_miss + 1][:2] == (114, 86) and near(P[-1] / P[-2], rho, 1e-5)
# checkpoint-3-9-derivative-as-next-limit
V = t ** 2 + 3 * t
assert (V.subs(t, S(3, 2)) - V.subs(t, 1)) / S(1, 2) == S(11, 2) and V.subs(t, S(3, 2)) == S(27, 4)
assert sp.expand((V.subs(t, 1 + h) - V.subs(t, 1)) / h) == 5 + h

print("ch03: all checks passed")
