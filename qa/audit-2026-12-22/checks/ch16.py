"""Checks for the numbers and formulas added to Chapter 16 in the December 2026 revision."""
import math
from fractions import Fraction as Fr

import mpmath as mp
import sympy as sp
from sympy import Rational as R, atan, cos, exp, ln, pi, sin, sqrt

mp.mp.dps = 40
x, t, u, n, a, v, c, m = sp.symbols("x t u n a v c m", real=True)


def close(value, target, tol):
    return abs(float(value) - target) <= tol


def ser(expr, var, order, at=0):
    """Taylor polynomial through the given order."""
    return sp.series(expr, var, at, order + 1).removeO()


# ---------------------------------------------------------------- 16.1
# checkpoint-16-1-infinite-polynomial-needs-domain
p = 1 + x + x**2 + x**3
assert p.subs(x, R(-1, 3)) == R(20, 27) and 1/(1 + R(1, 3)) == R(3, 4) and p.subs(x, R(3, 2)) == R(65, 8)
# aside-16-1-minus-one-in-a-computer
assert sum(2**k for k in range(8)) == 255 == 0b11111111 and (255 + 1) % 256 == 0
assert 1 + 4 + 16 + 64 == 0b01010101 and 3*85 == 255 and R(1, 1 - 4) == R(-1, 3)
# checkpoint-16-1-why-a-center: |x+1|<4
assert (-5 + 3)/2 == -1 and abs(-5 + 1) == abs(3 + 1) == 4
# checkpoint-16-1-why-an-interval: distances to the center 2
assert [abs(q - 2) for q in (5, -3, 0, -1, 6, 8)] == [3, 5, 2, 3, 4, 6]
# checkpoint-16-1-hidden-factor-radius and checkpoint-16-1-complete-interval: limiting ratios
N = sp.symbols("N", positive=True)
assert sp.limit(N/(N + 1)/2, N, sp.oo) == R(1, 2)
assert sp.limit(sqrt(N/(N + 1))/3, N, sp.oo) == R(1, 3)

# ---------------------------------------------------------------- 16.2
# checkpoint-16-2-algebra-like-polynomials
assert 1/(1 - R(2, 3)) == 3
# aside-16-2-fibonacci-in-one-over-89
fib = [1, 1]
while len(fib) < 60:
    fib.append(fib[-1] + fib[-2])
assert sp.expand(ser(1/(1 - x - x**2), x, 7) - sum(fib[k]*x**k for k in range(8))) == 0
assert all(fib[k] <= 2**k for k in range(60))
assert str(mp.mpf(1)/89).startswith("0.01123595505")
assert abs(sum(mp.mpf(fib[k])/mp.mpf(10)**(k + 2) for k in range(60)) - mp.mpf(1)/89) < 1e-20
assert mp.nstr(mp.mpf(1)/9899, 12, min_fixed=-10).startswith("0.00010102030508")
# checkpoint-16-2-collect-a-coefficient
prod = sp.expand((1 + 2*x + 3*x**2 + 4*x**3)*(1 - x + x**2 - x**3))
assert [prod.coeff(x, k) for k in range(4)] == [1, 1, 2, 2]
# checkpoint-16-2-termwise-integration
assert sp.simplify(sp.diff(x/(1 - x), x) - 1/(1 - x)**2) == 0 and (1/(1 - x)**2).subs(x, R(1, 2)) == 4
# checkpoint-16-2-safety-margin
assert 10*0.9**88 < 0.001 < 10*0.9**87 and close(math.log(1e-4)/math.log(0.9), 87.4, 0.05)

# ---------------------------------------------------------------- 16.3
# checkpoint-16-3-geometric-seed
S3 = lambda q: 1 + q + q**2 + q**3
assert 2 - S3(Fr(1, 2)) == Fr(1, 8) and S3(-2) == -5 and Fr(1, 3) + 5 == Fr(16, 3)
# checkpoint-16-3-machine-from-geometry
assert sp.expand(ser(1/(1 + 4*x**2), x, 6) - (1 - 4*x**2 + 16*x**4 - 64*x**6)) == 0
# checkpoint-16-3-sum-of-n-over-powers
g = x/(1 - x)**2
assert g.subs(x, R(1, 2)) == 2 and g.subs(x, R(1, 10)) == R(10, 81)
assert str(mp.mpf(10)/81).startswith("0.1234567901")
# checkpoint-16-3-log-endpoints
assert Fr(1, 98 + 2) <= Fr(1, 100) < Fr(1, 97 + 2)
s4 = sum(Fr(1, k*2**k) for k in range(1, 5))
assert close(s4, 0.6823, 5e-5) and math.log(2) - float(s4) < 0.011
# aside-16-3-kerala-correction
S = lambda k: sum(mp.mpf((-1)**j)/(2*j + 1) for j in range(k))
assert mp.nstr(4*S(10), 6).startswith("3.0418") and mp.nstr(4*(S(10) + mp.mpf(1)/40), 6).startswith("3.1418")
assert Fr(10**2 + 1, 4*10**3 + 50) == Fr(101, 4050) and Fr(10, 4*27 + 15) == Fr(10, 123)
sharp = 4*(S(10) + mp.mpf(101)/4050)
assert abs(sharp - mp.mpf("3.1415927")) < 1e-8 and 1.5e7 < 1/abs(sharp - mp.pi) < 2.5e7
assert abs(4*(S(3) - mp.mpf(10)/123) - mp.pi) < 2e-4
# checkpoint-16-3-arctan-substitution
assert sp.expand(ser(atan(2*x), x, 5) - (2*x - 8*x**3/3 + 32*x**5/5)) == 0
assert close(0.2 - 0.008/3, 0.197333, 5e-7) and close(0.2**5/5, 0.000064, 1e-9) and close(math.atan(0.2), 0.197396, 5e-7)
# aside-16-3-machin-hundred-digits
assert Fr(2, 5)/(1 - Fr(1, 25)) == Fr(5, 12) and Fr(5, 6)/(1 - Fr(25, 144)) == Fr(120, 119)
assert (Fr(120, 119) - 1)/(1 + Fr(120, 119)) == Fr(1, 239) and 239**2 > 57000
mp.mp.dps = 130
assert abs(16*mp.atan(mp.mpf(1)/5) - 4*mp.atan(mp.mpf(1)/239) - mp.pi) < mp.mpf(10)**-120
for scale, base, terms in ((16, 5, 71), (4, 239, 21)):
    bound = lambda k: mp.mpf(scale)/((2*k + 1)*mp.mpf(base)**(2*k + 1))
    assert bound(terms) < mp.mpf(10)**-100 <= bound(terms - 1)
mp.mp.dps = 40
# checkpoint-16-3-series-as-computation
assert 1/(2*500000 + 1) < 1e-6 <= 1/(2*499999 + 1)
assert close(1/(9*19683), 5.6e-6, 1e-7) and close(1/(11*177147), 5.1e-7, 1e-8)

# ---------------------------------------------------------------- 16.4
# example for sqrt(1.1), ln(1.2), and e^x at 0.1 and 3
assert close(math.sqrt(1.1), 1.0488088, 5e-8) and close(1.0488125 - math.sqrt(1.1), 3.7e-6, 1e-7)
assert close(math.log(1.2), 0.182321, 1e-6) and close(0.2 - 0.02 + 0.008/3 - math.log(1.2), 0.0003, 5e-5)
assert close(1.105, 1.105, 0) and close(math.exp(0.1), 1.10517, 1e-5) and 1 + 3 + 4.5 == 8.5 and close(math.exp(3), 20.0855, 1e-4)
# checkpoint-16-4-matching-derivatives
P = 3 - 2*t + 5*t**2
assert [sp.diff(P, t, k).subs(t, 0) for k in range(3)] == [3, -2, 10] and P.subs(t, R(1, 10)) == R(285, 100)
# checkpoint-16-4-what-each-term-does
assert close(math.sqrt(1.1) - 1.05, -0.00119, 5e-6) and close(math.sqrt(1.1) - 1.04875, 0.0000588, 5e-8)
assert 0.01/8 == 0.00125 and close(0.001/16, 0.0000625, 1e-12)
# aside-16-4-marble-in-a-bowl: circle x^2 = 2ry - y^2 against the parabola x^2 = y
r, y = sp.symbols("r y", positive=True)
assert sp.expand(ser(1 - sqrt(1 - u**2), u, 2) - u**2/2) == 0
assert sp.solve(sp.Eq(2*r*y - y**2, y), y) == [2*r - 1]
assert close(2*0.9 - 1.24, 0.56, 1e-12) and close(math.sqrt(0.56), 0.74833, 1e-5)
yc = 1.06
assert close(math.hypot(math.sqrt(0.56), 0.56 - yc), 0.9, 1e-12)
assert min(math.hypot(q/1000, (q/1000)**2 - yc) for q in range(-2000, 2001)) > 0.9 - 1e-6
# checkpoint-16-4-why-factorials
T4 = 5 - (x - 2)**2 + 3*(x - 2)**3 + (x - 2)**4/8
assert [sp.diff(T4, x, k).subs(x, 2) for k in range(5)] == [5, 0, -2, 18, 3]
# checkpoint-16-4-find-the-slip
T2 = 2 + (x - 4)/4 - (x - 4)**2/64
assert sp.expand(ser(sqrt(x), x, 2, 4) - T2) == 0
assert T2.subs(x, R(41, 10)) == R(202484375, 10**8) and close(math.sqrt(4.1), 2.02484567, 1e-8)
# checkpoint-16-4-sine-from-its-peak
assert [sp.diff(sin(x), x, k).subs(x, pi/2) for k in range(5)] == [1, 0, -1, 0, 1]
# checkpoint-16-4-local-not-global
assert close(math.cos(0.1) - 0.995, 0.000004, 5e-7) and 1 - 9/2 == -3.5 and close(math.cos(3), -0.989992, 1e-6)

# ---------------------------------------------------------------- 16.5
# checkpoint-16-5-error-term-matters
r1, r2 = 2.71828 - 2.5, 1.64872 - 1.625
assert close(r1, 0.21828, 1e-9) and close(r2, 0.02372, 1e-9) and close(r1/r2, 9.2, 0.01)
# ex-...-1: true error of the degree 7 estimate of e
assert close(math.e - sum(1/math.factorial(k) for k in range(8)), 0.000028, 1e-6)
# aside-16-5-e-is-irrational: q! times the tail lies strictly between 0 and 3/(q+1)
for q in range(2, 15):
    tail = mp.factorial(q)*(mp.e - sum(1/mp.factorial(k) for k in range(q + 1)))
    assert 0 < tail < mp.mpf(3)/(q + 1) <= 1
# checkpoint-16-5-what-controls-error
bd = lambda q, k: q**(k + 1)/math.factorial(k + 1)
assert min(k for k in range(30) if bd(0.5, k) < 1e-4) == 5 and min(k for k in range(1, 30) if bd(2, k) < 1e-4) == 10
assert close(bd(0.5, 4), 0.00026, 5e-6) and close(bd(0.5, 5), 0.000022, 5e-7)
assert close(bd(2, 9), 0.00028, 5e-6) and close(bd(2, 10), 0.000051, 5e-7)
# checkpoint-16-5-choose-the-bound
f2 = 1/(4*x**R(3, 2))
assert sp.simplify(sp.diff(sqrt(x), x, 2) + f2) == 0 and f2.subs(x, 4) == R(1, 32)
assert close(f2.subs(x, 5), 0.0224, 5e-5) and close(2.25 - math.sqrt(5), 0.0139, 5e-5) and close(1/64, 0.0156, 5e-5)
# checkpoint-16-5-higher-mean-value
Phi = t**3 - t**2
assert sorted(sp.solve(sp.diff(Phi, t), t)) == [0, R(2, 3)] and sp.solve(sp.diff(Phi, t, 2), t) == [R(1, 3)]
assert 6*R(1, 3)/2 == 1
# checkpoint-16-5-two-error-languages
assert 8 - (1 + 3) == 4 == sp.integrate(6*t*(2 - t), (t, 1, 2)) == 3*R(4, 3)
# integral remainder: the general integration by parts, tested on a sample function
F = exp(2*t)*sin(t)
for k in (1, 2, 3):
    lhs = sp.integrate(sp.expand(sp.diff(F, t, k + 1)*(1 - t)**k/sp.factorial(k)), (t, 0, 1))
    rhs = -sp.diff(F, t, k).subs(t, 0)/sp.factorial(k) + sp.integrate(
        sp.expand(sp.diff(F, t, k)*(1 - t)**(k - 1)/sp.factorial(k - 1)), (t, 0, 1))
    assert abs(sp.N(lhs - rhs, 20)) < 1e-15
# arctan(1/2) and ln(1.1)
assert close(0.5 - 1/24 + 1/160 - math.atan(0.5), 0.00094, 5e-6) and close(math.atan(0.5), 0.463647, 1e-6)
assert close(0.1 - 0.005 + 0.001/3 - 0.0001/4, 0.0953083, 1e-7) and close(math.log(1.1), 0.0953101, 1e-7)
# checkpoint-16-5-first-omitted-term
T3 = lambda q: 1 + q + q**2/2 + q**3/6
assert close(math.exp(0.5) - T3(0.5), 0.00289, 5e-6) and close(0.5**4/24, 0.00260, 5e-6) and 2*0.5**4/24 < 0.0053
assert abs(math.exp(-0.5) - T3(-0.5)) < 0.5**4/24

# ---------------------------------------------------------------- 16.6
# checkpoint-16-6-remainder-to-zero
assert min(k for k in range(2, 30) if bd(2, k) < 0.001) == 9 and close(bd(2, 8), 0.0014, 5e-5) and close(math.exp(-2), 0.1353, 5e-5)
# checkpoint-16-6-everywhere-versus-limited
size = [10**(2*k + 1)/math.factorial(2*k + 1) for k in range(20)]
assert size.index(max(size)) == 4 and close(size[4], 2756, 0.5) and close(size[5]/size[4], 100/110, 1e-12)
assert close(math.sin(10), -0.544, 5e-4)
# aside-16-6-euler-sum-of-squares
s10 = sum(1/k**2 for k in range(1, 11))
assert close(s10, 1.5498, 5e-5) and s10 + 1/11 < math.pi**2/6 < s10 + 1/10
prod2 = 1.0
for k in range(1, 200001):
    prod2 *= 1 - 1/(4*k*k)
assert close(prod2, 2/math.pi, 1e-5)
# checkpoint-16-6-faster-ln-2
assert sp.expand(ser(ln((1 + x)/(1 - x)), x, 5) - 2*(x + x**3/3 + x**5/5)) == 0
est = 2*(1/3 + 1/81 + 1/1215)
assert close(est, 0.693004, 5e-7) and close(math.log(2) - est, 0.00014, 5e-6) and (1 + R(1, 3))/(1 - R(1, 3)) == 2
# alternating harmonic series: number of terms for the same accuracy (error about 1/(2N))
assert 1000 < 1/(2*(math.log(2) - est)) < 10000
# binomial coefficient identity in the proof
q = sp.symbols("q")
for k in range(6):
    b0, b1 = sp.ff(q, k)/sp.factorial(k), sp.ff(q, k + 1)/sp.factorial(k + 1)
    assert sp.expand((k + 1)*b1 + k*b0 - q*b0) == 0
# sqrt(1.1): each term from x/2 on is below one tenth of the previous one
co = [abs(sp.binomial(R(1, 2), k)) for k in range(1, 30)]
assert all(co[k + 1] < co[k] for k in range(len(co) - 1)) and co[4] == R(7, 256)
# checkpoint-16-6-binomial-as-taylor
assert sp.expand(ser((1 + x)**R(1, 3), x, 2) - (1 + x/3 - x**2/9)) == 0
assert close(2*(1 + 1/24 - 1/576), 2.07986, 5e-6) and close(9**(1/3), 2.08008, 5e-6)
# aside-16-6-kinetic-energy
w = sp.symbols("w", positive=True)
assert sp.expand(ser((1 - w)**R(-1, 2), w, 2) - (1 + w/2 + 3*w**2/8)) == 0 and R(3, 8)/R(1, 2) == R(3, 4)
assert close(0.75*(7.7/299792)**2, 5e-10, 1e-11) and close(0.75*0.01, 0.0075, 1e-12)
assert close(0.9**2/2, 0.405, 1e-12) and close(1/math.sqrt(1 - 0.81) - 1, 1.29, 0.005)
# checkpoint-16-6-sixth-derivative
assert sp.diff(sin(x**2), x, 6).subs(x, 0) == -120 and sp.diff(sin(x**2), x, 4).subs(x, 0) == 0

# ---------------------------------------------------------------- 16.7
# estimating e^0.2
assert 1.2214 < math.exp(0.2) < 1.221406
# checkpoint-16-7-choose-the-center
assert 4*(1 + 1/32 - 1/2048) == 4.123046875 and close(math.sqrt(17) - 4.123046875, 0.00006, 2e-6)
assert close(math.log(10.2), math.log(10) + math.log(1.02), 1e-12) and close(math.sin(3), math.sin(math.pi - 3), 1e-12)
# checkpoint-16-7-limits-by-cancellation
assert sp.limit((x*cos(x) - sin(x))/x**3, x, 0) == R(-1, 3)
# checkpoint-16-7-integrals-without-antiderivatives
val = mp.quad(lambda z: mp.sin(z*z), [0, 1])
assert close(val, 0.31027, 5e-6) and close(1/3 - 1/42, 0.30952, 5e-6)
assert abs(float(val) - (1/3 - 1/42)) < 1/1320 < 0.0008 and 11*120 == 1320 and 7*6 == 42
# ex-...-9 Airy: next coefficient and value at 1
assert 180*8*9 == 12960 and 1/12960 < 1e-4 and close(1 + 1/6 + 1/180, 1.17222, 5e-6)
airy = 1 + x**3/6 + x**6/180 + x**9/12960
assert sp.expand(sp.diff(airy, x, 2) - x*airy).coeff(x, 7) == 0
# checkpoint-16-7-series-as-unknown-function
Y = exp(x) - 1 - x
assert sp.simplify(sp.diff(Y, x) - x - Y) == 0 and Y.subs(x, 0) == 0
assert [ser(Y, x, 4).coeff(x, k) for k in range(5)] == [0, 0, R(1, 2), R(1, 6), R(1, 24)]
# checkpoint-16-7-small-angle-range
assert close(math.sqrt(0.06), 0.245, 5e-4) and close(math.degrees(math.sqrt(0.06)), 14, 0.05)
# aside-16-7-pendulum-wide-swing
assert sp.integrate(sin(t)**2, (t, 0, pi/2)) == pi/4
for deg, frac, loss, tol in ((20, 0.0076, 11*60, 15), (4, 0.0003046, 26, 0.5)):
    th = math.radians(deg)
    exact = float(2/mp.pi*mp.ellipk(mp.sin(mp.mpf(th)/2)**2))
    assert close(th**2/16, frac, 5e-5) and abs(exact - (1 + th**2/16)) < 1e-4
    assert close(86400*(1 - 1/exact), loss, tol)
# ex-16-7-distance-to-the-horizon and checkpoint-16-7-lighthouse
Re = 6371000
d = math.sqrt(2*Re*1.7)
assert 4645 < d < 4655 and close(Re*math.acos(Re/(Re + 1.7)), d, 0.05)
assert close(d/Re, 0.0007, 5e-5) and close((d/Re)**2/12, 4e-8, 5e-9) and close(math.sqrt(2*Re)/1000, 3.57, 0.001)
assert close(3.57*math.sqrt(50), 25.2, 0.05) and close(25.2 + 7.14, 32, 0.4) and close(3.57*math.sqrt(54), 26, 0.3)

# ---------------------------------------------------------------- 16.8
# checkpoint-16-8-pointwise-means-each-x
assert [min(k for k in range(1, 1000) if z**k < 0.01) for z in (0.5, 0.9, 0.99)] == [7, 44, 459]
# geometric series: uniform bound for r = 1/2, N = 9
assert Fr(1, 2)**10/Fr(1, 2) == Fr(1, 512)
# checkpoint-16-8-integral-error-bound
app = sum(1/(k*2**k) for k in range(1, 11))
assert close(app, 0.69306, 5e-6) and close(math.log(2) - app, 0.00008, 5e-6)
assert 1/2**10 < 0.001 < 1/2**9
# checkpoint-16-8-spikes-keep-area
for k in (4, 9, 100):
    assert [Fr(1, 2)*Fr(2, k)*h for h in (1, math.isqrt(k), k, k*k)] == [Fr(1, k), Fr(math.isqrt(k), k), 1, k]
# aside-16-8-staircase-length
assert all(k*Fr(1, 2)*Fr(1, k)**2 == Fr(1, 2*k) for k in range(1, 20))
assert all(0 <= Fr(j, 997) - Fr(math.floor(Fr(j, 997)*7), 7) <= Fr(1, 7) for j in range(997))
# checkpoint-16-8-why-power-series-trustworthy
assert close(10*0.9**9, 3.87, 0.005) and close(100*0.9**99, 0.003, 1e-4) and close(1/(1 - 0.9)**2, 100, 1e-9)

# ---------------------------------------------------------------- 16.9
# flat function: value at 0.1, derivatives of the stated form
assert close(mp.exp(-100)*mp.mpf(10)**44, 4, 0.3) and close(math.exp(-1), 0.368, 5e-4)
flat = exp(-1/x**2)
for k in range(1, 5):
    poly = sp.simplify(sp.diff(flat, x, k)/flat).subs(x, 1/u)
    assert sp.Poly(sp.expand(sp.simplify(poly)), u).is_univariate
    assert sp.limit(sp.diff(flat, x, k)/x, x, 0, "+") == 0
# aside-16-9-smooth-start
W = lambda z: mp.exp(-1/mp.mpf(z)**2) if z > 0 else mp.mpf(0)
sm = lambda z: W(z)/(W(z) + W(1 - z))
assert all(abs(sm(k/40) + sm(1 - k/40) - 1) < 1e-15 for k in range(-20, 61)) and sm(0.5) == 0.5
cub = 3*t**2 - 2*t**3
assert sp.expand(sp.diff(cub, t, 2) - (6 - 12*t)) == 0 and [sp.diff(cub, t).subs(t, e) for e in (0, 1)] == [0, 0]
# F_n - |x| bound
assert all(0 <= math.sqrt(z*z + 1/k) - abs(z) <= 1/math.sqrt(k) + 1e-15 for k in (1, 7, 50) for z in [j/50 for j in range(-50, 51)])
# checkpoint-16-9-endpoints-not-interior: coefficient of the derivative at x = 2 is half of (-1)^n / ln n
assert all(close(k*2**(k - 1)/(2**k*k*math.log(k)), 0.5/math.log(k), 1e-12) for k in range(2, 40))
# checkpoint-16-9-termwise-needs-hypotheses
kk = sp.symbols("k", positive=True)
assert sp.diff(sin(kk**2*x)/kk, x).subs(x, 0) == kk
# checkpoint-16-9-local-becomes-bad
rec = sum(-R(1, 2)*(-1)**k*((x - 3)/2)**k for k in range(6))
assert sp.expand(ser(1/(1 - x), x, 5, 3) - rec) == 0 and -Fr(1, 2)/(1 - Fr(1, 2)) == -1

# ---------------------------------------------------------------- 16.10
# checkpoint-16-10-polynomial-versus-series
L4 = x - x**2/2 + x**3/3 - x**4/4
assert L4.subs(x, R(1, 2)) == R(77, 192) and L4.subs(x, 2) == R(-4, 3)
assert close(77/192, 0.4010, 5e-5) and close(math.log(1.5) - 77/192, 0.0044, 5e-5) and close(math.log(3), 1.098612, 1e-6)
# checkpoint-16-10-error-makes-an-algorithm
rr = 10 - 4*math.pi
assert close(rr, -2.566371, 1e-6)
rr = -math.pi - rr
terms, term = [], rr
for k in range(5):
    terms.append(term)
    term = -term*rr*rr/((2*k + 2)*(2*k + 3))
for got, want in zip(terms, (-0.575222, 0.031722, -0.000525, 0.000004)):
    assert close(got, want, 6e-7)
assert abs(terms[3]) > 1e-6 > abs(terms[4]) and close(abs(terms[4]), 2e-8, 2e-9)
assert close(sum(terms[:4]), -0.544021, 5e-7) and abs(sum(terms[:4]) - math.sin(10)) < 1e-6
# checkpoint-16-10-three-questions
rec = sum(R(1, 5)*(-1)**k*((x - 5)/5)**k for k in range(5))
assert sp.expand(ser(1/x, x, 4, 5) - rec) == 0
# checkpoint-16-10-series-hide-rotation
C, Sn = 1 - 1/2 + 1/24, 1 - 1/6 + 1/120
assert close(C, 0.541667, 5e-7) and close(Sn, 0.841667, 5e-7) and close(C*C + Sn*Sn, 1.0018, 5e-5)
assert 0 < math.hypot(C, Sn) - 1 < 0.001 and [1j**k for k in range(6)] == [1, 1j, -1, -1j, 1, 1j]

# ---------------------------------------------------------------- Additional topics: M-test
# checkpoint-16-add-cosine-majorant
assert Fr(1, 2**10) < Fr(1, 1000) < Fr(1, 2**9)
# aside-16-add-weierstrass-monster
assert 0.5*13 > 1 + 3*math.pi/2 and close(1 + 3*math.pi/2, 5.71, 0.005) and sum(Fr(1, 2**k) for k in range(10, 60)) < Fr(1, 512)
# exr-m-test: tail of 1/n^2 and the exact error x^(N+1)
for k in (1, 5, 20):
    assert math.pi**2/6 - sum(1/j**2 for j in range(1, k + 1)) < 1/k
    assert sp.expand(1 - sum((1 - x)*x**j for j in range(k + 1)) - x**(k + 1)) == 0

# ---------------------------------------------------------------- independent review
# fig-taylor-remainder-gap: gaps of T_1 and T_3 at x = 1
assert close(math.e - 2, 0.72, 5e-3) and close(math.e - 8/3, 0.05, 5e-3)
# e^{3.02}: the terms grow until n = 3
big = [3.02**k/math.factorial(k) for k in range(20)]
assert big.index(max(big)) == 3 and all(big[k] < big[k + 1] for k in range(3))
# horizon: size of h/R
assert close(1.7/6371000, 3e-7, 5e-8)
# Cauchy product against F(x)G(x) at x = 0.3 for 1/(1-x)^2 and 1/(1+x)
dn = [sum((j + 1)*(-1)**(k - j) for j in range(k + 1)) for k in range(80)]
assert close(sum(dk*0.3**k for k, dk in enumerate(dn)), 1/(0.7**2*1.3), 1e-12)
# sin(0.5): Sections 1.6, 16.5, 16.7 use two, three, and four terms
sn = [0.5**(2*k + 1)/math.factorial(2*k + 1)*(-1)**k for k in range(5)]
assert abs(math.sin(0.5) - 0.479166) < 0.0003 and abs(math.sin(0.5) - sum(sn[:3])) < 2e-6
assert 0.479425533 < sum(sn[:4]) < 0.479425534 and 0 < sn[4] < 6e-9 and 0.479425540 > math.sin(0.5) > 0.479425533

print("ch16: all checks passed")
