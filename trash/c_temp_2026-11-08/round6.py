import io
# (1) B.24：加 (12) 的直接证明（不依赖 Kronecker 记账）
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 判据的**直接证明**（专家第六轮 §6.1）：不依赖 Kronecker 记账

记 $D:=K\cap\ker\mathcal L$。由 $(5a)$，若 $v\in D$ 则 $v\in\ker[\mathcal L;CA;C]\subseteq\ker(\mathcal LA)$，故
$$\mathcal Lv=CAv=Cv=0\ \Longrightarrow\ \mathcal LAv=0,$$
即 $D\subseteq\ker Q_{\mathcal L}(\lambda)$ 对**一切** $\lambda$。

**关键维数恒等式**：对每个 $\lambda$，映射
$$\ker Q_{\mathcal L}(\lambda)\longrightarrow\ker P_K(\lambda),\qquad v\longmapsto\mathcal Lv$$
是**满射**（若 $w\in\ker P_K(\lambda)$ 且 $w=\mathcal Lv$，则 $\mathcal LAv=\Phi_K(w)=\lambda w=\lambda\mathcal Lv$，且 $Cv=CAv=0$），
核为 $D$。故
$$\boxed{\dim\ker Q_{\mathcal L}(\lambda)=\dim D+\dim\ker P_K(\lambda).}\qquad(12)$$

**$P_K$ 的满列法秩**：$\iota_K$ 单射，取左逆 $J$，则 $JP_K(\lambda)=\lambda I-J\Phi_K$ 的行列式是 $\omega$ 次首一多项式，
故 $P_K(\lambda)$ 对除有限个 $\lambda$ 外满列秩，法秩 $=\omega=\dim W_K$。

**结论**：由 (12)，
$$\operatorname{nrank}Q_{\mathcal L}=n-\dim D,$$
且 $Q_{\mathcal L}(\lambda)$ 的秩**低于法秩** $\iff\ker P_K(\lambda)\ne0$ $\iff\exists\,0\ne w\in W_K:\ \Phi_K(w)=\lambda w$。

**意义**：这条证明**不用** Kronecker 记账恒等式，也不依赖 $W_0$ 或 $V/S$ 的识别，
应作为 B.24 判据的**主证明**（原来经 $\Phi=K_1|_W$ 的路线保留为第二条路径）。
'''
if '判据的**直接证明**（专家第六轮' not in s:
    k = s.find('## Lean 里程碑 L2/L3/L6 已形式化')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已加 (12) 与直接证明')

# (2) A.1：修正剖面的不等号方向
p2 = 'proof/A.1/README.md'
t = io.open(p2, encoding='utf-8').read()
old = r'''$$q_{\min}=\min_{(\rho,c)\in\mathfrak P}\ (\rho+c)\ \ge\ \min_{(\rho,c)\in\mathfrak P_{\rm spec}}(\rho+c).$$'''
new = r'''$$q_{\min}=\min_{(\rho,c)\in\mathfrak P_{\rm spec}}(\rho+c)\qquad\Bigl(\le\ \min_{(\rho,c)\in\mathfrak P}(\rho+c)\ \text{若}\ \mathfrak P_{\rm spec}\subseteq\mathfrak P\Bigr).$$
**方向说明（专家第六轮 §6.2 的更正）**：因为 $\mathfrak P_{\rm spec}\subseteq\mathfrak P$，故
$\min_{\mathfrak P}\le\min_{\mathfrak P_{\rm spec}}$，**不能**反写。两种一致写法：
① 若 $\mathfrak P_{\rm spec}$ 是**谱可行**候选的剖面，则 $q_{\min}=\min_{\mathfrak P_{\rm spec}}(\rho+c)$（等式）；
② 若 $\mathfrak P$ 是**放宽**的可行集，则 $\min_{\mathfrak P}(\rho+c)\le q_{\min}$（下界）。'''
if old in t:
    t = t.replace(old, new, 1)
    io.open(p2, 'w', encoding='utf-8', newline='\n').write(t)
    print('A.1 剖面不等号已更正')

# (3) B.8：记账恒等式加入左指标
p3 = 'proof/B.8/README.md'
u = io.open(p3, encoding='utf-8').read()
add = (r'''
**记账恒等式的正确形式（专家第六轮 §1）**：对一般矩形铅笔，
$$h=\sum_j\varepsilon_j+\sum_i\eta_i+d_{\rm fin}+d_\infty$$
（$\varepsilon$ 右最小指标、$\eta$ **左**最小指标）。我们原来的短式 $h=\sum\varepsilon+d_{\rm fin}+d_\infty$
**只在没有左最小指标时**成立（即 $m=h$，满行法秩）。本项目铅笔有 $q+2p$ 行，法秩不必等于 $q+2p$，
故**不能**直接用短式。另：最小指标**不能**从方阵子式的 Smith 形读出（专家 §1.2）。
参考文献：Gantmacher《The Theory of Matrices》Vol. II；Lancaster–Tismenetsky；Van Dooren (1979)
"The computation of Kronecker's canonical form of a singular pencil"。
''')
if '记账恒等式的正确形式（专家第六轮' not in u:
    k = u.find('### (iii) Bézout 证书')
    assert k > 0
    u = u[:k] + add + '\n' + u[k:]
    io.open(p3, 'w', encoding='utf-8', newline='\n').write(u)
    print('B.8 已加左指标更正')
