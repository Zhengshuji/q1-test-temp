# 依赖引理：有效 Bezout 界与实 QE 复杂度

> 2026-11-09。261 的 FPT 定理依赖两个标准事实。本文件把它们写成可引用的引理，
> 并说明本项目只需要“界存在且只依赖尺寸”，不需要最优常数。
> 状态：**M2（纸面；标准代数/实代数几何）**。

## 目标

把 261 的两个外部依赖写成明确引理，避免“次数界未证”的漏洞。

## 设想与理由

261 需要：
1. $(5b)$ 的 Bezout 证书 $\\sum g_i f_i=1$ 中 $g_i$ 的次数有只依赖 $q,k,\\omega$ 的界；
2. 固定维数实量词消去的复杂度对变量数/方程数/次数是 $f(m,s,d)\\operatorname{poly}(\\mathcal L)$。

两者都是标准结果；本项目只需存在性界，不需要显式最优值。

## 做法

### 引理 B1（有效 Bezout 界）

设 $f_1,\\dots,f_s\\in K[x]$（$K$ 为域），$\\deg f_i\\le d$，且 $\\gcd(f_1,\\dots,f_s)=1$。
则存在 $g_1,\\dots,g_s\\in K[x]$ 与只依赖 $s,d$ 的界 $D(s,d)$，使
$$\\sum_i g_i f_i=1,\\qquad \\deg g_i\\le D(s,d).$$

*证明思路*：对 $s$ 归纳。$s=2$ 用扩展 Euclid，$\\deg g_1<\\deg f_2$、$\\deg g_2<\\deg f_1$。
$s>2$ 时令 $h=\\gcd(f_1,\\dots,f_{s-1})$，用归纳假设得 $\\sum_{i<s}a_i f_i=h$ 与 $u h+v f_s=1$；
把 $u a_i$ 对 $f_s$ 做带余除法，把余式作为 $g_i$，并把商吸收进 $g_s$；
最后用 $g_i\\mapsto g_i+h_i f_s,\\ g_s\\mapsto g_s-\\sum h_i f_i$ 消去 $g_s$ 的高次项。
每一步次数增长只依赖 $s,d$，故存在 $D(s,d)$（粗略地可做成 $D\\le(s d)^{O(s)}$ 型）。
本项目只需存在性；$s\\le2^k$、$d\\le\\omega$，故 $D=D(\\kappa_{\\rm obs})$。$\\square$

**注**：不需要 $D$ 的具体形式；即使是指数级，固定 $\\kappa_{\\rm obs}$ 时仍是常数。

### 引理 QE1（固定维数实 QE）

设 $\\varphi$ 是 $\\mathbb R$ 上由 $s$ 个多项式（次数 $\\le d$、变量数 $\\le m$、整系数比特长 $\\mathcal L$）组成的公式。
则判定 $\\varphi$ 的复杂度为
$$(s d)^{O(m)}\\operatorname{poly}(\\mathcal L).$$
（Basu–Pollack–Roy 的实代数几何算法；这是标准界。）

### 推论

261 的系统中 $m,s,d\\le f(\\kappa_{\\rm obs})$，故
$$(s d)^{O(m)}\\operatorname{poly}(\\mathcal L)=f(\\kappa_{\\rm obs})\\operatorname{poly}(\\mathcal L),$$
即 FPT。

## 进展

* 把 261 的两个依赖写成引理；
* 明确只需存在性界，$D(\\kappa)$ 可以很大；
* FPT 结论不依赖最优 Bezout 常数。

## 最终结论

* 固定 $\\kappa_{\\rm obs}$ 的 FPT 定理在标准 Bezout + QE 界下成立；
* 若要写进论文，需引用 BPR 书与有效 Bezout 的标准陈述；
* 常数是理论级的，实际不可用。

## 放弃原因

* 未给 $D(s,d)$ 的显式公式；
* 未复述 BPR 证明；
* 未处理实点/复点编码细节。

## 残留价值

* 两个可引用的依赖引理；
* 明确的“只需存在性”论证；
* 与 261 对齐。

## 相关文件

* [attempts/261](261_fpt_formal.md)
* [attempts/260](260_fpt_kappa.md)
* [docs/05 Q10](../../../docs/05_open_questions.md)

## 状态

* 依赖引理：**[M2 纸面]**。
* 显式常数：**[未做]**。
