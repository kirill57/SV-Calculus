"""Checks for the numbers and formulas added to Chapter 6 in the December 2026 revision."""
import math

import sympy as sp
from sympy import Rational as R, cos, exp, ln, sin, sqrt

x, t, u, k, a, b, c, h = sp.symbols("x t u k a b c h", real=True)
pos = sp.symbols("p", positive=True)


def close(value, target, tol):
    return abs(float(value) - target) <= tol


def sign(expr, var, point):
    return sp.sign(expr.subs(var, point))


# 6.1 checkpoint-6-1-sign-of-derivative
s = t**2 - 4*t - 5
assert s.subs(t, 1) == s.subs(t, 3) == -8 and s.subs(t, 5) == 0
assert sp.diff(s, t).subs(t, 1) == -2 and sp.diff(s, t).subs(t, 3) == 2

# 6.1 sign chart of x^3 - 3x: test values
f = x**3 - 3*x
assert [sp.diff(f, x).subs(x, v) for v in (-2, 0, 2)] == [9, -3, 9]

# 6.1 ex-6-1-drug-level
C = 12*t*exp(-t/2)
assert sp.simplify(sp.diff(C, t) - 6*exp(-t/2)*(2 - t)) == 0
assert close(C.subs(t, 2), 8.8, 0.05) and close(C.subs(t, 1), 7.3, 0.05) and close(C.subs(t, 3), 8.0, 0.05)

# 6.1 checkpoint-6-1-sign-chart
f = 4*x**3 - x**4
d = sp.diff(f, x)
assert sp.expand(d - 4*x**2*(3 - x)) == 0
assert [sign(d, x, v) for v in (-1, 1, 4)] == [1, 1, -1]

# 6.1 checkpoint-6-1-read-f-from-graph-of-f-prime: drawn curve
d = -(x - 1)*(x - 4)
assert d.subs(x, R(5, 2)) == R(9, 4) and sp.diff(d, x).subs(x, R(5, 2)) == 0

# 6.1 aside-6-1-one-inequality-all-averages
assert all(math.exp(v) >= 1 + v for v in [i/50 for i in range(-400, 401)])
assert 2*4*27 == 216 == 6**3 and (2 + 4 + 27)/3 == 11

# 6.1 checkpoint-6-1-sine-below-its-input
assert all(math.sin(v) < v for v in [i/100 for i in range(1, 2000)])

# 6.1 checkpoint-6-1-critical-candidates
f = pos**R(4, 3) - 4*pos**R(1, 3)
assert sp.simplify(sp.diff(f, pos) - 4*(pos - 1)/(3*pos**R(2, 3))) == 0


def cbrt(v):
    return math.copysign(abs(v)**(1/3), v)


def g61(v):
    return cbrt(v)**4 - 4*cbrt(v)


assert g61(-1) > g61(-0.1) > g61(0) > g61(0.5) > g61(1) < g61(2)

# 6.2 example and checkpoint on local and absolute extrema: f = x^3 - 6x^2 + 9x + 2
f = x**3 - 6*x**2 + 9*x + 2
assert [f.subs(x, v) for v in (R(1, 2), 1, 3, 5)] == [R(41, 8), 6, 2, 22]

# 6.2 checkpoint-6-2-local-versus-absolute
H = [400, 900, 500, 750, 300, 1100]
D = [0, 2, 4, 6, 7, 8]
nb = lambda i: [H[j] for j in (i - 1, i + 1) if 0 <= j < 6]
assert [D[i] for i in range(6) if H[i] > max(nb(i))] == [2, 6, 8]
assert [D[i] for i in range(6) if H[i] < min(nb(i))] == [0, 4, 7]

# 6.2 checkpoint-6-2-fermat-necessary
f = x**3 - 3*x**2 + 3*x
assert sp.expand(sp.diff(f, x) - 3*(x - 1)**2) == 0 and sp.expand(f - (x - 1)**3 - 1) == 0

# 6.2 checkpoint-6-2-first-derivative-test
f = x**2*exp(-x)
d = sp.diff(f, x)
assert sp.simplify(d - x*(2 - x)*exp(-x)) == 0
assert [sign(d, x, v) for v in (-1, 1, 3)] == [-1, 1, -1] and close(f.subs(x, 2), 0.54, 0.005)

# 6.2 aside-6-2-e-to-the-pi
assert close(math.pi**math.e, 22.46, 0.005) and close(math.e**math.pi, 23.14, 0.005)
assert sp.simplify(sp.diff(ln(pos)/pos, pos) - (1 - ln(pos))/pos**2) == 0
assert all(v**math.e < math.e**v for v in (0.2, 0.9, 1.5, 2.5, 3, 7, 20))
assert 100**101 > 101**100

# 6.2 checkpoint-6-2-closed-interval-endpoints
f = 5*pos**R(2, 3) - pos**R(5, 3)
assert sp.simplify(sp.diff(f, pos) - 5*(2 - pos)/(3*pos**R(1, 3))) == 0
F = lambda v: cbrt(v)**2*(5 - v)
assert close(F(-1), 6, 1e-12) and F(0) == 0 and close(F(2), 4.76, 0.005) and close(F(4), 2.52, 0.005)
grid = [-1 + 5*i/5000 for i in range(5001)]
assert max(map(F, grid)) <= 6 + 1e-9 and min(map(F, grid)) >= 0

# 6.3 checkpoint-6-3-average-equals-instant
s = 40*t - 5*t**2
assert (s.subs(t, 4) - s.subs(t, 0))/4 == 20 and sp.solve(sp.diff(s, t) - 20, t) == [2]
avg = sp.cancel((s.subs(t, b) - s.subs(t, a))/(b - a))
assert sp.simplify(sp.solve(sp.diff(s, t).subs(t, c) - avg, c)[0] - (a + b)/2) == 0

# 6.3 checkpoint-6-3-one-real-root
f = x**3 + 2*x - 5
assert f.subs(x, 1) == -2 and f.subs(x, 2) == 7 and sp.Poly(f, x).count_roots() == 1

# 6.3 aside-6-3-ticket-proved
assert R(10)/R(8, 60) == 75
seconds = 3600*R(10, 70)
assert divmod(round(float(seconds)), 60) == (8, 34) and R(10)/R(9, 60) < 70

# 6.3 checkpoint-6-3-hypotheses-matter
assert sp.simplify(sp.diff(pos**-2, pos) + 2*pos**-3) == 0
assert sp.simplify(sp.diff(pos**R(2, 3), pos) - R(2, 3)*pos**R(-1, 3)) == 0
assert sp.diff(1 - x**2, x).subs(x, 0) == 0 and abs(4 - 1) == abs((-2)**2 - 1)

# 6.3 checkpoint-6-3-zero-derivative-constant
assert sp.simplify(sp.diff(sp.atan(x), x) - sp.diff(-sp.atan(1/x), x)) == 0
assert all(close(math.atan(v) + math.atan(1/v), math.copysign(math.pi/2, v), 1e-12) for v in (-5, -1, -0.2, 0.3, 1, 8))

# 6.3 checkpoint-6-3-mvt-proves-sign-rule
assert 3 + 2*5 == 13 and 3 + 2*2 == 7

# 6.3 ex-6-3-trapping-a-logarithm
assert 0.0909 < 0.1/1.1 < math.log(1.1) < 0.1 and close(math.log(1.1), 0.0953, 5e-5) and 0.1 - 0.1/1.1 < 0.0092
assert all(v/(1 + v) < math.log(1 + v) < v for v in (0.01, 0.5, 3, 40))

# 6.3 checkpoint-6-3-freezer-without-power
assert (-18 - 1.5*4, -18 + 1.5*4) == (-24, -12) and 9/1.5 == 6

# 6.4 checkpoint-6-4-increasing-versus-concavity
diff = lambda r: [q - p for p, q in zip(r, r[1:])]
assert diff([1, 3, 6, 10, 15]) == [2, 3, 4, 5] and diff([1, 8, 12, 14, 15]) == [7, 4, 2, 1]

# 6.4 aside-6-4-president-third-derivative
p = 100 + 4*t + t**2 - t**3/12
assert [sp.expand(sp.diff(p, t, n)) for n in (1, 2, 3)] == [4 + 2*t - t**2/4, 2 - t/2, -R(1, 2)]
assert sp.diff(p, t).subs(t, 0) == 4 and sp.diff(p, t).subs(t, 4) == 8 and 126 < p.subs(t, 4) < 127

# 6.4 checkpoint-6-4-concavity-is-about-slopes: sample parabola
f = x**2 - 4*x
assert [sp.diff(f, x, n).subs(x, 1) if n else f.subs(x, 1) for n in (0, 1, 2)] == [-3, -2, 2]

# 6.4 ex-6-4-curve-above-tangents
assert close(math.exp(0.1), 1.10517, 5e-6) and close(math.sqrt(4.1), 2.02484, 6e-6) and 2 + 0.1/4 == 2.025

# 6.4 checkpoint-6-4-inflection-candidates
f = x**5 - 5*x**4
d2 = sp.diff(f, x, 2)
assert sp.expand(d2 - 20*x**2*(x - 3)) == 0 and f.subs(x, 3) == -162
assert [sign(d2, x, v) for v in (-1, 1, 4)] == [-1, -1, 1]
assert sp.simplify(sp.diff(pos**R(1, 3), pos, 2) + 2/(9*pos**R(5, 3))) == 0

# 6.4 checkpoint-6-4-bell-curve
f = exp(-x**2/2)
assert sp.simplify(sp.diff(f, x, 2) - (x**2 - 1)*f) == 0 and close(f.subs(x, 1), 0.61, 0.005)

# 6.4 checkpoint-6-4-second-derivative-test
f = x + 4/x
assert sp.solve(sp.diff(f, x), x) == [-2, 2] and f.subs(x, 2) == 4 and f.subs(x, -2) == -4
assert sp.diff(f, x, 2).subs(x, 2) == 1 and sp.diff(f, x, 2).subs(x, -2) == -1

# 6.4 checkpoint-6-4-two-answers-one-silence
f = 3*x**5 - 5*x**3
d, d2 = sp.diff(f, x), sp.diff(f, x, 2)
assert sp.expand(d - 15*x**2*(x**2 - 1)) == 0 and sp.expand(d2 - 60*x**3 + 30*x) == 0
assert [d2.subs(x, v) for v in (-1, 0, 1)] == [-30, 0, 30] and f.subs(x, -1) == 2 and f.subs(x, 1) == -2
assert sign(d, x, -R(1, 2)) == sign(d, x, R(1, 2)) == -1

# 6.5 numerical checks in the asymptote examples
assert R(2*100 + 1, 101) == R(201, 101) and close(R(201, 101), 1.990, 5e-4) and close(R(1000, 99), 10.10, 5e-3)

# 6.5 second derivative of x^3/(x^2-1), intermediate step
f = x**3/(x**2 - 1)
assert sp.simplify(sp.diff(f, x, 2) - ((4*x**3 - 6*x)*(x**2 - 1) - 4*x*(x**4 - 3*x**2))/(x**2 - 1)**3) == 0
assert sp.expand((4*x**3 - 6*x)*(x**2 - 1) - 4*x*(x**4 - 3*x**2) - 2*x**3 - 6*x) == 0

# 6.5 aside-6-5-cubic-half-turn
p = x**3 - 6*x**2 + 9*x + 1
assert sp.expand(p.subs(x, 2 + u) - (3 - 3*u + u**3)) == 0
assert [p.subs(x, v) for v in (1, 2, 3)] == [5, 3, 1] and sp.solve(sp.diff(p, x), x) == [1, 3]
B, CC, DD = sp.symbols("B C D")
q = sp.Poly(sp.expand((x**3 + B*x**2 + CC*x + DD).subs(x, h + u)), u)
assert sp.expand(q.coeff_monomial(u**2) - (3*h + B)) == 0

# 6.5 checkpoint-6-5-limits-for-asymptotes
r = (x**2 - 9)/(x**2 - x - 6)
assert sp.limit(r, x, 3) == R(6, 5) and sp.limit(r, x, sp.oo) == 1 == sp.limit(r, x, -sp.oo)
assert sp.limit(r, x, -2, "+") == sp.oo and sp.limit(r, x, -2, "-") == -sp.oo

# 6.5 checkpoint-6-5-sketch-as-evidence
f = x**2/(x**2 + 3)
assert sp.simplify(sp.diff(f, x) - 6*x/(x**2 + 3)**2) == 0
assert sp.simplify(sp.diff(f, x, 2) - 18*(1 - x**2)/(x**2 + 3)**3) == 0
assert f.subs(x, 1) == R(1, 4) and f.subs(x, 3) == R(3, 4)

# 6.5 checkpoint-6-5-technology-can-mislead (open box: x^2 + 4V/x with V = 864)
S = pos**2 + 3456/pos
assert 4*864 == 3456 and sp.diff(S, pos).subs(pos, 12) == 0 and S.subs(pos, 12) == 432 and 12**3 == 1728
assert min(v*v + 3456/v for v in [i/100 for i in range(1, 5000)]) >= 432 - 1e-9

# 6.6 numerical checks in the text
assert close(math.log(1.01)/0.01, 0.995, 5e-4) and close((1 - math.cos(0.1))/0.01, 0.4996, 5e-5)
assert close(1/(math.exp(0.01) - 1), 99.5008, 5e-5)

# 6.6 checkpoint-6-6-derivatives-reveal-ratio
assert close(6*0.01, 0.06, 1e-12) and close(-3*0.01, -0.03, 1e-12) and 6/-3 == -2

# 6.6 ex-6-6-air-resistance-fading
v = R(98, 10)*(1 - exp(-k*t))/k
assert sp.simplify(sp.limit(v, k, 0) - R(98, 10)*t) == 0
assert close(9.8*(1 - math.exp(-0.02))/0.01, 19.4, 0.05)

# 6.6 aside-6-6-rule-that-was-bought
num, den = sqrt(2*x - x**4) - x**R(1, 3), 1 - x**R(3, 4)
assert sp.diff(num, x).subs(x, 1) == -R(4, 3) and sp.diff(den, x).subs(x, 1) == -R(3, 4)
assert R(4, 3)/R(3, 4) == R(16, 9)
w = 1 - 1e-5
assert close((math.sqrt(2*w - w**4) - w**(1/3))/(1 - w**0.75), 16/9, 1e-3)

# 6.6 checkpoint-6-6-one-point-for-both
assert R(8 - 1, 4 - 1) == R(3, 2)*R(14, 9) and close(R(14, 9), 1.556, 5e-4)
assert close(math.sqrt(7/3), 1.528, 5e-4) and 2*1.5 == (4 - 1)/1

# 6.6 checkpoint-6-6-other-forms-need-rewriting
assert sp.limit(x*sin(1/x), x, sp.oo) == 1 and sp.limit((1 + 3*x)**(1/x), x, 0, "+") == exp(3)
assert sp.limit(sqrt(x**2 + 6*x) - x, x, sp.oo) == 3 and close(math.exp(3), 20.1, 0.05)
assert close(math.sqrt(1000**2 + 6000) - 1000, 2.996, 5e-4)

# 6.6 aside-6-6-logarithm-of-the-universe
L10 = math.log(10)
assert [round(n*L10) for n in (80, 100, 200, 300)] == [184, 230, 461, 691]
assert close(10**0.8, 6.3, 0.05) and [round(10**(n/100)) for n in (100, 200, 300)] == [10, 100, 1000]
gap = lambda n: math.exp(0.01*n) - n          # n = ln x
assert gap(281.0*L10) < 0 < gap(281.3*L10) and gap(math.log(2.74)) > 0 > gap(math.log(2.76))
assert len(str(10**80)) == 81

# 6.6 checkpoint-6-6-late-overtaking
assert close(math.exp(10)/1e4, 2.2, 0.05) and close(math.exp(30)/1e13, 1.1, 0.05) and close(30**10/1e14, 5.9, 0.05)
assert close(math.exp(40)/1e17, 2.4, 0.05) and close(40**10/1e16, 1.0, 0.05) and math.factorial(10) == 3628800

# 6.6 checkpoint-6-6-when-lhospital-fails
f = (x**3 + x - 2)/(x**2 - 3*x + 2)
assert sp.limit(f, x, 1) == -4 and sp.expand((x - 1)*(x**2 + x + 2) - (x**3 + x - 2)) == 0
assert (3*x**2 + 1).subs(x, 1)/(2*x - 3).subs(x, 1) == -4

# 6.7 checkpoint-6-7-endpoint-extrema
f = 2*x - x**2
assert sp.diff(f, x).subs(x, 1) == 0 and f.subs(x, 1) > f.subs(x, R(1, 2)) > f.subs(x, 0)

# 6.7 checkpoint-6-7-mvt-needs-hypotheses
cost = lambda v: 4*math.ceil(v)
assert (cost(3.5) - cost(0.5))/3 == 4 and (abs(4 - 1) - abs(0 - 1))/4 == 0.5 and (3 - 0)/3 == 1

# 6.7 checkpoint-6-7-second-test-inconclusive
f = cos(x) + x**2/2
assert f.subs(x, 0) == 1 and sp.diff(f, x).subs(x, 0) == 0 and sp.diff(f, x, 2).subs(x, 0) == 0
assert f.subs(x, 0.5) > 1 and f.subs(x, -0.5) > 1

# 6.7 checkpoint-6-7-lhospital-not-every-quotient
assert sp.limit(cos(x)/x, x, 0, "+") == sp.oo
assert sp.simplify(sp.diff(x**2*sin(1/x), x) - (2*x*sin(1/x) - cos(1/x))) == 0
assert all(abs(v*v*math.sin(1/v)/math.sin(v)) < 1.1*v for v in (1e-1, 1e-2, 1e-3))

# 6.8 checkpoint-6-8-candidates-not-conclusions
d = x**2*(x - 2)*(x - 5)**3
assert [sign(d, x, v) for v in (-1, 1, 3, 6)] == [1, 1, -1, 1]

# 6.8 checkpoint-6-8-hypotheses-package
assert abs(0 - 3) == abs(6 - 3) == 3 and sp.limit(ln(x)/x, x, sp.oo) == 0

# 6.8 discovery problem: a^b = b^a in whole numbers
assert [(m, n) for m in range(1, 60) for n in range(m + 1, 60) if m**n == n**m] == [(2, 4)]

print("ch06: all checks passed")
