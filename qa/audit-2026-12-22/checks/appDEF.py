"""Checks for Appendices D, E, and F. Run from the project root."""
import contextlib
import glob
import io
import math
import random
from decimal import Decimal, localcontext
from fractions import Fraction as Fr

import matplotlib
import mpmath as mp
import sympy as sp
from lxml import etree

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

plt.show = lambda *a, **k: plt.close("all")
close = lambda a, b, tol: abs(a - b) <= tol  # noqa: E731

# ---------------------------------------------------------------- Appendix D
# D.1 example 1: the larger of 1/2 and (1+U)/2 is in (0,1) and exceeds U < 1
for U in (Fr(-7), Fr(-1), Fr(0), Fr(1, 3), Fr(1, 2), Fr(99, 100)):
    x = max(Fr(1, 2), (1 + U) / 2)
    assert 0 < x < 1 and x > U
# D.1 no rational least upper bound: V = U - (U^2-2)/(U+2)
u = sp.symbols("u", positive=True)
V = u - (u**2 - 2) / (u + 2)
assert sp.simplify(V - (2*u + 2)/(u + 2)) == 0
assert sp.simplify(V**2 - 2 - 2*(u**2 - 2)/(u + 2)**2) == 0
assert V.subs(u, sp.Rational(3, 2)) == sp.Rational(10, 7) and Fr(10, 7)**2 > 2
assert V.subs(u, sp.Rational(7, 5)) > sp.Rational(7, 5)
# checkpoint-d-1-alternating-set
T = [Fr((-1)**n) + Fr(1, n) for n in range(1, 2001)]
assert T[:6] == [Fr(0), Fr(3, 2), Fr(-2, 3), Fr(5, 4), Fr(-4, 5), Fr(7, 6)]
assert max(T) == Fr(3, 2) == T[1] and min(T) > -1 and min(T) + 1 < Fr(1, 1000)
# example 4 and aside-d-1-point-nine-repeating
assert 1 - Fr(1, 10**6) < Fr(9999995, 10**7) < 1
assert 1 - Fr(1, 10**6) > Fr(99999, 10**5)
# checkpoint-d-2-first-false-line
b = {n: (-1)**n for n in range(1, 9)}
assert max(b.values()) == 1 and 1 - 0.5 < b[2] <= 1 and b[3] < b[2]
# checkpoint-d-2-nested-near-misses
for n in range(1, 50):
    assert Fr(-1, n) < Fr(-1, n + 1) and 1 + Fr(1, n) > 1 + Fr(1, n + 1)
    assert (1 + Fr(1, n)) - Fr(-1, n) == 1 + Fr(2, n)
# checkpoint-d-3-rational-bisection
assert 1.5**2 - 2 == 0.25


def bisect(f, left, right, steps):
    out = []
    for _ in range(steps):
        mid = (left + right) / 2
        side = "L" if f(mid) > 0 else "R"
        left, right = (left, mid) if side == "L" else (mid, right)
        out.append((left, right, mid, side))
    return out


# D.3 example: table of four bisections, and aside-d-3-phone-book binary digits
p = lambda x: x**3 - x - 1  # noqa: E731
rows = bisect(p, Fr(1), Fr(2), 4)
assert [r[2] for r in rows] == [Fr(3, 2), Fr(5, 4), Fr(11, 8), Fr(21, 16)]
assert [p(r[2]) for r in rows][:3] == [Fr(7, 8), Fr(-19, 64), Fr(115, 512)]
assert round(float(p(rows[3][2])), 9) == -0.051513672
assert rows[3][:2] == (Fr(21, 16), Fr(11, 8)) and "".join(r[3] for r in rows) == "LRLR"
root = float(mp.findroot(lambda t: t**3 - t - 1, 1.3))
assert close(root, 1.32471796, 1e-8) and close(1.34375 - root, 0.019, 1e-4)
assert Fr(1) + Fr(1, 4) + Fr(1, 16) == Fr(13125, 10000)
assert 2**30 == 1073741824 > 10**9 > 2**29 and 2**33 > 8 * 10**9 > 2**32
# checkpoint-d-3-reciprocal-bisection
rec = lambda x: 1 / x if x else Fr(1)  # noqa: E731
rows = bisect(rec, Fr(-1), Fr(2), 40)
assert [r[:2] for r in rows[:3]] == [(Fr(-1), Fr(1, 2)), (Fr(-1, 4), Fr(1, 2)), (Fr(-1, 4), Fr(1, 8))]
assert all(r[0] < 0 < r[1] and r[2] != 0 for r in rows)
# checkpoint-d-4-halving-to-the-maximum
q = lambda x: 4*x - x**2  # noqa: E731
assert (q(1.5), q(2.25), q(2)) == (3.75, 3.9375, 4)
# checkpoint-d-5-shrinking-tolerance
random.seed(3)
for a in (0.1, 0.01, 0.5):
    for _ in range(500):
        x, y = random.uniform(a, 1), random.uniform(a, 1)
        assert abs(1/x - 1/y) <= abs(x - y) / a**2 * (1 + 1e-12)
assert close(0.1**2 * 0.1, 0.001, 1e-15) and close(0.01**2 * 0.1, 0.00001, 1e-15)
# checkpoint-d-5-steep-is-allowed
for _ in range(2000):
    x, y = random.random(), random.random()
    assert abs(math.sqrt(x) - math.sqrt(y)) <= math.sqrt(abs(x - y)) + 1e-15
# D.5: the pairs 1/n, 1/(n+1), and x^2 on [0,10]
assert all(Fr(1, n) - Fr(1, n + 1) == Fr(1, n*(n + 1)) for n in range(2, 60))
# D.6 answers: x^5+x-1, sixteen bisections, 2 + 1/n^2
assert 2**16 == 65536 < 10**5 < 2**17 == 131072
n_ = sp.symbols("n", positive=True)
assert sp.expand((n_ + 1/n_)**2 - n_**2 - 2 - 1/n_**2) == 0

# ---------------------------------------------------------------- Appendix E
BASE = "source/appendices/appE-technology-notes/sections/"


def run_blocks(name):
    """Run every code block of a section; return the output of each block."""
    space, out = {}, []
    for node in etree.parse(glob.glob(BASE + name)[0]).getroot().iter("pre"):
        if node.text.strip()[0].isdigit():  # printed output, not code
            out.append(("OUTPUT", node.text.strip()))
            continue
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            exec(node.text, space)
        out.append(("CODE", buffer.getvalue().strip()))
    return space, out


def table(text):
    return [[float(v) for v in line.split()] for line in text.splitlines()]


# E.1 critical points, wave length, samples per wave
assert close(math.sqrt(2)**3 - 6*math.sqrt(2), -5.657, 1e-3)
assert close(2*math.pi/100, 0.063, 2e-4) and 2*math.pi/100/0.04 < 2 and 0.4/(2*math.pi/100) > 6
# checkpoint-e-1-fifty-hidden-waves
assert all(close(math.cos(100*math.pi*k/50), 1, 1e-9) for k in range(51))
assert all(close(math.cos(100*math.pi*k/100), (-1)**k, 1e-9) for k in range(101))
# aside-e-2-vancouver-index (figures as reported; arithmetic checked)
assert 3000 * 0.0005 == 1.5 and close(1098.892 - 524.811, 574, 0.1) and close(574/470, 1.2, 0.03)
assert 3000 * 470 == 1410000
sums = [abs(sum(random.uniform(-0.0005, 0.0005) for _ in range(1410000))) for _ in range(3)]
assert 0.0005/math.sqrt(3)*math.sqrt(1.41e6) < 0.35 and max(sums) < 1.2
# E.2 example 1: two forms of the quotient in double precision
Q1 = lambda x: (math.sqrt(1 + x) - 1) / x  # noqa: E731
Q2 = lambda x: 1 / (math.sqrt(1 + x) + 1)  # noqa: E731
assert f"{Q1(1e-12):.8f}" == "0.50004445" and f"{Q2(1e-12):.8f}" == "0.50000000"
assert Q1(1e-16) == 0 and Q2(1e-16) == 0.5
# checkpoint-e-2-ten-digit-calculator
with localcontext() as ctx:
    ctx.prec = 30
    assert str((1 + 3*Decimal("1e-9")).sqrt()).startswith("1.00000000149999")
    ctx.prec = 10                                # every operation is rounded to ten digits
    x10 = Decimal("0.000000003")
    r10 = (1 + x10).sqrt()
    assert r10 == Decimal("1.000000001")
    assert (r10 - 1)/x10 == Decimal("0.3333333333")
    assert 1/(r10 + 1) == Decimal("0.4999999998")
# E.2 example 2: errors of the quotient for sin at 1
err = lambda h: abs((math.sin(1 + h) - math.sin(1))/h - math.cos(1))  # noqa: E731
assert close(err(1e-2), 4e-3, 5e-4) and 1e-9 < err(1e-8) < 1e-8 and close(err(1e-14), 4e-3, 5e-4)
# E.2 residual example
assert close((1.1 - 1)**10, 1e-10, 1e-20)
# E.3 syntax statements
from_import = {}
exec("from math import sqrt, sin, exp, log, pi", from_import)
assert math.log(math.e) == 1 and math.log10(100) == 2 and 3 ^ 2 == 1
try:
    eval("3.0^2")
    raise AssertionError("3.0^2 should fail")
except TypeError:
    pass
assert close(math.pi/180, 0.01745, 1e-5) and close(math.sin(30), -0.988, 1e-3)
assert close(math.exp(-3**2), math.e**-9, 1e-12) and close(math.exp(-3)**2, math.e**-6, 1e-12)
# checkpoint-e-3-three-typed-lines
x = 4
assert str(1/2*x) == "2.0" and str(1/(2*x)) == "0.125"
assert str(math.sin(30*math.pi/180)) == "0.49999999999999994" and 3**2 == 9
# E.4 code blocks
space, out = run_blocks("sec-e-4*")
assert out[0][1] == out[1][1], "printed output of experiment 1"
code = [text for kind, text in out if kind == "CODE"]
bis = table(code[1])
assert len(bis) == 20 and close(bis[-1][3], 1.3247180, 5e-8) and abs(bis[-1][3] - root) < 2**-21 < 4.8e-7
mid = table(code[3])
assert [round(r[2], 5) for r in mid[:3]] == [0.00521, 0.0013, 0.00033]
assert all(close(mid[i][2]/mid[i + 1][2], 4, 0.01) for i in range(5))
eul = table(code[5])
assert [close(r[1], 2, 1e-9) for r in table(code[4])] == [True]*4
assert close(eul[2][2], 0.0138, 5e-5) and close(eul[3][2], 0.0068, 5e-5)
newton = table(code[6])
assert close(newton[-1][1], root, 1e-14) and all(abs(r[2]) < 1e-15 for r in newton[5:])
assert close(space["newton_step"](1.5), newton[1][1], 1e-15)
# aside-e-4-tenths-in-binary
assert str(0.1 + 0.2) == "0.30000000000000004" and not 0.1 + 0.2 == 0.3 and 0.5 + 0.25 == 0.75
assert Fr(1, 16) + Fr(1, 32) == Fr(3, 32) and Fr(1, 256) + Fr(1, 512) == Fr(3, 32)/16
assert Fr(3, 32)/(1 - Fr(1, 16)) == Fr(1, 10)
assert Decimal(0.1) > Decimal("0.1") and Decimal(0.2) > Decimal("0.2") and Decimal(0.3) < Decimal("0.3")
assert Fr(0.75) == Fr(3, 4) and Fr(0.6) != Fr(3, 5) and Fr(0.8) != Fr(4, 5)
# checkpoint-e-4-missing-euler-step
assert str(0.3/0.1) == "2.9999999999999996" and int(0.3/0.1) == 2 and round(0.3/0.1) == 3
assert close(space["euler"](0.1, 2)[1], 0.19, 1e-12) and close(space["euler"](0.1, 3)[1], 0.271, 1e-12)
assert close(space["euler"](0.1, 2)[0], 0.2, 1e-12) and close(1 - math.exp(-0.3), 0.259, 5e-4)
# E.5 code blocks
space, out = run_blocks("sec-e-5*")
assert close(space["partial_sums"][-1], 0.68817, 5e-6) and len(space["partial_sums"]) == 100
assert close(math.log(2) - space["partial_sums"][-1], 0.00498, 5e-6) and 1/101 > 0.00498
last = table(out[-1][1])
assert close(last[4][2], 2.49e-8, 1e-10) and close(1/math.factorial(11), 2.51e-8, 1e-10)
# checkpoint-e-5-convergent-series-wrong-answer
st = space["sin_taylor"]
assert close(st(40.0, 70), -0.21, 0.01) and st(40.0, 70) == st(40.0, 80)
assert close(math.sin(40), 0.7451, 5e-5) and close(40 - 12*math.pi, 2.3009, 5e-5)
sizes = {k: 40**k / math.factorial(k) for k in range(1, 120, 2)}
assert max(sizes, key=sizes.get) == 39 and close(sizes[39], 1.5e16, 3e14)
assert close(st(40 - 12*math.pi, 10), math.sin(40), 1e-12) and str(st(40 - 12*math.pi, 10)).startswith("0.745113160479")
small = 40 - 12*math.pi
assert max(small**k / math.factorial(k) for k in range(1, 22, 2)) < 2.31
# E.6 answers
assert (1e16 + 1) - 1e16 == 0
assert close(sum(0.1*(0.05 + 0.1*k)**2 for k in range(10)), 0.3325, 1e-12) and close(1.1**10, 2.593742, 1e-6)
T10 = sum(1/math.factorial(k) for k in range(11))
assert f"{T10:.10f}"[:9] == f"{math.e:.10f}"[:9] == "2.7182818"

# ---------------------------------------------------------------- Appendix F
X = sp.symbols("x", real=True)
xp, k, r, a, bb, A = sp.symbols("x k r a b A", positive=True)


def zero(expr, *points):
    """Symbolic zero test with a numeric check at the given points."""
    if sp.simplify(expr) == 0:
        return True
    free = sorted(expr.free_symbols, key=str)
    return all(abs(complex(expr.subs({s: v + i*0.137 for i, s in enumerate(free)}).evalf(30))) < 1e-18 for v in points)


def D(g, s=X):
    return sp.diff(g, s)


# F.1 general rules
f, g = sp.Function("f")(X), sp.Function("g")(X)
c = sp.symbols("c")
assert D(c) == 0 and zero(D(c*f) - c*D(f)) and zero(D(f + g) - D(f) - D(g)) and zero(D(f - g) - D(f) + D(g))
assert zero(D(f*g) - D(f)*g - f*D(g)) and zero(D(f/g) - (g*D(f) - f*D(g))/g**2)
assert zero(D(sp.sin(X**3)) - sp.cos(X**3)*3*X**2)                 # chain rule
assert zero(D(sp.log(xp), xp) - 1/sp.exp(sp.log(xp)))              # inverse rule with f = exp
# F.1 elementary derivatives
assert zero(sp.diff(xp**r, xp) - r*xp**(r - 1)) and zero(D(sp.exp(k*X)) - k*sp.exp(k*X))
assert zero(D(a**X) - a**X*sp.log(a)) and zero(sp.diff(sp.log(xp)/sp.log(a), xp) - 1/(xp*sp.log(a)))
num = lambda F, t, h=mp.mpf(10)**-12: (F(t + h) - F(t - h))/(2*h)  # noqa: E731
mp.mp.dps = 50
sec, csc, cot = mp.sec, mp.csc, mp.cot
trig = [(mp.sin, mp.cos), (mp.cos, lambda t: -mp.sin(t)), (mp.tan, lambda t: sec(t)**2),
        (cot, lambda t: -csc(t)**2), (sec, lambda t: sec(t)*mp.tan(t)), (csc, lambda t: -csc(t)*cot(t)),
        (lambda t: mp.log(abs(t)), lambda t: 1/t)]
for F, dF in trig:
    for t in (mp.mpf("0.4"), mp.mpf("-1.1"), mp.mpf("2.3")):
        assert abs(num(F, t) - dF(t)) < 1e-18
# F.1 inverse trigonometric derivatives
for t in (mp.mpf("0.3"), mp.mpf("-0.8")):
    assert abs(num(mp.asin, t) - 1/mp.sqrt(1 - t*t)) < 1e-18
    assert abs(num(mp.acos, t) + 1/mp.sqrt(1 - t*t)) < 1e-18
    assert abs(num(mp.atan, t) - 1/(1 + t*t)) < 1e-18
    assert abs(num(lambda s: mp.pi/2 - mp.atan(s), t) + 1/(1 + t*t)) < 1e-18
for t in (mp.mpf("1.7"), mp.mpf("-2.4")):
    assert abs(num(lambda s: mp.acos(1/s), t) - 1/(abs(t)*mp.sqrt(t*t - 1))) < 1e-18
    assert abs(num(lambda s: mp.asin(1/s), t) + 1/(abs(t)*mp.sqrt(t*t - 1))) < 1e-18

# F.2 antiderivatives, checked by differentiating numerically at points of each domain piece
ln, AA, KK, RR = mp.log, mp.mpf("1.3"), mp.mpf("0.7"), mp.mpf("2.4")
anti = [
    (lambda t: t**(RR + 1)/(RR + 1), lambda t: t**RR, (0.5, 2)),
    (lambda t: t**(-2)/(-2), lambda t: t**(-3), (-1.5, 2)),
    (lambda t: ln(abs(t)), lambda t: 1/t, (-1.5, 2)),
    (lambda t: mp.exp(KK*t)/KK, lambda t: mp.exp(KK*t), (-1, 2)),
    (lambda t: AA**t/ln(AA), lambda t: AA**t, (-1, 2)),
    (lambda t: ln(abs(t*t - 3)), lambda t: 2*t/(t*t - 3), (1, 2)),
    (lambda t: -mp.cos(t), mp.sin, (1, 2)), (mp.sin, mp.cos, (1, 2)),
    (mp.tan, lambda t: sec(t)**2, (1, 2)), (lambda t: -cot(t), lambda t: csc(t)**2, (-1, 2)),
    (sec, lambda t: sec(t)*mp.tan(t), (1, 2)), (lambda t: -csc(t), lambda t: csc(t)*cot(t), (-1, 2)),
    (lambda t: -ln(abs(mp.cos(t))), mp.tan, (1, 2)), (lambda t: ln(abs(mp.sin(t))), cot, (-1, 2)),
    (lambda t: ln(abs(sec(t) + mp.tan(t))), sec, (1, 2, 4)),
    (lambda t: ln(abs(csc(t) - cot(t))), csc, (-1, 2, 4)),
    (lambda t: -mp.cos(KK*t)/KK, lambda t: mp.sin(KK*t), (1, 2)),
    (lambda t: mp.sin(KK*t)/KK, lambda t: mp.cos(KK*t), (1, 2)),
    (lambda t: mp.atan(t/AA)/AA, lambda t: 1/(AA**2 + t*t), (-1, 2)),
    (lambda t: mp.asin(t/AA), lambda t: 1/mp.sqrt(AA**2 - t*t), (-1, 1.2)),
    (lambda t: ln(abs((t - AA)/(t + AA)))/(2*AA), lambda t: 1/(t*t - AA**2), (-2, 0.5, 3)),
    (lambda t: ln(abs((AA + t)/(AA - t)))/(2*AA), lambda t: 1/(AA**2 - t*t), (-2, 0.5, 3)),
    (lambda t: ln(abs(t + mp.sqrt(t*t + AA**2))), lambda t: 1/mp.sqrt(t*t + AA**2), (-2, 3)),
    (lambda t: ln(abs(t + mp.sqrt(t*t - AA**2))), lambda t: 1/mp.sqrt(t*t - AA**2), (-2, 3)),
]
for F, fn, pts in anti:
    for t in pts:
        t = mp.mpf(t)
        assert abs(num(F, t) - fn(t)) < 1e-15, (t, num(F, t), fn(t))
# F.2 definite rules: linearity, orientation, additivity, FTC, substitution, parts
I = lambda fn, lo, hi: mp.quad(fn, [lo, hi])  # noqa: E731
assert abs(I(lambda t: 2*mp.sin(t) - 3*mp.exp(t), 0, 1) - 2*I(mp.sin, 0, 1) + 3*I(mp.exp, 0, 1)) < 1e-25
assert abs(I(mp.exp, 1, 0) + I(mp.exp, 0, 1)) < 1e-25 and abs(I(mp.exp, 0, 3) + I(mp.exp, 3, 1) - I(mp.exp, 0, 1)) < 1e-25
assert abs(I(lambda t: mp.cos(t*t)*2*t, 1, 2) - I(mp.cos, 1, 4)) < 1e-25
assert abs(I(lambda t: t*mp.exp(t), 0, 2) - (2*mp.exp(2) - I(mp.exp, 0, 2))) < 1e-25
# F.2 trigonometric identities used by the substitutions
for t in (mp.mpf("0.4"), mp.mpf("1.2")):
    assert abs(1 - mp.sin(t)**2 - mp.cos(t)**2) < 1e-40 and abs(1 + mp.tan(t)**2 - sec(t)**2) < 1e-40
# F.2 partial fraction forms: one example with a repeated linear and a repeated quadratic factor
pf = sp.apart((X**4 + 3*X + 2)/((X - 1)**2*(X**2 + 1)**2), X)
co = sp.symbols("a1 a2 b1 c1 b2 c2")
form = co[0]/(X-1) + co[1]/(X-1)**2 + (co[2]*X+co[3])/(X**2+1) + (co[4]*X+co[5])/(X**2+1)**2
eqs = sp.Poly(sp.together(form - pf).as_numer_denom()[0], X).coeffs()
assert len(sp.solve(eqs, co, dict=True)) == 1

# F.3 Maclaurin series: coefficients
z, pw = sp.symbols("z p")
N = 9


def same(fn, coeff):
    ser = sp.series(fn, z, 0, N).removeO()
    return all(sp.simplify(ser.coeff(z, i) - coeff(i)) == 0 for i in range(N))


fac = sp.factorial
assert same(sp.exp(z), lambda i: 1/fac(i))
assert same(sp.sin(z), lambda i: sp.Integer(-1)**((i-1)//2)/fac(i) if i % 2 else 0)
assert same(sp.cos(z), lambda i: 0 if i % 2 else sp.Integer(-1)**(i//2)/fac(i))
assert same(1/(1-z), lambda i: 1) and same(1/(1+z), lambda i: (-1)**i)
assert same(sp.log(1+z), lambda i: sp.Rational((-1)**(i+1), i) if i else 0)
assert same(sp.log(1-z), lambda i: sp.Rational(-1, i) if i else 0)
assert same(sp.atan(z), lambda i: sp.Rational((-1)**((i-1)//2), i) if i % 2 else 0)
bino = [1, pw, pw*(pw-1)/2, pw*(pw-1)*(pw-2)/6]
assert all(sp.simplify(sp.diff((1+z)**pw, z, i).subs(z, 0)/fac(i) - bino[i]) == 0 for i in range(4))
# F.3 endpoint claims: sums at included endpoints
mp.mp.dps = 20
assert abs(mp.nsum(lambda n: (-1)**(int(n)+1)/n, [1, mp.inf]) - mp.log(2)) < 1e-12        # ln(1+x), x = 1
assert abs(mp.nsum(lambda n: -(-1)**int(n)/n, [1, mp.inf]) - mp.log(2)) < 1e-12           # ln(1-x), x = -1
assert abs(mp.nsum(lambda n: (-1)**int(n)/(2*n+1), [0, mp.inf]) - mp.pi/4) < 1e-12        # arctan, x = 1
# F.3 shifted series at a = -1, x = 0.5 (inside |x-a| < |1-a|)
assert abs(mp.nsum(lambda n: mp.mpf(1.5)**n/mp.mpf(2)**(n+1), [0, mp.inf]) - 2) < 1e-10
assert abs(mp.exp(2)*mp.nsum(lambda n: mp.mpf(-0.5)**n/mp.factorial(n), [0, mp.inf]) - mp.exp(1.5)) < 1e-12
# F.3 Lagrange bound, sample: sin with M = 1
for x in (0.5, 2.0, -3.0):
    T5 = x - x**3/6 + x**5/120
    assert abs(math.sin(x) - T5) <= abs(x)**6/720

# F.4 geometric sum, integral-test remainder, alternating bound, ratio and root limits
assert abs(sum(3*0.4**n for n in range(80)) - 3/(1 - 0.4)) < 1e-12
S = math.pi**2/6
for m in (1, 5, 40):
    tail = S - sum(1/n**2 for n in range(1, m + 1))
    assert 1/(m + 1) <= tail <= 1/m
    assert abs(math.log(2) - sum((-1)**(n-1)/n for n in range(1, m + 1))) <= 1/(m + 1)
nn = sp.symbols("n", integer=True, positive=True)
ratio = lambda t: sp.limit(sp.simplify(t.subs(nn, nn + 1)/t), nn, sp.oo)  # noqa: E731
assert ratio(1/nn) == 1 and ratio(1/nn**2) == 1 and ratio(nn/2**nn) == sp.Rational(1, 2)
assert sp.limit((nn**2)**(1/nn), nn, sp.oo) == 1
# F.4 radius from the ratio test: sum (x-a)^n/(n 3^n) has |x-a|/3
assert ratio(1/(nn*3**nn)) == sp.Rational(1, 3)

# F.5 quadrature rules and their error bounds
def rules(fn, lo, hi, n):
    h = Fr(hi - lo, n)
    xs = [lo + j*h for j in range(n + 1)]
    mids = [(xs[j-1] + xs[j])/2 for j in range(1, n + 1)]
    L, R = h*sum(map(fn, xs[:-1])), h*sum(map(fn, xs[1:]))
    M = h*sum(map(fn, mids))
    T_ = h/2*(fn(xs[0]) + fn(xs[-1]) + 2*sum(map(fn, xs[1:-1])))
    S_ = h/3*(fn(xs[0]) + fn(xs[-1]) + 4*sum(fn(xs[j]) for j in range(1, n, 2)) + 2*sum(fn(xs[j]) for j in range(2, n - 1, 2)))
    return L, R, M, T_, S_


lo, hi = Fr(1), Fr(4)
w = hi - lo
for n in (2, 4, 6, 10):
    L, R, *_ = rules(lambda t: t, lo, hi, n)                       # equality case, K = 1
    exact = (hi**2 - lo**2)/2
    assert exact - L == R - exact == w**2/(2*n)
    L, R, M, T_, S_ = rules(lambda t: t**2, lo, hi, n)             # equality case, K = 2
    exact = (hi**3 - lo**3)/3
    assert exact - M == 2*w**3/(24*n**2) and T_ - exact == 2*w**3/(12*n**2)
    assert L <= exact <= R and M <= exact <= T_                    # shape table, increasing and concave up
    assert rules(lambda t: t**3, lo, hi, n)[4] == (hi**4 - lo**4)/4  # Simpson exact for cubics
    S_ = rules(lambda t: t**4, lo, hi, n)[4]                       # equality case, K = 24
    assert S_ - (hi**5 - lo**5)/5 == 24*w**5/(180*n**4)
    L, R, M, T_, S_ = rules(lambda t: -t**2, lo, hi, n)            # decreasing and concave down
    exact = -(hi**3 - lo**3)/3
    assert R <= exact <= L and T_ <= exact <= M

print("appDEF: all checks passed")
