#!/bin/bash
# AWS の機械生成ページを空のディレクトリへ全件生成する（2026-12-01、ユーザー決定 6・7 の後の版）。
# 使い方: bash gen_all.sh <api-models-aws dir> <botocore data dir> <out dir（存在しないか空）> [<topo skills file>]
# 2026-12-12: 4 番目の引数（任意）は shapes ページを型の依存順に割り付けるスキルの一覧（1 行 1 スキル）。gen_ops.py の
# --topo-shapes-skills に渡す。省略時は従来どおり（全スキルがアルファベット順 = gen38 と同じ割り付け）。
# 環境変数 PIN_ROOT=<リポジトリ>/skills を指定すると、main のページにある operation・型を同じページに置く（gen_ops.py の
# pinned_alloc）。削除されたモデルのページを main から写すためにも使うため、指定は必須（2026-12-26）。
# SAR JSON は引数に取らない（sar_json_counts.py が作った data/not_published.tsv の件数だけを読む）。
set -euo pipefail
models="$1"; bc="$2"; out="$3"; topo_file="${4:-}"
topo_opt=()
if [ -n "$topo_file" ]; then topo_opt=(--topo-shapes-skills "$(grep -v '^#' "$topo_file" | grep . | paste -sd, -)"); fi
A="$(cd "$(dirname "$0")/.." && pwd)"
if [ -e "$out" ] && [ -n "$(ls -A "$out")" ]; then echo "out dir is not empty: $out" >&2; exit 2; fi
mkdir -p "$out"
D="$A/data"
# 2026-12-26: 上流が削除したモデル（data/removed_models.tsv）は、削除コミットの親から <out>.models に足して生成し、
# 索引と件数を保つ。ページは PIN_ROOT（main の skills/）の内容に差し替えて ## Notes に削除の 1 行を足す。
# run_checks.sh の 4 番目の引数（api-models-aws）にも <out>.models を渡す。
if [ -z "${PIN_ROOT:-}" ]; then echo "PIN_ROOT is required to keep the pages of removed models" >&2; exit 2; fi
python3 -I "$A/tools/retain_removed.py" prepare "$models" "$out.models" "$D/removed_models.tsv"
models="$out.models"
python3 -I "$A/tools/gen_ops.py" skills "$models" "$D/sar_full.md" "$D/sar_llms.txt" "$bc" "$D/not_published.tsv" "$out" ${topo_opt[@]+"${topo_opt[@]}"} --all > "$out.ops.log"
python3 -I "$A/tools/gen_iam.py" --refined "$out.refined.tsv" --added "$out.added.tsv" skills "$D/sar_full.md" "$D/sar_llms.txt" "$D/iam-twins/picks.tsv" "$D/iam-twins/tw" "$D/not_published.tsv" "$out" --all > "$out.iam.log"
python3 -I "$A/tools/gen_index.py" "$models" "$D/sar_full.md" "$D/sar_llms.txt" "$out" $(cut -f1 "$A/services.tsv" | tail -n +2) > "$out.index.log"
python3 -I "$A/tools/retain_removed.py" pages "$PIN_ROOT" "$out" "$D/removed_models.tsv"
python3 -I "$A/tools/make_license_draft.py" "$A/lic" "$models" "$A/LICENSE.draft.md" --skills "$out"
grep -E '^stats|no-md' "$out.ops.log"
tail -1 "$out.iam.log"; grep 'cross-check' "$out.index.log" | cut -c1-160
