#!/bin/bash
# Lean 4 回归：编译全部定理文件（两组）。
# 用法（Windows）：wsl -e bash tools/lean/check_lean.sh
# 前置：文件已拷进 WSL 的 ~/WorkSpace/lean4/MyProof/MyProof/（Mathlib 预构建）。
#
# 第 1 组 MyProof/*.lean：互相独立（只 import Mathlib），逐个 `lake env lean`。
# 第 2 组 tools/lean/*.lean：P 递归 / (3,1) 层的支撑文件；其中几个 import MyProof.X，
#   需要 WSL 工程里已有对应 .olean（`lake build MyProof.PVal` 等生成；本工程已有）。
# 若某文件因"缺 .olean"失败，先 `lake build MyProof.<dep>` 再重跑。
set -u
DEST=~/WorkSpace/lean4/MyProof/MyProof
SRC="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$DEST"
cp "$SRC"/MyProof/*.lean "$DEST"/ 2>/dev/null
cp "$SRC"/*.lean "$DEST"/ 2>/dev/null
cd ~/WorkSpace/lean4/MyProof || exit 1
fail=0
echo "== 组 1：MyProof/ =="
for f in R17A G4 A3sem A3id A3 TheoremC TheoremD TheoremE QuotientPencil CoreLemma ExistsRLemmas A2 A2dim A2root A2prop3 R17Cert QuotientEquivalence RankBarrier D0Boundary AlphaBridge Rho0Layer Isotropy PencilEquivalence Eigen A3Bound; do
  if /home/zsj/.elan/bin/lake env lean "MyProof/$f.lean" >/dev/null 2>&1; then
    echo "$f OK"
  else
    echo "$f FAIL"
    fail=1
  fi
done
echo "== 组 2：P 递归 / (3,1) 层 =="
for f in PRecursion PRecursionInduced PRecursionLift PRecursionLin PRecursionSigma PRecursionSigmaPoint PRecursionSigmaRange PRecursionStep PVal Perturbation QuadraticMu2 Theorem12; do
  if /home/zsj/.elan/bin/lake env lean "MyProof/$f.lean" >/dev/null 2>&1; then
    echo "$f OK"
  else
    echo "$f FAIL"
    fail=1
  fi
done
exit $fail
