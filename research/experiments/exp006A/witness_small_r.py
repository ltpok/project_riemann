from common import *
for r,roots in [(sp.Rational(1,10),[19,20,21]),(sp.Rational(1,100),[199,200,201]),(sp.Rational(1,1000),[1999,2000,2001])]:
    Q=sp.prod([t-x for x in roots]); b=to_basis(Q,3); P=from_basis([bk/r**k for k,bk in enumerate(b)])
    d=sp.discriminant(sp.Poly(P,t))
    print(r,roots,"real(Q)=",nreal(Q),"real(P)=",nreal(P),"disc(P)<0:",d<0)
