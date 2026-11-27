import io
p = 'STATUS.md'
s = io.open(p, encoding='utf-8').read()
ADD = r'''# 项目现状（一页纸）

> ## 2026-11-07 第三段：Grassmann 判据落地 + 一次重要降级
>
> ### 新工具（专家第二十轮定理，已实现）
> **Grassmann 非空判据**：$\exists R$ 在秩 $\omega$ 上可容许 $\iff\exists S\in\operatorname{Gr}(\omega,k)$ 使
> $$E+F_0\subseteq S,\quad E+X_S=S,\quad \omega-\dim E\le m$$
> （$E=\operatorname{row}(L_0N_K)$、$F_0=\operatorname{row}(L_0AN_K)$、$X_S=\{x\in S:\exists y\in S,\ xZ_1+yZ_2=0\}$）。
> 两条廉价必要条件 $(N1)\ \dim(E+F_0)\le\omega$、$(N2)\ \omega-\dim E\le m$。
> **已实现**（纯 Fraction、无 CAS）：`tools/verification/grassmann_criterion_l0e4.py`、`grassmann_recover_and_test.py`。
>
> ### 具体结果（$n=5,p=1,q=3,r=1$、$L_0=e_4^{\mathsf T}$）
> * Grassmann 判据：秩-2 层**非空**，但只对应 $\mathbb P^1$ 中 **2 个** $S$（$\sigma=(1,\pm1,0)$）；
> * 由这两个 $S$ **回代出精确 $R$ 成功**（修了三处约定 bug：$N_K$ 的列才是基、$H_A$ 的顶零行、子式须遍历全部列对）；
> * 谱判定：两个 $S$ 都**坏**；**单位缩放论证**（$R(t)=tR(1)$，$t$ 在函数域中是单位）证明**整族全坏**。
>
> ### **重要降级**（第 7 次自我更正）
> $$\boxed{\text{"某层可容许但全坏"}\ \textbf{不}\text{推出"实例不可行"——可行性可由更低层提供}}$$
> 该实例 $\omega=2$ 全坏，但 $\omega=1$ **可行**（构造：$B$ 的行都在 $\operatorname{span}\{(0,0,1)\}$ 上）⟹ **实例 $q_{\min}=2$**。
> 故"坏的可容许分量"**不是**硬度靶子；硬度需要**所有层**都不可行。
>
> ### 本段的教训补充（并入实验纪律）
> 4. **"薄集不采样"的延伸**：目标层即使非空，也可能只对应 Grassmann 侧**离散有限个点** ⟹ 必须先在 Grassmann 侧求解；
> 5. **约定三连**：$B$/$Z$/$N_K$ 都涉及"行/列 + K-坐标 vs 环境坐标"，历史上已多次出错（本次又三处）——解系统前逐项 assert 形状。

'''
if '第三段：Grassmann 判据落地' not in s:
    s = s.replace('# 项目现状（一页纸）\n', ADD, 1)
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('STATUS.md 已更新（第三段）')
