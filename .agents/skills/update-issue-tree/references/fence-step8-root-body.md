# Step 8 のルート本文更新のフェンス

```bash
# 実行時にエージェントが単一引用符の中を実際の値へ置き換える（二重引用符にしない）
SKILL_NAME='update-issue-tree'
SKILL_DIR='<このスキルの SKILL.md があるディレクトリの絶対パス>'
case "${SKILL_DIR}" in
  /*) ;;
  *) echo "エラー: SKILL_DIR が絶対パスでない。SKILL.md の場所を確かめられないため停止する" >&2; exit 1 ;;
esac
case "${SKILL_DIR}" in
  *'<'*|*'>'*|*$'\n'*|*/../*|*/..|*/./*|*/.)
    echo "エラー: SKILL_DIR に未置換・改行・.. / . の成分がある。停止する" >&2; exit 1 ;;
esac
SKILL_DIR="${SKILL_DIR%/}"
if [[ "${SKILL_DIR##*/}" != "${SKILL_NAME}" ]]; then
  echo "エラー: SKILL_DIR のディレクトリ名が ${SKILL_NAME} と一致しない。停止する" >&2; exit 1
fi
if [[ ! -f "${SKILL_DIR}/SKILL.md" ]]; then
  echo "エラー: ${SKILL_DIR}/SKILL.md が無い。停止する" >&2; exit 1
fi
SCRIPT="${SKILL_DIR}/scripts/update-root-body.sh"
if [[ ! -f "${SCRIPT}" || ! -r "${SCRIPT}" ]]; then
  echo "エラー: ${SCRIPT} が無い、または読めない。停止する" >&2; exit 1
fi

# Step 1〜7 の確定値。未設定ならここで停止する（プレースホルダーを本文へ流さない）
: "${ROOT_NUMBER:?}" "${GRANULARITY:?}" "${REASSIGNED_COUNT:?}" "${ORPHAN_COUNT:?}" \
  "${LABEL_SYNC_COUNT:?}" "${NEW_PHASE_COUNT:?}" "${SPLIT_COUNT:?}"

# echo を最終コマンドにしない。非ゼロ終了はそのままフェンスの終了ステータスにする。BASH_ENV は外して起動する
rc=0
env -u BASH_ENV bash "${SCRIPT}" \
  --root "${ROOT_NUMBER}" --granularity "${GRANULARITY}" \
  --reassigned "${REASSIGNED_COUNT}" --orphans "${ORPHAN_COUNT}" \
  --labels "${LABEL_SYNC_COUNT}" --new-phases "${NEW_PHASE_COUNT}" \
  --split "${SPLIT_COUNT}" || rc=$?
if (( rc != 0 )); then
  echo "exit=${rc}" >&2
  exit "${rc}"
fi
```
