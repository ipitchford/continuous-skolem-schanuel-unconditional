# Guide to the research package

This package is an eight-page corollary note. Its theorems are conditional on Theorem 1.1 of the
December 2026 OpenAI release *Schanuel's conjecture* (openai/math, family 382), a claimed proof of
Schanuel's conjecture over the complex numbers that is unrefereed and was not checked here; the Lean file
consulted for its statement ends in `sorry` and is not a proof artifact. If that claimed theorem is
correct, the Bounded Continuous Skolem Problem is decidable (Chonev–Ouaknine–Worrell, ICALP 2016, Theorem
7, with its hypothesis discharged and two repairs), two unbounded cases follow, and a theorem-level table
of published Schanuel-conditional verification results sorts them into three tiers. The note is
AI-assisted, internally checked, not peer reviewed and not formalised; it claims no new mathematics beyond
the bookkeeping and the repairs, and no priority.

Version 0.1.0-candidate, doi:[10.5281/zenodo.25548129](https://doi.org/10.5281/zenodo.25548129). Release records: [REPLAY_RECEIPT.md](REPLAY_RECEIPT.md) (what was replayed), [RESEARCH_GATES.json](RESEARCH_GATES.json) (dated prior-art searches and open limitations), [CITATION.cff](CITATION.cff). [SHA256SUMS](SHA256SUMS) lists every file of the release except itself.

## Where to start

- [The note (PDF)](paper/skolem.pdf), with its [LaTeX source](paper/skolem.tex). Section 1 states the
  dependency and what was and was not checked; Section 2 proves Theorems 2 and 5 with Remark 3; Section 3
  gives Theorem 6 and Table 1; Section 4 records the prior-art search.
- [README.md](README.md): plain statement of the claims, the exact dependency (repository, commits, file
  paths), and what was and was not checked.
- [CLAIM_BINDING.md](CLAIM_BINDING.md): each theorem, its exact hypotheses and the source theorem numbers
  it uses.
- [PRIOR_ART.md](PRIOR_ART.md): the dated prior-art sweep of 22 December 2026 and the nearest items,
  including Goel's unrefereed claim that contains Theorem 2 implicitly.

## Structure of the argument (note numbering)

1. Section 1: Theorem 1 (OAI-S) is the complex Schanuel conjecture for every m in rank form; it contains
   the real case.
2. Section 2: COW use Schanuel's conjecture only in their Proposition 5, on t(a_1, ..., a_r, i b_1, ...,
   i b_s); that tuple has rational rank r + s, so Theorem 1 applies and Theorem 2 follows from COW Theorem
   7. Remark 3 supplies the dimension argument of Proposition 5 and repairs the treatment of algebraic
   zeros and endpoints. Remark 4 compares the logic route. Theorem 5 combines Theorem 2 with COW's
   unconditional Theorems 17 and 10.
3. Section 3: Theorem 6 and Table 1, in Tiers I (direct), R (Macintyre–Wilkie for the real exponential
   field) and T (restricted sine and cosine, an additional unpublished input); a cross-check against the
   2025 survey; Remark 7 lists what is excluded.

## Code

- [illustration/cow_illustration.py](illustration/cow_illustration.py): a floating-point illustration of
  COW's sampling step and Type-3 transformation, standard library only, no `assert`. It is not evidence.
- [illustration/verify.sh](illustration/verify.sh): reruns it with `-I -B -O` and compares the output
  exactly with [illustration/expected/output.txt](illustration/expected/output.txt).

## Scope and limits

The OpenAI proof and any Lean development were not checked; the proofs of the papers in Table 1 were not
read; Macintyre 2016 and the journal version of COW were not read. Tier T results need the unpublished
restricted-trigonometric decidability theorem in addition. The general unbounded Continuous Skolem Problem
is not claimed. Licences: [LICENSE.md](LICENSE.md).
