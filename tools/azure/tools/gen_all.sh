#!/bin/bash
# Azure 機械生成の一括実行（layout.md v1.4）。OUT は空か存在しないディレクトリであること（再利用しない）。
# 使い方: gen_all.sh OUT [REST_FENCE=request-line] [OPS_FENCE=none]
set -euo pipefail
OUT="$1"; REST_FENCE="${2:-request-line}"; OPS_FENCE="${3:-none}"
Z=/Users/nancy/fandhe/agent-skills/agent-reference-skills/_/tools/azure
S=/private/tmp/claude-501/-Users-nancy-fandhe-agent-skills-agent-reference-skills/740f948b-85e0-476a-8ffa-f11b2e9ffd31/scratchpad/azure
if [ -e "$OUT" ] && [ -n "$(ls -A "$OUT")" ]; then echo "refusing non-empty $OUT"; exit 2; fi
mkdir -p "$OUT"
test "$(git -C "$S/specs" rev-parse HEAD)" = c3502379990ac2bf75ebc51f71327a817efa3f39
test "$(git -C "$S/docscli" rev-parse HEAD)" = e3f9c4ae51ac3f475479deb861b387b115ef43ae
test "$(git -C "$S/azdocs" rev-parse HEAD)" = 4609470fe77f0ccb730b4f23af2aa6fb40fc9ea0
test "$(git -C "$S/azurerm" rev-parse HEAD)" = 78bd7e69c273b4017d85e135a61445218ea1935c
python3 -I "$Z/tools/gen_rest.py" "$S/specs/specification" "$Z/data" "$OUT" --rest-fence "$REST_FENCE" --allow-existing
python3 -I "$Z/tools/gen_az.py" "$S/docscli/docs-ref-autogen/Latest-version/latest" "$Z/data" "$OUT" \
  --ext-index "$S/cliext/index.json" --ext-sha "$(cat "$S/cliext/sha.txt")" --allow-existing
python3 -I "$Z/tools/gen_rbac.py" "$S/azdocs/articles/role-based-access-control" "$S/docscli/docs-ref-autogen/Latest-version/latest" \
  "$Z/data" "$OUT" --ops-fence "$OPS_FENCE" --allow-existing
python3 -I "$Z/tools/gen_index.py" "$Z/data" "$OUT" --allow-existing
python3 -I "$Z/tools/gen_azurerm.py" "$S/azurerm/website/docs" "$OUT" --allow-existing
python3 -I "$Z/tools/make_license.py" "$Z/lic" "$Z/data" "$OUT"
{
  echo "# Pins of this generation ($(date +%Y-%m-%d))"
  echo
  echo "| Source | Pin |"
  echo "| --- | --- |"
  echo "| Azure/azure-rest-api-specs | $(git -C "$S/specs" rev-parse HEAD) (sparse: resource-manager / data-plane / readme / common-types / synapse/common) |"
  echo "| MicrosoftDocs/azure-docs-cli | $(git -C "$S/docscli" rev-parse HEAD) (Azure CLI 2.94.0 reference, core + extensions) |"
  echo "| Azure/azure-cli tag azure-cli-2.94.0 | eb893a4d4bcc98cd156e451234bc7ffe3bf4bd84 (version label only; the YAML above is the source) |"
  echo "| Azure/azure-cli-extensions src/index.json | $(cat "$S/cliext/sha.txt") (extension versions, reference only) |"
  echo "| MicrosoftDocs/azure-docs (RBAC) | $(git -C "$S/azdocs" rev-parse HEAD) |"
  echo "| hashicorp/terraform-provider-azurerm v5.15.0 | $(git -C "$S/azurerm" rev-parse HEAD) (website/docs, MPL-2.0) |"
  echo "| Microsoft Learn toc.json (tier-2 docs index) | Phase 0 copies in data/toc/ (retrieved 2026-12-02) |"
  echo "| fences | REST: $REST_FENCE (+ verbatim spec excerpt on types pages), RBAC provider pages: $OPS_FENCE, index / docs-index: none (No official example) |"
} > "$OUT/PINS.md"
