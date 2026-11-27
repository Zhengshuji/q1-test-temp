import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## L7 的**独立陈述与完整证明**（专家第十轮优先级 1 要求的形态）

**定理（L7）** 设 $H,H_A\in\mathbb C^{q\times k}$、$q\ge k$、$\omega=\operatorname{rank}H$，且
$$\ker H\subseteq\ker H_A\qquad(\text{即 }(5a)) .$$
令 $P(\lambda)=\lambda H-H_A$。则

* **(i) $\omega=0$**：$H=0$，由 $\ker H=\mathbb C^k\subseteq\ker H_A$ 得 $H_A=0$、$P\equiv0$；$(5b)$ 自动成立（$W_K=0$）；
* **(ii) $\omega>0$**：$P$ 的**法秩**等于 $\omega$，且
$$\boxed{(5b)\iff\gcd\{\text{全部 }\omega\times\omega\text{ 子式 of }P\}\in\mathbb C^\times
\iff\operatorname{rank}P(\lambda_0)=\omega\ \ \forall\lambda_0\in\mathbb C}$$

*证明*（三类要素，逐条）

**① 因子化**：$\ker H\subseteq\ker H_A$ ⟹ $H_A$ 在 $\ker H$ 上为零 ⟹ $H_A$ 通过 $\operatorname{im}H$ 分解：
存在 $Z\in\mathbb C^{q\times q}$ 使
$$H_A=Z H .$$
（取 $Z$ 在 $\operatorname{im}H$ 上等于 $H_AH^{+}$、在补空间上任取。）

**② 铅笔变成 $(\lambda I-Z)H$**：
$$P(\lambda)=\lambda H-ZH=(\lambda I-Z)\,H .$$

**③ 秩与核**：对任意 $\lambda_0$，
$$\operatorname{rank}P(\lambda_0)=\operatorname{rank}\bigl((\lambda_0 I-Z)H\bigr)\le\operatorname{rank}H=\omega,$$
且
$$\ker P(\lambda_0)=\{x:\ Hx\in\ker(\lambda_0 I-Z)\}\ \supseteq\ \ker H,$$
故
$$\operatorname{rank}P(\lambda_0)=\omega\iff\ker P(\lambda_0)=\ker H\iff \ker(\lambda_0 I-Z)\cap\operatorname{im}H=\{0\}.$$

**④ 法秩 $=\omega$**：取 $\lambda_0$ 避开 $Z$ 的谱（有限多个点），则 $\lambda_0I-Z$ 可逆 ⟹
$\operatorname{rank}P(\lambda_0)=\operatorname{rank}H=\omega$ ✓

**⑤ 子式判据**：对固定 $\lambda_0$，"$\operatorname{rank}P(\lambda_0)\ge\omega$" $\iff$"某个 $\omega$ 阶子式非零"（秩的定义）。
故
$$\operatorname{rank}P(\lambda_0)=\omega\ \forall\lambda_0\iff \text{全部 }\omega\text{ 阶子式无公共根}
\iff \gcd\{\text{全体}\}\in\mathbb C^\times$$
（$\mathbb C$ 代数闭 + 单变量多项式的 gcd 非常数 $\iff$ 有公共根。）$\square$

**与 B.24 判据的一致性**：$\operatorname{rank}P(\lambda_0)<\omega\iff\exists0\ne x:\ Hx\in\ker(\lambda_0I-Z)$，
即 $\exists0\ne w\in\operatorname{im}H$ 与 $Z$ 的某特征值 $\lambda_0$ 使 $Zw=\lambda_0w$ ——
正是"$Z$ 在 $\operatorname{im}H=W_K$ 上有特征向量"✓（$\Phi_K$ 的坐标形式就是 $Z|_{\operatorname{im}H}$）。

**Lean 状态**：暂不形式化。障碍：Mathlib 无 Smith 形 / 多项式矩阵 gcd 基础设施；
而本定理的**核心**（因子化 $H_A=ZH$ + 秩-核关系）是可形式化的，但"gcd 为常数 $\iff$ 无公共根"
需要 $\mathbb C$ 代数闭 + 多项式根的理论（Mathlib 有 `Polynomial.exists_root` 于代数闭域），可行但工作量大。
按专家建议，**本定理的纸面证明先交他审核**，Lean 化留作后续。
'''
if 'L7 的**独立陈述与完整证明**' not in s:
    k = s.find('## **撤回**：Bézout 系统的方程数')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已加 L7 独立陈述与完整证明')
