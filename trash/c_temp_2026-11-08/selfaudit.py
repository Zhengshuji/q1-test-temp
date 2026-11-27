import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 漏洞自查（全链条，2026-11-07）

按"每个命题的假设是否写全 / 有无方阵-矩形混淆 / 有无秩-子式混淆 / 计数是否正确"逐条自查。
**已发现并修正的三类错误**（都曾实际发生）：
1. **计数错**：Bézout 方程数 $2\omega-1$ → $2\omega$（第十轮）；
2. **假设漏**：可实现性漏 $\ker(A|_K)=0$（第十三轮，$A=0$ 反例）；
3. **方阵-矩形混淆**：图卡按行 → 按列；"单个行列式" → gcd；"一个子式有根 ⟹ 降秩" → 全子式 gcd（第七、八轮）。

### 逐条状态

| 命题 | 关键假设 | 状态 | 残余风险 |
|---|---|---|---|
| $(5a)\iff\ker H\subseteq\ker H_A$ | $K=\ker(C,CA)$ | ✅ Lean | 无 |
| (12) $\dim\ker Q=\dim D+\dim\ker P_K$ | $(5a)$；$D\subseteq\ker Q(\lambda)\ \forall\lambda$ | 集合层 Lean；$+d$ 纸面（秩-零化度） | 低 |
| L7（降阶判据） | $\ker H\subseteq\ker H_A$；$\mathbb C$ 代数闭 | ✅ 专家核验 | 无 |
| 闭性定理 | $H,H_A$ 对 $R$ **代数依赖**；$\operatorname{rank}H=\omega$ 恒定 | ✅ 专家核验 | 需在陈述中保留"代数依赖" |
| 消元三情形 | 图卡坐标环**局部化** | ✅（假设已写） | 局部化细节 |
| Bézout（降阶） | 固定列图卡 $S$；$U,G$ **仿射**；$M$ 条目次数 $\omega$ | ✅ 专家核验 | 无 |
| 含固定行像 | **$\ker(A|_K)=0$ 且 $K\cap AK=0$** | ⚠️ 本轮更正 | 待专家复核 |
| 精确像定理 $\ker T\subseteq\ker B$ | 无（对任意 $A,K$） | ✅ 专家给的 | 无 |
| RAZE ⟺ DEC | 含 $\omega=0$；条件 3 是**降阶**铅笔的 gcd | ✅ 专家核验 | 无 |
| 实点稠密 | 不可约分量上有**非奇异实点** | 判据 + 实例 | 一般情形未系统检查 |
| 逐层复杂度 | **输入模型未钉** | § | 高（专家要求先钉模型） |
| RP / 硬度 | — | ❌ 已撤回 | — |

### 自查中发现的两处"应当写明但尚未写明"的

1. **$\operatorname{rank}P=\operatorname{rank}P_{\rm red}$ 与 $P_{[:,S]}=P_{\rm red}$**：依赖 $V^{\mathsf T}_{[:,S]}=I_\omega$，
   而 $V$ 的存在唯一性依赖"$U$ 满列秩"与"$\operatorname{rank}H=\omega$"。**在陈述 RAZE 条件 3 时必须先固定 $S$ 并声明 $U$ 满列秩**，
   否则"gcd 判据"作用在哪个矩阵上不清楚。
2. **$\min_R\operatorname{rank}(\mathcal L|_K)=\operatorname{rank}(L_0N_K)$**（用于"$\min\omega=1$"）：需声明 $R$ 可任取
   （含 $RN_K=0$），且这只给**下界**，与实际可行集无关。
'''
if '漏洞自查（全链条' not in s:
    k = s.find('## **更正**：含固定行的像定理')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已加漏洞自查')
