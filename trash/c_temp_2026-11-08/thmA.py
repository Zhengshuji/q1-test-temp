import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 定理 A（逐分量二分，专家 Workstream A）：由闭性 + 不可约性直接得到

**陈述**：设 $X\subseteq\mathbb C^{(q-r)\times n}$ 是**不可约**的局部闭子集，且 $X$ 含于秩 $\omega$ 的 $(5a)$-可容许轨迹
（即每点满足 $\operatorname{rank}H=\omega$ 与 $\ker H\subseteq\ker H_A$）。则
$$\text{要么 } X\subseteq\mathcal B\ (\text{全坏}),\qquad\text{要么 } X\setminus\mathcal B\ \text{在 } X\ \text{中非空 Zariski 开稠密}.$$
且两案由 $\mathbb C(X)$ 上 $\gcd_\lambda\{\omega\text{-子式}\}$ 是否为常数判定。

**证明**（三步）

1. $\mathcal B$ 在 $X$ 中 Zariski 闭——直接引用**闭性定理**（专家第五轮核验：齐次化到 $\mathbb P^1$、$[1:0]$ 处由
   $\operatorname{rank}H=\omega$ 排除、$X\times\mathbb P^1$ 上投影真 ⟹ 投影像闭）。
2. 若 $\mathcal B\ne X$：$X\setminus\mathcal B$ 非空开；$X$ 不可约 ⟹ 非空开集在 $X$ 中**稠密** ✓
3. 若 $\mathcal B=X$：全坏 ✓。两案的判定：$\mathcal B=X\iff X$ 的一般点在 $\mathcal B$
   $\iff$ 在 $\mathbb C(X)$ 上存在 $\lambda$ 使全部 $\omega$-子式为零 $\iff$ 该 gcd 非常数（代数闭域上公共根判据）✓

**推论（$k=\omega$ 定理是它的特例）**：$k=\omega$ 时 $(5a)$ 自动成立，可取 $X=\{\operatorname{rank}H=k\}$（非空开、$V$ 不可约 ⟹ 不可约）⟹
即得上节的定理 ✓

**这说明剩下的困难在哪**：谱判定（第 3 步）与闭性（第 1 步）都已具备；
真正的未知是**可容许轨迹的不可约分量如何描述**——分量描述不出，就不能把"逐分量二分"落实为算法。
这正是专家 §8 Workstream C 指出的 $k>\omega$ 困难所在。

---

## 命题（$k-\omega=1$ 的结构）：该层上 $d=1$，且 $(5b)$ 化为固定矩阵的谱条件

设 $k=\omega+1$。在秩 $\omega$ 层上：

1. $\dim\ker H=k-\omega=1$，记 $\ell=\ker H$（$K$ 中一条线）；
2. 由 $D=K\cap\ker\mathcal L=\ker(\mathcal L|_K)=\ker H$ 得 $d=\dim D=1$——**$d$ 被完全钉住**（与 $\omega=k$ 时 $d=0$ 相对）；
3. $(5a)\iff H_A=ZH$ 对某个 $Z$（在 $\operatorname{im}H$ 上定义、任意延拓到 $\mathbb C^q$）✓（L7，专家核验）
4. $(5b)\iff$ 对一切有限 $\lambda$：$\operatorname{rank}\bigl((\lambda I-Z)H\bigr)=\omega$
   $\iff\exists 0\ne y\in\operatorname{im}H$ 使 $Zy=\lambda y$ **不**发生
   $\iff$ **$Z$ 在 $\operatorname{im}H$ 中没有不变线** ✓

于是 $k-\omega=1$ 的可行性问题是：
$$\boxed{\exists\ \text{可达对 } (H,H_A)\ \text{使 } Z\ \text{在 } \operatorname{im}H=\operatorname{im}H\ (\dim\omega)\ \text{上无特征向量}}$$
而 $\operatorname{im}H\cong K/\ell$（$\ell=\ker H$），故等价地：**$Z$ 诱导的映射在 $K/\ell$ 上无特征值**。

**与 $k=\omega$ 的对比**：$k=\omega$ 时 $\operatorname{im}H=K$ 固定、$Z$ 可取遍一个大族 ⟹ 谱条件"易满足"；
$k-\omega=1$ 时 $\operatorname{im}H\cong K/\ell$ **随 $R$ 变**，且 $Z$ 与 $\ell$ 耦合 ⟹ 这是真正的新困难。

**状态**：定理 A **已证**（三步，依赖专家核验过的闭性定理）；$k-\omega=1$ 的结构命题**已证**（四条，依赖 L7 与 $D=\ker H$）。
$k-\omega=1$ 的**判定结论未得到**。
'''
if '定理 A（逐分量二分' not in s:
    k = s.find('## 专家优先级 3 的试探')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已写入定理 A 与 k-omega=1 结构命题')
