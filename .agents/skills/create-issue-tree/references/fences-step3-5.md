# Step 3〜5 で実行するフェンス

SKILL.md の参照の行から、節ごとに読む。各節のフェンスは原文のまま実行する（値の埋め方・止める条件は SKILL.md の該当 Step に従う）。

## Step 3: ルート issue を作成するフェンス

```bash
# 実行時にエージェントが単一引用符の中を実際の値へ置き換える（二重引用符にしない）
# MILESTONE_NUMBER は Step 2.5 で決めた番号（割り当てないなら空文字）、GRANULARITY は Step 1 の出力
MILESTONE_NUMBER='<Step 2.5 で決めた milestone 番号（割り当てないなら空文字）>'
GRANULARITY='<Step 1 で出力された粒度（例 2h）>'
REPO='<Step 0 の対象リポジトリ（host/owner/repo）>'
[[ "${REPO}" =~ ^[A-Za-z0-9.-]+(:[0-9]{1,5})?/[A-Za-z0-9_-]+/[A-Za-z0-9._-]+$ ]] \
  || { echo "エラー: REPO は Step 0 の host/owner/repo の形式にする" >&2; exit 1; }
[[ -z "${MILESTONE_NUMBER}" || "${MILESTONE_NUMBER}" =~ ^[1-9][0-9]*$ ]] \
  || { echo "エラー: MILESTONE_NUMBER は正整数か空文字にする" >&2; exit 1; }
[[ "${GRANULARITY}" =~ ^[1-9][0-9]*h$ ]] \
  || { echo "エラー: GRANULARITY は正整数+h にする（例: 2h）" >&2; exit 1; }
ROOT_ARGS=(--repo "${REPO}" --title "chore: 全 open issue の Phase 別トラッキング ($(date +%Y-%m-%d))")
if [[ -n "${MILESTONE_NUMBER}" ]]; then
  HOST="${REPO%%/*}"; SLUG="${REPO#*/}"
  MILESTONE=$(gh api --hostname "${HOST}" "repos/${SLUG}/milestones/${MILESTONE_NUMBER}" --jq '.title') \
    || { echo "エラー: milestone の題名を取得できません。中止します。" >&2; exit 3; }
  [[ -n "${MILESTONE}" ]] || { echo "エラー: milestone の題名が空です" >&2; exit 3; }
  ROOT_ARGS+=(--milestone "${MILESTONE}")
fi

# gh issue create は issue URL を stdout に出力する（--json 非対応）。URL 末尾から番号を抽出する
ROOT_URL=$(gh issue create "${ROOT_ARGS[@]}" \
  --body "$(printf '<!-- granularity: %s -->\n' "${GRANULARITY}"; cat <<'EOF'
## 概要

全 open issue を Phase 別に 1 ツリーへ整理する。各 Phase 親 issue を sub-issues として紐付け。

## Phase 別実装計画

| Phase | 親 issue | 直下 | 総 open 件数 |
|-------|----------|------|-------------|
| (作成後に更新) | | | |

## 運用

- 新規 issue は起票時に Phase 親へ紐付ける
- 実行順は sub-issues リスト順が正
- closed 親の下に open issue を残置しない
- implement-issue-tree が post-order DFS で消化可能な構造を維持する
EOF
)") || { echo "エラー: ルート issue を作成できません。中止します。" >&2; exit 3; }
ROOT_NUMBER=$(printf '%s' "${ROOT_URL}" | grep -oE '([0-9]+$)') || ROOT_NUMBER=''
[[ "${ROOT_NUMBER}" =~ ^[1-9][0-9]*$ ]] \
  || { echo "エラー: ルート issue の番号を読めません: ${ROOT_URL}" >&2; exit 3; }
echo "ルート issue: ${ROOT_NUMBER}"
```

## Step 4: 作業ディレクトリを作るフェンス

```bash
# 作業ディレクトリを利用者専用（0700）で作り、パスを出力する。再実行では実行しない
umask 077
BASE="${TMPDIR:-/tmp}"
BASE="${BASE%/}"
WORK_DIR=$(mktemp -d "${BASE}/create-issue-tree.XXXXXX") \
  || { echo "エラー: 作業ディレクトリを作れない: ${BASE}" >&2; exit 1; }
if [[ ! "${WORK_DIR}" =~ ^[A-Za-z0-9_./-]+$ ]]; then
  rmdir "${WORK_DIR}"
  echo "エラー: 作業ディレクトリのパスに英数字と _./- 以外が入る: ${WORK_DIR}（TMPDIR を変えて作り直す）" >&2
  exit 1
fi
echo "WORK_DIR=${WORK_DIR}"
```

## Step 5: 起票スクリプトを起動するフェンス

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
SCRIPT="${SKILL_DIR}/scripts/create-phase-issues.sh"
if [[ ! -f "${SCRIPT}" || ! -r "${SCRIPT}" ]]; then
  echo "エラー: ${SCRIPT} が無い、または読めない。停止する" >&2; exit 1
fi
for p in "${SKILL_DIR}/scripts" "${SCRIPT}" "${SKILL_DIR}/scripts/tree-lib.sh"; do
  if [[ -L "${p}" ]]; then
    echo "エラー: ${p} が symlink。ファイル単位の symlink は扱わないため停止する" >&2; exit 1
  fi
done
ROOT_NUMBER='<ルート issue 番号>'
PHASE='<Phase 番号 N>'
SPEC_FILE='<Step 4 で書いた spec のパス（WORK_DIR/phase-N.spec.json）>'
STATE_FILE='<状態ファイルのパス（WORK_DIR/phase-N.state.jsonl。再実行でも同じパス）>'
PHASE_NUMBER_ARG='<再利用する Phase 親の番号（自動判定に任せるなら空文字）>'
REPO='<Step 0 の対象リポジトリ（host/owner/repo）>'
[[ "${REPO}" =~ ^[A-Za-z0-9.-]+(:[0-9]{1,5})?/[A-Za-z0-9_-]+/[A-Za-z0-9._-]+$ ]] \
  || { echo "エラー: REPO は Step 0 の host/owner/repo の形式にする" >&2; exit 1; }

[[ "${ROOT_NUMBER}" =~ ^[1-9][0-9]*$ ]] || { echo "エラー: ROOT_NUMBER は正整数にする" >&2; exit 1; }
[[ "${PHASE}" =~ ^[1-9][0-9]*$ ]] || { echo "エラー: PHASE は先頭 0 の無い正整数にする（01・0 は不可）" >&2; exit 1; }
[[ -z "${PHASE_NUMBER_ARG}" || "${PHASE_NUMBER_ARG}" =~ ^[1-9][0-9]*$ ]] \
  || { echo "エラー: PHASE_NUMBER_ARG は正整数か空文字にする" >&2; exit 1; }
for P in "${SPEC_FILE}" "${STATE_FILE}"; do
  [[ "${P}" =~ ^[A-Za-z0-9_./-]+$ ]] || { echo "エラー: パスは英数字と _./- だけにする: ${P}" >&2; exit 1; }
done

ARGS=(--root "${ROOT_NUMBER}" --phase "${PHASE}" --spec "${SPEC_FILE}" --state "${STATE_FILE}" --repo "${REPO}")
if [[ -n "${PHASE_NUMBER_ARG}" ]]; then
  ARGS+=(--phase-number "${PHASE_NUMBER_ARG}")
fi

# echo を最終コマンドにしない。非ゼロ終了はそのままフェンスの終了ステータスにする。BASH_ENV は外して起動する
rc=0
env -u BASH_ENV bash "${SCRIPT}" "${ARGS[@]}" || rc=$?
if (( rc != 0 )); then
  echo "exit=${rc}" >&2
  exit "${rc}"
fi
```
