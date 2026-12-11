#!/bin/bash
# Usage: bash regen.sh <scratch gcp dir> -> 2 スキル分の成果物を消して emit し直し、selfcheck する（scope 変更のたびに実行）
set -euo pipefail
S="${1:?}"; T="$S/bigquery-tools"
for pre in bigquery knowledge-catalog; do
  for d in twin twin-dropped scopes; do D="$S/$pre-$d"; [ -d "$D" ] && rm -rf "${D:?}"; done
done
for pre in bigquery knowledge-catalog; do python3 -I "$T/emit.py" "$S" "$pre"; done
for pre in bigquery knowledge-catalog; do python3 -I "$T/selfcheck.py" "$S" "$pre"; done
