import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 命题（$q=\omega+1$ 的显式判据）：坏 $\iff$ 存在特征线落在超平面 $\ker B$ 内

由块判据，$q=\omega+1$ 时 $B$ 是**行向量**，$\ker B$ 是 $W$ 中的**超平面**（$\dim\omega-1$）。于是

$$\text{坏}\iff\exists\ 0\ne y\in\ker B,\ Ay\parallel y\iff \exists\ \text{1 维特征空间}\ \subseteq\ker B .$$

* 若某特征空间 $\dim\ge2$：$\dim(E_\lambda\cap\ker B)\ge2+(\omega-1)-\omega=1$ ⟹ 含特征线 ⟹ **坏** ✓
* 反之若每条特征线都**不**含于 $\ker B$ ⟹ 无 $y$ 满足 ⟹ **好** ✓

**$\omega=2$、$q=3$ 的完全显式形式**：$\ker B$ 是一条线 $\operatorname{span}\{w\}$（$w\ne0$），
$$\boxed{\text{好}\iff \det\bigl[w\ \ Aw\bigr]\ne0\quad(\text{即 }w\ \text{与}\ Aw\ \text{线性无关})}$$
等价说法：$w$ 不是 $A$ 的特征向量（注意 $A=\mu I$ 时 $Aw=\mu w$ 与 $w$ 相关 ⟹ 判为坏 ✓ 与该情形一致）。

**与 $k=\omega$ 的对照**：$k=\omega$ 时 $d=0$、$W=K$ 固定、$Z$ 自由度大；$q=\omega+1$ 时
判据化归为**一个行列式** $\det[w,Aw]$，其中 $(A,B)$ 是 $Z$ 的块、$Z$ 由 $(H,H_A)$ 决定。
于是 $q=\omega+1$ 的可行性问题变成：
$$\boxed{\exists\ \text{可达对使 }\det\bigl[w,\ Aw\bigr]\ne0\ \ (w\in\ker B,\ w\ne0)}$$
——一个**关于 $(A,B)$ 的开条件**（与可容许性的闭条件相交处正是难点）。

**状态**：本命题**已证**（由块判据一行推出）。"可达对能否满足该行列式条件"未解决。
'''
if '命题（$q=\\omega+1$ 的显式判据）' not in s:
    k = s.find('## 命题（块判据）')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已写入 q=omega+1 显式判据')
