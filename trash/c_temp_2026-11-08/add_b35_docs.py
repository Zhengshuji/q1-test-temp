import io
DOCS = 'docs/02_theorems_proven.md'
d = io.open(DOCS, encoding='utf-8').read()

entry = r'''### B.35 · 谱可行性的统一刻画（统一定理）

**B.35（四等价）** 设 $\mathcal L$ 满足 $(5a)$，$V=\operatorname{row}[\mathcal L;C]$、$S=V\cap\mathcal Z$、$W=\mathcal LV$、$\rho=\dim W$；
设 $\Phi:W\to\mathbb C^q$ 为偏映射（B.24）、$\iota:W\hookrightarrow\mathbb C^q$ 为包含，
$P_\Phi(\lambda)=\lambda\iota-\Phi$、$\overline N_{\mathcal Z}(\lambda):V/S\to X/\mathcal Z$。则

1. $(5b)$ 成立 $\iff$ 2. $\overline N_{\mathcal Z}(\lambda)$ 对每个有限 $\lambda$ 单射 $\iff$ 3. $\nexists\,0\ne w\in W:\Phi(w)\in\mathbb C w$ $\iff$ 4. $P_\Phi$ 的全部 $\rho\times\rho$ 极大子式的 $\gcd$ 是非零常数。

**核结构**（B.17）：$\bigcap_\lambda\ker\overline N_{\mathcal Z}(\lambda)=S$、$\ker_{\mathbb C[\lambda]}\overline N_{\mathcal Z}(\lambda)=S\otimes\mathbb C[\lambda]$；
（B.6）$(5a)$ 下 $(5b)\iff d_{\rm fin}=0\iff\sum_j\varepsilon_j=\operatorname{rank}\mathcal L$。

*证明与验证*：纸面证明、Lean 声明与精确验证**统一归档**在 [proof/B.35/](../proof/B.35/README.md)。

**等级**：[已证]（组装：四个组分 B.1、B.17、B.24、B.8 均已复核；两处识别 (A)(B) 为本轮新写）。

'''
# 插在 B.8 之后（B.8 条目结束处），或在 B.32 条目之后。这里插在 B.32 条目之前
anchor = '### B.32 · 终端唯一区'
k = d.find(anchor)
assert k > 0
d = d[:k] + entry + d[k:]

# §0.1 别名表加一行
row = '| B.35 | B.35 · 谱可行性的统一刻画 | — |\n'
anchor2 = '| B.31 | B.31 · 可行性的必要条件（独立引理）| — |'
k2 = d.find(anchor2)
assert k2 > 0
d = d[:k2] + row + d[k2:]
io.open(DOCS, 'w', encoding='utf-8', newline='\n').write(d)
print('docs/02 已加 B.35 条目与别名行')
