import io
p = 'STATUS.md'
s = io.open(p, encoding='utf-8').read()
HEAD = r'''# 项目现状（一页纸）

> # §0 一页纸现状（2026-11-08 收尾）
>
> ## 主线问题
> **$q1$**：给定 $(A,C,L_0)$，求最小 $q$ 使存在 $R$（$\mathcal L=[L_0;R]$，$q$ 行）满足 $(5a),(5b)$；问其判定复杂度是否 NP-hard。
> 三种表述已分清（`docs/00 §0.1.2`）：$\mathrm{DEC}(q)$ / $\mathrm{OPT}$（算 $q_{\min}$）/ $\mathrm{FIND}$（输出 $R$）；
> $\mathrm{FIND}\ge\mathrm{OPT}\equiv\mathrm{DEC}$（**逐项扫描**，不用二分——单调性未证）；$\mathrm{FIND}$ 多"输出域与位长"负担。
>
> ## 本轮（第三段）新增并已证的结果
>
> | # | 结果 | 位置 |
> |---|---|---|
> | 1 | **定理 A（逐分量二分）**：每不可约分量要么全坏、要么可行点 Zariski 开稠密；由闭性定理 + 不可约性 | `proof/B.24` 定理 A |
> | 2 | **$k=\omega$ 定理**：可行 $\iff$ 非空 + $\mathbb C(V)$ 上 generic gcd 为常数 ⟹ $\mathrm{DEC}\in\mathbf P$ | `proof/B.24` |
> | 3 | **块判据**：坏 $\iff\exists y\in\ker B$ 使 $Ay\parallel y$（$Z=\binom{A}{B}$ 分块）| `proof/B.24` |
> | 4 | **推论**：$q=\omega$ 不可行（新证明）· $q\ge2\omega$ 且 $\ker B=0$ ⟹ 可行 · $\omega=1$ 一致性 | `proof/B.24` |
> | 5 | **$q=\omega+1$ 显式判据**：坏 $\iff$ 特征线 $\subseteq\ker B$；$\omega=2,q=3$ 时好 $\iff\det[w,Aw]\ne0$ | `proof/B.24` |
> | 6 | **$q_{\min}=+\infty$ 实例**（$n=4$，不可见特征向量障碍）| `proof/B.24`（专家完整证明）|
> | 7 | **Grassmann 非空判据**实现（纯 Fraction，无 CAS）| `tools/verification/grassmann_*.py` |
> | 8 | 单位缩放论证（整族全坏）| `proof/B.24` |
>
> ## 已判定容易 / 已解决的区域
> * 固定 $R$：一元 gcd；
> * $\omega=0$：平凡；
> * $\omega=1$：$(5b)\iff\operatorname{rank}[H\ H_A]=2$（专家定理）；
> * **$k=\omega$：完全解决（定理 + 多项式算法）**；
> * $q=\omega$：不可行（专家定理 + 块判据新证明）。
>
> ## 仍开放
> * $k>\omega$ 的一般判定（$q=\omega+1$ 的判据已证，但"可达对能否满足 $\det[w,Aw]\ne0$"未决）；
> * 可容许轨迹的**不可约分量描述**（这是定理 A 落实为算法的唯一缺口）；
> * $q1$ 的最终结论：**未定**（无硬度归约、无完全算法）。
>
> ## 纪律账（本会话）
> * **10 次自我更正**全部留档（含 2 次"横向/纵向秩混淆"、1 次"跨空间谱直觉"、3 次"薄集采样"）；
> * 采样只证存在、不证不存在；目标层常用"构造"或 Grassmann 侧求解；
> * 四道门全绿；Lean 293 声明 / 97 文件 / 216 条目。
>
> ## 下一步（按专家优先级）
> 1. 修 $q=\omega+1$ 的探针（**按构造**压秩到 2，不采样）；
> 2. 描述可容许轨迹的不可约分量（$k>\omega$）；
> 3. 只有在找到"同一分量既好又坏"的反例后，才考虑硬度归约。
>
> ---
>
> ## 历史段落（保留）
>
'''
if '§0 一页纸现状（2026-11-08 收尾）' not in s:
    s = s.replace('# 项目现状（一页纸）\n', HEAD, 1)
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('STATUS.md 已合并收尾')
