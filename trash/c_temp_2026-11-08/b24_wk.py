import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## Q1 的自答（待专家确认）：正确域应是 $W_K=\mathcal L\ker[C;CA]$

上一节把待确认问题写成"$W$ 还是 $W_0$"。推一遍失败判据后，两者都不对，正确的域是**整个核的像**：

$$W_K:=\mathcal L K,\qquad K=\ker[C;CA].$$

**推导**。$(5b)$ 失败 $\iff\exists\lambda$ 使 $\operatorname{rank}Q_{\mathcal L}(\lambda)<h$ $\iff$
$$\exists\lambda,\ \exists\,0\ne v:\quad (\lambda\mathcal L-\mathcal LA)v=0,\quad Cv=0,\quad CAv=0
\iff\exists\lambda,\ \exists\,0\ne v\in K:\ \mathcal LAv=\lambda\mathcal Lv .$$
注意 $v$ **不需要**属于 $V$——这是上一节两种读法都不对的原因。

**良定义性**：定义 $\Phi(w):=\mathcal LAv$（$w=\mathcal Lv$，$v\in K$）。若 $\mathcal Lv=0$ 且 $v\in K$，则
$v\in\ker[\mathcal L;CA;C]$，由 $(5a)$ 的转置形式 $\ker[\mathcal L;CA;C]\subseteq\ker(\mathcal LA)$ 得 $\mathcal LAv=0$ ✓。
所以 $\Phi:W_K\to\mathbb C^q$ 良定义，**且这一步用的正是 $(5a)$**。

**判据**：设 $w=\mathcal Lv$。若 $w=0$，则 $v$ 对**一切** $\lambda$ 都在核里，属永久核，不造成法秩以下的跌落，
必须排除。故
$$(5b)\ \text{失败}\iff\exists\,0\ne w\in W_K:\ \Phi(w)\in\mathbb C w .$$
等价地 $\Phi(w)=\Lambda w$（$\Lambda$ 由 $(\ast)$ 给出），与上一节的定义一致，只是在 $W_K$ 上。

**与 B.17 的关系**：$W_K$ 的维数与 $\overline N_{\mathcal Z}$ 的有效空间 $V/S$ 的维数（即 $\rho$）应当相同；
这一点需要按 $(5a)$ 与 $S=\mathcal V\cap\mathcal Z$ 的定义核一遍（未做）。

**状态**：这是本轮自答，**未经专家确认**；若确认，B.37 的四等价应把 $W$ 改为 $W_K$、$\iota:W_K\hookrightarrow\mathbb C^q$。
'''
if 'Q1 的自答' not in s:
    k = s.find('## 内蕴谱刻画')
    assert k > 0
    s = s[:k] + SEC + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 卷宗已加 Q1 自答（W_K）')
