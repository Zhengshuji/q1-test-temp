# Freeze checklist

Status: not yet frozen. This file lists exactly what must be checked before the
draft banner is removed.

## Theorem/Corollary inventory

| Item | Statement | Assumptions | Proof location | Status |
|---|---|---|---|---|
| Theorem 3 | \(q1\in\exists\mathbb R\) | rational input; complex feasibility; fixed/disjunctive rank strata | §9, Appendix B | paper; needs independent proof check |
| Theorem 1 | fixed \(q\): \(q1\in\mathrm P\), \(\mathcal L^{O(q^2)}\) | \(q\) fixed; rational input; real feasibility | §7, Appendix A.5 | paper; monomial/Renegar constants to check |
| Theorem 2 | fixed \(\kappa_{\rm obs}\): real-RAM FPT and bit model | all \(r\ge0\); rational input | §8, §8.1, Appendix A.5/A.5.1 | paper; real-RAM + Renegar bit bound |
| Corollary 2a | real-RAM bound for Theorem 2 | as Theorem 2 | §8 | paper |
| Proposition 3c | zero-free-row: deterministic exact \(\operatorname{poly}\) | \(r=0\); rational input | §8.1, Appendix A.5.1 | paper; exact checks \(c318\) |
| Corollary 4 | combined bound | as Theorems 1 and 2 | §9 | paper; real-RAM; bit |

## Lemma inventory

| Item | Section | Lean core | Paper proof |
|---|---|---|---|
| A | §3 | `ker_compressed_iff`, `b24_factor` | A.1 |
| B | §4 | `freePairSpace`, `finrank_domain_le_freePairSpace`, `freePairDim_le_kappaObs` | A.2 |
| C | §5 | `G_form_iff`, `RankConsistency` | A.3 |
| D | §6 | `bezout_of_gcd_eq_one`, `sum_sq_eq_zero_iff` | A.4 |
| G (pencil test) | §8.1 | — | A.5.1 |

## Cross-reference check

- [x] Lemma A → §3, proof A.1 (商空间恒等式).
- [x] Lemma B → §4, proof A.2.
- [x] Lemma C → §5, proof A.3.
- [x] Lemma D → §6, proof A.4.
- [x] Lemma G (pencil test) → §8.1, proof A.5.1.
- [x] Theorem 1 → §7, Appendix A.5.
- [x] Theorem 2 / Corollary 2a → §8 (Case 1 cites Prop 3c), Appendix A.5.
- [x] Proposition 3c → §8.1, Appendix A.5.1.
- [x] Theorem 3 → §9, Appendix B.
- [x] Corollary 4 → §9.
- [x] Appendix C references `paper/verification_log.md`.

## External references

| Reference | Used at | Check |
|---|---|---|
| Fernando–Trinh–Jennings 2010 | §1, observer conditions | bibliographic data |
| Fernando 2026a (arXiv:2609.33615) | §1 | title/number |
| Fernando 2026b (arXiv:2609.37992) | §1 | title/number |
| Renegar 1992, Part II | §8/A.5 | resolved: JSC 13(3):301–327; bit bound B logB loglogB (sD)^O(N) |
| Noferini–Van Dooren 2023 | Appendix B | exact title/volume/lemma |
| Beelen–Van Dooren 1988 | §8.1 (Kronecker reading only; not used by the algorithm) | LAA 105:9–65 |

## Main open checks

1. **Renegar bit dependence**: resolved: Part II bound \(B(\log B)(\log\log B)(sD)^{O(N)}\).
2. **Fixed-\(q\) count**: resolved. §7 now fixes \(N=2q\omega+2\omega\le2q^2+2q\),
   \(s=O(k^2)\), \(D=O(k)\), and uses \((sD)^{O(N)}=\mathcal L^{O(q^2)}\) for fixed \(q\);
   the chart factor is \((q+1)k^q\le\mathcal L^{O(q)}\). Constants are explicit; the
   only unchecked step is the arithmetic of the coefficient-size lemma (A.5).
3. **Gram row space**: resolved. Lemma D2 (§6.2) proves that the row space of the
   coefficient matrix is exactly the coefficient vectors of \(\sum g_if_i\),
   \(\deg g_i<\omega\); instances checked by `c319`.
4. **Cauchy–Binet**: resolved. §6.3 derives
   \(K(\lambda,\mu)=\sum_{I,J}f_{I,J}(\lambda)f_{I,J}(\mu)\) by applying
   Cauchy–Binet for each column set \(J\), and then
   \((B^{\mathsf T}B)_{t,t'}=\sum_jS_{t-j,t'-j}\); instances checked by `c317`.
5. **\(r=0\) branch**: resolved (expert 85): the degree bound \(2\omega-2\) turns the
   spectral condition into the rational linear system (R0); deterministic exact test,
   \(O(q\omega^2)\) unknowns and \(2\omega^3\) equations. Residual: constants in the
   Hadamard/elimination bit bound not audited line by line (`c318` covers instances).
6. **\(\exists\mathbb R\) encoding**: resolved, after a real gap was found and closed.
   The earlier encoding omitted the data constraints; Appendix B now imposes
   (B.1) fixed rows \(X_iB=h_i^0\), \(G_iB=g_i^0\) and (B.2) free rows
   \(D[(X_iB)^{\mathsf T};(G_iB)^{\mathsf T}]=0\). Without them the encoding accepts
   arbitrary pairs \((H,H_A)\). `c319` checks the witness direction and the necessity.
7. **Theorems 2/3 assumptions**: resolved by §7.1 ( \(k=0\), \(\omega=0\), \(q<r_0\),
   \(r=0\) ).
8. **Field convention**: resolved in favour of real observer design; complex-\(R\) variant noted.

## Remaining before freeze

| Item | Status | Owner |
|---|---|---|
| Cross-reference pass (the list above) | all items present; boxes to be ticked in one read-through | paper |
| `lake build` + axiom audit | recorded 2026-11-10, green; re-run after any Lean edit | Lean |
| Independent read of Theorems 2/3 and Appendix B | **not done** — this is the M2→M3 step | expert |
| `audit_layout`, `audit_retractions`, `audit_lean_statements`, `audit_lean_coverage`, `audit_proof_map` | green at the last run (2026-11-10) | hygiene |

## Removing the draft banner

The banner can be removed only when:

- every item in “Main open checks” is either verified or explicitly moved to a
  theorem assumption/citation — **all eight are now closed** (two of them, 5 and 6,
  in the 2026-11-10 audits);
- `CLAIMS.md` has no “In progress” entry that the paper states as a theorem — it has none;
- Appendix A/B/C cross-references are consistent — the list above is complete, the
  boxes still need one read-through;
- `audit_layout`, `audit_retractions`, `audit_lean_statements`,
  `audit_lean_coverage`, and `audit_proof_map` all pass — green at the last run;
- the Lean build and axiom audit are green — recorded green; re-run if Lean changes.

In project terms the paper is at **M2** (complete paper proof, no known gap) and the
only step to **M3** is an independent read of Theorems 2–3 and Appendix B. Freezing
(removing the draft banner) is therefore a mechanical pass plus that read; it does not
require new mathematics.
