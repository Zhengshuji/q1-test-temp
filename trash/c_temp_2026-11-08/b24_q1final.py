import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
rep = r'''## Q1 定稿（专家第五轮）：主域是 $W_K=\mathcal LK$（本节取代上面两节的 $W$ 与 $W_0$）

专家在 30 号答复 §7 明确：**核方程本身不要求 $v\in V$**，故
$$\ker Q_{\mathcal L}(\lambda)=\{v\in K:\ \mathcal LAv=\lambda\mathcal Lv\},\qquad K=\ker[C;CA],$$
直接从核方程得到的域是
$$\boxed{W_K:=\mathcal LK}.$$

**定义**：$\Phi_K(\mathcal Lv):=\mathcal LAv$（$v\in K$）。
**良定义**：$\mathcal Lv_1=\mathcal Lv_2$、$u=v_1-v_2$ ⟹ $\mathcal Lu=Cu=CAu=0$ ⟹ 由 $(5a)$ 得 $\mathcal LAu=0$ ✓。
**内在性**：由 $(\ast)$ 对 $v\in K$ 有 $\mathcal LAv=\Lambda\mathcal Lv$，故 $\Phi_K=\Lambda|_{\mathcal LK}$，
**与 $\Lambda$ 的选法无关**（专家 §2.2 的另一证）。
**判据**：$(5b)$ 失败 $\iff\exists\,0\ne w\in W_K:\ \Phi_K(w)\in\mathbb Cw$（$w=0$ 是永久核，须排除）。
**矩形铅笔**：$P_K(\lambda)=\lambda\iota_K-\Phi_K$，$\iota_K:W_K\hookrightarrow\mathbb C^q$。

**维数**：$\dim W_K=\dim K-\dim(K\cap\ker\mathcal L)$（专家给的 L6）。

**待定（专家留给我们的第一任务）**：
$$\boxed{\ \mathcal LK\overset{?}{=}\mathcal L(V\cap K)\ }$$
一般情形**不**由定义自动成立（$S=0$ 也不够）。若成立，可用 $W_0$ 作等价实现；若不成立，以 $W_K$ 为准。
专家明确：在这一点解决前，**不要**重跑依赖域定义的 Lean 定理。

**专家给的 Lean 里程碑（L1–L7）**：
L1 $(5a)\iff\exists(\Lambda,G_0,G_1)(\ast)$；L2 $\Phi_K$ 良定义；L3 $\Phi_K=\Lambda|_{\mathcal LK}$；
L4 $\ker Q(\lambda)$ 与部分特征向量（模永久核）对应；L5 $\mathcal LK=\mathcal L(V\cap K)$（或反例）；
L6 $\dim\mathcal LK=\dim K-\dim(K\cap\ker\mathcal L)$；L7 修正后矩形铅笔的行列式因子判据。
'''
if 'Q1 定稿（专家第五轮）' not in s:
    k = s.find('## Q1 的自答')
    assert k > 0
    s = s[:k] + rep + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已加 Q1 定稿（W_K）与 L1–L7')
