# $h=\\dim(\\mathcal Z^{\\perp}+W)$：正规秩的几何公式与它给出的必要条件

**状态**：**[已证-纸面]**（本文件）+ **[精确验证 240/240]**（[verify.py](verify.py)）。

## 记号

$\\mathcal L$ 行满秩，$\\operatorname{row}L_0\\subseteq\\operatorname{row}\\mathcal L$，
$\\mathcal Z=\\ker[C;\\mathcal L]$（$\\dim d=n-p-q$），故 $\\operatorname{row}[C;\\mathcal L]=\\mathcal Z^{\\perp}$
（$\\dim p+q$）。令
$$W=\\operatorname{row}[C;CA]\\quad(\\dim r_1),\\qquad
H=[\\mathcal L;CA;C],\\qquad h=\\operatorname{rank}H .$$

## 定理

$$\\boxed{\\ h=\\dim\\bigl(\\mathcal Z^{\\perp}+W\\bigr)\\ }$$

*证明*：$h=\\operatorname{rank}[\\mathcal L;CA;C]=\\dim(\\operatorname{row}\\mathcal L+W)$。
一方面 $\\operatorname{row}\\mathcal L\\subseteq\\mathcal Z^{\\perp}$ 给出 $\\operatorname{row}\\mathcal L+W\\subseteq\\mathcal Z^{\\perp}+W$；
另一方面 $\\mathcal Z^{\\perp}=\\operatorname{row}[C;\\mathcal L]=\\operatorname{row}C+\\operatorname{row}\\mathcal L\\subseteq W+\\operatorname{row}\\mathcal L$
（因为 $\\operatorname{row}C\\subseteq W$），故 $\\mathcal Z^{\\perp}+W\\subseteq\\operatorname{row}\\mathcal L+W$。
两边相等。$\\square$

**重要推论**：$h$ **只依赖** $\\mathcal Z$（与 $\\mathcal L$ 在 $\\mathcal Z^{\\perp}$ 里的具体补无关）——这与实验观察一致
（同一 $\\mathcal Z$ 换 200 种补，$h$ 恒为 8）。

## 推论 1（B.9 的几何形式）

记 $\\delta:=\\dim(\\mathcal Z^{\\perp}\\cap W)-p\\ \\ge0$（$\\operatorname{row}C\\subseteq\\mathcal Z^{\\perp}\\cap W$）。
由维数公式
$$h=\\dim(\\mathcal Z^{\\perp}+W)=r_1+q-\\delta,$$
于是
$$(5b)\\ \\Longrightarrow\\ \\delta\\ge1\\iff \\mathcal Z^{\\perp}\\cap W\\supsetneq\\operatorname{row}C
\\iff \\mathcal Z^{\\perp}+W\\subsetneq\\mathbb C^{n}\\ (\\text{当 }q+r_1\\le n).$$

## 推论 2（"见证"形式）

$\\delta\\ge1$ 等价于存在 $w\\in W\\setminus\\operatorname{row}C$ 使 $w\\perp\\mathcal Z$（即 $w^{\\mathsf T}z=0,\\ \\forall z\\in\\mathcal Z$）。于是

$$\\boxed{\\ (5b)\\ \\Longrightarrow\\ \\exists\\,w\\in W\\setminus\\operatorname{row}C,\\quad \\mathcal Z\\subseteq\\ker(w^{\\mathsf T})\\ }$$

即"可行 $\\mathcal Z$ 必须被 $W$ 里某个**额外**元素整块消灭"。

## 推论 3（自动满足的情形）

若 $q+r_1>n$，则 $h=\\dim(\\mathcal Z^{\\perp}+W)\\le n<q+r_1$，B.9 自动不构成障碍。
所以**整数障碍只可能在 $q\\le n-r_1$ 时触发**，且需要 $\\mathcal Z$ 处于"非一般位置"。

## 验证（[verify.py](verify.py)）

在公开例子（$n=8,p=r=2,r_1=4$）的 $q=3,4,5,6$ 上抽 240 个 $\\mathcal Z$（其中 160 个 $(5a)$ 可行）：
$h=\\dim(\\mathcal Z^{\\perp}+W)$ **240/240** 成立。

## 与既有结果的关系

* B.9（$h<q+r_1$ 必要）是本定理的直接推论——但本定理给出 $h$ 的**精确表达式**，
  并把它化为 $\\mathcal Z$ 的几何；
* 公开例子在 $q=4$ 处 $q+r_1=8=n$，故 $\\dim(\\mathcal Z^{\\perp}+W)\\le8$，而 $\\ge8$（因为 $\\ge q+r_1-\\)…），
  实际 $=8$ ⟹ $\\delta=0$ ⟹ B.9 必然触发（**这就是 §B 的结构解释**）；
* C4 的反例说明 Type III 存在：它满足 $\\delta\\ge1$ 但仍有有限初等因子。
