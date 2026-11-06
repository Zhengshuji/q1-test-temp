# 退化与边界情形（论文用；按专家第五轮 §5 的建议）

> 专家建议在论文里设专门一节"Degenerate and boundary cases"，并区分四类情形：
> 定理仍真但表述空洞 / 维数或秩公式改变 / 射影几何论证不再适用 / 原问题本身变平凡。
> 本文件是这一节的底稿。

## 1. 已识别的四种（报告里原有的）

| 情形 | 后果 | 处理 |
|---|---|---|
| $K=\ker[C;CA]=0$ | $\operatorname{rank}[C;CA]=n$，故 $Q_{\mathcal L}(\lambda)$ 含秩 $n$ 的行块 ⟹ $\operatorname{rank}Q_{\mathcal L}(\lambda)=n$ 对一切 $\lambda$ ⟹ **$(5b)$ 自动成立** | 单列命题；并注意 $\mathbb P(K)=\varnothing$，B.13 的覆盖判据空洞 |
| $V=0$ | 则 $\mathcal L=0$、$C=0$，$Q_{\mathcal L}\equiv0$、$h=0$；$(5a)$ 与 $(5b)$ 都成立 | 单列平凡情形（涉及 $\mathbb P(V)$、$\mathbb P(W)$ 的语句需先排除）|
| $\operatorname{rank}\mathcal L<q$ | $\mathcal L$ 有冗余行；结构公式必须用 $\operatorname{rank}\mathcal L$ 而非 $q$ | 保留在一般定理里；特别注意 $d_\infty=h-\operatorname{rank}\mathcal L$（**不是** $h-q$）|
| $L_0=0$ | B.9 的严格不等式在 $L_0\ne0$ 下证；固定行约束消失，可能允许更简单的增广 | 单列特殊族，不套用一般下界 |

## 2. 需要补充的（专家第五轮 §5.2）

| 情形 | 后果 | 处理 |
|---|---|---|
| $V_0=V\cap K=0$ | $W_K=\mathcal LV_0=0$ ⟹ 无部分特征向量 ⟹ **$(5b)$ 成立** | 推论（比 $W_K=0$ 更易验证）|
| $W_K=\mathcal LK=0$ | 同上：无 $0\ne w\in W_K$ ⟹ **$(5b)$ 成立** | 推论（由 B.24 的判据直接得到）|
| $S=V\cap\ker\mathcal L=0$ | $\mathcal L|_V$ 单射 ⟹ $\dim W_0=\dim V_0$；**不**由此推出 $W=W_0$（需 $V_0=V$）| 单列"最干净"情形；不要混同 $W$ 与 $W_0$ |
| $\rho=0$ | 零商层（B.3）：$\mathcal V\subseteq\mathcal J$，$(5b)$ 自动 | 单列层；注意 $\rho$ 与 $\dim W_K$ 是**两个不同的量**，建议用 $\rho_W$ 与 $\omega:=\dim W_K$ 两个符号 |
| $q=0$ | 空增广（仅当 $r=0$ 时可能）| 边界情形，定义要覆盖空矩阵 |
| $h=0$ | 零铅笔；法秩与"零阶子式的 gcd"约定要显式给出 | 直接处理，不套用正秩的行列式因子定理 |
| $\mathbb P(K)$ 或 $\mathbb P(V)$ 为空 | B.13 的维数论证不适用 | 先设正维假设，再补空空间情形 |
| 无穷谱参数 | $(5b)$ 只对**有限** $\lambda$ 量化，**不**要求无穷远处满秩 | 必须区分"有限秩降的避免"与"含无穷远的射影秩保持"——后者是更强的条件，$(5b)$ 不要求它 |

## 3. 两条可以立刻写成推论的

**推论 1（$K=0$）** 若 $\ker[C;CA]=0$，则 $(5b)$ 自动成立（对任意 $\mathcal L$）。
*证明*：$\operatorname{rank}[C;CA]=n$ ⟹ $Q_{\mathcal L}(\lambda)$ 的 $CA,C$ 行块已秩 $n$（列数 $n$）⟹ 满列秩。

**推论 2（$W_K=0$）** 若 $\mathcal L\ker[C;CA]=0$，则 $(5b)$ 成立。
*证明*：由 B.24 的判据 $(5b)$ 失败 $\iff\exists0\ne w\in W_K:\Phi_K(w)\in\mathbb Cw$；$W_K=0$ 时不存在这样的 $w$。$\square$
（注意：$W_K=0$ **不**等价于 $V_0=0$；$V_0=S$ 时也成立。）

## 4. 写论文时的顺序建议

1. 先给**一般情形**（$K\ne0$、$V\ne0$、$\operatorname{rank}\mathcal L$ 任意、$L_0\ne0$、$h>0$），
   并全程用 $\operatorname{rank}\mathcal L$ 与 $\dim W_K$；
2. 再给上面两条推论；
3. 最后列"空射影空间 / $q=0$ / $h=0$ / 无穷远"四条**约定性**处理；
4. 明确写出：$(5b)$ 不要求无穷远处满秩（B.6 会给出无穷初等因子）。

## 5. 与项目内已有结果的对齐

* B.6 的 $d_\infty=h-\operatorname{rank}\mathcal L$、右最小指标全零——这些**只在 $(5a)$ 下**成立，写进一般情形；
* B.9 的严格不等式需要 $L_0\ne0$——写进"$L_0=0$ 的情形"；
* B.13 的覆盖判据需要 $\mathbb P(K)\ne\varnothing$ 与 $\mathcal B=\varnothing$——写进其自身条目，不在一般定理里。
