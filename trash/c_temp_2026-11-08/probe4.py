import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
### 探针（$q=\omega+1$ 判据的数值检验）：**不可结论**——采样又落在余维 1 层上

脚本 `tools/verification/q_omega_plus_1_det.py`：随机取 $b_1\in\{-2..2\}^{2\times3}$、$b_2$ 按可达性（第 1 列 $=-b_1Z_1$，第 2、3 列自由），
用"基无关"形式检验 $\det[w,Aw]\ne0$ 是否可达（判据：对每个 $x$ 满足 $H_Ax\in\operatorname{im}H$、$Hx\ne0$，测 $\operatorname{rank}[H_Ax,\ Hx]=2$）。

**结果**：300 次抽样的 71 次满足 $\operatorname{rank}H=2$，其中好 $0$ / 坏 $71$。

**但这不能作结论**：$H$ 是 $3\times3$，$\operatorname{rank}H=2$ 是**余维 1** 条件（$\det H=0$）；
随机整数抽样命中的那 71 个是**算术巧合**（$\det=0$ 的稀疏子集），代表性可疑。
⟹ 与 §10.1 的"薄集不许采样"同一陷阱（本会话第 4 次踩）。

**正确做法（下次）**：**按构造**把秩压到 2，例如取 $b_1$ 使 $H$ 的第 3 行是前两行的组合，或直接在
$\{H:\operatorname{rank}H=2\}$ 的图卡上参数化（$H=UV$，$U\in\mathbb C^{3\times2}$ 满列秩、$V\in\mathbb C^{2\times3}$ 满行秩），
再把 $(H,H_A)$ 与可达性约束联立。

**状态**：本探针**未得出结论**，不计入证据。判据本身（$q=\omega+1$ 的 $\det[w,Aw]$ 形式）已在上一节**证明**，
本探针只是想做数值印证，失败原因已定位。
'''
if '探针（$q=\\omega+1$ 判据的数值检验）' not in s:
    k = s.find('## 命题（$q=\\omega+1$ 的显式判据）')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录探针失败')
