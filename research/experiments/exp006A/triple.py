from common import *
c,r,lam=sp.symbols('c r lam',positive=True)
Q=sp.expand((t-c)**3); b=to_basis(Q,3)
P=sp.expand(from_basis([bk/r**k for k,bk in enumerate(b)]))
print("b =",[sp.factor(x) for x in b]); print("P =",sp.collect(P,t))
D=sp.factor(sp.discriminant(sp.Poly(P,t)))
print("disc(P) =",D)
