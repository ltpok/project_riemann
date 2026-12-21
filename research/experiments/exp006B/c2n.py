import mpmath as mp, json
mp.mp.dps=60
def omega(x):
    s=mp.mpf(0); n=1
    while True:
        term=(2*mp.pi**2*n**4*x**2-3*mp.pi*n**2*x)*mp.e**(-mp.pi*n**2*x)
        s+=term
        if n>3 and abs(term)<mp.mpf(10)**(-mp.mp.dps-5): break
        n+=1
    return s
def c(m):  # Romik (3.3): c_{2n} = 4√2 ∫_1^∞ ω(x)/(x+1)^{3/2} ((x-1)/(x+1))^{2n} dx
    f=lambda x: omega(x)/(x+1)**mp.mpf(1.5)*((x-1)/(x+1))**(2*m)
    return 4*mp.sqrt(2)*mp.quad(f,[1,2,4,8,16,mp.inf])
N=int(__import__('sys').argv[1]) if len(__import__('sys').argv)>1 else 40
cs=[]
for m in range(N+1):
    v=c(m); asym=16*mp.sqrt(2)*mp.pi**1.5*mp.sqrt(m)*mp.e**(-4*mp.sqrt(mp.pi*m)) if m else None
    cs.append(v); print(m, mp.nstr(v,25), "" if asym is None else mp.nstr(v/asym,8), flush=True)
json.dump([mp.nstr(v,50) for v in cs],open('c2n.json','w'))
