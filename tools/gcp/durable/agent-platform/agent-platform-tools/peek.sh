#!/bin/bash
# Usage: peek.sh <path> [lines] : twin の先頭（空行除く）を表示
d=$(dirname "$0"); f=$(echo "$1" | sed 's#/#__#g').md
for s in cand-twin extra-out depr-out; do [ -f "$d/$s/$f" ] && { grep -v '^\s*$' "$d/$s/$f" | head -${2:-4} | cut -c1-200; exit; }; done; echo "NOFILE $1"
