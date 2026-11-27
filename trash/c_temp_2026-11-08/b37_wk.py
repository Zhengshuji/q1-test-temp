import io
# B.37：四等价改用 W_K
p = 'proof/B.37/README.md'
s = io.open(p, encoding='utf-8').read()
old = r'''1. $(5b)$ 成立；
2. $\overline N_{\mathcal Z}(\lambda)$ 对每个有限 $\lambda$ **单射**（商铅笔逐点满列秩）；
3. **不存在非零部分特征向量**：$\nexists\,0\ne w\in W$ 与 $\lambda\in\mathbb C$ 使 $\Phi(w)=\lambda w$；
4. $P_\Phi(\lambda)$ 的全部 $\rho\times\rho$ 极大子式的 $\gcd$ 是**非零常数**。'''
new = r'''1. $(5b)$ 成立；
2. $\overline N_{\mathcal Z}(\lambda)$ 对每个有限 $\lambda$ **单射**（商铅笔逐点满列秩）；
3. **不存在非零部分特征向量**：$\nexists\,0\ne w\in W_K$ 与 $\lambda\in\mathbb C$ 使 $\Phi_K(w)=\lambda w$
   （$W_K=\mathcal L\ker[C;CA]$，$\Phi_K(\mathcal Lv)=\mathcal LAv$，$v\in K$）；
4. $P_K(\lambda):=\lambda\iota_K-\Phi_K$ 的全部极大子式（阶 $=\dim W_K$）的 $\gcd$ 是**非零常数**。'''
if old in s:
    s = s.replace(old, new, 1)
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.37 命题已改用 W_K')
else:
    print('未匹配 B.37 命题；打印前 20 行：')
    print('\n'.join(s.split('\n')[:20]))

# 追加"域修正"说明
SEC = r'''
## 域修正（专家第五轮 + L5 否证，2026-11-07）

本条的域由 $W=\mathcal LV$ 修正为
$$W_K=\mathcal L\ker[C;CA],\qquad \Phi_K(\mathcal Lv)=\mathcal LAv\ (v\in\ker[C;CA]),\qquad P_K(\lambda)=\lambda\iota_K-\Phi_K .$$
理由：核方程不要求 $v\in V$（专家 §7），且 $\mathcal LK=\mathcal L(V\cap K)$ 已被反例否证
（$\dim K=2,\ \dim(V\cap K)=1,\ \dim\mathcal LK=2$；随机扫描 382/382 不相等，见 B.24 卷宗）。
L5 的否证意味着 $W_0$ **不能**作为等价实现。
'''
if '域修正（专家第五轮' not in s:
    k = s.find('## 命题')
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.37 已加域修正说明')
