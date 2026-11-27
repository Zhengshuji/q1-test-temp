import io
p = 'proof/B.17/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 与 $P_K$ 的系数级比较（专家第六轮 §3 的第一步）

专家的意见：不要假定两支铅笔等价，先写**系数对**并检验是否存在**常数 intertwining 图**。

### 1. 定义（全部显式）

* $X:=\mathbb C^n$（环境空间）；
* $\mathcal Z:=\ker[C;\mathcal L]$；$S:=V\cap\mathcal Z$，其中 $V:=\operatorname{row}[\mathcal L;C]^{\mathsf T}$；
* $J_{\mathcal Z}:X\to X/\mathcal Z$ 为商映射，$T_{\mathcal Z}:=A(\cdot)+\mathcal Z$，$N_{\mathcal Z}(\lambda):=T_{\mathcal Z}-\lambda J_{\mathcal Z}$；
* $\overline N_{\mathcal Z}(\lambda):V/S\to X/\mathcal Z$ 为 $N_{\mathcal Z}(\lambda)$ 在 $V/S$ 上的诱导映射；
* 坐标形式（B.17 第 3 条）：取 $V'$ 为 $S$ 在 $V$ 中的补、$P_{\mathcal Z}$ 满足 $\ker P_{\mathcal Z}=\mathcal Z$，则
$$\overline N_{\mathcal Z}(\lambda)\ \widehat=\ P_{\mathcal Z}(A-\lambda I)V'\qquad\bigl((n-d)\times\rho_W\bigr).$$

**系数对**（写成 $N_0+\lambda N_1$）：
$$N_0=P_{\mathcal Z}A V',\qquad N_1=-P_{\mathcal Z}V' .$$

另一支铅笔（B.24，域 $W_K=\mathcal LK$）：$P_K(\lambda)=\lambda\iota_K-\Phi_K$，故
$$P_0=-\Phi_K,\qquad P_1=\iota_K .$$

### 2. intertwining 图（专家 §3.1）

要找**常数**线性映射 $a:V/S\to W_K$、$b:X/\mathcal Z\to\mathbb C^q$ 使
$$b\,\overline N_{\mathcal Z}(\lambda)=P_K(\lambda)\,a\qquad\forall\lambda .$$
因两支都是 $\lambda$ 的一次式，等价于**两条常数恒等式**：
$$b\,N_1=P_1\,a=\iota_K a,\qquad b\,N_0=P_0\,a=-\Phi_K a .$$

**一个自然候选**：$b:=\bar{\mathcal L}$，即 $\mathcal L$ 在 $\mathbb C^n/\mathcal Z$ 上诱导的映射——良定义因为
$\mathcal Z=\ker[C;\mathcal L]\subseteq\ker\mathcal L$，故 $\bar{\mathcal L}$ 存在且 $\bar{\mathcal L}N_1=-\bar{\mathcal L}P_{\mathcal Z}V'$。

### 3. 要解的常数线性系统（下一步）

把 $a$（$\rho_W\times\omega$ 个未知量）与 $b$（$\dim(X/\mathcal Z)\times q$ 个未知量）并成一个大未知向量，
两条恒等式给出 $q\rho_W$ 个标量方程（每条 $\rho_W$ 列、$q$ 行）。于是：

* **有解** ⟹ 存在常数 intertwining（此时再谈有限初等因子相等的充分条件，专家 §3.2 的三档：严格等价 > 有限初等因子同 > 无）；
* **无解** ⟹ 专家 §3.3 的第 4 步：找出两支铅笔在定义域/值域上**多出的方向**，看它们是否只贡献奇异块或无穷因子。

**限定**：即使 intertwining 存在，也**不能**直接推出"有限初等因子相同"（专家明确）；需要核与余核的额外信息。

### 4. 现状

本节的**定义与系数对已钉死**；线性系统的求解与结论**尚未做**（要写一个带校验的探针：
先用 `consistency_checks` 生成可容许实例，再解上述系统）。在此之前不声称两支铅笔等价。
'''
if '与 $P_K$ 的系数级比较' not in s:
    k = s.find('## 纸面证明')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.17 已加系数级比较一节')
