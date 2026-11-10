# Verification log (exact checks only)

> These are finite/exact checks. They are **not** proofs and do not replace the paper
> proofs or the Lean kernel. They only confirm the displayed identities on the
> displayed instances.

## Lean

Command (WSL):

```text
cd ~/WorkSpace/lean4/Q1Paper
export PATH="$HOME/.elan/bin:$PATH"
lake build Q1Paper
lake env lean Q1Paper/Audit.lean
```

Result (2026-11-10): build exit 0.

Axiom audit:

```text
'Q1Paper.pairMap_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'Q1Paper.ker_pairMap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Q1Paper.finrank_range_pairMap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Q1Paper.finrank_range_pairMap_common' depends on axioms: [propext, Classical.choice, Quot.sound]
'Q1Paper.ker_compressed_iff' depends on axioms: [propext, Quot.sound]
'Q1Paper.mem_freePairSpace_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'Q1Paper.finrank_freePairSpace_add_ker' depends on axioms: [propext, Classical.choice, Quot.sound]
'Q1Paper.kappaObs_eq_mul_freePairSpace' depends on axioms: [propext, Classical.choice, Quot.sound]
'Q1Paper.exists_solution_iff_span_le_range' depends on axioms: [propext, Classical.choice, Quot.sound]
'Q1Paper.exists_solution_iff_range_eq_sup_span' depends on axioms: [propext, Classical.choice, Quot.sound]
'Q1Paper.bezout_of_gcd_eq_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'Q1Paper.sum_sq_eq_zero_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'Q1Paper.G_form_iff' depends on axioms: [propext, Quot.sound]
'Q1Paper.injective_of_leftInverse' depends on axioms: [propext, Quot.sound]
'Q1Paper.finrank_le_of_leftInverse' depends on axioms: [propext, Classical.choice, Quot.sound]
'Q1Paper.kappaObs_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'Q1Paper.finrank_domain_le_freePairSpace' depends on axioms: [propext, Classical.choice, Quot.sound]
'Q1Paper.freePairDim_le_kappaObs' depends on axioms: [propext, Classical.choice, Quot.sound]
'b24_factor' depends on axioms: [propext, Classical.choice, Quot.sound]
'b24_factor_unique' depends on axioms: [propext, Classical.choice, Quot.sound]
'KappaObs.kappaObs_eq_row_count' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Python exact checks

| Script | Covered identity | Result |
|---|---|---|
| `c296_nonzero_gadget_observer.py` | nonzero gadget, \((5b)\iff f\ne0\) | PASS |
| `c278_gram_certificate.py` | Gram certificate on the 244 pencil | PASS |
| `c311_rank_consistency.py` | rectangular rank consistency, 200 random systems | PASS |
| `c312_fixed_q_factor.py` | \(H=XB\), \(B_J=I\), \(H_A=FH\), rank identity | PASS |
| `c313_gram_indexing.py` | shifted-index formula and \(e_0\in\operatorname{row}B\) | PASS |
| `c314_G_form.py` | \(G=FX\), \(H_A=GB\), rank identity | PASS |
| `c315_r0_left_inverse.py` | r=0 rectangular adjugate: \(SQ=I\), \(\deg S\le2\omega-2\) on 300 random pencils | PASS |
| `c316_gram_certificate_random.py` | Gram certificate: 491 coprime families have \(e_0\in\operatorname{row}B\); 9 common-root families do not | PASS |
| `c317_cauchy_binet_random.py` | 200 random pencils: Cauchy–Binet and shifted index \((B^{\mathsf T}B)_{t,t'}=\sum_j S_{t-j,t'-j}\) | PASS |
| `c318_r0_linear_system.py` | 135 random pencils: gcd test ⟺ linear system (R0); counts \((2\omega-1)q\omega\) / \(2\omega^3\); common-root and zero-pencil controls; two thin constructed pencils with minimal degree \(1>0\); 51 end-to-end \(r=0\) instances (29 with \((5a)\)) agree with `spectral_gcd` | PASS |
| `c319_encoding_and_rowspace.py` | Lemma D2 on 40 families; \(\exists\mathbb R\) encoding witness on a constructed feasible instance; necessity of (B.1)–(B.2) by perturbing \(L_0\); negative control: the row vector used by `consistency_checks.py` as a "feasible augmentation" of the two-gap example is rejected by the gcd test | PASS |

The scripts are in `tools/verification/`; their PASS records are finite evidence only.
