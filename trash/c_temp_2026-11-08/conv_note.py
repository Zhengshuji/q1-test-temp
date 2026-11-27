import io
p = 'proof/B.37/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 实例化待办：$\Phi$ 的行/列约定必须先钉死

尝试给 B.37 写"实例探针"（在可容许实例上真算 $W,\Phi,P_\Phi$）时撞到一处**约定不一致**，
必须先解决才能自动化：

* B.24 写 $\Phi(x\mathcal L):=x\Lambda$，其中 $x$ 是 $V$ 的行向量（长 $n$）。但 $x\mathcal L$ 要合法，
  就得把 $\mathcal L$ 读成 $n\times q$；而 B.37 又写 $W=\mathcal LV\le\mathbb C^q$（列约定，$\mathcal L$ 是 $q\times n$）。
  两种读法下 $W$、$\iota$、$P_\Phi$ 的形状不同。
* 这不是笔误问题：$\Lambda$ 满足 $\mathcal LA=\Lambda\mathcal L+G_0C+G_1CA$（$\Lambda$ 为 $q\times q$），
  只有当 $x$ 是**长为 $q$** 的行时 $x\Lambda$ 才有意义；而 $x\mathcal L$ 在 $q\times n$ 约定下是长 $n$ 的行。
  正确的对应应是"$x$ 为 $\mathbb C^q$ 的行、$x\mathcal L\in\mathbb C^n$"（即 $W\subseteq\mathbb C^n$），
  与 B.37 现在写的 $W\le\mathbb C^q$ 相反。

**待办**：把 B.17/B.24/B.37 三处的 $W$、$\iota$、$\Phi$ 统一到同一约定（建议列约定：$\mathcal L:\mathbb C^n\to\mathbb C^q$、
$W=\mathcal LV\le\mathbb C^q$、$\Phi(w)=\Lambda^{\mathsf T}v$ 其中 $w=\mathcal Lv$），并同步改 B.24 的公式。
在此之前的任何"实例计算"都可能算错对象——本轮已中止一次。

'''
if '实例化待办' not in s:
    k = s.find('## Task 2 的第一步')
    assert k > 0
    s = s[:k] + SEC + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.37 卷宗已记录约定待办')
