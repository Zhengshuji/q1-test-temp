import io
import os
import re

# ---------- 1) B.8：系数域改为任意域 F / C ----------
p = 'proof/B.8/README.md'
s = io.open(p, encoding='utf-8').read()
s = s.replace(r'$\operatorname{rank}_{\mathbb Q(\lambda)}Q=b$', r'$\operatorname{rank}_{F(\lambda)}Q=b$（$F$ 为任意域，本项目取 $F=\mathbb C$）')
s = s.replace(r'\iff\Delta_b(\lambda):=\gcd\{\text{全部 } b\times b \text{ 极大子式}\}\in\mathbb Q^\times,$$',
              r'\iff\Delta_b(\lambda):=\gcd\{\text{全部 } b\times b \text{ 极大子式}\}\in F^\times,$$')
s = s.replace('(i) 需要系数可有效表示（本项目用 $\\mathbb Q$，输入即有理数）；',
              '(i) 需要系数可有效表示（算法实现用 $\\mathbb Q$；**定理本身对任意域成立**，本项目取 $\\mathbb C$）；')
if '系数域（专家第四轮 §8.1）' not in s:
    s = s.rstrip('\n') + r'''

## 系数域（专家第四轮 §8.1 的更正）

原陈述写 $\Delta_h\in\mathbb Q^\times$，但原问题的输入是 $A,C\in\mathbb C^{\cdot\times\cdot}$。
正确写法是**对任意域 $F$**（本项目取 $F=\mathbb C$）：

$$\operatorname{rank}Q(\lambda)=h\ \forall\lambda\in\overline F
\iff\Delta_h(\lambda)=\gcd\{\text{全部 } h\times h\text{ 极大子式}\}\in F^\times,$$

其中"非常数多项式必有根"这一步用 $\overline F$ 的代数闭性（$\mathbb C$ 代数闭）。
$\mathbb Q^\times$ 只适用于"输入为有理系数"的算法实现场景，不应作为定理的陈述。
'''
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('B.8 系数域已改')

# ---------- 2) B.17：permanent kernel 精确化 ----------
p = 'proof/B.17/README.md'
s = io.open(p, encoding='utf-8').read()
old = '**永久核**：$\\ker\\overline N_{\\mathcal Z}(\\lambda)$ 与 $\\lambda$ 无关的部分 = $S$（只用 $(5a)$）；'
new = ('**永久核（两种精确写法，勿混淆）**：'
       '① 公共核 $\\bigcap_{\\lambda\\in\\mathbb C}\\ker\\overline N_{\\mathcal Z}(\\lambda)=S$；'
       '② 多项式零模 $\\ker_{\\mathbb C[\\lambda]}\\overline N_{\\mathcal Z}(\\lambda)=S\\otimes_{\\mathbb C}\\mathbb C[\\lambda]$。'
       '两者是**不同**的断言，都只用 $(5a)$；')
if old in s:
    s = s.replace(old, new, 1)
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.17 permanent kernel 已精确化')

# ---------- 3) B.24：删掉"极小多项式"建议，改为矩形铅笔判据 ----------
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
if '极小多项式' in s:
    s = s.replace('例如通过 $\\Phi$ 在 $W$ 上的极小多项式',
                  '（**已撤回的写法**：不能用 $\\Phi|_W$ 的"极小多项式"——$\\Phi$ 不是 $W$ 的自同态，'
                  '投影 $P_W\\Phi$ 的特征值会引入伪解。正确对象是矩形铅笔 $\\lambda\\iota-\\Phi$）')
# 追加固定候选判据 + 四等价
add = r'''

## 固定候选的多项式判据（专家第四轮 §5.2、§5.4）

设 $\iota:W\hookrightarrow\mathbb C^q$ 为包含，$\Phi:W\to\mathbb C^q$ 线性。则
$$(5b)\iff\operatorname{rank}(\lambda\iota-\Phi)=\rho\quad\forall\lambda\in\mathbb C
\iff\gcd\{\text{全部 } \rho\times\rho\text{ 极大子式 of }\lambda\iota-\Phi\}\in\mathbb C^\times .$$
这是**单参数**矩形铅笔，只需多项式 gcd，不需要特征向量枚举或数值搜索；
但"$R$ 自由"时 $\Phi=\Phi_R$ 随 $R$ 变化，$\gcd$ 非常数的条件变成**参数化**问题（仍开放）。

## 四等价（专家建议的中央定理形式）

$$(5b)\iff\text{商铅笔逐点满列秩}\iff\nexists\,0\ne w\in W:\Phi(w)\in\mathbb Cw
\iff\gcd\{\text{极大子式 of }\lambda\iota-\Phi\}\in\mathbb C^\times .$$
四种视角：原秩形式 / 商铅笔 / 部分特征向量 / 行列式因子。

**注意（专家第四轮 §8.2）**：$\det(\lambda I_q-K_1)$ 只在**满行秩的等号情形**（B.22 的假设 $h=q+r_1$）下直接对应失败；
一般情形必须用上面的部分特征向量/矩形铅笔判据，不能把该行列式当万能判据。
'''
if '固定候选的多项式判据' not in s:
    s = s.rstrip('\n') + add
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('B.24 已更新：撤回极小多项式、加矩形铅笔判据与四等价')

# ---------- 4) B.32：把可观测性假设写进标题 ----------
p = 'proof/B.32/README.md'
s = io.open(p, encoding='utf-8').read()
s = s.replace('# B.32 · 终端唯一区：$r_1\\le p+1\\Rightarrow q_{\\min}=n-p$',
              '# B.32 · 终端唯一区：$r_1\\le p+1\\Rightarrow q_{\\min}=n-p$（假设 $(C,A)$ 可观测，故 $n_0=n$）')
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('B.32 标题已补可观测性假设')
