import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## Grassmann 判据 → $R$ 回代：**脚本报不相容**（与 Prop 2 冲突 ⟹ 我方编码有 bug）

脚本 `tools/verification/grassmann_recover_and_test.py`：对两个可容许 $S$（$\sigma=(1,\pm1,0)$）构造
$B_1$（$x_1$ 张成 $S/E$ + 补零行）与 $B_2$（解 $xZ_1+yZ_2=0$），再解 $RN_K=B_1$、$RAN_K=B_2$。

**结果**：$H$ 与 $[H;H_A]$ 的秩都是 2 ✓（层上的点造对了），但
$$\boxed{R\ \text{的线性系统报"不相容"}$$
而按 **Prop 2（精确像定理，专家核验过）**，只要 $B_1Z_1+B_2Z_2=0$ 就应可解——构造时正是按此施加的。
⟹ **矛盾**，说明我方脚本在**编码约定**上有 bug（候选：$N_K$ 的摆放、$ANK$ 与 $A$ 作用方向、
或 $B_1,B_2$ 与 $Z_1,Z_2$ 的行/列约定不一致）。

**状态**：Grassmann 判据部分**成功**（层非空、2 个 $S$）；$R$ 回代部分**未成功**（非数学问题，
是脚本约定问题）。**下一步只需修这一处编码**，修好后即可算出该实例的"好/坏"。

**教训（已记）**：$B$、$Z$、$N_K$ 三处都涉及"行/列 + K-坐标 vs 环境坐标"的双重约定，
本项目历史上已在此类约定上出错多次（§7.2、§10.1）；本次应先把三者的形状**逐一 assert** 再解系统。
'''
if 'Grassmann 判据 → $R$ 回代' not in s:
    k = s.find('## Grassmann 判据的**首次实现**')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录回代失败与诊断')
