import io, os, shutil
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## **更正**：含固定行的像定理（我上一版的条件不够；专家第十三轮）

我写"$\operatorname{im}\Psi_{L_0}=$ 顶部块匹配族 $\iff K\cap AK=0$"——**错**。

**反例（专家给）**：$A=0$、$K\ne\{0\}$。则 $AK=\{0\}$、$K\cap AK=\{0\}$ ✓，但 $AN_K=0$ 秩为 0，
故 $B_2=RAN_K=0$ 对一切 $R$，像**不可能**是整个匹配族。

**正确条件**：设 $m=q-r$、$T:K\oplus K\to\mathbb C^n$、$T(v,w)=v+Aw$。则
$$\boxed{\operatorname{im}\Theta=\operatorname{Hom}(K,\mathbb C^m)^2\iff T\ \text{单射}\iff
\ker(A|_K)=0\ \text{且}\ K\cap AK=0}$$
*证明*：$T(v,w)=0$ ⟹ $Aw=-v\in K$；若 $A|_K$ 单射且 $K\cap AK=0$ 则 $Aw\in K\cap AK$ 迫使 $Aw=0$，
再单射给 $w=0$、$v=0$。反向：$Aw=0$（$w\in K$）⟹ $T(0,w)=0$ ⟹ $w=0$；$v=Aw\in K$ ⟹ $T(-v,w)=0$ ⟹ $v=w=0$ ✓

**更强的精确像定理（专家给）**：对**任意** $A,K$，
$$\boxed{(B_1,B_2)\in\operatorname{im}\Theta\iff \bigl[\,v+Aw=0\ \Rightarrow\ B_1v+B_2w=0\,\bigr]}$$
即 $\ker T\subseteq\ker B$（$B(v,w):=B_1v+B_2w$）。证明：若 $(B_1,B_2)=\Theta(R)$ 则 $B_1v+B_2w=R(v+Aw)$；
反之 $\ker T\subseteq\ker B$ 使 $\widetilde R(T(v,w)):=B_1v+B_2w$ 良定义，延拓到 $\mathbb C^n$ 即得 $R$ ✓

**两个量化推论**
* $\ker T=\{(v,w):v=-Aw\}\cong\{w\in K:\ Aw\in K\}$ ⟹ $\dim\ker T=\dim(K\cap A^{-1}K)$
  （注意：**不是** $\dim(K\cap AK)$——差别正是 $\ker A\cap K\ne0$ 的可能）；
* 可达到的像维数：$\boxed{\dim\operatorname{im}\Theta=m\bigl(2k-\dim(K\cap A^{-1}K)\bigr)}$

**"关系数"**：独立相容条件的个数是 $m\dim\ker T=m\dim(K\cap A^{-1}K)$，**不是** $m\dim(K\cap AK)$（专家 §5）。

**这条更正也适用于第九轮的可实现性引理**：那里写"$\Psi$ 满射 $\iff K\cap AK=0$"同样漏了 $\ker(A|_K)=0$。
本项目的区域应改为
$$\boxed{\ker(A|_K)=0\ \text{且}\ K\cap AK=0}$$
（后者需要 $n\ge2k$；前者与 $A$ 的选择有关，第九轮的显式构造 $A:e_1\mapsto e_5,e_2\mapsto e_6$ 在 $K=\langle e_1,e_2\rangle$ 上
单射 ✓，故那个构造**仍然合格**。）

### 定理 2（RAZE ⟺ DEC）：专家确认**正确**（含 $\omega=0$ 分支）

他还建议：用"选定列因子化"可把证明写得更短（$P_{[:,S]}=\lambda U-G$ 直接给出条件 3 的等价）。

### 复杂度表述：专家要求更谨慎

* $\omega=0$：$(H,H_A)$-空间里的目标是**单点**，但其在 **$R$-空间的原像不必是单点**；
* $\omega=1$：坏条件对观测器变量确实是**二次**的，但这**不**足以给出该存在性判定问题的多项式算法；
* 任何多项式时间断言都需**精确的输入模型**与**精确说明判定什么**。
⟹ 我方原计划"$\omega=0,1$ 是 P"须降级为"具体判定过程的复杂度陈述"，且需先钉输入编码。
'''
if '**更正**：含固定行的像定理' not in s:
    k = s.find('## 可实现性**含固定行**的精确版本')
    assert k > 0
    s = s[:k] + SEC + '\n## （以下为上一版，条件不够；已被上节更正）\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已更正含固定行的像定理')

src = 'workspace/for_expert/39_fixed_rows_and_raze - answer.md'
dst = 'workspace/for_expert/archive/39_fixed_rows_and_raze-answer.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('39 号答复已归档')

# 索引标注
q = 'workspace/for_expert/README.md'
lines = io.open(q, encoding='utf-8').read().split('\n')
for i, l in enumerate(lines):
    if l.startswith('| **39** |'):
        lines[i] = l.rstrip(' |').rstrip() + (' **Reviewed**: **Lemma 1 is false as stated** — the counterexample $A=0$, $K\\ne0$ shows '
            '$K\\cap AK=0$ is not sufficient; the correct criterion is $\\ker(A|_K)=0$ **and** $K\\cap AK=0$, and the exact image is '
            'described by $\\ker T\\subseteq\\ker B$ with $\\dim\\operatorname{im}\\Theta=m(2k-\\dim(K\\cap A^{-1}K))$. '
            '**Theorem 2 is correct**, including the $\\omega=0$ branch. The complexity wording needs care: the $\\omega=0$ target is a '
            'point in $(H,H_A)$-space but not in $R$-space, and quadratic badness does not give a polynomial algorithm; an input model '
            'is required |')
        print('已标注 39 号裁决')
        break
io.open(q, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))
