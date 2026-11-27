# FOUNDATIONS —— 基础事实清单（改动前必须核对）

> 2026-11-28 起生效。目的：防止 692/631/661/768 那类“基础未检验就向下推”的错误重演。
> 每条都有一条**可机器检查**的形式；`certificates/foundations_check.py` 负责回归。

## F1 标准块形与纤维

- $N=\begin{bmatrix}I_k\\0\end{bmatrix}$（$n\times k$ 列满秩）；$W=\begin{bmatrix}W_{\mathrm{top}}\\W_{\mathrm{bot}}\end{bmatrix}$；
- $T=\{lW:lN=0\}=\operatorname{row}(W_{\mathrm{bot}})$；
- $L=[H|M]$（$q\times n$）满足 $LN=H$；$M$ 为 $q\times(n-k)$；
- **纤维公式**：
$$LW=H\,W_{\mathrm{top}}+M\,W_{\mathrm{bot}} .$$
（错误版本：$LW\in T^q$。反例：693。）

## F2 中心化

$$Z''=Z'+W_{\mathrm{top}},\qquad G'=G-HW_{\mathrm{top}}\in T^q,$$
$$P(\lambda)=\lambda H-HZ''-G',\qquad ZH=HZ''+G'.$$
所有 $T$-理论（697/725/726/734/739/749/753/761/768）必须用 $(Z'',G')$。

## F3 仿射纤维

$$F_i=T\cap(U-H_iZ''),\qquad \mathcal F_U=\prod_i F_i .$$
若 $F_i\ne\varnothing$：$F_i=g_i+(U\cap T)$，$\dim F_i=a=\dim(U\cap T)$，$\dim\mathcal F_U=q\,a$。

## F4 非退化二分（标准块形：$CN=0$、$CW=0$、$\operatorname{rank}[C;CA]=n-k$）

$$\dim\operatorname{row}[L;CA;C]=(n-k)+d',\qquad d'=\operatorname{rank}H .$$
故 $d'=k$ ⇒ $(5a)$ 自动；非退化 $\iff d'<k$。

## F5 判定链（与 Paper I/II 对接，不算新）

$$(5b)\iff \gcd(\text{全部 }d'\text{-子式})=1\iff \operatorname{rank}M=2d'.$$

## F6 坏集

$$\mathcal B_U=\pi_\theta(\{(\theta,\lambda):\ f_j(\lambda;\theta)=0\ \forall j\})$$
是**构造集**，一般不是闭代数集；反例见 765（$\mathcal B_U=\{x\ne0\}$）。

## 使用规则

1. 任何新命题开工前：逐条核对 F1–F4 是否与本文档一致；
2. 任何基础改动后：跑 `python certificates/foundations_check.py`，失败则停止；
3. 发现与本文档冲突的旧文档：以本文档为准，并在 `RETRACTIONS.tsv` 登记影响范围。
