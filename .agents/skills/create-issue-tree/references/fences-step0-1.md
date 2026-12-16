# Step 0・Step 1 で実行するフェンス

SKILL.md の参照の行から、節ごとに読む。各節のフェンスは原文のまま実行する（値の埋め方・止める条件は SKILL.md の該当 Step に従う）。

## Step 0: 対象リポジトリを確定するフェンス

```bash
bash -c 'type -P jq >/dev/null' || { echo "エラー: 外部の jq が見つからない。最初の書き込みの前に止める" >&2; exit 2; }
REPO_JSON=$(gh repo view --json nameWithOwner,url) || { echo "エラー: 対象リポジトリを決められない（gh repo view が失敗）" >&2; exit 3; }
REPO=$(printf '%s' "${REPO_JSON}" | jq -r '
  (.nameWithOwner // "") as $s
  | ([.url | strings | capture("^https://(?<h>[A-Za-z0-9]([A-Za-z0-9.-]*[A-Za-z0-9])?(:[0-9]{1,5})?)/(?<s>[^/]+/[^/]+)$")] | .[0]) as $c
  | if $c != null and ($s | type) == "string" and (($c.s | ascii_downcase) == ($s | ascii_downcase)) then "\($c.h)/\($s)" else "" end') || REPO=''
[[ "${REPO}" =~ ^[A-Za-z0-9.-]+(:[0-9]{1,5})?/[A-Za-z0-9_-]+/[A-Za-z0-9._-]+$ ]] \
  || { echo "エラー: 対象リポジトリ（host/owner/repo）を読めない" >&2; exit 1; }
echo "対象リポジトリ: ${REPO}"
```

## Step 1: 範囲外 Phase の決定 issue を探すフェンス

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
SCRIPT="${SKILL_DIR}/scripts/list-decision-issues.sh"
if [[ ! -f "${SCRIPT}" || ! -r "${SCRIPT}" ]]; then
  echo "エラー: ${SCRIPT} が無い、または読めない。停止する" >&2; exit 1
fi
for p in "${SKILL_DIR}/scripts" "${SCRIPT}" "${SKILL_DIR}/scripts/tree-lib.sh"; do
  if [[ -L "${p}" ]]; then
    echo "エラー: ${p} が symlink。ファイル単位の symlink は扱わないため停止する" >&2; exit 1
  fi
done
ROOT_NUMBER='<--root で渡された Issue 番号>'
[[ "${ROOT_NUMBER}" =~ ^[1-9][0-9]*$ ]] || { echo "エラー: ROOT_NUMBER は正整数にする" >&2; exit 1; }
REPO='<Step 0 の対象リポジトリ（host/owner/repo）>'
[[ "${REPO}" =~ ^[A-Za-z0-9.-]+(:[0-9]{1,5})?/[A-Za-z0-9_-]+/[A-Za-z0-9._-]+$ ]] \
  || { echo "エラー: REPO は Step 0 の host/owner/repo の形式にする" >&2; exit 1; }

# echo を最終コマンドにしない。非ゼロ終了はそのままフェンスの終了ステータスにする。BASH_ENV は外して起動する
rc=0
env -u BASH_ENV bash "${SCRIPT}" --root "${ROOT_NUMBER}" --repo "${REPO}" || rc=$?
if (( rc != 0 )); then
  echo "exit=${rc}" >&2
fi
(exit "${rc}")
```

## Step 1: 粒度基準を確定するフェンス

```bash
# 実行時にエージェントが単一引用符の中を実際の値へ置き換える（二重引用符にしない）
# 例: --granularity 4h が指定された場合 → GRANULARITY_ARG='4h' / 未指定の場合は空文字
GRANULARITY_ARG='<--granularity で渡された時間（未指定なら空文字）>'
ROOT_ARG='<--root で渡された Issue 番号（未指定なら空文字）>'
REPO='<Step 0 の対象リポジトリ（host/owner/repo）>'
[[ "${REPO}" =~ ^[A-Za-z0-9.-]+(:[0-9]{1,5})?/[A-Za-z0-9_-]+/[A-Za-z0-9._-]+$ ]] \
  || { echo "エラー: REPO は Step 0 の host/owner/repo の形式にする" >&2; exit 1; }
[[ -z "${ROOT_ARG}" || "${ROOT_ARG}" =~ ^[1-9][0-9]*$ ]] \
  || { echo "エラー: --root の値は正整数にする" >&2; exit 1; }
[[ -z "${GRANULARITY_ARG}" || "${GRANULARITY_ARG}" =~ ^[1-9][0-9]*h$ ]] \
  || { echo "エラー: --granularity の値は正整数+h にする（例 2h）" >&2; exit 1; }

if [[ -n "${GRANULARITY_ARG}" ]]; then
  GRANULARITY="${GRANULARITY_ARG}"
  GRANULARITY_SOURCE="--granularity 引数"
elif [[ -n "${ROOT_ARG}" ]]; then
  ROOT_BODY=$(gh issue view "${ROOT_ARG}" --repo "${REPO}" --json body --jq '.body') \
    || { echo "エラー: ルート issue #${ROOT_ARG} の本文を取得できません。粒度を既定へ倒さず中止します。"; exit 1; }
  ROOT_GRANULARITY=$(printf '%s\n' "${ROOT_BODY}" \
    | grep -oE '<!-- granularity: [1-9][0-9]*h -->' | head -1 | grep -oE '[1-9][0-9]*h' || true)
  if [[ -n "${ROOT_GRANULARITY}" ]]; then
    GRANULARITY="${ROOT_GRANULARITY}"
    GRANULARITY_SOURCE="ルート issue #${ROOT_ARG} のマーカー"
  else
    GRANULARITY="2h"
    GRANULARITY_SOURCE="既定値"
  fi
else
  GRANULARITY="2h"
  GRANULARITY_SOURCE="既定値"
fi

if ! printf '%s' "${GRANULARITY}" | grep -qE '(^[1-9][0-9]*h$)'; then
  echo "エラー: --granularity の値 '${GRANULARITY}' は不正です（許可: 正整数+h、例 2h）。中止します。"
  exit 1
fi

echo "粒度基準: ${GRANULARITY}（由来: ${GRANULARITY_SOURCE}）"
```
