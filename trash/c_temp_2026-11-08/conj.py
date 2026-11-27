import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 猜测（可检验）：$q_{\min}$ 由"秩条件 + 非不变（开条件）"决定

Stage 2 的实例与专家三条结论拼起来，给出一个**可检验**的图景：

$$\mathcal L=[L_0;R],\qquad \omega(R)=\operatorname{rank}(\mathcal L|_K),$$
$$(5b)\ \text{成立}\iff\Phi_K\ \text{在}\ W_K\ \text{上无不变线};\qquad
\omega=q>0\Rightarrow\text{必失败};\quad \omega=0\Rightarrow\text{必成立}.$$

又：$(5a)$ 成立时 $\operatorname{nrank}Q_{\mathcal L}=\operatorname{rank}B$，且**非不变条件对 $R$ 是开的**（是若干行列式 $\ne0$）。
于是自然的猜测是

$$\boxed{\ q_{\min}\ \overset{?}{=}\ \max\Bigl(q_0,\ \min\{q:\exists R\ \text{使}\ (5a)\ \text{且}\ \omega(R)<q\}\Bigr)\ }$$

（$q_0$ 为文献的下界；第二个量是"秩条件临界值"。）

**支持它的两个观察**
1. $\min_R\omega(R)=\operatorname{rank}(L_0|_K)$：取 $R\in K^\perp=\operatorname{row}[C;CA]$ 即可让 $R|_K=0$；
   故 $L_0|_K\ne0$ 时 $\min\omega=1$，于是**只要 $q\ge2$ 且 $(5a)$ 可满足**，秩条件就不阻碍可行性；
2. Stage 2 的实例正是这样：$q=2$ 可行，可行集 $=\{r_3=0,\ r_4\ne0\}$——秩条件给出超平面，非不变给出开条件。

**它的直接推论（强、易测）**：若 $L_0|_K\ne0$ 且存在满足 $(5a)$ 的 $R$（秩独立于 $C$ 的行），则 $q_{\min}\le2$。
对 $p=1$ 的情形这预言 $q_{\min}\le2$，可与 `tools/ledger/c189_ledger.py` 记录的实例对账。

**风险与限定**
* $\omega<q$ 只是**必要**条件；"非不变是开条件"意味着它一般可满足，但**不保证**在 $(5a)$ 的约束下可满足
  （Stage 2 上一批 12 组正是"$(5a)$ 把开条件压成空集"的例子）；
* 因此猜测的**真正内容**是："$(5a)$ 与 $\omega<q$ 的交集非空 ⟹ 存在非不变点"——这是需要证明的地方；
* 若对账出反例，猜测立即被否证，且反例本身指示 $(5a)$ 的约束有多强。
'''
if '猜测（可检验）' not in s:
    k = s.find('## 专家第七轮的**结构性推论**')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已加可检验猜测')
