import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 实验 C（专家清单）：$k>\omega$ 时**坏的可容许分量确实存在**（但 $\omega=1$ 仍秩可判）

**设定**：$n=4$、$p=1$、$q=2$、$r=1$（$k=2>\omega=1$）；$C=e_1^{\mathsf T}$、$A$ 第一行 $e_4^{\mathsf T}$（$K=\langle e_2,e_3\rangle$）、
其余行随机；$R\in\{-1,0,1\}^4$ 枚举，用 $\omega=1$ 的判据（专家定理）：
可容许 = $\operatorname{rank}H=1\wedge\operatorname{row}H_A\subseteq\operatorname{row}H$；好 = $\operatorname{rank}[H\ H_A]=2$。

**结果**（`tools/verification/exp_c_bad_component.py`，32 个实例）：

| 类别 | 个数 |
|---|---|
| 可容许集**空** | 16 |
| 可容许但**全坏** | **12** |
| 可容许且**全好** | 2 |
| 同一实例**既好又坏** | 2 |

**结论 1（回答实验 C 的问题）**：**坏的可容许分量确实存在**（12/32），且"同实例含好点与坏点"也出现（2/32）
⟹ 逐分量分析**不是形式上的可能性，而是真实现象** ✓

**结论 2（重要的nuance）**：**"坏分量存在" ≠ "难"**。在 $\omega=1$ 层，专家已证判定是
$$(5b)\iff\operatorname{rank}[H\ H_A]=2,$$
即**秩可判**。所以这些"全坏"实例虽然展示了坏分量，但**判定仍是容易的**。

**结论 3（更精确的靶子）**：硬度目标必须同时满足**两条**
$$\boxed{\omega\ge2\quad\text{且}\quad k>\omega}$$
——比专家清单里"$\omega\ge2$"（第五轮）与"$k>\omega$"（第十九轮）**各自单独**的条件都更窄。
$\omega=1$ 的坏分量再普遍也不构成硬度；$\omega=2$ 且 $k=\omega$ 时是仿射族（专家判定"倾向可解"）。
⟹ **唯一未排除的战场：$\omega\ge2$ 且 $k>\omega$。**
'''
if '实验 C（专家清单）' not in s:
    k = s.find('## 专家第十九轮')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录实验 C')
