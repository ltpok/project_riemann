import mpmath as mp, sympy as sp, json
mp.mp.dps=40
# (1) moment representation: c_{2m} =? K * int_0^inf Phi(v) sech^{3/2}(v) tanh^{2m}(v) dv
def omega(x):
    return mp.nsum(lambda k:(2*mp.pi**2*k**4*x**2-3*mp.pi*k**2*x)*mp.e**(-mp.pi*k**2*x),[1,mp.inf])
Phi=lambda v: 2*mp.e**(v/2)*omega(mp.e**(2*v))
C=[mp.mpf(a) for a,_ in json.load(open('c2n_balls.json'))]
for m in [0,1,5]:
    I=mp.quad(lambda v: Phi(v)*mp.sech(v)**1.5*mp.tanh(v)**(2*m),[0,0.5,1,2,4])
    print("m",m,"c/I =",mp.nstr(C[m]/I,20))
# (2) R_d(t)=IS image of (1+X)^d = sum C(d,j) j!/(3/2)_j f_j(t): exact real-root count + squarefree
t=sp.symbols('t'); f=[sp.Integer(1),2*t]
for n in range(2,41): f.append(sp.expand((2*t*f[-1]-sp.Rational(2*n-1,2)*f[-2])/n))
lam=lambda j: sp.factorial(j)/sp.rf(sp.Rational(3,2),j)
for d in [2,3,4,6,8,12,16,20,24,30,40]:
    R=sp.Poly(sp.expand(sum(sp.binomial(d,j)*lam(j)*f[j] for j in range(d+1))),t)
    sqf=sp.degree(sp.gcd(R,R.diff(t)))==0
    print("d",d,"real roots",R.count_roots(),"/",d,"squarefree",sqf,flush=True)
