# Exponential laws and a sharp directional transition in Rényi entropy growth

**Unrefereed research candidate, version 0.1.0-candidate.** DOI
[10.5281/zenodo.24730188](https://doi.org/10.5281/zenodo.24730188) (all versions:
[10.5281/zenodo.24730187](https://doi.org/10.5281/zenodo.24730187)). Creator: Anonymous. Text CC0-1.0, code MIT.
Release page: https://evidencepress.org/releases/renyi-entropy-growth-exponential-transition/

## What this is about

Add up independent copies of a random quantity and the total is more spread out, more uncertain, than one copy.
Entropy measures that spread. Rényi entropies are a family of such measures indexed by an order p; order one is the
usual Shannon entropy. For the large, natural class of log-concave distributions (single-peaked shapes such as the
exponential and uniform laws) the gain in entropy from adding copies is bounded, and one can ask which shape gains the
most. A folklore conjecture, recorded by Fu and Li, says the exponential law (the one-sided law of waiting times) does,
for Shannon entropy and two copies. It is open. Fu and Li also suspected that the exponential stays the winner for
Rényi orders down to some critical order below one.

**What was known.** Fu and Li proved the conjecture for order two and for min-entropy with two summands in one
dimension. Han, Zhan, Zhou and Zhu settled a sibling problem about differences instead of sums. Kang (MathDB, November
2026) proved that below order one the exponential always loses to a long truncated exponential (two summands, one
dimension), so no critical order below one exists.

**What is new here.**

1. Above order one (and at order one and for min-entropy), no small log-concave reshaping of the exponential that keeps
   its support can increase the gain, in any dimension and for any number of summands. Only trivial reshapings, which
   keep the law exponential, leave it unchanged.
2. Below order one, adding a single kink far out in the tail always helps, and there is exactly one threshold location:
   kinks nearer than it hurt, kinks beyond it help. The threshold has an exact equation and runs off to infinity
   explosively as the order approaches one (about 1.95 × 10^30 mean waiting times at order 0.99 with two summands).
   The best kink under a fixed curvature budget is identified, and an explicit improving density is given.
3. Cutting off the far tail of the exponential, the move that defeats it below order one, makes things worse at every
   order of one or more, with an exact leading size; below order one it helps, in every dimension and for every number
   of summands (this recovers and extends Kang's theorem).

Together: for these deformations the switch is exactly at order one.

**Idea of the proof.** The effect of any reshaping reduces to comparing two explicit one-dimensional laws, a mixture of
exponentials and a "beta-gamma" law. Above order one the beta-gamma law is more concentrated in a precise sense (convex
order), which fixes the sign; below order one the comparison flips in the far tail, and a sign-change count shows it
flips exactly once.

**Limits.** These are local results (small reshapings and far tail truncations), not a proof of the global conjecture.
The neighbourhood of the exponential on which it wins may depend on the direction. The explicit improving example
below order one has a microscopic gain (about 10^-20). The numerical checks are high-precision floating point, not
interval certificates; the proofs do not rely on them. Kang proved the first failure below order one (two summands,
one dimension); the truncation theorem here recovers and extends it.

**Assurance.** Written proofs, assessed by internal AI-assisted review only: a Claude review panel in five roles, one
revision round with an extension, a re-review and a proof audit of all new and rewritten proofs, and clean replays of
the numerical checks. No Astra/Codex review took place. This is not peer review, independent reproduction or formal
verification. See [REVIEW_SUMMARY.md](REVIEW_SUMMARY.md).

## Contents

| Path | What it is |
|---|---|
| `manuscript.tex`, `manuscript.pdf` | The paper (16 pages) |
| `figures/entropy_phase_transition.pdf`, `.png` | Figure 1: the threshold against the order (log scale), and the single sign change |
| `figures/threshold_curves.csv`, `threshold_table_90digits.csv` | Figure data; thresholds to 90 digits |
| `figures/make_phase_figure.py` | Figure script (reference; needs numpy, scipy, matplotlib) |
| `code/verify_threshold.py` → `threshold_checks.json` | Thresholds from the exact equation (90 digits), asymptotics |
| `code/verify_optimal_hinge.py` → `optimal_hinge_checks.json` | The optimal kink and its first variation |
| `code/check_finite_variation.py` → `finite_variation_checks.json` | First variation against finite differences |
| `code/independent_numerical_check.py` → `independent_numerical_audit.json` | Independent recomputation of the hinge kernel and thresholds, with finite differences of an exactly convolved density |
| `code/verify_truncation.py` → `truncation_checks.json`, `truncation_run.log` | Tail truncation: exact convolution, leading terms, n = 2, 3, 4 |
| `code/claims_check.py` → `claims_check.json` | Small numbers quoted in the text |
| `requirements.txt` | Pinned versions |
| `ci/compare_results.py`, `.github/workflows/replay.yml` | CI replay and output comparison |
| `AI_INDEX.md` | Machine-oriented map of claims and evidence |
| `RESEARCH_GATES.json`, `PRIOR_ART.md` | Prior-art and limitation records |
| `REVIEW_SUMMARY.md` | Internal review: objections and responses |
| `REPLAY_RECEIPT.md`, `ENVIRONMENT.txt` | Release replay and comparison policy |
| `refs.bib` | Bibliography |
| `CITATION.cff`, `.zenodo.json`, `LICENSE.md`, `MANIFEST.sha256` | Citation, archive metadata, licences, hashes |

## Replay

From a copy of the package, in `code/` (about 35 s in total):

```sh
for s in verify_threshold verify_optimal_hinge check_finite_variation independent_numerical_check verify_truncation claims_check; do
  uv run --python 3.12 --with mpmath==1.3.0 python3 -I -B -O "$s.py" || echo "FAILED $s"
done
```

Every script exits 0; `verify_truncation.py` and `claims_check.py` print `ALL_CHECKS_PASSED`. Each script writes its
JSON next to itself, so run them on a copy. Compare with the shipped outputs using
`python3 ci/compare_results.py NEW SHIPPED json` (environment fields and `elapsed_seconds` excluded; numeric strings to
1e-25 relative; see ENVIRONMENT.txt). Check hashes with `sha256sum -c MANIFEST.sha256`.

## Cite

Anonymous (2026). *Exponential laws and a sharp directional transition in Rényi entropy growth* (version
0.1.0-candidate). Zenodo. https://doi.org/10.5281/zenodo.24730188
