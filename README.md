# The bounded continuous Skolem problem, conditional on the claimed proof of Schanuel's conjecture

**Status: conditional on an unrefereed claimed proof.** Every theorem in this note has the form "if the
December 2026 claimed proof of Schanuel's conjecture (OpenAI mathematics release, family 382) is correct,
then ...". That proof has not been refereed and was not checked here. The Lean file consulted for its
statement ends in `sorry`: it states the theorem and is not a proof artifact. No priority is claimed.

In 2016 Chonev, Ouaknine and Worrell (COW) proved that the Bounded Continuous Skolem Problem is
decidable if Schanuel's conjecture holds. The problem asks whether a solution of a linear differential
equation with real algebraic coefficients and initial values has a zero in a given bounded interval with
rational endpoints. On 11 December 2026 the OpenAI mathematics release (family 382) posted a claimed
proof of Schanuel's conjecture over the complex numbers for every number of arguments. This note checks,
hypothesis by hypothesis, that the claimed theorem supplies exactly the input COW's decision procedure
uses, and records the consequences.

[Read the note (PDF, 8 pages)](paper/skolem.pdf) or [its LaTeX source](paper/skolem.tex).

## What is claimed

All four statements assume Theorem 1 of the note (OAI-S): for every m and every z in C^m,
trdeg_Q Q(z_1, ..., z_m, e^{z_1}, ..., e^{z_m}) >= rk_Q z.

- **Theorem 2.** If OAI-S holds, the Bounded Continuous Skolem Problem is decidable. This is COW's
  Theorem 7 with its hypothesis discharged. Schanuel's conjecture enters COW's proof only through their
  Proposition 5, on the tuple t(a_1, ..., a_r, i b_1, ..., i b_s) with t real and nonzero and the a_j,
  b_k real algebraic and Q-linearly independent; this tuple has rational rank r + s, so OAI-S applies.
- **Remark 3 (two repairs to COW's proof).** (a) A written dimension argument for COW's Proposition 5,
  via the compositum of the two fields, including the case r = s = 0. (b) COW's statement that every zero
  is transcendental is false as stated (f(t) = t - c); the algorithm survives with an identically-zero
  test, exact evaluation at rational endpoints and exact removal of algebraic common zeros of the
  coefficient polynomials.
- **Theorem 5.** If OAI-S holds, the Continuous Skolem Problem on [c, infinity), c rational and
  nonnegative, is decidable when the frequencies span a rational space of dimension at most one, or of
  dimension two with simple characteristic roots (COW's unconditional reductions, Theorems 17 and 10).
  The general unbounded problem stays open.
- **Theorem 6 and Table 1.** Sixteen published decidability results in probabilistic and quantitative
  verification, stated subject to Schanuel's conjecture, listed theorem by theorem in three tiers:
  Tier I (the conjecture used directly) and Tier R (through the Macintyre–Wilkie theorem for the real
  exponential field) become decidable if OAI-S holds; Tier T (through decidability of the real
  exponential field with restricted sine and cosine) needs, in addition, that unpublished
  Macintyre–Wilkie result (or the unrefereed claim of Goel, Zenodo 10.5281/zenodo.25450865). The table
  is a checked sample, not a census.

Nothing here is new mathematics beyond the bookkeeping and the two small repairs. The results belong to
their authors and to the authors of the Schanuel proof. [CLAIM_BINDING.md](CLAIM_BINDING.md) maps each
claim to its exact hypotheses and to the source theorem numbers.

## The exact dependency

One external statement is used: Theorem 1.1 of OpenAI, *Schanuel's conjecture*, openai/math release,
family 382, edition of 11 December 2026 (PDF dated 9 December 2026):

- repository: https://github.com/openai/math
- file: `preprints/Schanuels-conjecture-December-11-2026/paper.pdf` (git blob `fa235ab4`), added in commit
  `2c4c41bc28c6b9ea621a8ca587988cfff55c269c` (12 December 2026) and unchanged at
  `25d68c071b4859f800ddbe07a3d51f37830104d2` (20 December 2026)
- Lean statement: `OAI.NumberTheory.Transcendence.schanuel` in `lean/ComparatorChallenges/Schanuel.lean`
  (for z : Fin n -> C linearly independent over Q, n <= the transcendence degree over Q of Q adjoined
  the values of z and of exp o z). **The file consulted states this theorem and ends in `sorry`; it is a
  comparator statement, not a proof artifact.**

Theorem 1.1 is the complex conjecture, for every m, in rank form; it covers COW's tuples verbatim, and it
contains the real conjecture used by the Tier R papers.

## What was checked, and what was not

Checked:

- COW (ICALP 2016; arXiv:1506.00695v3) was read in full, including the appendices.
- The claimed Schanuel paper: the statement of Theorem 1.1, the introduction and all of its stated
  corollaries (Corollaries 1.2–1.4 and the linear-disjointness result). It states one decidability
  consequence, the real exponential field (Corollary 1.4), and does not mention Skolem problems,
  exponential polynomials or verification. The Lean scope page of family 382 and the comparator
  statement were also read.
- For each paper in Table 1: the abstract, the cited theorem statements and every passage that mentions
  Schanuel's conjecture. **Their proofs were not read.**
- The table was cross-checked against the 2025 survey "Algorithmic applications of Schanuel's
  conjecture" (Karimov, Nieuwveld, Ouaknine, Vahanwala, Worrell).

Not checked:

- **The proof of Schanuel's conjecture in the OpenAI release, and the papers it builds on.**
- **Any Lean development.** Nothing was built or kernel-checked here; third parties report builds, and
  those reports were not verified.
- Macintyre, "Turing meets Schanuel" (2016), on which the Tier T route relies, was not read; the 2025
  survey states that the restricted-trigonometric result is unpublished.
- The journal version of COW (J. ACM, "On the zeros of exponential polynomials") was not read.
- Survey items not tabulated because their primary sources were not read (listed in Section 3 of the note).

## Status and assurance

- Written with AI assistance and checked internally, including an adversarial review of the note by a
  separate AI model (verdict: correct with fixable gaps; every listed fix was applied, including a
  rebuilt theorem-level table).
- Not peer reviewed. Not formalised. Conditional on an unrefereed claimed proof that was not checked.
- Prior-art sweep of 22 December 2026: [PRIOR_ART.md](PRIOR_ART.md). The nearest item, Goel's
  decidability claim for a larger expansion of the real exponential field, contains Theorem 2
  implicitly without stating it. No priority is claimed; COW anticipated Theorem 2.

## The illustration (not evidence)

[illustration/cow_illustration.py](illustration/cow_illustration.py) runs, in double-precision floating
point, the sampling step of COW Section 2.1 and the Type-3 transformation of COW Theorem 7, case (iii),
on e^t - 3 and 2 + 2 cos t. **It is an illustration only, not a certified decision and not evidence for
any claim.** Standard library only, no `assert`, safe under `python -O`.

```sh
PYTHON=python3 bash illustration/verify.sh quick
PYTHON=python3 bash illustration/verify.sh full
```

Both modes rerun the script once with `-I -B -O` and compare its output exactly with
[illustration/expected/output.txt](illustration/expected/output.txt); timing lines printed by
`verify.sh` are not compared. It takes well under a second.

## Files

[AI_INDEX.md](AI_INDEX.md) guides the package; [CLAIM_BINDING.md](CLAIM_BINDING.md) maps the claims;
[PRIOR_ART.md](PRIOR_ART.md) records the dated prior-art sweep; [ENVIRONMENT.md](ENVIRONMENT.md) records
versions; [SHA256SUMS](SHA256SUMS) lists file digests (`shasum -a 256 -c SHA256SUMS`).

## Licence

Text and data: CC0-1.0. Code: MIT ([licences/MIT.txt](licences/MIT.txt)). Fonts embedded in the PDF
keep their own licences; see [LICENSE.md](LICENSE.md). Author: Anonymous (Evidence Press).

Version 0.1.0-candidate · doi:[10.5281/zenodo.25548129](https://doi.org/10.5281/zenodo.25548129) · release records: [REPLAY_RECEIPT.md](REPLAY_RECEIPT.md), [RESEARCH_GATES.json](RESEARCH_GATES.json), [CITATION.cff](CITATION.cff)
