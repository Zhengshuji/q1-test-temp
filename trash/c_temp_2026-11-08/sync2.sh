#!/bin/bash
SRC="$HOME/WorkSpace/lean4/MyProof/MyProof/Theorems"
mkdir -p /mnt/c/Temp/theorems
cp "$SRC"/*.lean /mnt/c/Temp/theorems/
ls /mnt/c/Temp/theorems | wc -l
