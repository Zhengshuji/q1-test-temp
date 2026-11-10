# Paper build and status

**Status: draft, not a submission.** The Lean algebraic kernel is green. The 84 review
fixed the real-observer convention, the Renegar bit bound, the A.1 rank argument, and the
Appendix B encoding. The 85 review closed the \(r=0\) branch: the degree bound
\(\deg S\le2\omega-2\) turns the spectral condition into a finite rational linear system,
so the zero-free-row case is a deterministic polynomial-time test (Proposition 3c, §8.1).
The remaining obligations are bookkeeping (coefficient-size constants) and the
verification pass in `FREEZE_CHECKLIST.md`.

## Files

| File | Purpose |
|---|---|
| `q1_parametric_algorithms.md` | the paper (Markdown, English) |
| `CLAIMS.md` | claim ledger: 6 lemmas + 4 theorems, status and dependencies |
| `LEAN_MAP.md` | paper statement ↔ Lean declaration map, with coverage gaps |
| `verification_log.md` | exact scripts and Lean build/axiom outputs |
| `COMPLEXITY_AUDIT.md` | structural audit of the fixed-\(q\) and FPT bounds; Renegar dependence |
| `FREEZE_CHECKLIST.md` | theorem/lemma inventory, cross-references, external-reference checks, freeze conditions |
| `lean/Q1Paper/` | mirror of the WSL Lean project |

## Lean project

Source of truth (WSL):

```text
/home/zsj/WorkSpace/lean4/Q1Paper
```

Build:

```bash
cd ~/WorkSpace/lean4/Q1Paper
export PATH="$HOME/.elan/bin:$PATH"
lake build Q1Paper
lake env lean Q1Paper/Audit.lean
```

Current status:

- toolchain `leanprover/lean4:v4.35.0`;
- Mathlib path dependency on the prebuilt copy;
- `Q1Paper/Basic.lean` compiles;
- `Q1Paper/Legacy/` reuses `KappaObs` and the B.24 quotient-factor lemmas, rebuilt inside the new project;
- axiom audit: `propext`, `Classical.choice`, `Quot.sound` only.

## Scope

The paper covers algorithmic and structural results only. Hardness, gadgets, wiring,
and failed attempts are archived in `HISTORY.md`, `ATTEMPTS.md`, and
`workspace/augmentation_family/attempts/`; they are not part of the paper.

## Chinese summary

本文固定两条参数化算法：固定观测器阶 \(q\) 时 \(q1\in\mathrm P\)（XP 型，
\(\mathcal L^{O(q^2)}\)）；固定 \(\kappa_{\rm obs}\) 时 \(q1\in\mathrm FPT\)（对所有 \(r\ge0\)）。
零自由行（\(r=0\)）由有限有理线性系统（\((2\omega-1)q\omega\) 个未知量、\(2\omega^3\) 个方程）
在确定性多项式时间内判定，并给出显式见证。
论文同时给出 \(q1\in\exists\mathbb R\) 与组合上界，不声称解决一般 \(q1\)。
Lean 工程独立重建，用于验证代数与归约部分；QE/复杂度部分在论文中作纸面证明并引用标准界。
