import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 约定修正（列约定，2026-11-07）

原文写 $\Phi(x\mathcal L):=x\Lambda$（行约定）。这里把它改写成**列约定**下无歧义的形式，
并指出良定义性到底用哪条。

**列约定**：$A\in\mathbb C^{n\times n}$、$\mathcal L\in\mathbb C^{q\times n}$ 作用于列向量；
$V\le\mathbb C^n$（$\operatorname{row}[\mathcal L;C]$ 的转置）；$W:=\mathcal LV\le\mathbb C^q$。

**定义**：设 $\Lambda$ 满足 $\mathcal LA=\Lambda\mathcal L+G_0C+G_1CA$（存在 $\iff(5a)$，见 B.28(a)/B.10）。令
$$\Phi:W\longrightarrow\mathbb C^q,\qquad \Phi(w):=\Lambda w\quad(w\in W).$$

**关键恒等式**：若 $v\in V$ 且 $v\in\ker[C;CA]$（即 $Cv=CAv=0$），则
$$\Lambda\mathcal Lv=\mathcal LAv-G_0\underbrace{Cv}_{0}-G_1\underbrace{CAv}_{0}=\mathcal LAv .$$
所以在 $V_0:=V\cap\ker[C;CA]$ 上 $\Phi(\mathcal Lv)=\mathcal LAv$。

**良定义性用在哪**：若把 $\Phi$ 定义为 $\Phi(\mathcal Lv):=\mathcal LAv$（$v\in V_0$），则需
$$\mathcal Lv=0\ \Longrightarrow\ \mathcal LAv=0,$$
而这正是 $(5a)$ 的转置形式（$\ker[\mathcal L;CA;C]\subseteq\ker(\mathcal LA)$）。若按上式定义为 $\Phi(w)=\Lambda w$，
良定义性是平凡的，但"$\Phi=\mathcal LA$ 在 $V_0$ 上"这一步才用到 $(5a)$ 与 $v\in\ker[C;CA]$。
**两种写法给出同一个 $\Phi|_{\mathcal LV_0}$；差别只在良定义性归因于谁。**

**失败判据（列约定）**：
$$(5b)\ \text{失败}\iff\exists\,0\ne v\in V_0:\ \mathcal Lv\ne0\ \text{且}\ \mathcal LAv=\lambda\mathcal Lv
\iff\exists\,0\ne w\in W_0:\ \Phi(w)\in\mathbb C w,$$
其中 $W_0:=\mathcal LV_0$。

**由此产生的一个待确认问题**：B.24 的域该写 $W=\mathcal LV$ 还是 $W_0=\mathcal L(V\cap\ker[C;CA])$？
两者在 $S\ne0$ 时不同。已向专家提出（见 30 号送审件）。
'''
if '约定修正（列约定' not in s:
    k = s.find('## 内蕴谱刻画')
    assert k > 0
    s = s[:k] + SEC + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 卷宗已加列约定修正')
