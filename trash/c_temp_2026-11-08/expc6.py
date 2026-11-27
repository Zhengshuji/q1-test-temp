import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 实验 C（约束区域）：探针**再次空集**，但定位到**$L_0$ 可使层为空**

**设定**：$n=5$、$p=1$、$q=3$、$r=1$ ⟹ $k=3$、$\operatorname{rank}[C;CA]=2$、$\dim(K+AK)=4<6$ ✓ **约束区域**；
按 Prop 2 参数化（$B_2e_2=B_1e_3$、$B_2e_3=B_1e_2$），$H=\begin{bmatrix}L_0N_K\\B_1\end{bmatrix}$；
为避开"随机采样打不中余维 1 层"，这次**按构造**令 $\operatorname{rank}H=2$（$H$ 第 3 行 $=\alpha\cdot$第 1 行 $+\beta\cdot$第 2 行）。

**结果**：3000 次采样，**可容许点 0**。

**诊断（结构性，非探针错）**：取 $L_0=e_2^{\mathsf T}$ 时顶部块是
$$L_0N_K=(1,0,0),\qquad L_0AN_K=(0,1,0).$$
要求 $\operatorname{rank}H=2$ 且 $\operatorname{row}H_A\subseteq\operatorname{row}H$ ⟹ $\operatorname{row}H$ 必须同时含 $(1,0,0)$ 与 $(0,1,0)$
⟹ $\operatorname{row}H=\operatorname{span}\{e_1,e_2\}$ ⟹ $H_A$ 的各行第三分量为零；但可达性约束 $B_2e_3=B_1e_2$ 又迫使
$B_2$ 的第三列等于 $B_1$ 的第二列，于是 $\operatorname{rank}H=2$ 与第三分量为零**不可同时满足**（除退化情形 $\operatorname{rank}H\le1$）。
$$\boxed{\text{故对 }L_0=e_2^{\mathsf T}\text{ 该实例的 }\omega=2\ \textbf{层是空的}}$$

**这本身是一个发现**：$\omega=2$ 层是否非空**依赖 $L_0$**（顶部块必须相容）。例如 $L_0=e_4^{\mathsf T}$ 时
$$L_0N_K=(0,0,1),\qquad L_0AN_K=(0,0,0),$$
顶部块相容（第二个为零），层应非空 ⟹ **下次探针应改用 $L_0=e_4^{\mathsf T}$**（或先枚举 $L_0$ 判层是否非空再实验）。

**状态**：约束区域的探针**未得出结论**（层为空），但得到两条可复用的教训：
1. **必须先用顶部块相容性筛掉 $L_0$**（否则层为空、实验无意义）；
2. 若要让 $\operatorname{rank}H=\omega$ 成立，须**按构造**而不是随机（随机命不中余维 $\ge1$ 层）。
'''
if '实验 C（约束区域）：探针**再次空集**' not in s:
    k = s.find('## 实验 C（成功版）')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录约束区域探针的空层发现')
