import io, os, shutil
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 专家第二十轮：**Grassmann 非空判据**（定理）+ 实验裁决 + 下一步

### 1. 新定理（专家给，本轮最重要的结果）

记 $E:=\operatorname{row}(L_0N_K)$（顶部块的**行空间**）、$F_0:=\operatorname{row}(L_0AN_K)$、
$Z=\begin{bmatrix}Z_1\\Z_2\end{bmatrix}$ 为 $\ker T$ 的基、$m=q-r$，并对 $S\in\operatorname{Gr}(\omega,k)$ 定义
$$X_S:=\{x\in S:\ \exists y\in S,\ xZ_1+yZ_2=0\}.$$
**定理（秩 $\omega$ 可容许性的 Grassmann 判据）**
$$\boxed{\exists R:\ \operatorname{rank}H(R)=\omega\ \wedge\ \operatorname{rank}\begin{bmatrix}H\\H_A\end{bmatrix}=\omega
\iff\exists S\in\operatorname{Gr}(\omega,k):\ \ E+F_0\subseteq S,\quad E+X_S=S,\quad \omega-\dim E\le m.}$$
*必要性*：取 $S=\operatorname{row}H(R)$；顶部块给出 $E,F_0\subseteq S$；底块每行 $x_i\in X_S$ 且 $S=E+\mathrm{span}\{x_i\}$；
加 $m$ 行最多升 $m$ 维 ⟹ $\omega-\dim E\le m$。
*充分性*：取 $d=\omega-\dim E$ 个 $x_i\in X_S$ 张成 $S/E$，配对应 $y_i$，补零到 $m$ 行；由可达对刻画（Prop 2）得 $R$ ✓

**两条廉价必要条件**：
$$(N1)\ \dim(E+F_0)\le\omega,\qquad (N2)\ \omega-\dim E\le m.$$
**这正是 $L_0=e_2^{\mathsf T}$ 层为空的解释**：$E=\mathrm{row}(1,0,0)$、$F_0=\mathrm{row}(0,1,0)$ ⟹ $\dim(E+F_0)=2>1=\omega$ ⟹ 空 ✓

### 2. 实验裁决（专家 §2）

* **实验 1 的 12 个"全坏"实例**：只能记作"**在枚举网格上未找到好点**"，**不能**记作"可容许轨迹全坏"，
  更不能断言**坏分量存在**（网格不是 Zariski 稠密）；混合实例只证"坏集非空且真"；
* 要证坏分量须逐分量：① 精确不可约分解 ② 函数域上算 generic gcd ③ 或用 $(A,C,L_0)$ 的结构恒等式（实验 5 就是第三种）；
* **实验 4**：有效**单侧**存在性证据；但谱检验应给**精确 Bézout 证书** $\sum_I u_Im_I=1$，不要浮点求根；
* **结构澄清**：$K\cap AK=0$ **不够**，须 $\ker(A|_K)=0$ **且** $K\cap AK=0$（即 $K\cap A^{-1}K=0$）。
  实验 4 的构造满足（$Ae_7=e_4,e_8=e_5,e_9=e_6$ 在 $K$ 上单射 ✓）。

### 3. 下一步（专家 §6–7）：先实现 Grassmann 判据，再做定向实验，最后逐分量

**理由**：逐分量需要可用的不可约分解；而目前连 $L_0=e_4^{\mathsf T}$ 那一个实例的**非空性**都还没可靠建立。
正确顺序：**判空 → 精确取点 → 定分量 → 算 generic gcd**。

**$L_0=e_4^{\mathsf T}$ 的具体方案**（$k=3,\omega=2$ ⟹ $\operatorname{Gr}(2,3)$ 只有 2 维）：
用**余向量**参数化 $S=\ker\sigma$（$[\sigma]\in\mathbb P^2$）；$E+F_0\subseteq S$ 变成 $\sigma$ 的线性方程；
再对每个候选 $S$ 算 $X_S$ 并测 $E+X_S=S$。三种结果：
① 无 $S$ ⟹ 层空（结构性结论）② 有 $S$ 但脚本取不到 $R$ ⟹ 数学非空、纯计算问题 ③ 取到 $R$ ⟹ 算该分量的 generic gcd。
'''
if '专家第二十轮：**Grassmann 非空判据**' not in s:
    k = s.find('## 实验 C（约束区域，$L_0=e_4$ 版）')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录 Grassmann 判据与实验裁决')

src = 'workspace/for_expert/46_experiments_review - answer.md'
dst = 'workspace/for_expert/archive/46_experiments_review-answer.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('46 号答复已归档')
