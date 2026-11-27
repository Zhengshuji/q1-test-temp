import io
D = 'docs/02_theorems_proven.md'
d = io.open(D, encoding='utf-8').read()
k = d.find('[proof/B.8/](../proof/B.8/README.md)')
assert k > 0
eol = d.find('\n', k)
add = (r'*T1/T2/T3（专家第七轮定理包）*：'
       r'**T1** 有界次数 Bézout（$D=d-1$，乘子次数 $\le d-1$，已给完整证明）；'
       r'**T2** 可容许层 $\mathcal A_k=\{\operatorname{rank}B=k,\ \operatorname{rank}[\mathcal LA;B]=k\}$ 上 '
       r'$\mathcal C_k=\{R\in\mathcal A_k:\Delta_k\in\mathbb C^\times\}$ 是**构造集**（经 T1 化为秩条件）；'
       r'**T3** $\mathrm{FEAS}=\bigcup_{k=0}^{\min(m,n)}\mathcal C_k$，每层法秩固定、判据固定尺寸。'
       r'限定：$R$ 取实数时只得实构造集，复情形另列；规模 $\sim k\binom{m}{k}\binom{n}{k}$（中间层指数），'
       r'是结构性定理而非多项式算法；且构造性**不**削弱硬度目标。')
if 'T1/T2/T3（专家第七轮定理包）' not in d[eol:eol + 600]:
    d = d[:eol + 1] + '\n' + add + d[eol + 1:]
    io.open(D, 'w', encoding='utf-8', newline='\n').write(d)
    print('docs B.8 已补 T1/T2/T3 一行')
