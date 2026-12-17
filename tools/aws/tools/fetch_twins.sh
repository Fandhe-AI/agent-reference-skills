#!/bin/bash
# docs.aws.amazon.com の Markdown twin を取得し、manifest に記録する（iam_twins.py の 1 段目・2 段目、2026-12-01）。
# 使い方: bash fetch_twins.sh <fetch.tsv (url<TAB>file)> <out dir> <manifest.tsv>
# 並列は 4 まで（コーディネーターの指示）。429 等の一時エラーは curl の --retry で待って再試行する。
# 取得物は信頼しないデータ。ここでは保存と sha256 の記録だけを行い、解釈は iam_twins.py が行う。
# 2026-12-14: manifest の retrieved 列は環境変数 RETRIEVED（YYYY-MM-DD、既定 2026-12-01 = 初回取得日）。追加取得のときに
# その日付を渡す（gen_iam.py は picks.tsv の retrieved 列を出典の取得日に使う）。
set -u
RETRIEVED="${RETRIEVED:-2026-12-01}"
case "$RETRIEVED" in [0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]) ;; *) echo "bad RETRIEVED: $RETRIEVED" >&2; exit 2;; esac
export RETRIEVED
list="$1"; out="$2"; man="$3"
mkdir -p "$out"
[ -f "$man" ] || printf 'url\tfile\thttp_code\teffective_url\tcontent_type\tsha256\tretrieved\n' > "$man"
fetch_one() {
  url="$1"; file="$2"; out="$3"
  meta=$(curl -sS -L --max-redirs 3 --proto =https --proto-redir =https --retry 3 --retry-delay 10 \
    -A 'Mozilla/5.0 (docs-research)' -o "$out/$file" -w '%{http_code}\t%{url_effective}\t%{content_type}' "$url" 2>/dev/null) \
    || meta=$'000\t-\t-'
  sum=$( [ -f "$out/$file" ] && shasum -a 256 "$out/$file" | cut -d' ' -f1 || echo -)
  printf '%s\t%s\t%s\t%s\t%s\n' "$url" "$file" "$meta" "$sum" "$RETRIEVED"
}
export -f fetch_one
tr '\t' '\n' < "$list" | xargs -n 2 -P 4 bash -c 'fetch_one "$0" "$1" "'"$out"'"' >> "$man"
echo "manifest rows $(($(wc -l < "$man") - 1))"
cut -f3 "$man" | tail -n +2 | sort | uniq -c
