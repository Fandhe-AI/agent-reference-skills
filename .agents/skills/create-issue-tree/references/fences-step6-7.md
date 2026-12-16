# Step 6・Step 7 で実行するフェンス

SKILL.md の参照の行から、節ごとに読む。各節のフェンスは原文のまま実行する（値の埋め方・止める条件は SKILL.md の該当 Step に従う）。

## Step 6: --root 経路のフェンス

```bash
# 実行時にエージェントが単一引用符の中を実際の値へ置き換える（二重引用符にしない）
SKILL_NAME='create-issue-tree'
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
SCRIPT="${SKILL_DIR}/scripts/merge-root-body.sh"
if [[ ! -f "${SCRIPT}" || ! -r "${SCRIPT}" ]]; then
  echo "エラー: ${SCRIPT} が無い、または読めない。停止する" >&2; exit 1
fi
for p in "${SKILL_DIR}/scripts" "${SCRIPT}" "${SKILL_DIR}/scripts/tree-lib.sh"; do
  if [[ -L "${p}" ]]; then
    echo "エラー: ${p} が symlink。ファイル単位の symlink は扱わないため停止する" >&2; exit 1
  fi
done
ROOT_NUMBER='<ルート issue 番号>'
GRANULARITY='<Step 1 で確定した粒度（例: 2h）>'
PHASE='<Step 5 で起票した Phase 番号 N>'
PHASE_NUMBER='<Step 5 の最終行 phase_number= の値>'

[[ "${ROOT_NUMBER}" =~ ^[1-9][0-9]*$ ]] || { echo "エラー: ROOT_NUMBER は正整数にする" >&2; exit 1; }
[[ "${GRANULARITY}" =~ ^[1-9][0-9]*h$ ]] || { echo "エラー: GRANULARITY は正整数+h にする（例: 2h）" >&2; exit 1; }
[[ "${PHASE}" =~ ^[1-9][0-9]*$ ]] || { echo "エラー: PHASE は先頭 0 の無い正整数にする（01・0 は不可）" >&2; exit 1; }
[[ "${PHASE_NUMBER}" =~ ^[1-9][0-9]*$ ]] || { echo "エラー: PHASE_NUMBER は正整数にする" >&2; exit 1; }
: "${ROOT_NUMBER:?ROOT_NUMBER 未設定}" "${GRANULARITY:?GRANULARITY 未設定}" \
  "${PHASE:?PHASE 未設定}" "${PHASE_NUMBER:?PHASE_NUMBER 未設定}"
STATE_FILE='<Step 5 に渡した状態ファイルのパス（どの Phase のものでもよい）>'
[[ "${STATE_FILE}" =~ ^[A-Za-z0-9_./-]+$ && -f "${STATE_FILE}" ]] \
  || { echo "エラー: 状態ファイルは英数字と _./- だけの既存のファイルにする: ${STATE_FILE}" >&2; exit 1; }
REPO=$(jq -rs '.[0].repo // empty' <"${STATE_FILE}") || { echo "エラー: 状態ファイルを読めない" >&2; exit 1; }
STATE_ROOT=$(jq -rs '.[0].root // empty' <"${STATE_FILE}") || { echo "エラー: 状態ファイルを読めない" >&2; exit 1; }
[[ "${REPO}" =~ ^[A-Za-z0-9.-]+(:[0-9]{1,5})?/[A-Za-z0-9_-]+/[A-Za-z0-9._-]+$ ]] \
  || { echo "エラー: 状態ファイルの対象リポジトリが不正: ${REPO}" >&2; exit 1; }
[[ "${STATE_ROOT}" == "${ROOT_NUMBER}" ]] \
  || { echo "エラー: 状態ファイルのルート（${STATE_ROOT}）と ROOT_NUMBER（${ROOT_NUMBER}）が違う" >&2; exit 1; }

# echo を最終コマンドにしない。非ゼロ終了はそのままフェンスの終了ステータスにする。BASH_ENV は外して起動する
rc=0
env -u BASH_ENV bash "${SCRIPT}" --root "${ROOT_NUMBER}" --granularity "${GRANULARITY}" \
  --phase "${PHASE}" --phase-number "${PHASE_NUMBER}" --repo "${REPO}" || rc=$?
if (( rc != 0 )); then
  echo "exit=${rc}" >&2
  exit "${rc}"
fi
```

## Step 6: 新規作成経路のフェンス

```bash
# 実行時にエージェントが単一引用符の中を実際の値へ置き換える（二重引用符にしない）
SKILL_NAME='create-issue-tree'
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
SCRIPT="${SKILL_DIR}/scripts/create-root-body.sh"
if [[ ! -f "${SCRIPT}" || ! -r "${SCRIPT}" ]]; then
  echo "エラー: ${SCRIPT} が無い、または読めない。停止する" >&2; exit 1
fi
for p in "${SKILL_DIR}/scripts" "${SCRIPT}" "${SKILL_DIR}/scripts/tree-lib.sh"; do
  if [[ -L "${p}" ]]; then
    echo "エラー: ${p} が symlink。ファイル単位の symlink は扱わないため停止する" >&2; exit 1
  fi
done
ROOT_NUMBER='<ルート issue 番号>'
GRANULARITY='<Step 1 で確定した粒度（例: 2h）>'

[[ "${ROOT_NUMBER}" =~ ^[1-9][0-9]*$ ]] || { echo "エラー: ROOT_NUMBER は正整数にする" >&2; exit 1; }
[[ "${GRANULARITY}" =~ ^[1-9][0-9]*h$ ]] || { echo "エラー: GRANULARITY は正整数+h にする（例: 2h）" >&2; exit 1; }
: "${ROOT_NUMBER:?ROOT_NUMBER 未設定}" "${GRANULARITY:?GRANULARITY 未設定}"
STATE_FILE='<Step 5 に渡した状態ファイルのパス（どの Phase のものでもよい）>'
[[ "${STATE_FILE}" =~ ^[A-Za-z0-9_./-]+$ && -f "${STATE_FILE}" ]] \
  || { echo "エラー: 状態ファイルは英数字と _./- だけの既存のファイルにする: ${STATE_FILE}" >&2; exit 1; }
REPO=$(jq -rs '.[0].repo // empty' <"${STATE_FILE}") || { echo "エラー: 状態ファイルを読めない" >&2; exit 1; }
STATE_ROOT=$(jq -rs '.[0].root // empty' <"${STATE_FILE}") || { echo "エラー: 状態ファイルを読めない" >&2; exit 1; }
[[ "${REPO}" =~ ^[A-Za-z0-9.-]+(:[0-9]{1,5})?/[A-Za-z0-9_-]+/[A-Za-z0-9._-]+$ ]] \
  || { echo "エラー: 状態ファイルの対象リポジトリが不正: ${REPO}" >&2; exit 1; }
[[ "${STATE_ROOT}" == "${ROOT_NUMBER}" ]] \
  || { echo "エラー: 状態ファイルのルート（${STATE_ROOT}）と ROOT_NUMBER（${ROOT_NUMBER}）が違う" >&2; exit 1; }

# echo を最終コマンドにしない。非ゼロ終了はそのままフェンスの終了ステータスにする。BASH_ENV は外して起動する
rc=0
env -u BASH_ENV bash "${SCRIPT}" --root "${ROOT_NUMBER}" --granularity "${GRANULARITY}" --repo "${REPO}" || rc=$?
if (( rc != 0 )); then
  echo "exit=${rc}" >&2
  exit "${rc}"
fi
```

## Step 7: 人の作業の表を出すフェンス

```bash
# 実行時にエージェントが単一引用符の中を実際の値へ置き換える（二重引用符にしない）。GitHub へは書き込まない
SKILL_NAME='create-issue-tree'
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
SCRIPT="${SKILL_DIR}/scripts/human-blockers.sh"
if [[ ! -f "${SCRIPT}" || ! -r "${SCRIPT}" ]]; then
  echo "エラー: ${SCRIPT} が無い、または読めない。停止する" >&2; exit 1
fi
for p in "${SKILL_DIR}/scripts" "${SCRIPT}" "${SKILL_DIR}/scripts/tree-lib.sh" "${SKILL_DIR}/scripts/declared-deps-filter.jq"; do
  if [[ -L "${p}" ]]; then
    echo "エラー: ${p} が symlink。ファイル単位の symlink は扱わないため停止する" >&2; exit 1
  fi
done
STATE_FILE='<Step 5 に渡した状態ファイルのパス（どの Phase のものでもよい）>'
PAGE_OFFSET='<取得するページの開始位置（初回は 0、2 回目以降は前回の最終行の next の値）>'

JQ=""
if [[ -n "${ZSH_VERSION:-}" ]]; then JQ="$(whence -p jq 2>/dev/null)" || JQ=""; else JQ="$(type -P jq 2>/dev/null)" || JQ=""; fi
[[ "${JQ}" == /* && -x "${JQ}" ]] || { echo "エラー: jq が見つからない" >&2; exit 2; }
[[ "${STATE_FILE}" =~ ^[A-Za-z0-9_./-]+$ && -f "${STATE_FILE}" ]] \
  || { echo "エラー: パスは英数字と _./- だけの既存のファイルにする: ${STATE_FILE}" >&2; exit 1; }
REPO=$("${JQ}" -rs '.[0].repo // empty' <"${STATE_FILE}") || { echo "エラー: 状態ファイルを読めない" >&2; exit 1; }
ROOT=$("${JQ}" -rs '.[0].root // empty' <"${STATE_FILE}") || { echo "エラー: 状態ファイルを読めない" >&2; exit 1; }
( : "${REPO:?状態ファイルに repo が無い}" "${ROOT:?状態ファイルに root が無い}" ) || exit 1
[[ "${REPO}" =~ ^[A-Za-z0-9.-]+(:[0-9]{1,5})?/[A-Za-z0-9_-]+/[A-Za-z0-9._-]+$ ]] \
  || { echo "エラー: 状態ファイルの対象リポジトリが不正: ${REPO}" >&2; exit 1; }
[[ "${ROOT}" =~ ^[1-9][0-9]*$ ]] || { echo "エラー: 状態ファイルのルートの番号が不正" >&2; exit 1; }
[[ "${PAGE_OFFSET}" =~ ^(0|[1-9][0-9]*)$ ]] || { echo "エラー: PAGE_OFFSET は 0 以上の整数にする" >&2; exit 1; }

# echo を最終コマンドにしない。非ゼロ終了はそのままフェンスの終了ステータスにする。終了コードの変数を status にしない
rc=0
env -u BASH_ENV bash "${SCRIPT}" --root "${ROOT}" --repo "${REPO}" --offset "${PAGE_OFFSET}" --max-bytes 16000 || rc=$?
if (( rc != 0 )); then
  echo "exit=${rc}" >&2
  exit "${rc}"
fi
```
