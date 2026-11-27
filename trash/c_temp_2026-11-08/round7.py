import io
p = 'proof/B.8/README.md'
s = io.open(p, encoding='utf-8').read()

SEC = r'''
## 有界次数 Bézout 引理（专家第七轮 §1.2 的证明，$D=d-1$）

**引理** 设 $\mathbb F$ 无限域，$p_1,\dots,p_N\in\mathbb F[\lambda]$，$\deg p_i\le d$，且 $\gcd(p_1,\dots,p_N)=1$。
则存在 $u_i$ 使
$$\sum_{i=1}^N u_ip_i=1,\qquad \deg u_i\le d-1\ \ (1\le i\le N).$$

*证明*（专家给的构造，本项目照录）：
1. $d=0$ 时某个 $p_i$ 是非零常数，取 $u_i=1/p_i$、其余 $0$ 即可。
2. $d\ge1$：取非零的 $p_1$ 并重编号。若 $p_1$ 是常数，同上。否则设其在代数闭包中的不同根为 $\alpha_1,\dots,\alpha_s$。
   由 $\gcd=1$，每个 $\alpha_j$ 至少有一个 $p_i$（$i\ge2$）在该点非零。
3. 考虑常数线性组合 $g=\sum_{i\ge2}c_ip_i$。对每个 $j$，"$g(\alpha_j)=0$" 是系数空间里的**真线性子空间**；
   有限多个真子空间不能覆盖整个空间（$\mathbb F$ 无限），故可取 $c_i$ 使 $g(\alpha_j)\ne0$ 对所有 $j$ 成立，
   于是 $\gcd(p_1,g)=1$。
4. 扩展欧几里得给 $a,b$ 使 $ap_1+bg=1$，且 $\deg a<\deg g\le d$、$\deg b<\deg p_1\le d$，故 $\deg a,\deg b\le d-1$。
5. 代回 $g$：$ap_1+\sum_{i\ge2}(bc_i)p_i=1$，全部系数多项式次数 $\le d-1$。$\square$

**在本项目的应用**：$d=k$ ⟹ 可取 $D=k-1$（$k\ge1$）；于是 Bézout 变量数是 $kN$ 而不是 $(k+1)N$
（$N=\binom{m}{k}\binom{n}{k}$），系数方程的 $\lambda$ 次数 $\le 2k-1$。$k=0$ 单独约定（$0\times0$ 子式 $=1$，条件自动）。

**这补上了上一轮可构造性论证的缺口**：截断到 $D=k-1$ 是**无损**的，故"$\Delta_k$ 非零常数 $\iff$ 截断后的线性系统可解"成立。
'''

SEC2 = r'''
## 分层的**可容许**修正（专家第七轮 §1.4，重要）

上一轮把层写成 $\mathcal S_k=\{\operatorname{rank}[\mathcal L;CA;C]=k\}$。这**不够**：
$\operatorname{nrank}Q_{\mathcal L}=\operatorname{rank}[\mathcal L;CA;C]$ **只在 $(5a)$ 下**成立。

*证明（专家给）*：记 $B=[\mathcal L;CA;C]$。$(5a)$ 说 $\operatorname{row}(\mathcal LA)\subseteq\operatorname{row}B$，
故 $\operatorname{row}Q_{\mathcal L}(\lambda)\subseteq\operatorname{row}B$；反之对 $\lambda\ne0$，
$\mathcal L=\lambda^{-1}\bigl((\lambda\mathcal L-\mathcal LA)+\mathcal LA\bigr)$，右端在 $\operatorname{row}Q_{\mathcal L}(\lambda)$ 中，
连同 $CA,C$ 块得 $\operatorname{row}B\subseteq\operatorname{row}Q_{\mathcal L}(\lambda)$。故
$$\operatorname{rank}Q_{\mathcal L}(\lambda)=\operatorname{rank}B=k\quad(\lambda\ne0).$$

**正确的层**：
$$\boxed{\ \mathcal S_k^{(a)}:=\Bigl\{R:\ \operatorname{rank}B=k,\ \ \operatorname{rank}\begin{bmatrix}\mathcal LA\\B\end{bmatrix}=k\Bigr\}\ }$$
（第二条正是 $(5a)$）。**构造性定理必须写在 $\mathcal S_k^{(a)}$ 上**，否则 $\Delta_k$ 的下标与 $(5b)$ 里的 $h$ 不一致。

**修正后的三条定理（专家 §7 的定理包）**：
1. **Theorem 1**（有界次数 Bézout）：$\gcd$ 是单位 $\iff$ 存在次数 $\le d-1$ 的乘子使 $\sum u_ip_i=1$。
2. **Theorem 2**（可容许层上的构造性）：对每个 $k$，
   $\{R:\operatorname{rank}B=k,\ (5a),\ \Delta_k\in\mathbb C^\times\}$ 是**构造集**。
3. **Theorem 3**（有限分层判定描述）：
   $$\mathrm{FEAS}=\bigcup_{k=0}^{\min(m,n)}\{R:\operatorname{rank}B=k,\ (5a),\ \Delta_k\in\mathbb C^\times\},$$
   $k=0$ 用单独约定。
'''

SEC3 = r'''
## 规模判据的**更正**（专家第七轮 §4.1）

上一轮写"$N_{\min}$ 多项式 $\iff\min(h,n-h,m-h)$ 有界"——**错**。反例：$m=\lfloor n/2\rfloor$、$h=m-1$，则
$m-h=1$ 有界，但 $\binom{n}{h}=\binom{n}{m-1}$ **指数大**。

**正确判据**（两个二项式必须**各自**受控）：
$$\boxed{\min(h,\ m-h)=O(1)\quad\text{且}\quad\min(h,\ n-h)=O(1).}$$
即两种边界情形：$h=O(1)$，或"$m-h$ 与 $n-h$ 同时 $O(1)$"。

**对本项目的两段**：
* $q$ 小 ⟹ $m=q+2p$ 有界 ⟹ $h\le m$ 有界 ⟹ $N_{\min}$ 多项式 ✓；
* "$q$ 接近终阶" **单独不够**——须核实是否真的使 $m-h$ 与 $n-h$ 同时有界（要用 $m,n,h,q,p$ 的精确关系，不能从阶数描述推）。

**并且**（专家 §4.3）：不要因为当前编码在中间层指数大，就把复杂度问题缩到常 $k$ 层——
中间层可能正是硬度归约需要的实例。建议分两层写：一般问题（如实说明编码可能指数）+ 边界层的多项式编码结果。
'''

if '有界次数 Bézout 引理（专家第七轮' not in s:
    k = s.find('## 常法秩层上的可行性是不是**秩条件**')
    assert k > 0
    s = s[:k] + SEC + '\n' + SEC2 + '\n' + SEC3 + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.8 已加：Bézout 引理（含证明）、可容许层修正、三条定理、规模判据更正')
