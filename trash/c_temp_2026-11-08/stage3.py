import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## Stage 3：与企业级候选问题的对照 + 一个结构性的**二分**结论

### 1. 我们的问题的规范形状

由 Stage 1 定稿：
$$\mathrm{FEAS}(q)\iff\exists\omega\ \exists S\ \exists R:\ R\in U_S,\ (5a),\ 
\gcd\bigl\{\omega\text{ 阶子式 of }\lambda H(R)-H_A(R)\bigr\}\in\mathbb C^\times ,$$
其中 $H(R)=\mathcal L(R)N_K$、$H_A(R)=\mathcal L(R)AN_K$ ——**两个矩阵共享同一个 $\mathcal L(R)$**，且都**线性**依赖 $R$。

### 2. 与三个候选问题的关系

| 候选问题 | 包含关系 | 说明 |
|---|---|---|
| **(A) 仿射铅笔零排除**（∃ 参数使 pencil 处处满列秩）| 我们 $\subset$ (A) **真子类** | (A) 允许 $H,H_A$ 独立仿射；(A) 可写成 $\lambda H-H_A$ 的一般仿射对。我们的额外结构：$H_A=\mathcal L AN_K$、$H=\mathcal L N_K$（同一 $\mathcal L$，右侧固定乘子 $N_K$、$AN_K$）。**未见**把一般 (A) 归约到我们的途径 |
| **(B) 多项式矩阵左互质补全** | 我们 $\subset$ (B) 真子类 | (B) 的矩阵可任意次数；我们是**一次**铅笔，且自由项以线性方式进入系数对 |
| **(C) 参数化行列式簇的非空性** | 判据可化为 (C) | "子式有公共根"= 某个**消元理想**的零点集；见下面第 3 条 |

### 3. 结构性二分（**本轮的主要新结论**）

**观察**："全部 $\omega$ 阶子式有公共复根"是一个**闭**条件——它由消元理想 $I\cap\mathbb C[R]$ 刻画
（$I=\langle p_1,\dots,p_N\rangle\subseteq\mathbb C[R,\lambda]$ 消去 $\lambda$）。故在固定层与图卡上：

$$\text{坏集}\ \mathcal B_S:=\{R\in U_S:\ \text{子式有公共根}\}\ \text{是闭集(相对}\ U_S\text{)};\qquad
\text{可行集}=U_S\setminus\mathcal B_S\ \text{是开集}.$$

于是对每个（不可约的）层与图卡只有两种可能：

$$\boxed{\ \mathcal B_S=U_S\ (\text{该卡全不可行})\quad\text{或}\quad \mathcal B_S\subsetneq U_S\ (\text{可行集是开稠密集})\ }$$

即**没有"部分可行"的中间情形**：可行要么空、要么开稠密。

**这与 Stage 2 的两个观察完全一致**：可行实例的可行集 $=\{r_3=0\}\setminus\{r_4=0\}$ 是开稠密 ✓；
上一批 12 组"全不可行"正是 $\mathcal B_S=U_S$ 的情形 ✓。

**对 $q1$ 的含义**（这是关键）
$$\text{"该卡可行"}\iff \mathcal B_S\subsetneq U_S\iff \text{消元理想 } I\cap\mathbb C[R]\ \text{不是整个坐标环（且在 }U_S\text{ 上非饱和）},$$
即一个**理想论**问题（理想是否为真/是否饱和），而**不是**数值搜索问题。这解释了为什么
* 采样/随机 $R$ 找到可行点就足以**证明可行**（开稠密！）；
* 找不到永远不能证明不可行（需要理想论）。

### 4. 于是 $q1$ 的形状可以精确写成

$$q_{\min}=\min\{q:\ \exists\omega<\min(q,k),\ \exists S:\ \mathcal B_S^{(q)}\subsetneq U_S^{(q)}\},$$

即"**最小使某族的消元理想为真的阶**"。这是**参数化消元 + 层选择**的问题；
它的难度来源不再是谱条件本身（已完全消解为 gcd），而是

* 消元理想的计算/判定（Gröbner 基的最坏复杂度是指数），
* 层与图卡的**组合选择**（$\sum_\omega\binom{k}{\omega}\binom{q}{\omega}$ 个卡）。

### 5. 限定

* "可行 = 开稠密"只在**不可约层**上成立；层与图卡都是构造集，可能有多个不可约分支，须逐个讨论；
* $\mathcal B_S$ 的"闭"是相对 $U_S$（$U_S$ 本身是开集）；带分母的写法要小心；
* 上述二分**不**给出算法，也**不**给出硬度——它只说明问题的**类型**（理想论，而非可行性搜索）。
'''
if 'Stage 3：与企业级候选问题的对照' not in s:
    k = s.find('## Stage 1：层上图卡化的')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已加 Stage 3')
