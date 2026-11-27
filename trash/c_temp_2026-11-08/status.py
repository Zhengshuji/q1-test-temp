import io
p = 'STATUS.md'
s = io.open(p, encoding='utf-8').read()
BLOCK = r'''# 项目现状（一页纸）

> ## $q1$ 攻坚现状（2026-11-07，二十轮专家往返）
>
> **一句话**：$q1$ 已被**精确表述**为一个标准的复杂度问题，且**战场缩到一格**：
> $$\boxed{\omega\ge2\ \text{且}\ k=\dim\ker[C;CA]>\omega}$$
> 除此以外（固定 $R$、$\omega\le1$、$k=\omega$ 的仿射族）都已判定为**容易**。
>
> ### 已固化并经专家核验的结构（8 项）
> 1. **降阶判据**：$(5b)\iff\gcd\{\omega\text{ 阶子式 of }\lambda H-H_A\}\in\mathbb C^\times$；
> 2. **闭性定理**：坏集在可容许轨迹内是 Zariski 闭 ⟹ 每不可约分量"全坏或可行开稠密"；
> 3. **Bézout 系统**（$2\omega$ 条方程，秩分层刻画）；
> 4. **降阶 Bézout 定理**（$N=\binom{q}{\omega}$，$\deg_R\le2\omega^2$）；
> 5. **含固定行的精确像**：$\operatorname{im}\Theta=\{(B_1,B_2):\ker T\subseteq\ker B\}$，
>    $T(v,w)=v+Aw$，$\ker T\cong K\cap A^{-1}K$；满射 $\iff\ker(A|_K)=0\wedge K\cap AK=0$；
> 6. **DEC $\iff$ 秩分层目标 RAZE**（含 $\omega=0$）；
> 7. **左逆证书** $XP=I_\omega$（$\deg X\le2\omega-2$）与**广义逆证书** $PYP=P$（图卡-free）；
> 8. **中心定理**：实 $R$ 存在 $\iff$ (A)+(B') 有实解（多项规模、次数 $\le2$、纯实系数）。
>
> ### 已判定为**容易**的区域
> * 固定 $R$：一元 gcd；
> * $\omega=0$：平凡可行；
> * $\omega=1$：$(5b)\iff\operatorname{rank}[H\ H_A]=2$（专家定理，**秩判定**）；
> * $k=\omega$ 的仿射族：生成性定理给有限精确计算（专家"倾向可解"）。
>
> ### 实验账（`tools/verification/`）
> * ✅ $k=2,\omega=1$：坏的可容许分量**确实存在**（12 全坏 / 2 全好 / 2 混合）；
> * ✅ $k=3,\omega=2$ 自由区：**存在可行点**（125 好 / 75 坏，坏集为真闭子集 ⟹ 印证闭性定理）；
> * ⬜ 约束区：6 次尝试未完成（采样打不中 / 区域不对 / **$L_0$ 使层为空** / sympy 崩溃 ×2）。
>
> ### 三条已固化的实验教训
> 1. **薄集不采样**（余维 $\ge1$ 的层随机命不中；只能构造或精确枚举）；
> 2. **区域要对**：自由区需 $n-p\ge2k$；
> 3. **顶部块要相容**（否则该 $\omega$ 层为空）。
>
> ### 二十轮的账
> * 经专家核验**通过**的结构结果 **8 项**；
> * **撤回/更正 6 次**（$\omega=\min(q,k)$ 推广、Bézout 方程数、极大子式刻画、RP 论证、
>   固定行判据、仿射子空间族），全部留档；
> * Lean：**293 声明 / 97 文件 / 216 条目 / 0 问题**；四道门全绿；
> * **$q1$ 本身仍未决**：硬度归约未成、算法未成。
>
> ### 下一步（专家五阶段计划的落点）
> 1. 修好实验脚本（**彻底去 sympy**：gcd 用自写 Euclid 或 `poly_smith`/`spectral_gcd`）；
> 2. 跑完约束区（$L_0=e_4^{\mathsf T}$，按 Prop 2 参数化，按构造保 $\operatorname{rank}H=\omega$）；
> 3. 逐分量算 $\Delta_i$（专家清单第 2 项）；
> 4. 视结果决定：硬度归约（若出现坏分量）或算法（若全 generically good）。

'''
if '攻坚现状（2026-11-07，二十轮专家往返）' not in s:
    s = BLOCK + s.split('# 项目现状（一页纸）', 1)[1].lstrip('\n')
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('STATUS.md 已更新')
