# Claim binding

Numbers are those of the final build of `paper/skolem.tex` (8 pages). "OAI-S" is Theorem 1 of the note:
Theorem 1.1 of the OpenAI release *Schanuel's conjecture* (openai/math, family 382, edition of 11 December
2026; `preprints/Schanuels-conjecture-December-11-2026/paper.pdf`, blob `fa235ab4`, unchanged from commit
`2c4c41bc28c6` to `25d68c071b48`). That proof is unrefereed and was not checked here. "COW" is Chonev,
Ouaknine and Worrell, ICALP 2016 (arXiv:1506.00695v3; theorem numbers as in that version). Every claim
below is conditional on OAI-S; nothing here is peer reviewed or formalised.

| Claim | Exact hypotheses | Source theorems used | Where in the note |
|---|---|---|---|
| Theorem 1 (OAI-S): for every m and z in C^m, trdeg_Q Q(z, e^z) >= rk_Q z | none (it is the external input) | OpenAI release, Theorem 1.1; Lean comparator statement `OAI.NumberTheory.Transcendence.schanuel` (ends in `sorry`; not a proof artifact) | Section 1 |
| Theorem 2: the Bounded Continuous Skolem Problem is decidable | OAI-S. Instances: interval I in R>=0, bounded, rational endpoints; ODE with real algebraic coefficients and initial values (equivalently, real exponential polynomials with algebraic exponents and coefficients, Bell et al. Thm. 7) | COW Thm. 7, whose only conditional step is COW Prop. 5, needing trdeg F >= r + s for z = t(a_1..a_r, i b_1..i b_s), t real nonzero, a_j and b_k real algebraic, each family Q-independent; rk_Q z = r + s, so OAI-S applies. Unconditional inputs: Lindemann–Weierstrass; Lenstra 1987 (factorisation over number fields); COW Section 2.1 (sampling) | Section 2, Theorem 2 and proof |
| Remark 3(a): dimension step of COW Prop. 5 | a_j, b_k algebraic (used here only); P, Q coprime in K[x, y, z] after COW's Laurent-monomial reduction, K in Qbar | dimension of V(P, Q) at most N - 2; compositum E = F·Q(S) algebraic over both; case r = s = 0 separately | Section 2, Remark 3(a) |
| Remark 3(b): repair of the endpoint and algebraic-zero step | as Theorem 2 | Bell et al. Thm. 9 (cited as Thm. 8 in COW): zeros transcendental unless the P_j share a common positive real root; identically-zero test; exact endpoint evaluation; exact common algebraic zeros and gcd removal; Prop. 5 only for t nonzero | Section 2, Remark 3(b) |
| Remark 4: the logic route | none claimed | COW p. 2; Macintyre 2016 Thm. 3.1(4) (not read; cited as reported by COW and the 2025 survey, Sections 3.2 and 6); Goel Thm. 1.7(1) (unrefereed) | Section 2, Remark 4 |
| Theorem 5: the Continuous Skolem Problem on [c, infinity), c in Q>=0, is decidable if (i) the frequencies span a Q-space of dimension at most one, or (ii) dimension two and all characteristic roots simple | OAI-S (through Theorem 2) | COW Thm. 17 (case i, after clearing denominators) and COW Thm. 10 (case ii; Baker's theorem and cell decomposition), both unconditional: they decide boundedness of the zero set and give T with Z in [0, T]; then Theorem 2 on [c, max(c, T)] | Section 2, Theorem 5 and proof |
| Theorem 6: Tier I and Tier R problems of Table 1 are decidable; Tier T problems are decidable provided Th(R, <, +, ·, exp, sin and cos restricted to [0, M]) is decidable under complex Schanuel for every rational M | OAI-S; for Tier T also the restricted-trigonometric decidability (unpublished Macintyre–Wilkie result, or the unrefereed Goel claim) | Tier I: COW Thm. 7; Majumdar–Salamati–Soudjani Thm. 1(2); Xu–Mei–Guan–Yu Thm. 19; Guan–Yu Thm. 2; Jiang–Fu–Xu–Deng–Li Thm. 1 (finite horizon). Tier R (Macintyre–Wilkie 1996; also OAI-S Cor. 1.4): Daviaud et al. Thm. 17; Barthe et al. Thm. 12 and Cor. 13; Chistikov et al. Thms. 8.1 and 9.2; Czerwiński et al. Thm. 3.4; Dantam–Pouly Prop. 5.4. Tier T: Majumdar–Salamati–Soudjani Thm. 1(1); Dantam–Pouly Props. 5.5 and 5.7; Blanchard–Hieronymi Thm. B | Section 3, Theorem 6 and Table 1 |
| Illustration (not evidence): sampling and the Type-3 transformation on e^t - 3 and 2 + 2 cos t | none (floating-point run) | COW Section 2.1 and Thm. 7 case (iii) | Section "Illustration"; `illustration/cow_illustration.py`, output in `illustration/expected/output.txt` |

For Table 1 only the abstracts, the cited theorem statements and every passage mentioning Schanuel's
conjecture were read, not the proofs; the "form stated" and "route declared" columns record what the
authors state.

Not claimed: the general unbounded Continuous Skolem Problem (COW Thm. 14 ties it to Diophantine
approximation types of real algebraic numbers, which Schanuel's conjecture does not address); any Tier T
result without the additional restricted-trigonometric input; the p-adic results of Bacik et al. and
Skolem Meets Schanuel; any result already claimed elsewhere (Section 3, Remark 7); a census of all
Schanuel-conditional results; any priority.
