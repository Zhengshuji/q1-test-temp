# verification/ —— Kronecker 线的精确验证

实例级 `[精确验证]`：可被坏输入打挂，**不替代证明**。普遍结论以纸面链 + Lean 为准。

## 安装

```bash
python -m pip install -r workspace/kronecker/verification/requirements.txt
```

## 运行

```bash
# 全部（推荐）
python workspace/kronecker/verification/run_all.py

# 单个
python workspace/kronecker/verification/verify_pinned_pipeline.py
python workspace/kronecker/verification/verify_pinned_invariants.py
python workspace/kronecker/verification/verify_pinned_direct_dec.py
python workspace/kronecker/verification/verify_pinned_original.py
python workspace/kronecker/verification/kronecker_paper_ii_example.py
python workspace/kronecker/verification/general_solver/q1_paper2_general.py --self-test
```

或从仓库根：

```bash
python workspace/kronecker/check.py          # 精确验证 + 四道 hygiene 门
python workspace/kronecker/check.py --lean   # 额外跑 Lean 构建（WSL）
bash workspace/kronecker/check.sh            # 同一入口的 shell 包装
```

## 各脚本覆盖

| 脚本 | 覆盖 | 等级 |
|---|---|---|
| `verify_pinned_pipeline.py` | 端到端：可行阶、回溯、缩列、见证；31 个分裂型 DP 对照 | 精确验证（实例/族） |
| `verify_pinned_invariants.py` | $\delta_j$ vs Smith、最大子式 gcd、双图/加权 Gram、超平面计数、单块 DP 拒绝 | 精确验证 |
| `verify_pinned_direct_dec.py` | 原始坐标对照：68 项阶数约定、35 个有理见证 | 精确验证 |
| `verify_pinned_original.py` | 原始增广矩阵直接核验 | 精确验证 |
| `kronecker_paper_ii_example.py` | Paper II 附录例：$q_{\min}=4$、$(5a)/(5b)$ | 精确验证（单实例） |
| `general_solver/q1_paper2_general.py` | 通用求解器：三种阶数约定、JSON 输入/输出、Smith 验证、自测 | 精确验证（回归） |

## 约定

- 脚本先打印并 `assert` 被检验对象的基本不变量（秩、维数、类型），再判断结论；
- `[初步验证]` 只用于参数族采样，不得写成 `[精确验证]`；
- 修改脚本须保持上面的覆盖说明同步（见 `docs/CONVENTIONS.md`）。
