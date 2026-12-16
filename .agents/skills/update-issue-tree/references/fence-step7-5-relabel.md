# Step 7.5 の owner ラベル除去のフェンス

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
SCRIPT="${SKILL_DIR}/scripts/apply-owner-relabel.sh"
if [[ ! -f "${SCRIPT}" || ! -r "${SCRIPT}" ]]; then
  echo "エラー: ${SCRIPT} が無い、または読めない。停止する" >&2; exit 1
fi

ISSUE_NUMBER='<対象の issue 番号>'
PREREQ_LIST='<足す前提の番号（カンマ区切り。例 20,21）>'
APPROVED_SHA='<承認された sha256（--dry-run のときは空文字）>'
[[ "${ISSUE_NUMBER}" =~ ^[1-9][0-9]*$ ]] || { echo "エラー: ISSUE_NUMBER は正整数にする" >&2; exit 1; }
[[ "${PREREQ_LIST}" =~ ^[1-9][0-9]*(,[1-9][0-9]*){0,9}$ ]] || { echo "エラー: PREREQ_LIST は正整数のカンマ区切り（10 件まで）にする" >&2; exit 1; }
[[ "${APPROVED_SHA}" =~ ^([0-9a-f]{64})?$ ]] || { echo "エラー: APPROVED_SHA は 64 桁の小文字 16 進か空文字にする" >&2; exit 1; }
if [[ -n "${APPROVED_SHA}" ]]; then
  MODE_ARGS=(--expect-sha256 "${APPROVED_SHA}")
else
  MODE_ARGS=(--dry-run)
fi

# echo を最終コマンドにしない。非ゼロ終了はそのままフェンスの終了ステータスにする。終了コードの変数を status にしない
# （zsh では読み取り専用で、代入するとシェルごと終わる）。BASH_ENV は外して起動する
rc=0
env -u BASH_ENV bash "${SCRIPT}" --issue "${ISSUE_NUMBER}" --prereq "${PREREQ_LIST}" "${MODE_ARGS[@]}" || rc=$?
if (( rc != 0 )); then
  echo "exit=${rc}" >&2
  exit "${rc}"
fi
```
