"""Checks for every new number, formula, and answer in Chapter 10.

Run from the project root: python qa/audit-2026-12-22/checks/ch10.py
"""
from fractions import Fraction as F
from math import asin, cos, cosh, e, erf, pi, sin, sinh, sqrt

import mpmath as mp
import sympy as sp

x, y, z, t, u, c, s, a, h, th = sp.symbols("x y z t u c s a h theta", real=True)
r, R, H, L = sp.symbols("r R H L", positive=True)
Q = sp.Rational
I = sp.integrate


def near(value, claim, tol):
    assert abs(float(value) - claim) <= tol, (float(value), claim)


def same(p, q):
    assert sp.simplify(p - q) == 0, (p, q)


def trap(values, step):
    return step * (sum(values) - F(values[0] + values[-1]) / 2)


# --------------------------------------------------------------- Section 10.1
# checkpoint-10-1-top-minus-bottom: height 3 at x=1, area 16/3, shift invariant
assert -1 - (1 - 5) == 3
same(I(-1 - (x**2 - 5), (x, 0, 2)), Q(16, 3))
same(I((-1 + 10) - (x**2 - 5 + 10), (x, 0, 2)), Q(16, 3))
# checkpoint-10-1-picture: 0, 2 sqrt2 - 2, 0, 2
d = sp.cos(x) - sp.sin(x)
same(I(d, (x, 0, sp.pi / 2)), 0)
same(2 * I(d, (x, 0, sp.pi / 4)), 2 * sp.sqrt(2) - 2)
near(2 * sqrt(2) - 2, 0.83, 0.005)
same(I(sp.cos(x) + sp.sin(x), (x, 0, sp.pi / 2)), 2)
# checkpoint-10-1-right-minus-left: 10/3 - (-7/6) = 9/2 = 4/3 + 19/6
assert set(sp.solve(y**2 - y - 2, y)) == {-1, 2}
P = y**2 / 2 + 2 * y - y**3 / 3
assert P.subs(y, 2) == Q(10, 3) and P.subs(y, -1) == Q(-7, 6)
same(I(2 * sp.sqrt(x), (x, 0, 1)), Q(4, 3))
same(I(sp.sqrt(x) - (x - 2), (x, 1, 4)), Q(19, 6))
assert Q(4, 3) + Q(19, 6) == Q(9, 2)
# checkpoint-10-1-halving-line: total 32/3, c = 4^(2/3) = 2.52
same(I(4 - x**2, (x, -2, 2)), Q(32, 3))
near(4 / 3 * (4 ** (2 / 3)) ** 1.5, 16 / 3, 1e-12)
near(4 ** (2 / 3), 2.52, 0.005)
# checkpoint-10-1-data: widths and 530 square meters, 1060 cubic meters
far, close = [20, 31, 35, 29, 22], [20, 14, 11, 17, 22]
w = [p - q for p, q in zip(far, close)]
assert w == [0, 17, 24, 12, 0] and trap(w, 10) == 530 and 2 * 530 == 1060
# aside-10-1-lorenz-curve: 1/3; cumulative shares; area 0.276; G = 0.448
same(2 * I(x - x**2, (x, 0, 1)), Q(1, 3))
share = [31, 83, 141, 226, 519]
assert sum(share) == 1000
cum = [0]
for q in share:
    cum.append(cum[-1] + q)
assert cum == [0, 31, 114, 255, 481, 1000]
area = trap([F(q, 1000) for q in cum], F(1, 5))
near(area, 0.276, 0.0005)
near(2 * (0.5 - float(area)), 0.448, 0.001)

# --------------------------------------------------------------- Section 10.2
# checkpoint-10-2-slice-area: 146 and 228 cubic centimeters
scan = [0, 9, 16, 19, 18, 11, 0]
assert trap(scan, 2) == 146 and 19 * 12 == 228 and 2 * (len(scan) - 1) == 12
# checkpoint-10-2-disk: 16/3, 32/3, 8 pi, 32 pi
same(I(sp.sqrt(x), (x, 0, 4)), Q(16, 3))
same(I(2 * sp.sqrt(x), (x, 0, 4)), Q(32, 3))
same(sp.pi * I(x, (x, 0, 4)), 8 * sp.pi)
same(sp.pi * I(4 * x, (x, 0, 4)), 32 * sp.pi)
# checkpoint-10-2-washer: 500 pi = 1571, 100 pi = 314, factor 5
near(500 * pi, 1571, 0.5)
near(100 * pi, 314, 0.5)
assert (9 - 4) * 100 == 5 * (3 - 2) ** 2 * 100
# checkpoint-10-2-axis-above: 8 pi/15
outer, inner = (2 - x**2) ** 2, (2 - x) ** 2
same(outer - inner, 4 * x - 5 * x**2 + x**4)
same(sp.pi * I(sp.expand(outer - inner), (x, 0, 1)), 8 * sp.pi / 15)
assert 2 - Q(5, 3) + Q(1, 5) == Q(8, 15)
# aside-10-2-tomb-of-archimedes: hemisphere 2/3 pi r^3, sphere is 2/3 of the cylinder
same(I(sp.pi * (r**2 - y**2), (y, 0, r)), Q(2, 3) * sp.pi * r**3)
same(Q(4, 3) * sp.pi * r**3 / (sp.pi * r**2 * 2 * r), Q(2, 3))
# ex-10-2-two-pipes: 16 r^3/3, 144 for r=3, between 4.19 r^3 and 8 r^3
V = I(4 * (r**2 - z**2), (z, -r, r))
same(V, Q(16, 3) * r**3)
assert V.subs(r, 3) == 144
near(4 * pi / 3, 4.19, 0.005)
near(16 / 3, 5.33, 0.005)
# checkpoint-10-2-triangular-slices: 36 sqrt 3 = 62.4; squares give 144
same(sp.sqrt(3) * I(9 - x**2, (x, -3, 3)), 36 * sp.sqrt(3))
near(36 * sqrt(3), 62.4, 0.05)
assert I(4 * (9 - x**2), (x, -3, 3)) == 144
# checkpoint-10-2-slicing-direction: 8 pi + 8 pi = 16 pi
same(sp.pi * I(4 - y, (y, 0, 4)), 8 * sp.pi)
same(sp.pi * I(y, (y, 0, 4)), 8 * sp.pi)

# --------------------------------------------------------------- Section 10.3
# checkpoint-10-3-unwrapped-shell: 40 pi, 40.2 pi, 0.5 percent, middle radius
assert 2 * F(10) * 20 * F(1, 10) == 40 and (F(101, 10) ** 2 - 100) * 20 == F(402, 10)
near(40 * pi, 125.7, 0.05)
near(40.2 * pi, 126.3, 0.05)
near(0.2 / 40.2, 0.005, 0.0001)
D = sp.symbols("D", positive=True)
same(sp.pi * H * ((r + D) ** 2 - r**2), 2 * sp.pi * (r + D / 2) * H * D)
# checkpoint-10-3-around-another-line: 5 pi/6
same(2 * sp.pi * I((2 - x) * x**2, (x, 0, 1)), 5 * sp.pi / 6)
# checkpoint-10-3-parallel-slices: 6 pi dx and 9 pi dx
assert 2 * 1 * (4 - 1**2) == 6 and (4 - 1**2) ** 2 == 9
# checkpoint-10-3-when-shells: 2 pi, and radii sqrt(arcsin y), sqrt(pi - arcsin y)
near(mp.quad(lambda q: 2 * mp.pi * q * mp.sin(q * q), [0, 1, mp.sqrt(mp.pi)]), 2 * pi, 1e-9)
for q in (0.2, 0.7):
    near(sin(sqrt(asin(q)) ** 2), q, 1e-12)
    near(sin(sqrt(pi - asin(q)) ** 2), q, 1e-12)
# aside-10-3-napkin-ring: pi h^3/6 for several balls; Earth ring about half a cubic inch
for ball, hole in ((2.0, 1.0), (5.0, 4.5), (3.0, 0.0)):
    vol = mp.quad(lambda q: 4 * mp.pi * q * mp.sqrt(ball**2 - q**2), [hole, ball])
    near(vol, pi * (2 * sqrt(ball**2 - hole**2)) ** 3 / 6, 1e-6)
near(pi / 6, 0.5, 0.03)
assert 0.0254**2 / (8 * 6.371e6) < 1e-10  # wall thickness in meters, below atomic size
# checkpoint-10-3-method-not-meaning: 8 pi/3 + 4 pi/3 = 4 pi
assert I(8, (y, 0, Q(1, 3))) == Q(8, 3) and I(1 / y**2 - 1, (y, Q(1, 3), 1)) == Q(4, 3)
assert 2 * I(x * (1 / x), (x, 1, 3)) == 4
# checkpoint-10-3-count-once: 2 pi against pi
same(2 * I(y * (2 - 2 * y**2), (y, 0, 1)), 1)
same(4 * I(y * (2 - 2 * y**2), (y, 0, 1)), 2)
same(I((2 - x) - 0, (x, 1, 2)) + I(x, (x, 0, 1)), 1)  # disks give pi as well

# --------------------------------------------------------------- Section 10.4
lam = 2 + x
# ex-...-1: mass 16 between 8 and 24
assert I(lam, (x, 0, 4)) == 16 and 2 * 4 < 16 < 6 * 4
# ex-...-2: total moment 32, of which 30 from the heavier mass
assert 2 * 1 + 6 * 5 == 32 and 6 * 5 == 30
# checkpoint-10-4-moments: -60, x=3, then 12 and x=2.5
assert 30 * -2 == -60 and -60 + 20 * 3 == 0 and -60 + 24 * 3 == 12 and F(60, 24) == F(5, 2)
# checkpoint-10-4-density-mass: 6 and 10 grams; even spread gives 8
assert I(lam, (x, 0, 2)) == 6 and I(lam, (x, 2, 4)) == 10
# checkpoint-10-4-average-location: 133/18 = 7.4 and 8.6; equal moments on both sides
assert I(x * lam, (x, 0, 4)) / 16 == Q(7, 3)
left = I(lam, (x, 0, Q(7, 3)))
assert left == Q(133, 18)
near(left, 7.4, 0.05)
near(16 - left, 8.6, 0.05)
assert I((Q(7, 3) - x) * lam, (x, 0, Q(7, 3))) == I((x - Q(7, 3)) * lam, (x, Q(7, 3), 4))
# triangular plate: average of corners equals (4/3, 2/3)
assert (Q(0 + 2 + 2, 3), Q(0 + 0 + 2, 3)) == (Q(4, 3), Q(2, 3))
assert I(x * x, (x, 0, 2)) / I(x, (x, 0, 2)) == Q(4, 3)
assert I(x**2 / 2, (x, 0, 2)) / I(x, (x, 0, 2)) == Q(2, 3)
# checkpoint-10-4-half-disk: 4r/(3 pi) = 0.42 r; more than half of the mass below r/2
ybar = I((r**2 - x**2) / 2, (x, -r, r)) / (sp.pi * r**2 / 2)
same(ybar, 4 * r / (3 * sp.pi))
near(4 / (3 * pi), 0.42, 0.005)
near(mp.quad(lambda q: 2 * mp.sqrt(1 - q * q), [0, 0.5]) / (mp.pi / 2), 0.609, 0.001)
# aside-10-4-pappus-doughnut: torus 2 pi^2 R r^2 (washers), 13.5 pi^2 = 133, back to 4r/(3 pi)
tor = mp.quad(lambda q: mp.pi * ((3 + mp.sqrt(2.25 - q * q)) ** 2 - (3 - mp.sqrt(2.25 - q * q)) ** 2), [-1.5, 0, 1.5])
near(tor, 13.5 * pi**2, 1e-6)
assert 2 * 3 * F(3, 2) ** 2 == F(27, 2) and 2 * 3 + 2 * 1.5 == 9 and 2 * 3 - 2 * 1.5 == 3
near(13.5 * pi**2, 133, 0.5)
same(2 * sp.pi * (4 * r / (3 * sp.pi)) * sp.pi * r**2 / 2, Q(4, 3) * sp.pi * r**3)
# checkpoint-10-4-my-mx: m, M_x, M_y; seven eighths to the right; (3/4, 3/10)
assert (I(x**2, (x, 0, 1)), I(x**4 / 2, (x, 0, 1)), I(x**3, (x, 0, 1))) == (Q(1, 3), Q(1, 10), Q(1, 4))
assert I(x**2, (x, 0, Q(1, 2))) == Q(1, 24) == Q(1, 3) / 8
assert Q(3, 10) < Q(7, 8) * Q(1, 2) == Q(7, 16) < Q(3, 4)
assert Q(1, 4) * 3 == Q(3, 4) and Q(1, 10) * 3 == Q(3, 10)
# aside-10-4-high-jumper: 2r/pi = 0.64 r, gap 0.36 r, r = 0.60 m, gap 0.22 m
same(I(r * sp.sin(th) * r, (th, 0, sp.pi)) / (sp.pi * r), 2 * r / sp.pi)
near(2 / pi, 0.64, 0.005)
near(1 - 2 / pi, 0.36, 0.005)
near(1.9 / pi, 0.60, 0.005)
near(1.9 / pi * (1 - 2 / pi), 0.22, 0.005)

# --------------------------------------------------------------- Section 10.5
# ex-...-1: 24 J, midway between 15 and 33
assert I(5 + 2 * x, (x, 0, 3)) == 24 == Q(15 + 33, 2)
# checkpoint-10-5-variable-force: 63.5, 96, 48
bow = [0, 50, 90, 120, 140, 155, 160]
assert trap(bow, F(1, 10)) == F(127, 2) and 160 * F(6, 10) == 96 and 160 * F(6, 10) / 2 == 48
# checkpoint-10-5-spring-second-stretch: 3, 12, 9
k = F(3) / (F(1, 2) * F(1, 10) ** 2)
assert k * F(2, 10) ** 2 / 2 == 12 and 12 - 3 == 9
# 10-foot chain: 100, half of weight times length
assert I(2 * y, (y, 0, 10)) == 100 and 2 * 10 * 10 == 200
# checkpoint-10-5-own-distance: 16 + 48 = 64 both ways
assert I(2 * y, (y, 0, 4)) == 16 and 2 * 6 * 4 == 48 and I(2 * (10 - s), (s, 0, 4)) == 64
# checkpoint-10-5-leaky-bucket: 1960 J
near(I(9.8 * (12 - 0.2 * y), (y, 0, 20)), 1960, 1e-9)
near(9.8 * 10 * 20, 1960, 1e-9)
assert 12 - F(2, 10) * 20 == 8
# rectangular tank: 7488 lb, 2.5 ft, 18720
g = F(624, 10)
assert g * 120 == 7488 and 7488 * F(5, 2) == 18720
# conical tank: 18 pi, 1.5 ft, 5293
cone = I(sp.pi * (y / 2) ** 2 * (6 - y), (y, 0, 6))
same(cone, 27 * sp.pi)
near(62.4 * 27, 1684.8, 1e-9)
near(1684.8 * pi, 5293, 0.5)
same(I(sp.pi * (y / 2) ** 2, (y, 0, 6)), 18 * sp.pi)
assert F(27, 18) == F(3, 2) == F(6, 4)
# checkpoint-10-5-pumping: 81 pi, 5054.4 pi = 15,900, factor 3, average lift 4.5
same(I(sp.pi * (6 - y) ** 2 / 4 * (6 - y), (y, 0, 6)), 81 * sp.pi)
near(62.4 * 81, 5054.4, 1e-9)
near(5054.4 * pi, 15900, 50)
assert F(81, 27) == 3 and F(81, 18) == F(9, 2)
# aside-10-5-work-in-a-pyramid
same(I(y * (1 - y / H) ** 2, (y, 0, H)), H**2 / 12)
assert Q(1, 2) - Q(2, 3) + Q(1, 4) == Q(1, 12) and Q(1, 12) == Q(1, 3) * Q(1, 4)
W = 2300 * 9.8 * 230**2 * 147**2 / 12
near(W / 1e12, 2.1, 0.05)
near(W * 2600 / 2300 / 1e12, 2.4, 0.05)
near(20 * 365, 7300, 1)
near(W / 7300 / 1e8, 3, 0.2)
near(30 * 9.8 * 1000 / 1e5, 2.9, 0.05)
near(W / 7300 / (30 * 9.8 * 1000), 1000, 50)
# checkpoint-10-5-energy: 4, -4, 4
assert I(200 * x, (x, 0, Q(1, 5))) == 4 and I(-200 * x, (x, Q(1, 5), 0)) == 4

# --------------------------------------------------------------- Section 10.6
# checkpoint-10-6-pressure-depth: 49,000
assert 9800 * 5 == 49000
# aside-10-6-why-things-float: 0.89; cork at about one fifth has four fifths above
near(917 / 1025, 0.89, 0.005)
# rectangular plate: 187.2 and 4492.8
assert g * 3 == F(1872, 10) and g * 3 * 24 == F(44928, 10)
assert I(4 * y, (y, 0, 6)) == 72 and g * 72 == F(44928, 10)
# checkpoint-10-6-horizontal-strips: 68,600 between 58,800 and 78,400; both coordinates
assert 9800 * I(2 * y, (y, 3, 4)) == 68600 == 9800 * I(2 * (4 - u), (u, 0, 1))
assert 9800 * 3 == 29400 and 9800 * 4 == 39200 and 2 * 29400 == 58800 and 2 * 39200 == 78400
# checkpoint-10-6-same-area: 1497.6 + 2995.2 = 4492.8, half is 2246.4
down = g * F(int(I(y * 4 * (1 - y / 6), (y, 0, 6))))
up = g * F(int(I(y * 4 * y / 6, (y, 0, 6))))
assert down == F(14976, 10) and up == F(29952, 10) and down + up == F(44928, 10)
assert F(44928, 10) / 2 == F(22464, 10) and down < F(22464, 10) < up
# dam: 21,168,000 N, 2160 metric tons, half of bottom pressure times area
dam = 9800 * I(30 * y, (y, 0, 12))
assert dam == 21168000 and dam / 9800 == 2160 and 9800 * 12 * 30 * 12 == 2 * dam
# checkpoint-10-6-pressure-not-force: factor 4, added half feels 3F
f = lambda p, q: I(y, (y, p, q))
assert f(0, 24) == 4 * f(0, 12) and f(12, 24) == 3 * f(0, 12)
# checkpoint-10-6-centroid-shortcut
assert g * 12 * 2 == down and g * 12 * 4 == up
# checkpoint-10-6-one-brace: 576/72 = 8, two thirds of 12
assert I(y**2, (y, 0, 12)) == 576 and I(y, (y, 0, 12)) == 72 and F(576, 72) == 8 == F(2, 3) * 12
# circular window: 9800 pi 3 = 92,400
near(9800 * pi * 3, 92400, 50)
near(mp.quad(lambda q: q * 2 * mp.sqrt(1 - (q - 3) ** 2), [2, 3, 4]), 3 * pi, 1e-6)

# --------------------------------------------------------------- Section 10.7
# checkpoint-10-7-average-value: 14/3, 22.75/6
avg = lambda n: sum((F(3 * j, n)) ** 2 for j in range(1, n + 1)) / n
assert avg(3) == F(14, 3) and avg(6) == F(2275, 600)
near(avg(3), 4.67, 0.005)
near(avg(6), 3.79, 0.005)
assert avg(3) > avg(6) > avg(100) > 3 and I(x**2, (x, 0, 3)) / 3 == 3
# aside-10-7-waiting-for-the-bus: 6.25 minutes; class sizes 100 and 164
assert (I(5 - t, (t, 0, 5)) + I(15 - t, (t, 0, 15))) / 20 == Q(25, 4) and Q(25, 4) / 5 == Q(5, 4)
assert F(20 * 20 + 180 * 180, 200) == 164 and F(20 + 180, 2) == 100
# checkpoint-10-7-attained: 2.64 and 9.36 hours; 18 passengers
t1 = 12 / pi * asin(2 / pi)
near(t1, 2.64, 0.005)
near(12 - t1, 9.36, 0.005)
for q in (t1, 12 - t1):
    near(60 + 10 * sin(pi * q / 12), 60 + 20 / pi, 1e-9)
near(60 + 20 / pi, 66.37, 0.005)
assert F(12 * 40 + 30 * 20, 60) == 18
# checkpoint-10-7-density-not-probability: 0.0297; ratio of densities 4
assert I(3 * x**2, (x, 0, 1)) == 1 and 3 / (3 * F(1, 4)) == 4
near(1 - 0.99**3, 0.0297, 0.00005)
# aside-10-7-buffon-needles: 2/pi = 0.637, 2000/637 = 3.14; half needle 1/pi
same(I(sp.sin(th), (th, 0, sp.pi)) / sp.pi, 2 / sp.pi)
near(2 / pi, 0.637, 0.0005)
near(2000 / 637, 3.14, 0.005)
for x0, y0, x1, y1 in ((0.23, 0.329, 1.17, 0.671), (1.771, 0.63, 1.429, 1.57), (2.09, 1.887, 2.91, 1.313),
                       (0.517, 1.871, 1.283, 1.229), (5.45, 1.467, 5.95, 2.333), (3.6, 0.5, 4.243, 1.266)):
    near(sqrt((x1 - x0) ** 2 + (y1 - y0) ** 2), 1, 0.002)  # needles in the figure have length 1
# checkpoint-10-7-expected-value: 1, 1, 4/3, 4/9
p = Q(3, 4) * x * (2 - x)
assert I(p, (x, 0, 2)) == 1 and I(x * p, (x, 0, 2)) == 1
assert I(x / 2, (x, 0, 2)) == 1 and I(x * x / 2, (x, 0, 2)) == Q(4, 3) and I(x / 2, (x, 0, Q(4, 3))) == Q(4, 9)
# normal: 0.6827, checkpoint-10-7-one-standard-deviation 0.159 and 0.841
one = erf(1 / sqrt(2))
near(one, 0.6827, 0.00005)
near((1 - one) / 2, 0.159, 0.0005)
near((1 - 0.683) / 2, 0.159, 0.0006)
near(1 - (1 - one) / 2, 0.841, 0.0005)
near(mp.npdf(0), 0.4, 0.002)

# --------------------------------------------------------------- Section 10.8
length = lambda dy, p, q: mp.quad(lambda v: mp.sqrt(1 + dy(v) ** 2), [p, q])
# checkpoint-10-8-pythagorean-ds: 1.414, 0.559 + 0.901 = 1.460, 1.4789
near(sqrt(2), 1.414, 0.0005)
near(sqrt(1 / 4 + 1 / 16), 0.559, 0.0005)
near(sqrt(1 / 4 + 9 / 16), 0.901, 0.0005)
near(sqrt(5 / 16) + sqrt(13 / 16), 1.460, 0.0005)
near(length(lambda v: 2 * v, 0, 1), 1.4789, 0.00005)
# ex-...-2: 14/3 = 4.67, chord sqrt 21 = 4.58
assert I(sp.sqrt(1 + x), (x, 0, 3)) == Q(14, 3) and (Q(2, 3) ** 2 * 27) == 12
near(sqrt(21), 4.58, 0.005)
near(14 / 3, 4.67, 0.005)
# ex-10-8-hanging-cable: 47.0 m, sag 10.9 m, wires 45.5 m
near(40 * sinh(1), 47.0, 0.05)
near(length(lambda v: mp.sinh(v / 20), -20, 20), 40 * sinh(1), 1e-8)
near(20 * cosh(1) - 20, 10.86, 0.005)
near(2 * sqrt(400 + 10.86**2), 45.5, 0.05)
# checkpoint-10-8-perfect-square: (e^2+1)/4 = 2.10, chord 2.04
q = sp.symbols("q", positive=True)
curve = q**2 / 4 - sp.log(q) / 2
same(1 + sp.diff(curve, q) ** 2, (q / 2 + 1 / (2 * q)) ** 2)
same(I(q / 2 + 1 / (2 * q), (q, 1, sp.E)), (sp.E**2 + 1) / 4)
near((e**2 + 1) / 4, 2.10, 0.005)
near(sqrt((e - 1) ** 2 + (e**2 / 4 - 0.5 - 0.25) ** 2), 2.04, 0.005)
# checkpoint-10-8-not-abs-derivative: 5 <= 5.5 < 7 only
assert [v for v in (4, 4.6, 5.5, 7.5) if 5 <= v < 7] == [5.5]
# checkpoint-10-8-surface-band: pi against pi sqrt 2 = 4.44
same(I(2 * sp.pi * x, (x, 0, 1)), sp.pi)
near(pi * sqrt(2), 4.44, 0.005)
# checkpoint-10-8-parabolic-band: 152 pi/3 = 159, cylinder 109
f2 = 2 * sp.sqrt(q)
same((f2 * sp.sqrt(1 + sp.diff(f2, q) ** 2)) ** 2, 4 * (q + 1))
same(2 * sp.pi * I(2 * sp.sqrt(q + 1), (q, 3, 8)), 152 * sp.pi / 3)
near(152 * pi / 3, 159, 0.5)
near(2 * pi * 2 * sqrt(3) * 5, 109, 0.5)
# aside-10-8-sphere-and-label: zone 2 pi R h; band to 30 degrees is half the sphere
same(I(2 * sp.pi * R, (x, c, c + h)), 2 * sp.pi * R * h)
same(2 * R * sp.sin(sp.pi / 6), R)
same(2 * sp.pi * R * R / (4 * sp.pi * R**2), Q(1, 2))
# checkpoint-10-8-no-elementary: bounds, chords 3.72, midpoint 3.848, value 3.8202
near(pi, 3.14, 0.005)
near(2 * sqrt((pi / 2) ** 2 + 1), 3.72, 0.005)
near(pi * sqrt(1.5), 3.848, 0.0005)
arch = length(lambda v: mp.cos(v), 0, mp.pi)
near(arch, 3.8202, 0.00005)
near(pi * sqrt(1.5) - float(arch), 0.03, 0.005)
assert (pi * sqrt(1.5) - float(arch)) / float(arch) < 0.01 and abs(cos(pi / 4) ** 2 - 0.5) < 1e-12
# aside-10-8-coastline: Koch lengths
assert [F(4, 3) ** n for n in (1, 2, 3)] == [F(4, 3), F(16, 9), F(64, 27)]
near((4 / 3) ** 10, 18, 0.5)
assert (4 / 3) ** 100 > 1e12

# --------------------------------------------------------------- Section 10.9
# checkpoint-10-9-small-piece: 400000 pi/3 = 419,000, one third of 1,257,000
same(8000 * sp.pi * I(r - r**2 / 10, (r, 0, 10)), 400000 * sp.pi / 3)
near(400000 * pi / 3, 419000, 500)
near(400000 * pi, 1257000, 500)
# checkpoint-10-9-units: 18,720 and 7488
assert g * 24 * int(2 * I(5 - y, (y, 0, 5))) / 2 == 18720 and g * 24 * 5 == 7488
# area check: triangle 4 < 16/3 < rectangle 8
assert 4 < I(4 - x**2, (x, 0, 2)) == Q(16, 3) < 8
# checkpoint-10-9-same-picture: M_y = 4, V_y = 8 pi, xbar = 3/4
assert I(x * (4 - x**2), (x, 0, 2)) == 4 and Q(4) / Q(16, 3) == Q(3, 4)
# cistern: sum of areas 222, 62.4*888 = 55,411.2 = 62.4*222*4
A = [0, 18, 31, 40, 44, 40, 31, 18, 0]
B = [v * (8 - j) for j, v in enumerate(A)]
assert B == [0, 126, 186, 200, 176, 120, 62, 18, 0]
assert trap(A, 1) == 222 and trap(B, 1) == 888 == 222 * 4 and g * 888 == F(554112, 10)

print("ch10: all checks passed")
