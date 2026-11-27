import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 命题（统一并加强专家 $\omega=q$ 的结论）：可行必须 $\omega<\min(q,k)$

记 $k=\dim K$、$H=\mathcal L N_K$（$q\times k$）、$\omega=\operatorname{rank}H$、$H_A=\mathcal LA N_K$、$k\ge1$。

**命题** 若 $\omega=\min(q,k)$，则 $(5b)$ 失败。

*证明*（两种情形，各自一步）
1. **$q\le k$（故 $\omega=q$）**：$P_K(\lambda)=\lambda\iota_K-\Phi_K$ 是 $q\times q$ **方阵**，
   $\det P_K$ 是 $\lambda$ 的 $q$ 次首一多项式（$\iota_K$ 单射）⟹ 在 $\mathbb C$ 上有根 $\lambda_0$
   ⟹ 存在 $0\ne w$ 使 $\Phi_K(w)=\lambda_0 w$ ⟹ 障碍 ⟹ 失败。（这正是专家 §4.2 的论证。）
2. **$k<q$（故 $\omega=k$）**：$H$ 有满列秩 $k$ ⟹ 存在 $k\times k$ 子式 $\det H_T\ne0$。
   考虑 $k$ 阶子式
   $$m_T(\lambda):=\det\bigl(\lambda H_T-H_{A,T}\bigr),$$
   它的 $\lambda^k$ 系数是 $\det H_T\ne0$，故 $\deg m_T=k\ge1$ ⟹ 在 $\mathbb C$ 上有根 $\lambda_0$
   ⟹ $\operatorname{rank}(\lambda_0H-H_A)<k$ ⟹ 存在 $0\ne c\in\mathbb C^k$ 使 $\lambda_0Hc=H_Ac$；
   由 $H$ 满列秩得 $w:=Hc\ne0$，于是 $\Phi_K(w)=\lambda_0w$ ⟹ 障碍 ⟹ 失败。$\square$

**推论（$q_{\min}$ 的必要条件）**
$$(5b)\ \text{成立}\ \Longrightarrow\ \operatorname{rank}(\mathcal L|_K)\ \le\ \min(q,k)-1 .$$
当 $k\le q$ 时这比专家的 $\omega<q$ **更强**（给出 $\omega\le k-1$）；
与 Stage 2 的可行实例一致：该例 $k=2$、$q=2$、可行点 $\omega=1<2$ ✓。

**意义（对 $q1$）**
* $\operatorname{rank}(\mathcal L|_K)$ 是**可计算的量**（$\mathcal L$ 与 $K$ 都已知）；
* 这把"$\omega=\min(q,k)$ 的层"整块判为不可行，**不需要**行列式因子或谱计算；
* 与 B.6/B.8 的层分解结合，可在搜索中**先删掉**这些层——对 $q_{\min}$ 的枚举是实质剪枝。
'''
if '命题（统一并加强专家 $\\omega=q$ 的结论）' not in s:
    k = s.find('## 专家第七轮的**结构性推论**')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已加统一命题 omega < min(q,k)')
