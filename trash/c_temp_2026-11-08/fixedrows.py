import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 可实现性**含固定行**的精确版本（专家第九/十轮缺口 ④ 的修复）

**引理（像 = 顶部块匹配）** 设 $M=\begin{bmatrix}L_0\\R\end{bmatrix}$、$L_0\in\mathbb C^{r\times n}$ 固定、
$R\in\mathbb C^{(q-r)\times n}$ 自由、$N_K$ 满列秩 $k$。则
$$\operatorname{im}\Psi_{L_0}
=\Bigl\{(H,H_A)\in(\mathbb C^{q\times k})^2:\ H_{1:r,:}=L_0N_K,\ \ (H_A)_{1:r,:}=L_0AN_K\Bigr\}$$
**当且仅当** $K\cap AK=0$。

*证明*
**(⇐)** 给定满足顶部块匹配的 $(H,H_A)$，把问题**逐行块分离**：
$$MN_K=H\iff\begin{cases}L_0N_K=H_{1:r,:}&(\text{已知匹配})\\ RN_K=H_{r+1:q,:}&=:B_1\end{cases}
\qquad
MAN_K=H_A\iff\begin{cases}L_0AN_K=(H_A)_{1:r,:}&(\text{已知匹配})\\ RAN_K=(H_A)_{r+1:q,:}&=:B_2\end{cases}$$
故只需解
$$\boxed{RN_K=B_1,\qquad RAN_K=B_2}$$
这是**同一个**"自由 $R$ vs 固定 $N_K,AN_K$"的问题；由可实现性引理（对 $M$ 的那条，证明只用 $N_K$、$AN_K$ 的满列秩
与 $K\cap AK=0$），它对任意 $(B_1,B_2)$ 可解 ✓
（必要维数条件 $(q-r)n\ge2(q-r)k\iff n\ge2k$，与 $K\cap AK=0$ 相容。）

**(⇒)** 若 $K\cap AK\ne0$，取 $0\ne v\in K\cap AK$；写 $v=Aw$、$w\in K$。则对任意 $R$，
$R N_K$ 在 $v$ 上的信息与 $RAN_K$ 在 $w$ 上的信息**被同一条约束联系**（$v=Aw$ ⟹ $Rv=R(Aw)=(RA)w$），
故 $(B_1,B_2)$ 不能任意选取 ⟹ 像真包含于顶部块匹配集 ✓ $\square$

### 这条修复了什么

专家第九/十轮指出："可实现性引理是**无约束** $M$ 的；观测器的首 $r$ 行固定 ⟹ 随机因子不满足顶部块 ⟹
采样器未构造。" 本引理说明：**只要 $K\cap AK=0$，固定行不带来额外障碍**——只需把采样目标限制在
"顶部块匹配"的那一族上，而这一族**恰是**像。

于是采样协议可写成：随机取 $B_1,B_2$（$(q-r)\times k$ 各一个），解 $RN_K=B_1$、$RAN_K=B_2$ 得 $R$，
（在 $K\cap AK=0$ 时必可解），再用 $(H,H_A)=(MN_K,MAN_K)$ 构造目标对 ✓

### 仍存的限定

* $K\cap AK=0$ 需要 $n\ge2k$ 且 $\ker C$ 足够大（第九轮已给显式构造与核验）；否则像是真子集，
  须把上面的线性关系显式写进采样目标；
* 本引理只给**像的刻画**，不给"覆盖所有秩层"或"多项式时间采样"——那两项仍需单独处理；
* 秩 $\omega<k$ 的层：采样目标须额外满足 $\operatorname{rank}H=\omega$（用矩形因子 $U,G$ 参数化，见第十二轮）。
'''
if '可实现性**含固定行**的精确版本' not in s:
    k = s.find('## 专家第十二轮裁决')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已加含固定行的可实现性引理')
