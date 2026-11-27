import io, os, shutil
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 专家第二十一轮（47 号答复）：**撤回 $q_{\min}=2$**、$n=4$ 例强化为**全阶不可行**、策略调整

### 1. **撤回**（我的第 8 次自我更正，且是最严重的一类）

上一段我写"该实例 $\omega=1$ 可行 ⟹ $q_{\min}=2$"——**错**，专家否决，两条错误：

* **错误 A（用错了秩条件）**：我把 $\operatorname{rank}[H\ H_A]$（**横向拼接**，$\omega=1$ 的谱判据）与
  $\operatorname{rank}\binom{H}{H_A}$（**纵向堆叠**，$(5a)$ 的可容许条件）混为一谈。这正是 §7.2 记了四次的同一类错。
* **错误 B（构造违反 $(5a)$）**：我取的 $B_1$ 行在 $\mathrm{span}\{(0,0,1)\}$ 内，
  于是 $\operatorname{row}H=\mathrm{span}\{(0,1,0),(0,0,1)\}$，而其顶部固定行 $F_0=(1,0,0)\notin\operatorname{row}H$ ⟹ $(5a)$ 失败。
* **独立的否证**：$(N1)$ 直接给出 $\dim(E+F_0)=2>1=\omega$ ⟹ **$\omega=1$ 层是空的**（Grassmann 判据的推论）。

**正确结论**：该 $n=5$ 实例在 $q=2$ 与 $q=3$ 都不可行（$\omega=0,1$ 空、$\omega=2=q$ 方阵、$\omega=2$ 于 $q=3$ 整层全坏）
⟹ $q_{\min}\ge4$；"坏层 ⟹ 实例不可行"这条**降级本身被撤销**（该实例确实不可行）。

### 2. $n=4$ 例强化：**全阶不可行**（专家给完整证明）

$A$ 作用：$Ae_1=0$、$Ae_2=e_3$、$Ae_3=e_2$、$Ae_4=e_1$。故 $v_\pm=e_2\pm e_3$ 是特征向量（特征值 $\pm1$），且
$$Cv_\pm=0,\qquad CA\,v_\pm=0\quad(\text{因 }CA=e_4^{\mathsf T}).$$
**一般障碍**：若 $Av=\lambda v$ 且 $Cv=CAv=0$，则对**任何** $\mathcal L$：
$$\begin{bmatrix}\lambda\mathcal L-\mathcal LA\\CA\\C\end{bmatrix}v=0 .$$
$q=4=n$ 时 $\mathcal L$ 可逆，故 $\operatorname{rank}\begin{bmatrix}\mathcal L\\CA\\C\end{bmatrix}=4$，而左边 $\le3$ ⟹ **$(5b)$ 在 $\lambda=\pm1$ 失败**。
加上已证的 $q\le3$ ⟹
$$\boxed{q_{\min}=+\infty\quad(\text{该实例无任何可行阶})}$$

**推广（专家给的障碍）**：$A$ 有特征向量 $v$ 使 $Cv=CAv=0$ ⟹ 在 $\mathcal L$ **可逆**时 $(5b)$ 必失败。
（$\mathcal L$ 非方阵时结论更微妙：$(5b)$ 右侧秩也会亏。）

### 3. 关键否证：我提的"空或刚性全坏"模式**不是定理**

专家：对固定 $S$，兼容行对的集合是
$$\mathcal C_S=\{(x,y)\in S\times S:\ xZ_1+yZ_2=0\},$$
它**允许多个 $y$ 对应同一 $x$**，也允许多种选行方式。故 $H_A$ **不被** $H$ 唯一决定，
$P(\lambda)=\lambda H-H_A$ 在同一纤维内可变。**恒等式 $H_A\equiv-HZ$ 是例子的特殊性，不是 Grassmann 判据的推论。**

### 4. 策略调整（专家 §8–§12）：从"继续收窄"改为"三项工作流 + 五阶段"

**三条工作流**
* **A 逐分量定理**：设 $X$ 是固定秩 $\omega$、$(5a)$ 可容许参数簇的一个不可约分量，则
  **要么 $X$ 全坏，要么好点在 $X$ 中 Zariski 开稠密**；$\mathbb C(X)$ 上 generic gcd 给出精确判据。（闭性论证支持）
* **B 定案 $k=\omega$**：此时 $\ker H=0$，$(5a)$ 在受限映射层面自动成立，参数族**仿射**，
  生成性定理适用 ⟹
  $$\boxed{\text{秩满的仿射族存在好设计}\iff\text{generic 铅笔是好的}}$$
  这是通向"paper-ready 定理"的最佳候选。
* **C 把 $k>\omega$ 当真正困难区**：先做 **$k-\omega=1$** 与 **固定 $k-\omega$**；
  理由：$\dim\operatorname{Gr}(\omega,k)=d\omega$ 随 $k$ **线性**增长。

**优先级（专家明确）**：① 修正当前例子 ② **证 $k=\omega$ 的仿射族定理** ③ 在 $k>\omega$ 造"**同一 $S$ 上既有好点又有坏点**"的例子
④ $k-\omega=1$ ⑤ **之后**才决定是否做硬度归约。**明确不要**在下一轮去做"刚性恒等式模式"的一般证明。

**"什么算确定结果"（专家 §10）**：定理 A（Grassmann 精确刻画）· B（逐分量谱二分）· C（仿射族可解性）·
D（低维完全分类，如 $q=3,\omega=2,k\le3$ 或 $k-\omega=1$）。

**专家最强建议（§12）**：下一个可交付 = **$k=\omega$ 的严格、可发表定理** + **两个例子的完整精确审计**。

### 5. 对 DEC/OPT/FIND 的一处修正（专家 §1/§11）

**不要**断言"二分等价"——**可行性对 $q$ 的单调性未证**。改为：DP 逐项扫描 $\le n-r+1$ 个 $q$（仍是多项式多个），
故 $\mathrm{OPT}\equiv\mathrm{DEC}$ 依然成立；另需**声明输出域**并**允许 $q_{\min}=+\infty$**。（`docs/00 §0.1.2` 已改）
'''
if '专家第二十一轮（47 号答复）' not in s:
    k = s.find('## 全层不可行实例（第一个**可证下界**）')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录第二十一轮')

src = 'workspace/for_expert/47_formulations_and_plan - answer.md'
dst = 'workspace/for_expert/archive/47_formulations_and_plan-answer.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('47 号答复已归档')
