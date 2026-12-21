import numpy as np, json, sys, time
from scipy.optimize import minimize
from common import *
SEED=20261220
fsn=[np.array([float(c) for c in reversed(sp.Poly(f,t).all_coeffs())]) for f in FS]  # low->high
def basis_matrix(n):
    M=np.zeros((n+1,n+1))
    for k in range(n+1): M[:len(fsn[k]),k]=fsn[k]
    return M
def score(x,n,r,M):
    """x = roots of Q (hyperbolic by construction). returns -(nonreality) of P=T_{1/r}Q"""
    q=np.poly(np.sort(x))[::-1]; b=np.linalg.solve(M,q); p=M@(b/r**np.arange(n+1))
    z=np.roots(p[::-1]); s=1+np.max(np.abs(z))
    im=np.max(np.abs(z.imag))/s
    if im>1e-9: return -im
    zr=np.sort(z.real); return np.min(np.diff(zr))/s   # still real: distance from colliding
def search(n,r,rng,starts=25):
    M=basis_matrix(n); best=(1e9,None)
    for s in range(starts):
        c=rng.normal(0,3); w=rng.uniform(0.05,4)
        x0=c+w*rng.normal(size=n)
        res=minimize(score,x0,args=(n,r,M),method='Nelder-Mead',options={'maxiter':600*n,'xatol':1e-7,'fatol':1e-12})
        if res.fun<best[0]: best=(res.fun,res.x)
        if best[0]<-1e-3: break
    return best
def certify(x,n,r):
    roots=[sp.Rational(round(v*1000),1000) for v in x]
    Q=sp.prod([t-v for v in roots]); b=to_basis(Q,n); rr=sp.nsimplify(r)
    P=from_basis([bk/rr**k for k,bk in enumerate(b)])
    return roots, nreal(Q), nreal(P)
rng=np.random.default_rng(SEED)
grid=[0.5,0.3,0.2,0.15,0.1,0.07,0.05,0.035,0.025]
out={}
for n in range(3,11):
    T0=time.time(); rows=[]
    for r in grid:
        f,x=search(n,r,rng)
        cert=None
        if f<-1e-4:
            roots,cq,cp=certify(x,n,r); cq=tuple(map(int,cq));cp=tuple(map(int,cp)); cert=dict(Q_roots=[str(v) for v in roots],realQ=cq,realP=cp,
                ok=(cq[0]==n and cp[0]<n))
        rows.append(dict(r=r,best=float(f),cert=cert))
        print(n,r,round(f,6),None if cert is None else (cert['realQ'],cert['realP'],cert['ok']),flush=True)
        if cert is None: break   # no counterexample found at this r -> stop descending
    out[n]=rows; print("n",n,"time",round(time.time()-T0,1),flush=True)
    json.dump(out,open('a2_results.json','w'),indent=1)
