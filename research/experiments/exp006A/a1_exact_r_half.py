from common import *
r=sp.Rational(1,2)
roots=[sp.Rational(4),sp.Rational(15,4),sp.Rational(9,2)]   # rational version of the float example
Q=sp.prod([t-x for x in roots]); n=3
b=to_basis(Q,3)                      # Q = T_r[P] = sum a_k r^k f_k  => b_k = a_k r^k
a=[bk/r**k for k,bk in enumerate(b)] # a_k = b_k / r^k
P=from_basis(a)
assert sp.expand(from_basis([ak*r**k for k,ak in enumerate(a)])-Q)==0
print("T_r[P] = Q =",sp.factor(Q)); print("a_k =",a); print("P =",P, "=",sp.factor(P))
print("real roots Q:",nreal(Q)); print("real roots P:",nreal(P))
disc=sp.discriminant(sp.Poly(P,t)); print("disc(P) =",disc, "<0 ⇒ 1 real + 2 complex:",disc<0)
print("numeric roots P:",[sp.N(x,8) for x in sp.Poly(P,t).nroots()])
