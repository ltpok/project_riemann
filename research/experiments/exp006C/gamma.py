import mpmath as mp, json
mp.mp.dps=60
def omega(x):
    s=mp.mpf(0); n=1
    while True:
        term=(2*mp.pi**2*n**4*x**2-3*mp.pi*n**2*x)*mp.e**(-mp.pi*n**2*x); s+=term
        if n>3 and abs(term)<mp.mpf(10)**(-75): break
        n+=1
    return s
Phi=lambda x: 2*mp.e**(x/2)*omega(mp.e**(2*x))
# Xi(t)=sum (-1)^k b_k t^{2k},  b_k = 2/(2k)! * int_0^inf Phi(x) x^{2k} dx ;  gamma(k)=8*k!*b_k (GORZ eq.[1])
B=[]
for k in range(46):
    b=2*mp.quad(lambda x: Phi(x)*x**(2*k),[0,0.5,1,2,3,5])/mp.factorial(2*k); B.append(b)
G=[8*mp.factorial(k)*b for k,b in enumerate(B)]
print("b0 =",mp.nstr(B[0],20),"(Xi(0)=0.4971207781883...)"); print("gamma(0..3) =",[mp.nstr(g,15) for g in G[:4]])
json.dump([mp.nstr(g,55) for g in G],open('gamma.json','w'))
