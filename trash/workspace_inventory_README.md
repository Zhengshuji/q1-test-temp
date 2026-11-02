# inventory —— 索引与清单

> 本目录放**可检索的索引**（由脚本生成或手工维护）。结论以 [docs/02](../../docs/02_theorems_proven.md)
> 与 [proof/](../../proof/README.md) 为准。

| 文件 | 内容 | 生成方式 |
|---|---|---|
| [claims.tsv](claims.tsv) | **命题索引**（152 条：32 个 `proof/` 目录 + `docs/02` 编号命题 + `docs/03` 引用 + `ATTEMPTS.md` 路线）| `python tools/hygiene/claim_index.py` |
| [5b_map.md](5b_map.md) | $(5b)$ 工作的总图（等价形式 / 各层判据 / 结构障碍 / 复杂度 / 已死路线 / 工具）| 手工维护 |
| [inventory.tsv](inventory.tsv) | 全仓库文件清单（路径/大小/类型/标题）| `python workspace/inventory/make_inventory.py` |
| [AUDIT_2026-10-27.md](AUDIT_2026-10-27.md) | 2026-10-27 的一次清单审计（历史）| 手工 |

## 用法

```bash
python tools/hygiene/claim_index.py                 # 重建 claims.tsv
python tools/hygiene/claim_index.py --grep "初等因子"   # 按命题形状检索
python tools/hygiene/claim_index.py --check         # 索引是否最新（过期退出码 1）
```
