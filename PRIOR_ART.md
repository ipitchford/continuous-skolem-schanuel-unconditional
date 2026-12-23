# Prior-art sweep (22 December 2026)

A dated search of limited scope, recorded to show what was checked. A negative search is not proof of
novelty, and no priority is claimed. Theorem 2 is a one-line consequence that Chonev, Ouaknine and Worrell
anticipated in 2016.

## Question

Does any source already state, as consequences of the December 2026 claimed proof of Schanuel's conjecture
(OpenAI mathematics release, family 382), the decidability of the Bounded Continuous Skolem Problem, the
two unbounded cases of Theorem 5, or the Schanuel-conditional verification results of Table 1?

## Where we looked (22 December 2026, about 22:50–23:10 GMT)

| Corpus | Queries | Finding |
|---|---|---|
| Hexagon | Skolem, Schanuel, continuous linear dynamical, bounded-time, exponential polynomial, positivity, Chonev, continuous-time Markov, reachability, restricted sine, Macintyre | No statement of the note's theorems. Goel's decidability claim (Hexagon 2612.01788, below) is the nearest item. The Skolem/Positivity survey of Bacik et al. (Hexagon 2612.05911, 22 December) treats discrete recurrences only. |
| Zenodo | Schanuel, Skolem, "exponential polynomial", "continuous linear dynamical", Chonev, Macintyre Wilkie, "Markov chain" Schanuel, Schanuel decidability | Goel, 10.5281/zenodo.25450865 (v3, 20 December 2026; v1 13 December). Richardson's zero test for exp-log constants, 10.5281/zenodo.25165995 (a different consequence). Nothing on continuous-time Skolem or verification problems. |
| arXiv API and listings since 11 December 2026 | Schanuel (newest first); Skolem AND continuous; title lookups | Nothing on continuous-time problems. Balani, arXiv 2612.33602 (20 December), claims a different consequence (mixing of quantum walks on cycles). |
| OpenAlex | Schanuel decidable; Schanuel's conjecture decidability; Schanuel with continuous-time Markov chain; Schanuel with reachability of linear differential equations; Schanuel model checking | No named claim of any theorem in the note. |
| GitHub repositories | "continuous Skolem"; "Schanuel" | No repository states the continuous-time consequences. |
| openai/math | CONTENTS.md (commit 25d68c0, 20 December 2026) and the issue tracker | The release states one decidability consequence, the real exponential field (Corollary 1.4); no Skolem problem, exponential polynomial or verification problem. |
| Alpöge–Anonymous–Claude release | statement and further-statement trees | Covers the discrete Skolem problem; nothing on continuous-time problems. |

## Nearest items and how the note relates to them

- **Chonev, Ouaknine and Worrell (ICALP 2016).** Proved Theorem 2 subject to Schanuel's conjecture and the
  unbounded reductions of Theorem 5 unconditionally. The note discharges the hypothesis and repairs two
  steps (Remark 3).
- **Goel (Zenodo 10.5281/zenodo.25450865; Hexagon 2612.01788), unrefereed.** Independently claims, using
  additional unrefereed period and precision machinery and cited inputs, decidability of a larger expansion
  of the real exponential field containing restricted sine and cosine (Theorem 1.7(1)). Theorem 2 is a
  specialisation of that claim, although Goel does not state it. The direct route of the note needs only
  Theorem 1.1 of the OpenAI release.
- **Karimov, Nieuwveld, Ouaknine, Vahanwala and Worrell, "Algorithmic applications of Schanuel's
  conjecture" (2025), doi:10.1007/978-3-031-97439-7_5.** A survey of Schanuel-conditional decision results;
  every item of its Sections 5–6 that the note tabulates appears in Table 1, and it confirms that the
  restricted-trigonometric decidability result is unpublished. Items it discusses whose primary sources were
  not read are listed in Section 3 of the note and are not tabulated.
- **Discrete and p-adic Skolem problems.** The discrete problem is covered by the Alpöge–Anonymous–Claude
  release. The p-adic results of Bacik, Ouaknine, Purser and Worrell assume the p-adic Schanuel conjecture
  and are not included (Remark 7 of the note).

## What was read

- Chonev, Ouaknine and Worrell, arXiv:1506.00695v3: in full, with appendices.
- Bell, Delvenne, Jungers and Blondel, Theoret. Comput. Sci. 411 (2010): the theorems cited (Thms. 7 and 9).
- The OpenAI release: Theorem 1.1, the introduction and all stated corollaries; the Lean scope page of
  family 382 and the comparator statement (which ends in `sorry`). The proof was not checked.
- The papers of Table 1: abstract, cited theorem statements and every passage mentioning Schanuel's
  conjecture; not their proofs.
- The 2025 survey (Sections 2, 3.2, 5 and 6) and Goel's statement of Theorem 1.7 and its Figure 1.
- Not read: Macintyre, "Turing meets Schanuel" (2016); the journal version of Chonev, Ouaknine and Worrell.
