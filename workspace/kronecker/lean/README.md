# lean/ —— Kronecker 线的 Lean 源码

本目录是**仓库内的唯一可编辑副本**（`MyProof/Pinned*.lean`，14 个模块）。
WSL `~/WorkSpace/lean4/MyProof/` 是**构建树**：用 `build.sh` 把这里的源码同步过去再 `lake build MyProof`。

## 构建

在 WSL 内（或已配置 `wsl` 的环境）：

```bash
bash workspace/kronecker/lean/build.sh
# 等价于：
cp workspace/kronecker/lean/MyProof/*.lean ~/WorkSpace/lean4/MyProof/MyProof/
cd ~/WorkSpace/lean4/MyProof && lake build MyProof
```

当前基线：**9142 jobs，exit 0**；全部声明只含 `propext, Classical.choice, Quot.sound`（无 `sorry`/自定义公理）。

## 模块

`PinnedLift`、`PinnedChains`、`PinnedDP`、`PinnedMaxLast`、`PinnedPrefix`、`PinnedPrefixColumns`、
`PinnedTightSets`、`PinnedRado`、`PinnedRankSurplus`、`PinnedExceptional`、
`PinnedHyperplaneUnivariate`、`PinnedHyperplaneMultivariate`、`PinnedHyperplaneRename`、`PinnedOrder`。

声明 ↔ 命题对照见 `tools/lean/STATEMENT_MAP.md`；模块级说明见
`workspace/kronecker/docs/paper_kron/MODULE_MAP.md`。

## 修改约定

1. 在本目录改，跑 `build.sh` 验证；
2. 不要把 WSL 里的临时改动直接当作最终版本（会与仓库副本漂移）；
3. 新增模块时同步：本目录、`tools/lean/check_lean.sh` 的组 3 清单、`STATEMENT_MAP.md`、`MODULE_MAP.md`。
