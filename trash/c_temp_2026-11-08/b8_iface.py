import io
p = 'proof/B.8/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 第三接口（专家第五轮 Q3）：$\Delta_h$ 作为**精确**判据 + Bézout 证书

专家在 30 号答复 §3 指出：比入射维数（B.13c，只充分）与秩屏障（F.1，只必要）更合适的第三接口，
是**有限初等因子 / 行列式因子**，因为它是**精确**判据。

### (i) 精确判据（本卷宗已证）

对观测器铅笔 $Q_{\mathcal L}(\lambda)$，设法秩为 $h$、$\Delta_h$ 为其全部 $h\times h$ 极大子式的 gcd。则
$$\boxed{(5b)\iff\Delta_h(\lambda)\in\mathbb C^\times}$$
（B.8 取 $F=\mathbb C$；$h$ 为法秩）。**注意**：这里不需要 $\mathcal B=\varnothing$ 之类的额外假设——
这正是它强于 B.13c 的地方；但它也**不给**几何解释，只给代数判据。

### (ii) 与 $d_{\rm fin}$ 的关系（**待钉死**）

专家 §3.1 写 $(5b)\iff d_{\rm fin}=0$（式 (6)）。这条依赖 Kronecker 记账恒等式的**精确形式**；
本项目的 B.8b 曾更正为 $h=\sum_j\varepsilon_j+d_{\rm fin}+d_\infty$（含 $d_\infty$，反例 $[\lambda\ 1]$），
而 B.6 又给出 $d_\infty=h-\operatorname{rank}\mathcal L$ 与"右指标全零"。
**这三条放在一起的自洽性尚未在我们自己的记号下核过**，故本轮只采用 (i) 的 $\Delta_h$ 形式，
$d_{\rm fin}$ 形式标为**待核**（下一步：用 `tools/verification/poly_smith.py` 在随机可容许实例上同时算
$\Delta_h$ 的次数与 Smith 不变因子的次数，核对恒等式）。

### (iii) Bézout 证书（专家 §3.5，等价于 (i) 但更适合做 $\exists\mathbb R$ 编码）

设极大子式为 $p_1(\lambda;R),\dots,p_N(\lambda;R)$。则
$$\Delta_h\ \text{是常数}\iff\exists u_1,\dots,u_N\in\mathbb C[\lambda]:\ \sum_{i=1}^N u_i(\lambda)\,p_i(\lambda;R)=1,$$
且当 $\deg p_i\le D$ 时 $u_i$ 的次数可**多项式界定**（逐个做两两 Bézout）。
这把谱条件变成**有限组系数方程**，比"逐图卡的秩检验"更适合整体编码。

### (iv) 三个接口的分工（专家 §3.5 的建议，本项目采纳）

| 接口 | 性质 | 用途 |
|---|---|---|
| F.1 秩屏障 | **必要** | 廉价淘汰整层（$\rho>\min_\lambda r(\lambda)$）|
| B.13c 覆盖判据 | **充分**（需 $\mathcal B=\varnothing$）| 几何式的"整族不可行" |
| **$\Delta_h$ / Bézout** | **精确** | 固定候选可判；参数化后即 AVOID 的精确表述 |
'''
if '第三接口（专家第五轮 Q3）' not in s:
    s = s.rstrip('\n') + '\n\n' + SEC
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.8 已加第三接口一节')
