#!/bin/bash
# Usage: bash regen.sh <scratch gcp dir> -> 3 スキル分の成果物を消して emit し直し、selfcheck する（scope 変更のたびに実行）
set -euo pipefail
S="${1:?}"; T="$S/agent-platform-tools"
for pre in agent-platform agent-search gemini-enterprise-cx; do
  for d in twin twin-dropped scopes; do D="$S/$pre-$d"; [ -d "$D" ] && rm -rf "${D:?}"; done
done
for pre in agent-platform agent-search gemini-enterprise-cx; do python3 -I "$T/emit.py" "$S" "$pre"; done
for pre in agent-platform agent-search gemini-enterprise-cx; do python3 -I "$T/selfcheck.py" "$S" "$pre"; done
