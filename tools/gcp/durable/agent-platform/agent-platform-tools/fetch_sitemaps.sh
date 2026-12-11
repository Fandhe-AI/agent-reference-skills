#!/bin/bash
# Usage: fetch_sitemaps.sh <dir with children.txt> : 子 sitemap を取得（--compressed、空・非 200 は最大 6 回再試行、並列 3）
D="${1:?}"; cd "$D" || exit 1; mkdir -p child
one() { u="$1"; f="child/$(basename "$u")"; [ -s "$f" ] && grep -q '</urlset>' "$f" && { echo "200 cached $u"; return; }
  for i in 1 2 3 4 5 6; do c=$(curl -s --compressed -m 120 -o "$f" -w '%{http_code}' "$u"); [ "$c" = 200 ] && grep -q '</urlset>' "$f" && { echo "200 $i $u"; return; }; sleep $((i*3)); done; echo "$c fail $u"; }
export -f one
xargs -P 3 -I{} bash -c 'one "$@"' _ {} < children.txt > child-status.txt
awk '{print $1}' child-status.txt | sort | uniq -c
