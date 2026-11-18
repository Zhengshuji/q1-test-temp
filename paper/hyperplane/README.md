# paper/hyperplane —— 超平面层论文（独立成篇）

> 内容来自 `workspace/paper_hyperplane/` 的中文初稿（§1–§7 + 附录 A/B/C），
> 英文 LaTeX 由主文件 + 分节 `\input` 组成。

## 文件

| 文件 | 内容 |
|---|---|
| `hyperplane_layer.tex` | 主文件：前言、定理环境、摘要、关键词、`\input` 各节、参考文献 |
| `sec1.tex` … `sec7.tex` | 正文各节 |
| `appA.tex` … `appC.tex` | 附录 |

## 构建

```bash
cd paper/hyperplane
pdflatex hyperplane_layer.tex
pdflatex hyperplane_layer.tex
```

两遍以解析交叉引用与文献号。派生文件（`.aux/.log/.out`）不入库。

## 版式约定

- `IEEEtran`（journal，两栏）。
- 定理环境共享计数器：`thm`、`lem`、`prop`、`cor`、`defn`、`exmp`、`algo`；`remark` 独立。
- 交叉引用一律用 `\label`/`\ref`，**不手写编号**。
- 表格用 `booktabs`；两栏下宽表用 `table*`。
- 引用键：`companion1`（决策篇）、`companion2`（最小阶篇）、`fer26a`/`fer26b`（文献）、`hj13`、`bpr06`、`vzgg03`、`lan02`。

## 三条主张的分层（审稿要点）

1. **整层精确判定**：任意输入，精确算术，不承诺多项式时间（第 4 节）。
2. **几何单谱子类的多项式时间**：promise-class，超出时报告"超出范围"而非"不可行"（第 5 节）。
3. **反例**：只否定"每个特征值取一个特征向量"的约化（第 6 节），不声称重复谱困难。
