> **专家 71 号更正（见 [237](237_71_verdict.md)）**：
> （1）$(5a)\iff ad=bc$ 只在 $(c,d)\ne(0,0)$ 成立；$(c,d)=(0,0)$ 时要求 $a=b=0$；
> （2）$(5b)$ **不是**对所有 $L$ 自动——chart 上 $(1,0,1,0,0)$ 与 $(1,-5,1,-5,0)$ 都是 $(5a)$ 成立、$(5b)$ 失败；
> （3）$l=(0,1,0,0,0)$ **不是** $(5a)$ 见证；真正的边界见证是 $(0,0,1,1,0)$（$a=0$、rankH=2、$(5a)(5b)$ 都成立）。
> 所以本文件是“条件门”，不是 sound 归约。

# (5a) 门（六）：显式乘法门 $\det=ad-bc$，$(5b)$ 自动——但 soundness 有分支

> 2026-11-09。系统搜索找到一个 **$(5a)$ 显式门**：
> $n=5$、$p=1$、$q=2$，$C=e_5^*$、$L_0=e_1^*$，$L=[e_1^*;l]$，
> 则 $(5a)\iff ad-bc=0$（$l=(a,b,c,d,e)$），而 $(5b)$ 对**所有** $L$ 成立（子式 gcd $=1$）。
> 在 chart $l=(1,x,y,z,0)$ 上，这就是 $z=xy$。
> 但 $a=0$ 的分支给出不满足 $z=xy$ 的“伪见证”，soundness 尚未解决。状态：**精确验证 + 分支问题**。

## 目标

构造一个真正的 $(5a)$ 乘法门，并检查 $(5b)$、秩约定与 soundness。

## 设想与理由

对 $q=2$ 的 $(5a)$：$M=[lA;L_0;l;CA;C]$（$5\times5$），
$(5a)\iff\det M=0$（当 $\operatorname{rank}M_0=4$，$M_0=[L_0;l;CA;C]$）。
搜索 $A$ 使 $\det M$ 恰为门多项式。

## 做法与结果

### 1. 找到的实例

$$A=\begin{bmatrix}
1&1&-1&0&1\\
-1&0&0&-1&1\\
0&1&-1&0&1\\
0&0&0&-1&0\\
-1&1&0&0&0
\end{bmatrix},\qquad
C=e_5^*,\quad L_0=e_1^*,\quad l=(a,b,c,d,e).$$
精确计算：
$$\det M=ad-bc.$$
即 $(5a)\iff ad=bc$（$2\times2$ 块 $\begin{bmatrix}a&b\\c&d\end{bmatrix}$ 秩 $\le1$）。

在 chart $l=(1,x,y,z,0)$：
$$\det M=z-xy,\qquad (5a)\iff z=xy.$$

### 2. $(5b)$ 自动

$N=\ker[C;CA]$（$5\times3$），$H=LN$、$H_A=LAN$；$P$ 的三个 $2\times2$ 子式（符号 $a,\dots,e$）的 gcd
$$\gcd=1.$$
所以 $(5b)$ 对**所有** $L$ 成立，不需要额外 guard。

### 3. 秩约定

对 $l=(1,x,y,z,0)$：$\operatorname{rank}[C;L]=3=p+q$ ✓。

## 分支问题（soundness）

一般 $l=(a,b,c,d,e)$ 的可行条件是 $ad=bc$。若 $a\ne0$，取
$$x=b/a,\quad y=c,\quad z=d\ \Longrightarrow\ z=xy.$$
但 $a=0$ 时 $bc=0$，出现两个分支：
- $a=b=0$：$c,d$ 自由；
- $a=c=0$：$b,d$ 自由。

这些分支满足 $(5a)(5b)$，但不对应 $z=xy$。例如 $l=(0,1,0,0,0)$：$\operatorname{rank}H=1$、$\gcd=1$，是**伪见证**。

因此当前实例**不是 sound 的**；需要：
1. 用固定枢轴/额外汇条件强迫 $a\ne0$（例如让 $a=0$ 时某个秩条件失败）；
2. 或换一个锚定位置，使门块的对角元由固定行给出（专家的 anchored gate）。

## 进展

* 找到第一个真正的 $(5a)$ 乘法门：$\det=ad-bc$；
* $(5b)$ 自动（gcd $=1$），rank 约定满足；
* 定位 soundness 的 $a=0$ 分支问题；
* 这也**否证**了 233 的 no-drop 猜想（$(5a)$ 可以是行列式门）。

## 最终结论

* $(5a)$ 可以精确编码乘法：$\det M=ad-bc$；
* 加上 $(5b)$ 自动，这已是一个“压缩层单门”；
* 但 soundness 需要消除 $a=0$ 分支，否则有伪见证；
* 下一步：锚定 $a$（固定枢轴）或证明 $a=0$ 分支被其他条件排除。

## 放弃原因

* 未消除 $a=0$ 分支；
* 未做完整 observer soundness/completeness；
* 未扩展到电路。

## 残留价值

* 一个显式的 $(5a)$ 乘法门（核心突破）；
* $(5b)$ 自动的实例；
* 明确的 soundness 缺口。

## 相关文件

* [attempts/229](229_gate_seed.md)–[233](233_no_drop_obstruction.md)
* [for_expert 68/69 answer](../../for_expert/archive/68_69-answer.md)

## 状态

* 门：**[精确验证，L1+L2]**。
* Soundness：**[未解决]**。
