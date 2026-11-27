import io
p = 'proof/B.8/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 按法秩 $h$ 的分层（专家第六轮 §6.3 第 3 点：$h$ 随 $R$ 变时怎么办）

$h(\mathcal L)=\operatorname{rank}\begin{bmatrix}\mathcal L\\CA\\C\end{bmatrix}$ 依赖 $R$，故 $\Delta_h$ 的
"下标 $h$"也依赖 $R$。处理办法是**按 $h$ 分层**。三条可证的引理：

**引理 1（层是构造集）** 对每个 $k$，$\mathcal S_k:=\{\mathcal L:\ \operatorname{rank}[\mathcal L;CA;C]=k\}$ 是构造集。
*证明*：$\{\operatorname{rank}\le k\}$ 由全部 $(k{+}1)\times(k{+}1)$ 子式为零定义，是**闭**条件；
$\mathcal S_k=\{\operatorname{rank}\le k\}\setminus\{\operatorname{rank}\le k-1\}$，故是局部闭（构造）集。$\square$

**引理 2（层数多项式）** $h$ 只取 $0,1,\dots,\min(q+2p,n)$，故至多 $\min(q+2p,n)+1\le n+1$ 层。

**引理 3（层上的判据是固定尺寸）** 在 $\mathcal S_k$ 上，$\Delta_h$ 的判据恰是
$$\gcd\{\text{全部 }k\times k\text{ 子式 of }Q_{\mathcal L}(\lambda)\}\in\mathbb C^\times,$$
共 $\binom{q+2p}{k}\binom{n}{k}$ 个子式、每个次数 $\le k$；Bézout 形式的编码规模
$$(q-r)n+(k+1)\binom{q+2p}{k}\binom{n}{k}.$$

**推论（DEC 的分层表述与规模）**
$$\mathrm{DEC}(q)\iff\bigvee_{k=0}^{\min(q+2p,n)}\Bigl[\,\mathcal L\in\mathcal S_k\ \wedge\ \exists u:\ \sum_i u_ip_i^{(k)}(\cdot;R)=1\Bigr],$$
即**有限个（$\le n+1$）构造层上的固定尺寸判定**的析取。由此：

* 每条 $\mathcal S_k$ 上的判定是**固定尺寸**的（与 $R$ 无关的下标 $k$）；
* 规模只在**中间层**（$k\approx n/2$）爆炸（上一节的规模审计）；
* 这给出 G.1 的 $\exists\mathbb R$ 上界的**另一条（模块化）证明**：$\le n+1$ 个分层、每层有限陈述，
  合起来仍是有限的 $\exists\mathbb R$ 陈述——与 G.1 的 chart-free 编码是**同一结论的两条路径**。

**对 $q1$ 的含义（明确写清，不夸大）**：分层把"$h$ 随 $R$ 变"这个障碍**消掉了**（变成有限析取），
但它**不**给出多项式算法：中间层的子式个数仍是指数的，且每层仍要解一个实代数存在性问题。
所以这条只**恢复上界**，不改进它。

**下一步的真实问题**：常法秩层上的判定能否化成**秩条件**（而非实代数求解）？若能，$q1$ 假；
若不能，那份"实代数性"就是硬度的来源之一。
'''
if '按法秩 $h$ 的分层' not in s:
    k = s.find('### 规模审计结果')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.8 已加按法秩分层一节')
