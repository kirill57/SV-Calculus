"""Checks for every new or rewritten number, formula, and answer in Chapter 17."""
import cmath
import math

import numpy as np
import sympy as sp
from scipy.integrate import quad

x, y, t, s, a, b, c, n, m, r, th = sp.symbols("x y t s a b c n m r theta", real=True)
D, I, pi = sp.diff, sp.I, sp.pi


def near(value, target, tol):
    assert abs(float(value) - target) <= tol, (float(value), target, tol)


def zero(expr):
    assert sp.simplify(expr) == 0, expr


def same(z, w, tol=1e-12):
    assert abs(complex(z) - complex(w)) <= tol, (z, w)


# --------------------------------------------------------------- Section 17.1
# checkpoint: z^2 = -1
assert set(sp.solve(sp.Symbol("z")**2 + 1)) == {I, -I}
# checkpoint: divide, then check the lengths
same((4 + 7j) / (2 + 1j), 3 + 2j); near(abs(4 + 7j) / abs(2 + 1j), math.sqrt(13), 1e-12)
# example: reciprocal of 3+4i
same(1 / (3 + 4j), 3 / 25 - 4j / 25); near(abs(1 / (3 + 4j)), 0.2, 1e-12)
# checkpoint: polar form of -1-i
same(cmath.rect(math.sqrt(2), 5 * math.pi / 4), -1 - 1j)
same(cmath.rect(math.sqrt(2), -3 * math.pi / 4), -1 - 1j)
same(-math.sqrt(2) * cmath.exp(1j * math.pi / 4), -1 - 1j)
# checkpoint: multiply a whole triangle
assert [(1 + 1j) * z for z in (0, 2, 2 + 1j)] == [0, 2 + 2j, 1 + 3j]
near(0.5 * abs(2 * 3 - 2 * 1), 2, 1e-12); assert -0.5j * 2 == -1j
# checkpoint: six terms of e^{i/2}
P = sum((0.5j)**k / math.factorial(k) for k in range(6))
near(P.real, 0.877604, 5e-7); near(P.imag, 0.479427, 5e-7)
near(math.cos(0.5), 0.877583, 5e-7); near(math.sin(0.5), 0.479426, 5e-7)
# checkpoint: size of e^z
near(abs(cmath.exp(1j)), 1, 1e-12); near(abs(cmath.exp(-1 + 2j)), math.exp(-1), 1e-12)
# example: triple angle
zero(sp.expand_trig(sp.cos(3 * th)) - (4 * sp.cos(th)**3 - 3 * sp.cos(th)))
zero(sp.expand_trig(sp.sin(3 * th)) - (3 * sp.sin(th) - 4 * sp.sin(th)**3))
# checkpoint: cube roots of 8i
for z in (math.sqrt(3) + 1j, -math.sqrt(3) + 1j, -2j):
    same(z**3, 8j)
# aside: product of distances in a regular polygon
for k in (3, 4, 6, 7, 12):
    near(math.prod(2 * math.sin(j * math.pi / k) for j in range(1, k)), k, 1e-9)
near(1 * math.sqrt(3) * 2 * math.sqrt(3) * 1, 6, 1e-12)
# text: A cos + B sin = Re((A-Bi)e^{i w t})
A, B, w = sp.symbols("A B omega", real=True)
zero(sp.re(sp.expand((A - B * I) * (sp.cos(w * t) + I * sp.sin(w * t)))) - A * sp.cos(w * t) - B * sp.sin(w * t))
# checkpoint: rotating point 3e^{2it} at pi/4
z = 3 * sp.exp(2 * I * t)
assert [sp.simplify(D(z, t, k).subs(t, pi / 4)) for k in range(3)] == [3 * I, -6, -12 * I]

# --------------------------------------------------------------- Section 17.2
# checkpoint: two photographs of a spring
f = 3 * sp.cos(3 * t) + b * sp.sin(3 * t)
zero(D(f, t, 2) + 9 * f)
assert f.subs(t, 0) == 3 and D(f, t).subs(t, 0) == 3 * b and f.subs(t, pi / 6) == b and f.subs(t, pi / 3) == -3
# example: y'' + 9y = 0 and its amplitude-phase form
f = 4 * sp.cos(3 * t) - 2 * sp.sin(3 * t)
zero(D(f, t, 2) + 9 * f); assert f.subs(t, 0) == 4 and D(f, t).subs(t, 0) == -6
near(math.atan2(-2, 4), -0.464, 5e-4)
for q in (0.3, 1.7):
    near(f.subs(t, q), 2 * math.sqrt(5) * math.cos(3 * q - math.atan2(-2, 4)), 1e-9)
# checkpoint: two waves in one rotating number
wave = lambda q: 5 * math.cos(3 * q) - 12 * math.sin(3 * q)
near(math.atan(12 / 5), 1.176, 5e-4); same(13 * cmath.exp(1j * math.atan(12 / 5)), 5 + 12j)
tt = (2 * math.pi - math.atan(12 / 5)) / 3; near(tt, 1.702, 5e-4); near(wave(tt), 13, 1e-12)
assert max(wave(q) for q in np.linspace(0, tt - 0.01, 2000)) < 13 - 1e-3
for q in (0.2, 1.1):
    near(wave(q), ((5 + 12j) * cmath.exp(3j * q)).real, 1e-12)
# text: critical damping, c^2 = 4mk
f = sp.exp(-c * t / (2 * m)) * (a + b * t)
zero(m * D(f, t, 2) + c * D(f, t) + c**2 / (4 * m) * f)
# checkpoint: four times the mass
near(math.sqrt(4), 2, 0)
# checkpoint: top speed of a cart
near(0.5 * 200 * 0.1**2, 1, 1e-12); near(0.5 * 0.5 * 2**2, 1, 1e-12); near(math.sqrt(200 / 0.5), 20, 1e-12)
near(0.1 / math.sqrt(2), 0.071, 5e-4); near(100 * 0.05**2, 0.25, 1e-12)
# aside: colliding blocks, by direct simulation and by N*theta < pi


def collisions(M):
    V, v, count = -1.0, 0.0, 0
    while True:
        if V < v:                       # large block (on the right) catches the small one
            V, v = ((M - 1) * V + 2 * v) / (M + 1), ((1 - M) * v + 2 * M * V) / (M + 1)
        elif v < 0:                     # small block reaches the wall
            v = -v
        else:
            return count
        count += 1


for M, N in ((1, 3), (100, 31), (10000, 314)):
    assert collisions(M) == N
    ang = math.atan(1 / math.sqrt(M))
    assert N * ang < math.pi - 1e-9 and (N + 1) * ang > math.pi - 1e-9
near(math.atan(0.1), 0.09967, 5e-6); near(math.pi / math.atan(0.1), 31.5, 0.05)
near(math.pi / math.atan(0.01), 314.17, 0.005)
# checkpoint: damped oscillator y'' + 2y' + 5y = 0
f = sp.exp(-t) * sp.cos(2 * t)
zero(D(f, t, 2) + 2 * D(f, t) + 5 * f); assert f.subs(t, 0) == 1 and D(f, t).subs(t, 0) == -1
near(math.exp(-math.pi), 0.043, 5e-4)
E = D(f, t)**2 / 2 + sp.Rational(5, 2) * f**2
zero(D(E, t) + 2 * D(f, t)**2); assert sp.simplify(D(E, t).subs(t, 0)) == -2
# checkpoint: which one keeps crossing equilibrium
L = sp.Symbol("L")
assert set(sp.solve(L**2 + 2 * L + 4)) == {-1 + sp.sqrt(3) * I, -1 - sp.sqrt(3) * I}
assert set(sp.solve(L**2 + 5 * L + 4)) == {-1, -4} and set(sp.solve(L**2 + 4 * L)) == {0, -4}
assert set(sp.solve(L**2 - 4)) == {2, -2}
# checkpoint: shaking a machine
C = lambda g: 2 / (25 - g * g + 0.5j * g)
near(abs(C(1)), 0.083, 5e-4); near(abs(C(5)), 0.8, 1e-12); same(C(5), -0.8j)
near(abs(C(5)) / abs(C(1)), 9.6, 0.05)

# --------------------------------------------------------------- Section 17.3
full = lambda g: sp.integrate(g, (t, -pi, pi))
# checkpoint: read the recipe
P = 2 - 3 * sp.cos(t) + sp.sin(4 * t) / 2
assert full(P) / pi == 4 and full(P * sp.cos(t)) / pi == -3 and full(P * sp.sin(4 * t)) / pi == sp.Rational(1, 2)
assert P.subs(t, 0) == -1 and P.subs(t, 2 * pi) == -1
near(2 * math.pi - (2 * math.pi)**3 / 6, -35.06, 0.005); near((2 * math.pi)**3, 248.05, 0.005)
# checkpoint: pull out one coefficient
f = 5 * sp.sin(t) - 2 * sp.sin(3 * t) + sp.cos(t)
assert [full(f * g) for g in (sp.sin(3 * t), sp.cos(t), sp.sin(2 * t))] == [-2 * pi, pi, 0]
# checkpoint: symmetry of t^2
assert full(t**2 * sp.sin(2 * t)) == 0 and full(t**2 * sp.cos(2 * t)) / pi == 1
# example: the overshoot is a Riemann sum
S = lambda N, q: 4 / math.pi * sum(math.sin((2 * k + 1) * q) / (2 * k + 1) for k in range(N + 1))
near(S(6, math.pi / 14), 1.1807, 5e-5); near(S(20, math.pi / 42), 1.1792, 5e-5)
for nn in (1, 4, 7):
    for q in (0.1, 0.9, 2.5):
        near(4 / math.pi * sum(math.cos((2 * k + 1) * q) for k in range(nn)),
             2 / math.pi * math.sin(2 * nn * q) / math.sin(q), 1e-12)
Si = quad(lambda q: np.sinc(q / math.pi), 0, math.pi)[0]
near(Si, 1.85194, 5e-6); near(2 / math.pi * Si, 1.1790, 5e-5); near(0.179 / 2, 0.09, 0.001)
k7 = [(2 * k + 1) * math.pi / 14 for k in range(7)]
near(2 / math.pi * sum(math.sin(q) / q for q in k7) * math.pi / 7, S(6, math.pi / 14), 1e-12)
# aside: square wave and Leibniz
sgn = lambda q: sum(math.sin((2 * k + 1) * q) / (2 * k + 1) * math.exp(-1e-4 * (2 * k + 1)) for k in range(200000))
near(sgn(math.pi / 2), math.pi / 4, 1e-3); near(math.pi / (2 * math.sqrt(2)), 1.1107, 5e-5)
near(sum(e * d for e, d in zip([1, 1, -1, -1] * 5000, [1 / (2 * k + 1) for k in range(20000)])), 1.1107, 1e-3)
near(sum((1 / (6 * k + 1) - 1 / (6 * k + 5)) for k in range(20000)), math.pi / (2 * math.sqrt(3)), 1e-4)
near(math.pi / (2 * math.sqrt(3)), 0.9069, 5e-5)
near(math.sqrt(2) * sum(math.sin((2 * k + 1) * math.pi / 4) / (2 * k + 1) for k in range(40000)), 1.1107, 1e-3)
# example: triangular wave
assert sp.integrate(t, (t, 0, pi)) * 2 / pi == pi
for k in range(1, 6):
    zero(2 / pi * sp.integrate(t * sp.cos(k * t), (t, 0, pi)) + sp.Rational(2 * (1 - (-1)**k), k * k) / pi)
near(1 + 1 / 9 + 1 / 25 + 1 / 49, 1.172, 5e-4); near(math.pi**2 / 8, 1.234, 5e-4)
near(sum(1 / (2 * k + 1)**2 for k in range(200000)), math.pi**2 / 8, 1e-5)
# checkpoint: sawtooth
for k in range(1, 6):
    zero(2 / pi * sp.integrate(t * sp.sin(k * t), (t, 0, pi)) - sp.Rational(2 * (-1)**(k + 1), k))
# aside: flute and violin
near(1 / 1.01, 0.99, 5e-4); near(6 / math.pi**2, 0.61, 0.003)
near(sum(1 / k**2 for k in range(1, 6)) / (math.pi**2 / 6), 0.89, 0.005)
near(sum(math.sin(k) / k for k in range(1, 200000)), (math.pi - 1) / 2, 1e-4)   # sawtooth falls from pi/2
# checkpoint: a small change far away, and conjugate coefficients
near(-0.1 / math.pi, -0.032, 5e-4)
zero(sp.expand(((3 - 4*I) / 2 * sp.exp(2*I*t) + (3 + 4*I) / 2 * sp.exp(-2*I*t)).rewrite(sp.cos)) - 3 * sp.cos(2*t) - 4 * sp.sin(2*t))

# --------------------------------------------------------------- Section 17.4
# checkpoint: there and part of the way back
assert (25 - 4, 81 - 25, 16 - 81) == (21, 56, -65) and 21 + 56 - 65 == 4**2 - 2**2 == 12
# checkpoint: arctan(1/x)
zero(D(sp.atan(1 / x), x) + 1 / (1 + x**2))
assert sp.integrate(-1 / (1 + x**2), (x, -1, 1)) == -pi / 2 and sp.atan(1) - sp.atan(-1) == pi / 2
# checkpoint: midpoint sum on 1,2,4,7
assert 3 * 1 + 6 * 2 + 11 * 3 == 48 == 7**2 - 1
zero(2 * (a + b) / 2 * (b - a) - (b**2 - a**2))
# checkpoint: exact integrands
near(quad(lambda q: q * math.exp(q * q), 0, 1)[0], (math.e - 1) / 2, 1e-12); near((math.e - 1) / 2, 0.859, 5e-4)


def line(P, Q, X, Y, t0=0, t1=1):
    return sp.integrate(sp.expand(P.subs({x: X, y: Y}) * D(X, t) + Q.subs({x: X, y: Y}) * D(Y, t)), (t, t0, t1))


road = lambda P, Q: (line(sp.S(P), sp.S(Q), t, t), line(sp.S(P), sp.S(Q), t, t**2))
R = sp.Rational
# example: two roads; checkpoint: which integrand forgets the road
assert road(y, 0) == (R(1, 2), R(1, 3)) and road(y, x) == (1, 1)
assert road(2 * x * y, x**2) == (1, 1) and road(y, -x) == (0, -R(1, 3))
assert road(0, x) == (R(1, 2), R(2, 3)) and road(y**2, x**2) == (R(2, 3), R(7, 10))
assert 9 * 5 - 1 * 2 == 43 and line(2 * x * y, x**2, 1 + 2 * t, 2 + 3 * t) == 43
# checkpoint: a path that turns around
X = 4 * t - t**2
assert sp.integrate(2 * X * D(X, t), (t, 0, 3)) == 9 and X.subs(t, 2) == 4 and X.subs(t, 3) == 3
near(quad(lambda q: abs(4 - 2 * q), 0, 3, points=[2])[0], 5, 1e-9)
# aside: area by walking around
assert sp.simplify(sp.integrate(r * sp.cos(t) * D(r * sp.sin(t), t) - r * sp.sin(t) * D(r * sp.cos(t), t), (t, 0, 2 * pi)) / 2) == pi * r**2
V = [(0, 0), (6, 0), (7, 4), (2, 5)]
assert sum(V[i][0] * V[(i + 1) % 4][1] - V[(i + 1) % 4][0] * V[i][1] for i in range(4)) / 2 == 25.5
x1, y1, x2, y2 = sp.symbols("x1 y1 x2 y2")
zero(line(-y / 2, x / 2, x1 + t * (x2 - x1), y1 + t * (y2 - y1)) - (x1 * y2 - x2 * y1) / 2)

# --------------------------------------------------------------- Section 17.5
# checkpoint: the jam or the open road
assert 150 * 8 == 1200 and 30 * 60 == 1800
near(100 / 1200 * 60, 5, 1e-12); near(100 / 1800 * 3600, 200, 1e-9)
# checkpoint: cars on a two-mile stretch
assert sp.integrate(60 + 30 * x, (x, 0, 2)) == 180
N = 180 + sp.integrate(1200 - (900 + 300 * s), (s, 0, t))
zero(N - (180 + 300 * t - 150 * t**2)); assert N.subs(t, 1) == 330
# checkpoint: leaving through both ends; hidden on-ramp
assert -100 - 250 == -350 and 100 - 1500 + 1900 == 500 and 500 / 2 == 250
# aside: traffic wave
q = lambda rho: 60 * rho * (1 - rho / 200)
assert (q(100), q(80), q(160)) == (3000, 2880, 1920) or max(abs(q(80) - 2880), abs(q(160) - 1920)) < 1e-9
near((q(80) - q(160)) / (80 - 160), -12, 1e-9); near(60 * (1 - 160 / 200), 12, 1e-9)
# example: traveling pulse
v = sp.Symbol("v")
rho = 100 / (1 + (x - v * t)**2)
zero(D(rho, t) + D(v * rho, x)); near(100 / (1 + 2500 * (1 / 50)**2), 50, 1e-9)
# checkpoint: test a law at a point and on an interval
rho, qq = 1 + t * x, t - x**2 / 2
zero(D(rho, t) + D(qq, x))
zero(D(sp.integrate(rho, (x, 0, 2)), t) - (qq.subs(x, 0) - qq.subs(x, 2)))
assert 40 * 50 == 2000
# aside: heat
k = sp.Symbol("kappa", positive=True)
u = sp.exp(-k * n**2 * t) * sp.sin(n * x)
zero(D(u, t) - k * D(u, x, 2)); near(0.9**100, 0.00003, 5e-6)

# --------------------------------------------------------------- Section 17.6
# checkpoint: feed three functions to a functional
J = lambda g: sp.integrate(D(g, x)**2, (x, 0, 1))
assert (J(x), J(x**2), J(x**3)) == (1, R(4, 3), R(9, 5))
p = sp.Symbol("p", positive=True)
zero(D(p**2 / (2 * p - 1), p) - 2 * p * (p - 1) / (2 * p - 1)**2)
# text: line and cycloid
g = 9.8
line_time = quad(lambda q: math.sqrt(1 + 4 / math.pi**2) / math.sqrt(2 * g * 2 * q / math.pi), 0, math.pi)[0]
near(line_time, math.pi / math.sqrt(g) * math.sqrt(1 + 4 / math.pi**2), 1e-7)
near(line_time, 1.19, 0.005); near(math.pi / math.sqrt(g), 1.00, 0.005)
near(math.hypot(math.pi, 2), 3.72, 0.005); near(quad(lambda q: 2 * math.sin(q / 2), 0, math.pi)[0], 4, 1e-9)
# checkpoint: straight down, then straight across
near(2 + math.pi / 2, 3.57, 0.005); near(math.sqrt(math.pi**2 + 4), 3.72, 0.005); near(2 + math.pi, 5.14, 0.005)
# aside: Snell form of the cycloid
sl = sp.sin(th) / (1 - sp.cos(th))
zero(r * (1 - sp.cos(th)) * (1 + sl**2) - 2 * r)
# text: tangent line inequality and monotone slope function
zero(D(s / sp.sqrt(1 + s**2), s) - (1 + s**2)**R(-3, 2))
for mm in (-2.0, 0.3, 1.5):
    for ss in np.linspace(-5, 5, 41):
        assert math.sqrt(1 + ss * ss) >= math.sqrt(1 + mm * mm) + mm * (ss - mm) / math.sqrt(1 + mm * mm) - 1e-12
# checkpoint: two wiggles
ep = sp.Symbol("epsilon")
zero(J(x + ep * x * (1 - x)) - 1 - ep**2 / 3); zero(J(x + ep * x) - (1 + ep)**2)
# checkpoint: Euler-Lagrange for (y')^2 - y^2
Y = sp.Function("Y")(x)
zero(-2 * Y - D(2 * D(Y, x), x) + 2 * (D(Y, x, 2) + Y))
# aside: soap film
cc = sp.Symbol("c", positive=True)
Yc = cc * sp.cosh(x / cc)
near((D(Yc * D(Yc, x) / sp.cosh(x / cc), x) - sp.cosh(x / cc)).subs({x: 0.7, cc: 1.3}), 0, 1e-12)
us = np.linspace(0.5, 2, 150001); low = float((np.cosh(us) / us).min())
near(low, 1.509, 5e-4); near(2 / low, 1.33, 0.005)
near(1.24 * math.cosh(1.1 / 1.24), 1.761, 0.0005)          # radius drawn in the figure
# example: resting spring
T = sp.Symbol("T", positive=True)
Xs = ep * sp.sin(pi * t / T)
zero(sp.integrate(D(Xs, t)**2 / 2 - Xs**2 / 2, (t, 0, T)) - T * ep**2 / 4 * (pi**2 / T**2 - 1))
near((math.pi**2 - 1) / 4, 2.22, 0.005); near(math.pi**2 / 16 - 1, -0.38, 0.005)
# checkpoint: how high should the ball go
al = sp.Symbol("alpha")
Xb = al * (10 * t - 5 * t**2)
Sa = sp.integrate(D(Xb, t)**2 / 2 - 10 * Xb, (t, 0, 2))
zero(Sa - R(100, 3) * (al**2 - 2 * al)); assert sp.solve(D(Sa, al)) == [1] and Sa.subs(al, 1) == -R(100, 3)
assert D(Xb, t, 2) == -10 * al and Xb.subs({al: 1, t: 1}) == 5

# --------------------------------------------------------------- Section 17.7
# checkpoint: what the residuals say
near(math.log(64 / 12) / 30, 0.0558, 5e-5); near(22 + math.sqrt(64 * 12), 49.7, 0.05)
model = lambda Ts, q: Ts + (86 - Ts) * ((34 - Ts) / (86 - Ts))**(q / 30)
for q, res in zip((5, 10, 15, 20, 25), (-1.1, -1.4, -1.3, -0.9, -0.5)):
    near(model(25, q) - model(22, q), res, 0.05)
near(25 + math.sqrt(61 * 9), 48.4, 0.05)
# checkpoint: six guaranteed decimals
F = lambda q: math.exp(-q * q)


def simpson(N):
    return sum((1 if j in (0, N) else 4 if j % 2 else 2) * F(j / N) for j in range(N + 1)) / (3 * N)


exact = math.sqrt(math.pi) / 2 * math.erf(1)
near((1e6 / 15)**0.25, 16.07, 0.005); assert 1 / (15 * 16**4) > 1e-6 > 1 / (15 * 18**4)
near(1 / (15 * 18**4), 6.4e-7, 1e-8); near(simpson(16), 0.7468243, 5e-8); near(simpson(18), 0.7468242, 5e-8)
assert 0.7468235 < simpson(18) - 1 / (15 * 18**4) + 1e-7 and simpson(18) + 1 / (15 * 18**4) < 0.7468249
assert 0.7468235 < exact < 0.7468249
f4 = sp.lambdify(x, D(sp.exp(-x**2), x, 4)); near(max(abs(f4(q)) for q in np.linspace(0, 1, 1001)), 12, 1e-9)
# text: logarithm bound for negative x, calculator value of sin 1
for q in (-0.3, -0.9):
    for NN in (3, 10):
        err = abs(math.log(1 + q) - sum((-1)**(j + 1) * q**j / j for j in range(1, NN + 1)))
        assert err <= abs(q)**(NN + 1) / ((NN + 1) * (1 - abs(q)))
near(math.sin(1), 0.8414709848, 5e-11)
# checkpoint: is the next term the error
NN = next(j for j in range(1, 2000) if 0.99**(j + 1) / (j + 1) < 1e-4)
nxt = 0.99**(NN + 1) / (NN + 1); tail = math.log(100) - sum(0.99**j / j for j in range(1, NN + 1))
assert NN == 337; near(nxt, 0.000099, 5e-7); near(tail, 0.0080, 5e-5); near(tail / nxt, 80, 1); assert tail < 100 * nxt
# checkpoint: robot at t = 2, and rounding errors
near(1.9 - 1.8, 0.1, 1e-12); near(3.0 - 1.5, 1.5, 1e-12); near(math.hypot(0.1, 1.5), 1.50, 0.005)
near((1.8 - 4.0 + 1.9) / 0.25, -1.2, 1e-9); near((1.5 - 4.6 + 3.0) / 0.25, -0.4, 1e-9)
near((0.05 + 0.1 + 0.05) / 0.25, 0.8, 1e-12); assert 0.1 * (-0.4) - 1.5 * (-1.2) > 0      # turning left
# checkpoint: rod
assert np.diff([20, 26, 25, 31, 28]).tolist() == [6, -1, 6, -3] and np.diff([20, 26, 27, 31, 28]).tolist() == [6, 1, 4, -3]
# closing note: heat solution, term by term
for j in (1, 3, 5):
    term = sp.exp(-j**2 * t) * sp.cos(j * x) / j**2
    zero(D(term, t) - D(term, x, 2))
# checkpoint: a function known by its derivative
zero(D(sp.exp(-x**2), x) + 2 * x * sp.exp(-x**2))
near(0.1 - 0.001 / 3, 0.0996667, 5e-8); near(math.sqrt(math.pi) / 2 * math.erf(0.1), 0.0996667, 1e-6)
assert 1 + math.exp(-1) < 1.37; near(math.sqrt(math.pi) / 2, 0.886, 5e-4)
# aside: drum
near(143 / (2 * 110), 0.65, 1e-12)

# ------------------------------------------- Additional topics: existence and uniqueness
# checkpoint: Picard iterates
un = sp.S(1); un_list = []
for j in range(3):
    un = 1 + sp.integrate(2 * s * un.subs(t, s) if un.has(t) else 2 * s * un, (s, 0, t)); un_list.append(sp.expand(un))
assert un_list == [1 + t**2, 1 + t**2 + t**4 / 2, 1 + t**2 + t**4 / 2 + t**6 / 6]
assert 2.0**(1 - 11) <= 0.001 < 2.0**(1 - 10)
near(math.exp(0.5) * 0.5**5 / 120, 0.00043, 5e-6); assert math.exp(0.5) - sum(0.5**j / math.factorial(j) for j in range(4)) > 0.001
# exercise: guaranteed interval for y' = t + y^2
assert 1 + 2**2 == 5 and 2 * 2 == 4 and R(1, 5) * 5 == 1 and R(1, 5) * 4 < 1
# aside: self-starting ball
f = t**4 / 144
zero(D(f, t, 2) - t**2 / 12); zero((t**2 / 12)**2 - f)
# checkpoint: which law fails the condition
f = t**3 / 27
zero(D(f, t)**3 - f**2)
# checkpoint: guaranteed in small steps
bb = sp.Symbol("b", positive=True)
assert sp.solve(D(bb / (1 + bb)**2, bb)) == [1] and (bb / (1 + bb)**2).subs(bb, 1) == R(1, 4)
zero(D(1 / (1 - t), t) - 1 / (1 - t)**2)

print("ch17: all checks passed")
