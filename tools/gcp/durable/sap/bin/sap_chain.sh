#!/bin/bash
# gcp-sap / gcp-sap-apps の手書き分割 PR を idx 順に「作成 → CI 待ち → 分割由来の P2 を解決 → 指摘なしならマージ」する。
# usage: sap_chain.sh SKILL FIRST LAST     （ログは durable/sap/chain-<skill>.log に追記）
# 前提: plan は _/tools/gcp/out/plan-all-<skill>.json（durable/sap/ にも凍結コピー）。部分版 SKILL.md は refresh_pr.sh が作る。
# 2 スキルを並行で流すため、ブランチ作成と refresh は mkchain と同じ $B/.wt.lock で直列化する。
# 作成前の検査: main を土台にしていること・差分 340KB 未満・秘密情報パターンの非プレースホルダー一致が
# durable/sap/secret-reviewed.txt（値の形を確認済みの file:line）だけであること。どれかに外れたら PR を作らずに止める。
# 指摘（resolve_split.sh が残した OPEN）・CI 失敗・CLEAN でない状態でも止める。止まったら main が調べて直し、同じ idx から再実行する。
SS=<SCRATCH>
B=$SS/bin
R=<REPO_ROOT>
D=$R/_/tools/gcp/durable/sap
REPO=Fandhe-AI/agent-reference-skills
sk=${1:?skill}; first=${2:?first}; last=${3:?last}
# このセッションでは SSH 鍵が使えない（git@github.com: Permission denied）。リポジトリの設定は変えず、
# 本スクリプトと子プロセス（make_pr.py / refresh_pr.sh）の git だけを HTTPS + gh の認証情報に向ける
export GIT_CONFIG_COUNT=2 GIT_CONFIG_KEY_0=url.https://github.com/.insteadOf GIT_CONFIG_VALUE_0=git@github.com: \
  GIT_CONFIG_KEY_1=credential.helper GIT_CONFIG_VALUE_1='!gh auth git-credential'
P=_/tools/gcp/out/plan-all-$sk.json
cd "$R" || exit 1
N=$(python3 -I -c 'import json,sys;print(len(json.load(open(sys.argv[1]))))' "$P")
for ((i=first;i<=last;i++)); do
  br=feat/$sk-gen$i
  lst=$(gh pr list --repo "$REPO" --head "$br" --state all --json number,state -q '.[]|select(.state!="CLOSED")|.number') || { echo "STOP: gh pr list $i failed"; exit 0; }
  n=$(printf '%s\n' "$lst" | head -1)
  if [ -z "$n" ]; then
    until mkdir "$B/.wt.lock" 2>/dev/null; do sleep 5; done
    git checkout -q main && [ -z "$(git status --short --untracked-files=no)" ] || { rmdir "$B/.wt.lock"; echo "STOP: worktree not clean"; exit 0; }
    python3 -I _/tools/gcp/make_pr.py "$sk" _/tools/gcp/out "$P" "$i" --label 'リファレンス' --no-pr > "$D/make-$sk-$i.log" 2>&1; rc=$?
    git checkout -q main
    if [ $rc = 0 ]; then
      SKILL=$sk bash "$B/refresh_pr.sh" "$i" "feat($sk): 部分版 SKILL.md を収録済みカテゴリに合わせる" 2>&1 | tail -3
      rc=${PIPESTATUS[0]}
    fi
    git checkout -q main
    rmdir "$B/.wt.lock"
    [ "$rc" = 0 ] || { echo "STOP: create $i failed rc=$rc"; exit 0; }
    git fetch -q origin || { echo "STOP: fetch failed"; exit 0; }
    git merge-base --is-ancestor origin/main "origin/$br" || { echo "STOP: $br not based on main"; exit 0; }
    dif="$D/diff-$sk-$i.diff"
    git diff --diff-filter=ACMR "origin/main...origin/$br" > "$dif" || { echo "STOP: git diff failed"; exit 0; }
    sz=$(wc -c < "$dif" | tr -d ' ')
    echo "idx $i diff bytes $sz"
    [ "$sz" -lt 340000 ] || { echo "STOP: diff too large ($sz)"; exit 0; }
    gate=$(python3 -I "$R/_/tools/gcp/durable/bin-2026-12-01/secret_gate.py" < "$dif"); grc=$?
    # 検査が正常に終わったと認めるのは、件数の 2 行がそろい、終了コードと REVIEW 行の有無が合うとき（0 = 無し、1 = あり）だけ。
    # Python は構文エラーや未捕捉の例外でも 1 で終わるので、終了コードだけでは判断しない
    rev=$(printf '%s\n' "$gate" | sed -n 's/^  REVIEW //p')
    case "$grc:${rev:+review}" in 0:|1:review) ;; *) echo "STOP: secret_gate error rc=$grc"; exit 0;; esac
    { grep -qE '^secret-pattern hits [0-9]+ non-placeholder [0-9]+$' <<< "$gate" && grep -qE '^key-format hits [0-9]+$' <<< "$gate"; } || { echo "STOP: secret_gate summary missing rc=$grc"; exit 0; }
    printf '%s\n' "$gate" | head -2
    if [ -n "$rev" ]; then
      rc=0; unk=$(grep -vxF -f "$D/secret-reviewed.txt" <<< "$rev") || rc=$?
      [ "$rc" -le 1 ] || { echo "STOP: cannot compare with secret-reviewed.txt (grep rc=$rc)"; exit 0; }
      [ -z "$unk" ] || { echo "STOP: unreviewed secret-pattern hits (file:line only):"; printf '%s\n' "$unk"; exit 0; }
    fi
    body="$SS/body-$sk-$i.md"
    python3 -I "$B/mkbody_hand.py" "$sk" "$P" "$i" "$body" >/dev/null || { echo "STOP: body failed"; exit 0; }
    n=$(gh pr create --repo "$REPO" --base main --head "$br" --title "feat(skills): $sk のリファレンスを追加 ($i/$N)" --body-file "$body" | grep -oE '[0-9]+$')
    [ -n "$n" ] || { echo "STOP: gh pr create $i failed"; exit 0; }
    echo "created #$n (idx $i)"
  fi
  sleep 240; "$B/prwait.sh" "$n"
  r=$(SKILL=$sk "$B/resolve_split.sh" "$n"); rc=$?; echo "$r"
  [ "$rc" = 0 ] || { echo "STOP at #$n idx $i (resolve_split failed rc=$rc)"; exit 0; }
  if echo "$r" | grep -q '^OPEN'; then echo "STOP at #$n idx $i (open findings)"; exit 0; fi
  sleep 5
  st=$(gh pr view "$n" --repo "$REPO" --json mergeStateStatus -q .mergeStateStatus)
  if [ "$st" != CLEAN ]; then sleep 30; st=$(gh pr view "$n" --repo "$REPO" --json mergeStateStatus -q .mergeStateStatus); fi
  if [ "$st" != CLEAN ]; then echo "STOP at #$n idx $i (state $st)"; gh pr checks "$n" --repo "$REPO" --json name,bucket -q '.[]|select(.bucket!="pass" and .bucket!="skipping")|.name'; exit 0; fi
  head=$(gh pr view "$n" --repo "$REPO" --json headRefOid -q .headRefOid)
  title=$(gh pr view "$n" --repo "$REPO" --json title -q .title)
  gh pr merge "$n" --repo "$REPO" --squash --delete-branch --subject "$title (#$n)" --match-head-commit "$head" >/dev/null 2>&1; sleep 5
  s=$(gh pr view "$n" --repo "$REPO" --json state -q .state)
  echo "#$n $s"; [ "$s" = MERGED ] || { echo "STOP at #$n (merge failed)"; exit 0; }
done
echo "CHAIN DONE $sk"
