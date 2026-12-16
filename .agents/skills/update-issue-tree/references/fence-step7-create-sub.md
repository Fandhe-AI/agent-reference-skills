# Step 7 の sub-issue 作成のフェンス

```bash
ISSUE_NUMBER='<分解元の issue 番号>'
PHASE_LABEL='<phase:N>'
SUB_OWNER_LABEL='<空文字、または owner:human>'
fail() { echo "エラー: $1" >&2; exit 1; }

case "${ISSUE_NUMBER}" in ''|*[!0-9]*|0*) fail "ISSUE_NUMBER が正整数でない" ;; esac
case "${PHASE_LABEL}" in
  phase:*) PHASE_DIGITS="${PHASE_LABEL#phase:}"
    case "${PHASE_DIGITS}" in ''|*[!0-9]*) fail "PHASE_LABEL が phase:<数字> でない" ;; esac ;;
  *) fail "PHASE_LABEL が phase:<数字> でない" ;;
esac
case "${SUB_OWNER_LABEL}" in
  ''|owner:human) ;;
  *) fail "SUB_OWNER_LABEL は空か owner:human だけ" ;;
esac
# 書き込みどうしの間隔（秒）。0〜60 の整数だけを許す（既定 1。0 は待たないのでテスト専用）。gh を呼ぶ前に検証する
WRITE_INTERVAL="${WRITE_INTERVAL_SEC-1}"
[ -n "${WRITE_INTERVAL}" ] || WRITE_INTERVAL=1
case "${WRITE_INTERVAL}" in
  [0-9]|[0-5][0-9]|60) ;;
  *) fail "WRITE_INTERVAL_SEC は 0〜60 の整数にする" ;;
esac
# 書き込み（gh label create・gh issue create・gh api --method POST）の直前に呼ぶ
write_gap() { [ "${WRITE_INTERVAL}" = 0 ] || sleep "${WRITE_INTERVAL}"; }

WORK_DIR=$(mktemp -d) || fail "mktemp -d に失敗した"
[ -n "${WORK_DIR}" ] && [ -d "${WORK_DIR}" ] || fail "作業ディレクトリを確かめられない"
trap 'rm -rf "${WORK_DIR}"' EXIT

cat > "${WORK_DIR}/title" <<'SUB_TITLE_EOF' || fail "題名ファイルを書けない"
feat: サブタスク名
SUB_TITLE_EOF
cat > "${WORK_DIR}/body" <<'SUB_BODY_EOF' || fail "本文ファイルを書けない"
## 概要

サブタスクの内容。
SUB_BODY_EOF

[ "$(grep -c '' "${WORK_DIR}/title")" = "1" ] || fail "題名が 1 行でない"
IFS= read -r SUB_TITLE < "${WORK_DIR}/title" || fail "題名を読めない"
case "${SUB_TITLE}" in *[![:space:]]*) ;; *) fail "題名が空" ;; esac
[ -s "${WORK_DIR}/body" ] || fail "本文が空"

write_gap
gh label create "${PHASE_LABEL}" --color "0075ca" >/dev/null 2>&1 || true
if [ -n "${SUB_OWNER_LABEL}" ]; then
  if ! gh api "repos/{owner}/{repo}/labels/owner%3Ahuman" >/dev/null 2>&1; then
    write_gap
    gh label create "owner:human" --color "d93f0b" >/dev/null 2>&1 || true
    gh api "repos/{owner}/{repo}/labels/owner%3Ahuman" >/dev/null 2>&1 \
      || fail "owner:human ラベルを用意できない。起票しない"
  fi
fi

SUB_ARGS=(--title "${SUB_TITLE}" --label "${PHASE_LABEL}" --body-file "${WORK_DIR}/body")
if [ -n "${SUB_OWNER_LABEL}" ]; then SUB_ARGS+=(--label "${SUB_OWNER_LABEL}"); fi
write_gap
SUB_URL=$(gh issue create "${SUB_ARGS[@]}"); rc=$?
[ "${rc}" -eq 0 ] || fail "gh issue create が exit ${rc}。ラベル無しで作り直さない"
case "${SUB_URL}" in
  *[[:space:]]*) fail "作成の出力が URL 1 つでない" ;;
  https://*/issues/*) ;;
  *) fail "作成の出力が issue の URL でない" ;;
esac
SUB_NUMBER="${SUB_URL##*/}"
case "${SUB_NUMBER}" in ''|*[!0-9]*|0*) fail "作成した issue の番号を取れない" ;; esac

# 作成後の失敗は、作成済みの番号を出して止まる（作成をやり直さない）
SUB_ID=$(gh api "repos/{owner}/{repo}/issues/${SUB_NUMBER}" --jq '.id'); rc=$?
case "${SUB_ID}" in ''|*[!0-9]*|0*) rc=1 ;; esac
[ "${rc}" -eq 0 ] || fail "作成済み #${SUB_NUMBER} は親に紐付いていない（id を取れない）。作成をやり直さず Step 9 へ"
write_gap
gh api --method POST "repos/{owner}/{repo}/issues/${ISSUE_NUMBER}/sub_issues" \
  -F "sub_issue_id=${SUB_ID}" >/dev/null; rc=$?
[ "${rc}" -eq 0 ] || fail "作成済み #${SUB_NUMBER} は親に紐付いていない（POST が exit ${rc}）。作成をやり直さず Step 9 へ"
echo "result=split-linked parent=${ISSUE_NUMBER} sub=${SUB_NUMBER} owner=${SUB_OWNER_LABEL:--}"
```
