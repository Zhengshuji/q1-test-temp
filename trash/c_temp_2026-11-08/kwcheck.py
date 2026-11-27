import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
### 定理的数值核对（一个 $k=\omega$ 实例）

实例：$n=4,p=1,q=3,r=1$、$C=e_1^{\mathsf T}$、$L_0=e_3^{\mathsf T}$、$A$ 使 $Ae_2=e_3,\ Ae_3=e_2$ ⟹ $K=\langle e_2,e_3\rangle$、$k=2$、$\omega=2=k$。
脚本：`tools/verification/k_equals_omega_check.py`。

**结果**：400 个随机 $R$ 中 $394$ 个满足 $\operatorname{rank}H=2$，其中**好 $0$ / 坏 $394$** ⟹ 好点比例 $0.000$。

**原因（可证）**：$RAN_K$ 是 $RN_K$ 的**列交换**（因 $Ae_2=e_3$、$Ae_3=e_2$），且 $F_0=E\,P$（$P$ 为交换矩阵），故
$$H_A=H\,P\qquad\Longrightarrow\qquad P(\lambda)=H\bigl(\lambda I-P\bigr),$$
$P$ 的特征值为 $\pm1$ ⟹ $\lambda=1$ 时 $I-P$ 奇异 ⟹ $\operatorname{rank}P(1)<2$ ⟹ **处处坏** ✓

**与定理一致**：定理预言"好集要么空、要么开稠密"；这里**空**（样本 $0/394$ 正是空的数值表现），
且 generic gcd 因 $H_A\equiv HP$ 而**非常数** ⟹ $\mathcal B=V$ ⟹ 该层不可行 ✓

**与专家第二十轮的机制完全同源**：第五轮专家早先给过的一般事实是"$Z$ 在 $\operatorname{im}H$ 上有不变线"即障碍；
这里 $Z=P$ 的特征向量 $v_+=(1,1)$ 给出不变线 ⟹ 障碍成立。
'''
if '定理的数值核对（一个 $k=\\omega$ 实例）' not in s:
    k = s.find('## 定理（$k=\\omega$ 的仿射族）')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录数值核对')
