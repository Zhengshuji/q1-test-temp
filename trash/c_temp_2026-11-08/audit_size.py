import io
p = 'proof/B.8/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
### 规模审计结果（`tools/verification/bezout_size_audit.py`）

对 $m=q+2p$、$n$、法秩 $h$，Bézout 编码的规模是
$$\text{vars}=(q-r)n+(h+1)\underbrace{\binom{m}{h}\binom{n}{h}}_{N_{\rm min}},\qquad \#\text{h-minors}=N_{\rm min}.$$

实测（$p=1,r=1$）：

| 情形 | $h$ | $N_{\rm min}$（$n=6/8/10/12$）|
|---|---|---|
| $h=n-1$（余维 1）| $n-1$ | 336 / 960 / 2200 / 4368 |
| $h=n/2$（中间）| $n/2$ | 1120 / 14700 / **199584** / **2774772** |
| $h=q+2p$（本项目典型，$q$ 小）| 小 | 20–252（$n=6..10$）|
| $q$ 接近终阶（$q\approx n-p$）| $n$ | $\binom{m}{n}\binom{n}{n}$ 很小（1–11）|

**结论**：
1. $h$ 由 $\min(h,\ n-h,\ m-h)$ 控制：该量**有界**时 $N_{\rm min}$ 是 $n$ 的多项式；
   $h\approx n/2$ 时由 Stirling 公式**指数级**增长（$n=12$ 已达 $2.77\times10^6$）。
2. 本项目关心两段：$q$ **小**（$h=q+2p$ 小）与 $q$ **接近终阶**（$h=n$）。**两段的 $N_{\rm min}$ 都很小**
   （最多几百），故 **Bézout 编码在这两段是多项式规模的**；
   中间段（$q\approx n/2$）会爆炸。
3. 因此：
   * 对**固定阶判定**（$q$ 给定、常法秩层）Bézout 编码可用，规模可算；
   * 对**一般归约**（$q$ 随 $n$ 变化、$h$ 落在中段）Bézout **不**给多项式规模——
     硬度归约若走这条路，必须把实例族限制在 $h$ 远离 $n/2$ 的层（或改用"单 $\lambda$"接口）。
'''
if '规模审计结果（`tools/verification/bezout_size_audit.py`）' not in s:
    k = s.find('**状态**：引理本身是经典结论')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.8 已加规模审计结果')
