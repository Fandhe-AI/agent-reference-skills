# Step 5: 新 Phase 親の新設

SKILL.md の Step 5 の手順とフェンス。

既存 Phase に収まらない新規タスクが多い場合、新 Phase 親 issue を作成してルートへ紐付ける。
（この POST は `reassign-sub-issue.sh` を使わない。たった今作成した、親を持たないことが
自明な issue への単発 POST であり、DELETE パス・冪等性判定の対象外のため）

```bash
# 書き込みどうしの間隔（秒）。0〜60 の整数だけを許す（既定 1。0 は待たないのでテスト専用）。gh を呼ぶ前に検証する
WRITE_INTERVAL="${WRITE_INTERVAL_SEC-1}"
[ -n "${WRITE_INTERVAL}" ] || WRITE_INTERVAL=1
case "${WRITE_INTERVAL}" in
  [0-9]|[0-5][0-9]|60) ;;
  *) echo "エラー: WRITE_INTERVAL_SEC は 0〜60 の整数にする（gh は呼んでいない）" >&2; exit 1 ;;
esac
# 書き込み（gh label create・gh issue create・gh issue edit・gh api --method POST）の直前に呼ぶ
write_gap() { [ "${WRITE_INTERVAL}" = 0 ] || sleep "${WRITE_INTERVAL}"; }

# phase ラベルが存在しないリポジトリでは issue 作成が失敗するため、必ず事前作成する
# （作成済みの場合は失敗を無視して続行する）
write_gap
gh label create "phase:N" --color "0075ca" 2>/dev/null || true

# gh issue create は URL を出力する（--json 非対応）。URL 末尾から番号を抽出する
write_gap
NEW_PHASE_URL=$(gh issue create \
  --title "feat(phase-N): Phase N タイトル" \
  --label "phase:N" \
  --body "$(cat <<'EOF'
## 概要

Phase N の実装タスクをまとめる親 issue。

## タスク一覧

| Issue | タイトル | 分解 |
|-------|---------|------|
EOF
)")
NEW_PHASE_NUMBER=$(printf '%s' "${NEW_PHASE_URL}" | grep -oE '([0-9]+$)')

# ルートへ紐付け。sub_issue_id は issue 番号ではなく database id を渡す（GitHub sub-issues API 仕様）
NEW_PHASE_ID=$(gh api "repos/{owner}/{repo}/issues/${NEW_PHASE_NUMBER}" --jq '.id')
write_gap
gh api \
  --method POST \
  "repos/{owner}/{repo}/issues/${ROOT_NUMBER}/sub_issues" \
  -F "sub_issue_id=${NEW_PHASE_ID}"
```
