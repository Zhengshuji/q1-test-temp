#!/bin/bash
cd "$HOME/WorkSpace/lean4/MyProof/MyProof/Theorems" || exit 1
total=0
for f in *.lean; do
  n=$(grep -cE "^(public )?(theorem|lemma|def) " "$f")
  total=$((total + n))
  echo "$n $f"
done
echo "TOTAL $total"
