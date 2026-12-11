#!/bin/bash
# Usage: fetch_twins.sh <paths.txt> <outdir> <rawdir> [parallel]
# _/tools/gcp/fetch_guides.sh と同じ取得（docs.cloud.google.com/<path>.md.txt、clean_twin.py で整形、3 回再試行）。
# 違い: 生データ（.raw）を消さずに <rawdir> に残す（ファイル削除をしない制約のため）。既に <outdir> にあるものは取り直さない。
list="$1"; out="$2"; raw="$3"; P="${4:-8}"; mkdir -p "$out" "$raw"; : > "$out/../$(basename "$out")-failed.txt"
CLEAN=<REPO_ROOT>/_/tools/gcp/clean_twin.py
fetch() {
  p="$1"; out="$2"; raw="$3"; b="${p//\//__}"; [ -s "$out/$b.md" ] && return
  for i in 1 2 3; do
    code=$(curl -sL -m 40 -o "$raw/$b.raw" -w '%{http_code}' "https://docs.cloud.google.com/$p.md.txt")
    if [ "$code" = 200 ] && python3 -I "$CLEAN" "$raw/$b.raw" "$out/$b.md"; then return; fi
    sleep $((i*2))
  done
  echo "$p $code" >> "$out/../$(basename "$out")-failed.txt"
}
export -f fetch; export CLEAN
xargs -P "$P" -I{} bash -c 'fetch "$@"' _ {} "$out" "$raw" < "$list"
echo "ok=$(ls "$out" | grep -c '\.md$') failed=$(wc -l < "$out/../$(basename "$out")-failed.txt")"
