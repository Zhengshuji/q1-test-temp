import io
# Bézout 次数界（专家 §6.3）：写成 lemma 草稿
p = 'proof/B.8/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## Bézout 次数界（专家第六轮 §6.3 的要求）

要在论文里把 Bézout 编码写成可检验的命题，必须给**显式次数界**并证明。记录我们要证的引理：

**引理（有限族 Bézout 界）** 设 $p_1,\dots,p_N\in\mathbb C[\lambda]$ 满足 $\gcd(p_1,\dots,p_N)=1$，
$D:=\max_i\deg p_i$。则存在 $u_1,\dots,u_N$ 使 $\sum_i u_ip_i=1$ 且
$$\deg u_i\le D\qquad(1\le i\le N).$$
（两两情形：$\deg u_1<\deg p_2$、$\deg u_2<\deg p_1$；多族用逐次 gcd 归纳，每次只与一个 $p_i$ 消，
次数不增。）

**据此的编码规模（专家 §6.3 的两点限定）**：
* 变量数：$R$ 的条目 + $u_i$ 的系数，共 $O\bigl((q-r)n+N\cdot D\bigr)$；
* **规模瓶颈**：$h$-minors 的个数是
$$\binom{m}{h}\binom{n}{h},\qquad m=q+2p,\ n=\dim,$$
可能**指数级**；故 Bézout 编码给出的是**有限**的 $\exists\mathbb R$ 陈述，**不**自动是**多项式规模**；
* $h$ 可能随 $R$ 变 ⟹ 编码须按 $h$ 分层（或固定在常法秩族上）。

**状态**：引理本身是经典结论，但**我们尚未逐字证明**（尤其"$\deg u_i\le D$"这一步的归纳要写清）；
规模记账已写出。两项都列入待办，不当作已证。
'''
if 'Bézout 次数界（专家第六轮' not in s:
    k = s.find('### (iii) Bézout 证书')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.8 已加 Bézout 次数界草稿')
