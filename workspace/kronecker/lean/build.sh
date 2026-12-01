#!/usr/bin/env bash
# Sync tracked Lean sources into the canonical WSL tree and build.
# Run inside WSL (or from an environment where $HOME points into WSL).
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
DEST="${MYPROOF_DIR:-$HOME/WorkSpace/lean4/MyProof}"

if [ ! -d "$DEST" ]; then
  echo "build.sh: Lean tree not found: $DEST" >&2
  echo "Set MYPROOF_DIR to the MyProof checkout." >&2
  exit 1
fi

cp "$HERE"/MyProof/*.lean "$DEST"/MyProof/
cd "$DEST"
lake build MyProof
