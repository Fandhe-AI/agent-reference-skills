#!/bin/bash
# Usage: fetch_sqlref_html.sh <list.txt> <outdir>
# list の各行は twin のファイル名から .md を除いた形（例: bigquery__docs__reference__standard-sql__string_functions）。
# docs.cloud.google.com の HTML を並列 4 で取得する（結果表の罫線の照合用）。
set -u
list="$1"; out="$2"
mkdir -p "${out}"
fetch_one() {
  local n="$1" out="$2" p
  p="${n//__//}"
  [ -s "${out}/${n}.html" ] && return 0
  curl -sS -f --retry 3 --retry-delay 5 -o "${out}/${n}.html" "https://docs.cloud.google.com/${p}" || echo "FAIL ${n}"
}
export -f fetch_one
i=0
while IFS= read -r n; do
  [ -n "${n}" ] || continue
  fetch_one "${n}" "${out}" &
  i=$((i + 1))
  if [ $((i % 4)) -eq 0 ]; then wait; fi
done < "${list}"
wait
ls "${out}" | wc -l
