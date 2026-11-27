#!/bin/bash
set -e
SRC="$HOME/WorkSpace/lean4/MyProof/MyProof/Theorems"
DST="/mnt/c/Users/26074/Desktop/?? ??????/???/tools/lean/MyProof/Theorems"
mkdir -p "$DST"
cp "$SRC"/*.lean "$DST"/
ls "$DST" | wc -l
