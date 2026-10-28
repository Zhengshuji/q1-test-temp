# 被推翻的命题（反例库）

> 这些命题**曾经**是本项目的主猜想。全部被精确反例推翻，证书保留在此。
> 证书 = 带矩阵数字的 JSON，可用 `tools/verification/c164_trusted_baseline.py` 的有理数判据复核。

---

## R1 · $q_{\min}=\dim V+1$

**陈述**：$q_{\min}=\dim V+1$，其中 $V=\langle S\rangle_{A'}$ 是 $S=\operatorname{row}(R_0)$ 在 $A'$ 下的不变闭包。
**推翻**：$n{=}5$、$p{=}2$、$q{=}1<\dim V+1=2$。
**证书**：`certificates/counterexample_refute_dimV1.json`
**崩点**：$S\not\subseteq\mathcal A$（Gap A）。
**历史**：这是最早的主攻方向，见 [archive/attempts_2026-10/q1_false/01_dimV_plus_1.md](../../archive/attempts_2026-10/q1_false/01_dimV_plus_1.md)。

---

## R2 · $q_{\min}=d+\max(c_0,1)$

**陈述**：$q_{\min}=d+\max(c_0,1)$。
**推翻**：三份证书——`counterexample_candidate.json`、`counterexample_d4.json`、`counterexample_p2.json`。
**典型**：$n{=}6,p{=}1,d{=}4,c_0{=}0$：$\dim V+1$-型的值给出 5，真值 3。

---

## R3 · $q_{\min}=\max(r+\varepsilon,\ \rho^*+1)$

**陈述**：$q_{\min}=\max(r+\varepsilon,\rho^*+1)$。
**推翻**：`counterexample_max_r_eps_rho_star_plus1_n5_2026-10-26.json`、`..._n6_....json`、
`counterexample_refute_layer_formula_2026-10-25.json`。
**反例族**：$\operatorname{row}(L_0)=\mathcal J$ 且 $\langle\mathcal J\rangle_A=\mathbb C^n$ 时 $q_{\min}=n$（[tools/certificates/c190_invariant_family.py](../../tools/certificates/c190_invariant_family.py)），而下界 $\rho^*+1$ 小得多。

---

## R4 · $F_3:\ q_{\min}=\max(r+\varepsilon,\ \rho^*+\max(c_0,1))$

**陈述**：上一条加上 $c_0$ 项（曾被认为是"最后幸存的闭式"）。
**推翻**：$n{=}4$、$d{=}2$、$r{=}2$、$c_0{=}1$、$\varepsilon{=}1$，$q_{\min}=4$ 而 $F_3$ 给 3。
**证书**：`certificates/counterexample_f3_n4_2026-10-27.json`（脚本 `tools/p_algorithm/c196_f3_counterexample.py`）
**机制**：$q{=}3$ 层 $(5a)$ 在整条 1 参数族上成立、$(5b)$ 全部失败 ⟹ 强制 $c=2$（$c_0$ 只是下界）。

---

## 正面证书（不是反例，但用于推翻公式）

| 文件 | 用途 |
|---|---|
| `certificates/certificate_middle_layer.json` | 中间层存在（$q_{\min}=2$，$d{=}2$，$c_0{=}1$，$\varepsilon{=}1$）|
| `certificates/certificate_rho0_lt_dimV.json` | $\rho^*=0<\dim V$ 的解 |
| `certificates/certificate_rhostar_lt_dimV.json` | $\rho^*<\dim V$ |
| `certificates/certificate_wide_bracket.json` | 夹逼可以很宽 |

---

## 复核

```bash
python tools/p_algorithm/c196_f3_counterexample.py     # R4（含 JSON 写出）
python tools/verification/c164_trusted_baseline.py     # (5a)/(5b) 的有理数判据
```
| **S1 判据的充要性**（$\dim K\ge\rho$）| [S1_criterion_iff.md](S1_criterion_iff.md) | `counterexample_s1.json`（$n{=}4,\rho{=}2,c{=}1$：判据假但 $(5a)\wedge(5b)$ 真）| 2026-10-28 |
