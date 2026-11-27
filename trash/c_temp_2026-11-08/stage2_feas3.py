import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
MARK = '可行集在必要超平面上开稠密'
if MARK not in s:
    SEC = r'''
### Stage 2（续）：可行集在必要超平面上开稠密（找到一个 $q=2$ 可行的实例）

上一批 12 组全不可行，是**$A$ 取太小**所致，不是一般现象。按 $\Phi_K(w)\notin\mathbb Cw$ 反向设计：

$$C=e_1^{\mathsf T},\quad L_0=e_2^{\mathsf T},\quad
A=\begin{pmatrix}0&0&0&1\\0&1&0&0\\0&0&0&0\\0&1&0&0\end{pmatrix}$$
则 $CA=e_4^{\mathsf T}$、$K=\ker\{e_1,e_4\}=\langle e_2,e_3\rangle$（$k=2$），
$$H(R)=\begin{pmatrix}1&0\\ r_2&r_3\end{pmatrix},\ \det H=r_3;\qquad
H_A(R)=\begin{pmatrix}1&0\\ r_2+r_4&0\end{pmatrix}.$$
$\omega=1$ 层（$r_3=0$）：$W_K=\langle(1,r_2)\rangle$，$(5a)$ 自动满足，
$$\det\bigl[w,\Phi_K(w)\bigr]=\det\begin{pmatrix}1&1\\ r_2&r_2+r_4\end{pmatrix}=r_4
\ \Longrightarrow\ \textbf{可行}\iff r_3=0,\ r_4\ne0$$
即在 $\mathbb R^4$ 中"**必要超平面 $\{r_3=0\}$ 去掉 $\{r_4=0\}$**"——非空开稠密、维数 3。

**机器核对**（`stage2_feasible_instance.py`，走 `consistency_checks`）：$(0,1,0,1)$ 与 $(5,0,0,3)$ 可行
（$(5a)$✓$(5b)$✓）；$(0,1,1,1)$ 因 $\omega=2$ 不可行（与专家"$\omega=q$ 必失败"一致）；
$(0,1,0,0)$ 被**秩约定**排除（$\operatorname{rank}[C;\mathcal L]=2\ne p+q=3$，$R=L_0$ 为冗余行）。

**结论**：该实例的可行集**非空且开稠密于必要超平面**（专家 §4.6 的**情形 (b)**，非 (a)）。
故"$q=2$ 普遍不可行"的推测**被修正**：可行集是**余维 1 的开子集**，支持"$q_{\min}$ 为某秩条件临界值"的图景。
**未做**：一般 $A$ 的维数/次数；$\dim K\ge3$；退化组（$\det H\equiv0$）。
'''
    k = s.find('## 专家第七轮的**结构性推论**')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('inserted')
else:
    print('already present (marker)')
