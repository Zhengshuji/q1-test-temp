import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
### 对账实验：$p=1$ 时 $q=2$ 可行有多常见？

脚本 `tools/verification/stage2_q2_prevalence.py`。**只给充分见证**：对小整数实例枚举
$R\in\{-1,0,1\}^3$，用 `consistency_checks.check_candidate` 精确判定 $(5a)\wedge(5b)$；
找到一个见证即**证明**该实例 $q_{\min}\le2$。找不到**不**作否定结论（候选集太小）。

**数据**：$n=3$、$p=1$、$q=2$；$C=e_1^{\mathsf T}$；$A$ 的第一行固定为 $e_2^{\mathsf T}$（故 $\operatorname{rank}[C;CA]=2$、
$\dim K=1$），其余 6 个位置枚举 $\{-1,0,1\}$；$L_0\in\{e_1,e_2,e_3\}$。共 **2187** 个实例。

**结果**：**972/2187 = 44%** 的实例存在 $q=2$ 的可行见证。

**解读**
* 全部实例都是 $\dim K=1$。此时 $\omega=\operatorname{rank}(\mathcal L|_K)\in\{0,1\}$；
  $\omega=1$ 时非不变条件只是**一个标量条件**（$\det[w,\Phi_K(w)]\ne0$，$W_K$ 一维），
  在 $(5a)$ 的解集上通常是开稠密集 ⟹ 与"$q_{\min}\le2$ 常见"一致 ✓；
* 其余 56% **未定**：可能是 $(5a)$ 不可满足、可能是秩约定排除、也可能只是我的候选集
  $\{-1,0,1\}^3$ 太小（**不能**据此说它们 $q_{\min}>2$）；
* 因此本实验**支持**猜测（"秩条件是主障碍、非不变是开条件"），但**不是**证明。

**下一步（把 56% 定性）**：对每个实例符号求解 $(5a)$ 的解集，再判定其上非不变条件是否开稠密——
这需要一个"$\exists R$ 使线性条件 + 开条件同时成立"的精确判定器（正是 Stage 1 要写的东西）。
'''
if '对账实验：$p=1$ 时 $q=2$ 可行有多常见' not in s:
    k = s.find('## 专家第七轮的**结构性推论**')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已加对账实验')
