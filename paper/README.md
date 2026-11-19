# Paper build and status

**Status: split into two manuscripts (2026-11-15).** The single draft
`current/q1_parametric_algorithms.tex` (16 pp) was decomposed along the boundary between the two
research questions, and both parts compile independently:

| Manuscript | Question | Size | Sections |
|---|---|---|---|
| `current/paper_I_dec.tex` | deciding feasibility of a prescribed order | 14 pp | 9 + 2 appendices |
| `current/paper_II_minorder.tex` | minimum order and minimum-order construction | 8 pp | 7 |

`current/q1_parametric_algorithms.tex` is the **pre-split baseline**: it is kept as the historical
record and is no longer edited. Each manuscript is self-contained (Paper II restates the reduction it
needs and treats the decision procedure of Paper I as an explicit interface theorem), and its
bibliography lists only the entries it cites. The dependency map between the two is in
[`../workspace/paper_split/README.md`](../workspace/paper_split/README.md).

## Files

| File | Purpose |
|---|---|
| `current/paper_I_dec.tex` | Paper I — deciding feasibility — **source of record** |
| `current/paper_I_dec.pdf` | Paper I, compiled in place (14 pp) |
| `current/paper_II_minorder.tex` | Paper II — minimum order and construction — source of record |
| `current/paper_II_minorder.pdf` | Paper II, compiled in place (8 pp) |
| `current/q1_parametric_algorithms.tex`, `.pdf` | pre-split baseline, frozen |
| `q1_parametric_algorithms.md` | retired: a pointer stub only, kept so that old links resolve |
| `REVISION_PLAN.md` | 重排与仓库建设计划（9 节骨架、Literature Review、公式规则、仓库结构） |
| `REVIEW_NOTES.md` | companion note: residual risks, ranked, with the three questions to the reader |
| `CLAIMS.md` | claim ledger: 6 lemmas + 3 theorems + 2 corollaries, status and dependencies |
| `LEAN_MAP.md` | paper statement ↔ Lean declaration map, with coverage gaps |
| `verification_log.md` | exact scripts and Lean build/axiom outputs |
| `COMPLEXITY_AUDIT.md` | structural audit of the fixed-\(q\) and FPT bounds; Renegar dependence |
| `FREEZE_CHECKLIST.md` | theorem/lemma inventory, cross-references, external-reference checks, freeze conditions |
| WSL `~/WorkSpace/lean4/Q1Paper/` | the paper's Lean — only copy; the repository no longer mirrors it |

## PDF build

Requires TeX Live (tested with TeX Live 2024). From `paper/`:

```text
pdflatex paper_I_dec.tex
pdflatex paper_I_dec.tex
pdflatex paper_II_minorder.tex
pdflatex paper_II_minorder.tex
```

or `latexmk -pdf paper_I_dec.tex` (and likewise for Paper II). Two passes are needed for
the cross-references and the citation numbers. The pre-split baseline
`current/q1_parametric_algorithms.tex` is **not** built any more and is not mirrored to the
artifact repository; it stays here only as the historical record.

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
