"""Checks for the numbers, tables, bounds, and answers in Chapter 12.

Run from the project root: python qa/audit-2026-12-22/checks/ch12.py
"""
import html
import math
import re
from fractions import Fraction as F
from pathlib import Path

import mpmath as mp
import sympy as sp

mp.mp.dps = 40
CH = Path("source/chapters/ch12-numerical-integration-error-and-computation/sections")
x, t, h, a, u = sp.symbols("x t h a u", real=True)
e, pi, sqrt, sin, cos, exp, log = math.e, math.pi, math.sqrt, math.sin, math.cos, math.exp, math.log


def near(value, claim, tol):
    assert abs(float(value) - float(claim)) <= tol, (float(value), claim)


def rounds(value, claim):
    """claim is a decimal string; value must round to it."""
    digits = len(claim.split(".")[1]) if "." in claim else 0
    assert abs(float(value) - float(claim)) <= 0.5000001 * 10 ** (-digits), (float(value), claim)


def mid(f, p, q, n):
    d = (q - p) / n
    return d * math.fsum(f(p + (i + 0.5) * d) for i in range(n))


def trap(f, p, q, n):
    d = (q - p) / n
    return d * math.fsum([f(p) / 2, f(q) / 2] + [f(p + i * d) for i in range(1, n)])


def simp(f, p, q, n):
    assert n % 2 == 0
    d = (q - p) / n
    return d / 3 * math.fsum((1 if i in (0, n) else 4 if i % 2 else 2) * f(p + i * d) for i in range(n + 1))


gauss = lambda z: exp(-z * z)
I = float(mp.quad(lambda z: mp.exp(-z * z), [0, 1]))

# ---------------------------------------------------------------- Section 12.1
# ex-12-1-work-from-force-readings
W = [4.0, 4.8, 6.1, 7.9, 10.0]
near(0.5 * sum(W[:-1]), 11.4, 1e-12); near(0.5 * sum(W[1:]), 14.4, 1e-12)
near((11.4 + 14.4) / 2, 12.9, 1e-12); near((14.4 - 11.4) / 2, 1.5, 1e-12)
# aside-12-1-weighing-integrals
near(50 * 0.0960 / 0.400, 12.0, 1e-12); near(0.02 * 15 / 12, 0.025, 1e-12)
# checkpoint-12-1-data-instead-of-formulas
near(2 * (3.0 + 3.6 + 4.4), 22, 1e-12); near(2 * (3.6 + 4.4 + 5.0), 26, 1e-12)
# value of the Gaussian integral; checkpoint-12-1-trap-the-area
rounds(I, "0.746824"); rounds(I, "0.7468241328")
rounds(gauss(0.5), "0.7788"); rounds(gauss(1), "0.3679")
rounds(0.5 * (1 + 0.7788), "0.8894"); near(0.5 * (0.7788 + 0.3679), 0.5733, 6e-5); assert 0.5733 <= 0.5 * (gauss(0.5) + gauss(1))
near((0.8894 + 0.5733) / 2, 0.7314, 6e-5); rounds(I - 0.7314, "0.015");
assert max(0.8894 - 0.7314, 0.7314 - 0.5733) < 0.16
# checkpoint-12-1-easy-to-evaluate: the wrong antiderivative leaves an extra term
assert sp.simplify(sp.diff(-sp.exp(-x**2) / (2 * x), x) - sp.exp(-x**2) - sp.exp(-x**2) / (2 * x**2)) == 0
# checkpoint-12-1-speed-versus-accuracy
def spike(z):
    return 1 + max(F(0), 100 - abs(z - F(55, 100)) * 100 / F(5, 1000))
assert spike(F(55, 100)) == 101 and 1 + F(1, 2) * F(1, 100) * 100 == F(3, 2)
assert sum(spike(F(i, 10)) for i in range(10)) / 10 == 1
assert sum(spike(F(i, 20)) for i in range(20)) / 20 == 6
assert F(6) - F(3, 2) == 9 * (F(3, 2) - 1)
# absolute and relative error remarks; checkpoint-12-1-error-statement
near(0.01 / 0.02, 0.5, 1e-12); near(0.01 / 10000, 1e-6, 1e-15)
near(0.03 / 2.50, 0.012, 1e-12); near(0.03 / 0.05, 0.6, 1e-12)
# tab-sec-12-1-why-approximate-integrals-2; checkpoint-12-1-agreement-as-evidence
for n, c in ((4, "0.748747"), (8, "0.747304"), (16, "0.746944"), (32, "0.746854")):
    rounds(mid(gauss, 0, 1, n), c)
near(0.746944 - 0.746854, 0.00009, 1e-9); rounds(mid(gauss, 0, 1, 32) - I, "0.00003")

# ---------------------------------------------------------------- Section 12.2
# ex 2x+1; checkpoint-12-2-midpoint-geometry
assert mid(lambda z: 2 * z + 1, 0, 4, 1) == 20 == sp.integrate(2 * x + 1, (x, 0, 4))
assert (2 * 1, 2 * 9, 2 * 4) == (2, 18, 8) and sp.integrate(x**2, (x, 1, 3)) == sp.Rational(26, 3)
rounds(26 / 3 - 2, "6.67"); rounds(18 - 26 / 3, "9.33"); rounds(26 / 3 - 8, "0.67")
assert sp.integrate(3 * x - 1, (x, 1, 3)) == 10 and (2 * 2, 2 * 8, 2 * 5) == (4, 16, 10)
# checkpoint-12-2-trapezoid-geometry
assert F(3, 2) * (3 + 7) == 15 and F(7 - 3, 3) == F(4, 3)
# ex-12-2-pond-area
assert 20 * (34 + 42 + 30) == 2120 and 80 * 42 == 3360 and 2120 * 1.5 == 3180
rounds(2120 / 3360, "0.63")
# checkpoint-12-2-missing-half-weights
assert 0.5 * (2 + 3 + 5 + 4 + 6) == 10 and 0.5 * (1 + 3 + 5 + 4 + 3) == 8
# table and approximations for n = 4
for z, c in ((0.125, "0.984496"), (0.375, "0.868815"), (0.625, "0.676634"), (0.875, "0.465043"),
             (0.25, "0.939413"), (0.5, "0.778801"), (0.75, "0.569783"), (1, "0.367879")):
    rounds(gauss(z), c)
rounds(mid(gauss, 0, 1, 4), "0.748747"); rounds(trap(gauss, 0, 1, 4), "0.742984")
rounds(mid(gauss, 0, 1, 4) - I, "0.0019"); rounds(I - trap(gauss, 0, 1, 4), "0.0038")
# examples x^2 and 1-x^2
assert (F(1, 2), F(1, 4)) == (trap(lambda z: z * z, 0, 1, 1), mid(lambda z: z * z, 0, 1, 1))
assert mid(lambda z: 1 - z * z, 0, 1, 1) == 0.75 and trap(lambda z: 1 - z * z, 0, 1, 1) == 0.5
# second derivative of the Gaussian, its bound 2 on [0,1], inflection at 1/sqrt 2
f2 = sp.diff(sp.exp(-x**2), x, 2)
assert sp.simplify(f2 - (4 * x**2 - 2) * sp.exp(-x**2)) == 0
assert max(abs((4 * z * z - 2) * gauss(z)) for z in (i / 2000 for i in range(2001))) <= 2
# checkpoint-12-2-concavity-error
T2, M2 = F(1, 2) * (F(1, 2) + F(2, 3) + F(1, 4)), F(1, 2) * (F(4, 5) + F(4, 7))
rounds(T2, "0.7083"); rounds(M2, "0.6857"); assert 0.6857 < log(2) < 0.7084 and M2 < log(2) < T2
rounds(T2 - M2, "0.023")
# aside-12-2-trapezoids-and-factorials
near(e * sqrt(10) * (10 / e) ** 10, 3902561, 1); near(sqrt(20 * pi) * (10 / e) ** 10, 3598696, 1)
assert math.factorial(10) == 3628800 and 3902561 / 3628800 < 1.08 and 3598696 / 3628800 > 0.99
near(trap(log, 1, 10, 9), log(math.factorial(10)) - log(10) / 2, 1e-12)
rounds(e, "2.718"); rounds(sqrt(2 * pi), "2.507")
# checkpoint-12-2-shrink-the-bound
near(0.02 / 4, 0.005, 1e-15); near(0.02 / 16, 0.00125, 1e-15); near(0.02 / 100, 0.0002, 1e-15)
# idea of the proof
c0, d0 = sp.symbols("c0 d0", positive=True)
assert sp.simplify(sp.integrate((x - c0) * (d0 - x), (x, c0, d0)) - (d0 - c0) ** 3 / 6) == 0
assert sp.simplify(sp.integrate((x - (c0 + d0) / 2) ** 2, (x, c0, d0)) - (d0 - c0) ** 3 / 12) == 0
# n = 13 and n = 19 for error 0.0005
assert 1 / (12 * 13**2) < 0.0005 < 1 / (12 * 12**2) and 1 / (6 * 19**2) < 0.0005 < 1 / (6 * 18**2)
rounds(sqrt(2000 / 12), "12.91"); rounds(mid(gauss, 0, 1, 13), "0.747006")
near(mid(gauss, 0, 1, 13) - I, 0.0002, 5e-5)
# aside-12-2-periodic-functions
P = 2 * pi * float(mp.besseli(0, 1)); rounds(P, "7.9549265")
per = lambda z: exp(cos(z))
rounds(pi / 2 * (e + 1 + 1 / e + 1), "7.98932"); near(trap(per, 0, 2 * pi, 4), 7.98932, 5e-6)
rounds(abs(trap(per, 0, 2 * pi, 4) - P), "0.034"); near(abs(trap(per, 0, 2 * pi, 8) - P), 1.3e-6, 5e-8)
P40 = 2 * mp.pi * mp.besseli(0, 1)
T12 = 2 * mp.pi / 12 * mp.fsum(mp.exp(mp.cos(2 * mp.pi * j / 12)) for j in range(12))
assert abs(T12 - P40) < 1e-11
for k, s4 in ((1, 0), (2, 0), (3, 0), (4, 4)):
    near(sum(cos(k * j * pi / 2) for j in range(4)), s4, 1e-12)
# checkpoint-12-2-error-bound-hypotheses
near(0.25 * 27 / (12 * 36), 0.0156, 5e-5); near(14 / 3 - trap(sqrt, 1, 4, 6), 0.0052, 5e-5)
assert sp.integrate(sp.sqrt(x), (x, 1, 4)) == sp.Rational(14, 3)
rounds(trap(sqrt, 0, 1, 4), "0.6433"); rounds(2 / 3 - trap(sqrt, 0, 1, 4), "0.0234")

# ---------------------------------------------------------------- Section 12.3
# derivation of the weights; checkpoint-12-3-weights-by-testing
y0, y1, y2 = sp.symbols("y0 y1 y2")
quad = (y0 + y2 - 2 * y1) / 2 * u**2 + (y2 - y0) / 2 * u + y1
assert sp.simplify(sp.integrate(quad, (u, -1, 1)) - (y0 + 4 * y1 + y2) / 3) == 0
al, be = sp.symbols("al be")
assert sp.solve([2 * al + be - 2, 2 * al - sp.Rational(2, 3)], [al, be]) == {al: sp.Rational(1, 3), be: sp.Rational(4, 3)}
# x^2 on [0,2]
assert F(2, 6) * (0 + 4 + 4) == F(8, 3)
# aside-12-3-kepler-barrels
assert F(90, 6) * (900 + 4 * 1225 + 900) == 100500; near(100500 * pi, 315700, 50)
yy = sp.symbols("yy")
barrel = sp.integrate((35 - 5 * (yy / 45) ** 2) ** 2, (yy, -45, 45))
assert barrel == 100200; rounds(100 * (100500 / 100200 - 1), "0.3")
r = sp.symbols("r", positive=True)
assert sp.simplify(2 * r / 6 * 4 * sp.pi * r**2 - sp.Rational(4, 3) * sp.pi * r**3) == 0
# checkpoint-12-3-egyptian-frustum
assert F(6, 6) * (16 + 4 * 9 + 4) == 56 == sp.integrate((4 - x / 3) ** 2, (x, 0, 6))
# checkpoint-12-3-quadratic-on-pairs
near(0.5 / 3 * (2 + 4 * 5 + 2 * 6 + 4 * 4 + 2 * 3 + 4 * 5 + 8), 14, 1e-12); near(14 + 0.25 * 18, 18.5, 1e-12)
# Simpson with n = 4 for the Gaussian; three-rule table
near(1.000000 + 3.757652 + 1.557602 + 2.279132 + 0.367879, 8.962265, 1e-9)
rounds(0.25 / 3 * 8.962265, "0.746855"); rounds(simp(gauss, 0, 1, 4), "0.746855")
near(simp(gauss, 0, 1, 4) - I, 0.00003, 5e-6)
# checkpoint-12-3-simpson-from-t-and-m
rounds((0.742984 + 2 * 0.748747) / 3, "0.746826"); near(simp(gauss, 0, 1, 8) - I, 0.000002, 5e-7)
near((trap(gauss, 0, 1, 4) + 2 * mid(gauss, 0, 1, 4)) / 3, simp(gauss, 0, 1, 8), 1e-14)
# checkpoint-12-3-exact-for-cubics
assert F(1, 3) * (0 + 4 + 8) == 4 and F(1, 3) * (0 + 4 + 16) - F(32, 5) == F(4, 15); rounds(4 / 15, "0.267")
# checkpoint-12-3-fourth-derivative
near(3.2e-5 / 16, 2e-6, 1e-15); near(3.2e-5 / 4, 8e-6, 1e-15)
# fourth derivative of the Gaussian and its bound 12
f4 = sp.diff(sp.exp(-x**2), x, 4)
assert sp.simplify(f4 - (16 * x**4 - 48 * x**2 + 12) * sp.exp(-x**2)) == 0
g = lambda z: (16 * z * z - 48 * z + 12) * exp(-z)
assert sp.expand(sp.simplify(sp.diff((16 * t**2 - 48 * t + 12) * sp.exp(-t), t) * sp.exp(t)) - (-16 * t**2 + 80 * t - 60)) == 0
rounds((80 - sqrt(2560)) / 32, "0.92"); rounds(g(0.92), "-7.42"); rounds(g(1), "-7.36"); assert g(0) == 12
near((2000 / 15) ** 0.25, 3.40, 0.005); rounds(1 / (15 * 256), "0.00026")
# checkpoint-12-3-hypotheses-still-matter
rounds(simp(gauss, 0, 1, 4), "0.74685538"); rounds(simp(gauss, 0, 1, 8), "0.74682612")
E4, E8 = 0.74685538 - 0.74682413, 0.74682612 - 0.74682413
near(E4, 3.13e-5, 5.1e-8); near(E8, 1.99e-6, 5.1e-9); rounds(E4 / E8, "15.7")
rounds(2 / 3 - 0.656526, "0.01014"); rounds(2 / 3 - 0.663079, "0.00359"); rounds((2 / 3 - 0.656526) / (2 / 3 - 0.663079), "2.8")

# ---------------------------------------------------------------- Section 12.4
# checkpoint-12-4-three-differences
near(1.9 - 1.2, 0.7, 1e-12); near(2.3 - 1.9, 0.4, 1e-12); near((2.3 - 1.2) / 2, 0.55, 1e-12); near((0.7 + 0.4) / 2, 0.55, 1e-12)
# slopes of e^x with h = 0.1
fw, bw, ce = (exp(0.1) - 1) / 0.1, (1 - exp(-0.1)) / 0.1, (exp(0.1) - exp(-0.1)) / 0.2
rounds(fw, "1.051709"); rounds(bw, "0.951626"); rounds(ce, "1.001668")
rounds(fw - 1, "0.051709"); rounds(1 - bw, "0.048374"); rounds(ce - 1, "0.001668"); rounds(0.01 / 6, "0.001667")
# checkpoint-12-4-truncation-error
assert sp.expand(((2 + h) ** 3 - 8) / h - 12 - (6 * h + h**2)).equals(0)
assert sp.simplify(((2 + h) ** 3 - (2 - h) ** 3) / (2 * h) - 12 - h**2) == 0
for hh, f_err, c_err in ((F(1, 10), 0.61, 0.01), (F(1, 20), 0.3025, 0.0025)):
    near(6 * hh + hh**2, f_err, 1e-12); near(hh**2, c_err, 1e-12)
# floating-point experiment, in IEEE double precision
for k, val, err in ((1, "1.0517091808", 5.17e-2), (4, "1.0000500017", 5.00e-5), (8, "0.9999999939", 6.08e-9),
                    (10, "1.0000000827", 8.27e-8), (12, "1.0000889006", 8.89e-5)):
    q = (exp(10.0**-k) - 1) / 10.0**-k
    rounds(q, val); near(abs(q - 1), err, 0.006 * err)
# ex-12-4-best-step
eta = 1.1e-16
near(2 * sqrt(eta), 2.1e-8, 5e-10); near(2 * sqrt(eta) / 2 + 2 * eta / (2 * sqrt(eta)), 2 * sqrt(eta), 1e-20)
hs = (3 * eta) ** (1 / 3); near(hs, 6.9e-6, 5e-8); near(hs**2 / 6 + eta / hs, hs**2 / 2, 1e-18); near(hs**2 / 2, 2.4e-11, 5e-13)
assert abs((exp(hs) - exp(-hs)) / (2 * hs) - 1) < 2.4e-11
# checkpoint-12-4-smaller-h-not-always-better
E = lambda z: z * z + 0.005 / z
rounds(E(0.5), "0.26"); rounds(E(0.1), "0.06"); rounds(E(0.01), "0.50")
hb = 0.0025 ** (1 / 3); rounds(hb, "0.136"); rounds(E(hb), "0.055"); rounds(hb**2, "0.018"); rounds(0.005 / hb, "0.037")
# position data; checkpoint-12-4-speed-at-the-last-reading
S = [0.0, 1.8, 7.9, 18.2, 32.1]
near((S[3] - S[1]) / 2, 8.2, 1e-12); near(S[1] - S[0], 1.8, 1e-12); near(S[4] - S[3], 13.9, 1e-12)
near((S[4] - S[2]) / 2, 12.1, 1e-12); rounds(S[4] / 4, "8.0")
# aside-12-4-edge-detection
px = [52, 50, 53, 51, 60, 140, 182, 181, 183, 180]
dif = [(px[i + 1] - px[i - 1]) / 2 for i in range(1, 9)]
assert dif == [0.5, 0.5, 3.5, 44.5, 61, 20.5, 0.5, -0.5]
assert [i + 1 for i in range(1, 9) if abs(dif[i - 1]) > 30] == [5, 6]
# checkpoint-12-4-number-is-not-a-derivative
kink = lambda z: z + abs(z)
for hh in (F(1, 10), F(1, 100), F(1, 1000)):
    assert (kink(hh) / hh, -kink(-hh) / hh, (kink(hh) - kink(-hh)) / (2 * hh)) == (2, 0, 1)

# ---------------------------------------------------------------- Section 12.5
# Newton table for sqrt 2, using the averaging form printed in the text
z, prev, rows = 1.5, None, []
for n in range(5):
    rows.append((z, abs(z * z - 2), None if prev is None else abs(z - prev)))
    prev, z = z, 0.5 * (z + 2 / z)
want = [("1.500000000", 2.500000e-1, None), ("1.416666667", 6.944444e-3, 8.333333e-2),
        ("1.414215686", 6.007305e-6, 2.450980e-3), ("1.414213562", 4.510614e-12, 2.123900e-6),
        ("1.414213562", 4.440892e-16, 1.594946e-12)]
for (v, res, st), (cv, cr, cs) in zip(rows, want):
    rounds(v, cv); near(res, cr, 6e-7 * cr); assert (st is None) == (cs is None)
    if cs:
        near(st, cs, 6e-7 * cs)
# example with slope 10^-8
near(1e-8 * (0 - 1e6), -1e-2, 1e-15)
# checkpoint-12-5-stopping-criteria
near(0.1**10, 1e-10, 1e-22); near(-(1.1 - 1) / 10, -0.01, 1e-12); near(-5 / 2e6, -2.5e-6, 1e-18)
# certifying sqrt 2
x3 = mp.mpf("1.4142135623746899")
assert abs(x3**2 - 2) < 4.52e-12; near(x3 - mp.sqrt(2), 1.59e-12, 6e-15)
# ex-12-5-floating-ball
fb, dfb = (lambda z: 3 * z**2 - z**3 - 2.4), (lambda z: 6 * z - 3 * z * z)
near(fb(1.2), 0.192, 1e-12); near(dfb(1.2), 2.88, 1e-12); near(fb(1), -0.4, 1e-12)
assert sp.integrate(2 * x - x**2, (x, 0, h)).equals(h**2 - h**3 / 3)
assert sp.expand(3 * (h**2 - h**3 / 3 - sp.Rational(6, 10) * sp.Rational(4, 3)) - (3 * h**2 - h**3 - sp.Rational(12, 5))) == 0
z = 1.0
for cv, cr, cb in (("1.000000", 4.0e-1, 1.4e-1), ("1.133333", 2.4e-3, 8.3e-4), ("1.134138", 2.6e-7, 9.1e-8)):
    rounds(z, cv); near(abs(fb(z)), cr, 0.03 * cr); assert 0.95 * cb < abs(fb(z)) / 2.88 <= cb
    z -= fb(z) / dfb(z)
rounds(10 * z, "11.34")
# checkpoint-12-5-residual-error-bound
near(0.68**3 + 0.68 - 1, -0.005568, 1e-12); near(3 * 0.36 + 1, 2.08, 1e-12); rounds(0.005568 / 2.08, "0.0027")
root = float(mp.findroot(lambda z: z**3 + z - 1, 0.68)); rounds(root, "0.68233"); rounds(root - 0.68, "0.0023")
# double root table and multiplicity factor
z = 2.0
for cv in ("2.000000", "1.500000", "1.250000", "1.125000", "1.062500"):
    rounds(z, cv); z = (z + 1) / 2
near(10 * math.log10(2), 3, 0.02)
# checkpoint-12-5-simple-versus-multiple
for k, c in enumerate(("0.3000", "0.2000", "0.1333", "0.0889")):
    rounds(0.3 * (2 / 3) ** k, c)
rounds(log(1000) / log(1.5), "17.04"); assert (2 / 3) ** 18 < 1e-3 < (2 / 3) ** 17
# checkpoint-12-5-modified-step
ff = (x - 1) ** 2 * (x + 2)
assert sp.expand(sp.diff(ff, x) - 3 * (x - 1) * (x + 1)) == 0
q = ff.subs(x, 1.5) / sp.diff(ff, x).subs(x, 1.5)
near(ff.subs(x, 1.5), 0.875, 1e-12); near(sp.diff(ff, x).subs(x, 1.5), 3.75, 1e-12)
rounds(q, "0.2333"); rounds(1.5 - q, "1.2667"); rounds(1.5 - 2 * q, "1.0333")
# checkpoint-12-5-iteration-can-misbehave
Na = lambda z: z - (1 + z * z) * math.atan(z)
rounds(Na(1), "-0.571"); rounds(Na(Na(1)), "0.117"); rounds(Na(2), "-3.54"); rounds(Na(Na(2)), "13.95")
rounds(math.atan(2), "1.107"); rounds(abs(math.atan(Na(2))), "1.295"); rounds(math.atan(Na(Na(2))), "1.499")
# x^2 + 1 from 1.01 and aside-12-5-doubling-angles
N = lambda z: (z - 1 / z) / 2
rounds(N(1.01), "0.0099505"); rounds(1 / N(1.01), "100.4975"); rounds(N(N(1.01)), "-50.2438")
near(N(1 / sqrt(3)), -1 / sqrt(3), 1e-15); near(N(-1 / sqrt(3)), 1 / sqrt(3), 1e-15)
th = mp.acot(mp.mpf("1.01")) / mp.pi; rounds(th, "0.24842")
bits, v, it = "", th, []
z = mp.mpf("1.01")
for _ in range(10):
    v *= 2; bits += str(int(v)); v -= int(v)
    it.append(z); z = N(z)
assert bits == "0011111110" and all((w < 0) == (b == "1") for w, b in zip(it, bits))
for w, c in zip(it, ("1.01", "0.00995", "-50.2", "-25.1", "-12.5")):
    rounds(w, c)
near(1 / math.tan(2 * 0.7), N(1 / math.tan(0.7)), 1e-14)

# ---------------------------------------------------------------- Section 12.6
fpi = lambda z: 4 / (1 + z * z)
# table for pi
for n, m_, t_, s_ in ((4, "3.146801", "3.131176", "3.141569"), (8, "3.142895", "3.138988", "3.141593"),
                      (16, "3.141918", "3.140942", "3.141593"), (32, "3.141674", "3.141430", "3.141593")):
    rounds(mid(fpi, 0, 1, n), m_); rounds(trap(fpi, 0, 1, n), t_); rounds(simp(fpi, 0, 1, n), s_)
# Simpson error factor 64 and the vanishing third derivatives
d3 = sp.diff(4 / (1 + x**2), x, 3); assert d3.subs(x, 0) == 0 == sp.simplify(d3.subs(x, 1))
def simp_mp(n):
    d = mp.mpf(1) / n
    return d / 3 * mp.fsum((1 if i in (0, n) else 4 if i % 2 else 2) * 4 / (1 + (i * d) ** 2) for i in range(n + 1))
Es = [abs(simp_mp(n) - mp.pi) for n in (8, 16, 32, 64)]
assert all(60 < Es[i] / Es[i + 1] < 68 for i in range(3)); near(Es[0], 1.5e-7, 5e-9)
# checkpoint-12-6-compute-compare-explain
rounds(3.141593 - 3.131176, "0.010417"); rounds(3.141593 - 3.138988, "0.002605")
rounds(0.010417 / 0.002605, "4.0"); rounds(0.002605 / 4, "0.00065"); near(3.14159 - 0.00065, 3.14094, 1e-9)
# aside-12-6-random-points: the picture, the error law, the comparison
src = (CH / "sec-12-6-computing-experiments.xml").read_text(encoding="utf-8")
fig = src[src.index("aside-12-6-random-points"):]; fig = fig[:fig.index("</aside>")]
groups = [[tuple(map(float, p)) for p in re.findall(r"\{\(([\d.]+),([\d.]+)\)\}", g_)]
          for g_ in re.findall(r"\\foreach \\p in \{%(.*?)\n  \\fill", fig, re.S)]
assert [len(g_) for g_ in groups] == [77, 23]
assert all(p * p + q_ * q_ < 1 for p, q_ in groups[0]) and all(p * p + q_ * q_ > 1 for p, q_ in groups[1])
rounds(4 * 0.77, "3.08"); pr = pi / 4; rounds(4 * sqrt(pr * (1 - pr)), "1.64")
near((1.64 / 1.5e-7) ** 2, 1.2e14, 5e12); near(9**10, 3.5e9, 5e7)
# table for the normal density; checkpoint-12-6-one-tail
phi = lambda z: exp(-z * z / 2) / sqrt(2 * pi)
for n, c in ((4, "0.683058"), (8, "0.682711"), (16, "0.682691"), (32, "0.682690")):
    rounds(simp(phi, -1, 1, n), c)
rounds(math.erf(1 / sqrt(2)), "0.682689"); rounds((1 - 0.6827) / 2, "0.1587");
near(math.erf(1 / sqrt(2)) / 2, 0.3413, 5e-5); near(0.5 + math.erf(1 / sqrt(2)) / 2, 0.8413, 5e-5)
rounds(phi(0), "0.4")
# smooth and rough table; checkpoint-12-6-five-questions
for n, c, d in ((4, "0.746855", "0.656526"), (8, "0.746826", "0.663079"), (16, "0.746824", "0.665398"), (32, "0.746824", "0.666218")):
    rounds(simp(gauss, 0, 1, n), c); rounds(simp(sqrt, 0, 1, n), d)
near(2 / 3 - 0.666218, 0.00045, 5e-6); near((2 / 3 - 0.666218) / 1e-6, 450, 5)
# checkpoint-12-6-successive-difference
wave = lambda z: sin(8 * pi * z) ** 2
near(trap(wave, 0, 1, 4), 0, 1e-15); near(trap(wave, 0, 1, 8), 0, 1e-15)
for n in (16, 32, 64, 5, 7):
    near(trap(wave, 0, 1, n), 0.5, 1e-12)
assert sp.integrate(sp.sin(8 * sp.pi * x) ** 2, (x, 0, 1)) == sp.Rational(1, 2)
# five test integrals
for fn, val in ((lambda z: 5, 5), (lambda z: z, 0.5)):
    for rule in (mid, trap, simp):
        near(rule(fn, 0, 1, 4), val, 1e-14)
near(simp(lambda z: z**2, 0, 1, 4), 1 / 3, 1e-14); near(simp(lambda z: z**3, 0, 1, 4), 0.25, 1e-14)
# checkpoint-12-6-test-the-implementation
assert 1 + 4 + 2 + 4 + 1 == 12 == 3 * 4 and 1 + 4 + 4 + 4 + 1 == 14; rounds(0.25 / 3 * 5 * 14, "5.8333")

# ---------------------------------------------------------------- Section 12.7
# checkpoint-12-7-replace-then-control-error
assert F(1, 6) * (0 + 4 * F(1, 4) + 1) == F(1, 3)
assert sp.simplify(((3 + h) ** 2 - 9) / h - 6 - h) == 0 and sp.simplify(((3 + h) ** 2 - (3 - h) ** 2) / (2 * h)) == 6
# checkpoint-12-7-number-versus-guarantee
for n, c in ((4, "0.6433"), (16, "0.6636"), (64, "0.6663")):
    rounds(trap(sqrt, 0, 1, n), c)
# checkpoint-12-7-newton-needs-monitoring: run A is consistent with s -> C s^2, run C is the cycle 0, 1
runA = [2e-1, 3e-2, 7e-4, 4e-7]
assert all(0.7 < runA[i + 1] / runA[i] ** 2 < 0.9 for i in range(3))
Nc = lambda z: z - (z**3 - 2 * z + 2) / (3 * z**2 - 2)
assert Nc(F(0)) == 1 and Nc(F(1)) == 0
# checkpoint-12-7-integration-versus-differentiation
near(0.01 * 10, 0.1, 1e-15); near(0.01 / 0.1, 0.1, 1e-15); near(0.01 / 0.01, 1, 1e-15)

# ---------------------------------------------------------------- Richardson and Romberg
# general combination, and exr-romberg with p = 3
A0, cc, pp = sp.symbols("A0 cc pp", positive=True)
assert sp.simplify((2**pp * (A0 + cc * (h / 2) ** pp) - (A0 + cc * h**pp)) / (2**pp - 1) - A0).subs({pp: 3, h: 2}) == 0
# checkpoint-richardson-slope-of-exponential
D = lambda z: math.sinh(z) / z
rounds(D(0.2), "1.0066800"); rounds(D(0.1), "1.0016675"); near(4 * 1.0016675, 4.0066700, 1e-12)
rich = (4 * 1.0016675 - 1.0066800) / 3; rounds(rich, "0.9999967")
near(D(0.1) - 1, 1.7e-3, 5e-5); near(1 - (4 * D(0.1) - D(0.2)) / 3, 3.3e-6, 5e-8); near((D(0.1) - 1) / 3.3373e-6, 500, 1)
# checkpoint-richardson-error-from-two-values
rounds(trap(gauss, 0, 1, 8), "0.745866"); near(0.745866 - 0.742984, 0.002882, 1e-12)
rounds(0.002882 / 3, "0.00096"); rounds(0.002882 / 4, "0.00072"); rounds(0.002882 / 15, "0.00019"); rounds(I - 0.745866, "0.000958")
# aside-richardson-archimedes
p = lambda n: n * sin(pi / n)
near(p(6), 3, 1e-14); rounds(p(12), "3.105829"); rounds(p(24), "3.1326286"); rounds(p(48), "3.1393502"); rounds(p(96), "3.1410320")
rounds((4 * p(12) - p(6)) / 3, "3.14110"); rounds((4 * p(96) - p(48)) / 3, "3.1415925")
rounds(pi - p(96), "0.00056"); rounds(pi - (4 * p(96) - p(48)) / 3, "0.00000012")
R1, R2 = (4 * p(12) - p(6)) / 3, (4 * p(24) - p(12)) / 3; rounds((16 * R2 - R1) / 15, "3.141592")
near((pi - p(1000)) * 1e6, pi**3 / 6, 1e-4)
# Romberg table for x^4 and exr-romberg
def romberg(fn, levels):
    tab = []
    for k in range(levels):
        n = 2**k
        row = [F(1, n) * (F(fn(F(0)) + fn(F(1))) / 2 + sum(fn(F(i, n)) for i in range(1, n)))]
        for j in range(1, k + 1):
            row.append(row[j - 1] + (row[j - 1] - tab[k - 1][j - 1]) / (4**j - 1))
        tab.append(row)
    return tab
R = romberg(lambda z: z**4, 3)
for (k, j), c in {(0, 0): "0.5000000000", (1, 0): "0.2812500000", (1, 1): "0.2083333333", (2, 0): "0.2207031250",
                  (2, 1): "0.2005208333", (2, 2): "0.2000000000"}.items():
    rounds(R[k][j], c)
for n in (1, 2, 4, 8):
    hh = F(1, n)
    assert romberg(lambda z: z**4, 4)[n.bit_length() - 1][0] == F(1, 5) + hh**2 / 3 - hh**4 / 30
    assert romberg(lambda z: z**2, 4)[n.bit_length() - 1][0] == F(1, 3) + hh**2 / 6
R = romberg(lambda z: z**2, 3)
assert R == [[F(1, 2)], [F(3, 8), F(1, 3)], [F(11, 32), F(1, 3), F(1, 3)]] and F(11, 32) == F(34375, 100000)

# ---------------------------------------------------------------- Adaptive quadrature
# checkpoint-adaptive-one-decision
S1 = F(1, 6) * (1 + F(8, 3) + F(1, 2)); S2 = F(1, 12) * (1 + F(16, 5) + F(4, 3) + F(16, 7) + F(1, 2))
assert S1 == F(25, 36); rounds(S1, "0.694444"); rounds(S2, "0.693254")
ind = abs(S2 - S1) / 15; near(ind, 7.9e-5, 5e-7); assert 1e-5 < ind <= 1e-4
Q = S2 + (S2 - S1) / 15; rounds(Q, "0.693175"); near(S2 - log(2), 1.07e-4, 5e-7); near(Q - log(2), 2.7e-5, 5e-7)
near((Q - log(2)) / (S2 - log(2)), 0.25, 0.01)
# bound constant
assert 2 * F(1, 2) ** 5 / 2880 == F(1, 46080) and F(1, 180) / 2**4 == F(1, 2880)
# the printed program: ex-adaptive-pi, the peak, aliasing, and exr-adaptive-safeguards
code = (CH / "sec-additional-adaptive-quadrature.xml").read_text(encoding="utf-8")
ns = {}
exec(html.unescape(re.search(r"<pre>(.*?)</pre>", code, re.S).group(1)), ns)
adaptive = ns["adaptive_simpson"]
val, er, evals, leaves = adaptive(fpi, 0, 1, 1e-8)
assert abs(val - pi) < 1e-11 and evals == 101 and len(leaves) == 25; near(er, 3.3e-9, 5e-11)
val, er, evals, leaves = adaptive(lambda z: exp(-2500 * (z - 0.37) ** 2), 0, 1, 1e-8)
w = [q_ - p_ for p_, q_ in leaves]
assert max(w) == 1 / 4 and min(w) == 1 / 1024
near(val, sqrt(pi) / 100 * (math.erf(50 * 0.63) + math.erf(50 * 0.37)), 1e-9)
alias = lambda z: math.prod((z - j / 16) ** 2 for j in range(17))
assert adaptive(alias, 0, 1, 1e-8)[:2] == (0.0, 0.0) and alias(1 / 32) > 0
for k in range(5):
    near(adaptive(lambda z: z**k, 0, 1, 1e-8)[0], 1 / (k + 1), 1e-14)
for args, kw, msg in (((lambda z: z, 0, 1, 1e-8), dict(max_evals=3), "Evaluation budget"),
                      ((lambda z: z**4, 0, 1, 1e-8), dict(max_depth=0, min_depth=0), "Maximum subdivision depth"),
                      ((lambda z: float("inf"), 0, 1, 1e-8), {}, "Nonfinite function value"),
                      ((lambda z: z, 1.0, 1.0 + 2**-52, 1e-8), {}, "No representable midpoint")):
    try:
        adaptive(*args, **kw)
    except ArithmeticError as err:
        assert msg in str(err), err
    else:
        raise AssertionError(msg)

print("ch12: all checks passed")
