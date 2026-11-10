# Complexity audit

Status: Renegar's bit bound identified and incorporated; the zero-free-row (\(r=0\))
case is closed by the finite linear system of §8.1 (Lemma 8.1/Proposition 3c).
The remaining open item is the exact constants in the fixed-\(q\) count and the
coefficient-size estimate for \(r\ge1\).

## Model

- Input: rational \(A,C,L_0\), total bit length \(\mathcal L\).
- \(n,p,q\le n\le\mathcal L\).
- Real-feasibility subroutine: Renegar's Part II bit bound
  \[
  B(\log B)(\log\log B)(sD)^{O(N)},
  \]
  where \(N\) is the number of real variables, \(s\) the number of polynomials,
  \(D\) the maximum degree, and \(B\) the maximum coefficient bit length.

The factor depending exponentially on \(N\) is multiplied only by a polynomial in
\(\log B\); this is what makes the FPT consequence unconditional in the bit model.

## Fixed \(q\)

| Quantity | Bound | Source |
|---|---|---|
| pivot charts | \((q+1)k^q\le\mathcal L^{q+1}\) | \(k\le n\le\mathcal L\) |
| variables \(N\) | \(q\omega+q\omega+2\omega=O(q^2)\) | \(X,G,x\) |
| polynomials \(s\) | \(O(k)=O(n)\) | rank-consistency + Gram |
| degree \(D\) | \(O(k)=O(n)\) | Gram degree 4, \(e_j\) degree \(O(j)\) |
| coefficient bit length \(B\) | \(\operatorname{poly}(n,\mathcal L)\) | rational preprocessing |
| monomials | \(k^{O(q^2)}=\mathcal L^{O(q^2)}\) | fixed \(q\) |

Conclusion: \(\mathcal L^{O(q^2)}\).

### Fixed-\(q\) count reconciliation

- Pivot charts: \(\binom{k}{\omega}\le k^q\le n^q\).
- Variables: \(X\) has \(q\omega\), \(G\) has \(q\omega\), and the
  certificate has \(2\omega\); total \(2q\omega+2\omega\le2q^2+2q\).
- Free-row equations: at most \(r(2k-d_0)\le2qk\) scalar equations before
  eliminating the unknown entries of \(B\).
- Rank consistency: \(M\) has \(O(k)\) rows and
  \(\omega(k-\omega)\le qk\) columns; the disjunction has \(O(k)\) branches.
- Gram/rank constraints: entries degree \(\le4\), \(e_t\) degree \(4t\),
  \(t\le q\).
- Monomials: \(k^{O(q^2)}=n^{O(q^2)}\).

The count is structural; the exact constants in the monomial bound are not
claimed.

## Fixed \(\kappa_{\rm obs}\)

Assume \(r\ge1\), so \(k\le d_0\le\kappa_{\rm obs}\) (Lean:
`finrank_domain_le_freePairSpace`, `freePairDim_le_kappaObs`).

| Quantity | Bound | Source |
|---|---|---|
| free-row variables | \(\kappa_{\rm obs}\) | Lemma B |
| certificate variables | \(2\omega\le2\kappa_{\rm obs}\) | Gram certificate |
| total \(N\) | \(\kappa_{\rm obs}+2\omega=f(\kappa)\) | discrete \(\omega\) is a disjunction |
| polynomials \(s\) | \(2\omega+O(1)=f(\kappa)\) | \(e_\omega,e_{\omega+1}\), \(B^{\mathsf T}Bx=e_0\) |
| degree \(D\) | \(\le\kappa_{\rm obs}+1\) | \(e_j\), Cauchy–Binet |
| coefficient bit length \(B\) | \(f(\kappa)\operatorname{poly}(\mathcal L)\) | Gram/determinant expansion |
| preprocessing | \(f(\kappa)\operatorname{poly}(\mathcal L)\) | \(k\times k\) Gram, \(\binom{k}{\omega}\le2^{\kappa}\) |

Conclusion: \(f(\kappa_{\rm obs})\operatorname{poly}(\mathcal L)\) bit operations
for \(r\ge1\).

## Preprocessing details to check

1. Kernel basis \(N\) of \([C;CA]\) over \(\mathbb Q\): Gaussian elimination,
   entries of bit length \(\operatorname{poly}(n,\mathcal L)\).
2. \(D\) with \(\ker D=\mathcal T\): same.
3. \(H=LN\), \(H_A=LAN\): sums of \(n\) products; bit length
   \(\operatorname{poly}(n,\mathcal L)\).
4. \(G_H,G_S\): \(k\times k\), entries sums of \(q\) products; bit length
   \(\operatorname{poly}(n,\mathcal L)\).
5. \(e_j(G)\): determinant expansion, \(k^{O(j)}=f(\kappa)\) terms; coefficient
   growth \(f(\kappa)\operatorname{poly}(\mathcal L)\).
6. \(B^{\mathsf T}B\): Cauchy–Binet with \(\binom{k}{\omega}\le2^{\kappa}\)
   terms, \(\omega\times\omega\) determinants; same bit bound.

## Open audit items

- \(r=0\): **resolved** (§8.1). The spectral condition is decided by the rational
  linear system (R0) — \((2\omega-1)q\omega\) unknowns, \(2\omega^3\) equations — whose
  consistency is a fraction-free elimination on an integer system of bit size
  \(\operatorname{poly}(q,\omega,\mathcal L_0)\); no Kronecker form is computed.
  Residual: the Hadamard/elimination constants are standard but not audited line by line.
- Constants in the monomial count for fixed \(q\).
- \(k=0\), \(\omega=0\) direct checks.
- Exact coefficient bounds in items 3–6.
