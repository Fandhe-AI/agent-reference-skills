# Step 9 の人手の待ち行列のフェンス

```bash
# 実行時にエージェントが単一引用符の中を実際の値へ置き換える（二重引用符にしない）。GitHub へは書き込まない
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
SCRIPT="${SKILL_DIR}/scripts/human-blockers.sh"
if [[ ! -f "${SCRIPT}" || ! -r "${SCRIPT}" ]]; then
  echo "エラー: ${SCRIPT} が無い、または読めない。停止する" >&2; exit 1
fi

ROOT_NUMBER='<ルート issue 番号（Step 1 で確定した値）>'
PAGE_OFFSET='<取得するページの開始位置（初回は 0、2 回目以降は前回の最終行の next の値）>'

# jq と gh はこのフェンス自身も使う。無ければスクリプトの前提不備と同じ exit 2 にする（引数の不正の exit 1 と分ける）
command -v jq >/dev/null 2>&1 || { echo "エラー: jq が見つからない" >&2; exit 2; }
command -v gh >/dev/null 2>&1 || { echo "エラー: gh が見つからない" >&2; exit 2; }
[[ "${ROOT_NUMBER}" =~ ^[1-9][0-9]*$ ]] || { echo "エラー: ROOT_NUMBER は正整数にする" >&2; exit 1; }
[[ "${PAGE_OFFSET}" =~ ^(0|[1-9][0-9]*)$ ]] || { echo "エラー: PAGE_OFFSET は 0 以上の整数にする" >&2; exit 1; }

# 対象リポジトリは Step 1〜8 と同じ gh api の {owner}/{repo} の解決と既定のホストで読む（gh repo view は使わない）。
# host は応答の html_url のホスト。応答は非信頼データなので、host/owner/repo の形を確かめてから渡す
# （owner の _ は Enterprise Managed Users の login。host は名前と任意のポート）。形の検査は PATH の jq で行う（gh の --jq に載せない）
REPO_JSON=$(gh api "repos/{owner}/{repo}") \
  || { echo "エラー: 対象リポジトリを決められない（gh api repos/{owner}/{repo} が失敗）" >&2; exit 3; }
# 応答は -s で 1 つの配列として読み、JSON 値がちょうど 1 つのオブジェクトのときだけ検査する（値ごとに読むと、正しい値の後に欠けた値が続いても前者の結果だけが残る）
REPO=$(printf '%s' "${REPO_JSON}" | jq -rs '
  if length != 1 or (.[0] | type) != "object" then "" else .[0] |
  (.full_name // "") as $s
  | ([.html_url | strings | capture("^https://(?<h>[A-Za-z0-9]([A-Za-z0-9.-]*[A-Za-z0-9])?(:[0-9]{1,5})?)/(?<s>[^/]+/[^/]+)$")] | .[0]) as $c
  | if ($s | type) == "string" and ($s | test("^[A-Za-z0-9]([A-Za-z0-9_-]{0,62}[A-Za-z0-9])?/[A-Za-z0-9._-]{1,100}$"))
      and ($s | test("/\\.{1,2}$") | not) and $c != null and (($c.s | ascii_downcase) == ($s | ascii_downcase))
    then "\($c.h)/\($s)" else "" end end' 2>/dev/null) || REPO=''
[[ "${REPO}" =~ ^[A-Za-z0-9.-]+(:[0-9]{1,5})?/[A-Za-z0-9_-]+/[A-Za-z0-9._-]+$ ]] \
  || { echo "エラー: gh api repos/{owner}/{repo} の応答から対象リポジトリ（host/owner/repo）を読めない" >&2; exit 3; }

# echo を最終コマンドにしない。非ゼロ終了はそのままフェンスの終了ステータスにする。終了コードの変数を status にしない
# （zsh では読み取り専用で、代入するとシェルごと終わる）。BASH_ENV（非対話の bash が起動時に読み込むファイル）は外して起動する
# 却下・取りやめで閉じた前提の棚卸し（--rejected。初回のページ PAGE_OFFSET=0 のときだけ、人手の行より前に出す）。失敗しても人手の待ち行列は
# 止めず、この節だけを「未計測」にする（stderr に rejected=unmeasured を出す。exit 1〜3 は human-blockers-output.md の終了コード表と同じ意味。stdout は汚さない）
if [[ "${PAGE_OFFSET}" == "0" ]]; then
  rrc=0
  env -u BASH_ENV bash "${SCRIPT}" --root "${ROOT_NUMBER}" --repo "${REPO}" --rejected --max-bytes 6000 || rrc=$?
  if (( rrc != 0 )); then
    echo "rejected=unmeasured exit=${rrc}" >&2
  fi
fi
rc=0
env -u BASH_ENV bash "${SCRIPT}" --root "${ROOT_NUMBER}" --repo "${REPO}" --offset "${PAGE_OFFSET}" --max-bytes 16000 || rc=$?
if (( rc != 0 )); then
  echo "exit=${rc}" >&2
  exit "${rc}"
fi
```
