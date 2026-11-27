import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 实验 C（结构化版）：再次失败，但**定位到维数障碍**——$k=3$ 的"自由区域"需要 $n\ge9,p\ge3$

**尝试**（`tools/verification/exp_c_structured_k3w2.py`）：$n=6$、$p=2$、$q=3$、$r=1$，想用
"$H=UV$、$H_A=GV$ 构造目标对，再解线性系统得 $R$"的结构化采样（修法 ①/②）。

**实测**：$\operatorname{rank}[C;CA]=4$、$\dim K=2$（**不是** 3）⟹ 构造出错。

**定位（这才是真正的收获）**：$CA=C A$ 只用 $A$ 的**前 $p$ 行**；为使 $\operatorname{rank}[C;CA]=n-k$ 恰好，
这 $p$ 行被迫承担全部"新增方向"，于是 $A$ 的列 4..6 在前 $p$ 行上必须为零，
从而 $A(K)\subseteq\ker C$；又 $K\subseteq\ker C$（$\dim\ker C=n-p$），故
$$\dim\bigl(AK\cap K\bigr)\ \ge\ k+k-(n-p)=2k-(n-p).$$
于是 **$\dim(AK\cap K)=0$（自由区域）要求 $\boxed{n-p\ \ge\ 2k}$**——与第九/十三轮的条件一致，
但这里给出了它对本实验的**具体算术**：

| 目标 | 需要 | 最小实例 |
|---|---|---|
| $k=3$ 自由区域 | $n-p\ge6$ 且 $n-k\le2p$（因 rank$[C;CA]\le2p$）| $p\ge3,\ n\ge9$（取 $p=3,n=9$）|
| $k=2$ 自由区域 | $n-p\ge4$、$n-2\le2p$ | $p=1,n=4$ ✗（$4-1=3<4$）；$p=2,n=6$ ✓ |

**结论**：$k=3$ 的结构化实验**必须**在 $n\ge9,p\ge3$ 上做（$n=6,p=2$ 必然落在约束区域，
而约束区域里"$H=UV$ 再解线性系统"不一定可解——实测 287/300 不可解，正是这个原因）。

**状态**：本探针**未得出结论**（构造前提不成立），但把"实验 C 该在什么维数上做"算清楚了：
$$\boxed{k=3\ \text{层的最小自由实例}:\ n=9,\ p=3,\ \operatorname{rank}[C;CA]=6}$$
这是下一次实验的**明确接口**。
'''
if '实验 C（结构化版）：再次失败' not in s:
    k = s.find('## 实验 C（续，$k=3$、$\\omega=2$）：**探针设计失败**')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录结构化探针的维数障碍')
