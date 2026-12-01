# A direct proof and extensions of Hanna's floor-product root limit

**Authors:** Haobo Ma, Wenlin Zhang

In the first Comment of OEIS A075885 (revision 28), Paul D. Hanna conjectures that the nth root of his floor-product sum tends to the exponential of a specified logarithmic series. The limit follows from earlier general floor-sum estimates; counting integer thresholds gives a direct proof with logarithmic error at most (1 + log n)/n after normalization. The same count gives the weighted limit in A208060 and the exact radii of the shifted-floor row and antidiagonal generating functions in A207643 and A207644.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24663530](https://doi.org/10.5281/zenodo.24663530)
- Concept DOI: [https://doi.org/10.5281/zenodo.24663529](https://doi.org/10.5281/zenodo.24663529)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [hanna-a075885](https://mathesis-omega-research.apps.chrono-ai.fun/papers/hanna-a075885?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). A direct proof and extensions of Hanna's floor-product root limit. Mathesis, version 2. https://doi.org/10.5281/zenodo.24663530

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/e56370896be2bb94704f41eddd6c8be5c8e0446c/D5/S3/ArithSums/HannaA075885FloorGrowth.lean#L305) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/e56370896be2bb94704f41eddd6c8be5c8e0446c/D5/S3/ArithSums/HannaA075885FloorGrowth.lean#L305) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
