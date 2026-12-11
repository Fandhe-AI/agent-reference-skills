#!/bin/bash
# fence の無い iam-actions ページのうち「unreachable」（サービス自身の using-IAM ページの twin が取れなかった）prefix の
# 1 段目を取り直す（2026-12-02、brief-gen-fix.md Task 5）。1 req/s の逐次取得、汎用の User-Agent。
# 使い方: bash refetch_unreachable.sh <list.tsv (prefix<TAB>using_iam html<TAB>twin)> <out dir>
# 出力: <out>/result.tsv（prefix / 種別 twin|html / URL / http_code / 実効 URL / content_type / bytes / sha256）、<out>/tw/
set -u
list="$1"; out="$2"
mkdir -p "$out/tw"
printf 'prefix\tkind\turl\thttp_code\teffective_url\tcontent_type\tbytes\tsha256\n' > "$out/result.tsv"
while IFS=$'\t' read -r p html tw; do
  for kind in twin html; do
    if [ "$kind" = twin ]; then u="$tw"; else u="$html"; fi
    f="$out/tw/${p}.${kind}"
    meta=$(curl -sS -L --max-redirs 3 --proto =https --proto-redir =https -A 'Mozilla/5.0 (docs-research)' \
      -o "$f" -w '%{http_code}\t%{url_effective}\t%{content_type}' "$u" 2>/dev/null) || meta=$'000\t-\t-'
    b=$( [ -f "$f" ] && wc -c < "$f" | tr -d ' ' || echo 0)
    sum=$( [ -f "$f" ] && shasum -a 256 "$f" | cut -d' ' -f1 || echo -)
    printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$p" "$kind" "$u" "$meta" "$b" "$sum" >> "$out/result.tsv"
    sleep 1
  done
done < "$list"
cut -f2,4 "$out/result.tsv" | tail -n +2 | sort | uniq -c
