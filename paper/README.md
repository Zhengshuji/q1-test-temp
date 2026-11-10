# Paper build and status

**Status: complete draft, externally unreviewed.** All statements are proved in the text
or the appendices; the items not fully audited are the numerical constants flagged in
Appendix A.5 and `FREEZE_CHECKLIST.md`. The paper is a stage report, not the end of the
project: it states three theorems (fixed order; fixed effective dimension; membership in
\(\exists\mathbb R\)) and two corollaries, and makes no hardness claim.

Structure (after the 2026-11-10 renumbering): Theorem 1 = fixed \(q\) (XP), Theorem 2 =
fixed \(\kappa_{\rm obs}\) (FPT, all \(r\ge0\)), Corollary 2a = real-RAM form,
Theorem 3 = \(q1\in\exists\mathbb R\), Corollary 4 = combined bound. The \(r=0\) branch is
Proposition 3c (the 85 review's linear-system test).

## Files

| File | Purpose |
|---|---|
| `current/q1_parametric_algorithms.tex` | the paper — **source of record** (IEEEtran, `journal` option) |
| `current/q1_parametric_algorithms.pdf` | compiled PDF (12 pages), compiled in place |
| `q1_parametric_algorithms.md` | retired: a pointer stub only, kept so that old links resolve |
| `REVISION_PLAN.md` | 重排与仓库建设计划（9 节骨架、Literature Review、公式规则、仓库结构） |
| `REVIEW_NOTES.md` | companion note: residual risks, ranked, with the three questions to the reader |
| `CLAIMS.md` | claim ledger: 6 lemmas + 3 theorems + 2 corollaries, status and dependencies |
| `LEAN_MAP.md` | paper statement ↔ Lean declaration map, with coverage gaps |
| `verification_log.md` | exact scripts and Lean build/axiom outputs |
| `COMPLEXITY_AUDIT.md` | structural audit of the fixed-\(q\) and FPT bounds; Renegar dependence |
| `FREEZE_CHECKLIST.md` | theorem/lemma inventory, cross-references, external-reference checks, freeze conditions |
| `lean/Q1Paper/` | mirror of the WSL Lean project |

## PDF build

Requires TeX Live (tested with TeX Live 2024). From `paper/`:

```text
pdflatex q1_parametric_algorithms.tex
pdflatex q1_parametric_algorithms.tex
```

or `latexmk -pdf q1_parametric_algorithms.tex`. Two passes are needed for the
cross-references and the citation numbers.

From 2026-11-10 the `.tex` is the only source; the Markdown file was retired and the
`build/md2tex.py` converter moved to `trash/` (the migration commit is in the history).
Typographic conventions: IEEEtran `journal` (two columns), numbered sections (I., II., … and
A., B., … at the subsection level) with `\label`/`\ref` so that the in-text references read
"Section VIII-A"; `amsthm` statements keep the paper's own labels (`Lemma A`, `Lemma D1`,
`Theorem 2`, …) as optional arguments, because the text refers to them by name; tables are
`table*` floats with `booktabs`, a caption above the tabular, and a `\label`. The author
block is intentionally empty in this review copy.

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
