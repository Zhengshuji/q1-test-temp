import io
p = 'proof/B.24/README.md'
lines = io.open(p, encoding='utf-8').read().split('\n')
# 找 Stage 1 节内"关键简化"小节的起止
i0 = None
for i, l in enumerate(lines):
    if l.startswith('### 4. 规模记账'):
        i0 = i
        break
assert i0 is not None
i1 = None
for i in range(i0 + 1, len(lines)):
    if lines[i].startswith('### 5. 限定与未做'):
        i1 = i
        break
assert i1 is not None
NEW = r'''### 4. 规模记账与**两处更正**（方阵/矩形混淆）

| 项 | 量 |
|---|---|
| 层数 | $\le\min(q,k)+1$ |
| 图卡数 | $\sum_\omega\binom{k}{\omega}$（按 $K$ 的**列**选）|
| 卡内子式数 | $\binom{q}{\omega}$（$P_S$ 是 $q\times\omega$，$\omega$ 阶子式）|
| $R$ 的自由参数 | $(q-r)n$ |

**更正 1（图卡按列，不按行）**：$W_K=\operatorname{im}H$ 由 $H$ 的**列**张成，故图卡应选 $\omega$ **列**
（$S\subseteq\{1..k\}$、$\det H_{[:,S]}\ne0$），不是选行。选行的版本我先前写错了。

**更正 2（卡内判据是 gcd，不是单个行列式）**：我曾写"$P_S$ 是方阵 ⟹ 只有一个子式 $\det P_S$ ⟹
条件退化为 $\det P_S$ 为常数"。**这是错的**：$P_S=\lambda H_{[:,S]}-H_{A,[:,S]}$ 是 $q\times\omega$
（$\omega\le\min(q,k)$，通常 $q>\omega$），**矩形** ⟹ 有 $\binom{q}{\omega}$ 个 $\omega$ 阶子式，
条件是它们的 **gcd 为非零常数**（等价地：无公共复根）。这正是 L7/B.8 的判据，也解释了为什么
"某个子式有根"不能推出"降秩"（见上面的撤回节）。

**机器核对**（`tools/verification/check_rectangular_criterion.py`）：

| 数据 | $\omega$ | $\omega$ 阶子式 | gcd | 判定 | 与 `consistency_checks` |
|---|---|---|---|---|---|
| $A=(0,1,0;-1,-1,-1;-1,-1,-1)$、$C=e_1^{\mathsf T}$、$L_0=e_3^{\mathsf T}$、$R=(-1,-1,-1)$ | 1 | $\lambda+1,\ -\lambda-2$ | $1$（常数）| $(5b)$ 成立 | ✓ 一致 |
| 同上，$R=(0,0,0)$ | 1 | $\lambda+1,\ 0$ | $\lambda+1$（非常数）| $(5b)$ 失败 | ✓ 一致 |

**结论（Stage 1 定稿）**：
$$(5b)\iff\gcd\bigl\{\text{全部 }\omega\text{ 阶子式 of }\lambda H-H_A\bigr\}\in\mathbb C^\times,\qquad
H=\mathcal L N_K,\ H_A=\mathcal LA N_K .$$
族级版本 = 按 $\omega$ 分层、层内按 $\binom{k}{\omega}$ 个图卡覆盖、卡内清分母后化为线性系统可解性（构造集）。

'''
lines[i0:i1] = NEW.split('\n')
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))
print('Stage 1 的两处更正已写入')
