import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## Stage 2 探针 #1：最小**约束区域**实例是**刚性的、且容易**

**实例**：$n=4,p=1,q=2,r=1$（$n-p=3<2k=4$ ⟹ 约束区域）；$C=e_1^{\mathsf T}$；$A$ 的第一行 $e_4^{\mathsf T}$（故 $CA=e_4^{\mathsf T}$、
$K=\langle e_2,e_3\rangle$），$A$ 在 $K$ 上是**交换** $e_2\leftrightarrow e_3$（故 $AK=K$、$K\cap AK=K\ne0$）。

**机器核对**（`tools/verification/stage2_constrained_probe.py`）：
* $CA=e_4^{\mathsf T}$ ✓、$\dim K=2$ ✓、$Ae_2=e_3$、$Ae_3=e_2$ ✓；
* **$H_A=H\cdot P$ 对每个试过的 $R$ 都成立**（$P$ 为交换矩阵）——即兼容约束退化为
  $$\boxed{B_2=B_1P}$$
  一个**线性同构**，不是真约束。

**结构后果**：$\lambda H-H_A=H(\lambda I-P)$。$P$ 的特征值是 $\pm1$，故秩降只可能发生在 $\lambda=\pm1$：
* $\lambda=1$：$\ker(I-P)=\langle(1,1)\rangle$ ⟹ 秩降 $\iff H(1,1)^{\mathsf T}=0$；
* $\lambda=-1$：$\ker(-I-P)=\langle(1,-1)\rangle$ ⟹ 秩降 $\iff H(1,-1)^{\mathsf T}=0$。
于是可行 ⟺ 能选 $(r_2,r_3)$ **避开**这两条线性条件——**再次是"线性条件 + 开条件"**，容易判定。

### 结论（诚实）

* **最小约束实例没有编码能力**：约束是线性同构，铅笔被刚性绑定为 $H(\lambda I-P)$，难度与自由区域同量级；
* ⟹ **硬度（若存在）需要更大的 $k$**，使 $B_1Z_1+B_2Z_2=0$ 留下**真正的自由度**（$\dim\ker T$ 介于 $0$ 与 $k$ 之间）；
* 下一探针应取 $\dim\ker T$ 严格介于两者之间的最小例子（例如 $k=3$、$\dim\ker T=1$）。

**状态**：Stage 2 第一探针**完成**，结果为**负**（该子族容易），且指出了下一探针的判据（$\dim\ker T$ 中间值）。
'''
if 'Stage 2 探针 #1' not in s:
    k = s.find('## Stage 1（专家四阶段计划的第一步）')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录 Stage 2 探针 #1')
