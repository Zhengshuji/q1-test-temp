import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## **秩-only 猜想在 $\omega\ge2$ 不成立**（$\omega=1$ 成立）—— 机器核对的反例

专家第十八轮证明了 $\omega=1$ 时 $(5b)\iff\operatorname{rank}[H\ H_A]=2$（**秩决定**）。
本轮检验 $\omega=2$：**秩-only 失败**。

**设定**：$q=3$、$\omega=2$、$k=2$，故 $P=\lambda U-G$ 是 $3\times2$ 铅笔，判据 = 三个 2 阶子式的 gcd 是否常数。
固定 $U=\begin{pmatrix}1&0\\0&1\\0&0\end{pmatrix}$，枚举 $G\in\{-1,0,1\}^{3\times2}$，
按**同一组秩不变量** $(\operatorname{rank}U,\operatorname{rank}G,\operatorname{rank}[U\ G],\operatorname{rank}[U;G])=(2,2,3,2)$ 分组。

**结果**（`tools/verification/rank_only_omega2.py`）：
$$\text{该组不变量下：可行 }464\text{ 个，不可行 }112\text{ 个}$$
最小的一对（只差一个元素）：
$$G_a=\begin{pmatrix}-1&-1\\-1&-1\\-1&0\end{pmatrix}\ \Rightarrow\ \gcd=1\ (\text{可行}),
\qquad
G_b=\begin{pmatrix}-1&-1\\-1&-1\\-1&1\end{pmatrix}\ \Rightarrow\ \gcd=\lambda+2\ (\text{不可行}).$$
（两者秩不变量完全相同。）

### 结论

$$\boxed{\text{秩-only 猜想在 }\omega=1\text{ 成立（专家定理），在 }\omega\ge2\text{ **不成立**}}$$

* 故"可行性可由普通秩计算判定"（专家第十八轮列为**猜想**）在 $\omega\ge2$ **被否证**；
* 但**不是**说问题一定硬：判定仍是"$3\times2$ 铅笔的广义特征值是否存在"这类**可多项式判定**的问题
  （固定 $R$ 时是一元 gcd）；难的是"**$\exists R$**"。
* 意义：$\omega\ge2$ 保留了真正的代数内容（Kronecker/广义特征值结构），**不能**只用秩来判断——
  这为"硬度可能存在于 $\omega\ge2$"提供了正面证据，与专家 §9 的状态表一致（"秩-only 猜想"未证）。
'''
if '**秩-only 猜想在 $\\omega\\ge2$ 不成立**' not in s:
    k = s.find('## 专家第十八轮：可容许轨迹的正确几何')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录秩-only 在 omega>=2 失败')
