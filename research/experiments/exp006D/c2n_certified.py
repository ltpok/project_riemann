# Rigorous enclosures of Romik's c_{2m} (eq. 3.3) with Arb ball arithmetic (python-flint).
# c_{2m} = 4*sqrt2 * int_1^inf omega(x) (x+1)^{-3/2} ((x-1)/(x+1))^{2m} dx
# omega(x)=sum_{k>=1} (2pi^2 k^4 x^2 - 3 pi k^2 x) e^{-pi k^2 x}
from flint import arb, acb, ctx
import json, sys
ctx.prec = 256
PI = arb.pi(); L = 40; K = 40
# tail of k-sum for Re x>=0.1, |x|<=45:  sum_{k>K} (2pi^2 k^4 45^2+3pi k^2 45) e^{-0.1 pi k^2} < 1e-200 (checked below)
tb = sum((2*PI**2*k**4*45**2+3*PI*k**2*45)*(-(PI*k*k)/10).exp() for k in range(K+1, K+400))
assert tb < arb("1e-200")
TAILK = arb(0, arb("1e-200"))
def integrand(m):
    def f(x, analytic):
        if not (x.real > arb("0.1")) or not (abs(x) < 45):
            return acb("nan")
        s = acb(0)
        for k in range(1, K+1):
            s += (2*PI**2*k**4*x*x - 3*PI*k*k*x)*(-PI*k*k*x).exp()
        s += acb(TAILK, TAILK)
        y = x + 1
        return s / (y*y.sqrt()) * ((x-1)/y)**(2*m)
    return f
# tail of x-integral on [L,inf): integrand <= 16*sqrt2*pi^2 x^{1/2} e^{-pi x}  (x>=40), and
# int_L^inf x^{1/2}e^{-pi x} <= e^{-pi L}(L/pi+1/pi^2)
TAILX = 16*arb(2).sqrt()*PI**2*(-PI*L).exp()*(arb(L)/PI+1/PI**2)
def c2(m):
    I = acb.integral(integrand(m), 1, L, rel_tol=arb(2)**-200)
    v = 4*arb(2).sqrt()*I.real
    return arb(v.mid(), v.rad() + 4*arb(2).sqrt()*TAILX)
if __name__ == "__main__":
    M = int(sys.argv[1])
    out = []
    for m in range(M+1):
        v = c2(m); out.append([v.mid().str(70, radius=False), v.rad().str(5, radius=False)])
        print(m, v.str(30), "rel.rad", (v.rad()/v).str(3), flush=True)
    json.dump(out, open("c2n_balls.json", "w"), indent=1)
