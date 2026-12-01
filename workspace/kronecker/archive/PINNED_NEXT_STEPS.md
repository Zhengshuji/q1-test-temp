# Kronecker 下一阶段安排与 Lean 接口

以提交 1d0b23ce 及当前[纸面复核](../PINNED_PAPER_REVIEW.md)为基线。现有[形式化登记](../../../tools/lean/STATEMENT_MAP.md)覆盖行满秩提升、截断核系数接口、DP 状态压缩和规范化编号下的超平面限缩。DP 的前缀判据仍是输入，超平面定理尚可补原编号的重命名包装。外层相容性笔记 845 的反例修正的是另一条必要条件路线。

## 主线优先事项

1. 审查原始子问题的定义对齐。制作一页验收表，逐项写出固定行约束、全复频率秩条件、三种阶数约定及输出。交给审阅者从原始输入独立走到第 3 节的子丛。要求核对逆向的两次截面满射和目标恰等于第一投影的像。
2. 独立重推第 4 节，然后核对第 5 节怎样调用它。重点是一般点的严格秩余量与异常点的补齐能否同时成立，以及限缩后一般判定器是否重新使用完整 Hall 条件。验收记录应明确区分紧标签列的处处独立性与所有剩余标签在每个点的存在性。
3. 对照数学算法和当前原型的每个 DEC、OPT、FIND 入口。用可复现的有理小例钉住命中具体薄层与一般点秩不同、紧代表在无穷远失秩、以及同一最小阶对应不同精确阶谱等接口。参考子式、异常点模秩、商环次数、有限次限缩四类操作各注明输入次数、位长及调用量。最后给出可供外部审阅的统一证明稿。主运行路径采用商环秩与模 Schur。

## DeepSeek 的独立 Lean 任务

### 优先任务：最大紧集合取商后的严格秩余量

在有限维向量空间上刻画有限多个子空间的和。令 $S(J)=\sum_{i\in J} E_i$。先把最大紧集合 $B$ 作为输入。假定一般点的 Hall 条件 $\dim S(J)\ge |J|$，以及 $\dim S(B)=|B|$。最大性可表为任何满足 $\dim S(J)=|J|$ 的集合 $J$ 都包含于 $B$。欲证每个与 $B$ 不交的非空 $J$ 满足
\[
 |J|+1\le \dim (q_B(S(J))),\qquad q_B:V\longrightarrow V/S(B).
\]
可按下面的 Lean 形状起稿，代码接口需在项目版本中编译确认。

~~~lean
-- S J := J.sup E
-- qB := (S B).mkQ
have hdim : Module.finrank K ((S J).map qB) + Module.finrank K (S B)
    = Module.finrank K (S (B ∪ J)) := ...
have hcard : (B ∪ J).card = B.card + J.card := ...
have hstrict : (B ∪ J).card < Module.finrank K (S (B ∪ J)) := ...
-- 由 hdim、hcard、hstrict 和 B 紧性用 omega 收尾。
~~~

证明 hdim 时，把商映射限制到 $S(B\cup J)=S(B)\sqcup S(J)$，其核由 $S(B)$ 给出，像等于 $q_B(S(J))$，用秩零度。证明 hstrict 时用 Hall 排除小于，用最大性与 $J$ 非空且不交排除等号。完成后另拆一个异常点接口：若固定代表和逐点代表在 $B$ 上都独立且都张成 $S(B)$，那么将逐点代表中 $B$ 外的向量取商仍独立。这是有限维线性代数，可直接核对 [全频率证明](../PINNED_MAIN_THEOREM.md) 第 4 节的两个依赖。

### 次要任务：接好已有超平面定理的原编号

选变量双射将被消去坐标送到 $0$，保留坐标送到 $j.\mathrm{succ}$。用 rename 的逆证明非零性保持，并把原次数界换成 degreeOf 0。把 finSuccEquiv 后的 eval 与原编号下的代入对照，分别在变量 $0$、变量 $i.\mathrm{succ}$ 和常数上验证。调用已存在的 exists_slope_restriction_ne_zero。这个包装可以晚于严格秩余量完成。

验收时记录具体 Lean 声明、项目构建结果和公理输出。严格秩余量及异常点接口只验证固定型充分性中的线性步骤。一般点、关联集维数及有理特化仍由纸面证明承担。

## 进展（2026-11-30）

- 严格秩余量已 Lean 化（[PinnedRankSurplus.lean](../lean/MyProof/PinnedRankSurplus.lean)）：
  `strict_of_maximal`（$|B\cup J|<\dim S(B\cup J)$）、`strict_surplus_card`、
  商维数恒等式 `finrank_map_mkQ_add`，以及主结论 `strict_surplus_quotient`
  （$|J|+1\le\operatorname{finrank}((S J).\mathrm{map}\,(S B).\mathrm{mkQ})$）。
  `lake build MyProof` exit 0，公理三条。
- **异常点接口已 Lean 化**（[PinnedExceptional.lean](../lean/MyProof/PinnedExceptional.lean)）：
  `linearIndependent_map_mkQ`——若 $u$ 张成 $U$ 且 `Sum.elim u s` 线性无关，
  则 $s$ 在 $V/U$ 中的像线性无关（用 `linearIndependent_sum` 的 $u$-$s$ 不相交性 + `LinearIndependent.map`）。
  `lake build MyProof` 9132 jobs exit 0，公理三条。
- 两个 Lean 任务均已完成；一般点、关联集维数与有理特化仍由纸面证明承担。
