import io
p = 'proof/B.13/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## B.13e：覆盖估计在 $\mathbb P(W_K)$ 上的重推（专家第六轮 §4.3 的第 4 项）

### 1. 一个简化：谱障碍**不需要** $\mathbb P^1$

原先的入射簇带一个参数 $[\alpha:\beta]\in\mathbb P^1$。但在修正后的域上，条件
$$\Phi_K(w)\in\mathbb C w$$
本身已经"自带 $\lambda$"：若 $w\ne0$ 且 $\Phi_K(w)=cw$，则 $c$ 唯一确定。因此
$$\boxed{\mathcal E_K=\bigl\{[w]\in\mathbb P(W_K):\ \Phi_K(w)\wedge\iota_K(w)=0\bigr\}\subseteq\mathbb P(W_K)}$$
**不再需要 $\mathbb P^1$ 因子**。坐标下它由 $\binom{q}{2}$ 个**二次**方程在 $\omega$ 个变量上切出。

### 2. 两个入射集维数的精确关系

设 $\widetilde{\mathcal E}_K:=\pi^{-1}(\mathcal E_K)\subseteq\mathbb P(K)\setminus\mathbb P(D)$，其中
$\pi:\mathbb P(K)\setminus\mathbb P(D)\to\mathbb P(W_K)$ 是 B.13d 的投影映射（纤维维数 $d=k-\omega$）。则
$$\boxed{\dim\widetilde{\mathcal E}_K=\dim\mathcal E_K+d=\dim\mathcal E_K+(k-\omega)}$$
（纤维维数恒定的投影映射的维数公式）。**这就是"两个入射维数之间的关系"**：
旧估计用 $\mathbb P(K)$ 得 $\dim\widetilde{\mathcal E}_K$，新估计用 $\mathbb P(W_K)$ 得 $\dim\mathcal E_K$，两者**差 $k-\omega$**。

### 3. 覆盖判据的族内版本（按 $\omega$ 分层）

设候选族 $\{\mathcal L(R)\}$ 落在**常秩层** $\omega=\operatorname{rank}(\mathcal L(R)|_K)$ 上（专家 §4.3 的第 3 点：
$\omega$ 可能跳变，故必须分层）。在该层上把 $\mathcal E_K$ 与 $\Phi_{K,R}$ 都拉回到**参数空间 × $\mathbb P(W_K)$**，
记总入射簇为 $\mathfrak J$，$p:\mathfrak J\to$ 参数空间、$q:\mathfrak J\to\mathbb P(W_K)$。则

* 若 $p$ 不满，则存在一个候选 $R$ 使 $\mathcal E_K(R)=\varnothing$，即**该候选可行**（覆盖判据）；
* 维数充分条件（在该层 $\omega$ 恒定、$p$ 的纤维维数一致的前提下）：
$$\dim\mathfrak J<\dim(\text{参数空间})\ \Longrightarrow\ p\ \text{不满}.$$
* 与旧估计的换算：$\dim\mathfrak J=\dim\mathfrak J_{W_K}+d$（第 2 条的纤维修正），
  故**不能**把旧估计里的 $k$ 直接替换为 $\omega$。

**状态**：第 1–2 条**已证**；第 3 条是**框架**（$p$ 的纤维维数一致性未证，族的常秩分层未构造）。
它把专家要求的三个待查点归约为一个：**在常秩层上，$p$ 是否等维**。

### 4. 与旧 B.13a 的关系

旧的 $\dim\mathfrak I\le\max\{v,\ \dim\mathcal B+k-1\}$ 是关于 $\mathbb P(K)$ 上带 $\mathbb P^1$ 的入射簇。
在修正后的语言里，正确的对象是 $\mathcal E_K\subseteq\mathbb P(W_K)$（无 $\mathbb P^1$），
而旧估计可以作为 $\mathcal E_K$ 在 $\pi$ 下拉回的**上界**使用（需 $k-\omega$ 的修正）。两条并不矛盾，**旧式是粗的**。
'''
if 'B.13e：覆盖估计在' not in s:
    k = s.find('## B.13b：抽象覆盖引理')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.13 已加 B.13e（覆盖估计重推）')
