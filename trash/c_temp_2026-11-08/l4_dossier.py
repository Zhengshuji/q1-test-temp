import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## L4 已形式化（`B24L4.lean`，exit=0）

| 声明 | 陈述 |
|---|---|
| `l4_ker_fiber` | $\ker(T-\lambda L)\cap K=K\cap L^{-1}\bigl(\ker(\Phi-\lambda\,\mathrm{id})\bigr)$，条件 $\Phi(Lv)=Tv$（$v\in K$）|
| `l4_finrank` | 两边 $\dim$ 相等（随集合层）|

**意义**：这是 (12) 的**集合层**——把"$v$ 是 $Q_{\mathcal L}$ 在 $\lambda$ 处的核向量"精确化为
"$Lv$ 是 $\Phi$ 的 $\lambda$-特征向量"。

**覆盖范围（诚实标注）**：(12) 的"$\dim\ker Q=\dim D+\dim\ker P_K$"中"$+\dim D$"这一步
由 $v\mapsto Lv$ 的秩-零化度给出，**仍在纸面**；本模块只形式化了集合层。故本条为 **F2**（非平凡核心），非 F3。

### L1–L7 终态

| 里程碑 | 状态 |
|---|---|
| L1 $(5a)\iff\exists\Lambda$ | ✅ `QProofFactor.Decomp.decomp_iff_ker`（已入册）|
| L2 $\Phi_K$ 良定义 | ✅ `B37Domain.l2_factor` |
| L3 $\Phi_K$ 与选法无关 | ✅ `B37Domain.l3_unique` |
| L4 核 ↔ 部分特征向量 | ✅ **`B24L4.l4_ker_fiber` / `l4_finrank`（集合层；维数加法在纸面）** |
| L5 $\mathcal LK=\mathcal L(V\cap K)$ | ❌ **已否证**（反例 + 382/382）|
| L6 $\dim\mathcal LK$ | ✅ `B37Domain.l6_finrank` |
| L7 $P_K$ 的行列式因子 | ✅ 纸面（含规模推论 $\binom{q}{\omega}$）|

**7/7 全部有结论：5 已证、1 已否证、1 已证（纸面）。**
'''
if 'L4 已形式化（`B24L4.lean`' not in s:
    k = s.find('## L7：修正铅笔')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录 L4 与 L1–L7 终态')
