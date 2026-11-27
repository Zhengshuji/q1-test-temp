import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
i = s.find('### 2. 为什么 $K\\cap AK=0$ 可安排')
assert i > 0
j = s.find('### 3. 于是 $q1$ 的硬度问题', i)
assert j > i
NEW = r'''### 2. $K\cap AK=0$ 与 $K=\ker[C;CA]$ 可**同时**安排的显式构造（已核验）

**必要条件**：$K\subseteq\ker C$ 且 $AK\subseteq\ker C$ 且 $K\cap AK=0$ ⟹ $\dim\ker C\ge 2k$ ⟹
$$\boxed{\ n-p\ \ge\ 2k\ }\quad(\text{即 }k\le (n-p)/2).$$

**构造（$n=6,p=2,k=2$，$n-p=4=2k$ 的临界情形）**：取 $K=\langle e_1,e_2\rangle$、
$$C=\begin{pmatrix}0&0&1&0&0&0\\0&0&0&1&0&0\end{pmatrix},\qquad
A:\ e_1\mapsto e_5,\ e_2\mapsto e_6,\ e_5\mapsto e_3,\ e_6\mapsto e_4,\ e_3,e_4\mapsto0 .$$
于是 $\ker C=\langle e_1,e_2,e_5,e_6\rangle$、$AK=\langle e_5,e_6\rangle\subseteq\ker C$、
$K\cap AK=0$、$\operatorname{rank}[C;CA]=4=n-k$，故 $K=\ker[C;CA]$ ✓。

**核验**（`tools/verification/check_realizability.py`，精确有理）：
$$\operatorname{rank}[C;CA]=4\ ✓,\quad \dim K=2\ ✓,\quad \dim(K\cap AK)=0\ ✓,\quad
\text{随机目标对可解 } \mathbf{20/20}\ ✓$$
即对**任意** $(H,H_A)\in(\mathbb Q^{3\times2})^2$，方程组 $MN_K=H$、$MAN_K=H_A$ 都有解。

**结论**：在 $n-p\ge 2k$ 的区域，我们的族确实覆盖"首 $r$ 行固定"的**整个**铅笔对空间
（不是薄截面）⟹ Stage 4 第二步的条件性归约在该区域**成立**。

'''
s = s[:i] + NEW + s[j:]
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('已替换为已核验的显式构造')
