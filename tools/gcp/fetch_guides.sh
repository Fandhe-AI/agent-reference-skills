#!/bin/bash
# 使い方: fetch_guides.sh <paths.txt> <outdir>   paths は "iam/docs/overview" 形式。docs.cloud.google.com の .md.txt twin を取得し、.md.txt を URL から外して保存する。
# 結果: <outdir>/<path with / -> __>.md。失敗は <outdir>/_failed.txt。
list="$1"; out="$2"; mkdir -p "$out"; : > "$out/_failed.txt"
HERE="$(cd "$(dirname "$0")" && pwd)"
export PATH="$HERE/bin:$PATH"
fetch() {
  p="$1"; out="$2"; f="$out/${p//\//__}"
  for i in 1 2 3; do
    code=$(curl -sL -m 40 -o "$f.raw" -w '%{http_code}' "https://docs.cloud.google.com/$p.md.txt")
    if [ "$code" = 200 ] && python3 -I "$HERE/clean_twin.py" "$f.raw" "$f.md"; then rm -f "$f.raw"; return; fi
    sleep 1
  done
  rm -f "$f.raw"; echo "$p $code" >> "$out/_failed.txt"
}
export -f fetch; export HERE
xargs -P 8 -I{} bash -c 'fetch "$@"' _ {} "$out" < "$list"
echo "ok=$(ls "$out"/*.md 2>/dev/null | wc -l) failed=$(wc -l < "$out/_failed.txt")"
