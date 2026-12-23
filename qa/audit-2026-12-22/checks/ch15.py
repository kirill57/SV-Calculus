"""Checks for the numbers and formulas added to Chapter 15 in the December 2026 revision."""
import math
from fractions import Fraction as F
from itertools import product

import sympy as sp
from sympy import Rational as R, exp, ln, oo, pi, sqrt

x = sp.symbols("x", positive=True)
k, n = sp.symbols("k n", positive=True, integer=True)


def close(value, target, tol):
    return abs(float(value) - target) <= tol


def H(m):
    return math.fsum(1 / j for j in range(1, m + 1))


# ---------------------------------------------------------------- 15.1
# checkpoint-15-1-sequence-as-function
assert [3*j + 2 for j in range(1, 5)] == [3*j + 5 for j in range(0, 4)] == [5, 8, 11, 14]

# checkpoint-15-1-what-convergence-means
assert F(5, 500) == F(1, 100) and F(5, 501) < F(1, 100)
assert 3 + F(5, 1000) == F(3005, 1000) and close(3 - F(5, 1001), 2.995005, 5e-7)

# aside-15-1-deck-of-cards
fact52 = math.factorial(52)
seconds = 13.8e9 * 365.25 * 86400
assert close(fact52 / 1e67, 8.07, 0.005) and close(seconds / 1e17, 4.35, 0.01)
assert close(8e9 * 4e17 / 1e27, 3.2, 1e-6) and close(8e9 * 4e17 / fact52 / 1e-41, 4, 0.05)
q = [F(10**j, math.factorial(j)) for j in range(53)]
assert all(q[j + 1] > q[j] for j in range(9)) and q[9] == q[10]
assert all(q[j + 1] < q[j] for j in range(10, 52)) and close(q[52] / F(1, 10**16), 1.24, 0.01)

# checkpoint-15-1-closer-at-every-step
assert all(abs(6 + F(1, j + 1) - 5) < abs(6 + F(1, j) - 5) for j in range(1, 50))

# checkpoint-15-1-difference-of-large-numbers
assert close(math.sqrt(10600) - 100, 2.956, 5e-4)
assert sp.limit(sqrt(x**2 + 6*x) - x, x, oo) == 3

# ex-15-1-log-over-n
assert sp.limit(ln(x)/x, x, oo) == 0 and sp.limit(x**(1/x), x, oo) == 1
assert close(math.log(1000)/1000, 0.0069, 5e-5) and close(1000**0.001, 1.0069, 5e-5)

# checkpoint-15-1-sampling-is-not-a-curve
wave = lambda s: math.cos(2*math.pi*s)
assert all(close(wave(j), 1, 1e-12) for j in range(1, 5))
assert all(close(wave(j/2), (-1)**j, 1e-12) for j in range(1, 5))
assert all(close(wave(j + 0.25), 0, 1e-12) for j in range(1, 5))

# exr-cauchy-sequences: square roots
assert all(close(math.sqrt(4*j) - math.sqrt(j), math.sqrt(j), 1e-12) for j in (1, 7, 100))

# checkpoint-15-1-fixed-point-not-enough
a, b, la, lb = F(5), F(5), [], []
for _ in range(3):
    a, b = 2*a - 4, (b + 4)/2
    la.append(a), lb.append(b)
assert la == [6, 8, 12] and lb == [F(9, 2), F(17, 4), F(33, 8)]

# aside-15-1-nested-square-roots
a, vals, est = 0.0, [], []
for j in range(1, 13):
    a = math.sqrt(2 + a)
    vals.append(a)
    est.append(2**(j + 1) * math.sqrt(2 - a))
    assert close(a, 2*math.cos(math.pi/2**(j + 1)), 1e-12)
assert [round(v, 4) for v in vals[:3]] == [1.4142, 1.8478, 1.9616]
assert close(est[0], 3.0615, 5e-5) and close(est[-1], math.pi, 1e-6)

# ---------------------------------------------------------------- 15.2
# checkpoint-15-2-series-as-sequence
S = lambda m: 5 - F(2, m)
assert S(1) == 3 and S(2) - S(1) == 1
assert all(S(m) - S(m - 1) == F(2, m*(m - 1)) for m in range(2, 20))

# checkpoint-15-2-geometric-ratio
def totals(first, ratio, count):
    s, out = 0, []
    for j in range(count):
        s += first * ratio**j
        out.append(s)
    return out
assert totals(6, F(-1, 2), 4) == [6, 3, F(9, 2), F(15, 4)] and 6/(1 + F(1, 2)) == 4
assert totals(6, F(-1), 4) == [6, 0, 6, 0]
assert totals(6, F(-3, 2), 4) == [6, -3, F(21, 2), F(-39, 4)]

# checkpoint-15-2-starting-index
assert F(3, 2)/(1 - F(3, 4)) == 6 and 2/(1 - F(3, 4)) == 8 and F(3, 2)/(1 + F(3, 4)) == F(6, 7)

# ex-15-2-daily-pill
assert totals(100, F(1, 4), 4) == [100, 125, F(525, 4), F(2125, 16)]
assert 100/(1 - F(1, 4)) == F(400, 3) and F(400, 3) - F(100, 3) == 100

# checkpoint-15-2-fly-between-trains
t1 = F(100, 125)
assert 75*t1 == 60 and 100 - 100*t1 == 20
assert 60/(1 - F(1, 5)) == 75 and 60/(1 + F(1, 5)) == 50

# aside-15-2-koch-snowflake
added = [F(3 * 4**(m - 1), 9**m) for m in range(1, 5)]
assert added[:3] == [F(3, 9), F(12, 81), F(48, 729)] and all(added[m + 1]/added[m] == F(4, 9) for m in range(3))
assert 1 + F(1, 3)/(1 - F(4, 9)) == F(8, 5) and (4/3)**8 < 10 < (4/3)**9

# checkpoint-15-2-series-as-calculus
assert all(sum(F(2, 3**j) for j in range(1, m + 1)) == 1 - F(1, 3**m) for m in range(1, 12))

# checkpoint-15-2-telescoping-not-enough
assert close(math.fsum(1/math.sqrt(j) - 1/math.sqrt(j + 1) for j in range(1, 100)), 0.9, 1e-12)
assert close(math.fsum(math.log((j + 1)/j) for j in range(1, 100)), math.log(100), 1e-12)

# exr-cauchy-series: blocks of the harmonic series
assert all(sum(F(1, j) for j in range(p, 2*p)) >= F(1, 2) for p in range(1, 60))

# ---------------------------------------------------------------- 15.3
# checkpoint-15-3-terms-zero-not-enough
assert sum(range(1, 11)) == 55 and sum(j*F(1, j) for j in range(1, 11)) == 10

# checkpoint-15-3-term-test-one-way
assert sp.limit(x/(100*x + 1), x, oo) == R(1, 100)

# checkpoint-15-3-grouping-blocks
assert 1 + F(18, 2) == 10 and 2**18 == 262144
assert H(12366) < 10 < H(12367)
assert close(F(1, 5) + F(1, 6) + F(1, 7) + F(1, 8), 0.635, 5e-4) and close(H(2**15) - H(2**14), 0.69, 0.005)

# checkpoint-15-3-million-terms
assert 2**20 == 1048576 and all(H(2**m) <= 1 + m for m in range(1, 15))
assert close(H(10**6), 14.39, 0.005)

# aside-15-3-books-over-the-edge
over = lambda m: H(m)/2
assert sum(F(1, 2*j) for j in range(1, 5)) == F(25, 24)
assert over(30) < 2 < over(31) and over(226) < 3 < over(227)

# aside-15-3-ant-on-a-rubber-rope
assert 1 + F(199998, 2) == 100000 and (1e5 - 0.5772156649)/math.log(10) > 43000
assert len(str(int(seconds))) == 18

# ---------------------------------------------------------------- 15.4
# checkpoint-15-4-integral-test-idea
f = x*exp(-x**2)
assert sp.simplify(sp.diff(f, x) - (1 - 2*x**2)*exp(-x**2)) == 0
assert sp.simplify(sp.integrate(f, (x, 1, oo)) - exp(-1)/2) == 0
s = math.fsum(j*math.exp(-j*j) for j in range(1, 30))
assert close(1/(2*math.e), 0.184, 5e-4) and close(1/math.e, 0.368, 5e-4) and close(s, 0.405, 5e-4)

# checkpoint-15-4-integral-remainder
S5 = sum(F(1, j**3) for j in range(1, 6))
zeta3 = 1.2020569031595942
assert close(S5, 1.185662, 5e-7)
assert 1.19955 < S5 + F(1, 72) < zeta3 < S5 + F(1, 50) < 1.20567
assert close(F(1, 50) - F(1, 72), 0.0061, 5e-5) and close(S5 + (F(1, 50) + F(1, 72))/2, 1.2026, 5e-5)

# midpoint of the remainder interval for sum 1/k^2
assert F(1, 2*22*23) == F(1, 1012) and F(1, 2*21*22) < F(11, 10000)

# aside-15-4-two-random-numbers
assert close(math.pi**2/6, 1.644934, 5e-7) and close(6/math.pi**2, 0.608, 5e-4)
assert sum(math.gcd(i, j) == 1 for i in range(1, 11) for j in range(1, 11)) == 63

# aside-15-4-euler-constant
gap = [H(m) - math.log(m + 1) for m in range(1, 200)]
assert all(u < v < 0.5772157 for u, v in zip(gap, gap[1:]))
assert close(math.log(10**6) + 0.5772, 14.3927, 5e-5) and close(H(10**6), 14.3927, 5e-5)

# checkpoint-15-4-positive-principle
assert all(sum(F(1, 2**j + j) for j in range(1, m)) < 1 - F(1, 2**(m - 1)) for m in range(2, 20))

# checkpoint-15-4-comparison-habit and checkpoint-15-4-leading-powers
assert sp.limit(x/(x + 5), x, oo) == 1 and sp.limit(x**2/(x**2 + 3), x, oo) == 1
assert sp.limit((2*x + 1)*x/sqrt(x**4 + 1), x, oo) == 2

# checkpoint-15-4-p-series-boundary
assert close(math.fsum(j**-1.01 for j in range(1, 10001)), 9.38, 0.005)
assert close(math.fsum(j**-0.99 for j in range(1, 10001)), 10.22, 0.005)
assert sp.integrate(x**R(-101, 100), (x, 1, oo)) == 100 and 100**100 == 10**200

# ---------------------------------------------------------------- 15.5
# checkpoint-15-5-organized-cancellation
part = [sum(F((-1)**j, 2*j + 1) for j in range(m)) for m in range(1, 5)]
assert part == [1, F(2, 3), F(13, 15), F(76, 105)]
assert close(F(1, 7) - F(1, 11), 0.052, 5e-4) and part[3] < math.pi/4 < part[2]

# checkpoint-15-5-eventually-decreasing
assert [round(math.log(j)/j, 3) for j in range(1, 5)] == [0, 0.347, 0.366, 0.347]

# checkpoint-15-5-ast-hypotheses
sizes = [F(2 + (-1)**j, j) for j in range(1, 7)]
assert sizes == [1, F(3, 2), F(1, 3), F(3, 4), F(1, 5), F(3, 6)]
assert all((-1)**(j - 1)*F(2 + (-1)**j, j) == (-1)**(j - 1)*F(2, j) - F(1, j) for j in range(1, 30))

# aside-15-5-natural-log-of-two
alt = lambda m: sum(F((-1)**(j - 1), j) for j in range(1, m + 1))
assert alt(4) == F(1, 3) + F(1, 4) == F(7, 12) and alt(5) == F(47, 60)
assert all(alt(2*m) == sum(F(1, m + j) for j in range(1, m + 1)) for m in range(1, 25))
assert close(math.fsum(1/j for j in range(10**5 + 1, 3*10**5 + 1)), math.log(3), 1e-5)

# ex-sec-15-5-alternating-series-8
A5 = sum(F((-1)**(j - 1), j*j) for j in range(1, 6))
assert close(A5, 0.8386, 5e-5) and 0.8108 < A5 - F(1, 36) < math.pi**2/12 < A5 < 0.8387
assert close(F(1, 36), 0.028, 5e-4)

# checkpoint-15-5-next-term-error
C10 = sum(F((-1)**(j - 1), j**3) for j in range(1, 11))
assert close(C10, 0.901116, 1e-6) and close(F(1, 1331), 0.000751, 5e-7)
assert 0.901116 <= round(float(C10), 6) and C10 < 0.75*zeta3 < C10 + F(1, 1331) < 0.901868

# ---------------------------------------------------------------- 15.6
# checkpoint-15-6-absolute-versus-conditional
plus, minus = 1/(1 - F(1, 4)), F(1, 2)/(1 - F(1, 4))
assert (plus, minus, plus - minus, plus + minus) == (F(4, 3), F(2, 3), F(2, 3), 2)

# irregular signs of cos k
assert [math.cos(j) > 0 for j in range(1, 8)] == [True, False, False, False, True, True, True]

# checkpoint-15-6-three-verdicts
g = sqrt(x)/(x + 1)
assert sp.simplify(sp.diff(g, x) - (1 - x)/(2*sqrt(x)*(x + 1)**2)) == 0
assert sp.limit(g*sqrt(x), x, oo) == 1 and sp.limit((x + 1)/x**3*x**2, x, oo) == 1
assert sp.limit(x/sqrt(x**2 + 1), x, oo) == 1

# aside-15-6-coin-chooses-signs
squares = [(F(p) + F(r, 2))**2 for p, r in product((1, -1), repeat=2)]
assert sorted(squares) == [F(1, 4), F(1, 4), F(9, 4), F(9, 4)] and sum(squares)/4 == F(5, 4)
cube = [(p + F(r, 2) + F(t, 3))**2 for p, r, t in product((1, -1), repeat=3)]
assert sum(cube)/8 == 1 + F(1, 4) + F(1, 9)
assert math.pi**2/6 < 1.65 and close(math.sqrt(1.65), 1.28, 0.005)

# density of the random harmonic series at 2: (1/pi) * integral of cos(2t) * prod cos(t/k)
import mpmath as mp
mp.mp.dps = 60
log_cos = [mp.mpf(2)**(2*j - 1)*(mp.mpf(4)**j - 1)*abs(mp.bernoulli(2*j))/(j*mp.factorial(2*j))
           for j in range(1, 40)]
tails = [mp.zeta(2*j, 401) for j in range(1, 40)]
def char(t):
    p = mp.mpf(1)
    for j in range(1, 401):
        p *= mp.cos(t/j)
    return p*mp.exp(-mp.fsum(c*t**(2*(i + 1))*z for i, (c, z) in enumerate(zip(log_cos, tails))))
step = mp.mpf(1)/4
density = step/mp.pi*(mp.mpf(1)/2 + mp.fsum(mp.cos(2*j*step)*char(j*step) for j in range(1, 561)))
assert 0 < mp.mpf(1)/8 - density < mp.mpf(10)**-42
mp.mp.dps = 15

# a factorial in the numerator: smallest term
fac = [F(math.factorial(j), 10**j) for j in range(0, 40)]
assert min(fac) == fac[9] == fac[10] and close(fac[10], 0.00036, 5e-6)

# checkpoint-15-6-ratio-geometric
p5 = [F(5**j, math.factorial(j)) for j in range(0, 60)]
assert max(p5) == p5[4] == p5[5] == F(625, 24) and close(p5[4], 26.04, 0.005)
assert F(5, 10) == F(1, 2) and F(5, 9) > F(1, 2)
assert close(p5[9], 5.38, 0.005) and sum(p5[10:]) < p5[9]

# checkpoint-15-6-root-kth-power
assert sp.limit((x/(x + 1))**x, x, oo) == exp(-1) and close(math.exp(-1), 0.368, 5e-4)

# exr-dirichlet-abel
cosines = [round(math.cos(j*math.pi/2)) for j in range(1, 9)]
run = [sum(cosines[:j]) for j in range(1, 9)]
assert cosines == [0, -1, 0, 1]*2 and run == [0, -1, -1, 0]*2

# checkpoint-15-6-l-equals-one
r = lambda j: F(j*j + 1, j**4 + j)
assert all(r(j + 1) < r(j) for j in range(1, 300))
assert sp.limit((x**2 + 1)*x**2/(x**4 + x), x, oo) == 1

# ---------------------------------------------------------------- 15.7
# checkpoint-15-7-order-matters
block = lambda m: F(1, 2*m - 1) + F(1, 2*m) - F(1, m)
assert [sum(block(j) for j in range(1, m + 1)) for m in (1, 2, 3)] == [F(1, 2), F(7, 12), F(37, 60)]
assert all(block(m) == F(1, 2*m - 1) - F(1, 2*m) > 0 for m in range(1, 50))

# R = (3/2) L, numerical values
assert close(1.5*math.log(2), 1.040, 5e-4)

# checkpoint-15-7-same-terms-new-sum
tri = lambda m: F(1, 2*m - 1) - F(1, 4*m - 2) - F(1, 4*m)
assert tri(1) == 1 - F(1, 2) - F(1, 4) and tri(3) == F(1, 5) - F(1, 10) - F(1, 12)
assert all(sum(tri(j) for j in range(1, m + 1)) == alt(2*m)/2 for m in range(1, 25))

# checkpoint-15-7-riemann-idea
total, i, j, used, sums = F(0), 1, 2, [], []
for _ in range(10):
    if total <= 1:
        term, i = F(1, i), i + 2
    else:
        term, j = F(-1, j), j + 2
    total += term
    used.append(term), sums.append(round(float(total), 3))
assert used == [1, F(1, 3), F(-1, 2), F(1, 5), F(-1, 4), F(1, 7), F(1, 9), F(-1, 6), F(1, 11), F(1, 13)]
assert sums == [1, 1.333, 0.833, 1.033, 0.783, 0.926, 1.037, 0.871, 0.962, 1.038]

# aside-15-7-energy-of-salt: shell counts, partial sums, cubes
shells = {}
for v in product(range(-3, 4), repeat=3):
    d = sum(c*c for c in v)
    if 0 < d <= 5:
        shells[d] = shells.get(d, 0) + 1
assert shells == {1: 6, 2: 12, 3: 8, 4: 6, 5: 24}
s, seen = 0.0, []
for d in range(1, 6):
    s += (-1)**(d + 1)*shells[d]/math.sqrt(d)
    seen.append(s)
assert all(close(u, v, 0.006) for u, v in zip(seen, [6, -2.49, 2.13, -0.87, 9.87]))
assert close(2*math.log(2), 1.386, 5e-4)
def cube_sum(m):
    return -math.fsum((-1)**(a + b + c)/math.sqrt(a*a + b*b + c*c)
                      for a, b, c in product(range(-m, m + 1), repeat=3) if (a, b, c) != (0, 0, 0))
c1, c2, c3 = cube_sum(12), cube_sum(13), cube_sum(14)
assert close((c1 + 2*c2 + c3)/4, 1.7476, 2e-4)
assert all(abs(sum((-1)**(a + b + c) for a, b, c in product(range(-m, m + 1), repeat=3))) == 1 for m in (1, 2, 3))

# checkpoint-15-7-late-tail
assert 1/(1 + F(1, 2)) == F(2, 3) and F(1, 2**11)/(1 - F(1, 2)) == F(1, 1024)

# ---------------------------------------------------------------- 15.8
# checkpoint-15-8-term-test-trap
assert sp.limit(sp.sin(1/x)*x, x, oo) == 1 and sp.limit(sp.sin(1/x**2)*x**2, x, oo) == 1

# aside-15-8-strike-out-every-nine
assert sum("9" in str(j) for j in range(1, 101)) == 19
for d in (1, 2, 3, 4):
    assert sum("9" not in str(j) for j in range(10**(d - 1), 10**d)) == 8*9**(d - 1)
assert 8/(1 - F(9, 10)) == 80 and F(8*9**4, 9*10**4) == F(8, 9)*F(9, 10)**4
assert close(8/9*0.9**99*1e6, 26, 0.5)

# checkpoint-15-8-hypotheses-are-the-test
assert F(1, 2)*F(1, 2)/(1 - F(1, 2)) == F(1, 2)

# checkpoint-15-8-failed-hypothesis
bk = [F(2 + (-1)**j, j*j) for j in range(1, 7)]
assert bk == [1, F(3, 4), F(1, 9), F(3, 16), F(1, 25), F(1, 12)]

# checkpoint-15-8-tests-control-partial-sums
assert sp.limit(sp.cos(1/x), x, oo) == 1 and sp.limit((2*x**2 + 1)*x/(x**3 + 4), x, oo) == 2
cb = lambda j: F(math.factorial(j)**2, math.factorial(2*j))
assert all(cb(j + 1)/cb(j) == F(j + 1, 2*(2*j + 1)) for j in range(1, 20))
assert sp.limit((x + 1)/(2*(2*x + 1)), x, oo) == R(1, 4)

# ---------------------------------------------------------------- 15.9
# checkpoint-15-9-sequence-versus-series and checkpoint-15-9-series-become-functions
assert 1/(1 - F(3, 4)) == 4 and 1/(1 - F(1, 2)) == 2 and 1/(1 + F(1, 3)) == F(3, 4) and F(1, 1 - 2) == -1

# ---------------------------------------------------------------- contraction iteration
# checkpoint-15-contraction-which-iteration
T = 1/(1 + x**2)
top = abs(sp.diff(T, x)).subs(x, 1/sqrt(3))
assert sp.simplify(top - 3*sqrt(3)/8) == 0 and close(top, 0.65, 0.001)
assert sp.simplify(sp.diff(T, x, 2).subs(x, 1/sqrt(3))) == 0
root = float(sp.nsolve(x**3 + x - 1, x, 0.7))
assert close(root, 0.68, 0.005) and close(3*root**2, 1.4, 0.05)
for m in (lambda s: 1/(1 + s*s), lambda s: 1 - s**3, lambda s: s**3 + 2*s - 1, lambda s: (1 - s)**(1/3)):
    assert close(m(root), root, 1e-9)

# error factor for q = 0.99
assert F(99, 100)/(1 - F(99, 100)) == 99

# aside-15-contraction-map-on-the-floor
u, steps = F(10), []
for _ in range(3):
    u = 3 + u/50
    steps.append(u)
fixed = F(150, 49)
assert steps == [F(16, 5), F(383, 125), 3 + F(383, 6250)] and steps[2] == F(306128, 100000)
assert 3 + fixed/50 == fixed and close(fixed, 3.0612, 5e-5)
assert close(1000*(steps[2] - fixed), 0.06, 0.005)
w = complex(2.2, 0.7)/(1 - 0.42*complex(math.cos(math.radians(25)), math.sin(math.radians(25))))
assert close(w.real, 2.983, 0.002) and close(w.imag, 1.985, 0.002)

# cosine example: residual bound at 0.74
res = 0.74 - math.cos(0.74)
assert close(res, 0.00153, 5e-6) and res/0.15 < 0.0103

# checkpoint-15-contraction-sqrt-two
v, its = F(1), []
for _ in range(3):
    v = (v + 2)/(v + 1)
    its.append(v)
assert its == [F(3, 2), F(7, 5), F(17, 12)] and abs(its[2] - its[1]) == F(1, 60)
assert F(1, 60)/3 == F(1, 180) and close(F(1, 180), 0.0056, 5e-5)
assert close(abs(its[2] - math.sqrt(2)), 0.0025, 5e-5)

# exr-contraction-error
assert F(2, 3)/(1 - F(1, 3)) == 1 and 3**12 == 531441 < 10**6 < 3**13 == 1594323

print("ch15: all checks passed")
