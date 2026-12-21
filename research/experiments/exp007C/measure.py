import json, mpmath as mp
from math import comb
from flint import arb, ctx
mp.mp.dps=120
G=[mp.mpf(s) for s in json.load(open('../exp006C/gamma.json'))]
def coefs(d): return [comb(d,j)*G[j] for j in range(d+1)]   # J_gamma^{d,0}, ascending
def certify(co, roots, p):
    # perturb every coef by relative ball 10^-p; check strict sign alternation at d+1 points
    ctx.prec=int(p*3.33)+80
    A=[arb(mp.nstr(c,p+15), abs(float(c))*10.0**(-p)) for c in co]
    r=sorted(roots); d=len(r)
    pts=[r[0]-abs(r[0])*0.5-1]+[(r[i]+r[i+1])/2 for i in range(d-1)]+[r[-1]+abs(r[-1])*0.5+1]
    sg=[]
    for x in pts:
        X=arb(mp.nstr(x,p+20)); s=arb(0)
        for c in reversed(A): s=s*X+c
        sg.append(1 if s>0 else -1 if s<0 else 0)
    return all(sg[i]*sg[i+1]==-1 for i in range(d))
rows=[]
for d in list(range(2,21))+[24,28,32,36,40,44]:
    co=coefs(d)
    z=mp.polyroots(co[::-1],maxsteps=2000,extraprec=2000)
    im=max(abs(mp.im(w)) for w in z); scale=max(abs(w) for w in z)
    if im> mp.mpf(10)**-60*scale:
        rows.append(dict(d=d,hyperbolic=False,max_im_rel=float(im/scale))); print(rows[-1],flush=True); continue
    x=sorted(mp.re(w) for w in z); R=x[-1]-x[0]
    gaps=[x[i+1]-x[i] for i in range(d-1)]
    delta=min(gaps)/R
    # log-gap version (roots all negative): min |log|x_{i+1}/x_i||
    lgap=min(abs(mp.log(x[i+1]/x[i])) for i in range(d-1))
    logD=sum(2*mp.log10(abs(x[j]-x[i])/R) for i in range(d) for j in range(i+1,d))
    logD_per=logD/(d*(d-1)/2)
    # sensitivity: relative change of root x_i per relative change of coef a_k
    dp=[k*co[k] for k in range(1,d+1)]
    def ev(c,t): return sum(c[k]*t**k for k in range(len(c)))
    sens=max(abs(co[k]*xi**k/(ev(dp,xi)*xi)) for xi in x for k in range(d+1))
    # digits needed: smallest p with certification passing
    p=None
    for q in range(1,60):
        if certify(co,x,q): p=q; break
    row=dict(d=d,hyperbolic=True,delta=float(delta),min_log_gap=float(lgap),log10_normdisc=float(logD),log10_normdisc_per_pair=float(logD_per),max_root_sensitivity=float(sens),digits_to_certify=p,root_range=[float(x[0]),float(x[-1])])
    rows.append(row); print(row,flush=True)
json.dump(rows,open('measure.json','w'),indent=1)
