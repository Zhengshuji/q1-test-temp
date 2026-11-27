import io
# 1) B.24：L5 被否证
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## L5 已被否证：$\mathcal LK\ne\mathcal L(V\cap K)$（反例 + 统计）

专家把"证或反证 $\mathcal LK=\mathcal L(V\cap K)$"列为第一任务。结论：**等式在一般可容许实例上不成立**。

**固定反例**（满足 $(5a)$）：
$$A=\begin{pmatrix}0&-1&2&1\\0&0&-1&2\\0&-1&0&2\\2&1&2&-1\end{pmatrix},\quad
C=\begin{pmatrix}1&1&-2&2\end{pmatrix},\quad
\mathcal L=\begin{pmatrix}-1&-2&-2&0\\0&-1&-1&1\end{pmatrix},$$
实测 $\dim K=2$、$\dim(V\cap K)=1$、$\dim\mathcal LK=2$、$\dim\mathcal L(V\cap K)=1$，故两者不相等。

**随机扫描**（$n=4$、$p=1$、$q=2$、$r=1$、有理随机、仅取满足 $(5a)$ 的实例）：
可容许 **382** 组，其中 $\mathcal LK=\mathcal L(V\cap K)$ 的有 **0** 组，不相等 **382** 组。

**证书**：`tools/verification/lk_eq_vik.py`（固定实例 + 断言 + 扫描统计；`assert` 会在坏输入上打挂）。

**结论**：主域必须取
$$\boxed{W_K=\mathcal LK,\qquad \Phi_K(\mathcal Lv)=\mathcal LAv\ (v\in K),}$$
**不能**用 $W_0=\mathcal L(V\cap K)$ 替代（专家已同步撤回其 $W_0$ 建议）。
'''
if 'L5 已被否证' not in s:
    k = s.find('## Q1 定稿（专家第五轮）')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录 L5 否证')
