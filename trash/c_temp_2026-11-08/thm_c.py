import io
p = 'proof/B.13/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## B.13d（Theorem C）：固定候选的入射集在 $\mathbb P(W_K)$ 上（专家第六轮 §4）

### 1. 设定

$\mathcal L:\mathbb C^n\to\mathbb C^q$；$K=\ker[C;CA]$（$k=\dim K$）；
$\mathcal L_K:=\mathcal L|_K:K\to\mathbb C^q$，$W_K=\operatorname{im}\mathcal L_K$（$\omega=\dim W_K$）；
$D:=\ker\mathcal L_K=K\cap\ker\mathcal L$（$d=\dim D$）。由秩-零化度
$$\boxed{k=\omega+d.}$$

### 2. 谱障碍的射影集

$$\mathcal E_K:=\bigl\{[w]\in\mathbb P(W_K):\ \Phi_K(w)\in\mathbb C w\bigr\}
=\bigl\{[w]\in\mathbb P(W_K):\ \Phi_K(w)\wedge\iota_K(w)=0\bigr\}.$$
坐标下这是 $w$ 的一组**齐次二次方程**，故 $\mathcal E_K$ 是 $\mathbb P(W_K)$ 中的射影代数集。
按 B.24 的判据，$(5b)$ 成立 $\iff\mathcal E_K=\varnothing$。

**为什么必须用 $\mathbb P(W_K)$ 而不是 $\mathbb P(K)$**：不同的 $v\in K$ 可以给出同一个 $w=\mathcal Lv$，
而 $v\in D$ 给 $w=0$——后者**不是** $\mathbb P(W_K)$ 的点。用 $\mathbb P(K)$ 会把"永久核方向"混进谱障碍。

### 3. 引理（投影映射与纤维维数）

$\mathcal L_K$ 满射到 $W_K$、核为 $D$，故诱导射影映射
$$\pi:\ \mathbb P(K)\setminus\mathbb P(D)\longrightarrow\mathbb P(W_K),\qquad [v]\longmapsto[\mathcal Lv].$$

**纤维**：给定 $[w]\in\mathbb P(W_K)$，$\pi^{-1}([w])$ 是 $\mathbb P\bigl(\mathcal L_K^{-1}(\mathbb C w)\bigr)$ 的开子集；
而 $\mathcal L_K^{-1}(\mathbb Cw)\supseteq D$ 且商为 $1$ 维，故 $\dim\mathcal L_K^{-1}(\mathbb Cw)=d+1$，于是
$$\boxed{\dim\pi^{-1}([w])=d=k-\omega.}$$
（去掉 $\mathbb P(D)$ 不改变纤维维数。）

### 4. 对旧覆盖估计的影响（**未重推，只给出关系式**）

旧的 B.13a 用的是 $\mathfrak I\subseteq\mathbb P(V)\times\mathbb P(K)\times\mathbb P^1$ 与
$\dim\mathfrak I\le\max\{v,\dim\mathcal B+k-1\}$，环境射影维数是 $k-1$。

按定理 C 的正确环境是 $\mathbb P(W_K)$（维数 $\omega-1$）。两者的关系是：
若旧的入射集恰是某个 $\mathbb P(W_K)$ 上入射集的**拉回**，则其维数**大 $d=k-\omega$**（纤维维数）。
故**不能**把旧估计里的 $k$ 直接换成 $\omega$；必须重推。专家给的三个待查点：
1. 入射条件是否只经由 $w=\mathcal Lv$ 依赖于 $v$？
2. 基轨迹 $\mathcal B$ 是旧 $\mathcal B$ 在 $\pi$ 下的像，还是别的集合？
3. 候选族内 $\omega=\dim W_K(R)$ 是否恒定？若不恒定，须按 $\omega$ **分层**（$\mathbb P(W_K)$ 不构成固定丛）。

**状态**：定理 C 的**固定候选部分（§1–§3）已证**；覆盖维数估计的**族内版本待重推**（上面三点）。
'''
if 'B.13d（Theorem C）' not in s:
    k = s.find('## B.13b：抽象覆盖引理')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.13 已加 B.13d（Theorem C）')
