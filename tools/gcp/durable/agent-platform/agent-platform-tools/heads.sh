#!/bin/bash
# usage: heads.sh path... -> lines + H2 headings per twin
T=$(cd "$(dirname "$0")" && pwd)
for p in "$@"; do f=""; for d in cand-twin extra-out depr-out; do [ -f "$T/$d/${p//\//__}.md" ] && f="$T/$d/${p//\//__}.md" && break; done
 [ -z "$f" ] && { echo "MISSING $p"; continue; }
 echo "## $p ($(wc -l < "$f")) : $(grep -E '^## ' "$f" | sed 's/^## //' | paste -sd'|' - | cut -c1-300)"; done
