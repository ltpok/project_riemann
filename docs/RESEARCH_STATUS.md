# Research status register

Last updated: 2026-12-21. Each entry: claim · evidence level · source file · open issues.

## Foundations (dossier §0–3)
- Definitions of ξ, Ξ, functional equation, RH ⇔ all zeros of Ξ real: **standard results**, summarized in the dossier.
- Checkpoints 001–004: **no separate records**; the dossier summarizes only the "first checkpoint" (constructing ξ to expose s↔1−s symmetry).

## Checkpoint 005: Fourier representation and positivity (dossier §4)
- Conclusion recorded in the dossier: no independent, easily checkable, sufficiently strong positivity condition was found. Pointwise positivity, positive definiteness, total positivity and Laguerre–Pólya conditions are distinct.
- Several Romik-derived items are marked in the dossier as **user-reported, needing source checks**. Since then, Final Remarks (3) and Prop. 3.9 have been checked against arXiv:1902.06330. Theorem 2.9, Dimitrov–Xu, Csordas 2013 and the Polymath15 bound have not.

## Checkpoint 006 setup
- First random search (`checkpoint006_random_search.py`) suggested $r_0=0.1$ might work. **That inference was wrong** (worst cases are clustered roots far from 0, which the sampling missed). It is kept as a failed inference. The script has no fixed seed.

## 006-A: Romik Final Remarks (3), discrete dilation
- **Proposition (derived), exact:** for $Q_c(t)=(t-c)^3$ and $a_k=b_k/r^k$,
  $\operatorname{disc}(P)=-(1-r^2)^2(864c^2r^2+2197r^2-2197)/(128r^{12})$,
  which is negative for $|c|>\sqrt{2197/864}\,\sqrt{1-r^2}/r$. So no single $r_0\in(0,1)$ works for all finite polynomials.
- **Exact certification:** $r=1/2$ example; witnesses $r=1/10,1/100,1/1000$ with distinct roots.
- Prior art: rStation post by u/bramble_trace, 2026-11-02 (sextic, unreviewed). **Not claimed as new.**
- Incomplete: degree sweep $n=3..10$ (crashed, superseded). `a2_results.json` is truncated.
- Scope: says nothing about Ξ's coefficients or RH.

## 006-B: Iserles–Saff and Ξ's coefficients $c_{2n}$
- Iserles–Saff Prop. 6 normalization: $M_n(2t;0,3/2)=n!\,f_n(t)$, weights $\lambda_k=k!/(3/2)_k$. **Reconstructed from generating functions** because the scanned PDF's symbols were unreadable. Needs a clean reading.
- $c_{2n}$, $n\le40$: **numerical** (60 digits). Reconstruction of Ξ checked.
- Partial sums $S_N$ not hyperbolic for $N\ge2$: **numerical**.
- "IS does not apply to all of Ξ directly" (radius of convergence 1): **argument, needs review**.
- Addendum `RESULTS_006-B_jensen_addendum.md` (Jensen-type polynomials in the $f_{2j}(t/2)$ basis, 355 numerically hyperbolic cases): **status unclear**. It may not have been reviewed by the owner, and it overlaps 006-D.

## 006-C: Jensen $J$ vs IS-weighted $Q$
- Definitions $J_a^{d,n}$, $Q_a^{d,n}$ were **reconstructed by Bông** (original symbols lost in transit) and are **not yet confirmed**.
- $Q_\gamma$ hyperbolic for $d\le8$: follows from GORZ Thm 2 + IS Prop. 6 (**derived from cited theorems**).
- Sweep results: **numerical**.

## 006-D: moment explanation, branch closed
- $c_{2m}=\int_0^1 y^m\,d\mu(y)$, $\mu\ge0$, $\sup\operatorname{supp}\mu=1$: **derived, numerically checked.** Factor-of-two warning open (README §5).
- $J_c$ failure from Cauchy–Schwarz: **derived**.
- $Q_c$ hyperbolic for $n\ge N(d)$: **derived**, conditional on simple roots of $\mathrm{IS}[(1+X)^d]$. That simplicity is **exactly certified** for selected $d\le40$ only.
- $c_{2m}$ enclosures $m\le22$: **interval certified**.
- Cells $(12,2)$, $(16,5)$ hyperbolic: **interval certified**. Failure cells $(12,1)$, $(16,4)$: **not certified**; $(16,4)$ never computed.
- Owner's conclusion (2026-12-21, verbatim in `research/checkpoints/006/DOSSIER_ADDENDUM_006.md`): no new RH criterion; the direction was eliminated by finding its generic cause. **Do not extend degree sweeps.**

## Checkpoint 007: two-way hyperbolicity transformations (active)
- Question: a transformation $T$ on $J_\gamma^{d,n}$ with $T(J)$ hyperbolic ⇔ $J$ hyperbolic, where the reverse direction is independently checkable, giving a criterion easier than RH and not merely a restatement.
- **Lemma 007.1 (derived, author-checked only):** diagonal $T(X^k)=\lambda_kX^k$ with $T,T^{-1}$ both preserving hyperbolicity on $\mathbb R_d[X]$, $d\ge2$ ⇒ $\lambda_k=\lambda_0b^k$. Folklore status not searched.
- General linear case: **open.** Möbius/$GL_2(\mathbb R)$ is a **guess**, not a result.
- 007-C: $J_\gamma^{d,0}$ hyperbolic with simple roots for $d=2..44$ (**numerical** for $d>8$). Root spacing $\delta_d\approx0.6/d$; coefficient sensitivity $\sim10^{0.6d}$. Certification is relative to uncertified $\gamma$.
- 007-A (Borcea–Brändén), 007-B (classification), 007-D (γ-specific transform): **not started.**
