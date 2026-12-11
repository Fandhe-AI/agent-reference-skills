#!/bin/bash
# usage: regen_sql.sh <rN> [gen_sqlref.py path] [--apply]
# Generates into $SS/sqlref-<rN>, fails closed, lists changed files; with --apply copies them to out and stage-qa.
set -u
SS=<SCRATCH>
S=$SS/gcp; R=<REPO_ROOT>; cd "$R" || exit 1
rn=${1:?rN}; gp=${2:-_/tools/gcp/gen_sqlref.py}; ap=${3:-}
O=_/tools/gcp/out/gcp-bigquery/references; D="${SS:?}/sqlref-$rn"
rm -rf "$D"; mkdir -p "$D"
python3 -I "$gp" $S/bigquery-tools/ref-out $S/sqlref-html "$D" > "$D.log" 2>&1 || { echo "GEN FAILED"; tail -5 "$D.log"; exit 1; }
G="bigqueryml-sql bq-cli dataform-cli googlesql-functions googlesql-syntax graph-gql information-schema legacy-sql"
for g in $G; do [ -d "$D/references/$g" ] || { echo "MISSING GROUP $g"; exit 1; }; done
L=""
for g in $G; do
  out=$(diff -rq "$D/references/$g" "$O/$g"); rc=$?
  [ $rc -le 1 ] || { echo "DIFF ERROR $g"; exit 1; }
  while IFS= read -r line; do
    [ -z "$line" ] && continue
    case "$line" in "Files "*" differ") f=${line#Files $D/references/}; f=${f%% and *}; L="$L $f";;
      *) echo "UNEXPECTED: $line"; exit 1;; esac
  done <<< "$out"
done
for f in $L; do [[ "$f" =~ ^[a-z-]+/[A-Za-z0-9_.-]+\.md$ ]] || { echo "BAD TOKEN $f"; exit 1; }; done
echo "CHANGED:$L"
if [ "$ap" = "--apply" ]; then
  for f in $L; do cp "$D/references/$f" "$O/$f" && cp "$O/$f" "$SS/stage-qa/gcp-bigquery/references/$f" || exit 1; done
  echo applied
fi
