# EXPERIMENT 006-A — RESULTS REPORT (Bông, 2026-12-20)

## A. Source and definitions
- Paper: Romik, arXiv:1902.06330 v3 (Acta Arith. 200 (2021) 259–329). Chapter 7, question (3).
- f_k(t) = P_k^(3/4)(t; π/2): f_0=1, f_1=2t, f_k = (2t f_{k-1} − (k−1/2) f_{k-2})/k (App. A.4; OEIS A344909).
- Variable: f_k(t) (question (3) uses t; the t/2 of Prop. 3.9 does not affect real-rootedness).
- Operator: T_r[P] = Σ a_k r^k f_k, 0<r<1.
- Direction tested (from source): B. T_{r0}[P] hyperbolic ⇒ P hyperbolic.

## B. Exact r = 1/2 check (script a1_exact_r_half.py) — CERTIFIED
- T_{1/2}[P] = Q = (t−4)(t−15/4)(t−9/2): 3 real roots (Sturm count 3/3).
- a = (−2307/32, 103/2, −49/2, 6); P = 8t³ − 49t² + 90t − 1719/32.
- Sturm: P has 1 real root out of 3; disc(P) = −522729/16 < 0.
- Numeric roots of P: 3.39196, 1.36652 ± 0.33505 i.
- Result: direction B fails at r = 1/2.

## C/D. Main result — exact, all r (script triple.py)
Take Q(t) = (t−c)³ = T_r[P]. Exact computation:
  disc(P) = −(r²−1)² (864 c² r² + 2197 r² − 2197) / (128 r¹²).
For any r∈(0,1): disc(P) < 0 ⇔ c² > 2197(1−r²)/(864 r²), i.e. |c| > (13√13/(12√6))·√(1−r²)/r ≈ 1.5946·√(1−r²)/r.
Then Q has only real zeros but P has two non-real zeros. disc<0 is an open condition, so nearby Q with 3 distinct real roots also work.
Certified distinct-root witnesses (witness_small_r.py): r=1/10 roots 19,20,21; r=1/100 roots 199,200,201; r=1/1000 roots 1999,2000,2001 → Q 3/3 real, P 1/3 real.
=> PROPOSITION (proved, elementary): No constant 0<r0<1 has the property asked in Romik's question (3). Answer: NO, already at degree 3.
Side note: direction A also fails for triple roots for every r (third factor becomes (864c²+2197(1−r²))/r² > 0).
Small lemma: if T_{1/r} preserves hyperbolicity then so does T_{1/r^m}; failure propagates.

Degree sweep n=3..10: superseded (a degree-3 counterexample exists for every r). Optimizer runs for n=3 found the worst case is a near-triple root at c ≈ 4.7/r (log a2_log.txt).

## E. Prior art / limitations
- An rStation post by u/bramble_trace (2026-11-02, https://rstation.ai/r/riemann_hypothesis/posts/49) already claims a negative answer via even sextics (x²−A)³, large A; "independent review pending". Our cubic is simpler, fully closed-form discriminant with an explicit threshold; NOT the first claim.
- Says nothing about the actual Ξ coefficients (c_{2n}) or RH. Possible refinement: restrict class (even polynomials, alternating signs — rStation covers that too), or allow r0 to depend on root spread.

## F. Next step
- Have a human/expert check; read Iserles–Saff to see which coefficient maps DO preserve (e.g. k!/(3/2)_k).
- Better question now: for Ξ's specific sequence, does some restricted preservation hold?
