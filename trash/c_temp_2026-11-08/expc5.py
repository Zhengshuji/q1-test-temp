import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 实验 C（成功版）：$k=3>\omega=2$ **自由区域**上**存在可行点**（125 好 / 75 坏）

**数据**（`tools/verification/exp_c_n9p3.py`）：$n=9$、$p=3$、$q=3$、$r=1$ ⟹
$C=[I_3\ 0]$、$A$ 的列 $4,5,6=e_1,e_2,e_3$、列 $7,8,9=e_4,e_5,e_6$ ⟹
$$\operatorname{rank}[C;CA]=6\ ✓,\qquad k=3\ ✓,\qquad K=\langle e_7,e_8,e_9\rangle,\ AK=\langle e_4,e_5,e_6\rangle,\
K\cap AK=0\ ✓$$
（**自由区域**：可实现性引理适用，$L_0N_K=(1,0,0)$、$L_0AN_K=(0,0,0)$。）

**构造式采样**：随机满列秩 $U$（$3\times2$，首行 $(1,0)$）、$G$（首行 $(0,0)$），$V=\begin{pmatrix}1&0&0\\0&1&0\end{pmatrix}$，
$H=UV$、$H_A=GV$；解 $RN_K=H_{2:3,:}$、$RAN_K=(H_A)_{2:3,:}$ 得 $R$；判据 = $3\times2$ 铅笔 $\lambda U-G$ 的三个 2 阶子式的 gcd 是否常数。

**结果**：
$$\text{200 次构造：线性系统不可解 }0,\qquad \textbf{好 }125,\qquad \textbf{坏 }75$$
⟹ 该层（$k=3>\omega=2$，自由区域）**存在可行点**；坏点构成**真闭子集**（75/200 落在其上）✓

### 结论（对 $q1$ 的意义）

1. **$k>\omega$ 的"自由"部分有可行点**：$125/200$ 的构造可行 ⟹ 该层**不是全坏分量**；
2. 与闭性定理一致：坏集是真闭子集，可行集开稠密；
3. **仍未检验**的是**约束区域**（$K\cap AK\ne0$，即 $n-p<2k$）——那才是专家第十九轮指认的
   "非线性可容许簇"所在，也是目前**唯一未排除**的硬度潜在来源；
4. 本轮的两次失败（随机采样、$n=6,p=2$）已在前两节记录，修法（结构化采样 + 维数条件 $n-p\ge2k$）已固化。

**状态**：实验 C 的**自由部分完成**（有可行点）；约束部分仍未做。
'''
if '实验 C（成功版）' not in s:
    k = s.find('## 实验 C（结构化版）：再次失败')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录实验 C 成功版')
