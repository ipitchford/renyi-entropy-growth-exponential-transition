# AI index: Exponential laws and a sharp directional transition in Rényi entropy growth (v0.1.0-candidate)

Machine-oriented map of claims, evidence and limits. Human readers should start with [README.md](README.md) ("What
this is about") and the paper [manuscript.pdf](manuscript.pdf) (source [manuscript.tex](manuscript.tex); Section 1
states the problem, what is known, what is new, a heuristic and a roadmap; Section 2 fixes notation and states the
theorems; Section 11 gives the numerical checks, open problems and the AI-use statement).
DOI 10.5281/zenodo.24730188 (concept 10.5281/zenodo.24730187).
Status: unrefereed candidate; internal AI-assisted review, proof audits and floating-point computation only.

## Notation

h_p Rényi entropy of order p (p = 1 Shannon, p = ∞ min-entropy); Δ_{p,n}(f) = h_p(f^{*n}) − h_p(f), the entropy gain of
n independent summands; e_d the product exponential density on [0,∞)^d; perturbations f_η ∝ e_d e^{−ηV} with V convex
(admissible potentials, polynomial growth); L_{p,n,d}(V) the first variation at η = 0; m = n − 1, a = pm + 1,
b = m(1 − p); C_{p,n} = n! p^{−b}/Γ(a); T_{p,n} = C_{p,n}^{1/b}; ψ digamma; hinge V_t(x) = (x_j − t)_+.

## Claims and where they are proved

| ID | Claim | Location | Status / dependence |
|---|---|---|---|
| ABOVE | For d ≥ 1, n ≥ 2 and 1 ≤ p ≤ ∞: L_{p,n,d}(V) ≤ 0 for every admissible V, with equality iff V is affine on the orthant | Theorem 2.1(a); Sections 3-5 | written proof (first-variation identity, beta-gamma law, convex order; Shannon via a limit-interchange lemma; min-entropy separately) |
| BELOW | For 0 < p < 1 a unique t_{p,n} > 0, independent of d and j, with sgn L(V_t) = sgn(t − t_{p,n}) | Theorem 2.1(b); Section 6 | written proof (variation-diminishing sign count) |
| THRESH | t_{p,n} is the unique positive zero of F_{p,n}(t) = 1 + mp e^{−(1−p)t} − C_{p,n} E(t+U_p)^{−b}, U_p ~ Gamma(n+1, rate p); t_{p,n} ~ e^{ψ(n)} n^{1/(m(1−p))} as p ↑ 1, with additive refinement T − (n+1)/p + (b+1)(n+1)/(2p²T) + O(T^{−2}) | Theorem 2.2; Section 7 | written proof; values in code/threshold_checks.json (e.g. t_{0.5,2} ≈ 3.3626, t_{0.9,2} ≈ 1676.88; t_{0.99,2} ≈ 1.95 × 10^30 in figures/threshold_table_90digits.csv) |
| EXPLICIT | Explicit density f_* with Δ_{p,n}(f_*) − Δ_{p,n}(e_1) ≥ ℓ²/(2M) > 0; smooth, strictly positive, strongly log-concave improving densities exist arbitrarily close to e_d | Theorem 2.3; Section 9 | written proof; gap ≈ 2.3 × 10^−20 and t_* ≈ 40.7 at p = 1/2, n = 2 (code/claims_check.json) |
| TRUNC | Tail truncation f_R: δ_∞ = m log(1 − e^{−R}); δ_p ~ −(mp/(p−1)) e^{−R} (1 < p < ∞); δ_1 ~ −m R e^{−R}; δ_p ~ e^{−pR}/(1 − p) (0 < p < 1) | Theorem 2.4; Section 10 | written proof; leading terms checked for n = 2, 3, 4, seven orders, R up to 128 (code/truncation_checks.json) |
| TRANS | For 0 < p < 1 the exponential is not a maximiser among log-concave densities for any n, d; for p ≥ 1 no fixed-support convex deformation and no far truncation increases the gain to leading order; no critical order p_0 < 1 | Corollary 2.5 | combines the above; n = 2, d = 1 first sentence due to Kang |
| OPT | Optimal convex direction under a unit curvature budget is a single hinge at a unique u_{p,n} > t_{p,n}, with asymptotics of u_{p,n} and of the optimal gain | Theorem 8.1; Section 8 | written proof; u ≈ 5.54, first variation ≈ 7.9 × 10^−3 at p = 1/2, n = 2 (code/optimal_hinge_checks.json) |

## Evidence

- [code/verify_threshold.py](code/verify_threshold.py) → [code/threshold_checks.json](code/threshold_checks.json): thresholds by bisection at 90 digits, leading law and refinement errors.
- [code/verify_optimal_hinge.py](code/verify_optimal_hinge.py) → [code/optimal_hinge_checks.json](code/optimal_hinge_checks.json).
- [code/check_finite_variation.py](code/check_finite_variation.py) → [code/finite_variation_checks.json](code/finite_variation_checks.json): first variation against finite differences.
- [code/independent_numerical_check.py](code/independent_numerical_check.py) → [code/independent_numerical_audit.json](code/independent_numerical_audit.json): independent recomputation of the kernel and finite-difference checks.
- [code/verify_truncation.py](code/verify_truncation.py) → [code/truncation_checks.json](code/truncation_checks.json), [code/truncation_run.log](code/truncation_run.log); exits nonzero on failure, also under -O.
- [code/claims_check.py](code/claims_check.py) → [code/claims_check.json](code/claims_check.json); exits nonzero on failure, also under -O.
- [figures/](figures/): Figure 1 and its data; [ci/compare_results.py](ci/compare_results.py): output comparison policy.
- [REPLAY_RECEIPT.md](REPLAY_RECEIPT.md), [ENVIRONMENT.txt](ENVIRONMENT.txt): release replay; [REVIEW_SUMMARY.md](REVIEW_SUMMARY.md): internal review; [RESEARCH_GATES.json](RESEARCH_GATES.json), [PRIOR_ART.md](PRIOR_ART.md): prior-art and limitation records; [refs.bib](refs.bib): bibliography.

## Limits

- Local statements: fixed directions with small η, and far tail truncations. No neighbourhood of the exponential on which it maximises the gain is claimed; the global conjecture at p ≥ 1 is open.
- The explicit improving density's certified gap is tiny (about 10^−20 at p = 1/2, n = 2).
- All numerics are high-precision floating point (mpmath, 40-90 digits), not interval certificates; the proofs do not use them.
- Kang proved the first failure below order one (n = 2, d = 1); no priority is claimed for it.
- Literature search of limited scope. No human referee, independent reproduction or proof-assistant formalisation.

## Replay and records

Commands in [README.md](README.md). CI: [.github/workflows/replay.yml](.github/workflows/replay.yml). Hashes: [MANIFEST.sha256](MANIFEST.sha256). Licences: [LICENSE.md](LICENSE.md); citation: [CITATION.cff](CITATION.cff).
