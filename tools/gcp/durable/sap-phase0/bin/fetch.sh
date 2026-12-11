#!/bin/bash
# usage: fetch.sh <paths.txt> <outdir> <suffix: md|html>  1 req/s、429/5xx は 2,4,8,16s で後退。既存ファイルは取り直さない。結果は <outdir>/_log.tsv
list="$1"; out="$2"; kind="$3"; mkdir -p "$out"
UA='Mozilla/5.0 (compatible; docs-fetch)'
while read -r p; do
  [ -z "$p" ] && continue
  f="$out/${p//\//__}.$kind"; [ -s "$f" ] && continue
  if [ "$kind" = md ]; then url="https://docs.cloud.google.com/$p.md.txt"; else url="https://docs.cloud.google.com/$p"; fi
  for w in 0 2 4 8 16; do
    sleep $((w>0?w:1))
    code=$(curl -sL -A "$UA" -m 60 -o "$f.tmp" -w '%{http_code}\t%{content_type}' "$url")
    case "$code" in 429*|5*) continue;; esac
    break
  done
  if [ "${code%%$'\t'*}" = 200 ]; then mv "$f.tmp" "$f"; else mv "$f.tmp" "$f.err"; fi
  printf '%s\t%s\n' "$p" "$code" >> "$out/_log.tsv"
done < "$list"
