"""Checks for every new or rewritten number, formula, and answer in Chapter 5."""
import math
import sympy as sp

x, y, t, h, a, b, c, n, Y1, Y2 = sp.symbols("x y t h a b c n Y1 Y2", real=True)
xp = sp.symbols("xp", positive=True)
yf = sp.Function("yf")(x)
D = sp.diff


def near(value, target, tol):
    assert abs(float(value) - target) <= tol, (float(value), target, tol)


def zero(expr):
    assert sp.simplify(expr) == 0, expr


def implicit(F):
    return sp.simplify(-D(F, x) / D(F, y))


# ---------------------------------------------------------------- Section 5.1
# checkpoint: one climb, two altimeters
near(3.281 * 2.5, 8.20, 0.005); near(3.281 * 0.25, 0.82, 0.001)
# checkpoint: tangent lines and linearity, k = 3f - 2g
assert 3 * (-1) - 2 * 4 == -11 and 3 * 3 - 2 * 5 == -1
zero(3 * (3 - (x - 2)) - 2 * (5 + 4 * (x - 2)) - (-1 - 11 * (x - 2)))
# example: tangent line to x^3 - 3x + 1 at 2, checked at 2.1
near(9 * 2.1 - 15, 3.9, 1e-9); near(2.1**3 - 3 * 2.1 + 1, 3.961, 1e-9)
# checkpoint: polynomial term by term
zero(D(3 * x**4 - 5 * x + 7, x) - (12 * x**3 - 5))
# checkpoint: level points of a cubic
p = x**3 - 12 * x + 5
assert sp.solve(D(p, x)) == [-2, 2] and p.subs(x, 2) == -11 and p.subs(x, -2) == 21
# checkpoint: build a quadratic
p = 4 - 3 * x + 2 * x**2
assert p.subs(x, 0) == 4 and D(p, x).subs(x, 0) == -3 and D(p, x).subs(x, 1) == 1
# aside: machine for coefficients
q = 5 - 3 * x + 4 * x**2
assert D(q, x) == -3 + 8 * x and D(q, x, 2) == 8 and D(q, x, 3) == 0
# text: the expansion has more than a hundred terms
assert len(sp.Poly((x**2 + 1)**20 * (x**3 - 5)**30, x).terms()) > 100
# checkpoint: rectangle with two moving sides
assert D((x + 2) * x**2, x).subs(x, 3) == 39 == 9 * 1 + 5 * 6

# ---------------------------------------------------------------- Section 5.2
# text: the guess at t = 2 for t * t^2
assert 1 * 2 * 2 == 4 and 3 * 2**2 == 12
# checkpoint: wider and shorter at once
near(0.3 * 5 + 8 * (-0.2), -0.1, 1e-9); near(0.3 * -0.2, -0.06, 1e-9)
# checkpoint: watch the corner shrink
for hh, strip, corner in [(0.1, 8.2, 0.41), (0.01, 8.02, 0.0401)]:
    dg = (2 + hh)**2 - 4
    near(2 * dg / hh, strip, 1e-9); near(dg, corner, 1e-9)
# text: agreement of 2x and 1 only at x = 1/2
assert sp.solve(2 * x - 1) == [sp.Rational(1, 2)]
# aside: Leibniz tests a rule
near(10.1**2 - 100, 2.01, 1e-9); near(0.1**2, 0.01, 1e-12)
# checkpoint: three factors and a growing box
near(0.1 * (15 + 10 + 6), 3.1, 1e-9); assert 2 * 31 == 2 * (6 + 10 + 15)
# checkpoint: light falls off
near(-180 / 27, -6.67, 0.005); near(10 - 0.667, 9.33, 0.005); near(90 / 3.1**2, 9.37, 0.01)
# checkpoint: which term carries the minus sign
f = x**2 / (3 * x + 1)
zero(D(f, x) - (3 * x**2 + 2 * x) / (3 * x + 1)**2)
assert D(f, x).subs(x, 1) == sp.Rational(5, 16)
near(1.21 / 4.3, 0.281, 0.001); assert f.subs(x, 1) == sp.Rational(1, 4)
# example: income per person
assert (20 * 24 - 800 * 0.5) / 400 == 0.2 and 800 * 0.6 == 480
# aside: percent changes add
near(1.02 * 1.01, 1.0302, 1e-9); near(24 / 800 - 0.5 / 20, 0.005, 1e-12); assert 0.005 * 40000 == 200
# checkpoint: quotient from a table
assert sp.Rational(4 * 3 - 2 * (-1), 16) == sp.Rational(7, 8)
# checkpoint: slope at a hole
zero(sp.cancel((x**2 - 9) / (x + 3)) - (x - 3))

# ---------------------------------------------------------------- Section 5.3
# checkpoint: thinner air
near(-99 * 0.4, -40, 0.5)
# aside: bicycle
near(2.1 * 3, 6.3, 1e-9); near(2.1 * 3 * 90, 567, 1e-9); near(567 * 60 / 1000, 34, 0.1)
# example check: (3x^2 - 5x + 1)^4 has slope -20 at 0
assert D((3 * x**2 - 5 * x + 1)**4, x).subs(x, 0) == -20
# example: reciprocal of a cube, second route
zero(D((1 + x**2)**-3, x) + 6 * x * (1 + x**2)**-4)
# checkpoint: keep every layer
zero(D((x**3 + 1)**4, x) - 12 * x**2 * (x**3 + 1)**3)
# checkpoint: composite from a table
T = {1: (3, 5, 2, -3), 2: (3, 4, 6, 7), 3: (1, 0, 5, -2)}
assert T[T[1][2]][1] * T[1][3] == -12 and T[T[2][0]][3] * T[2][1] == -8
# checkpoint: three composites at zero
assert sp.limit(sp.Abs(h)**3 / h, h, 0) == 0
# checkpoint: three links
assert D((2 + (3 * x - 1)**4)**2, x).subs(x, sp.Rational(2, 3)) == 72
# aside: learning from a mistake
w = 3.0; seen = []
for _ in range(3):
    seen.append((w, (2 * w - 10)**2)); w -= 0.1 * 2 * (2 * w - 10) * 2
for got, want in zip(seen, [(3, 16), (4.6, 0.64), (4.92, 0.0256)]):
    near(got[0], want[0], 1e-9); near(got[1], want[1], 1e-9)
# example: square after adding one, slopes 8 and 6 at x = 3
assert D((x + 1)**2, x).subs(x, 3) == 8 and D(x**2 + 1, x).subs(x, 3) == 6
# checkpoint: cube a line or double a cube
F, G = (2 * x + 1)**3, 2 * x**3 + 1
assert D(F, x).subs(x, 1) == 54 and D(G, x).subs(x, 1) == 6
assert set(sp.solve(D(F, x) - D(G, x))) == {-1, sp.Rational(-1, 3)}
# checkpoint: pass a small step through two tangent lines
near((2.01**2 + 1)**3, 128.0317, 1e-4); near(((2.01**2 + 1)**3 - 125) / 0.01, 303.2, 0.05)

# ---------------------------------------------------------------- Section 5.4
# checkpoint: slope of x^2 + y^2 = 169
near(-5 / 12, -0.417, 0.0005); near(math.sqrt(169 - 5.1**2), 11.9578, 5e-5)
near(169 - 5.1**2, 142.99, 1e-9); near((math.sqrt(142.99) - 12) / 0.1, -0.422, 0.0005)
# example check: y^3 + xy = 10 near (1, 2)
near(2 - 2 / 13 * 0.13, 1.98, 1e-9); near(1.98**3 + 1.13 * 1.98, 9.9998, 1e-4)
# checkpoint: tangent line from x^2 y + y^2 = 6
s = implicit(x**2 * y + y**2 - 6)
zero(s + 2 * x * y / (x**2 + 2 * y)); assert s.subs({x: 1, y: 2}) == sp.Rational(-4, 5)
# aside: two families at right angles
zero(implicit(x * y - c) * implicit(x**2 - y**2 - a) + 1)
assert implicit(x * y - 2).subs({x: 2, y: 1}) == sp.Rational(-1, 2)
assert implicit(x**2 - y**2 - 3).subs({x: 2, y: 1}) == 2
# checkpoint: derivative of x y^3
zero(D(x * yf**3, x) - (yf**3 + 3 * x * yf**2 * D(yf, x))); zero(D(x * (x**2)**3, x) - 7 * x**6)
# example check: slope 4 at the origin (x^2 y^3 + y = 4x type curve)
s = implicit(x**2 * y**3 + y - 4 * x); assert s.subs({x: 0, y: 0}) == 4
# checkpoint: special points of an ellipse and of y^2 = x^2 (x + 1)
E = x**2 + 4 * y**2 - 16
assert E.subs({x: 4, y: 0}) == 0 == E.subs({x: -4, y: 0}) and D(E, y) == 8 * y
N = y**2 - x**2 * (x + 1)
assert D(N, x).subs({x: 0, y: 0}) == 0 == D(N, y).subs({x: 0, y: 0})
assert sp.limit(h * sp.sqrt(h + 1) / h, h, 0) == 1
# aside: Descartes's leaf
L = x**3 + y**3 - 3 * x * y; s = implicit(L)
zero(s - (y - x**2) / (y**2 - x)); half3 = sp.Rational(3, 2)
assert L.subs({x: half3, y: half3}) == 0 and s.subs({x: half3, y: half3}) == -1
top = {x: sp.root(2, 3), y: sp.root(4, 3)}
zero(L.subs(top)); zero(s.subs(top)); near(sp.root(2, 3), 1.26, 0.001); near(sp.root(4, 3), 1.59, 0.003)
# example: second derivative on y^3 + xy = 10 at (1, 2)
y1 = sp.Rational(-2, 13)
y2 = sp.solve(D(yf**3 + x * yf, x, 2).subs(D(yf, x, 2), Y2).subs(D(yf, x), y1).subs(yf, 2).subs(x, 1), Y2)[0]
near(y2, 0.0018, 0.00005)
# checkpoint: squeezing a gas
V = sp.symbols("V", positive=True); P = 600 / V
assert P.subs(V, 3) == 200 and D(P, V).subs(V, 3) == sp.Rational(-200, 3)
assert D(P, V, 2).subs(V, 3) == sp.Rational(400, 9) == sp.Rational(1200, 27)
near(200 / 3, 66.7, 0.05); near(400 / 9, 44.4, 0.05)
# checkpoint: one x, two slopes
s = implicit(x**2 + x * y + y**2 - 7)
assert s.subs({x: 1, y: 2}) == sp.Rational(-4, 5) and s.subs({x: 1, y: -3}) == sp.Rational(-1, 5)

# ---------------------------------------------------------------- Section 5.5
# text and checkpoint: small-angle quotients in radians and degrees
near(math.sin(0.1), 0.09983, 5e-6); near(math.sin(0.1) / 0.1, 0.998334, 5e-7)
near(math.sin(math.radians(0.1)), 0.00174533, 5e-9); near(math.pi / 180, 0.0174533, 5e-8)
# aside: how wide is the Moon
near(math.radians(0.518), 0.00904, 5e-6); near(384400 * math.radians(0.518), 3475, 1)
near(math.degrees(1.39 / 150), 0.53, 0.005); assert 0.25 < 3475 / 12742 < 0.3
# checkpoint: slopes along one arch
assert sp.cos(sp.pi / 3) == sp.cos(5 * sp.pi / 3) == sp.Rational(1, 2) == -sp.cos(2 * sp.pi / 3)
# checkpoint: two values decide the sign
near(math.cos(0.2), 0.98007, 5e-6); near((math.cos(0.2) - 1) / 0.2, -0.0997, 5e-5)
# example: falling tide
tide = 3 + 2 * sp.cos(sp.pi * t / 6)
assert D(tide, t).subs(t, 1) == -sp.pi / 6 and D(tide, t).subs(t, 3) == -sp.pi / 3
assert tide.subs(t, 0) == 5 and tide.subs(t, 6) == 1 and tide.subs(t, 2) - tide.subs(t, 3) == 1
near(tide.subs(t, 0) - tide.subs(t, 1), 0.27, 0.005); near(math.pi / 6, 0.52, 0.005); near(math.pi / 3, 1.05, 0.005)
# aside: the arrow turns by a right angle
assert D(sp.sin(t), t, 4) == sp.sin(t) and D(sp.cos(t), t, 2) == -sp.cos(t)
# example check: two forms of the derivative of sin t cos t type answers at 0 and pi/4
g1 = sp.cos(t)**2 - sp.sin(t)**2
assert g1.subs(t, 0) == 1 == sp.cos(0) and g1.subs(t, sp.pi / 4) == 0 == sp.cos(sp.pi / 2)
# checkpoint: tangent of 46 degrees
near(math.tan(math.radians(46)), 1.03553, 5e-6); near(1 + 2 * math.radians(1), 1.0349, 5e-5)
# checkpoint: tan^2 and sec^2
zero(D(sp.tan(x)**2, x) - D(sp.sec(x)**2, x)); zero(D(sp.tan(x)**2, x) - 2 * sp.tan(x) * sp.sec(x)**2)
# checkpoint: a slope in degrees
assert D(sp.sin(sp.pi * x / 180), x).subs(x, 60) == sp.pi / 360
near(math.pi / 360, 0.0087, 5e-5); near(math.pi * math.sqrt(3) / 360, 0.0151, 5e-5); near(90 / math.pi, 28.6, 0.05)
# checkpoint: tune the spring
s = 5 * sp.cos(3 * t); zero(D(s, t) + 15 * sp.sin(3 * t)); zero(D(s, t, 2) + 9 * s)
s = 2 * sp.cos(7 * t); zero(D(s, t, 2) + 49 * s); assert s.subs(t, 0) == 2 and D(s, t).subs(t, 0) == 0

# ---------------------------------------------------------------- Section 5.6
# checkpoint: one slope gives them all
near(3**0.001, 1.0010992, 5e-8); near(math.log(3), 1.0986, 5e-5)
near(9 * 1.0992, 9.9, 0.05); near(1.0992 / 3, 0.37, 0.005); near(33 / 1.0992, 30, 0.05)
# checkpoint: the tangent line lands one unit back
zero((sp.exp(a) + sp.exp(a) * (x - a)).subs(x, a - 1))
# example: power times exponential is level at 0 and -2/3
assert set(sp.solve(D(x**2 * sp.exp(3 * x), x))) == {0, sp.Rational(-2, 3)}
# checkpoint: dose in the blood
C = 8 * t * sp.exp(-t / 2)
zero(D(C, t) - 4 * sp.exp(-t / 2) * (2 - t))
near(C.subs(t, 2), 5.9, 0.05); near(D(C, t).subs(t, 1), 2.4, 0.05); near(D(C, t).subs(t, 4), -1.1, 0.05)
# text: slopes of 2^x, 3^x, 10^x at zero
near(math.log(2), 0.693, 5e-4); near(math.log(3), 1.099, 5e-4); near(math.log(10), 2.303, 5e-4)
# checkpoint: mirror points
near(math.log(5), 1.6094, 5e-5); near(math.log(5.1), 1.6292, 5e-5); near(1.6094 + 0.02, 1.6294, 1e-9)
# checkpoint: log of a multiple; log of absolute value
zero(D(sp.log(5 * xp), xp) - 1 / xp); near((math.log(1.999) - math.log(2)) / 0.001, -0.5, 1e-3)
# aside: a million tries
near(math.exp(-1), 0.368, 5e-4); near((1 - 1e-6)**1e6, 0.368, 5e-4); near((5 / 6)**6, 0.335, 5e-4)
near(1 - math.exp(-1), 0.63, 0.005)
# example: one more violin
near(10 / math.log(10), 4.34, 0.005); near(10 * math.log10(1.1), 0.41, 0.005); near(4.34 / 10, 0.43, 0.005)
near(10 * math.log10(1.01), 0.04, 0.005); near(math.log10(110 / 100), math.log10(11 / 10), 1e-12)
# checkpoint: two wrong answers for x^x
zero(D(xp**xp, xp) - (xp * xp**(xp - 1) + xp**xp * sp.log(xp)))
near(4 * math.log(2), 2.77, 0.005); near(4 * (math.log(2) + 1), 6.77, 0.005)

# ---------------------------------------------------------------- Section 5.7
# checkpoint: find the matching point first
f = x**3 + 2 * x - 4
assert f.subs(x, 2) == 8 and D(f, x).subs(x, 2) == 14 and D(f, x).subs(x, 8) == 194
near(f.subs(x, 2.01), 8.1406, 5e-5); near(0.01 / 0.1406, 0.0711, 5e-5); near(1 / 14, 0.0714, 5e-5); near(1 / 194, 0.005, 5e-4)
# example check: f(1.025) for x^3 + x
near(1.025**3 + 1.025, 2.102, 5e-4)
# example: cube root quotient at h = 0.001
near(0.001**(-2 / 3), 100, 1e-9)
# checkpoint: where the inverse turns vertical
f = (x - 1)**3 + 2
assert f.subs(x, 1) == 2 and D(f, x).subs(x, 1) == 0 and f.subs(x, 2) == 3 and D(f, x).subs(x, 2) == 3
near(f.subs(x, 1.1), 2.001, 1e-9); near(1 / D(f, x).subs(x, 1.1), 33.3, 0.05)
# checkpoint: the angle that comes back
assert sp.asin(sp.sin(5 * sp.pi / 6)) == sp.pi / 6 and sp.acos(sp.cos(-sp.pi / 3)) == sp.pi / 3
assert sp.atan(sp.tan(3 * sp.pi / 4)) == -sp.pi / 4
near(math.asin(0.5), 0.5236, 5e-5); near(1 / math.sin(0.5), 2.0858, 5e-5)
# aside: three angles that make a straight line
near(math.atan(1) + math.atan(2) + math.atan(3), math.pi, 1e-12)
near(math.degrees(math.atan(2)), 63.43, 0.01); near(math.degrees(math.atan(3)), 71.57, 0.01)
near(math.atan(0.5) + math.atan(1 / 3), math.pi / 4, 1e-12)
assert (-1) * 3 + 1 * 3 == 0 and 3**2 + 3**2 == 18  # right angle at (-1,1), leg 3 sqrt 2
# checkpoint: one graph steepens
near(1 / math.sqrt(1 - 0.36), 1.25, 1e-12); near(1 / math.sqrt(1 - 0.64), 5 / 3, 1e-12); assert 1 + 3**2 == 10
# example check: tangent line to arctan at 1
near(math.pi / 4 + 0.05, 0.8354, 5e-5); near(math.atan(1.1), 0.8330, 5e-5)
# checkpoint: arctan of 2x, and a sum that stands still
zero(D(sp.atan(2 * x), x) - 2 / (1 + 4 * x**2)); zero(D(sp.atan(x) + sp.atan(1 / x), x))
# aside: lighthouse, half of the time between -1 and 1
near((math.atan(1) - math.atan(-1)) / math.pi, 0.5, 1e-12); assert 1 / (1 + 3**2) == 0.1

# ---------------------------------------------------------------- Section 5.8
# checkpoint: three ways to combine x and pi
near(math.log(math.pi), 1.145, 5e-4)
zero((D(xp**sp.pi, xp) - sp.pi * xp**(sp.pi - 1))); near(math.pi * math.pi**(math.pi - 1), math.pi**math.pi, 1e-9)
zero(D(xp * sp.log(xp), xp) - sp.log(xp) - 1)
# example: what one more kilogram costs
B = 70 * V**sp.Rational(3, 4)
assert B.subs(V, 16) == 560 and D(B, V).subs(V, 16) == sp.Rational(105, 4)
assert B.subs(V, 4096) == 35840; near(D(B, V).subs(V, 4096), 6.6, 0.05)
# checkpoint: a negative fractional power
f = (x**2 + 9)**sp.Rational(-1, 2)
zero(D(f, x) + x * (x**2 + 9)**sp.Rational(-3, 2))
assert f.subs(x, 4) == sp.Rational(1, 5) and D(f, x).subs(x, 4) == sp.Rational(-4, 125)
# checkpoint: two fractional powers at the origin
near(0.001**(-1 / 3), 10, 1e-9)
# checkpoint: differentiate twice and compare
y_, w_ = 3 * sp.cosh(x) - 2 * sp.sinh(x), 3 * sp.cos(x) - 2 * sp.sin(x)
zero(D(y_, x, 2) - y_); zero(D(w_, x, 2) + w_)
assert y_.subs(x, 0) == 3 == w_.subs(x, 0) and D(y_, x).subs(x, 0) == -2 == D(w_, x).subs(x, 0)
# checkpoint: find a point on the hyperbola
near(math.sinh(math.log(2)), 0.75, 1e-12); near(math.cosh(math.log(2)), 1.25, 1e-12)
# checkpoint: one identity gives another
near(math.cosh(math.log(4)), 17 / 8, 1e-12); near(25 / 16 + 9 / 16, 17 / 8, 1e-12)
# example: tanh(ln x)
f = (xp**2 - 1) / (xp**2 + 1)
zero(D(f, xp) - 4 * xp / (xp**2 + 1)**2); near(math.tanh(math.log(3)), 0.8, 1e-12); assert D(f, xp).subs(xp, 1) == 1
near(1 / math.cosh(math.log(3))**2 / 3, D(f, xp).subs(xp, 3), 1e-12)
# checkpoint: three compositions and one corner
zero(D(sp.asinh(x**2), x) - 2 * x / sp.sqrt(1 + x**4)); zero(D(sp.atanh(2 * x), x) - 2 / (1 - 4 * x**2))
for v in (-1.7, 0.6):
    arcsch = lambda u: math.asinh(1 / u)
    near((arcsch(-(v + 1e-6)) - arcsch(-(v - 1e-6))) / 2e-6, 1 / (abs(v) * math.sqrt(1 + v * v)), 1e-6)
# checkpoint: power line
near(math.sinh(0.6), 0.6367, 5e-5); near(math.cosh(0.6), 1.1855, 5e-5)
near(50 * math.cosh(0.6) - 50, 9.3, 0.05); near(100 * math.sinh(0.6), 63.7, 0.05); assert 100 * math.sinh(0.6) - 60 < 4
near(math.degrees(math.atan(math.sinh(0.6))), 32, 0.6)
# aside: an arch is a chain
A, k = 68.77, 0.01003
near(693.86 - A, 625, 0.2); foot = math.acosh(693.86 / A) / k; near(foot, 299, 0.6)
near(A * k * math.sinh(k * foot), 6.9, 0.05); near(math.degrees(math.atan(6.93)), 82, 0.3); near(A * k, 0.69, 0.001)
# aside: square wheels
x0 = math.log(1 + math.sqrt(2)); near(x0, 0.88, 0.005); near(math.sinh(x0), 1, 1e-12)
near(math.cosh(0.5), 1.127626, 1e-6); near(math.degrees(math.atan(math.sinh(0.5))), 27.524, 1e-3)
near(2 * 2 * x0 + 0.5, 4.025494, 1e-6)
# caption: the hyperbolic cosine rises faster than 1 + x^2/2
assert all(math.cosh(0.1 * j) > 1 + (0.1 * j)**2 / 2 for j in range(1, 30))

# ---------------------------------------------------------------- Section 5.9
# text: the false product rule at pi
near((2 * x * sp.sin(x) + x**2 * sp.cos(x)).subs(x, sp.pi), -9.87, 0.005); near(-2 * math.pi, -6.28, 0.005)
# checkpoint: a growing field
assert 2 * 50 + 100 * 3 == 400 and 102 * 53 - 5000 == 406 and 2 * 50 + 200 * 3 == 700
# checkpoint: whose derivative is this
zero(D(sp.sin(x)**3, x) - 3 * sp.sin(x)**2 * sp.cos(x)); zero(D(sp.cos(x)**3, x) + 3 * sp.cos(x)**2 * sp.sin(x))
# checkpoint: the fifth root at two points
assert 2**5 == 32 and 5 * 2**4 == 80; near((1e-5)**(-0.8), 1e4, 1e-6)
# checkpoint: four expressions, four first moves
zero(D(sp.exp(x) * sp.sin(x**2), x) - sp.exp(x) * sp.sin(x**2) - 2 * x * sp.exp(x) * sp.cos(x**2))
zero(D(sp.sin(x**2 * sp.exp(x)), x) - sp.cos(x**2 * sp.exp(x)) * sp.exp(x) * (x**2 + 2 * x))
zero(D(sp.log(x**2 / sp.exp(x)), x) - (2 / x - 1))
zero(D(sp.exp(x * sp.sin(x)), x) - sp.exp(x * sp.sin(x)) * (sp.sin(x) + x * sp.cos(x)))

# ---------------------------------------------------------------- Section 5.10
# checkpoint: five combinations at x = pi
slopes = [x**2 + sp.sin(x), x**2 * sp.sin(x), sp.sin(x**2), sp.sin(x)**2, sp.sin(x) / x**2]
for e, want in zip(slopes, [5.28, -9.87, -5.67, 0, -0.10]):
    near(D(e, x).subs(x, sp.pi), want, 0.006)
# checkpoint: derivatives far down the line
assert D(sp.sin(x), x, 101) == sp.cos(x)
for m in range(1, 6):
    zero(D(x * sp.exp(x), x, m) - (x + m) * sp.exp(x))
# example check: F'(0) = -1
assert D(sp.exp(-x) * sp.cos(2 * x) + sp.log(1 + x**2), x).subs(x, 0) == -1
# example: vertical tangent of x^2 y + sin y = e^x at (0, pi/2)
R = x**2 * y + sp.sin(y) - sp.exp(x); at = {x: 0, y: sp.pi / 2}
assert R.subs(at) == 0 and D(R, y).subs(at) == 0 and -D(R, x).subs(at) == 1
# checkpoint: one slope, two methods
assert 0 + math.exp(0) == 1 and 1 / (1 + math.exp(0)) == 0.5; near(0.05 + math.exp(0.05), 1.1013, 5e-5)
# checkpoint: read a graph from its slopes
f = xp**2 - 8 * sp.log(xp)
zero(D(f, xp) - 2 * (xp - 2) * (xp + 2) / xp)
assert f.subs(xp, 1) == 1 and D(f, xp).subs(xp, 1) == -6 and D(f, xp).subs(xp, 4) == 6
near(f.subs(xp, 2), -1.5, 0.05); near(f.subs(xp, 4), 4.9, 0.05)

print("ch05: all checks passed")
