"""Jensen-type polynomials in the f_k basis (Experiment 006-B addendum).

J_{d,n}(t) = sum_{j=0}^d C(d,j) (-1)^j c_{2(n+j)} f_{2j}(t/2),
using c_{2n} from c2n.json (Romik (3.3), 60 digits).
J is even, so hyperbolicity in t <=> all roots u=t^2 are real and >= 0.
Numerical exploration only (80-digit mpmath); not a proof.
Also tests the geometric kernel alpha_j = rho^j, rho > 0.
"""
import json
from math import comb
import mpmath as mp

mp.mp.dps = 80
cs = [mp.mpf(s) for s in json.load(open("c2n.json"))]

# f_k coefficient lists, low -> high, exact rationals as mpf
F = [[mp.mpf(1)], [mp.mpf(0), mp.mpf(2)]]
for n in range(2, 81):
    a = [mp.mpf(0)] + [2 * c for c in F[-1]]
    b = F[-2] + [mp.mpf(0)] * (len(a) - len(F[-2]))
    F.append([(x - mp.mpf(2 * n - 1) / 2 * y) / n for x, y in zip(a, b)])


def u_roots(d, alpha):
    """Roots in u=t^2 of sum_j C(d,j)(-1)^j alpha_j f_{2j}(t/2)."""
    out = [mp.mpf(0)] * (2 * d + 1)
    for j in range(d + 1):
        coef = comb(d, j) * ((-1) ** j) * alpha[j]
        for k, v in enumerate(F[2 * j]):
            out[k] += coef * v / mp.mpf(2) ** k
    uco = [out[2 * i] for i in range(d + 1)]
    return mp.polyroots(uco[::-1], maxsteps=500, extraprec=400)


def hyperbolic(d, alpha):
    roots = u_roots(d, alpha)
    return all(abs(mp.im(z)) < mp.mpf(10) ** -25 and mp.re(z) >= -mp.mpf(10) ** -25
               for z in roots)


print("== J_{d,n} from Xi's c_{2n} (Y = hyperbolic) ==")
for d in range(1, 11):
    row = "".join(
        "Y" if hyperbolic(d, [cs[n + j] / cs[n] for j in range(d + 1)]) else "."
        for n in range(0, 41 - d)
    )
    print(f"d={d:2d} n=0..{40 - d}: {row}")

print("\n== geometric kernel alpha_j = rho^j ==")
for d in range(1, 13):
    res = []
    for rho in ["0.001", "0.01", "0.1", "0.3", "0.5", "0.7", "0.9",
                "0.99", "1", "1.1", "1.5", "2"]:
        ok = hyperbolic(d, [mp.mpf(rho) ** j for j in range(d + 1)])
        res.append(f"{rho}:{'Y' if ok else '.'}")
    print(d, " ".join(res))

print("\n== sample positive t-roots ==")
for d, n in [(3, 0), (5, 20), (8, 20), (10, 30)]:
    roots = u_roots(d, [cs[n + j] / cs[n] for j in range(d + 1)])
    troots = [mp.nstr(mp.sqrt(z), 8) for z in sorted(roots, key=lambda z: mp.re(z))]
    print(f"d={d} n={n}: {troots}")
