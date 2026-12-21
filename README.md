# Project Riemann

An independent research project exploring the Riemann Hypothesis through mathematical analysis, computational experiments, and reproducible investigations.

> **Status: Project Riemann has NOT proved or disproved the Riemann Hypothesis.**
> This repository is a research log. It records questions, definitions, computations, partial results and abandoned directions, so that anyone can rerun the work, check it and challenge it step by step.

**Visibility:** public (owner's decision, 2026-12-21). Public visibility is not a claim of any result: everything here is a working research log, not peer-reviewed. **License:** not chosen yet (see [License](#license)).

---

## 1. What the Riemann Hypothesis states

Let $\xi(s)=\tfrac12 s(s-1)\pi^{-s/2}\Gamma(s/2)\zeta(s)$ be the completed zeta function. It satisfies $\xi(s)=\xi(1-s)$. Set $\Xi(t)=\xi(\tfrac12+it)$, which is real and even for real $t$.

**RH:** every zero of $\Xi(z)$ is real. Equivalently, every nontrivial zero of $\zeta$ has real part $\tfrac12$.

The functional equation and conjugation only pair possible off-line zeros as $\rho,1-\rho,\bar\rho,1-\bar\rho$. They do not force zeros onto the line. The project's central difficulty ("the core wall") is to find a mechanism stronger than symmetry.

## 2. Why Jensen polynomials, hyperbolicity and transformations

A real polynomial is **hyperbolic** if all its zeros are real.

- **Pólya (1927).** RH is equivalent to the hyperbolicity of every Jensen polynomial $J_\gamma^{d,n}(X)=\sum_{j=0}^{d}\binom{d}{j}\gamma(n+j)X^j$, where $(-1+4z^2)\Lambda(\tfrac12+z)=\sum_n \gamma(n) z^{2n}/n!$.
- **Griffin–Ono–Rolen–Zagier (2019).** $J_\gamma^{d,n}$ is hyperbolic for all $n$ when $d\le 8$, and for each fixed $d$ when $n$ is large enough.
- **Romik (2019/2021).** $\Xi$ has expansions in Hermite, Meixner–Pollaczek and continuous Hahn polynomials. Romik asked (Final Remarks (3)) whether a discrete coefficient dilation preserves hyperbolicity.
- **Iserles–Saff (1989).** Maps from the monomial basis into orthogonal-polynomial bases that send hyperbolic polynomials to hyperbolic polynomials.

The project has been testing whether such transformations can carry information about the zeros of $\Xi$, rather than create hyperbolicity for generic reasons.

## 3. Current status (as of 2026-12-21)

| Item | Status | Where |
|---|---|---|
| Foundations, Checkpoint 005 (Fourier representation, positivity) | Summarized in the original dossier only | `research/checkpoints/000-005_dossier/` |
| 006-A: Romik's discrete $r_0$ question | **Answered negatively** for finite polynomials (exact degree-3 family, every $r\in(0,1)$). Not new: an earlier unreviewed claim exists (rStation, 2026-11-02). Says nothing about RH | `research/experiments/exp006A/` |
| 006-B: Iserles–Saff applied to $\Xi$'s coefficients | Partial sums are numerically not hyperbolic for $N\ge2$. Argument that IS does not apply to all of $\Xi$ directly (needs review) | `research/experiments/exp006B/` |
| 006-C: Jensen $J$ vs IS-weighted $Q$ | Numerical. $J$/$Q$ definitions were reconstructed by Bông and still await confirmation | `research/experiments/exp006C/` |
| 006-D: moment explanation of $Q_c$ | Generic positive-moment effect: **no RH information.** Branch **closed** 2026-12-21. One normalization warning open (see §5) | `research/experiments/exp006D/` |
| 007: two-way hyperbolicity transformations | **Active.** Lemma 007.1 (diagonal case, author-checked only); 007-C measurements done; 007-A/B/D not started | `research/checkpoints/007/`, `research/experiments/exp007C/` |

Full detail and evidence levels: [`docs/RESEARCH_STATUS.md`](docs/RESEARCH_STATUS.md).

### Evidence levels used in this repository
**Theorem (cited)**: proved in a published source · **Proposition (derived)**: proved here, not independently reviewed · **Exact certification**: rational arithmetic / Sturm sequences · **Interval certification**: Arb ball arithmetic with rigorous error bounds · **Numerical evidence**: high-precision floating point, no error bounds · **Conjecture** · **Open question** · **Closed direction**.

A numerical observation is never presented as a theorem.

## 4. Repository layout

```
research/
  checkpoints/000-005_dossier/  original master dossier (Vietnamese)
  checkpoints/006/              Checkpoint 006 log, first random search, 006 closure + 007 addendum
  checkpoints/007/              Checkpoint 007 index
  experiments/exp006A … exp007C each folder self-contained: scripts, data, original report
  open-questions/               open problems list
  literature-review/            (pending)
proofs/          index of proofs and where they live
computational/   environments and how to run
data/            index of datasets
references/      bibliography
docs/            status, provenance, Stage A inventory
tests/           (none yet, planned)
```

Experiment folders keep their original names (`exp006A` …) so the scripts' relative paths still work. The original research write-ups are in **Vietnamese**. The English documentation describes them, and translation is pending.

## 5. Known open issues

1. **Factor of two (006-D), still flagged.** One line in `RESULTS_006-D.md` writes $\Xi(t)=\int_0^\infty\Phi(v)\cos(tv)\,dv$. With the $\Phi$ used in the code, $\Phi(v)=2e^{v/2}\omega(e^{2v})$, numerics show $\Xi(t)=2\int_0^\infty\Phi(v)\cos(tv)\,dv$ (agreement to 15 digits at $t=0,5$). The stated moment formula is consistent with the factor 2. This is likely a typo in the displayed equation, but it stays flagged until checked against Romik's conventions.
2. $\gamma(n)$ values have no certified error bounds, so 007-C's "digits to certify" is conditional on them.
3. Lemma 007.1 and the 006-D large-$n$ argument have only been checked by their author.
4. Checkpoints 001–004 have no separate records.
5. Screenshots of planning messages and source PDFs are not in the repository yet (see `docs/PROVENANCE.md`).

## 6. Reproducing experiments

See [`computational/README.md`](computational/README.md). In short: Python 3.12. Experiments 006-A/B/C use sympy/mpmath/numpy/scipy. 006-D and 007-C additionally need `python-flint` (Arb). Run each script from inside its experiment folder.

## 7. Verifying or challenging results

Independent checks are the point of this repository. Useful contributions: rerun a script and compare outputs, re-derive a formula, find an error or a missing hypothesis, point to prior literature. Contribution guidelines and issue templates are planned (Stage D). Until then, contact the owner.

## Contributors

Phillip (project owner, research direction and decisions); ChatGPT (dossier and protocol drafting, independent review); Bông, Phillip's Muse assistant (computations, proofs, reports). The exact credit wording is pending Phillip's decision.

## License

No license has been chosen. Until the owner chooses one, default copyright applies and no reuse rights are granted.
