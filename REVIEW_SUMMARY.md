# Review summary (internal AI-assisted review)

This package was checked by internal AI-assisted review only. It has not been refereed, independently reproduced or
formally verified. No Astra/Codex review took place in this batch.

## What was done

1. **Review panel.** A Claude review panel in five roles (editor, methodology, domain, perspective, devil's advocate)
   in one combined pass, on 25 November 2026. The panel rederived the first-variation identity, the scaled threshold
   equation and the constants, and recomputed the load-bearing quantities at 25-40 digits: the six thresholds of
   Table 1 to the printed digits, the sign of F_{0.5,2} around t = 3.36, the refinement at p = 0.9, the Shannon formula
   by a symmetric difference in p (12 digits), the small-t law, the identity for D_{2,2}, finite-η checks on an exactly
   convolved two-piece density, the min-entropy hinge, the optimal-hinge location and gain, and the constants of the
   explicit construction. No step was found to be false. It found no correctness blocker.
2. **One revision round with an extension.** All findings below were addressed; the tail-truncation theorem
   (Theorem 2.4) and Corollary 2.5 were added.
3. **Re-review and proof audit** of every new or rewritten proof (Theorem 2.4 and Section 10, Remark 10.1,
   Corollary 2.5, Lemma 3.2, the Shannon and min-entropy derivations, the Lemma 4.3 boundary sentence), with
   independent recomputation. No critical finding.
4. **Replays** of all six check scripts from fresh copies (25 November and 1 December 2026); see REPLAY_RECEIPT.md.

## Main objections and responses

| Objection | Response |
|---|---|
| Positioning against Fu and Li and against Kang was too thin, and the title could be read as a global transition | Abstract and Section 1 rewritten context first; Fu-Li's suspected critical order stated; Kang credited exactly (n = 2, d = 1, truncations; the no-critical-order consequence is his); "directional" and "local" made explicit; the global conjecture stated as open |
| Context came too late for non-specialists; intuition missing | New problem, known, new, heuristic and roadmap paragraphs; notation paragraph before use; figure caption explains the scaling |
| The step from p → 1 to Shannon entropy needed an interchange of limit and derivative | Lemma 3.2 proves joint smoothness in (p, η) with envelopes and the interchange |
| The p ≥ 1 result left out support-changing directions, the natural next threat | Theorem 2.4 (tail truncation, all n, d and p) added and audited; Corollary 2.5 places the switch at p = 1 for these deformations |
| The explicit improving density has a numerically negligible gap | Stated next to Theorem 2.3 (about 2.3 × 10^−20 at p = 1/2, n = 2), with the much better optimal hinge (u ≈ 5.54, first variation ≈ 7.9 × 10^−3) |
| The leading asymptotic law is crude at moderate p | Accuracy note: about 7% low at p = 0.9, n = 2; the additive refinement with exact T differs from the root by about 1.1 × 10^−6 |
| (Re-review) The new heuristic paragraph misstated which density dominates the tail for p > 1 | Rewritten: for p > 1 the sign comes from convex order and the negative factor 1/(1 − p) |
| Smaller points: boundary of the orthant in Lemma 4.3; hypotheses of Lemma 4.1; the C² step for Theorem 2.3; the min-entropy (Danskin) step; variation-diminishing property named; missing context citations; the p = 2, n = 2 global bound already known; the local form of Fu-Li's open min-entropy question | All addressed in the text |

## Scope that remains

Local results only; the neighbourhood size may depend on the direction; numerical checks are floating point; literature
search of limited scope. See the paper's Section 11 for open problems.
