import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 命题（块判据）：坏 $\iff$ $\exists y\in\ker B$ 使 $Ay\parallel y$ —— 并由此重得 $q=\omega$ 的不可行性

**设定**：在秩 $\omega$ 层上 $(5a)$ 成立，故 $\exists Z$（定义在 $W:=\operatorname{im}H$ 上，$\dim W=\omega$）使 $H_A=ZH$（L7）。
取补空间 $W'$（$\dim q-\omega$），把 $Z$ 写成块形式
$$Z=\binom{A}{B},\qquad A\in\mathbb C^{\omega\times\omega},\quad B\in\mathbb C^{(q-\omega)\times\omega},$$
即 $Z|_W$ 的 $W$-分量是 $A$、$W'$-分量是 $B$。

**命题**：$P(\lambda)=(\lambda I-Z)H$ 在某个有限 $\lambda$ 处秩降 $\iff$
$$\exists\,0\ne y\in\ker B\ \text{使}\ Ay\in\operatorname{span}\{y\}.$$

**证明**：秩降 $\iff\exists 0\ne y\in W$，$\lambda$：$Zy=\lambda y$。按块分解，$Zy=\lambda y$ 等价于
$Ay=\lambda y$（$W$-分量）与 $By=0$（$W'$-分量）同时成立。而 $Ay=\lambda y$ 即 $Ay\in\operatorname{span}\{y\}$ ✓ $\square$

**推论 1（$q=\omega$ 的不可行性——专家定理的新证明）**：$q=\omega$ ⟹ $W'=0$ ⟹ $B=0$ ⟹ $\ker B=W$，
故坏 $\iff$ $A$ 有特征向量。$A$ 是 $\omega\times\omega$ 复矩阵且 $\omega\ge1$ ⟹ 有特征值 ⟹ 坏 ✓
$$\boxed{q=\omega\ \Longrightarrow\ \text{处处坏}\ \Longrightarrow\ \text{不可行}}$$

**推论 2（充分条件：$q\ge2\omega$ 时可"逃出"谱条件）**：
$$\ker B=0\ \Longrightarrow\ \text{坏不可能}\ \Longrightarrow\ \text{好}$$
而 $\ker B=0$ 要求 $q-\omega\ge\omega$，即 $q\ge2\omega$。故
$$\boxed{q\ge2\omega\ \text{且存在可达对使}\ \ker B=0\ \Longrightarrow\ \text{该层可行}}$$
**这不是自动的**：$\ker B=0$ 是 $R$ 的一个**开条件**，需与可容许性兼容（正是 $k>\omega$ 的困难所在）。

**推论 3（$\omega=1$ 的一致性）**：$\omega=1$ 时 $A=(a)$ 标量、$B\in\mathbb C^{q-1}$；坏 $\iff$ $\exists y\ne0$，
$By=0$ 且 $Ay\in\mathrm{span}\{y\}$ ⟺ $B=0$ 且（$a$ 任意）⟺ $g\parallel u$ ✓ 与专家的
$(5b)\iff\operatorname{rank}[H\ H_A]=2$ 完全一致 ✓

**状态**：本命题**已证**（一行块分解）；推论 1、3 已证；推论 2 的条件化形式已证，
"何时可同时满足 $\ker B=0$ 与 $(5a)$" 未解决——这就是 $k>\omega$ 的剩余困难。
'''
if '命题（块判据）' not in s:
    k = s.find('## 定理 A（逐分量二分')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已写入块判据')
