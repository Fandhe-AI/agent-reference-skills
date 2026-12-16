# Step 2.5 で実行するフェンス

SKILL.md の参照の行から、節ごとに読む。各節のフェンスは原文のまま実行する（値の埋め方・止める条件は SKILL.md の該当 Step に従う）。

## ルートの OPEN を検証するフェンス

```bash
# 実行時にエージェントが単一引用符の中を実際の値へ置き換える（二重引用符にしない）
# 例: --root 123 が指定された場合 → ROOT_NUMBER='123' / --root 未指定の場合 → ROOT_NUMBER=''
ROOT_NUMBER='<--root で渡された Issue 番号（未指定なら空文字）>'
REPO='<Step 0 の対象リポジトリ（host/owner/repo）>'
[[ "${REPO}" =~ ^[A-Za-z0-9.-]+(:[0-9]{1,5})?/[A-Za-z0-9_-]+/[A-Za-z0-9._-]+$ ]] \
  || { echo "エラー: REPO は Step 0 の host/owner/repo の形式にする" >&2; exit 1; }
[[ -z "${ROOT_NUMBER}" || "${ROOT_NUMBER}" =~ ^[1-9][0-9]*$ ]] \
  || { echo "エラー: ROOT_NUMBER は正整数か空文字にする" >&2; exit 1; }

if [[ -n "${ROOT_NUMBER}" ]]; then
  ROOT_STATE=$(gh issue view "${ROOT_NUMBER}" --repo "${REPO}" --json state --jq '.state')
  if [[ "${ROOT_STATE}" != "OPEN" ]]; then
    echo "エラー: ルート issue #${ROOT_NUMBER} は OPEN ではありません (state: ${ROOT_STATE})。中止します。"
    exit 1
  fi
fi
```

## milestone 非運用リポジトリのガードのフェンス

```bash
REPO='<Step 0 の対象リポジトリ（host/owner/repo）>'
[[ "${REPO}" =~ ^[A-Za-z0-9.-]+(:[0-9]{1,5})?/[A-Za-z0-9_-]+/[A-Za-z0-9._-]+$ ]] \
  || { echo "エラー: REPO は Step 0 の host/owner/repo の形式にする" >&2; exit 1; }
HOST="${REPO%%/*}"
SLUG="${REPO#*/}"
MILESTONE_COUNT=$(gh api --hostname "${HOST}" "repos/${SLUG}/milestones?state=all" --jq 'length') \
  || { echo "エラー: milestone の一覧を取得できません。中止します。" >&2; exit 3; }
[[ "${MILESTONE_COUNT}" =~ ^[0-9]+$ ]] || { echo "エラー: milestone 件数の形が不正です" >&2; exit 3; }
# 0 かつ --milestone 未指定なら、エージェントはこのステップの残りをスキップする
echo "MILESTONE_COUNT=${MILESTONE_COUNT}"
```

## ルートの milestone を継承するフェンス

  ```bash
  ROOT_NUMBER='<--root で渡された Issue 番号>'
  REPO='<Step 0 の対象リポジトリ（host/owner/repo）>'
  [[ "${ROOT_NUMBER}" =~ ^[1-9][0-9]*$ ]] \
    || { echo "エラー: ROOT_NUMBER は正整数にする" >&2; exit 1; }
  [[ "${REPO}" =~ ^[A-Za-z0-9.-]+(:[0-9]{1,5})?/[A-Za-z0-9_-]+/[A-Za-z0-9._-]+$ ]] \
    || { echo "エラー: REPO は Step 0 の host/owner/repo の形式にする" >&2; exit 1; }
  MILESTONE_NUMBER=$(gh issue view "${ROOT_NUMBER}" --repo "${REPO}" --json milestone --jq '.milestone.number // empty') \
    || { echo "エラー: ルートの milestone を取得できません。中止します。" >&2; exit 3; }
  [[ -z "${MILESTONE_NUMBER}" || "${MILESTONE_NUMBER}" =~ ^[1-9][0-9]*$ ]] \
    || { echo "エラー: milestone 番号の形が不正です" >&2; exit 3; }
  echo "MILESTONE_NUMBER=${MILESTONE_NUMBER}"
  ```

## milestone の一覧を出すフェンス

  ```bash
  REPO='<Step 0 の対象リポジトリ（host/owner/repo）>'
  [[ "${REPO}" =~ ^[A-Za-z0-9.-]+(:[0-9]{1,5})?/[A-Za-z0-9_-]+/[A-Za-z0-9._-]+$ ]] \
    || { echo "エラー: REPO は Step 0 の host/owner/repo の形式にする" >&2; exit 1; }
  HOST="${REPO%%/*}"; SLUG="${REPO#*/}"
  gh api --hostname "${HOST}" --paginate "repos/${SLUG}/milestones?state=all" \
    --jq '.[] | "\(.number)\t\(.state)\t\(.title | @json)"'
  ```

## 新規 milestone を作成するフェンス

  ```bash
  MILESTONE_TITLE='<新規 milestone 名>'
  REPO='<Step 0 の対象リポジトリ（host/owner/repo）>'
  [[ "${REPO}" =~ ^[A-Za-z0-9.-]+(:[0-9]{1,5})?/[A-Za-z0-9_-]+/[A-Za-z0-9._-]+$ ]] \
    || { echo "エラー: REPO は Step 0 の host/owner/repo の形式にする" >&2; exit 1; }
  [[ -n "${MILESTONE_TITLE}" && "${MILESTONE_TITLE}" != '<新規 milestone 名>' ]] \
    || { echo "エラー: MILESTONE_TITLE が空か未置換です" >&2; exit 1; }
  HOST="${REPO%%/*}"; SLUG="${REPO#*/}"
  MILESTONE_NUMBER=$(gh api --hostname "${HOST}" --method POST "repos/${SLUG}/milestones" -f "title=${MILESTONE_TITLE}" --jq '.number') \
    || { echo "エラー: milestone を作成できません。中止します。" >&2; exit 3; }
  [[ "${MILESTONE_NUMBER}" =~ ^[1-9][0-9]*$ ]] \
    || { echo "エラー: 作成した milestone の番号を読めません" >&2; exit 3; }
  echo "MILESTONE_NUMBER=${MILESTONE_NUMBER}"
  ```

## ルートへ milestone を反映するフェンス

  ```bash
  ROOT_NUMBER='<--root で渡された Issue 番号>'
  MILESTONE_NUMBER='<決定した milestone 番号>'
  REPO='<Step 0 の対象リポジトリ（host/owner/repo）>'
  [[ "${ROOT_NUMBER}" =~ ^[1-9][0-9]*$ ]] \
    || { echo "エラー: ROOT_NUMBER は正整数にする" >&2; exit 1; }
  [[ "${MILESTONE_NUMBER}" =~ ^[1-9][0-9]*$ ]] \
    || { echo "エラー: MILESTONE_NUMBER は正整数にする" >&2; exit 1; }
  [[ "${REPO}" =~ ^[A-Za-z0-9.-]+(:[0-9]{1,5})?/[A-Za-z0-9_-]+/[A-Za-z0-9._-]+$ ]] \
    || { echo "エラー: REPO は Step 0 の host/owner/repo の形式にする" >&2; exit 1; }
  HOST="${REPO%%/*}"; SLUG="${REPO#*/}"
  MILESTONE=$(gh api --hostname "${HOST}" "repos/${SLUG}/milestones/${MILESTONE_NUMBER}" --jq '.title') \
    || { echo "エラー: milestone の題名を取得できません。中止します。" >&2; exit 3; }
  [[ -n "${MILESTONE}" ]] || { echo "エラー: milestone の題名が空です" >&2; exit 3; }
  gh issue edit "${ROOT_NUMBER}" --repo "${REPO}" --milestone "${MILESTONE}"
  ```
