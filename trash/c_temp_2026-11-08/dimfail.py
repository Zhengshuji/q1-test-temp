import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 自查：维数上界 "$\dim(\text{坏})<mk$" 的尝试**失败**（并找出原因）

**尝试**：把坏集写成 $\phi^{-1}(Z)$，其中 $\phi:R\mapsto\lambda H(R)-H_A(R)$ 线性、$Z=\{M:\operatorname{rank}M<\omega\}$。
用"线性拉回不降余维"：
$$\operatorname{codim}\bigl(\phi^{-1}(Z)\bigr)\ \ge\ \operatorname{codim}Z=(q-\omega+1)(k-\omega+1),$$
于是 $\dim(\text{坏})\le\dim\mathscr R-(q-\omega+1)(k-\omega+1)$；若 $q>\omega$ 且 $k\ge\omega$ 则右边 $<\dim\mathscr R$
⟹ 坏集真包含 ⟹ **可行**。若该论证成立，$q1$ 将平凡地答"假"（$q>\omega$ 时总可行）。

**它错了**——反例就是本项目**第一批 12 组数据**：
$k=q=2$、$r=1$、$\omega=1<q$（故 $q>\omega$ 满足）且 $(q-\omega+1)(k-\omega+1)=4$，
按上述论证应**可行**；但实测（Stage 2，精确符号计算）为**全部不可行**（$(5a)$ 迫使 $r_2=0$，此时非不变行列式恒零）。

**错在哪**：$\phi^{-1}(Z)$ 的余维界是关于**整个可达线性空间** $\mathscr R$ 的，而可行集只在
"**$(5a)$ 成立的子集**"上定义。$(5a)=\ker H\subseteq\ker H_A$ 是**额外**的条件，它可能把 $\mathscr R$ 切得很小
（例中切成 $r_2=0$ 的超平面），坏集可以在**那个小集合**上填满——与"在 $\mathscr R$ 里是否真包含"无关。

**教训（已记）**：凡"维数计数 ⟹ 存在性"的论证，必须核对**计数所在的空间是否就是可行集所在的空间**；
$(5a)$ 是硬约束，不能默认自动满足。（这与 §10.2 "维数计数只给单向结论"的旧教训同型。）

**修正后的问题（仍未解决）**：
$$\dim\bigl(\text{坏}\cap\{(5a)\text{ 成立}\}\bigr)\ <\ \dim\{(5a)\text{ 成立}\}\ ?$$
即必须在**可容许子集**上做维数计数，而不是在 $\mathscr R$ 上。
'''
if '自查：维数上界' not in s:
    k = s.find('## Stage 2 的一般性观察')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录维数尝试的失败与原因')
