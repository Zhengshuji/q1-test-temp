# 804 附录：可直接粘贴的 tex 片段（供 Paper V 的 §VI(E) 使用）

> Paper V 由另一条工作线维护；本文件只给出**可粘贴**的 LaTeX 与插入位置，结论与证书见
> [804_bad_not_closed.md](804_bad_not_closed.md) 与 `../thin_boundary_limit.py`。

## 插入位置

1. `\subsection{Status of the results}` 的表里，把 "Cor. 12 (closedness) & conditional" 一行改为
   **answered (negatively)**，并在 Remark 列写 "stratum-wise only; not closed on $\mathrm{Gr}(d',k)$, Example~\ref{ex:noclose}"；
2. §VI(E)（`\item \emph{Global closedness of the bad set.}`）整条替换为下文；
3. 在 Example~\ref{ex:thin-nonzero} 之后新增一个 example（下面第二段）。

## §VI(E) 的替换文本

```latex
\item \emph{Global closedness of the bad set: answered negatively.} Corollary~\ref{cor:closed} gives
closedness on each stratum of constant $a=\dim(U\cap T)$; closedness on the whole of
$\mathrm{Gr}(d',k)$ is \emph{false}. By Example~\ref{ex:noclose} the bad set has a limit point that is
feasible: the stratum $a=1$ is entirely bad there, while its boundary point $U=T$ ($a=2$) admits a
witness. Hence $\mathcal B$ is not closed and the feasible set is not open, so the stratum-wise
statement of Theorem~\ref{thm:closed} cannot be upgraded by patching strata together. What remains
open is a constructive description of the feasible set that is stable under such degenerations.
```

## 新增 example

```latex
\begin{example}[The bad set is not closed on the Grassmannian]\label{ex:noclose}
Take $k=4$, $q=3$, $d'=2$, $T=\operatorname{span}\{e_1,e_2\}$, $Z''=e_1e_1^{\top}$ and the chart
$U_\epsilon=\operatorname{span}\{e_1,\ e_2+\epsilon e_3\}$. Every compatible point of this chart is
bad: $HZ''$ has all its rows in $T\cap U_\epsilon=\mathbb Ce_1$, so at $\lambda_0=0$ the pencil
$-(HZ''+G')$ has rank at most $1<d'$ for every $G'$ in the fibre (Proposition~\ref{prop:coeff}).
Letting $\epsilon\to0$ gives $U^\ast=T$, where $U^\ast Z''=\mathbb Ce_1\subseteq U^\ast$, so $U^\ast$
is compatible; and $U^\ast$ is feasible, with witness
$G'=\begin{bsmallmatrix}0&0&0&0\\0&0&0&0\\2&1&0&0\end{bsmallmatrix}$ making the gcd of the $18$
$2$-minors of $\lambda H-HZ''-G'$ equal to a nonzero constant. Thus $\mathcal B$ is not closed in
$\mathrm{Gr}(d',k)$: $\overline{\mathcal B}\supsetneq\mathcal B$.
\end{example}
```

## 附注（写进 proof 或 remark 均可）

- 该反例同时说明"可行集不是开集"，所以任何"可行集含开稠密子集"的论证都不能升级为全局陈述；
- 它与 §VI(A) 的 $Z''\neq0$ 薄层反例（Example~\ref{ex:thin-nonzero}）**不同**：那个例子说明"薄层可以可行"，
  这个例子说明"整层坏可以贴着可行点"。
