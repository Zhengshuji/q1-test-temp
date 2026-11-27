import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## L7：修正铅笔 $P_K$ 的行列式因子判据（含**规模改进**）

### Theorem（修正域上的精确判据）

设 $\omega=\dim W_K$、$\iota_K:W_K\hookrightarrow\mathbb C^q$、$\Phi_K$ 如前述，$P_K(\lambda)=\lambda\iota_K-\Phi_K$（$q\times\omega$）。则
$$\boxed{(5b)\iff\gcd\bigl\{\text{全部 }\omega\times\omega\text{ 子式 of }P_K\bigr\}\in\mathbb C^\times .}$$

*证明*：
1. **$P_K$ 的法秩 $=\omega$**：取左逆 $J$（$\iota_K$ 单射），$JP_K(\lambda)=\lambda I_\omega-J\Phi_K$ 的行列式是 $\omega$ 次首一多项式，
   不恒为零 ⟹ 存在 $\lambda$ 使 $JP_K(\lambda)$ 可逆 ⟹ $P_K(\lambda)$ 满列秩 ⟹ 法秩 $=\omega$ ✓
2. **由 (12)**（上面的直接证明）：$\dim\ker Q_{\mathcal L}(\lambda)=\dim D+\dim\ker P_K(\lambda)$，故
   $$(5b)\ \text{失败}\iff\exists\lambda:\ \ker P_K(\lambda)\ne0\iff\exists\lambda:\ \operatorname{rank}P_K(\lambda)<\omega .$$
3. **由 B.8**（取 $h=\omega$、$F=\mathbb C$、矩阵 $P_K$）：$\operatorname{rank}P_K(\lambda)=\omega\ \forall\lambda$
   $\iff$ 全部 $\omega$ 阶子式的 gcd 是**非零常数** ✓。$\square$

### 推论（**规模改进**）

原判据（B.8 用在 $Q_{\mathcal L}$ 上）要枚举 $N_Q=\binom{q+2p}{h}\binom{n}{h}$ 个子式；修正后的判据只枚举
$$\boxed{N_K=\binom{q}{\omega}}$$
个。**这是单个二项式而不是乘积**，故
$$N_K\ \text{多项式}\iff\min(\omega,\ q-\omega)=O(1),$$
比原判据的两条条件（$\min(h,m-h)$ 与 $\min(h,n-h)$ 同时有界）**弱得多**。

**意义**：专家反复强调"正确域"不只是概念洁癖——把判据搬到 $W_K$ 后，
① 不再需要 Kronecker 记账、② 子式个数从"乘积"降为"单个二项式"、③ 与 T2/T3 的构造性论证兼容。

### 状态与限定

* 本条是 (12)、B.8、"法秩 $=\omega$"三者的**组装**，三者均已证 ⟹ **M3/F1**；
* **限定**：$\omega=\omega(R)$ 依赖 $R$，族内仍须按 $\omega$ 分层（与 B.8 的 $h$ 分层同理）；
* 待办：把 $N_K$ 的规模界写进 T2/T3 的定理陈述。
'''
if 'L7：修正铅笔' not in s:
    k = s.find('## Q1 定稿（专家第五轮）')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已加 L7 与规模推论')
