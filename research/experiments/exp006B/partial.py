import mpmath as mp, json
mp.mp.dps=80
cs=[mp.mpf(s) for s in json.load(open('c2n.json'))]
def fpolys(N):   # coefficient lists low->high, exact rationals as mpf
    ps=[[mp.mpf(1)],[mp.mpf(0),mp.mpf(2)]]
    for n in range(2,N+1):
        a=[mp.mpf(0)]+[2*c for c in ps[-1]]; b=ps[-2]+[0]*(len(a)-len(ps[-2]))
        ps.append([(x-mp.mpf(2*n-1)/2*y)/n for x,y in zip(a,b)])
    return ps
F=fpolys(2*len(cs))
def S_coeffs(N):  # S_N(t)=sum_{n<=N} (-1)^n c_{2n} f_{2n}(t/2), coefficients in t
    out=[mp.mpf(0)]*(2*N+1)
    for n in range(N+1):
        for j,v in enumerate(F[2*n]): out[j]+=(-1)**n*cs[n]*v/mp.mpf(2)**j
    return out
def ev(co,t): return mp.polyval(co[::-1],t)
Xi=lambda t: mp.re(mp.mpf(1)/2*(mp.mpc(.5,t))*(mp.mpc(.5,t)-1)*mp.pi**(-mp.mpc(.5,t)/2)*mp.gamma(mp.mpc(.5,t)/2)*mp.zeta(mp.mpc(.5,t)))
co=S_coeffs(40)
for t in [0,5,14.134725141734693,20]:
    print("t=",t," S_40=",mp.nstr(ev(co,t),15)," Xi=",mp.nstr(Xi(t),15))
print("N | deg | #real roots | max|Im| | smallest |real root|")
for N in list(range(1,13))+[15,20,25,30,40]:
    co=S_coeffs(N); r=mp.polyroots(co[::-1],maxsteps=800,extraprec=600)
    re=[z for z in r if abs(mp.im(z))<mp.mpf(10)**-30]; im=max([abs(mp.im(z)) for z in r])
    pos=sorted([mp.re(z) for z in re if mp.re(z)>0])
    print(N,2*N,len(re),mp.nstr(im,6),[mp.nstr(x,8) for x in pos[:3]],flush=True)
