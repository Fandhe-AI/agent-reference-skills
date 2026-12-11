#!/bin/bash
# twin が 404 か HTML だった URL の .html 版を -L で辿り、移転先の実効 URL を記録する（iam_twins.py 用、2026-12-01）。
# 使い方: bash resolve_html.sh <in tsv (twin<TAB>html)> > redirects.tsv   列: twin / html / http_code / effective_url
set -u
res() {
  r=$(curl -sS -o /dev/null -L --max-redirs 5 --proto =https --proto-redir =https --retry 3 --retry-delay 10 \
      -A 'Mozilla/5.0 (docs-research)' -w '%{http_code}\t%{url_effective}' "$2" 2>/dev/null) || r=$'000\t-'
  printf '%s\t%s\t%s\n' "$1" "$2" "$r"
}
export -f res
tr '\t' '\n' < "$1" | xargs -n 2 -P 4 bash -c 'res "$0" "$1"'
