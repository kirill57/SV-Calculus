"""Checks for the revised Chapter 11: every antiderivative is differentiated numerically
at points of its stated interval, and every quoted value is recomputed."""
from fractions import Fraction as Fr

import sympy as sp
from mpmath import (acos, acosh, acoth, acsch, asech, asin, asinh, atan, atanh, cos, cosh, diff,
                    e, erf, exp, inf, ln, mp, mpf, pi, quad, sec, si, sin, sinh, sqrt, tan)

mp.dps = 30


def near(value, target, tol):
    return abs(value - target) <= tol


def D(F, f, *points):
    """F'(x) = f(x) at each point."""
    for p in points:
        p = mpf(p)
        a, b = diff(F, p), f(p)
        assert near(a, b, 1e-12 * (1 + abs(b))), (p, a, b)


def I(f, *limits):
    return quad(f, list(limits))


LINE = (-2.3, -0.4, 0.7, 1.9)
POS = (0.2, 0.9, 1.7, 3.1)
x = sp.symbols("x")

# ---------------------------------------------------------------- 11.1
# examples: x e^x, ln x, x cos x, x^2 e^x, e^x cos x
D(lambda t: t * exp(t) - exp(t), lambda t: t * exp(t), *LINE)
D(lambda t: t * ln(t) - t, ln, *POS)
D(lambda t: t * sin(t) + cos(t), lambda t: t * cos(t), *LINE)
D(lambda t: exp(t) * (t**2 - 2 * t + 2), lambda t: t**2 * exp(t), *LINE)
D(lambda t: exp(t) * (sin(t) + cos(t)) / 2, lambda t: exp(t) * cos(t), *LINE)
# checkpoint-11-1-reverse-product
D(lambda t: t * exp(3 * t), lambda t: exp(3 * t) + 3 * t * exp(3 * t), *LINE)
D(lambda t: t * exp(3 * t) / 3 - exp(3 * t) / 9, lambda t: t * exp(3 * t), *LINE)
# checkpoint-11-1-choose-u
D(lambda t: t**4 / 4 * ln(t) - t**4 / 16, lambda t: t**3 * ln(t), *POS)
# checkpoint-11-1-arctangent
D(lambda t: t * atan(t) - ln(1 + t**2) / 2, atan, *LINE)
# checkpoint-11-1-repeated
D(lambda t: t**2 * sin(t) + 2 * t * cos(t) - 2 * sin(t), lambda t: t**2 * cos(t), *LINE)
assert near(pi**2 * cos(pi), -pi**2, 1e-20)
# checkpoint-11-1-loop: the repaired choice
D(lambda t: exp(t) * cos(t) + exp(t) * sin(t), lambda t: 2 * exp(t) * cos(t), *LINE)
# aside-11-1-parts-picture: the inverse function area used there
assert near(I(asin, 0, 1), pi / 2 - 1, 1e-12)
# checkpoint-11-1-boundary: tested on f = quadratic with f(0)=2, f(3)=5, integral 10
a2, a1 = sp.symbols("a2 a1")
f = a2 * x**2 + a1 * x + 2
s = sp.solve([f.subs(x, 3) - 5, sp.integrate(f, (x, 0, 3)) - 10], [a2, a1])
assert sp.integrate(x * sp.diff(f.subs(s), x), (x, 0, 3)) == 5
# ex-11-1-medicine-exposure
C = lambda t: 12 * t * exp(-t / 2)
assert near(I(C, 0, 8), 48 - 240 * exp(-4), 1e-15) and near(I(C, 0, 8), 43.6, 0.05)
assert near(I(C, 0, 8) / 8, 5.5, 0.05) and near(C(mpf(2)), 8.8, 0.05) and near(diff(C, 2), 0, 1e-12)
assert near(I(C, 0, 20, inf), 48, 1e-12)

# ---------------------------------------------------------------- 11.2
# examples: powers of sine and cosine, tangent and secant, products
D(lambda t: sin(t)**5 / 5 - sin(t)**7 / 7, lambda t: sin(t)**4 * cos(t)**3, *LINE)
D(lambda t: -cos(t)**3 / 3 + cos(t)**5 / 5, lambda t: sin(t)**3 * cos(t)**2, *LINE)
D(lambda t: t / 8 - sin(4 * t) / 32, lambda t: sin(t)**2 * cos(t)**2, *LINE)
D(lambda t: tan(t)**4 / 4 + tan(t)**6 / 6, lambda t: tan(t)**3 * sec(t)**4, -1.1, 0.4, 1.2)
D(lambda t: sec(t)**7 / 7 - sec(t)**5 / 5, lambda t: sec(t)**5 * tan(t)**3, -1.1, 0.4, 2.5)
D(lambda t: tan(t) - t, lambda t: tan(t)**2, -1.1, 0.4, 2.5)
D(lambda t: ln(abs(sec(t) + tan(t))), sec, -1.1, 0.4, 2.5)
D(lambda t: (sec(t) * tan(t) + ln(abs(sec(t) + tan(t)))) / 2, lambda t: sec(t)**3, -1.1, 0.4, 2.5)
# remark: sec x tan^2 x = sec^3 x - sec x
assert near(sec(mpf(1)) * tan(mpf(1))**2, sec(mpf(1))**3 - sec(mpf(1)), 1e-20)
D(lambda t: -cos(7 * t) / 14 - cos(3 * t) / 6, lambda t: sin(5 * t) * cos(2 * t), *LINE)
D(lambda t: -cos(t)**3 / 3 + 2 * cos(t)**5 / 5 - cos(t)**7 / 7, lambda t: sin(t)**5 * cos(t)**2, *LINE)
# checkpoint-11-2-save-differential
D(lambda t: sin(t)**5 / 5 - 2 * sin(t)**7 / 7 + sin(t)**9 / 9, lambda t: sin(t)**4 * cos(t)**5, *LINE)
# checkpoint-11-2-odd-even
assert near(I(lambda t: sin(t)**2, 0, pi), pi / 2, 1e-15)
assert near(I(lambda t: sqrt(1 - t**2), -1, 1), pi / 2, 1e-12)
# checkpoint-11-2-tan-sec
D(lambda t: tan(t)**2 / 2, lambda t: sec(t)**2 * tan(t), -1.1, 0.4, 2.5)
D(lambda t: sec(t)**2 / 2, lambda t: sec(t)**2 * tan(t), -1.1, 0.4, 2.5)
# checkpoint-11-2-tan-fourth
D(lambda t: tan(t)**3 / 3 - tan(t) + t, lambda t: tan(t)**4, -1.1, 0.4, 2.5)
# aside-11-2-mercator
phi = pi / 3
assert near(I(sec, 0, phi), ln(sec(phi) + tan(phi)), 1e-15)
assert near(I(sec, 0, phi), ln(tan(phi / 2 + pi / 4)), 1e-15)
assert near(tan(5 * pi / 12), 2 + sqrt(3), 1e-20) and near(sec(phi) + tan(phi), 2 + sqrt(3), 1e-20)
assert near(sec(phi), 2, 1e-20) and near(sec(72 * pi / 180), 3.2, 0.05)
assert near(sec(72 * pi / 180)**2, 10, 0.6)
# checkpoint-11-2-arc-length
D(lambda t: ln(sec(t)), tan, 0.1, 0.5, 0.7)
assert near(I(sec, 0, pi / 4), ln(1 + sqrt(2)), 1e-15) and near(ln(1 + sqrt(2)), 0.881, 0.0005)
assert near(sqrt((pi / 4)**2 + ln(sqrt(2))**2), 0.858, 0.0005)
# checkpoint-11-2-product-to-sum
assert near(I(lambda t: sin(3 * t) * sin(5 * t), 0, pi, 2 * pi), 0, 1e-15)
assert near(I(lambda t: sin(3 * t)**2, 0, pi, 2 * pi), pi, 1e-15)

# ---------------------------------------------------------------- 11.3
# first example and fig-11-3-triangle-and-sector
F9 = lambda t: t / 2 * sqrt(9 - t**2) + mpf(9) / 2 * asin(t / 3)
D(F9, lambda t: sqrt(9 - t**2), -2.5, -0.3, 1.1, 2.8)
assert near(F9(mpf(3)), 9 * pi / 4, 1e-20)
# aside-11-3-lune
Fl = lambda t: t / 2 * sqrt(2 - t**2) + asin(t / sqrt(2))
D(Fl, lambda t: sqrt(2 - t**2), -1.2, 0.3, 1.1)
assert near(Fl(mpf(1)) - Fl(mpf(-1)), 1 + pi / 2, 1e-20)
assert near(I(lambda t: sqrt(1 - t**2) - (sqrt(2 - t**2) - 1), -1, 0, 1), 1, 1e-12)
# checkpoint-11-3-hidden-triangle
r = sqrt(9 - mpf(9) / 4)
assert near(r, 3 * sqrt(3) / 2, 1e-20) and near(3 * cos(pi / 6), r, 1e-20)
assert near(3 * cos(5 * pi / 6), -r, 1e-20) and near(3 * sin(5 * pi / 6), 1.5, 1e-20)
# checkpoint-11-3-three-patterns
for t in (-1.2, 0.3, 1.0):
    assert near(sqrt(25 + 4 * (2.5 * tan(t))**2), 5 * sec(t), 1e-10)
# tangent, secant, and hyperbolic examples
D(lambda t: ln(t + sqrt(t**2 + 4)), lambda t: 1 / sqrt(t**2 + 4), *LINE)
D(lambda t: sqrt(t**2 - 4) - 2 * acos(2 / t), lambda t: sqrt(t**2 - 4) / t, 2.1, 3, 7)
for a in (mpf(2), mpf(3)):
    D(lambda t: asinh(t / a), lambda t: 1 / sqrt(t**2 + a**2), *LINE)
    assert near(asinh(1.3 / a), ln(1.3 + sqrt(1.3**2 + a**2)) - ln(a), 1e-15)
# checkpoint-11-3-range
th = 2 * pi / 3
assert near(2 * sec(th), -4, 1e-20) and near(sqrt(mpf(12)), -2 * tan(th), 1e-20)
assert near(sqrt(mpf(12)), 2 * sqrt(3), 1e-20)
# definite integral example and the note that follows it: pi/6 against 1
assert near(pi / 6, 0.52, 0.005) and near(I(lambda t: 1 / sqrt(4 - t**2), 0, 1), pi / 6, 1e-15)
# checkpoint-11-3-limits
D(lambda t: t / (4 * sqrt(t**2 + 4)), lambda t: (t**2 + 4)**mpf(-1.5), *LINE)
assert near(I(lambda t: (t**2 + 4)**mpf(-1.5), 0, 2), sqrt(2) / 8, 1e-15) and near(sqrt(2) / 8, 0.177, 0.0005)
# checkpoint-11-3-cosh
D(lambda t: sinh(2 * t) / 4 - t / 2, lambda t: sinh(t)**2, *LINE)
D(lambda t: t / 2 * sqrt(t**2 - 1) - acosh(t) / 2, lambda t: sqrt(t**2 - 1), 1.1, 2, 5)
# inverse hyperbolic list with a = 3
a = mpf(3)
D(lambda t: acosh(t / a), lambda t: 1 / sqrt(t**2 - a**2), 3.2, 5)
D(lambda t: -acosh(-t / a), lambda t: 1 / sqrt(t**2 - a**2), -3.2, -5)
D(lambda t: atanh(t / a) / a, lambda t: 1 / (a**2 - t**2), -2.5, 0.4, 2.9)
D(lambda t: acoth(t / a) / a, lambda t: 1 / (a**2 - t**2), -7, 3.1, 5)
D(lambda t: -asech(abs(t) / a) / a, lambda t: 1 / (t * sqrt(a**2 - t**2)), -2.5, -0.4, 0.4, 2.9)
D(lambda t: -acsch(abs(t) / a) / a, lambda t: 1 / (t * sqrt(a**2 + t**2)), *LINE)
D(lambda t: t * asinh(t) - sqrt(1 + t**2), asinh, *LINE)
D(lambda t: t * acosh(t) - sqrt(t**2 - 1), acosh, 1.2, 3)
D(lambda t: t * atanh(t) + ln(1 - t**2) / 2, atanh, -0.7, 0.2, 0.9)
# exr-inverse-hyperbolic-integrals
assert near(I(lambda t: 1 / sqrt(t**2 + 4), 0, 2), ln(1 + sqrt(2)), 1e-15)
D(lambda t: -asech(-t / 2) / 2, lambda t: 1 / (t * sqrt(4 - t**2)), -1.9, -1, -0.1)

# ---------------------------------------------------------------- 11.4
# decompositions, exact
A = sp.apart
assert sp.simplify(A((x**3 + 1) / (x - 1)) - (x**2 + x + 1 + 2 / (x - 1))) == 0
decomps = [
    (1 / ((x - 1) * (x + 2)), sp.Rational(1, 3) / (x - 1) - sp.Rational(1, 3) / (x + 2)),
    ((5 * x - 1) / ((x - 1) * (x + 1)), 2 / (x - 1) + 3 / (x + 1)),
    ((3 * x + 5) / ((x - 2) * (x + 1)), sp.Rational(11, 3) / (x - 2) - sp.Rational(2, 3) / (x + 1)),
    (1 / ((x - 1)**2 * (x + 2)), -sp.Rational(1, 9) / (x - 1) + sp.Rational(1, 3) / (x - 1)**2
     + sp.Rational(1, 9) / (x + 2)),
    ((2 * x + 3) / ((x - 1) * (x**2 + 1)), sp.Rational(5, 2) / (x - 1)
     + (-sp.Rational(5, 2) * x - sp.Rational(1, 2)) / (x**2 + 1)),
    ((x**2 + 2 * x + 4) / (x * (x + 1)**2), 4 / x - 3 / (x + 1) - 3 / (x + 1)**2),
    # checkpoint-11-4-every-power
    ((x**2 + 1) / (x**3 * (x - 2)), -sp.Rational(5, 8) / x - sp.Rational(1, 4) / x**2
     - sp.Rational(1, 2) / x**3 + sp.Rational(5, 8) / (x - 2)),
    # checkpoint-11-4-algebra-first
    (x**2 / (x**2 - 1), 1 + sp.Rational(1, 2) / (x - 1) - sp.Rational(1, 2) / (x + 1)),
]
for left, right in decomps:
    assert sp.simplify(left - right) == 0
# test values printed in the examples
assert Fr(11, 3) / -2 - Fr(2, 3) == Fr(-5, 2) == Fr(5, -2)
assert 4 - Fr(3, 2) - Fr(3, 4) == Fr(7, 4)
# antiderivatives
D(lambda t: t**3 / 3 + t**2 / 2 + t + 2 * ln(abs(t - 1)), lambda t: (t**3 + 1) / (t - 1), *LINE)
D(lambda t: ln(abs(t - 1)) / 3 - ln(abs(t + 2)) / 3, lambda t: 1 / ((t - 1) * (t + 2)), -3, -1, 0.5, 2)
D(lambda t: 2 * ln(abs(t - 1)) + 3 * ln(abs(t + 1)), lambda t: (5 * t - 1) / (t**2 - 1), -3, 0.5, 2)
D(lambda t: 11 * ln(abs(t - 2)) / 3 - 2 * ln(abs(t + 1)) / 3,
  lambda t: (3 * t + 5) / ((t - 2) * (t + 1)), -3, 0.5, 4)
D(lambda t: -ln(abs(t - 1)) / 9 - 1 / (3 * (t - 1)) + ln(abs(t + 2)) / 9,
  lambda t: 1 / ((t - 1)**2 * (t + 2)), -3, 0.5, 4)
D(lambda t: 5 * ln(abs(t - 1)) / 2 - 5 * ln(t**2 + 1) / 4 - atan(t) / 2,
  lambda t: (2 * t + 3) / ((t - 1) * (t**2 + 1)), -3, 0.5, 4)
D(lambda t: atan((t + 2) / 3) / 3, lambda t: 1 / (t**2 + 4 * t + 13), *LINE)
D(lambda t: 3 * ln(t**2 + 4 * t + 13) / 2 + atan((t + 2) / 3) / 3,
  lambda t: (3 * t + 7) / (t**2 + 4 * t + 13), *LINE)
D(lambda t: 4 * ln(abs(t)) - 3 * ln(abs(t + 1)) + 3 / (t + 1),
  lambda t: (t**2 + 2 * t + 4) / (t * (t + 1)**2), -3, -0.5, 2)
# aside-11-4-pi-below-22-over-7
p = x**4 * (1 - x)**4
assert sp.simplify(p / (1 + x**2) - (x**6 - 4 * x**5 + 5 * x**4 - 4 * x**2 + 4 - 4 / (1 + x**2))) == 0
assert sp.integrate(sp.expand(p), (x, 0, 1)) == sp.Rational(1, 630)
assert Fr(1, 7) - Fr(4, 6) + 1 - Fr(4, 3) + 4 == Fr(22, 7)
assert near(I(lambda t: t**4 * (1 - t)**4 / (1 + t**2), 0, 1), mpf(22) / 7 - pi, 1e-15)
assert mpf(22) / 7 - mpf(1) / 630 < pi < mpf(22) / 7 - mpf(1) / 1260
assert 3.1412 < 22 / 7 - 1 / 630 and 22 / 7 - 1 / 1260 < 3.1421
# checkpoint-11-4-logistic-time
T = I(lambda p: 2 / (p * (1 - p)), 0.1, 0.9)
assert near(T, 4 * ln(9), 1e-12) and near(T, 8.8, 0.05) and near(0.8 / 0.125, 6.4, 1e-12)
# checkpoint-11-4-quadratic
D(lambda t: 2 * ln(t**2 + 9) + 2 * atan(t / 3), lambda t: (4 * t + 6) / (t**2 + 9), *LINE)
# checkpoint-11-4-complete-square
v = I(lambda t: 1 / (t**2 - 2 * t + 10), 1, 4)
assert near(v, pi / 12, 1e-15) and near(v, 0.262, 0.0005) and mpf(3) / 18 < v < mpf(3) / 9
assert 16 - 8 + 10 == 18 and 1 - 2 + 10 == 9
# checkpoint-11-4-algebra-first
assert Fr(1, 2) / -1 + Fr(-1, 2) / 1 == -1
D(lambda t: t + ln(abs((t - 1) / (t + 1))) / 2, lambda t: t**2 / (t**2 - 1), -3, 0.5, 4)
# checkpoint-11-4-barrow-secant
D(lambda t: ln((1 + sin(t)) / (1 - sin(t))) / 2, sec, -1.2, 0.3, 1.4)
assert near(ln((1 + sin(1)) / (1 - sin(1))) / 2, ln(sec(1) + tan(1)), 1e-15)

# ---------------------------------------------------------------- 11.5
# examples
D(lambda t: ln(1 + t**2), lambda t: 2 * t / (1 + t**2), *LINE)
D(lambda t: t * tan(t) + ln(cos(t)), lambda t: t * sec(t)**2, -1.2, 0.3, 1.4)
D(lambda t: 8 * ln(abs(t - 3)) / 5 - 3 * ln(abs(t + 2)) / 5, lambda t: (t + 5) / (t**2 - t - 6), -3, 0.5, 4)
assert Fr(8, 5) / -3 - Fr(3, 5) / 2 == Fr(-5, 6)
D(lambda t: exp(t**2) / 2, lambda t: t * exp(t**2), *LINE)
D(lambda t: t**2 / 2 * ln(t) - t**2 / 4, lambda t: t * ln(t), *POS)
D(lambda t: t**2 / 2 + t, lambda t: (t**2 - 1) / (t - 1), *LINE)
D(lambda t: 2 * (t + 1)**mpf(2.5) / 5 - 2 * (t + 1)**mpf(1.5) / 3, lambda t: t * sqrt(t + 1), -0.5, 1, 3)
D(lambda t: 2 * (t + 1)**mpf(1.5) / 3 - 2 * t**mpf(1.5) / 3, lambda t: 1 / (sqrt(t + 1) + sqrt(t)), *POS)
D(lambda t: (t**2 + 1)**mpf(1.5) / 3 - sqrt(t**2 + 1), lambda t: t**3 / sqrt(t**2 + 1), *LINE)
D(lambda t: -exp(-t**2) / 2, lambda t: t * exp(-t**2), *LINE)
# trigonometric route for x^3/sqrt(x^2+1): integrand tan^3 sec after x = tan(theta)
assert near(tan(mpf(1))**3 / sec(1) * sec(1)**2, tan(mpf(1))**3 * sec(1), 1e-20)
# checkpoint-11-5-structure
D(atan, lambda t: 1 / (1 + t**2), *LINE)
D(lambda t: ln(1 + t**2) / 2, lambda t: t / (1 + t**2), *LINE)
D(lambda t: t - atan(t), lambda t: t**2 / (1 + t**2), *LINE)
D(lambda t: t**2 / 2 - ln(1 + t**2) / 2, lambda t: t**3 / (1 + t**2), *LINE)
# checkpoint-11-5-sub-before-parts
D(lambda t: t * sin(3 * t) / 3 + cos(3 * t) / 9, lambda t: t * cos(3 * t), *LINE)
D(lambda t: sin(t**2) / 2, lambda t: t * cos(t**2), *LINE)
D(lambda t: sin(t**3) / 3, lambda t: t**2 * cos(t**3), *LINE)
D(lambda t: ln(t)**2 / 2, lambda t: ln(t) / t, *POS)
# checkpoint-11-5-algebra
D(lambda t: 2 * t**mpf(2.5) / 5 + 6 * sqrt(t), lambda t: (t**2 + 3) / sqrt(t), *POS)
D(lambda t: tan(t) - sec(t), lambda t: 1 / (1 + sin(t)), -1.2, 0.3, 1.4)
# checkpoint-11-5-two-methods
assert near(I(lambda t: exp(sqrt(t)), 0, 1), 2, 1e-10) and near(e, 2.72, 0.005)
# aside-11-5-always-pi-over-four
for n in (1, sqrt(2), 7):
    g = lambda t, n=n: cos(t)**n / (cos(t)**n + sin(t)**n)
    assert near(I(g, 0, pi / 4, pi / 2), pi / 4, 1e-10)
assert near(I(lambda t: sqrt(9 - t) / (sqrt(9 - t) + sqrt(t + 3)), 2, 4), 1, 1e-15)
# checkpoint-11-5-definite-information
assert near(I(lambda t: t**5 * exp(t**2) + sqrt(1 - t**2), -1, 0, 1), pi / 2, 1e-10)
# checkpoint-11-5-no-elementary
G = lambda t: sqrt(pi) / 2 * erf(t)
D(lambda t: G(3 * t), lambda t: 3 * exp(-9 * t**2), -0.5, 0.2, 0.6)
assert near(G(1), 0.7468, 5e-5) and near(G(2), 0.8821, 5e-5) and near(G(2) - G(1), 0.1353, 5e-5)
# aside-11-5-counting-primes
N = 10**6
sieve = bytearray([1]) * (N + 1)
sieve[0] = sieve[1] = 0
for i in range(2, 1001):
    if sieve[i]:
        sieve[i * i::i] = bytearray(len(range(i * i, N + 1, i)))
assert sum(sieve) == 78498
Li = I(lambda t: 1 / ln(t), 2, 10, 100, 1000, 10**4, 10**5, N)
assert round(Li) == 78627 and 78627 - 78498 == 129
assert round(N / ln(N)) == 72382 and near(N / ln(N) / 78498, 0.92, 0.005) and round(N / ln(N)**2) == 5239
rest = I(lambda t: 1 / ln(t)**2, 2, 10, 100, 1000, 10**4, 10**5, N)
assert near(Li, N / ln(N) - 2 / ln(2) + rest, 1e-6) and rest < Li

# ---------------------------------------------------------------- 11.6
# examples
D(lambda t: sin(t**2) / 2, lambda t: t * cos(t**2), *LINE)
D(lambda t: exp(2 * t) / 13 * (2 * cos(3 * t) + 3 * sin(3 * t)), lambda t: exp(2 * t) * cos(3 * t), *LINE)
D(lambda t: -ln(abs(cos(t))), tan, -1.1, 0.4, 2.5)
D(lambda t: ln(abs(sec(t))), tan, -1.1, 0.4, 2.5)
D(lambda t: ln(abs((t - 1) / (t + 1))) / 2, lambda t: 1 / (t**2 - 1), -3, 0.5, 4)
D(lambda t: -acos(t), lambda t: 1 / sqrt(1 - t**2), -0.8, 0.1, 0.9)
D(lambda t: ln(abs(t**2 - 1)) / 2, lambda t: t / (t**2 - 1), -3, 0.5, 4)
assert near(I(lambda t: t / (t**2 - 1), 0, 0.5), ln(0.75) / 2, 1e-15) and near(ln(0.75) / 2, -0.144, 0.0005)
D(lambda t: atan((2 * t - 1) / 3) / 6, lambda t: 1 / (9 + (2 * t - 1)**2), *LINE)
D(lambda t: t / 2 * sqrt(25 - 4 * t**2) + mpf(25) / 4 * asin(2 * t / 5), lambda t: sqrt(25 - 4 * t**2), -2.2, 0.4, 2.3)
assert near(I(lambda t: sqrt(25 - 4 * t**2), 0, 2.5), 25 * pi / 8, 1e-10)
# checkpoint-11-6-differentiate-check: correct answer and the three stated wrong derivatives
D(lambda t: t * exp(2 * t) / 2 - exp(2 * t) / 4, lambda t: t * exp(2 * t), *LINE)
D(lambda t: t * exp(2 * t) / 2 - exp(2 * t) / 2, lambda t: t * exp(2 * t) - exp(2 * t) / 2, *LINE)
D(lambda t: t**2 * exp(2 * t) / 2, lambda t: t * exp(2 * t) + t**2 * exp(2 * t), *LINE)
D(lambda t: 2 * t * exp(2 * t) - 4 * exp(2 * t), lambda t: 4 * t * exp(2 * t) - 6 * exp(2 * t), *LINE)
# checkpoint-11-6-look-different
for t in LINE:
    assert near(sin(t)**2 / 2 + cos(t)**2 / 2, 0.5, 1e-15) and near(sin(t)**2 / 2 + cos(2 * t) / 4, 0.25, 1e-15)
assert near(I(lambda t: sin(t) * cos(t), 0, pi / 2), 0.5, 1e-15)
# checkpoint-11-6-domain
f = lambda t: ln(t) if t > 0 else ln(-t) + 5
assert f(mpf(1)) == 0 and f(mpf(-1)) == 5 and near(f(e), 1, 1e-20) and near(f(-e), 6, 1e-20)
# ex-11-6-jumping-antiderivative
J = lambda t: 2 / sqrt(3) * atan(tan(t / 2) / sqrt(3))
D(J, lambda t: 1 / (2 + cos(t)), 0.5, 3, 3.5, 6)
v = I(lambda t: 1 / (2 + cos(t)), 0, pi, 2 * pi)
assert near(J(2 * pi) - J(0), 0, 1e-20) and near(v, 2 * pi / sqrt(3), 1e-12) and near(v, 3.63, 0.005)
assert near(J(pi - mpf(10)**-15), pi / sqrt(3), 1e-12) and near(J(pi + mpf(10)**-15), -pi / sqrt(3), 1e-12)
assert near(2 * pi / 3, 2.09, 0.005) and near(2 * pi, 6.28, 0.005)
# checkpoint-11-6-continuous-formula
K = lambda t: -atan(1 / t)
D(K, lambda t: 1 / (1 + t**2), *LINE)
assert near(K(mpf(1)) - K(mpf(-1)), -pi / 2, 1e-20) and near(I(lambda t: 1 / (1 + t**2), -1, 1), pi / 2, 1e-15)
# checkpoint-11-6-table-match
D(lambda t: atan((2 * t + 3) / 4) / 8, lambda t: 1 / (4 * t**2 + 12 * t + 25), *LINE)
# aside-11-6-liouville: R = -1/2 solves R' - 2xR = x
R = sp.Rational(-1, 2)
assert sp.simplify(sp.diff(R, x) - 2 * x * R - x) == 0
# checkpoint-11-6-special-function
assert near(si(pi), 1.852, 0.0005) and near(si(2 * pi), 1.418, 0.0005) and near(si(2 * pi) - si(pi), -0.434, 0.0005)
# checkpoint-11-6-erf-value, and the value of the integral from 0 to 1
assert near(erf(1), 0.8427, 5e-5)
assert near(I(lambda t: exp(-t**2 / 4), 0, 2), sqrt(pi) * erf(1), 1e-15) and near(sqrt(pi) * erf(1), 1.494, 0.0005)
assert near(2 * exp(-1), 0.74, 0.005) and near(I(lambda t: exp(-t**2), 0, 1), 0.7468, 5e-5)

# ---------------------------------------------------------------- 11.7
# opening integrals and checkpoint-11-7-infinite-interval
assert near(I(lambda t: t**-2, 1, 100), 0.99, 1e-10)
assert near(exp(10), 22026, 0.5) and near(exp(20), 4.85e8, 5e5)
# area pi under 1/(1+x^2)
assert near(I(lambda t: 1 / (1 + t**2), -inf, 0, inf), pi, 1e-15)
# ex-11-7-escape-velocity
v = sqrt(2 * 9.8 * 6.37e6)
assert near(v, 1.12e4, 50) and near(sqrt(2 * 1.62 * 1.74e6), 2.4e3, 50)
# checkpoint-11-7-spot-improper
assert sp.factor(x**2 - 4 * x + 3) == (x - 1) * (x - 3) and near(sqrt(5), 2.24, 0.005)
assert sp.discriminant(x**2 - x + 1, x) == -3
# ex 2: spike inside the interval
assert near(2 * I(lambda t: 1 / sqrt(t), 0, 1), 4, 1e-8)
# checkpoint-11-7-singularity
D(lambda t: -2 * sqrt(4 - t), lambda t: 1 / sqrt(4 - t), 0, 2, 3.9)
D(lambda t: -ln(4 - t), lambda t: 1 / (4 - t), 0, 2, 3.9)
assert near(-2 * sqrt(mpf(0)) + 2 * sqrt(4), 4, 1e-20)
# checkpoint-11-7-converge-versus-antiderivative
D(sin, cos, *LINE)
# exponential examples
assert near(1 - exp(-10), 0.99995, 1e-5)
D(lambda t: -t * exp(-t) - exp(-t), lambda t: t * exp(-t), *LINE)
# aside-11-7-factorials
for n, val in enumerate((1, 1, 2, 6, 24)):
    assert near(I(lambda t: t**n * exp(-t), 0, 10, 40, inf), val, 1e-12)
assert near(I(lambda s: 2 * s**2 * exp(-s**2), 0, 3, inf), sqrt(pi) / 2, 1e-12) and near(sqrt(pi) / 2, 0.886, 0.0005)
# convergence and a tail estimate
assert near(exp(-1), 0.37, 0.005) and near(exp(-16) / 4, 3e-8, 2e-9)
assert near(I(lambda t: exp(-t**2), 1, 4), 0.1394, 5e-5)
assert I(lambda t: exp(-t**2), 4, 6, inf) < exp(-16) / 4 < 5e-8
# checkpoint-11-7-comparison
for t in (1, 1.5, 4, 100):
    assert 1 / (t + sqrt(t)) <= 1 / mpf(t) and 1 / (t + sqrt(t)) >= 1 / (2 * mpf(t))
# aside-11-7-painted-horn
assert near(I(lambda t: pi / t**2, 1, 10, inf), pi, 1e-12)
assert all(sqrt(1 + t**-4) >= 1 for t in POS)
# rational tails: limits 3 and 2
assert sp.limit(x * (3 * x**2 + 1) / (x**3 + 5), x, sp.oo) == 3
assert sp.limit(x**2 * (2 * x + 1) / (x**3 + 4), x, sp.oo) == 2
# p-integrals and the reflection identity
q = sp.symbols("q", positive=True)
assert sp.simplify(1 + 1 / (1 / q - 1) - 1 / (1 - q)) == 0
D(lambda t: ln(ln(t)), lambda t: 1 / (t * ln(t)), 3, 10, 50)
D(lambda t: -2 / sqrt(t), lambda t: t**mpf(-1.5), 2, 9)
assert near(2 / sqrt(mpf(2)), sqrt(2), 1e-20)
D(lambda t: -3 * t**(-mpf(1) / 3), lambda t: t**(-mpf(4) / 3), 0.1, 0.8)
assert I(lambda t: 1 / (t**2 + sqrt(t)), 1, 10, inf) < 1
# checkpoint-11-7-both-ends
D(lambda t: 2 * atan(sqrt(t)), lambda t: 1 / (sqrt(t) * (1 + t)), *POS)
for t in (0.1, 0.9):
    assert 1 / (sqrt(t) * (1 + t)) <= t**-0.5
for t in (1.1, 30):
    assert 1 / (sqrt(t) * (1 + t)) <= t**-1.5
# exr-conditional-improper: the parts formula and the lobe bound
T = mpf(20)
assert near(I(lambda t: cos(t) / t, 1, 5, 10, 15, T), sin(T) / T - sin(1) + I(lambda t: sin(t) / t**2, 1, 5, 10, 15, T), 1e-12)
for k in range(1, 6):
    lobe = I(lambda t: abs(cos(t)) / t, k * pi - pi / 3, k * pi + pi / 3)
    assert lobe >= mpf(1) / (3 * (k + 1))
    assert I(lambda t: abs(sin(t)) / t, k * pi + pi / 6, k * pi + 5 * pi / 6) >= mpf(1) / (3 * (k + 1))
assert near((2 * pi / 3) * 0.5 / pi, mpf(1) / 3, 1e-15)

# ---------------------------------------------------------------- 11.8
# checkpoint-11-8-jump-across
assert near(tan(pi) - tan(0), 0, 1e-20) and tan(pi / 2 - mpf(10)**-8) > 1e7
# checkpoint-11-8-cancellation
for h in (mpf("0.1"), mpf("1e-6")):
    assert near((ln(2 * h) - ln(mpf(1))) + (ln(mpf(1)) - ln(h)), ln(2), 1e-15)
assert near(ln(2), 0.69, 0.005)
# wrong-domain example
D(lambda t: ln(1 - t**2) / 2, lambda t: t / (t**2 - 1), -0.8, 0.3, 0.9)
# checkpoint-11-8-cas-domain
D(lambda t: ln(5 - t), lambda t: 1 / (t - 5), -3, 0, 4.5)
D(lambda t: -ln(5 - t), lambda t: 1 / (5 - t), -3, 0, 4.5)
D(lambda t: 1 / (t - 5), lambda t: -1 / (t - 5)**2, -3, 0, 4.5)
assert near(I(lambda t: 1 / (t - 5), 0, 4), -ln(5), 1e-15) and near(-ln(5), -1.61, 0.005)
# branch example: the wrong formula has derivative (x^2+4)/(x sqrt(x^2-4)) for x < -2
Fp = lambda t: sqrt(t**2 - 4) - 2 * acos(2 / t)
Fm = lambda t: sqrt(t**2 - 4) + 2 * acos(2 / t)
root = lambda t: sqrt(t**2 - 4) / t
D(Fp, lambda t: (t**2 + 4) / (t * sqrt(t**2 - 4)), -2.5, -4, -9)
D(Fm, root, -2.5, -4, -9)
D(Fp, root, 2.5, 4, 9)
for th in (1.8, 2.5, 3.0):
    assert 2 * sec(th) <= -2 and near(sqrt((2 * sec(th))**2 - 4), -2 * tan(th), 1e-12)
# checkpoint-11-8-triangle-range
L, U = mpf(-4), -2 * sqrt(2)
val = 2 - 2 * sqrt(3) + pi / 6
assert near(I(root, L, U), val, 1e-15) and near(Fm(U) - Fm(L), val, 1e-15) and near(val, -0.94, 0.005)
assert near(Fm(U), 2 + 3 * pi / 2, 1e-15) and near(Fm(L), 2 * sqrt(3) + 4 * pi / 3, 1e-15)
assert near(I(root, -U, -L), -val, 1e-15) and near(Fp(-L) - Fp(-U), -val, 1e-15)
wrong = Fp(U) - Fp(L)
assert near(wrong, 2 - 2 * sqrt(3) - pi / 6, 1e-15) and near(wrong, -1.99, 0.005)

# ---------------------------------------------------------------- 11.9
# checkpoint-11-9-read-integrand
D(lambda t: t * exp(t) - exp(t), lambda t: t * exp(t), *LINE)
D(lambda t: ln(abs((t - 1) / (t + 1))) / 2, lambda t: 1 / (t**2 - 1), -3, 0.5, 4)
# checkpoint-11-9-improper-first
h = lambda t: 1 / (sqrt(t) * (t - 4)**2)
assert near(h(mpf(10)**-12) * sqrt(mpf(10)**-12), mpf(1) / 16, 1e-10)
assert near(h(4 + mpf(10)**-8) * mpf(10)**-16, 0.5, 1e-7) and near(h(mpf(10)**10) * mpf(10)**25, 1, 1e-8)
# aside-11-9-bell-curve-area
assert near(I(lambda r: 2 * pi * r * exp(-r**2), 0, 3, inf), pi, 1e-15)
D(lambda r: -pi * exp(-r**2), lambda r: 2 * pi * r * exp(-r**2), *LINE)
bell = I(lambda t: exp(-t**2), -inf, 0, inf)
assert near(bell**2, pi, 1e-12) and near(bell, 1.772, 0.0005)
assert near(exp(-0.36), 0.6977, 5e-5)  # height of the cut at distance 0.6 in the figure
# checkpoint-11-9-elementary-versus-meaning
assert near(I(lambda t: t * exp(-t**2), 0, 2), (1 - exp(-4)) / 2, 1e-15) and near((1 - exp(-4)) / 2, 0.4908, 5e-5)
assert near(erf(2), 0.9953, 5e-5) and near(sqrt(pi) / 2 * erf(2), 0.8821, 5e-5)
assert 2 * (10 + 14) == 48 and 2 * (14 + 15) == 58 and (48 + 58) / 2 == 53

print("ch11: all checks passed")
