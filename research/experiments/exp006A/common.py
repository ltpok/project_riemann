import sympy as sp
t=sp.symbols('t')
def fpolys(N):
    """f_n(t)=P_n^{(3/4)}(t;pi/2), Romik App. A.4 / OEIS A344909:
       f_0=1, f_1=2t, f_n=(2t f_{n-1}-(n-1/2) f_{n-2})/n"""
    fs=[sp.Integer(1),2*t]
    for n in range(2,N+1):
        fs.append(sp.expand((2*t*fs[-1]-(sp.Rational(2*n-1,2))*fs[-2])/n))
    return fs
FS=fpolys(12)
def to_basis(Q,n):
    """exact coefficients b_k with Q=sum b_k f_k (triangular solve)"""
    Q=sp.Poly(sp.expand(Q),t); b=[0]*(n+1); R=Q
    for k in range(n,-1,-1):
        fk=sp.Poly(FS[k],t); c=R.coeff_monomial(t**k)/fk.coeff_monomial(t**k)
        b[k]=sp.nsimplify(c); R=R-sp.Poly(c*FS[k],t)
    assert R.is_zero
    return b
def from_basis(b): return sp.expand(sum(bk*FS[k] for k,bk in enumerate(b)))
def nreal(p):
    """certified count of real roots WITH multiplicity (sympy count_roots = Sturm)"""
    P=sp.Poly(p,t); tot=0
    for fac,m in sp.factor_list(P)[1]: tot+=m*fac.count_roots()
    return tot, P.degree()
