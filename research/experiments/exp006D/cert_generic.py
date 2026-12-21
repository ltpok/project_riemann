from flint import arb, fmpq, fmpq_poly, ctx
import json, mpmath as mp
ctx.prec=256
C=[arb(a,r) for a,r in json.load(open('c2n_balls.json'))]
X=fmpq_poly([0,1]); f=[fmpq_poly([1]),2*X]
for n in range(2,30): f.append((2*X*f[-1]-fmpq(2*n-1,2)*f[-2])/n)
def lam(j):
    v=fmpq(1)
    for i in range(j): v*=fmpq(i+1)/(fmpq(3,2)+i)
    return v
from math import comb
def Qcoef(a,d,n):  # list of arb coefficients in t
    co=[arb(0)]*(d+1)
    for j in range(d+1):
        p=f[j]*lam(j)*comb(d,j)
        for i in range(p.degree()+1): co[i]+=a[n+j]*arb(p[i])
    return co
def ev(co,x): 
    s=arb(0)
    for c in reversed(co): s=s*x+c
    return s
def certify_real(co):
    d=len(co)-1
    r=sorted(mp.re(z) for z in mp.polyroots([mp.mpf(c.mid().str(60,radius=False)) for c in reversed(co)],maxsteps=500,extraprec=500))
    pts=[r[0]-1]+[(r[i]+r[i+1])/2 for i in range(d-1)]+[r[-1]+1]
    vals=[ev(co,arb(mp.nstr(p,50))) for p in pts]
    sg=[1 if v>0 else (-1 if v<0 else 0) for v in vals]
    return all(sg[i]*sg[i+1]==-1 for i in range(d))
for d,n in [(12,2),(16,5)]:
    print(f"c2n d={d} n={n}: certified {d}/{d} simple real roots:",certify_real(Qcoef(C,d,n)))
# genericity test: same Q-construction on moments of OTHER positive measures on (0,1)
def count(a,d,n):
    co=[mp.mpf(c.mid().str(50,radius=False)) for c in Qcoef(a,d,n)]
    r=mp.polyroots(co[::-1],maxsteps=500,extraprec=500); return sum(1 for z in r if abs(mp.im(z))<1e-25)
tests={"uniform  a_m=1/(m+1)":[arb(1)/(m+1) for m in range(60)],
       "beta     a_m=1/((m+1)(m+2))":[arb(1)/((m+1)*(m+2)) for m in range(60)],
       "2 atoms  a_m=0.5^m+0.9^m":[arb("0.5")**m+arb("0.9")**m for m in range(60)]}
for name,a in tests.items():
    for d in [2,6,12]:
        row=[count(a,d,n) for n in [0,1,2,5,10,20,40]]
        print(name,"d=",d,"real-root counts at n=0,1,2,5,10,20,40:",row)
