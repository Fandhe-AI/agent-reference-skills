# Step 6: phase ラベルの同期

SKILL.md の Step 6 の手順とフェンス。

各 issue の phase ラベルが親 Phase と一致しているか確認し、不一致のラベルを修正する。

追加と削除は 1 回の `gh issue edit` にまとめる（書き込みが 1 件で済み、ラベルが一時的に無い状態も作らない）。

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

# ラベルを追加し、古いラベルを削除する
write_gap
gh issue edit "${ISSUE_NUMBER}" --add-label "phase:1" --remove-label "phase:0"
```
