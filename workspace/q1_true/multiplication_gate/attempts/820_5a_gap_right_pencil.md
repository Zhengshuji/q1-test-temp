# 820 右铅笔门的 $(5a)$ 缺口：598/601/613 不是合法的 q1 门

## 目标

复核 596 之后的右铅笔门（598 乘积门、601 线性门、613 不可约门、602 混合电路）是否满足 $(5a)$。
结论：**三者都不满足**；它们的"可行 $\iff$ 门"只验证了 $(5b)$。

## 引理（$(5a)$ 的压缩形式）

设 $W=0$，即 $H_A=HZ'$（由 $AN=NZ'$ 实现）。令 $K_0=\ker[C;CA]$，$N$ 为 $K_0$ 的同构，$H=LN$。
则

$$(5a)\iff HZ'(\ker H)=0.$$

**证明.** $(5a)$ 等价于 $\ker[L;CA;C]\subseteq\ker(LA)$。取 $v=Nw$（$w\in\mathbb C^k$），则
$Lv=0\iff Hw=0$，且 $LAv=LANw=H_Aw=HZ'w$。故需且只需对一切 $w\in\ker H$ 有 $HZ'w=0$。$\square$

> 关键点：$H_A=HZ'$ **不**自动给出 $(5a)$；598 第 19 行的"自动成立"把 $H w=0$ 误当成 $H Z'w=0$。

## 三处反例

### 598 乘积门

门上 $z=r_1r_2$，$H=\begin{bmatrix}r_1&z&0\\1&r_2&0\\0&0&0\end{bmatrix}$，$\ker H=\operatorname{span}\{(-r_2,1,0)\}$，
$Z'=\operatorname{diag}(0,1,0)$。于是 $Z'(-r_2,1,0)=(0,1,0)$，而

$$H(0,1,0)=(z,r_2,0)=r_2\,(r_1,1,0)\ne0\quad(r_2\ne0).$$

故 $(5a)$ 在门侧失败（只有 $r_2=0$ 的退化切片例外）。

### 601 线性门

门侧 $r_1=0$：$H=\operatorname{diag}(1,0,0)$，$\ker H=\operatorname{span}\{e_2,e_3\}$，$Z'=J$（$Je_2=e_1$）。
$HJe_2=He_1=e_1\ne0$，故 $(5a)$ 失败。

### 613 不可约门

门上 $\ker H=\operatorname{span}\{(-r_2,1,0)\}$，$Z'=C$（三阶循环）。取 $Cw=(0,-r_2,1)$，
$HCw=(-r_2z,-r_2^2,1)\ne0$，故 $(5a)$ 失败。

## 实例检查（初步验证，非证明）

脚本 [verify_5a_right_pencil.py](../verify_5a_right_pencil.py) 在显式 q1 数据上算两个秩：

```
598 gate point (2,3,6): rank[LA;L;CA;C]=4, rank[L;CA;C]=3, (5a)=FAIL
601 gate side r1=0:     rank[LA;L;CA;C]=4, rank[L;CA;C]=3, (5a)=FAIL
613 gate point (2,3,6): rank[LA;L;CA;C]=5, rank[L;CA;C]=4, (5a)=FAIL
```

等级：**[已证-纸面]**（引理本身）+ **[初步验证]**（三例；脚本仅作检查，不作可靠依据；未 Lean）。

## 推论

1. 598/601/613 的"可行 $\iff$ 门"**只对 $(5b)$ 成立**；门侧 q1 不可行，故不是合法的 q1 门。
2. 602 的混合电路建立在 598/601 上，**同样失效**；599 的块对角合取对失效门无意义。
3. 628 把 598/601/613 归为"自由可满足型"是**误诊**：它们不是"可满足但无用"，而是"门侧根本不可行"。
   正确的分类应加上第四类：**$(5a)$ 不成立（无效门）**。
4. 目前**有效**的乘法门只剩数据分离型（520/528/530，$q=r_0$，没有自由行 $R$），因此不能编码输入变量。

> **范围说明（2026-11-29）**：本文只否定这三个**特定门 witness** 的 $(5a)$，即"该 witness 不可行、故 gate 的 iff 失败"；
> 它**不**证明同一数据下不存在其他可行的 $R$。后者正是 628/821 的"可靠性"问题，需单独处理。

## 为什么之前没发现

- 598/601/613 的验证表只列了 $(5b)$ 的秩（$\lambda$ 处），没有算 $\operatorname{rank}[LA;L;CA;C]$；
- $(5a)$ 被一句"$H_A=HZ'$ ⇒ 自动"带过；
- Lean 只核验了 $2\times2$ 行列式（`det2_P`），没核验 $(5a)$。

## 待办

- 用 Lean 或独立精确脚本复核本文件的三处失败；
- 若要救右铅笔：需 $H_A\ne HZ'$（即 $W\ne0$）或增加自由行使 $(5a)$ 成立——这是**新构造**，不是修补现有门；
- 更新 819 的 sound 清单与两个 STATUS 的相关行。

## 相关文件

- [598](../../../q1_false/feasibility_geometry/attempts/598_right_pencil_product_gate.md)、
  [601](../../../q1_false/feasibility_geometry/attempts/601_linear_gate_exists.md)、
  [602](602_mixed_conjunction_circuits.md)、[613](613_irreducible_gate.md)；
- [819](819_diagnosis_and_next.md)（复盘；其 sound 清单需按本文更正）；
- 证书：[verify_5a_right_pencil.py](../verify_5a_right_pencil.py)。
