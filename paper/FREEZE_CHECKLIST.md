# Freeze checklist

Status: not yet frozen. This file lists exactly what must be checked before the
draft banner is removed.

## Theorem/Corollary inventory

| Item | Statement | Assumptions | Proof location | Status |
|---|---|---|---|---|
| Theorem 1 | \(q1\in\exists\mathbb R\) | rational input; complex feasibility; fixed/disjunctive rank strata | Appendix B | needs independent proof check |
| Theorem 2 | fixed \(q\): \(q1\in\mathrm P\), \(\mathcal L^{O(q^2)}\) | \(q\) fixed; rational input; real feasibility | §7, Appendix A.5 | paper; monomial/Renegar constants to check |
| Theorem 3 | fixed \(\kappa_{\rm obs}\): real-RAM FPT | all \(r\ge0\); rational input | §8, §8.1, Appendix A.5/A.5.1 | paper; real-RAM |
| Corollary 3b | bit-model FPT | Renegar bound in \((sD)^{O(N)}\operatorname{poly}(B)\) form | §8 | paper |
| Proposition 3c | zero-free-row: deterministic exact \(\operatorname{poly}\) | \(r=0\); rational input | §8.1, Appendix A.5.1 | paper; exact checks \(c318\) |
| Theorem 4 | combined bound | as Theorems 2 and 3 | §9 | paper; real-RAM; bit |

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
- [ ] Lemma B → §4, proof A.2.
- [ ] Lemma C → §5, proof A.3.
- [ ] Lemma D → §6, proof A.4.
- [ ] Lemma G (pencil test) → §8.1, proof A.5.1.
- [ ] Theorem 2 → §7, Appendix A.5.
- [ ] Theorem 3 / Cor 3a → §8 (Case 1 cites Prop 3c), Appendix A.5.
- [ ] Proposition 3c → §8.1, Appendix A.5.1.
- [ ] Theorem 1 → §9, Appendix B.
- [ ] Theorem 4 → §9.
- [ ] Appendix C references `paper/verification_log.md`.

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
2. **Fixed-\(q\) monomial count**: constants and the \(O(q^2)\) exponent; structural count done, constants not audited.
3. **Gram row-space proof**: independent check of the coefficient-vector identification.
4. **Cauchy–Binet**: general paper proof; c317 is only finite evidence.
5. **\(r=0\) branch**: resolved (expert 85): the degree bound \(2\omega-2\) turns the
   spectral condition into the rational linear system (R0); deterministic exact test,
   \(O(q\omega^2)\) unknowns and \(2\omega^3\) equations. Residual: constants in the
   Hadamard/elimination bit bound not audited line by line (`c318` covers instances).
6. **\(\exists\mathbb R\) encoding**: degree bound \(2\omega-2\) and degeneracy disjunction.
7. **Theorems 2/3 assumptions**: \(k=0\), \(\omega=0\), \(q<r_0\) (the \(r=0\) boundary is Proposition 3c).
8. **Field convention**: resolved in favour of real observer design; complex-\(R\) variant noted.

## Removing the draft banner

The banner can be removed only when:

- every item in “Main open checks” is either verified or explicitly moved to a
  theorem assumption/citation;
- `CLAIMS.md` has no “In progress” entry that the paper states as a theorem;
- Appendix A/B/C cross-references are consistent;
- `audit_layout`, `audit_retractions`, `audit_lean_statements`,
  `audit_lean_coverage`, and `audit_proof_map` all pass;
- the Lean build and axiom audit are green.
