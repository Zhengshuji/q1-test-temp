# Paper I 重构规格（2026-11-20）

对象：`paper/current/paper_I_dec.tex`（1490 行左右）。**这是搬移与改写结构的任务，不是重写数学**：
凡是能整段搬移的，**逐字复用**；只改写标题、过渡句、以及明确指定的几处文字。

已归档：`archive/paper_drafts/paper_I_dec_v1_2026-11-20.tex`（旧版，只读）。

## 目标结构

```
I    Introduction            ¶1 问题 / ¶2 文献综述（新）/ ¶3 成果+思路+结构（合并原 Contributions，删 Roadmap）
II   Preliminaries           A Notation / B The observer conditions / C Decision and threshold
III  The reduction and the certificate
     A The compression and the pencil criterion   （原 III.A + III.B 合并）
     B The space of attainable row pairs
     C The subspace reduction
     D The finite certificate                     （原 §IV 降为子节；内部用 \paragraph*）
IV   Algorithms and complexity
     A Fixed order                （原 §V）
     B Fixed parameter            （原 §VI）
     C The zero-free-row case     （原 §VII）
     D Membership in the existential theory of the reals （原 §VIII + 附录 B 整段）
V    Conclusions                 A Limitations / B Reproducibility
（附录 A、B 全部消失）
```

## 逐项动作（按锚点，不按行号）

### 1. 头部
- 前言加 `\newtheorem{claim}{Claim}`（与 `\newtheorem{lem}[thm]{Lemma}` 并列；Claim 独立编号）。
- 删掉 `\paragraph*{Roadmap}` 整段（其内容并入 ¶3）。

### 2. Introduction（改写三段，其余删）
- ¶1 保留不动。
- **新增 ¶2（文献综述，约 8–10 行）**，三组：①刻画已完备（fer10、dar25、fer26a、fer26b，说明"逐阶可达 + 图卡参数化"）；②复杂度缺口（上述工作无运行时间/位复杂度界，图卡参数量 $(n-p-q)(q-r)$ 随 $n$ 增长）；③相邻问题（zha25、dey21 的传感器布置；lof26/bar26 的静态输出反馈；liu26 的 $\exists\mathbb R$-完全；maj26 的仿射秩最小化），末尾一句"这些结果不能直接迁到 DEC"。
- **¶3（合并原 Contributions + Roadmap，约 10–14 行）**：先用一句话给链（压缩 → 子空间 $W$ → 有限证书 → 两个算法），再逐条给结论**带上界**：固定阶 $\mathcal L^{O(q^2)}$、FPT $\exp(O(\ell^2\log(\ell+2)))\operatorname{poly}(\mathcal L)$、$r=0$ 精确多项式判定、$\exists\mathbb R$ 归属；每条末尾用括号给位置（"Section~\ref{sec:fixedq}" 等）。最后一句：OPT/FIND 与谱下界在 companion paper。
- 删除原 `\paragraph*{Contributions and organization}` 整块与其后的收尾段（内容已并入 ¶3；保留"§IX 讲未声明项"一句即可）。

### 3. §II
- `\subsection{The observer conditions}`：**只保留 (5a)(5b) 的原始秩形式**；删掉其中"极大子式/gcd 等价"的句子（那些形式留给 §III-A 的 Claim 2，它是证明出来的）。改后该小节应只剩定义 + 一句"等价形式见 §III-A"。
- 其余不动。

### 4. §III（合并与降级）
- `\section{The reduction}` → `\section{The reduction and the certificate}\label{sec:reduction}`；保留原 label `sec:compressed`/`sec:dimension` 作为附加 label。
- 合并：把 `\subsection{The common kernel and the compression}` 与 `\subsection{The compression and the pencil criterion}` 合成一个子节 `\subsection{The compression and the pencil criterion}\label{sec:compression}`，两句小标题之间的正文**原样保留**（先"common kernel"段，再"compression criterion"段）。
- **节首加 2–3 行总起**："This section proves everything the algorithms need, in one chain: A and B move the conditions into a compressed space, C moves them onto a subspace $W$, and D replaces the condition on every complex $\lambda$ by finitely many polynomial equations."
- `\subsection{The space of attainable row pairs}` 不变；末尾加一句承上启下（指向 C）。
- `\subsection{The subspace reduction}` 不变；末尾加一句小结（"因此判定 DEC 等价于判定一个子空间是否满足两条条件"）。
- **§IV（The finite certificate）降为 `\subsection`**：`\subsection{The finite certificate}\label{sec:certificate}`；其原 `\subsection` 两处（Rank factorization and consistency / The spectral certificate）改为 `\paragraph*{Rank factorization and consistency}` 与 `\paragraph*{The spectral certificate}`；原 `\paragraph*{Pivot factorization}` 保留为 `\paragraph*`。
- III-D 末尾加一句承上启下（指向 §IV 的算法）。

### 5. §IV（合并四个旧节）
- `\section{Algorithms and complexity}\label{sec:algorithms}`
- 节首加 3–4 行总起：四个子节分别解决"固定阶、以 $\ell$ 为参数、$r=0$ 的特例、复杂度归类"。
- `\subsection{Fixed order}\label{sec:fixedq}`：原 §V 正文原样（含 `\paragraph*{Degenerate cases}`）。
- `\subsection{Fixed parameter}\label{sec:fpt}`：原 §VI 正文原样（含 Algorithm 2、Theorem、表格）。
- `\subsection{The zero-free-row case}\label{sec:zero}`：原 §VII 正文原样。
- `\subsection{Membership in the existential theory of the reals}\label{sec:existsr}`：原 §VIII 正文 + **把附录 B 整段搬到这里**（从附录 B 的 `\section{The existential-real encoding}` 起，去掉 `\section` 行，保留其 `\paragraph*{Soundness}`、`\paragraph*{Completeness}` 等），并在搬入处加一句"the construction is as follows"。
- 每个子节末尾加一句小结（一句话，指向下一子节或 §V）。

### 6. 附录 A 的位长材料 → 移到 §IV-B 之后、§IV-C 之前
- 把附录 A 中 **`\begin{lem}[Rational bases and annihilators]`** 到 **`\end{lem}` 的证明结束**、以及 `\begin{lem}[Coefficient sizes]` 到其证明结束、以及 `tab:bitlen` 表格，整块搬到 §IV-B（Fixed parameter）末尾，冠以 `\paragraph*{Bit sizes of the constructions}`。
- 附录 A 的引言段（Renegar 规范化那段，含 `\label{eq:rengar}`）**保留在 §IV-B 开头**（Theorem 1 与 Theorem 2 的计数都要用它），不要留在附录。
- 删除整个 `\section{Bit sizes and the coefficient bound}` 及其 `\appendix` 环境（若 `\appendices` 因两附录都移走而变空，则一并删除）。

### 7. lemma → claim
- 除 **Proposition（zero-free-row 判定）** 与 **三个 Theorem** 外，把其余所有 `\begin{lem}`/`\end{lem}` 改为 `\begin{claim}`/`\end{claim}`（保留可选标题与 label 不变）。
- 每个 Claim 的**前面**加一句用途句，统一句式："这一步的目的是……；它在 Section~\ref{...} 中被用来……"。至少给前 6 个 Claim 加（它们承载主线），其余可一句短语。
- 变量规则：Claim 若**独立陈述**，需自带变量定义（检查：`Claim 1` 秩恒等式、`Claim 4`、`Claim 9` 等以"Let …"开头的已足够）；证明内部的 Claim 直接继承，不加定义。

### 8. 收尾
- `\section{Conclusions}` 只留 A Limitations、B Reproducibility（"The size of the parameter"并入 §IV-B 末尾一段，不单独成小节）。
- 全文搜 `Appendix~\ref{app:bits}`、`app:encoding` 等引用，改为指向新位置。

## 验收
两遍 `pdflatex`（scratch 副本），必须：`Output written`、`!`=0、`Reference ... undefined`=0、`Citation ... undefined`=0、`Overfull`=0。目标页数 **13–14 页**。
另报：最终的 section/subsection 树、编号环境统计（thm/prop/claim/cor 各几）、以及保留了哪些 `\label`。
