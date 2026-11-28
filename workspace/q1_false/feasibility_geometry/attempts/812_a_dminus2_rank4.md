# 812 $a=d'-2$ 的二次约束：每个二阶子式的秩 $\le4$，直接编码任意二次型被挡住

## 目标

检验 ChatGPT 建议的路线：$a=d'-2$ 的坏性条件（商空间维数 2，$\operatorname{rank}\pi_S P_0(\lambda)<2$）
能否直接编码任意二次方程组，从而得到 $\exists\mathbb R$-hard 归约。

## 设想与理由

$a=d'-2$ 时 $\pi_S P_0(\lambda)$ 是 $q\times k$ 矩阵，秩 $<2$ 等价于所有 $2\times2$ 子式为零。
每个子式是 $\lambda$ 的二次多项式，系数是图卡变量 $x$ 的二次型。若这些二次型能任意独立，
就有希望编码一般二次可行性；若不能，直接归约被结构挡住。

## 做法

取商空间 $W=V/S$（$\dim W=2$），行 $r_i(\lambda)=\lambda h_i-k_i\in W$，其中
$h_i=\pi_S(H_i)$、$k_i=\pi_S(H_iZ''+G_{0,i})$ 都随图卡变量 $x$ 线性变化。对任意 $i,j$：
$$q_{ij}(\lambda)=\det\bigl(r_i(\lambda),r_j(\lambda)\bigr)
=\lambda^2\det(h_i,h_j)+\lambda\bigl(\det(h_i,k_j)+\det(k_i,h_j)\bigr)+\det(k_i,k_j).$$

**观察（[已证-纸面]）**：固定 $\lambda$，$q_{ij}(\lambda)$ 是 $x$ 的二次型，且其对称矩阵的秩
$\le4$。理由：$r_i(\lambda)=A_i x+b_i$，其中 $A_i:\mathbb C^n\to W$ 的秩 $\le2$；
$\det(r_i,r_j)$ 的二次项矩阵是 $A_i^{\mathsf T}JA_j+A_j^{\mathsf T}JA_i$（$J$ 为 $W$ 上的
辛形式），其秩 $\le\operatorname{rank}A_i+\operatorname{rank}A_j\le4$。

因此：

- 单个二阶子式**不能**表示秩 $>4$ 的任意二次型；
- 若图卡变量维数 $n>4$，一般二次型不在单个子式的像里；
- 要编码任意二次方程组，必须利用多个子式的**合取**与 $\exists\lambda$ 消元，而不是逐个子式直接对应。

**这不是不可能性定理**：合取 + 消元可能仍表达丰富条件；但"把每个二次方程直接对应到一个二阶子式"
的朴素归约被秩 $\le4$ 挡住。

## 进展

- 得到上述秩 $\le4$ 的结构观察，[已证-纸面]。
- 未能构造 $\exists\mathbb R$-hard 归约；也未能证明合取整体不能编码任意二次系统。
- 这与 ChatGPT 的判死条件一致：直接编码路线需要额外结构，不能想当然。

## 最终结论

$a=d'-2$ 的单个二阶子式是秩 $\le4$ 的二次型；朴素"一方程对一子式"的归约不成立。
是否存在利用合取/消元的 $\exists\mathbb R$-hard 归约，仍开放。

## 放弃原因

不适用（这是判死条件的记录，不是路线失败）。

## 残留价值

- 给出了 $a=d'-2$ 二次约束的明确秩上界，防止后续写出"任意二次型可直接编码"的假归约；
- 指出若要继续 q1_true，应寻找"秩 $\le4$ 二次型 + 合取 + $\exists\lambda$"能表达的 $\exists\mathbb R$-hard 子问题，
  或转而研究合取整体的结构限制。

## 相关文件

- [808](808_thin_codim1_linear.md)（余维 1 线性化）；
- [811](811_max_rank_min_form.md)（商空间最大秩锐化）；
- [806](806_rho_criterion_not_necessary.md)（商空间判据）。
