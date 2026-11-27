import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 专家优先级 3 的试探：$k>\omega$ 的"同一 $S$ 上好坏并存"——**本轮未找到**（附结构性原因）

### 尝试

实例：$n=5$、$p=1$、$q=3$、$r=1$ ⟹ $k=3$、$\omega=2$、$m=2$；取 $\dim\ker T=d=1$（最简）：
$C=e_1^{\mathsf T}$、$A$ 第一行 $e_5^{\mathsf T}$、列 $2,3,4=e_3,e_5,e_1$ ⟹ $K=\langle e_2,e_3,e_4\rangle$、$\ker T=\{(-e_3,e_2)\}$，
$Z_1=(0,-1,0)$、$Z_2=(1,0,0)$（K-坐标）；$L_0=e_4^{\mathsf T}$ ⟹ $E=(0,0,1)$、$F_0=0$。

* 搜索脚本 `tools/verification/same_S_good_and_bad.py` 的 $S$ 参数化写错（候选 0 个）——**未修**；
* 手算两条路径（$S=\mathrm{span}\{e_1,e_3\}$，$x_1=e_1$，$y_1=t\,e_3$，第二行取 $0$ 或 $e_3$）**均为坏**。

### 结构性原因（可写下来）

当 $E\subseteq S$ 且取 $x_1$ 与 $E$ 在列指标上"错开"时（$E=e_3$ 而 $x_1=e_1$），$\{E,x_1\}$ 这两行给出的子式是
$$\lambda\cdot\text{(线性)}|_{\text{列 }(1,3)}=-\lambda^2 ,$$
它**恒含根 $\lambda=0$** ⟹ 该 $S$ 上的**每个**兼容对都是坏的，与 $y$ 的选取无关。这与 $d=1$ 的刚性一致：
$\mathcal C_S$ 中 $y$ 的自由度只有 $\ker(y\mapsto yZ_2)\cap S$ 的 1 维，不足以改变 gcd 的根。

### 结论（诚实）

* **本轮没有找到**专家 §9 优先级 3 要求的"同一 $S$ 上好坏并存"的例子；
* 已定位两个待修点：① $S$ 的参数化（用图卡 $\begin{bmatrix}I_2&T\end{bmatrix}$ 或余向量统一处理）；
  ② 需要 $d\ge2$ 或更大的 $m$ 才有足够自由度；
* 这**不**否定专家的判断（$\mathcal C_S$ 确实可含多解），只是本轮未能展示；
  故本项标为**未完成**，不算证据。
'''
if '专家优先级 3 的试探' not in s:
    k = s.find('## 定理（$k=\\omega$ 的仿射族）')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录优先级 3 的未完成试探')
