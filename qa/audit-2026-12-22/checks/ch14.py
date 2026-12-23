"""Checks for every new or rewritten number, formula, and answer in Chapter 14."""
import math
import cmath
import sympy as sp
from mpmath import quad, mp

mp.dps = 20
t, th, x, y, u, a, b, c, e, R, g, v, h, p = sp.symbols(
    "t theta x y u a b c e R g v h p", positive=True)
s = sp.symbols("s", real=True)
pi, sq, sin, cos, Rat = sp.pi, sp.sqrt, sp.sin, sp.cos, sp.Rational
D, I = sp.diff, sp.integrate


def near(value, target, tol):
    assert abs(float(value) - target) <= tol, (float(value), target, tol)


def zero(expr):
    """Symbolic zero, or zero at five sample points when simplify stops short."""
    expr = sp.simplify(expr)
    if expr != 0:
        names = sorted(expr.free_symbols, key=str)
        for k in range(1, 6):
            value = expr.subs({n: Rat(3 * k + j, 7) for j, n in enumerate(names)})
            assert abs(sp.N(value, 30)) < 1e-20, expr


def polar_area(r, lo, hi):
    return sp.simplify(I(r**2, (s, lo, hi)) / 2)


def signed_area(X, Y, lo, hi):
    return sp.simplify(I(sp.simplify(X * D(Y, s) - Y * D(X, s)), (s, lo, hi)) / 2)


# ---------------------------------------------------------------- Section 14.1
# checkpoint moving-point: height 1/2 on the unit circle
assert sin(pi / 6) == Rat(1, 2) == sin(5 * pi / 6) and cos(pi / 6) > 0 > cos(5 * pi / 6)
# checkpoint half-an-ellipse
zero((3 * cos(s)) ** 2 / 9 + (2 * sin(s)) ** 2 / 4 - 1)
assert (3 * cos(pi), 2 * sin(pi)) == (-3, 0)
# aside pictures-of-musical-intervals: touches on the top and on the right side
assert all(sin(3 * k) == 1 for k in (pi / 6, 5 * pi / 6, 3 * pi / 2))
assert all(sin(2 * k) == 1 for k in (pi / 4, 5 * pi / 4))
# checkpoint elimination-forgets: x = sin t, y = sin^2 t
assert [(sin(k * pi / 2), sin(k * pi / 2) ** 2) for k in range(5)] == [(0, 0), (1, 1), (0, 0), (-1, 1), (0, 0)]
# checkpoint schedule-not-road
assert (1 + 4 * Rat(1, 4), 2 + 2 * Rat(1, 4)) == (2, Rat(5, 2))
assert (5 - 2 * 2, 4 - 2) == (1, 2)
# aside pythagorean-triples
X, Y = (1 - s**2) / (1 + s**2), 2 * s / (1 + s**2)
zero(X**2 + Y**2 - 1); zero(Y / (X + 1) - s)
assert (X.subs(s, Rat(1, 2)), Y.subs(s, Rat(1, 2))) == (Rat(3, 5), Rat(4, 5))
assert (X.subs(s, Rat(2, 3)), Y.subs(s, Rat(2, 3))) == (Rat(5, 13), Rat(12, 13))
assert (X.subs(s, Rat(1, 4)), Y.subs(s, Rat(1, 4))) == (Rat(15, 17), Rat(8, 17))
# checkpoint fast-and-slow-on-an-ellipse
sp2 = 9 * sin(s) ** 2 + 4 * cos(s) ** 2
assert sq(sp2.subs(s, 0)) == 2 and sq(sp2.subs(s, pi / 2)) == 3
# checkpoint zero-speed-pause
zero(D((s - 2) ** 3, s) ** 2 * 5 - (3 * sq(5) * (s - 2) ** 2) ** 2)
zero(D((s - 2) ** 2, s) ** 2 * 5 - (2 * sq(5) * (s - 2)) ** 2)

# ---------------------------------------------------------------- Section 14.2
# checkpoint slope-as-ratio
assert Rat(3, -4) == Rat(3 * 60, -4 * 60) == Rat(-3, 4) and sq(16 + 9) == 5
# checkpoint tangent-line-at-two
X, Y = s**2 + 1, s**3 - s
assert (X.subs(s, 2), Y.subs(s, 2)) == (5, 6) and (D(Y, s) / D(X, s)).subs(s, 2) == Rat(11, 4)
# checkpoint horizontal-vertical: loop x = t^3 - 3t, y = t^2
X, Y = s**3 - 3 * s, s**2
assert (X.subs(s, 1), Y.subs(s, 1)) == (-2, 1) and (X.subs(s, -1), Y.subs(s, -1)) == (2, 1)
assert sp.simplify(X.subs(s, sq(3))) == 0 and (D(Y, s) / D(X, s)).subs(s, sq(3)) == 1 / sq(3)
assert (D(Y, s) / D(X, s)).subs(s, -sq(3)) == -1 / sq(3)
# checkpoint both-derivatives-zero
X, Y = s**2, s**4 + 2 * s**2
zero(D(Y, s) / D(X, s) - (2 * s**2 + 2)); zero(Y - X**2 - 2 * X)
# checkpoint second-derivative-slip: right answer and the source of each wrong one
X, Y = t**2, t**3
m = D(Y, t) / D(X, t)
zero(D(m, t) / D(X, t) - 3 / (4 * t)); zero(D(Y, t, 2) / D(X, t, 2) - 3 * t)
zero(D(m, t) - Rat(3, 2)); zero(D(Y, t, 2) / D(X, t) ** 2 - 3 / (2 * t))
zero(D(x ** Rat(3, 2), x, 2).subs(x, t**2) - 3 / (4 * t))
# checkpoint motion-as-pairs: projectile
Y = 5 + 60 * s - 16 * s**2
assert D(Y, s).subs(s, 1) == 28 and 80**2 + 28**2 == 7184 and sp.solve(D(Y, s)) == [Rat(15, 8)]
near(sq(7184), 84.8, 0.05)
# figure projectile: arrow starts at t = 1 with the slope of the path
assert Y.subs(s, 1) == 49 and Rat(28, 80) == Rat(35, 100)
# aside parabola-of-safety
f = u * x - g * x**2 / (2 * v**2) * (1 + u**2)
us = v**2 / (g * x)
zero(D(f, u).subs(u, us)); zero(f.subs(u, us) - (v**2 / (2 * g) - g * x**2 / (2 * v**2)))
assert f.subs(u, us).subs({v: 20, g: 10}).equals(20 - x**2 / 80) and 20 - Rat(40**2, 80) == 0

# ---------------------------------------------------------------- Section 14.3
# checkpoint length-from-speed
zero((6 * t) ** 2 + (6 * t**2) ** 2 - (6 * t * sq(1 + t**2)) ** 2)
zero(I(6 * t * sq(1 + t**2), (t, 0, 1)) - (4 * sq(2) - 2))
near(4 * sq(2) - 2, 3.66, 0.005); near(sq(13), 3.61, 0.005)
# checkpoint distance-versus-geometry
near(quad(lambda q: math.sqrt(2) * abs(mp.sin(2 * q)), [k * mp.pi / 2 for k in range(5)]), 4 * math.sqrt(2), 1e-9)
# checkpoint one-segment-two-cones
assert I(2 * pi * 3 * t * 5, (t, 0, 1)) == 15 * pi and I(2 * pi * 4 * t * 5, (t, 0, 1)) == 20 * pi
# checkpoint area-and-orientation
assert signed_area(3 * cos(s), -2 * sin(s), 0, 2 * pi) == -6 * pi
assert signed_area(3 * cos(s), -2 * sin(s), 0, 4 * pi) == -12 * pi
# checkpoint area-inside-a-loop
A = I(s**2 * (3 * s**2 - 3), (s, -sq(3), sq(3)))
zero(A - 24 * sq(3) / 5); near(A, 8.31, 0.005)
# checkpoint cycloid-as-motion
near(4 / pi, 1.27, 0.005); near(400 / pi, 127, 0.5)
# aside helen-of-geometry: companion curve, gap, and total area
assert I((1 - cos(s)), (s, 0, 2 * pi)) == 2 * pi
zero((1 - (1 - cos(s))) ** 2 + sin(s) ** 2 - 1)                       # half-chord at height 1-cos t is |sin t|
assert I((1 - cos(s)) ** 2, (s, 0, 2 * pi)) == 3 * pi
assert I(2 * sin(s / 2), (s, 0, 2 * pi)) == 8
# aside clock-that-ignores-its-swing: descent time for several starting points
for t0 in (0.3, 1.5, 2.9):
    T = quad(lambda q: 2 * mp.sin(q / 2) / mp.sqrt(2 * (mp.cos(t0) - mp.cos(q))), [t0, (t0 + mp.pi) / 2, mp.pi])
    near(T, math.pi, 1e-4)
near(math.pi * math.sqrt(0.25 / 9.8), 0.50, 0.005)

# ---------------------------------------------------------------- Section 14.4
def cart(r, ang):
    return (sp.simplify(r * cos(ang)), sp.simplify(r * sin(ang)))


# checkpoint not-unique
P = cart(3, pi / 4)
assert cart(3, -7 * pi / 4) == P == cart(-3, 5 * pi / 4) == cart(-3, -3 * pi / 4)
assert cart(-3, 7 * pi / 4) == cart(3, 3 * pi / 4) != P
# checkpoint arctangent-points-the-wrong-way
assert cart(3 * sq(2), pi / 4) == (3, 3) and cart(3 * sq(2), 5 * pi / 4) == (-3, -3) == cart(-3 * sq(2), pi / 4)
# checkpoint distance-and-angle
assert sp.tan(pi / 3) == sq(3)
# checkpoint negative-r: r = 1 + 2 cos(theta)
r = 1 + 2 * cos(s)
assert [r.subs(s, q) for q in (pi / 2, 2 * pi / 3, pi, 4 * pi / 3)] == [1, 0, -1, 0]
assert cart(r.subs(s, pi), pi) == (1, 0)
# aside sunflower: area per seed, spokes, near misses, golden angle
golden = 360 / ((1 + math.sqrt(5)) / 2) ** 2
near(golden, 137.5, 0.01); assert 8 * 135 == 3 * 360
for k, miss in ((8, 20.1), (13, -12.4), (21, 7.7), (34, -4.7), (55, 2.9)):
    near((k * golden + 180) % 360 - 180, miss, 0.06)
# exponential spiral multiplies by e^{2 pi b} per turn
zero(sp.exp(b * (s + 2 * pi)) / sp.exp(b * s) - sp.exp(2 * pi * b))
# checkpoint design-a-rose: petals counted as distinct peak directions of |cos n theta|
def petals(n):
    pts = set()
    for k in range(2 * n):
        q, val = k * math.pi / n, (-1) ** k
        pts.add((round(val * math.cos(q), 6) + 0.0, round(val * math.sin(q), 6) + 0.0))
    return len(pts)
assert petals(4) == 8 and petals(8) == 16 and 6 not in [petals(n) for n in range(1, 30)]
# aside cardioid-microphone
assert [(1 + cos(q)) / 2 for q in (0, pi / 2, pi)] == [1, Rat(1, 2), 0]
near(math.degrees(math.acos(-1 / 3)), 109.5, 0.05); assert (1 + 3 * cos(pi)) / 4 == -Rat(1, 2)
# checkpoint another-language
r = 1 + cos(s); X, Y = r * cos(s), r * sin(s)
zero(sp.expand((X**2 + Y**2 - X) ** 2 - X**2 - Y**2)); assert (0 + 1 - 0) ** 2 == 1

# ---------------------------------------------------------------- Section 14.5
def slope(r):
    return sp.simplify((D(r, s) * sin(s) + r * cos(s)) / (D(r, s) * cos(s) - r * sin(s)))


# checkpoint radius-rate-is-not-slope
zero(slope(sp.Integer(3)) + sp.cot(s))
# cusp of the cardioid at theta = pi has slope 0
assert sp.limit(slope(1 + cos(s)), s, pi) == 0
# checkpoint polar-is-parametric: highest point of the cardioid
Y = (1 + cos(s)) * sin(s)
zero(D(Y, s) - (2 * cos(s) - 1) * (cos(s) + 1)); zero(D(Y, s) - (2 * cos(s) ** 2 + cos(s) - 1))
assert Y.subs(s, pi / 3) == 3 * sq(3) / 4 and Y.subs(s, pi / 2) == 1
near(3 * sq(3) / 4, 1.30, 0.005)
# checkpoint area-as-sectors: first turn of r = theta
assert polar_area(s, 0, 2 * pi) == 4 * pi**3 / 3; near(4 * pi**3 / 3, 41.3, 0.05)
# checkpoint quarter-ring: right answer and wrong ones
assert Rat(1, 2) * 8 * pi / 2 == 2 * pi == (9 * pi - pi) / 4 and Rat(1, 2) * 4 * pi / 2 == pi
# example inside circle, outside cardioid
A = I((9 * sin(s) ** 2 - (1 + sin(s)) ** 2) / 2, (s, pi / 6, 5 * pi / 6))
zero(A - pi)
F = 3 * s - 2 * sin(2 * s) + 2 * cos(s)
assert F.subs(s, 5 * pi / 6) == 5 * pi / 2 and F.subs(s, pi / 6) == pi / 2
assert pi / (Rat(9, 4) * pi) == Rat(4, 9)
# example groove of a record
turns = 22 * 100 / 3; Theta = 2 * math.pi * turns; aa = 8.6 / Theta
near(turns, 733, 0.5); near(Theta, 4608, 1); near(aa, 0.0019, 0.00005)
near(20.6 / 2 * Theta, 47500, 50); near(2 * math.pi * 10.3, 64.7, 0.05)
assert aa**2 / (2 * 6) * Theta < 0.002
near(quad(lambda q: mp.sqrt((14.6 - aa * q) ** 2 + aa**2), [0, Theta]) / 100, 475, 0.5)
# checkpoint length-of-a-spiral
L = I(t * sq(t**2 + 4), (t, 0, sq(5)))
zero(L - Rat(19, 3)); near(L, 6.33, 0.005)
# aside four-bugs: dr/dtheta = -r, total length = side
assert I(sq(2) * sp.exp(-t), (t, 0, sp.oo)) == sq(2)               # r0 = 1, side = sqrt 2
dt, pts = 0.0005, [complex(1, 1), complex(-1, 1), complex(-1, -1), complex(1, -1)]
walked = 0.0
while abs(pts[0]) > 0.01:
    d = [(pts[(k + 1) % 4] - pts[k]) for k in range(4)]
    pts = [pts[k] + dt * d[k] / abs(d[k]) for k in range(4)]; walked += dt
near(walked, 2, 0.02)
# example two circles: pi/4 and 5 pi/4 name the same point
assert cart(2 * cos(pi / 4), pi / 4) == (1, 1) == cart(2 * cos(5 * pi / 4), 5 * pi / 4)
# checkpoint missed-intersections: eight crossings
for val, sols in ((1, (1, 5, 7, 11)), (-1, (2, 4, 8, 10))):
    assert all(2 * cos(2 * k * pi / 6) == val for k in sols)
pts = {tuple(round(float(q), 6) for q in cart(1, k * pi / 6)) for k in (1, 5, 7, 11)}
pts |= {tuple(round(float(q), 6) for q in cart(-1, k * pi / 6)) for k in (2, 4, 8, 10)}
assert len(pts) == 8
# checkpoint polar-checklist
assert polar_area(2 * cos(2 * s), 0, 2 * pi) == 2 * pi == polar_area(2 * cos(3 * s), 0, 2 * pi)
assert polar_area(2 * cos(3 * s), 0, pi) == pi == 3 * polar_area(2 * cos(3 * s), -pi / 6, pi / 6)

# ---------------------------------------------------------------- Section 14.6
# checkpoint focus-directrix: focus (0,0), directrix x = 6
assert Rat(2, 6 - 2) == Rat(1, 2) == Rat(6, 6 + 6) and Rat(-6 + 2, 2) == -2
# example y^2 = 12x: point (3, 6)
assert 6**2 == 12 * 3 and sq((3 - 3) ** 2 + 36) == 6 == 3 + 3
# derivation: vertex distances to focus and directrix x = a^2/c have ratio c/a
zero((a - c) / (a**2 / c - a) - c / a)
# example ellipse a = 5, b = 3; hyperbola asymptotes
assert sq(16 + 9) == 5
zero((b / a * x * sq(1 - a**2 / x**2)) ** 2 - b**2 * (x**2 / a**2 - 1))
# checkpoint ellipse-standing-upright
near(2 * sq(3), 3.46, 0.005); near(sq(3) / 2, 0.87, 0.005); assert sq(12) / 4 == sq(3) / 2
# checkpoint eccentricity-shape
for ee, ratio in ((0, 1), (0.1, 0.995), (0.6, 0.8), (0.99, 0.14)):
    near(math.sqrt(1 - ee**2), ratio, 0.0015)
# aside kidney-stones
near(math.sqrt(138**2 - 77.5**2), 114, 0.5); near(2 * math.sqrt(138**2 - 77.5**2), 228, 0.5)
# aside fold-an-ellipse: PO + PF = R for the point on the crease (R = 2.5, F = (1.5, 0))
for q in (0.2, 1.95, 4.0):
    rp = (2.5**2 - 1.5**2) / (2 * (2.5 - 1.5 * math.cos(q)))
    near(rp + abs(cmath.rect(rp, q) - 1.5), 2.5, 1e-12)
# checkpoint ship-on-a-hyperbola
assert 300 * Rat(2, 10) == 60 and 50**2 - 30**2 == 1600
# example polar parabola: vertex (2,0), focus 2 units to the left
# checkpoint polar-one-equation
zero(12 / (4 + 6 * cos(s)) - 3 / (1 + Rat(3, 2) * cos(s)))
# checkpoint two-languages
r = 16 / (5 + 3 * cos(s)); X, Y = r * cos(s), r * sin(s)
assert r.subs(s, 0) == 2 and r.subs(s, pi) == 8 and r.subs(s, pi / 2) == Rat(16, 5)
zero((X + 3) ** 2 / 25 + Y**2 / 16 - 1)

# ---------------------------------------------------------------- Section 14.7
# checkpoint focus-not-center: Mercury
pM = 0.387 * (1 - 0.206**2)
near(pM, 0.371, 0.0005); near(pM / 1.206, 0.307, 0.0005); near(pM / 0.794, 0.467, 0.0005)
near((1.206 / 0.794) ** 2, 2.3, 0.05)
# checkpoint ordinary-speed-at-the-ends
assert Rat(9, 3) == 3
# checkpoint equal-areas: January and July, season lengths from the sweep of 90 degrees
near((152.1 / 147.1) ** 2, 1.069, 0.0005)
def days(l1, l2, ec=0.0167, peri=283.0):
    k = 365.2422 * (1 - ec**2) ** 1.5 / (2 * math.pi)
    return k * quad(lambda q: (1 + ec * mp.cos(q)) ** -2, [math.radians(l1 - peri), math.radians(l2 - peri)])
near(days(270, 360), 89, 0.2); near(days(90, 180), 93.7, 0.2)
# checkpoint curve-versus-motion: near half takes 1/2 - e/pi of the period
near(0.5 - 0.3 / math.pi, 0.40, 0.006)
ec = 0.3; bb = math.sqrt(1 - ec**2)                                    # a = 1, focus at (c,0)
half = quad(lambda E: (1 - ec * mp.cos(E)) / (2 * mp.pi), [-mp.pi / 2, mp.pi / 2])
near(half, 0.5 - 0.3 / math.pi, 1e-12)
# aside eight-minutes-of-arc: Mars
near(10 * math.sqrt(1 - 0.0934**2), 9.956, 0.0005); near((1.0934 / 0.9066) ** 2, 1.45, 0.005)
near(8 / 31, 0.25, 0.02)
# checkpoint central-force: puck on a string
near(0.6**2 * 2 / 0.3**2, 8, 1e-12); near(0.6 * 2, 1.2, 1e-12); near(0.3 * 8, 2.4, 1e-12)
# example force-behind-an-ellipse
r = p / (1 + e * cos(s)); w = h / r**2
r1 = D(r, s) * w
zero(r1 - h * e * sin(s) / p); zero(D(r1, s) * w - r * w**2 + h**2 / (p * r**2))
# example length-of-a-year
zero((4 * pi**2 * a**2 * b**2 / h**2).subs(b, sq(a * p)) - 4 * pi**2 * p * a**3 / h**2)
near(1.524**1.5, 1.88, 0.005); near(1.524**1.5 * 365.25, 687, 0.7)
# checkpoint periods-and-sizes
near(5.20**1.5, 11.9, 0.05); near(8 ** (2 / 3), 4, 1e-12); assert 1 - Rat(1, 4) == Rat(3, 4)
# aside halleys-comet
near(17.8**1.5, 75, 0.2); near(17.8 * 0.033, 0.59, 0.005); near(17.8 * 1.967, 35, 0.05); near(1.967 / 0.033, 60, 0.5)
GM, AU = 1.32712440018e11, 1.495978707e8
for q, vv, tol in ((17.8 * 0.033, 54.5, 0.05), (17.8 * 1.967, 0.9, 0.02)):
    near(math.sqrt(GM / AU * (2 / q - 1 / 17.8)), vv, tol)

# ---------------------------------------------------------------- Section 14.8
i = sp.I
# checkpoint complex-as-points
assert sp.Abs(-2 + 2 * i) == 2 * sq(2) and sp.arg(-2 + 2 * i) == 3 * pi / 4
near(2 * sq(2) - 1, 1.83, 0.005)
# checkpoint multiply-to-rotate
z = 4 + 2 * i
assert [sp.expand(z * i**k) for k in (1, 2, 3)] == [-2 + 4 * i, -4 - 2 * i, 2 - 4 * i]
zero(sp.expand(z * (1 + i) / sq(2)) - (sq(2) + 3 * sq(2) * i))
# example product of two polar numbers, Cartesian check
zz = sp.expand((sq(3) + i) * 3 / sq(2) * (1 + i))
near(sp.re(zz), 1.553, 0.0006); near(sp.im(zz), 5.796, 0.0006)
near(6 * cos(5 * pi / 12), 1.553, 0.0006); near(6 * sin(5 * pi / 12), 5.796, 0.0006)
# checkpoint tenth-power
assert sp.expand((1 + i) ** 10) == 32 * i and 1 + i**10 == 0
zero(sp.expand(32 * (cos(pi / 4) + i * sin(pi / 4)) - 16 * sq(2) * (1 + i)))
# aside mandelbrot: four orbits and the cardioid edge
def orbit(cc, n):
    out, z = [0], 0
    for _ in range(n):
        z = sp.expand(z * z + cc); out.append(z)
    return out
assert orbit(-1, 3) == [0, -1, 0, -1] and orbit(1, 5) == [0, 1, 2, 5, 26, 677]
assert orbit(i, 5) == [0, i, -1 + i, -i, -1 + i, -i]
z = (cos(s) + i * sin(s)) / 2
zero(sp.expand(z - z**2 - Rat(1, 4) - (1 - cos(s)) / 2 * (cos(s) + i * sin(s)), trig=True))
# checkpoint euler-geometry
zero(sp.expand((Rat(1, 2) + sq(3) / 2 * i) * (sq(3) / 2 + i / 2)) - i)
# checkpoint oscillation-exponential
zero(sp.re(sp.expand((3 - 4 * i) * (cos(2 * s) + i * sin(2 * s)))) - 3 * cos(2 * s) - 4 * sin(2 * s))
phi = math.atan(4 / 3); near(phi, 0.927, 0.0005); near(phi / 2, 0.46, 0.005)
near(3 * math.cos(phi) + 4 * math.sin(phi), 5, 1e-12)

# ---------------------------------------------------------------- Section 14.9
# checkpoint pause-not-corner: (t^3, |t|^3) for t < 0 and t > 0
assert D(-s**3, s) / D(s**3, s) == -1 and D(s**3, s) / D(s**3, s) == 1
# checkpoint traced-twice
assert polar_area(6 * sin(s), 0, 2 * pi) == 18 * pi and polar_area(6 * sin(s), 0, pi) == 9 * pi
zero(36 * sin(s) ** 2 + 36 * cos(s) ** 2 - 36)
# checkpoint zero-over-zero
assert sp.simplify(D(2 * s**3, s) / D(s**3, s)) == 2
zero(D(s**2 + s**3, s) / D(s**2, s) - (1 + Rat(3, 2) * s)); zero(D(s**3, s) / D(s**5, s) - 3 / (5 * s**2))
# checkpoint ask-how-traced
zero(10 / (5 + 2 * cos(s)) - 2 / (1 + Rat(2, 5) * cos(s)))
assert sp.arg(-sq(3) + i) == 5 * pi / 6 and sp.atan(-1 / sq(3)) == -pi / 6

# ---------------------------------------------------------------- Section 14.10
# checkpoint coordinates-match-geometry: rope gains 2 per turn, comet closest at 1
assert (s + 2 * pi) / pi - s / pi - 2 == 0 or sp.simplify((s + 2 * pi) / pi - s / pi) == 2
assert Rat(2, 1 + 1) == 1 and 4 - 2**2 == 0
# checkpoint curve-versus-schedule
A = lambda q: (q, q**2)
B = lambda q: (6 - 2 * q, 8 - 2 * q)
assert sorted(sp.solve(s**2 - s - 2, s)) == [-1, 2] and A(2) == B(2) == (2, 4)
assert A(-1) == (-1, 1) == tuple(B(Rat(7, 2)))
# checkpoint focus-language
aT = Rat(7000 + 42000, 2); eT = 1 - 7000 / aT
assert aT == 24500 and eT == Rat(5, 7) and aT * (1 - eT**2) == 12000
near(math.sqrt(398600.4 * (2 / 7000 - 1 / 24500)), 9.9, 0.05); near(7000 * 9.9 / 42000, 1.65, 1e-9)
# checkpoint plane-as-numbers
q = i * s
zero(sp.expand(1 + q + q**2 / 2 + q**3 / 6) - ((1 - s**2 / 2) + i * (s - s**3 / 6)))
near(1 - 0.1**2 / 2, 0.995, 1e-12); near(math.cos(0.1), 0.995004, 5e-7)
near(0.1 - 0.001 / 6, 0.0998333, 5e-8); near(math.sin(0.1), 0.0998334, 5e-8)
assert math.cos(0.1) - 0.995 < 5e-6

print("ch14: all checks passed")
