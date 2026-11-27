import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## **重要的降级**：该实例的 $\omega=2$ 层全坏，但**实例本身可行**（经 $\omega=1$）

上节证明了该实例的秩-2 可容许层整族全坏。**但这不推出实例不可行**——$\omega=1$ 层可行：

**构造（$\omega=1$）**：取 $B_1$ 的行都是 $\alpha_j(0,0,1)$、$B_2$ 的行都是 $\beta_j(0,0,1)$。则
* $\operatorname{rank}H=1$（$H$ 的行全在 $\mathrm{span}\{(0,0,1)\}$ 上）✓
* $(5a)$：$H_A$ 的行也在同一 span 内 ⟹ $\operatorname{row}H_A\subseteq\operatorname{row}H$ ✓
* 可达性：$B_1Z_1=0$、$B_2Z_2=0$（因 $Z_1,Z_2$ 的第三行都是 0）✓ ⟹ 由 Prop 2 存在 $R$
* 谱条件（$\omega=1$ 判据）：$\operatorname{rank}[H\ H_A]=2$ ⟺ 存在 $j$ 使 $\beta_j\ne0$ ✓

⟹ **$\omega=1$ 可行** ⟹ 该实例在 $q=3$ **可行**；同理 $q=2$ 时 $m=1$、$B_1$ 只有 1 行，构造同样成立 ⟹ **$q=2$ 也可行**。
而 $q=1$：$m=0$、$H=E$ 秩 1 $=\min(q,k)$ ⟹ 方阵 ⟹ 不可行；$\omega=0$：$E\ne0$ ⟹ 空。
$$\boxed{\text{该实例 }q_{\min}=2}$$

### 结论（必须记下的教训）

$$\boxed{\text{"某层可容许但全坏"}\ \textbf{不}推出"实例不可行"——可行性可由更低层提供}}$$

故"坏的可容许分量"**不是**硬度的充分条件，硬度需要**更强的组合**：
$$\text{所有层}\ \omega=0,1,\dots,\min(q,k)\ \text{都不可行（空或全坏）}$$
而这正是 $q_{\min}$ 的定义所要求的。**这是对本轮"首个坏分量例子"意义的重要降级**——
它仍是"可容许层非空但全坏"的严格例子（数学上真实），但**不能**作为硬度靶子。

**下一步的真正目标**：找一个实例，使**全部** $\omega$ 层都不可行（$q_{\min}>q$ 对某个 $q$）。
'''
if '**重要的降级**：该实例的' not in s:
    k = s.find('## 命题：上述实例的秩-2 可容许层**整个都是坏的**')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录重要降级')
