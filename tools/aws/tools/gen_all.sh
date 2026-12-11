#!/bin/bash
# AWS の機械生成ページを空のディレクトリへ全件生成する（2026-12-01、ユーザー決定 6・7 の後の版）。
# 使い方: bash gen_all.sh <api-models-aws dir> <botocore data dir> <out dir（存在しないか空）>
# SAR JSON は引数に取らない（sar_json_counts.py が作った data/not_published.tsv の件数だけを読む）。
set -euo pipefail
models="$1"; bc="$2"; out="$3"
A="$(cd "$(dirname "$0")/.." && pwd)"
if [ -e "$out" ] && [ -n "$(ls -A "$out")" ]; then echo "out dir is not empty: $out" >&2; exit 2; fi
mkdir -p "$out"
D="$A/data"
python3 -I "$A/tools/gen_ops.py" skills "$models" "$D/sar_full.md" "$D/sar_llms.txt" "$bc" "$D/not_published.tsv" "$out" --all > "$out.ops.log"
python3 -I "$A/tools/gen_iam.py" --refined "$out.refined.tsv" skills "$D/sar_full.md" "$D/sar_llms.txt" "$D/iam-twins/picks.tsv" "$D/iam-twins/tw" "$D/not_published.tsv" "$out" --all > "$out.iam.log"
python3 -I "$A/tools/gen_index.py" "$models" "$D/sar_full.md" "$D/sar_llms.txt" "$out" $(cut -f1 "$A/services.tsv" | tail -n +2) > "$out.index.log"
python3 -I "$A/tools/make_license_draft.py" "$A/lic" "$models" "$A/LICENSE.draft.md" --skills "$out"
grep -E '^stats|no-md' "$out.ops.log"
tail -1 "$out.iam.log"; grep 'cross-check' "$out.index.log" | cut -c1-160
