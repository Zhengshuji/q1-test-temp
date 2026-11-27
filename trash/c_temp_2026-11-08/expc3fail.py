import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 实验 C（续，$k=3$、$\omega=2$）：**探针设计失败**（随机采样打不中该层）

**尝试**：$n=5$、$p=1$、$q=3$、$r=1$ ⟹ $k=3$、$m=2$；$C=e_1^{\mathsf T}$、$A$ 第一行 $e_5^{\mathsf T}$（$K=\langle e_2,e_3,e_4\rangle$）、
其余行随机；$R$（$2\times5$，10 个条目）在 $\{-2,\dots,2\}^{10}$ 中随机采 600 点，用 `consistency_checks` 精确判定。

**结果**：6 个实例**全部**得到"可容许点数 $=0$"。

**诊断（不是"可容许集空"，而是探针错了）**：
* 该实例里 $H=\mathcal L N_K$ 是 $3\times3$，要求 $\operatorname{rank}H=2$ 是**余维 1** 条件（$\det H=0$）；
* 再叠加 $\ker H\subseteq\ker H_A$（又一个闭条件）；
* 在 $\{-2..2\}^{10}$ 上随机采样，命中"余维 $\ge1$ 闭层"的概率极低 ⟹ 采样几乎必空。
  （这正是 §10.1 记录的"薄集不许采样"禁区：**可行集/目标层是余维 $\ge1$ 的代数集**时，随机采样必错过。）

**正确做法（下次）**：
1. 用**结构化采样**：取满列秩的 $U\in\mathbb R^{q\times2}$、满行秩 $V\in\mathbb R^{2\times k}$，令 $H=UV$；
   再对 $R$ **解线性系统** $RN_K=H_{\text{bot}}$（必要时叠加 $RAN_K=(H_A)_{\text{bot}}$），得层上的点；
2. 或按 Prop 2 直接在**可达族**上参数化（$B_1,B_2$ 满足 $B_1Z_1+B_2Z_2=0$），再回代求 $R$；
3. 注意维数条件：$k=3$、$n=5$ 时 $2k=6>n$ ⟹ **必然** $K\cap AK\ne0$（约束区域）；
   若要进"自由区域"须 $n\ge2k$，例如 $n=6,p=2$（rank$[C;CA]=3$ ⟹ $k=3$，$2k=6=n$ 恰临界）。

**状态**：本探针**未得出结论**（不计入证据）；已记录设计与修法。
'''
if '实验 C（续，$k=3$、$\\omega=2$）：**探针设计失败**' not in s:
    k = s.find('## 实验 C（专家清单）')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录探针失败与修法')
