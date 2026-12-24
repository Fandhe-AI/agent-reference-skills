#!/bin/bash
# usage: secret_count.sh <dir> — security.md の正規表現に一致する行数だけを出す（行は表示しない、fail-closed）
set -o pipefail  # find の失敗（ディレクトリ無しなど）を xargs の終了コードで隠さない
d=$1
PAT='(password|passwd|secret|client_secret|api_?key|[a-z_]*token|aws_secret_access_key|private_?key)[[:space:]]*[:=][[:space:]]*[^[:space:]]{8,}'
# 自己テスト
rc=0; n=$(printf 'x\napi_key = abcdefghij\n' | grep -ciE "$PAT") || rc=$?; [ $rc = 0 ] && [ "$n" = 1 ] || { echo "SELFTEST FAIL pos rc=$rc n=$n"; exit 2; }
rc=0; n=$(printf 'nothing here\n' | grep -ciE "$PAT") || rc=$?; [ $rc = 1 ] && [ "$n" = 0 ] || { echo "SELFTEST FAIL neg rc=$rc n=$n"; exit 2; }
rc=0; printf 'x\n' | grep -ciE '(' >/dev/null 2>&1 || rc=$?; [ $rc -ge 2 ] || { echo "SELFTEST FAIL broken rc=$rc"; exit 2; }
rc=0; cat_out=$(find "$d" -type f -name '*.md' -print0 | xargs -0 cat) || rc=$?
[ $rc = 0 ] || { echo "検査失敗: 読み取り exit $rc"; exit 2; }
[ -n "$cat_out" ] || { echo "検査失敗: 対象の .md が無い"; exit 2; }
rc=0; hits=$(printf '%s\n' "$cat_out" | grep -ciE "$PAT") || rc=$?
[ $rc -le 1 ] || { echo "検査失敗: grep exit $rc"; exit 2; }
echo "hits=$hits grep_rc=$rc"
rc=0; files=$(grep -rliE "$PAT" "$d" --include='*.md' | wc -l) || true
echo "files=$files"
