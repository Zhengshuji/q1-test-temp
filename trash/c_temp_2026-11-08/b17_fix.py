import io
p = 'proof/B.17/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
### 5. 对"intertwining 检验"的修正（本轮自查）

上一节把检验写成"找常数 $a,b$ 使 $b\overline N=P_Ka$"。**这个式子单独看是退化的**：

* 它对 $(a,b)$ 是**齐次**的 ⟹ $(a,b)=(0,0)$ 恒为解，故"有解"没有信息量；
* 必须加强，才是有意义的判据。两种加强：
  * **(E1) 严格等价**：要求 $a,b$ **可逆**（即 $\rho_W=\omega$ 且 $q=n-d$，尺寸先要匹配）；
  * **(E2) 单向吸收**：要求 $a$ **单射**且 $bN=P_Ka$ 对一对基成立（等价于 $\operatorname{range}(P_Ka)\subseteq\operatorname{range}(bN)$ 且 $a$ 不把 $V/S$ 压掉）。
* **尺寸必要条件（先查这个）**：严格等价要求两支铅笔同尺寸，即
$$\rho_W=\omega=\dim W_K\quad\text{且}\quad q=n-d,\qquad d=\dim(\mathcal Z).$$
一般情形这两条**不**成立（$P_K$ 是 $q\times\omega$，$\overline N$ 是 $(n-d)\times\rho_W$），
故**严格等价一般不可能**；能期望的只是专家 §3.2 的第二档："有限初等因子相同"。

**结论**：下一步不要直接解齐次系统（必有无穷多解），而应
① 先验尺寸条件；② 若尺寸不匹配，改为比较"去掉多出方向后"的两支铅笔（专家 §3.3 第 4–5 步）。
'''
if '对"intertwining 检验"的修正' not in s:
    k = s.find('### 4. 现状')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.17 已加 intertwining 修正')
