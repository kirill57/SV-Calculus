"""Checks for the numbers and formulas added to Chapter 13 in the December 2026 revision."""
import math
from math import cos, e, exp, log, pi, sin, sqrt

import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from sympy import Rational as R

t, x, T, r, K, k, m, w, a, b, g, z, q, M, S, c = sp.symbols("t x T r K k m w a b g z q M S c", positive=True)
C, C1, C2 = sp.symbols("C C1 C2")


def close(value, target, tol):
    return abs(float(value) - target) <= tol


def zero(expr):
    return sp.simplify(sp.expand(expr)) == 0


def solves(y, rhs, var=t):
    """First-order check: y' = rhs(var, y)."""
    return zero(sp.diff(y, var) - rhs(var, y))


def euler(f, t0, y0, h, n):
    out = [y0]
    for i in range(n):
        out.append(out[-1] + h * f(t0 + i * h, out[-1]))
    return out


def heun(f, t0, y0, h, n):
    y = y0
    for i in range(n):
        s = t0 + i * h
        k1 = f(s, y)
        k2 = f(s + h, y + h * k1)
        y += h * (k1 + k2) / 2
    return y


def rk4(f, t0, y0, h, n):
    y = y0
    for i in range(n):
        s = t0 + i * h
        k1 = f(s, y)
        k2 = f(s + h / 2, y + h * k1 / 2)
        k3 = f(s + h / 2, y + h * k2 / 2)
        k4 = f(s + h, y + h * k3)
        y += h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
    return y


# ---------------------------------------------------------------- 13.1
# checkpoint-13-1-law-as-derivative
assert close(2000 / 0.05, 40000, 1e-9)

# checkpoint-13-1-cold-drink-sign, with the arithmetic behind each wrong choice
assert close(-0.1 * (5 - 25), 2, 1e-12) and close(-0.1 * 5, -0.5, 1e-12) and close(-0.1 * 30, -3, 1e-12)

# aside-13-1-snowplow
assert zero((1 + T) ** 3 - T * (2 + T) ** 2 - (1 - T - T**2))
T0 = (sqrt(5) - 1) / 2
assert close(T0, 0.618, 5e-4) and close(log((2 + T0) / T0) / log((1 + T0) / T0), 1.5, 1e-12)
assert round(60 * T0) == 37 and close(T0, 1 / ((1 + sqrt(5)) / 2), 1e-12)

# checkpoint-13-1-solution-is-a-function
assert all(zero(t * sp.diff(y, t) - 2 * y) for y in (t**2, 5 * t**2))
assert sp.solve(t * 2 - 2 * (2 * t - 1), t) == [1] and sp.diff(t**2, t).subs(t, 1) == 2

# checkpoint-13-1-initial-value-problem
yC = 1 + C * sp.exp(-t)
assert solves(yC, lambda s, y: 1 - y)
assert sp.solve(yC.subs(t, 0) - 4, C) == [3] and sp.solve(yC.subs(t, sp.log(2)), C) == [-2] and yC.subs({C: -2, t: 0}) == -1

# checkpoint-13-1-check-the-model
law = lambda s, y: -(y - 20) / 10
A_, B_, C_ = 20 + 70 * sp.exp(-t / 10), 90 * sp.exp(-t / 10), 20 - 70 * sp.exp(-t / 10)
assert solves(A_, law) and solves(C_, law) and zero(sp.diff(B_, t) + 9 * sp.exp(-t / 10)) and zero(law(t, B_) - (-9 * sp.exp(-t / 10) + 2))
assert A_.subs(t, 0) == 90 and B_.subs(t, 0) == 90 and C_.subs(t, 0) == -50

# ---------------------------------------------------------------- 13.2
# checkpoint-13-2-slope-field-picture
assert [p - s for p, s in ((0, 0), (0, 2), (1, 0), (2, 1), (2, 2), (3, 1))] == [0, -2, 1, 1, 0, 2]
assert solves(t - 1, lambda s, y: s - y) and not solves(t, lambda s, y: s - y)

# aside-13-2-fields-you-can-see
assert math.hypot(12, 5) == 13
circle = sp.sqrt(r**2 - x**2)
assert zero(sp.diff(circle, x) + x / circle)

# checkpoint-13-2-equilibrium-solution
assert sp.solve(C**2 - 5 * C + 4, C) == [1, 4] and all(not s.is_real for s in sp.solve(C**2 + 1, C))

# checkpoint-13-2-qualitative-behavior
f = lambda y: (y - 1) * (3 - y)
assert (f(0), f(2), f(5)) == (-3, 1, -8) and f(3) == f(1) == 0

# checkpoint-13-2-concavity-from-the-equation
assert zero(sp.diff(yC, t, 2) - (yC - 1))

# checkpoint-13-2-picture-is-not-a-proof
assert [R(1, 4) * (2 - s) ** 2 for s in (0, 1, 2)] == [1, R(1, 4), 0]
assert zero(sp.diff((t - c) ** 2 / 4, t) - (t - c) / 2)

# ---------------------------------------------------------------- 13.3
# checkpoint-13-3-follow-the-field
ex = x - 1 + 2 * sp.exp(-x)
assert solves(ex, lambda s, y: s - y, x) and ex.subs(x, 0) == 1
assert euler(lambda s, y: s - y, 0, 1, 0.5, 2) == [1, 0.5, 0.5] and close(2 / e, 0.7358, 5e-5) and close(2 / e - 0.5, 0.236, 5e-4)

# checkpoint-13-3-second-step
assert close(euler(lambda s, y: s + y, 0, 1, 0.1, 2)[2], 1.22, 1e-12)

# checkpoint-13-3-predict-next-row, and the two paragraphs on error sizes
err = lambda h, end: abs(euler(lambda s, y: 1 - y, 0, 0, h, round(end / h))[-1] - (1 - exp(-end)))
assert [round(err(h, 2), 4) for h in (0.5, 0.25, 0.1, 0.05)] == [0.0728, 0.0352, 0.0138, 0.0068]
assert close(err(0.01, 2), 0.00136, 5e-6) and close(2 / (0.05 / 68), 2700, 30)
assert close(abs(heun(lambda s, y: 1 - y, 0, 0, 0.5, 4) - (1 - exp(-2))), 0.0173, 5e-5)

# aside-13-3-euler-finds-e
bank = {n: (1 + 1 / n) ** n for n in (1, 2, 10, 100, 1000)}
assert all(close(bank[n], v, 5e-5) for n, v in ((1, 2), (2, 2.25), (10, 2.5937), (100, 2.7048), (1000, 2.7169)))
assert close(e - bank[10], 0.1245, 6e-5) and close(e - bank[100], 0.0135, 6e-5) and close(e - bank[1000], 0.00136, 6e-6)

# checkpoint-13-3-error-accumulates
assert all(close(u, v, 1e-12) for u, v in zip(euler(lambda s, y: -4 * y, 0, 1, 0.1, 3), (1, 0.6, 0.36, 0.216)))
assert euler(lambda s, y: -4 * y, 0, 1, 0.5, 3) == [1, -1, 1, -1] and 1 - 4 * 0.25 == 0

# checkpoint-13-3-improved-euler
two, one = euler(lambda s, y: y, 0, 1, 0.1, 2)[2], heun(lambda s, y: y, 0, 1, 0.2, 1)
assert close(two, 1.21, 1e-12) and close(one, 1.22, 1e-12) and close(exp(0.2), 1.2214, 5e-5)
assert close(exp(0.2) - two, 0.0114, 5e-5) and close(exp(0.2) - one, 0.0014, 5e-5) and close((exp(0.2) - two) / (exp(0.2) - one), 8, 0.2)

# checkpoint-13-3-approximate-function
assert euler(lambda s, y: 1 - y, 0, 0, 0.5, 2) == [0, 0.5, 0.75] and close(1 - exp(-0.75), 0.5276, 5e-5) and close(0.625 - 1 + exp(-0.75), 0.097, 5e-4)

# aside-13-3-hidden-figures
assert close(9.2 / 7840, 0.001173, 1e-6) and close(2 * pi / 0.001173, 5350, 10) and close(5350 / 60, 89, 0.5)

# ---------------------------------------------------------------- 13.4
# checkpoint-13-4-why-separation-works
X, Y = sp.symbols("X Y")
assert zero(X * Y + X - X * (Y + 1)) and zero(sp.exp(X + Y) - sp.exp(X) * sp.exp(Y))

# checkpoint-13-4-logarithm-solution
y1 = sp.log(sp.exp(x) + 1)
assert solves(y1, lambda s, y: sp.exp(s) / sp.exp(y), x) and y1.subs(x, 0) == sp.log(2)

# checkpoint-13-4-division-loses-solutions
assert solves(1 - 1 / (x**2 + C), lambda s, y: 2 * s * (y - 1) ** 2, x)
assert (1 + 1 / (1 - x**2)).subs(x, 0) == 2 and zero(1 - 1 / (x**2 - 1) - (1 + 1 / (1 - x**2)))

# checkpoint-13-4-accumulated-relative-rate
y2 = 500 * sp.exp(t / 10 - t**2 / 100)
assert solves(y2, lambda s, y: (R(1, 10) - s / 50) * y) and close(500 * exp(0.25), 642, 0.1) and y2.subs(t, 10) == 500

# aside-13-4-milk-now-or-later
assert close(exp(-0.5), 0.6065, 5e-5) and close(0.8 * 90 + 0.2 * 5, 73, 1e-12) and close(20 + 53 * exp(-0.5), 52.1, 0.06)
assert close(20 + 70 * exp(-0.5), 62.46, 5e-3) and close(0.8 * 62.46 + 1, 51.0, 0.05)
H0, Ts, u = sp.symbols("H0 Ts u")
first = Ts + ((1 - q) * H0 + q * M - Ts) * u
last = (1 - q) * (Ts + (H0 - Ts) * u) + q * M
assert zero(first - last - q * (Ts - M) * (1 - u))

# checkpoint-13-4-approach-to-equilibrium
kj = log(5 / 3) / 10
assert close(24 - 20 * 0.6**2, 16.8, 1e-12) and close(kj, 0.0511, 5e-5) and close(log(20) / kj, 58.6, 0.05)

# ex-sec-13-4-water-clock: cylinder, then bowl
cyl = (6 - t / 10) ** 2
assert zero(sp.diff(cyl, t) + R(1, 5) * (6 - t / 10)) and cyl.subs(t, 0) == 36 and cyl.subs(t, 30) == 9 and cyl.subs(t, 60) == 0
bowl = (sp.pi * c / K) ** 2 * x**4
assert zero(sp.pi * x**2 * c - K * sp.sqrt(bowl))

# checkpoint-13-4-half-empty-tank
assert close(60 * (1 - 1 / sqrt(2)), 17.6, 0.05) and close((1 - 54 / 60) ** 2, 0.01, 1e-12)

# checkpoint-13-4-implicit-and-domain
arc = -sp.sqrt(25 - x**2)
assert zero(sp.diff(arc, x) + x / arc) and arc.subs(x, 3) == -4

# ---------------------------------------------------------------- 13.5
logistic = lambda r_, K_, P0: K_ / (1 + (K_ - P0) / P0 * sp.exp(-r_ * t))

# example "From 100 to 500 on the way to 1000"
P1 = logistic(R(2, 5), 1000, sp.Integer(100))
assert solves(P1, lambda s, P: R(2, 5) * P * (1 - P / 1000)) and close(P1.subs(t, log(9) / 0.4), 500, 1e-6) and close(log(9) / 0.4, 5.49, 5e-3)
assert close(log(5) / 0.4, 4.02, 5e-3) and 1.4 < 5.49 - 4.02 < 1.6

# checkpoint-13-5-carrying-capacity
assert all(close(0.4 * P, u, 1e-9) and close(0.4 * P * (1 - P / 1000), v, 1e-9) for P, u, v in ((10, 4, 3.96), (100, 40, 36), (500, 200, 100), (900, 360, 36)))

# checkpoint-13-5-above-capacity
P2 = logistic(R(2, 5), 1000, sp.Integer(1500))
assert solves(P2, lambda s, P: R(2, 5) * P * (1 - P / 1000)) and P2.subs(t, 0) == 1500
assert close(log(11 / 3) / 0.4, 3.25, 5e-3) and close(P2.subs(t, log(11 / 3) / 0.4), 1100, 1e-6)

# aside-13-5-passenger-pigeon: per capita growth divided by r
pc = lambda P, A, K_: (1 - P / K_) * (P / A - 1)
Pv = sp.Symbol("Pv")
Av, Kv = sp.symbols("Av Kv", positive=True)
assert zero(sp.solve(sp.diff((1 - Pv / Kv) * (Pv / Av - 1), Pv), Pv)[0] - (Av + Kv) / 2)
assert close(pc(5500, 1000, 10000), 2.025, 1e-12) and close(pc(500, 1000, 10000), -0.475, 1e-12)

# checkpoint-13-5-below-the-threshold
thr = lambda P: 0.5 * P * (1 - P / 500) * (P / 80 - 1)
assert all(thr(P) < 0 for P in range(1, 80)) and thr(81) > 0 and thr(80) == thr(500) == 0

# checkpoint-13-5-phase-line
f = lambda y: y**2 * (3 - y)
assert f(-1) > 0 and f(0.5) > 0 and f(5) < 0

# checkpoint-13-5-stable-versus-unstable
fP = Pv * (1 - Pv / 4) * (Pv - 1)
assert zero(fP - (-Pv + R(5, 4) * Pv**2 - Pv**3 / 4)) and zero(sp.diff(fP, Pv) - (-1 + R(5, 2) * Pv - R(3, 4) * Pv**2))
assert [sp.diff(fP, Pv).subs(Pv, s) for s in (0, 1, 4)] == [-1, R(3, 4), -3]

# checkpoint-13-5-harvesting-tipping
G = lambda P: 0.8 * P * (1 - P / 5000)
assert close(G(2500), 1000, 1e-9) and close(G(1500), 840, 1e-9) and close(G(3500), 840, 1e-9) and close(G(1400), 806.4, 1e-9) and close(G(1400) - 840, -33.6, 1e-9)
assert sorted(sp.solve(Pv**2 - 5000 * Pv + 5250000, Pv)) == [1500, 3500]

# ---------------------------------------------------------------- 13.6
# checkpoint-13-6-what-linear-means
assert zero(t**2 * (1 - X) - (t**2 - t**2 * X))

# checkpoint-13-6-integrating-factor: right and wrong answers
assert solves(3 + C * sp.exp(-2 * t), lambda s, y: 6 - 2 * y) and not solves((6 * t + C) * sp.exp(-2 * t), lambda s, y: 6 - 2 * y)

# checkpoint-13-6-choose-the-factor
y3 = t**2 / 5 + C / t**3
assert zero(t * sp.diff(y3, t) + 3 * y3 - t**2) and sp.simplify(sp.exp(sp.integrate(3 / t, t)) - t**3) == 0

# checkpoint-13-6-outside-input
A10 = 20 - 10 * sp.exp(-t / 20)
assert solves(A10, lambda s, y: 1 - y / 20) and zero(A10 - (10 * sp.exp(-t / 20) + 20 * (1 - sp.exp(-t / 20))))
assert close(10 / e, 3.68, 5e-3) and close(20 * (1 - 1 / e), 12.64, 5e-3) and close(20 - 10 / e, 16.32, 5e-3)

# aside-13-6-nerve-cell
V = 10 * 3 * (1 - sp.exp(-t / 10))
assert solves(V, lambda s, y: -y / 10 + 3) and zero(V.subs(t, 10 * sp.log(3)) - 20) and close(10 * log(3), 11, 0.05) and close(1000 / (10 * log(3)), 91, 0.1)

# example "Continuous deposits with interest": balance, deposits, interest
Bd = 14755
assert close(1200 / 0.04 * (exp(0.4) - 1), Bd, 1) and 1200 * 10 == 12000 and Bd - 12000 == 2755

# checkpoint-13-6-money-running-out
Bw = 60000 - 10000 * sp.exp(t / 25)
assert solves(Bw, lambda s, y: y / 25 - 2400) and Bw.subs(t, 0) == 50000 and close(log(6) / 0.04, 44.8, 0.05) and zero(Bw.subs(t, 25 * sp.log(6)))

# ex-sec-13-6-skydiver
v = m * g / k * (1 - sp.exp(-k * t / m))
assert zero(m * sp.diff(v, t) - (m * g - k * v)) and v.subs(t, 0) == 0 and zero(sp.diff(v, t).subs(t, 0) - g)
assert close(80 * 9.8 / 14, 56, 1e-9) and close(56 * 3.6, 200, 2) and close(14 / 80, 0.175, 1e-12) and close(log(10) / 0.175, 13.2, 0.05)

# checkpoint-13-6-parachute-opens
v2 = 7 + 49 * sp.exp(-R(7, 5) * t)
assert solves(v2, lambda s, y: R(49, 5) - R(7, 5) * y) and v2.subs(t, 0) == 56 and close(9.8 - 1.4 * 56, -68.6, 1e-9) and close(68.6 / 9.8, 7, 1e-9)
assert close(80 * 9.8 / 112, 7, 1e-9) and close(log(49) / 1.4, 2.8, 0.03)

# checkpoint-13-6-interval-of-coefficients (t may be negative here)
s_ = sp.Symbol("s_", real=True)
for const, start in ((R(3, 2), 1), (-R(5, 2), -1)):
    ys = s_ / 2 + const / s_
    assert zero(sp.diff(ys, s_) + ys / s_ - 1) and ys.subs(s_, start) == 2
assert sp.limit(s_ / 2 + R(3, 2) / s_, s_, 0, "+") == sp.oo and sp.limit(s_ / 2 - R(5, 2) / s_, s_, 0, "-") == sp.oo

# ---------------------------------------------------------------- 13.7
# checkpoint-13-7-acceleration-as-law
assert 8 / 0.5 == 16 and close(2 * pi / 4, 1.57, 5e-3) and close(-16 * 0.1, -1.6, 1e-12) and close(pi / 2 * sqrt(2), 2.22, 5e-3)

# example "A mass that starts with a push"
y4 = 2 * sp.cos(3 * t) + 2 * sp.sin(3 * t)
assert zero(sp.diff(y4, t, 2) + 9 * y4) and y4.subs(t, 0) == 2 and sp.diff(y4, t).subs(t, 0) == 6

# checkpoint-13-7-pick-the-motion, with the start of each wrong choice
starts = [(yy.subs(t, 0), sp.diff(yy, t).subs(t, 0), zero(sp.diff(yy, t, 2) + 9 * yy)) for yy in (2 * sp.sin(3 * t), 6 * sp.sin(3 * t), R(2, 3) * sp.sin(9 * t), 6 * sp.cos(3 * t))]
assert starts == [(0, 6, True), (0, 18, True), (0, 6, False), (6, 0, True)]

# aside-13-7-tunnel-through-the-earth
assert close(pi * sqrt(6.371e6 / 9.81), 2530, 5) and close(pi * sqrt(6.371e6 / 9.81) / 60, 42, 0.3)

# uniqueness paragraph: the energy of a solution of w'' = -omega^2 w is constant
W = sp.Function("W")(t)
assert zero(sp.diff(sp.diff(W, t) ** 2 / 2 + w**2 * W**2 / 2, t).subs(sp.diff(W, t, 2), -(w**2) * W))
y0, v0 = sp.symbols("y0 v0")
gen = y0 * sp.cos(w * t) + v0 / w * sp.sin(w * t)
assert zero(sp.diff(gen, t, 2) + w**2 * gen) and gen.subs(t, 0) == y0 and zero(sp.diff(gen, t).subs(t, 0) - v0)

# checkpoint-13-7-two-initial-conditions
yA, yB = sp.cos(2 * t), sp.cos(2 * t) + sp.sin(2 * t)
assert zero(sp.diff(yB, t, 2) + 4 * yB) and sp.diff(yB, t).subs(t, 0) == 2 and yA.subs(t, sp.pi / 4) == 0 and yB.subs(t, sp.pi / 4) == 1
assert zero(sp.diff(yB, t) ** 2 / 2 + 2 * yB**2 - 4) and yB.subs(t, sp.pi / 8).equals(sp.sqrt(2))

# damping derivation: substitute y = exp(-beta t) z
beta, Z = sp.symbols("beta", positive=True), sp.Function("Z")(t)
yd = sp.exp(-beta * t) * Z
lhs = sp.expand(sp.simplify((m * sp.diff(yd, t, 2) + c * sp.diff(yd, t) + k * yd) * sp.exp(beta * t)))
assert zero(lhs - (m * sp.diff(Z, t, 2) + (c - 2 * m * beta) * sp.diff(Z, t) + (m * beta**2 - c * beta + k) * Z))
assert zero((m * beta**2 - c * beta + k).subs(beta, c / (2 * m)) / m - (k / m - c**2 / (4 * m**2)))

# checkpoint-13-7-damping-drains-energy
y5 = sp.exp(-t / 5) * sp.cos(2 * t)
assert zero(sp.diff(y5, t, 2) + R(2, 5) * sp.diff(y5, t) + R(101, 25) * y5)
assert close(4.04 - 0.4**2 / 4, 4, 1e-12) and close(log(2) / 0.2, 3.47, 5e-3) and close(log(2) / 0.2 / pi, 1.1, 0.01) and close(-0.4 * 1.5**2, -0.9, 1e-12)

# checkpoint-13-7-resonance
amp = lambda G_: 1 / (4 - G_**2)
assert close(amp(1), 1 / 3, 1e-12) and close(amp(1.9), 2.56, 5e-3) and close(amp(1.99), 25.1, 0.05) and close(amp(3), -0.2, 1e-12)
yr = t * sp.sin(2 * t) / 4
assert zero(sp.diff(yr, t, 2) + 4 * yr - sp.cos(2 * t)) and zero(sp.diff(yr, t, 2) - (sp.cos(2 * t) - t * sp.sin(2 * t)))
assert zero(sp.diff(sp.cos(3 * t) * R(-1, 5), t, 2) - R(4, 5) * sp.cos(3 * t) - sp.cos(3 * t))

# ---------------------------------------------------------------- 13.8
# checkpoint-13-8-coupled-equations
fx, fy = (lambda x_, y_: x_ * (0.5 - 0.01 * y_)), (lambda x_, y_: y_ * (0.3 - 0.02 * x_))
assert close(fx(15, 50), 0, 1e-12) and close(fy(15, 50), 0, 1e-12) and close(fx(20, 45), 1, 1e-12) and close(fy(20, 45), -4.5, 1e-12)

# checkpoint-13-8-phase-plane
fR, fW = (lambda R_, W_: R_ * (0.8 - 0.02 * W_)), (lambda R_, W_: W_ * (-0.6 + 0.01 * R_))
assert close(fR(100, 50), -20, 1e-9) and close(fW(100, 50), 20, 1e-9) and (100 - 2, 50 + 2) == (98, 52)

# ex-sec-13-8-conserved-quantity
Rs, Ws = sp.symbols("Rs Ws", positive=True)
H = Rs / 100 - R(3, 5) * sp.log(Rs) + Ws / 50 - R(4, 5) * sp.log(Ws)
assert zero(sp.diff(H, Rs) * Rs * (R(4, 5) - Ws / 50) + sp.diff(H, Ws) * Ws * (-R(3, 5) + Rs / 100))
Hn = lambda R_, W_: 0.01 * R_ - 0.6 * log(R_) + 0.02 * W_ - 0.8 * log(W_)
H0n = Hn(80, 20)
assert close(H0n, -3.826, 5e-4) and close(H0n - (0.8 - 0.8 * log(40)), -1.675, 5e-4)
assert close(brentq(lambda s: Hn(s, 40) - H0n, 5, 59), 24.5, 0.05) and close(brentq(lambda s: Hn(s, 40) - H0n, 61, 200), 119.6, 0.05)
# highest and lowest wolf numbers, used in the checkpoint and in the figure description
assert close(brentq(lambda s: Hn(60, s) - H0n, 41, 200), 73, 0.5) and close(brentq(lambda s: Hn(60, s) - H0n, 1, 39), 19, 0.5)

# aside-13-8-adriatic-fish-market: cycle averages, computed numerically with and without harvesting
for eps, avgR, avgW in ((0, 60, 40), (0.2, 80, 30)):
    rhs = lambda s, p, eps=eps: [p[0] * (0.8 - eps - 0.02 * p[1]), p[1] * (-0.6 - eps + 0.01 * p[0])]
    cross = lambda s, p, avgR=avgR: p[0] - avgR
    cross.direction = 1
    sol = solve_ivp(rhs, (0, 60), [80, 20], events=cross, rtol=1e-10, atol=1e-10, dense_output=True)
    s0, s1 = sol.t_events[0][:2]
    assert close(quad(lambda s: sol.sol(s)[0], s0, s1, limit=200)[0] / (s1 - s0), avgR, 1e-4)
    assert close(quad(lambda s: sol.sol(s)[1], s0, s1, limit=200)[0] / (s1 - s0), avgW, 1e-4)

# checkpoint-13-8-epidemic-peak
assert close(0.0005 * 990 * 10, 4.95, 1e-12) and close(4.95 - 2, 2.95, 1e-12) and close(0.2 / 0.0005, 400, 1e-9)

# aside-13-8-romeo-and-juliet, including the closing question
Rj, Jj = sp.cos(t), sp.sin(t)
assert zero(sp.diff(Rj, t) + Jj) and zero(sp.diff(Jj, t) - Rj)
assert zero(2 * X * (-Y - X / 5) + 2 * Y * X + R(2, 5) * X**2)

# checkpoint-13-8-bridge-to-multivariable
assert zero(2 * R(101, 25) * X * Y + 2 * Y * (-R(101, 25) * X - R(2, 5) * Y) + R(4, 5) * Y**2) and close(-0.4 * -2, 0.8, 1e-12) and close(2 * 4.04, 8.08, 1e-12)

# ---------------------------------------------------------------- 13.9
# checkpoint-13-9-lost-by-division
y6 = (1 + C * sp.exp(2 * t)) / (1 - C * sp.exp(2 * t))
assert solves(y6, lambda s, y: y**2 - 1) and zero((y6 - 1) / (y6 + 1) - C * sp.exp(2 * t))
assert y6.subs(C, 0) == 1 and y6.subs({C: -1, t: 0}) == 0 and sp.limit(y6.subs(C, -1), t, sp.oo) == -1
assert sp.solve(sp.Eq(1 + X, X - 1), X) == [] and 2 * 1 > 0 > 2 * -1

# checkpoint-13-9-false-numerical-behavior
assert euler(lambda s, y: -5 * (y - 2), 0, 1, 0.5, 3) == [1, 3.5, -0.25, 5.375]
h = sp.Symbol("h", positive=True)
assert zero(X - 5 * h * (X - 2) - 2 - (1 - 5 * h) * (X - 2)) and 1 - 5 * R(2, 5) == -1 and 1 - 5 * R(1, 5) == 0

# checkpoint-13-9-family-until-initial-data
assert sp.sin(sp.pi) == 0 and sp.diff(3 * sp.sin(t), t).subs(t, 0) == 3

# aside-13-9-six-digits-or-three
assert close(0.506127 - 0.506, 0.000127, 1e-12) and close(math.log2(1 / 0.000127), 12.9, 0.05) and close(4 * math.log2(1 / 0.000127), 52, 0.3) and close(2**10, 1000, 25)

# ---------------------------------------------------------------- 13.10
# example with the integrating factor: added check line
y7 = 4 * sp.exp(-t) - sp.exp(-2 * t)
assert solves(y7, lambda s, y: 4 * sp.exp(-s) - 2 * y) and y7.subs(t, 0) == 3

# checkpoint-13-10-model-the-rate
assert solves(1 + C * sp.exp(-(t**2) / 2), lambda s, y: s - s * y) and solves(t**4 / 2 + C * t**2, lambda s, y: 2 * y / s + s**3)

# checkpoint-13-10-three-routes
P3 = logistic(R(1, 2), 800, sp.Integer(200))
assert solves(P3, lambda s, P: P / 2 * (1 - P / 800)) and P3.subs(t, 2 * sp.log(3)) == 400 and close(2 * log(3), 2.20, 5e-3)
eu = euler(lambda s, P: 0.5 * P * (1 - P / 800), 0, 200, 1, 2)
assert eu[1] == 275 and close(eu[2], 365.2, 0.05) and close(P3.subs(t, 2), 380.3, 0.05) and close((380.3 - 365.2) / 380.3, 0.04, 2e-3)

# checkpoint-13-10-enough-initial-data
assert close(sqrt(2 / 4.9), 0.64, 5e-3) and close(brentq(lambda s: 2 + 9.8 * s - 4.9 * s * s, 1, 5), 2.19, 5e-3)

# checkpoint-13-10-derivative-as-given
y8 = 5 - 3 * sp.exp(-2 * t)
assert solves(y8, lambda s, y: 2 * (5 - y)) and y8.subs(t, 0) == 2

# ---------------------------------------------------------------- Runge-Kutta methods
# checkpoint-runge-kutta-one-step
F1 = lambda s, y: y
assert euler(F1, 0, 1, 1, 1)[1] == 2 and heun(F1, 0, 1, 1, 1) == 2.5 and close(rk4(F1, 0, 1, 1, 1), 2.70833, 5e-6)
assert close(e - rk4(F1, 0, 1, 1, 1), 0.00995, 5e-6) and close(1 + (1 + 3 + 3.5 + 2.75) / 6, 1 + 1 + 1 / 2 + 1 / 6 + 1 / 24, 1e-12)

# error table (six significant digits), with corrected exponents
for n, row in ((4, (0.276876, 0.0234261, 7.18893e-5)), (8, (0.152497, 0.00644059, 4.98404e-6)), (16, (0.0803533, 0.00168831, 3.28118e-7))):
    got = (e - euler(F1, 0, 1, 1 / n, n)[-1], e - heun(F1, 0, 1, 1 / n, n), e - rk4(F1, 0, 1, 1 / n, n))
    assert all(abs(u - v_) < 5e-6 * abs(v_) for u, v_ in zip(got, row))

# exr-runge-kutta
F2, exact = (lambda s, y: s + y), 2 * e - 2
assert solves(2 * sp.exp(t) - t - 1, lambda s, y: s + y) and close(exact, 3.436564, 5e-7)
runs = {n: (euler(F2, 0, 1, 1 / n, n)[-1], heun(F2, 0, 1, 2 / n, n // 2), rk4(F2, 0, 1, 4 / n, n // 4)) for n in (16, 32)}
assert all(close(u, v, 6e-7) for u, v in zip(runs[16], (3.275857, 3.423682, 3.436420)))
E16, E32 = ([exact - u for u in runs[n]] for n in (16, 32))
assert close(E16[0], 0.1607, 5e-5) and close(E16[1], 0.01288, 5e-6) and close(E16[2], 1.438e-4, 5e-8)
assert close(E32[0], 0.08258, 5e-6) and close(E32[1], 0.003377, 5e-7) and close(E32[2], 9.968e-6, 5e-10)
assert all(close(u / v_, w_, tol) for u, v_, w_, tol in zip(E16, E32, (1.95, 3.81, 14.4), (5e-3, 6e-3, 0.05)))
Zs = sp.Symbol("Zs")
s1 = Zs
s2 = sp.expand(Zs * (1 + s1 / 2))
s3 = sp.expand(Zs * (1 + s2 / 2))
s4 = sp.expand(Zs * (1 + s3))
assert zero(s2 - Zs - Zs**2 / 2) and zero(s3 - Zs - Zs**2 / 2 - Zs**3 / 4) and zero(s4 - Zs - Zs**2 - Zs**3 / 2 - Zs**4 / 4)
assert zero((s1 + 2 * s2 + 2 * s3 + s4) / 6 - (Zs + Zs**2 / 2 + Zs**3 / 6 + Zs**4 / 24))

print("ch13: all checks passed")
