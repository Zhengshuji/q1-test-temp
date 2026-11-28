# 804 坏集在 Grassmannian 上**不**闭（回答 Paper V §VI(E)）

## 目标

Paper V 的 §VI(E) 把"坏集在整条 $\mathrm{Gr}(d',k)$ 上闭"列为开放，并指出它只在固定 $a=\dim(U\cap T)$ 的层上被证明。
本文给出**否定回答**：坏集可以不是闭的——坏点可以累积到一个**可行**的极限点。

## 做法与计算

取 802 里的整层坏实例：$k=4$、$d'=2$、$q=3$、$T=\operatorname{span}\{e_1,e_2\}$、$Z''=e_1e_1^\top$；
在 $a=1$ 的图卡 $U_\epsilon=\operatorname{span}\{e_1,\ e_2+\epsilon e_3\}$ 上，802 已用精确计算确认**全部相容点都坏**
（$\rho(0)=a=1<d'=2$，一致坏）。

让 $\epsilon\to0$，图卡点收敛到

$$U^\ast=T=\operatorname{span}\{e_1,e_2\}\qquad(a=2).$$

在 $U^\ast$ 处：$H$ 取行 $e_1,e_2,e_1+e_2$（行空间 $=T$），$HZ''$ 的行是 $(1,0,0,0),(0,0,0,0),(1,0,0,0)$，
故 $U^\ast Z''=\mathbb Ce_1\subseteq T=U^\ast$，**相容**。纤维行可取遍 $T$，于是可以挑到

$$G'=\begin{pmatrix}0&0&0&0\\0&0&0&0\\2&1&0&0\end{pmatrix},$$

对 $\lambda H-HZ''-G'$ 的 $18$ 个 $2$-阶子式取 $\gcd$，得 $\deg_\lambda=0$ ⟹ **$U^\ast$ 可行**（`thin_boundary_limit.py`）。

## 结论

$U^\ast$ 的每个邻域都含坏点（$a=1$ 层上的那些），而 $U^\ast$ 本身**可行**，于是

$$\mathcal B\ \text{在}\ \mathrm{Gr}(d',k)\ \text{上不闭},\qquad
\overline{\mathcal B}\supsetneq\mathcal B .$$

即 Paper V §VI(E) 的答案是**否**：坏集不是闭集，可行集也不是开集；"只在层上闭"就是这个现象的影子
（层内的闭不像整体闭那样能穿过 $a$ 的跳变）。

## 等级

**[精确验证]**：$U^\ast$ 处的可行证书（显式 $G'$、18 个 $2$-阶子式的 $\gcd$ 次数 $0$）与
802 的整层坏（同一 $Z''$、同一 $a=1$ 图卡）都是精确有理计算，脚本可重跑。

## 对 Paper V 的影响

- §VI(E) 从"开放"变成"**已答（否）**"；
- 若延续"fixed spectral factor"那套语言：坏性在层上闭、但不沿 $a$ 的跳变传递，这正是"逐层闭 $\ne$ 整体闭"的具体机制；
- 后续若要做"外层可行集的结构"，必须放弃"可行集是开集"的想法，改用**构造性**描述
  （例如"可行 $\iff\exists G'$ …"，这是定义本身）。

## 相关文件

- 脚本：[thin_boundary_limit.py](../thin_boundary_limit.py)；
- 整层坏的来源：[802](802_thin_two_extremes.md)；
- **可直接粘贴的 tex 片段**（供 Paper V §VI(E)）：[804_paperV_E_tex_snippet.md](804_paperV_E_tex_snippet.md)；
- Paper V：artifact 仓库的 `paper/paper_V_fibre.tex` §VI(E)。
