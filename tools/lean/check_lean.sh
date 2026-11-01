#!/bin/bash
# Lean 4 回归：编译 tools/lean/MyProof 下的全部定理文件。
# 用法（Windows）：wsl -e bash tools/lean/check_lean.sh
# 前置：文件已拷进 WSL 的 ~/WorkSpace/lean4/MyProof/MyProof/（Mathlib 预构建）。
set -u
DEST=~/WorkSpace/lean4/MyProof/MyProof
SRC="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$DEST"
cp "$SRC"/MyProof/*.lean "$DEST"/ 2>/dev/null
cd ~/WorkSpace/lean4/MyProof || exit 1
fail=0
for f in R17A G4 A3sem A3id A3 TheoremC TheoremD TheoremE QuotientPencil CoreLemma ExistsRLemmas A2 A2dim A2root A2prop3 R17Cert QuotientEquivalence RankBarrier D0Boundary; do
  if /home/zsj/.elan/bin/lake env lean "MyProof/$f.lean" >/dev/null 2>&1; then
    echo "$f OK"
  else
    echo "$f FAIL"
    fail=1
  fi
done
exit $fail
