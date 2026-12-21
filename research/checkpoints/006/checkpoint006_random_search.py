import numpy as np, numpy.polynomial.polynomial as P
from fractions import Fraction as F
def fpolys(N):
    ps=[[F(1)],[F(0),F(2)]]
    for n in range(2,N+1):
        a=[F(0)]+[2*c for c in ps[n-1]]
        b=ps[n-2]+[F(0)]*(len(a)-len(ps[n-2]))
        ps.append([ (x-(F(2*n-1,2))*y)/n for x,y in zip(a,b)])
    return ps
fs=fpolys(8)
def poly(coef):
    out=np.zeros(len(coef))
    for k,c in enumerate(coef):
        for j,v in enumerate(fs[k]): out[j]+=c*float(v)
    return out
def realrooted(p,tol=1e-7):
    r=np.roots(p[::-1]); return np.all(abs(r.imag)<tol*(1+abs(r)))
rng=np.random.default_rng(1)
for deg in (3,4,5):
  for r0 in (0.1,0.5,0.9):
    bad=0;tested=0;ex=None
    for _ in range(40000):
        # build real-rooted Q in t, express in f basis by solving
        roots=rng.normal(0,3,deg); q=np.poly(roots)[::-1]
        M=np.array([poly([1 if i==k else 0 for i in range(deg+1)]) for k in range(deg+1)]).T
        b=np.linalg.solve(M,q)          # Q = sum b_k f_k = sum a_k r0^k f_k
        a=b/ r0**np.arange(deg+1)
        p=M@a; tested+=1
        r=np.roots(p[::-1]); im=max(abs(r.imag))
        if im>1e-4*(1+max(abs(r))): bad+=1; ex=ex or (np.round(roots,3),np.round(r,3))
    print(deg,r0,tested,bad,ex)
