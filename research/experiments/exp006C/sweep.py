import mpmath as mp, json
mp.mp.dps=80
G=[mp.mpf(s) for s in json.load(open('gamma.json'))]
C=[mp.mpf(s) for s in json.load(open('../exp006B/c2n.json'))]
def fpolys(N):
    ps=[[mp.mpf(1)],[mp.mpf(0),mp.mpf(2)]]
    for n in range(2,N+1):
        a=[mp.mpf(0)]+[2*c for c in ps[-1]]; b=ps[-2]+[0]*(len(a)-len(ps[-2]))
        ps.append([(x-mp.mpf(2*n-1)/2*y)/n for x,y in zip(a,b)])
    return ps
F=fpolys(20)
lam=lambda j: mp.factorial(j)/mp.rf(mp.mpf(3)/2,j)    # Iserles-Saff weight k!/(3/2)_k
def J(a,d,n): return [mp.binomial(d,j)*a[n+j] for j in range(d+1)]          # low->high in X
def Q(a,d,n):
    out=[mp.mpf(0)]*(d+1)
    for j in range(d+1):
        for i,v in enumerate(F[j]): out[i]+=mp.binomial(d,j)*a[n+j]*lam(j)*v
    return out
def classify(co):
    r=mp.polyroots(co[::-1],maxsteps=1000,extraprec=800); s=max(1,max(abs(z) for z in r))
    re=sorted([mp.re(z) for z in r if abs(mp.im(z))<mp.mpf(10)**-40*s]); im=max(abs(mp.im(z)) for z in r)/s
    gap=min([re[i+1]-re[i] for i in range(len(re)-1)],default=mp.inf)/s
    return len(re),im,gap
rows=[]
print("seq | d | n | J:#real/d  minGap(rel) | Q:#real/d  minGap(rel) | Q max|Im|(rel)")
for name,a in [("gamma",G),("c2n",C)]:
    for d in [2,3,4,6,8,10,12,16]:
        for n in [0,1,2,5,10,20]:
            if n+d>=len(a): continue
            jr,ji,jg=classify(J(a,d,n)); qr,qi,qg=classify(Q(a,d,n))
            rows.append(dict(seq=name,d=d,n=n,J_real=jr,J_gap=mp.nstr(jg,4),Q_real=qr,Q_gap=mp.nstr(qg,4),Q_im=mp.nstr(qi,4)))
            print(name,d,n,f"{jr}/{d} {mp.nstr(jg,4)} | {qr}/{d} {mp.nstr(qg,4)} | {mp.nstr(qi,4)}",flush=True)
json.dump(rows,open('sweep.json','w'),indent=1)
