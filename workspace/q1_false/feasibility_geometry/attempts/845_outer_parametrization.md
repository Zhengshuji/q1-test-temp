# 845 外层参数化：Grassmann 分层与仿射提升

## 目标

按 2026-11-30 的外层计划（审读建议），把
$$\mathcal C_a=\{U:\dim U=d',\ \dim(U\cap T)=a,\ UZ''\subseteq U+T\}$$
参数化为 $(S,E,\phi)$，证明相容性等价于一个**线性方程**，并给出纤维维数公式。
这一步把"Grassmannian 上的非线性搜索"变成"底空间 + 仿射纤维"，也为后续秩分层提供载体。

## 设定

$V=\mathbb C^k$，$T\le V$（$\dim t$），$\pi:V\to\bar V=V/T$，$Z'':V\to V$。
$U\le V$，$d'=\dim U$，$S=U\cap T$（$\dim a$），$E=\pi(U)$（$\dim b=d'-a$，即 $r=b$）。
取线性截面 $\sigma:\bar V\to V$（$\pi\sigma=\mathrm{id}$），于是 $V=T\oplus\sigma(\bar V)$。

## 命题 1（双射）

对固定 $(S,E)$，
$$\{U:\ \dim U=d',\ U\cap T=S,\ \pi(U)=E\}\ \longleftrightarrow\ \operatorname{Hom}(E,T/S).$$
$U$ 由 $\phi\in\operatorname{Hom}(E,T/S)$ 给出：
$$U=\{\sigma(e)+t:\ e\in E,\ t\in T,\ t+S=\phi(e)\}.$$
若先固定一个线性提升 $\tilde\phi:E\to T$，等价地写成 $U=S\oplus\{\sigma(e)+\tilde\phi(e):e\in E\}$。

**证明.** 给定 $U$，对 $e\in E$ 取 $u_e\in U$ 使 $\pi(u_e)=e$，写 $u_e=\sigma(e)+t_e$；
换一个 $u_e'$ 只差 $U\cap T=S$，故 $t_e\bmod S$ 与选择无关，定义为 $\phi(e)$。
反之给定 $(S,E,\phi)$，上式定义子空间；$\pi(U)=E$、$U\cap T=S$（若 $\sigma(e)+t_e\in T$ 则 $\sigma(e)\in T$，故 $e=0$）。
两个方向互逆。$\square$

## 命题 2（相容性 = 线性方程）

令 $A_T=\pi Z''|_T:T\to\bar V$，$A_Q=\pi Z''\sigma|_E:E\to\bar V$。
若 $A_T(S)\subseteq E$，记 $\bar A_T:T/S\to\bar V/E$、$\bar A_Q:E\to\bar V/E$ 为诱导映射。则
$$UZ''\subseteq U+T\iff A_T(S)\subseteq E\ \text{且}\ \bar A_T\circ\phi=-\bar A_Q|_E. \tag{A}$$

**证明.** $U+T=\pi^{-1}(E)$，故相容 $\iff\pi(UZ'')\subseteq E$。
对 $u=s+\sigma(e)+t_e$：$\pi(uZ'')=A_T(s)+A_Q(e)+A_T(t_e)$。
先要对所有 $s\in S$ 有 $A_T(s)\in E$，即 $A_T(S)\subseteq E$；在此条件下模 $E$ 即得 (A)。$\square$

## 命题 3（可解性与纤维维数）

设 $A_T(S)\subseteq E$，记 $\Phi:\operatorname{Hom}(E,T/S)\to\operatorname{Hom}(E,\bar V/E)$，$\phi\mapsto\bar A_T\circ\phi$，
$\rho=\operatorname{rank}\bar A_T$。则

1. (A) 可解 $\iff\bar A_Q(E)\subseteq\operatorname{im}\bar A_T$；
2. 可解时解空间是仿射空间，维数
$$\dim\{\phi\}=b\,(t-a-\rho).$$

**证明.** $\operatorname{im}\Phi=\operatorname{Hom}(E,\operatorname{im}\bar A_T)$，故可解性即 $\bar A_Q(E)\subseteq\operatorname{im}\bar A_T$。
$\ker\Phi=\operatorname{Hom}(E,\ker\bar A_T)$，维数 $b\cdot\dim\ker\bar A_T=b(t-a-\rho)$。$\square$

## 推论（$\mathcal C_a$ 的丛结构）

令底空间
$$\mathcal B_a=\{(S,E):\ S\in\mathrm{Gr}(a,T),\ E\in\mathrm{Gr}(b,\bar V),\ A_T(S)\subseteq E,\ \bar A_Q(E)\subseteq\operatorname{im}\bar A_T\}.$$
则 $\mathcal C_a\to\mathcal B_a$ 的纤维是上述仿射空间，维数 $b(t-a-\rho)$（$\rho$ 在秩层上为常数）。因此

- $\mathcal C_a$ 的不可约分支与 $\mathcal B_a$ 的分支一一对应（纤维不可约）；
- $\dim\mathcal C_a=\dim\mathcal B_a+b(t-a-\rho)$（在 $\rho$ 常值的层上）。

> **注意（2026-12-01 审阅）**：$\rho$ 随 $(S,E)$ 改变，上面两条只在 $\rho$ 常值的局部闭层上成立；
> 不能仅凭每个纤维是仿射空间就断言整体是固定秩仿射丛，也不能不假设 $\rho$ 分层就断言分支一一对应。
> 在每个 $\rho$ 常值层，$\bar A_T$ 的核是向量丛。局部选择一个可逆的 $\rho$ 阶子矩阵即可给出核基，同时用它对 $-\bar A_Q$ 构造局部线性提升。可解性是对向量丛余核取零，因而在该层上相对闭。解空间局部是 $\operatorname{Hom}(E,\ker\bar A_T)$ 的仿射平移。这就给出该层的仿射丛和分支结论。

**两个特例.**

- $Z''=0$：$A_T=A_Q=0$，$\mathcal B_a=\mathrm{Gr}(a,T)\times\mathrm{Gr}(b,\bar V)$ 不可约，故 $\mathcal C_a$ 不可约——回到 818。
- $Z''(T)\subseteq T$：$A_T=0$，条件退化为 $\bar A_Q(E)=0$，即 $\delta(E)\subseteq E$（$\delta=Z''|_{\bar V}$）。
  故 $\mathcal B_a=\{S\}\times\{\delta\text{-不变 }E\}$，分支由 $E$ 的不变子空间给出，
  个数 $\binom{k-t}{b}$（特征值互异）——回到 836 的分量计数（那里 $b=r$）。

## E-纤维化：外层几何进一步降到一个 Grassmannian

固定 $U\mapsto E=\pi(U)$。记 $R_T=A_T(T)\subseteq\bar V$，$\tau=\dim R_T$。

**命题 4（纤维只依赖 $E$）.**
$$T_E:=T\cap A_T^{-1}(E),\qquad \dim T_E=t-\tau+\dim(R_T\cap E).$$
对 $E\in\mathrm{Gr}(b,\bar V)$，$\pi^{-1}$ 下的纤维非空 $\iff$
$$\dim T_E\ge a\quad\text{且}\quad A_Q(E)\subseteq R_T+E.$$
非空时
$$\{U:\pi(U)=E\}\ \longrightarrow\ \mathrm{Gr}(a,T_E),\qquad
\dim=\ a(\dim T_E-a)+b\,(t-a-\rho(E)),$$
其中 $\rho(E)=\operatorname{rank}\bar A_T=\dim(R_T+E)-b=\tau-\dim(R_T\cap E)$ **只依赖 $E$**。

**证明.** $\bar A_T:T/S\to\bar V/E$ 的像为 $(A_T(T)+E)/E$，与 $S$ 无关，故 $\rho$ 只依赖 $E$。
$S\subseteq T_E$ 且 $\dim S=a$；$S$ 的选取是 $\mathrm{Gr}(a,T_E)$。给定 $S$，$\phi$ 的解空间维数 $b(t-a-\rho)$（命题 3）。
可解性条件 $A_Q(E)\subseteq R_T+E$ 也与 $S$ 无关。固定 $E$ 时，可选一个对 $T\to\bar V/E$ 的方程的线性解 $f:E\to T$。把 $f$ 模每个 $S$ 给出全局原点，余下的方向组成向量丛 $\operatorname{Hom}(E,T_E/\mathscr S)$，其中 $\mathscr S$ 为 Grassmannian 上的重言子丛。由此得局部仿射平凡化、不可约性和所列维数。一般会出现非平凡向量丛，例如 $A_T=A_Q=0$、$t=2$、$a=b=1$ 时该丛为 $\mathcal O(1)$ 的总空间，零截面的法丛为 $\mathcal O(1)$。$\square$

**推论.** $\mathcal C_a$ 是 $E$-簇
$$\mathcal E_a=\{E\in\mathrm{Gr}(b,\bar V):\ \dim(R_T\cap E)\ge a-t+\tau,\ A_Q(E)\subseteq R_T+E\}$$
上的族，逐 $E$ 的纤维不可约。于是

- $Z''=0$：$A_T=0\Rightarrow R_T=0,\tau=0$，$\mathcal E_a=\mathrm{Gr}(b,\bar V)$，$\mathcal C_a$ 不可约（818）；
- $Z''(T)\subseteq T$：条件退化为 $A_Q(E)\subseteq E$，$\mathcal E_a$ 是 $A_Q$ 的不变子空间簇，
  特征值互异时是 $\binom{k-t}{b}$ 个点，逐点纤维 $\mathrm{Gr}(a,T)$（836 的分量计数）；
- 一般情形：外层几何**全部集中在 $\mathcal E_a$**；$S$ 与 $\phi$ 只是可计算维数的纤维。

**推论的维度.** 在 $E$ 处，$\dim\mathcal C_a=\dim\mathcal E_a+a(\dim T_E-a)+b(t-a-\rho(E))$
（在 $\rho$ 与 $\dim T_E$ 常值的层上）。

## 修正：$\mathcal E_a$ 一般**不是**闭集（2026-11-30 审读）

上面的"$\mathcal E_a$ 是闭集"是错的。反例：$\bar V=\mathbb C^3$、$R_T=\langle e_1,e_2\rangle$、$b=2$、
$A_Qe_1=e_3,\ A_Qe_2=A_Qe_3=0$。任意二维 $E\ne R_T$ 都有 $R_T+E=\bar V$，故条件自动成立；
只有 $E=R_T$ 失败（$A_Q(R_T)=\mathbb Ce_3\not\subseteq R_T$）。所以
$$\mathcal E_a=\mathrm{Gr}(2,3)\setminus\{R_T\}$$
是**开集而非闭集**。正确的说法：$\mathcal E_a$ 是构造集（局部闭集之并）。

按 $d=\dim(E\cap R_T)$ 分层，$\mathcal E_a=\bigcup_d\mathcal E_{a,d}$，$d_{\min}=\max(a-t+\tau,\ b-(k-t-\tau),\ 0)$。
审读给出的两条结论：

1. **（开放猜想，未证）** $\overline{\mathcal E_a}=\overline{\mathcal E_{a,d_{\min}}}$（闭包由最小交维层控制）。
   注意 $\mathcal E_a$ 一般不是闭集（见上），按 $d$ 分层是对的，但"闭包完全由最小交维层控制"目前没有证明；
   也可能存在最小交维层为空、较大交维层非空的例子。
2. 若 $A_Q(R_T)\subseteq R_T$，令 $Q=\bar V/R_T$、$\bar A$ 为诱导算子，则
   $$\mathcal E_{a,d}\longrightarrow \mathrm{Gr}(d,R_T)\times\operatorname{Inv}_{b-d}(\bar A)$$
   是仿射丛，纤维 $\operatorname{Hom}(W,R_T/F)$（维 $(b-d)(\tau-d)$）；每个分支维数
   $\dim C+b(\tau-d)$，且 $\operatorname{Irr}(\overline{\mathcal E_a})\leftrightarrow\operatorname{Irr}(\operatorname{Inv}_{b-d_{\min}}(\bar A))$。
3. 若 $A_Q(R_T)\not\subseteq R_T$，没有诱导 endomorphism；审读把它化为 Kronecker 表示
   $(p,D):Q\rightrightarrows Q/S$（$S=\operatorname{im}(qA_Q|_{R_T})$），并断言原条件等价于
   $B(F)\subseteq W$、$D(W)\subseteq p(W)$（$F=E\cap R_T$、$W=q(E)$）。
   **核对结果：它只是必要条件，不是等价。** 反例（[verify_kronecker_check.py](../verify_kronecker_check.py)）：
   $$\bar V=\mathbb C^4,\quad R_T=\mathbb Ce_1,\quad
   A_Q=\begin{pmatrix}-2&-2&-2&0\\-1&0&0&2\\-1&2&-2&2\\-1&1&1&2\end{pmatrix},\quad
   E=\operatorname{span}\{(0,2,1,2)^{\mathsf T},(0,-2,-2,0)^{\mathsf T}\}.$$
   此时 $F=E\cap R_T=0$（故 $B(F)\subseteq W$ 自动），$D(W)\subseteq p(W)$ 也成立，
   但 $A_Q(E)\not\subseteq R_T+E$。
   原因：$D$ 只控制模 $S$ 的像，$S=q(A_Q(R_T))$ 的分量未必能用 $F$ 吸收。
   **精确条件仍是 $q(A_Q(E))\subseteq W$**；Kronecker 形式只能当必要条件的筛子。
   （注：$m=3,b=2$ 时 $W=Q$，条件退化，看不出差别；反例要 $m=4,b=2$。）

## 可控性的 $(S,E,\phi)$ 形式

把 836 的超平面判据翻译到参数化上。

> **命题 5.** $U=(S,E,\phi)$ 可控 $\iff$ 不存在余维一子空间 $E'\subset E$ 使
> $(S,E',\phi|_{E'})$ 相容，即 $A_T(S)\subseteq E'$ 且 $\bar A_T'\circ\phi|_{E'}=-\bar A_Q'|_{E'}$
> （带撇的量按 $E'$ 的商计算）。

**证明.** 836 的判据：$U$ 不可控 $\iff\exists U'$，$S\subseteq U'\subsetneq U$，$\dim U'=d'-1$，$U'$ 相容。
这样的 $U'$ 满足 $U'\cap T=S$（因 $S\subseteq U'\subseteq U$），故 $E'=\pi(U')\subset E$ 余维一，
且 $U'$ 的 $\phi'$ 只能是 $\phi|_{E'}$（两者都是 $U$ 内同一组提升的模 $S$ 类）。
相容性按命题 2 即得。反过来由 $(E',\phi|_{E'})$ 取 $U'=S\oplus\{\sigma(e)+t_e:e\in E'\}$ 即可。$\square$

**推论.** 可控性只依赖 $E$ 的余维一子空间旗与 $\phi$ 的限制；$S$ 只通过条件 $A_T(S)\subseteq E'$ 进入。

这就把外层问题进一步写成：

$$\exists (S,E,\phi):\ A_T(S)\subseteq E,\ \bar A_T\circ\phi=-\bar A_Q|_E,\ \text{且对每个余维一 }E'\subset E,\ (S,E',\phi|_{E'})\ \text{不相容}.$$

## 商不变约化：$A_Q(R_T)\subseteq R_T$ 强制 $E\subseteq R_T$

设 $A_Q(R_T)\subseteq R_T$，记 $F=E\cap R_T$、$Q_E=E/F$、$\rho:\bar V\to\bar V/R_T$，
$A_E=\rho A_Q\tau:Q_E\to Q_E$、$B_E=\rho A_Q|_F$。此时 $B_E=0$。

> **引理（E-层超平面的提升）.** 若 $Q'\subset Q_E$ 是余维一子空间且 $A_E(Q')\subseteq Q'$，
> 则 $H=\rho^{-1}(Q')\cap E$ 是固定 $S$ 的相容超平面（即 $A_T(S)\subseteq H$、$\Gamma(H)\subseteq H$）。

**证明.** 相容性给 $A_T(S)\subseteq E$，而 $A_T(S)\subseteq R_T$，故 $A_T(S)\subseteq F\subseteq H$。
对 $x\in H$：$\rho(\Gamma x)=\rho(A_Qx)$（因 $A_T$ 项落在 $R_T$），
而 $x=f+\tau(w)$（$f\in F,w\in Q'$）给出 $\rho(A_Qx)=B_E(f)+A_E(w)\in Q'$。
又 $\Gamma x\in E$（原 $U$ 相容），故 $\Gamma x\in\rho^{-1}(Q')\cap E=H$。$\square$

> **定理.** 若 $A_Q(R_T)\subseteq R_T$ 且 $E\not\subseteq R_T$，则 $U$ 不可控。
> 等价地：$U$ 可控 $\Rightarrow E\subseteq R_T$。
> **推论**：若 $b=d'-a>\tau=\dim R_T$，则这一层整层坏（THIN-FEAS = NO）。

**证明.** $Q_E\ne0$ 时 $A_E=\bar A|_{Q_E}$ 在复域上有左特征向量，给出 $A_E$-不变超平面 $Q'$；
由引理提升为相容 $H$，故 $U$ 不可控。$\square$

**当 $E\subseteq R_T$ 时**，给定 $A_T(S)\subseteq E$，至少存在一个满足 (A) 的 $\phi$。对已经给定的 $\phi$ 仍须检查 (A)。相容时可控性由 $(\Gamma,A_T|_S)$ 决定，其中 $\Gamma(e)=A_Q(e)+A_T(\tilde\phi(e))\in E$。换同一个 $\phi$ 的线性提升只改变一个像在 $A_T(S)$ 内的反馈项，故判据独立于该选择。
**例**（[verify_quotient_regime.py](../verify_quotient_regime.py)）：$k=4,T=\langle e_1,e_2\rangle$、$A_T(e_1)=e_3$、
$A_Q(e_3)=e_3,A_Q(e_4)=2e_4$，$S=\mathbb Ce_1$。
$E=\mathbb Ce_3\subseteq R_T$ 时 Kalman 秩 $1=b$（可控，good）；
$E=\bar V$（$\not\subseteq R_T$）时 Kalman 秩 $1<2$（不可控，bad）。

**反例与修正（2026-12-01）。** 取 $T=\langle t_1,t_2\rangle$、$\bar V=R_T=\langle e_1,e_2\rangle$，令 $A_Tt_i=e_i$、$A_Qe_1=e_2$、$A_Qe_2=0$。取实际算子 $Z''$ 的像全部落在所选补空间，满足这些分块。令 $S=\langle t_1\rangle$、$E=\langle e_1\rangle$、$\tilde\phi(e_1)=-t_2$。于是 $u=e_1-t_2$，$U=\langle t_1,u\rangle$。有 $\Gamma(e_1)=0$、$A_T(S)=E$，故可控，而 $A_Q(E)\nsubseteq E$。在 836 的可动行模型下还可以直接取 $H=(t_1;u;0)$、$H_A=(u;0;t_1)$。逐行的差 $H_{A,i}-Z''(H_i)$ 为 $(-t_2;0;t_1)\in T^3$。两行 $\lambda t_1-u,-t_1$ 对每个 $\lambda$ 都独立，所以这个纤维确实 good。[精确回归](../verify_kronecker_check.py)

商不变情形的可靠结论是 $b>\tau$ 时整层 NO，$b\le\tau$ 时在 $E\subseteq R_T$ 中使用 (A) 和 $(\Gamma,A_T|_S)$ 的 Kalman 条件。一般的提升改动即使像落在 $E$ 内，也可能越过 $A_T(S)$，因此反馈不变性只用于更换同一 $\phi$ 的提升。

## $R_T^\infty$ 三层分解（2026-11-30 审读，已核对）

> **记号约定**：本节的 $(K,H,\psi,\sigma)$ 是 $N$-**relative**（$N=R_T^\infty$）；
> 下节 $R_T$-relative 使用同名记号，两者不同，不要混用（详见下节开头的说明）。

设 $N=R_T^\infty=\sum_{j\ge0}A_Q^j(R_T)$（于是 $A_Q(N)\subseteq N$），$Q_\infty=\bar V/N$、$\widehat A$ 为诱导算子。
对 $E$ 记
$$K=E\cap N,\qquad H=\pi_\infty(E),\qquad \dim K+\dim H=b.$$
取截面 $\sigma:Q_\infty\to\bar V$，把 $E$ 写成图
$$E=K\oplus\{\sigma(h)+\tilde\psi(h):h\in H\},\qquad \psi:H\to N/K.$$

> **定理（精确三层分解）.** $A_Q(E)\subseteq R_T+E$ 当且仅当
> 1. **(I)** $A_Q(K)\subseteq R_T+K$；
> 2. **(II)** $\widehat A(H)\subseteq H$；
> 3. **(III)** $\mathscr L_{K,H}(\psi)=-\eta_\sigma$，
>    其中 $\mathscr L(\psi)=\alpha_K\psi-j_K\,\psi\,\widehat A|_H$，
>    $\alpha_K(n+K)=A_Qn+(R_T+K)$、$j_K:N/K\to N/(R_T+K)$ 为自然商、
>    $\eta_\sigma(h)=A_Q\sigma(h)-\sigma(\widehat Ah)\bmod R_T+K$。

**证明.** 先用模律 $(R_T+E)\cap N=R_T+(E\cap N)=R_T+K$。
对 $x=k+x_h$（$k\in K$、$x_h=\sigma(h)+\tilde\psi(h)$），$A_Qx=A_Qk+A_Qx_h$。
$A_Qk\in N$，故 $A_Qk\in R_T+E\iff A_Qk\in R_T+K$，即 (I)。
$A_Qx_h\in R_T+E$ 要求 $\pi_\infty(A_Qx_h)=\widehat A(h)\in H$，即 (II)；
在 (II) 下 $A_Qx_h-x_{\widehat Ah}\in N$，于是 $A_Qx_h\in R_T+E\iff$ 该差 $\in R_T+K$，即 (III)。$\square$

**推论 1（粗替换只是必要条件）.** $A_Q(E)\subseteq R_T+E\Rightarrow A_Q(E)\subseteq N+E$，反之不成立。
反例（[verify_rinf_counterexample.py](../verify_rinf_counterexample.py)）：$\bar V=\mathbb C^5$、$R_T=\mathbb Ce_1$、
$A_Qe_1=e_2$、$A_Qe_3=e_4$，其余 $0$；$N=\langle e_1,e_2\rangle$、$E=\langle e_1,e_3,e_4\rangle$：
$A_Q(E)\subseteq N+E$ 且商条件成立，但 $e_2\notin R_T+E$。

**推论 2（饱和分层）.** 若 $R_T+K=N$，则 (I)、(III) 自动成立，相容性**精确等价于** (II) $\widehat A(H)\subseteq H$。
此时又回到商空间不变子空间问题，而 $R_T$ 本身不必不变。
必要条件：存在饱和 $E$ 需 $b\ge\dim N-\dim R_T+c$（$c$ 为交维数下界 $a-t+\tau$ 与 $0$ 的较大者）。
若 $N=\bar V$，则 $H=0$、无降维——这是本方法的边界。

**意义**：$R_T^\infty$ 不是 $R_T$ 的替代品，而是一个**精确的三层坐标**：内部 $K$、商空间 $H$、线性提升 $\psi$。
真正的非线性只剩 $K$、$H$ 两个 Grassmannian 参数；固定它们后是线性方程。

## 定理：good $\Rightarrow$ $E\subseteq R_T^\infty$（新强制约束）

记 $N=R_T^\infty$、$n=\dim N$。对 $U=(S,E,\phi)$，836 的可控性对是
$$\Gamma=A_U:E\to E,\qquad B=A_T|_S:S\to E,\qquad B(S)=A_T(S)\subseteq R_T\subseteq N,$$
注意 $\Gamma$ 只在 $E$ 上有定义，所以不能直接写 $\Gamma(N)$；正确的陈述是
$$\Gamma(e)-A_Q(e)=A_T(\tilde\phi(e))\in R_T,\qquad \Gamma(E\cap N)\subseteq E\cap N$$
（$e\in E\cap N$ 时 $A_Q(e)\in N$、$A_T(\cdot)\in R_T\subseteq N$，且 $\Gamma(e)\in E$）。

> **定理.** 若 $U$ 的纤维可行（即 $(\Gamma,B)$ 可控且 $q>d'$），则
> $$E=\pi(U)\subseteq N.$$
> 故若 $b=d'-a>\dim N$，整个薄层坏（THIN-FEAS = NO）。

**证明.** 可达子空间
$$\mathcal R=\sum_{j\ge0}\Gamma^jB(S)\subseteq E\cap N$$
（$B(S)\subseteq E\cap N$、$\Gamma(E\cap N)\subseteq E\cap N$ 归纳）。可控性要求 $\mathcal R=E$，故 $E\subseteq N$。$\square$

> **Lean 验证（抽象形式）**：[FeasibilityReachability.lean](../FeasibilityReachability.lean) 的
> `good_implies_le`（子空间形式）与 `good_implies_le_of_invariant`（一般线性映射形式）：
> 若 $N$ 是 $A_Q$-不变、$R_T\le N$、$\Gamma e-A_Qe\in R_T$、$B(S)\subseteq R_T$，
> 且每个含 $B(S)$ 的 $\Gamma$-不变子空间都是整个 $E$，则 $E\le N$。
> `lake build MyProof` exit 0，公理仅 `propext, Quot.sound`。
> 注意：这里用"最小不变子空间 = ⊤"作为可控性的形式化定义，未在 Lean 中构造 $R_T^\infty$ 本身。

**推论.**
- $b>n$ ⇒ 整层 NO（参数无关）；
- $b=n$ ⇒ $E=N$：$E$ 方向的 Grassmannian 搜索消失；
- $b<n$ ⇒ $E\in\mathrm{Gr}(b,N)$，且须"受控不变"：$A_Q(E)\subseteq E+R_T$；
- 统一了旧 no-go：$T$-不变时 $N=0$；$A_Q(R_T)\subseteq R_T$ 时 $N=R_T$，回到"$b>\tau$ ⇒ NO"。

**$b=n$ 的正向判据.** 若 $b=n$、$r\ge c$（饱和层存在性 $b\ge n-r+c$ 在 $b=n$ 时化为 $r\ge c$；
相容自动，见饱和层），且存在 $S\subseteq T$ 使 $A_T(S)=R_T$，
则 $E=N$ 的候选在 $q>d'$ 时 good：$(\Gamma|_N,A_T|_S)$ 的可达子空间正是 $N=\sum_jA_Q^jR_T$，而反馈不改变可控性。
（"反馈不改变可达子空间"已 Lean 化：[Feedback.lean](../Feedback.lean) 的 `reachable_eq`。）

**但要保留的边界**：$E\subseteq N$ 只是把 $E$ 的搜索降维；$S$、$\phi$、相容方程与 Kalman 秩仍然是独立条件。
所以外层仍是一个"受约束的 Grassmannian 问题"（底 $(S,E)$ + 仿射 $\phi$ 纤维 + 开条件 Kalman 满秩），
不是纯粹的线性系统。$N=\bar V$ 时更是没有任何维数下降，只剩受控不变性与提升方程。

**例**（[verify_E_in_N.py](../verify_E_in_N.py)）：$\bar V=\mathbb C^3$、$R_T=\mathbb Cf_1$、$A_Qf_1=f_2$，
$N=\operatorname{span}\{f_1,f_2\}$（$n=2$）；$b=3$ 时 Kalman 秩 $2<3$，与定理一致。

## $R_T$-相对参数化（2026-11-30 审读提出，已核对）

> **记号约定**：本节的 $(K,H,\psi,\sigma)$ 是 $R_T$-**relative**
> （$K=E\cap R_T$、$H=\rho(E)\subseteq N/R_T$）；上一节的是 $N$-relative
> （$K_N=E\cap N$、$H_N=E\bmod N$）。两套分解不要混用；本节公式中的 $C_R,D_R,\sigma_R$ 均指 $R_T$-relative。
> 建议论文中写全为 $(K_R,H_R,\psi_R,\sigma_R)$ 与 $(K_N,H_N,\psi_N,\sigma_N)$。

在 good locus $E\subseteq N$ 里，用 $R_T$（而不是 $N$）做下一层分解，可以保留内部信息而不退回 Kronecker。
设 $K=E\cap R_T$、$Q=N/R_T$、$\rho:N\to Q$、$H=\rho(E)$。取截面 $\sigma:Q\to N$，写
$$E=K\oplus\{\sigma(h)+\tilde\psi(h):h\in H\},\qquad \psi:H\to R_T/K.$$
定义
$$C_R=\rho A_Q|_{R_T}:R_T\to Q,\qquad D_R=\rho A_Q\sigma:Q\to Q.$$

> **命题（精确）.** 在上述记号下，
> $$A_Q(E)\subseteq R_T+E\iff C_R(K)\subseteq H\ \text{且}\ \bar C_{R,H}\circ\psi=-\bar D_{R,H}|_H,$$
> 其中 $\bar C_{R,H}:R_T/K\to Q/H$ 由 $C_R$ 诱导（前提是 $C_R(K)\subseteq H$），$\bar D_{R,H}:H\to Q/H$ 是 $D_R|_H$ 的商。

**证明.** 对 $e=k+\sigma(h)+\tilde\psi(h)$，
$$\rho(A_Qe)=C_R(k)+D_R(h)+C_R(\psi(h)).$$
$A_Qe\in R_T+E\iff\rho(A_Qe)\in H$。对 $h=0$ 的所有 $k\in K$ 要求 $C_R(K)\subseteq H$；
在此前提下上式 $\in H$ 等价于 $\bar C_{R,H}(\psi(h))=-\bar D_{R,H}(h)$。$\square$

> **商形式已 Lean 化**：[RelativeChart.lean](../RelativeChart.lean) 的 `map_le_sup_iff`
> 证明 $T(E)\subseteq R+E\iff\forall e\in E,\ \rho_R(Te)\in E.\mathrm{map}\,\rho_R$，
> 即上面"$A_Qe\in R_T+E\iff\rho(A_Qe)\in H$"这一步；
> 图分解与 $\psi$ 方程仍是纸面。

> **图分解的逐步核对（2026-12-01）**：
> 1. 对 $e\in E$，令 $h=\rho(e)\in H$；取 $e_h\in E$ 使 $\rho(e_h)=h$（$H=\rho(E)$ 的定义）。则
>    $r_h:=e_h-\sigma(h)\in\ker\rho=R_T$，且 $e-e_h\in E\cap R_T=K$。于是
>    $e=(e-e_h)+\sigma(h)+r_h$，即 $E=K+\{\sigma(h)+\tilde\psi(h)\}$；
>    （第 1 步逐点形式已 Lean 化：[RelativeChart](../RelativeChart.lean) 的 `decompose`；
>    核等式为 `ker_restrict_mkQ`。）
> 2. 换一个提升 $e_h'$ 只差 $K$，故 $\tilde\psi(h)\bmod K$ 与提升无关，$\psi:H\to R_T/K$ 良定义
>    （但依赖 $\sigma$，这正是"截面变换引理"要处理的对象）；
> 3. 取 $e=k+\sigma(h)+\tilde\psi(h)$，则 $\rho(A_Qe)=C_R(k)+D_R(h)+C_R(\tilde\psi(h))$；
>    这里 $C_R(\tilde\psi(h))$ 需要 $\tilde\psi$ 的代表，换代表差一个 $K$ 元素，
>    仅当 $C_R(K)\subseteq H$ 时它在 $Q/H$ 中良定义——这与命题的第一条条件正好一致。
> 因此命题的陈述与证明在纸面上是闭合的；Lean 覆盖第 0 步（商形式）与第 1 步的逐点分解。

**截面变换。** 令 $\sigma'=\sigma+\iota\eta$，其中 $\eta:Q\to R_T$，$\iota$ 是包含。相同的 $E$ 对应 $\psi'=\psi-(\eta|_H\bmod K)$，而 $D_R'=D_R+C_R\eta$。因此 $\bar C_{R,H}\psi'+\bar D'_{R,H}=\bar C_{R,H}\psi+\bar D_{R,H}$。条件与截面选择无关。

**推论.** 固定 $K,H$ 后，$\psi$ 的方程是线性的：可解性为 $\bar D_{R,H}(H)\subseteq\operatorname{im}\bar C_{R,H}$，
解空间是 $\operatorname{Hom}(H,\ker\bar C_{R,H})$ 的仿射平移，维数
$$\boxed{\ \dim H\cdot\dim\ker\bar C_{R,H}\ }$$
（不是 $\dim\ker\bar C_{R,H}$——$\psi$ 取遍 $\operatorname{Hom}(H,R_T/K)$，每个自由方向都要乘 $\dim H$）。
与前面的必要条件相比，精确性来自保留 $\psi$ 及其提升方程。限制到 $N$ 可以缩小参数空间，但即便 $N=\bar V$，保留 $\psi$ 的方程也仍是精确的。

> **Lean 验证**：[LinearLift.lean](../LinearLift.lean) 的 `exists_psi_iff`（可解性 $\iff$ 像包含）、
> `ker_postcomp_equiv`（核 $\cong\operatorname{Hom}(H,\ker C)$）与
> `finrank_ker_postcomp`（$\operatorname{finrank}=\dim H\cdot\dim\ker C$）；
> 精确核对脚本 [verify_linear_lift_dim.py](../verify_linear_lift_dim.py) 在 1607 个实例上确认同一公式。

**核对**：[verify_rel_RT.py](../verify_rel_RT.py)：$N=\mathbb C^3,R_T=\mathbb Ce_1,A_Q=J_3,b=2$ 的 195 个随机 $E$ 上，
两边（原条件 vs $C_R(K)\subseteq H$ 加提升方程）完全一致（[初步验证]，样本级；命题本身是纸面证明）。

## 饱和层的完整结构（2026-11-30 审读，已核对）

设 $N=R_T^\infty$、$n=\dim N$、$r=\dim R_T$、$m=\dim\bar V$、$c$ 为交维数下界。

**关键观察**：饱和条件 $R_T+K=N$ 使
$$A_Q(K)\subseteq A_Q(N)\subseteq N=R_T+K,$$
故 (I) 自动成立；于是 (III) 也自动，相容性**精确等价于** (II) $\widehat A(H)\subseteq H$。

**维数.** 令 $d=\dim(K\cap R_T)$、$k=\dim K$、$h=\dim H$。由 $R_T+K=N$ 得 $k=n-r+d$、$h=b-k=b-n+r-d$。
允许的 $d$ 是
$$d\in\bigl[\max(c,\ b+r-m,\ 0),\ \min(r,\ b-n+r)\bigr],$$
于是
$$\boxed{\mathcal E_{\mathrm{sat}}\ne\varnothing\iff n-r+c\le b\le m.}$$
这里 $0\le c\le r$ 是合法的交维下界。若 $b$ 已经是合法的 Grassmannian 维数，上界 $b\le m$ 自动成立。充分性可取 $d=\max(c,b+r-m)$，再取 $\widehat A$ 的一个 $h=b-n+r-d$ 维不变子空间。在 good 的必要条件 $E\subseteq N$ 下，须额外有 $b\le n$，此时 $H=0$、$d=b+r-n$，所以区间变为 $n-r+c\le b\le n$。这两个区间都只判相容性。

**参数化.** 取 $N=R_T\oplus L$（$\dim L=n-r$）。$K$ 写成
$$K=F+\operatorname{graph}\theta,\qquad F\in\mathrm{Gr}(d,R_T),\ \theta:L\to R_T/F,$$
是 $\mathrm{Gr}(d,R_T)$ 上的向量丛（秩 $(n-r)(r-d)$，$\dim\mathcal K_d=k(r-d)$）。
$H\in\operatorname{Inv}_h(\widehat A)$，$\psi\in\operatorname{Hom}(H,N/K)$ 自由（维数 $h(r-d)$）。
故对 $\operatorname{Inv}_h(\widehat A)$ 的分支 $C$，
$$\boxed{\dim\mathcal E_{\mathrm{sat},d}(C)=b(r-d)+\dim C.}$$

> **精确核对**：[verify_saturated_dim.py](../verify_saturated_dim.py) 在 $(n,r,d,h)$ 的 57 个组合 × 3 实例上，
> 用显式矩阵秩独立算出 $k=d+(n-r)$、$\dim(R/F)$、$\dim\mathrm{Hom}(L,R/F)=(n-r)(r-d)$、
> $\dim\mathrm{Hom}(H,N/K)=h(r-d)$，并断言总维数 $(r-d)(d+n-r+h)=b(r-d)$；
> 9090 条断言全过，7 个负对照按预期计数生效。注意 $(r-d)$ 与 $(n-k)$ 在 $k=n-r+d$ 时是恒等式，
> 所以有区分力的是"$k$ 取错"的版本（脚本 N4）。这是 `[精确验证 171/171]`，不是证明。
>
> **存在判据核对**：[verify_saturated_criterion.py](../verify_saturated_criterion.py) 在 245 个
> $(n,r,b,c)$ 组合、980 个随机实例、78965 条断言上验证
> $\dim(R+E)=r+b-\dim(E\cap R)$、$R+E=N\iff d=b+r-n$、以及
> "存在饱和 $E$ 且 $d\ge c$ $\iff b\ge n-r+c\wedge b\le n$"（105 个真组合均显式构造 $E=F\oplus L$ 验证）。
> 5 个负对照（漏 $c$、多 1、$d$ 偏 1、漏 $b\le n$、漏饱和）按预测计数失败；另对 $\mathbb F_p$ 上 80 个组合
> 穷举全部 $b$ 维子空间（32896 对）无反例。`[精确验证]` + `[初步验证 245/245 组合]`，不是证明。
>
> **区间注记**：$m=\dim\bar V=n$ 时允许区间 $[\max(c,b+r-n,0),\min(r,b-n+r)]$ 在非空时**退化为单点**
> $\{b+r-n\}$——饱和把 $d$ 唯一确定；$m>n$ 时才是真区间（此时下界 $b+r-m$ 才起作用）。

**边界**：$b<n-r+c$ 时饱和层为空，所有可行 $E$ 都只能落在非饱和层——那里才需要 (I)+(III)。

> **注意区分**：这一节算的是**相容性**（$E$-locus）的结构；good/bad 还要叠加固定 $U$ 的可控性判据（836），两者不能混为一谈。

## 秩分层（下一步的载体）

由命题 4，$\mathcal E_a$ 上的自然分层参数是
$$\rho(E)=\tau-\dim(R_T\cap E)\in\{0,\dots,\tau\},\qquad d_E=\dim T_E=t-\tau+\dim(R_T\cap E).$$
在每个 $\rho$-层（即 $\dim(R_T\cap E)$ 固定）上：

- $\mathcal E_a$ 由 $A_Q(E)\subseteq R_T+E$（**不是闭条件**，见上）与 Schubert 条件 $\dim(R_T\cap E)\ge a-t+\tau$ 切出；
- $\mathcal C_a$ 的纤维维数固定为 $a(d_E-a)+b(t-a-\rho)$。

需要回答的两个问题：

1. $\overline{\mathcal E_a}$ 的分支数是否被 $k,t,a,b$ 的多项式界住？
   （$R_T=0$ 时已经是 $\binom{k-t}{b}$，但那类数据被整层坏定理排除，见 836；$R_T\ne0$ 时见上两条审读结论。）
2. 每个分支是否有理参数化（或至少可计算的一般点）？

**若 $A_Q(R_T)\subseteq R_T$**：由上面的定理，$b>\tau$ 时不必分层——整层直接 NO；
$b\le\tau$ 时只需在 $R_T$ 内搜索 $E$，并用相容性及提升后的可控性判据。

**若 $N\ne R_T$**：饱和层已完全解决（$b\ge n-r+c$ 时非空，结构见上）；
$b<n-r+c$ 时饱和层为空，全部可行 $E$ 都落在非饱和层——那里才需要 (I)+(III) 与 Sylvester 方程，
是外层真正剩下的部分。

## 验证

[verify_parametrization.py](../verify_parametrization.py)：固定 $k=5,t=2,a=1,b=2$、$S=\mathbb Ce_1$、$E=\operatorname{span}\{f_1,f_2\}$，
对 15 个随机整数 $Z''$ 核对：

- 由 $(S,E,\phi)$ 构造的 $U$ 满足 $\dim U=3$、$\dim(U\cap T)=1$、$\dim\pi(U)=2$；
- "$(A_T(S)\subseteq E)\wedge(A)$"与直接计算 $UZ''\subseteq U+T$ 完全一致；
- 纤维维数公式 $b(t-a-\rho)$ 的数值。

覆盖范围仅此一组 $(S,E)$ 与 15 个 $Z''$；命题本身是纸面证明。

[verify_E_locus.py](../verify_E_locus.py)：对 20 组随机 $(Z'',E)$ 核对
$\dim T_E=t-\tau+\dim(R_T\cap E)$ 与 $\rho(E)=\dim(R_T+E)-b$ 两个公式。

[verify_quotient_regime.py](../verify_quotient_regime.py)：$A_Q(R_T)\subseteq R_T$ 的小例子，
$E\subseteq R_T$ 时 Kalman 秩满（可控），$E\not\subseteq R_T$ 时秩亏（不可控）；
并对 $E=\mathbb Ce_3$、$q=3>d'=2$ 的实例算出纤维 gcd $=1$（good）——与推论一致。

[verify_rinf_counterexample.py](../verify_rinf_counterexample.py)：$R_T^\infty$ 粗替换的反例
（$A_Q(E)\subseteq N+E$ 但 $A_Q(E)\not\subseteq R_T+E$）。

[verify_E_in_N.py](../verify_E_in_N.py)：$b=3>\dim N=2$ 的实例 Kalman 秩 $2<3$（不可控），与"good $\Rightarrow E\subseteq N$"一致。

[verify_rel_RT.py](../verify_rel_RT.py)：$N=\mathbb C^3,R_T=\mathbb Ce_1,A_Q=J_3,b=2$ 的 288 个随机 $E$ 上，
"$A_Q(E)\subseteq R_T+E$"与"$C_R(K)\subseteq H$ + 提升方程"完全一致（[初步验证]）。

[verify_linear_lift_dim.py](../verify_linear_lift_dim.py)：对 $(h,r,q)\in\{1..4\}^3$ 的 1607 个整数实例精确核对
$\psi$ 方程的可解性与维数：可解 $\iff\operatorname{im}D\subseteq\operatorname{im}C$，可解时
$\dim=\dim H\cdot\dim\ker C$（**不是** $\dim\ker C$；453 个可解实例上两式不同，负对照可被篡改打挂）。
覆盖 $C=0$、$C=I$、单射 $C$、秩一 $C$ 等边界；sympy 与独立 `Fraction` RREF 双引擎交叉。
1607 例全部通过（[精确验证] 单实例 / [初步验证] 整族抽样，**非证明**；证明仍是上面的纸面论证）。

## 最终结论

$$\boxed{\ \mathcal C_a\ \text{是}\ \mathcal E_a\ \text{上的族：每个 }E\text{ 的纤维不可约，维数 }a(\dim T_E-a)+b(t-a-\rho(E)).\ }$$
外层几何集中在
$$\mathcal E_a=\{E\in\mathrm{Gr}(b,\bar V):\dim(R_T\cap E)\ge a-t+\tau,\ A_Q(E)\subseteq R_T+E\},$$
一个**构造集**（一般不是闭集）；**（猜想，未证）** 其闭包由最小交维层 $\mathcal E_{a,d_{\min}}$ 控制。
$S$ 与 $\phi$ 只是可计算维数的纤维。

**商不变情形（$A_Q(R_T)\subseteq R_T$）**：还有更强的结论——
$$U\ \text{可控}\ \Longrightarrow\ E\subseteq R_T;$$
因此 $b>\tau$ 时整层坏，$b\le\tau$ 时在 $E\subseteq R_T$ 内仍须检查相容性与提升后的可控性。

**饱和层（$N=R_T^\infty$）**：$b\ge n-r+c$ 时非空，结构为
$\mathcal K_d\times\operatorname{Inv}_h(\widehat A)$ 上的向量丛，维数 $b(r-d)+\dim C$；
相容性在那里精确退化为 $\widehat A(H)\subseteq H$。$b<n-r+c$ 时饱和层为空，剩下非饱和层。

**新强制约束（good $\Rightarrow E\subseteq N$）**：可达子空间总在 $N=R_T^\infty$ 内，
故 $b>\dim N$ 时整层 NO。这把外层进一步压到 $E\subseteq N$（维数 $n$）的子问题。

## 放弃原因

不适用（正面结构定理，第一步）。

## 残留价值

- 把外层从"Grassmannian 非线性约束"降为"一个 Grassmannian 的构造集 $\mathcal E_a$ + 可计算纤维"；
- 统一解释了 818（$Z''=0$ 不可约）与 836（$T$-不变时的 $\binom{k-t}{b}$ 分支）；
- 商不变约化下给出参数无关的强制约束 $E\subseteq R_T$（以及 $b>\tau$ 的整层 no-go）；
- 饱和层给出完整的存在性判据、参数化与维数公式；剩余只余非饱和层的 (I)+(III)；
- 新约束 good $\Rightarrow E\subseteq R_T^\infty$，把外层压到 $N$ 上（$b>\dim N$ 即整层 NO）。

## 相关文件

- [836](836_outer_ca_ba_zneq0.md)（分量与 no-go）、[818](818_Z0_irreducible.md)（$Z''=0$）、[805](805_thin_generic_point_gap.md)（分支一般点）；
- [verify_parametrization.py](../verify_parametrization.py)、[verify_E_locus.py](../verify_E_locus.py)、
  [verify_quotient_regime.py](../verify_quotient_regime.py)、[verify_rinf_counterexample.py](../verify_rinf_counterexample.py)、
  [verify_E_in_N.py](../verify_E_in_N.py)、[verify_rel_RT.py](../verify_rel_RT.py)；
- [THIN_STRATUM_SUMMARY.md](../THIN_STRATUM_SUMMARY.md)。
