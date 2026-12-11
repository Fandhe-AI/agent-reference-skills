#!/bin/bash
# usage: check_expect.sh <git ref> <references dir in the tree> <expect.tsv>
# （2026-11-28 に作り直し。元の実体はスクラッチの掃除で消えており、expect.tsv の書式 $SS/r*-expect.tsv から再構成した）
# expect.tsv の各行「期待件数<TAB>references からの相対パス<TAB>固定文字列」について、<ref> の時点のファイルで
# 固定文字列を含む行の数（grep -cF）が期待件数と一致するかを調べる。1 行でも違えば exit 1、読めなければ exit 2（fail-closed）。
ref=${1:?ref}; dir=${2:?references dir}; ex=${3:?expect.tsv}
[ -f "$ex" ] || { echo "expect file not found: $ex"; exit 2; }
bad=0; n=0
while IFS=$'\t' read -r want path str || [ -n "$want" ]; do
  [ -z "$want" ] && continue
  case "$want" in ''|*[!0-9]*) echo "bad expect row: $want"; exit 2;; esac
  n=$((n+1))
  body=$(git show "$ref:$dir/$path" 2>/dev/null) || { echo "cannot read $ref:$dir/$path"; exit 2; }
  rc=0; got=$(printf '%s\n' "$body" | grep -cF -- "$str") || rc=$?
  [ "$rc" -le 1 ] || { echo "grep failed rc=$rc on $path"; exit 2; }
  if [ "$got" != "$want" ]; then bad=$((bad+1)); echo "MISMATCH $path: want $want got $got :: ${str:0:80}"; fi
done < "$ex"
echo "expect rows $n mismatched $bad"
[ "$bad" = 0 ]
