# PROJECT RIEMANN — STAGE A: INVENTORY REPORT
Bông, 2026-12-21 ~00:30 ET. Read-only inspection. No research file was modified, moved or deleted. This report is the only new file (in `repo_prep/`).

## 0. Where the material lives
| Location | What |
|---|---|
| `~/workspace/projects/riemann/` | Bông's working directory: scripts, data, reports (34 files, ~736 lines of .md/.py) |
| `~/workspace/user/files/1cd746e4-…/PROJECT_RIEMANN_COMPLETE_RESEARCH_DOSSIER.txt` | Master dossier from Phillip/ChatGPT, 486 lines, dated 2026-12-20 |
| `~/workspace/user/files/454484cf-…/EXPERIMENT_006-A_DISCRETE_HYPERBOLICITY.txt` | 006-A protocol from Phillip/ChatGPT |
| 12 × `~/workspace/user/files/<id>/Ảnh.jpg` | Screenshots of ChatGPT messages sent by Phillip on Messenger (006-B plan, 006-C plan, 006-D plan, 007 conclusion and branch split). Only partly transcribed in Bông's files |
| `~/workspace/projects/riemann/venv/` (119 MB) | Python venv with python-flint. Environment only, NOT a research artifact |
| Not stored anywhere | Source PDFs (Romik was in /tmp and is gone; Iserles–Saff read in browser; GORZ read on PMC) |

## 1. File inventory and classification
Legend: **ORIG** = original input from Phillip/ChatGPT · **SRC** = Bông's research source code · **GEN** = generated output (reproducible from SRC) · **REP** = written report/interpretation · **JUNK** = exclude from repo.

### Dossier level
| File | Type | Notes |
|---|---|---|
| PROJECT_RIEMANN_COMPLETE_RESEARCH_DOSSIER.txt | ORIG | Sections 0–12: rules, starting question, foundations, "core wall", Checkpoint 005, Checkpoint 006 plan, de Bruijn–Newman side branch, other directions, result register, workflow, sources to manage, honesty statement |
| EXPERIMENT_006-A_DISCRETE_HYPERBOLICITY.txt | ORIG | 006-A protocol (directions A/B, r=1/2 exact check, degree sweep, report template) |
| CHECKPOINT_006_findings.md | REP | Running log. Contains an initial WRONG conclusion (r₀=0.1 "promising") followed by corrections. Keep whole: it is the record of a failed inference |
| DOSSIER_ADDENDUM_006.md | REP | Phillip's official closure of the Q_c branch (verbatim), Checkpoint 007 question, Lemma 007.1 with proof, 007 branch split, 007-C summary |
| checkpoint006_random_search.py | SRC | First random search (roots ~N(0,3), 40,000 trials per cell). Output only in chat/findings, no saved data. No fixed seed found in the summary; needs checking in Stage B |

### exp006A — Romik question (3), discrete r₀
| File | Type | Notes |
|---|---|---|
| common.py | SRC | Exact sympy f_k recurrence, basis conversion, certified real-root count |
| a1_exact_r_half.py | SRC | Exact r=1/2 counterexample |
| a2_sweep.py | SRC | Nelder–Mead optimizer sweep, seed 20261220 |
| a2_log.txt | GEN | Ends in a JSON TypeError crash |
| a2_results.json | GEN, INCOMPLETE | 170 bytes, truncated by the crash. Do not use as data |
| peek.py, triple.py, witness_small_r.py | SRC | Scratch checks: triple-root family, small-r witnesses (r=1/10, 1/100, 1/1000) |
| RESULTS_006-A.md | REP | Discriminant formula, certified witnesses, prior art (rStation 2026-11-02), limitations. States the n=3..10 sweep was not completed |
| __pycache__/ | JUNK | |

### exp006B — Iserles–Saff, Ξ's own c_{2n}, partial sums
| File | Type | Notes |
|---|---|---|
| c2n.py → c2n.json, c2n_log.txt | SRC → GEN | c_{2n}, n=0..40, mpmath 60 digits (floating, not certified) |
| partial.py | SRC | S_N reconstruction vs Ξ and root counts (80 digits, floating) |
| RESULTS_006-B.md | REP | IS Prop. 6 normalization (λ_k = k!/(3/2)_k), partial sums not hyperbolic for N≥2, argument that IS does not apply to all of Ξ |
| jensen_f.py → jensen_f_log.txt | SRC → GEN | **Flag:** a separate experiment, Jensen-type polynomials in the even f_{2j}(t/2) basis |
| RESULTS_006-B_jensen_addendum.md | REP | **Flag:** reports 355 such polynomials as numerically hyperbolic (d=1..10) and already sketches the moment idea that 006-D later proved. I can't confirm this addendum was ever shown to Phillip. It needs a decision: is it part of 006-B, of 006-D, or its own record? |

### exp006C — Jensen J vs IS-weighted Q
| File | Type | Notes |
|---|---|---|
| gamma.py → gamma.json | SRC → GEN | γ(0..45), mpmath quad, 60 digits, **no error bound** |
| sweep.py → sweep.json | SRC → GEN | 48 cells × 2 sequences, 80-digit floating root counts |
| RESULTS_006-C.md | REP | Says outright that the J/Q definitions were Bông's guess, since the math symbols were lost in Messenger. **Phillip/ChatGPT never explicitly confirmed those definitions** |

### exp006D — moment explanation, certification
| File | Type | Notes |
|---|---|---|
| c2n_certified.py → c2n_balls.json | SRC → GEN | **Interval-certified** c_{2m}, m=0..22 (Arb, rigorous integration + analytic tail bound) |
| why.py | SRC | Checks the moment identity numerically (c/I = 2.0) and exact real-root count + squarefreeness of R_d(t;1), d up to 40 (sympy) |
| cert_generic.py | SRC | Interval certification of cells (12,2), (16,5) + control test on other moment sequences |
| RESULTS_006-D.md | REP | Moment representation, Cauchy–Schwarz, large-n argument, strategic conclusion |

### exp007C — distance of J_γ^{d,0} from the boundary
| File | Type | Notes |
|---|---|---|
| measure.py → measure.json | SRC → GEN | δ_d, normalized discriminant, sensitivity, digits to certify, d=2..20, 24..44 |
| RESULTS_007-C.md | REP | Says the certification is **relative to uncertified γ** |

## 2. Checkpoint coverage: what exists vs what the GitHub brief assumes
| Checkpoint | Exists as a record? |
|---|---|
| 001–004 | **No separate records.** The dossier only summarizes them as "checkpoint đầu" (sections 1–3: building ξ, symmetries, the core wall). The brief's list (Pólya–de Bruijn, Romik, Iserles–Saff, Jensen…) doesn't match: those topics appear in 005/006, not 001–004. These cannot be reconstructed without the original ChatGPT conversations |
| 005 | Only inside the dossier (section 4). Several Romik items are marked "user-reported, needs source check" there. Some were since verified (Final Remarks (3), Prop. 3.9) and some were not (Theorem 2.9, Dimitrov–Xu, Csordas 2013, Polymath15 number) |
| 006 (setup) | Findings file + random-search script |
| 006-A | Complete folder + protocol |
| 006-B | Folder exists. **The brief omits 006-B entirely** |
| 006-C | Folder exists |
| 006-D | Folder exists |
| 007 | Addendum + exp007C only. 007-A, B, D not started |

## 3. Problems found
1. **The factor-of-two warning: preliminary finding (formal check is Stage B, so the warning stays).** Line 9 of RESULTS_006-D.md writes Ξ(t)=∫₀^∞Φ(v)cos(tv)dv. With the Φ actually used in the code, Φ(v)=2e^{v/2}ω(e^{2v}), the true identity is **Ξ(t)=2∫₀^∞Φ(v)cos(tv)dv**: 2∫ matches mpmath's Ξ to 15 digits at t=0 and t=5, while ∫ alone gives exactly half. With the factor 2 put back, the derivation gives c_{2m}=2∫Φ sech^{3/2} tanh^{2m}, which is what the report states and what the numerics confirm (c/I=2.0 at m=0,1,5). So the likely diagnosis is a typo in the stated Fourier formula, not in the result. Still to do: match this Φ convention against Romik's own (his ω, x-variable) and against the classical Φ(u) in e^{4u}.
2. **Three different Φ/variable conventions** are in play (dossier/classical, Romik's x-integral, Bông's v-variable). The repo needs one declared convention and a conversion table.
3. **Two Python environments, no requirements files.** 006-A/B/C ran on system Python 3.12.3 (sympy 1.12, mpmath 1.2.1, numpy 1.26.4, scipy 1.11.4). 006-D and 007-C ran in the venv (python-flint 0.9.0, sympy 1.14.0, mpmath 1.3.0). There are no tests, and seeds are documented only for 006-A.
4. **Certification status is mixed and must be labelled per claim:**
   - Exact (sympy rational/Sturm): 006-A discriminant and witnesses; f₀..f₄ normalization; R_d(t;1) simple real roots for selected d≤40.
   - Interval-certified (Arb): c_{2m} enclosures; Q_c cells (12,2), (16,5).
   - Conditional: 007-C "digits to certify" is relative to the γ values in the file, which are uncertified.
   - Floating only (80 digits): 006-B partial sums, 006-C sweep, the jensen_f addendum, 006-D control test.
   - Not done: the failure side of (12,1) and (16,4); cell (16,4) was never computed at all.
5. **γ(n) has no error bound.** It is the input to 006-C and 007-C. It should be redone with Arb like c_{2m}.
6. **Lost source PDFs.** The repo should link arXiv/DOI rather than redistribute journal PDFs (copyright). Romik can be re-fetched from arXiv. The Iserles–Saff scan is publisher material: link only.
7. **The Iserles–Saff statement was reconstructed** from generating functions because the OCR was garbled. It still needs a clean reading of Prop. 6 against a good copy.
8. **Failed/abandoned work to preserve:** the r₀=0.1 misreading; the 006-A sweep crash; the Q_c branch (closed). None should be deleted.
9. **Attribution isn't recorded anywhere.** Roughly: Phillip directs the questions and decisions; ChatGPT drafted the dossier and protocols; Bông did computations, proofs and reports. Dates are 2026-12-20/21 (file times are UTC). Phillip should confirm how he wants this credited.
10. **Language:** everything is Vietnamese. If the target is "mathematicians who weren't in our conversations", English or bilingual docs need a decision.
11. **External context the README must handle carefully:** a publicly reported, machine-checked Claude-assisted RH proof claim (Alpöge, 2026-11-20, per news sources Bông checked on 2026-12-20). This project is independent of it, but a README saying "RH is open" without mentioning it would be incomplete. Wording needs agreement.
12. **GitHub:** the OAuth connection is done, but repo selection/access has not been verified by an actual read. No repo has been created or pushed.

## 4. Claims that are not yet verified (carry into Stage B)
- Lemma 007.1: proof checked only by its author (Bông). Folklore status not searched.
- 006-D large-n theorem: depends on simple roots of IS[(1+X)^d] for all d (proven only for selected d≤40).
- 006-D moment representation: constants checked numerically; not yet matched to Romik's conventions (problem 1).
- That 006-A is not novel: one prior-art item found (rStation, unreviewed). No systematic literature search.
- That the moment mechanism in 006-D is "probably known": no literature search.
- Möbius/GL₂(ℝ) as the full class of two-way preservers: a guess, no source.
- Dossier Romik items not yet source-checked (see section 2, row 005).
- Iserles–Saff Prop. 6 normalization (problem 7).

## 5. Recommended next step
Stop here for ChatGPT's independent review, as planned. Decisions needed from Phillip before Stage B/C:
1. Where are checkpoints 001–004? Is there a ChatGPT export, or do we record them as "summarized only in the dossier"?
2. Is the 006-B Jensen addendum its own record, or does it get merged into 006-D's history?
3. Do Phillip/ChatGPT confirm the J/Q definitions used in 006-C?
4. Repo language: English, Vietnamese, or bilingual?
5. How should credit be given (Phillip / ChatGPT / Bông)?
