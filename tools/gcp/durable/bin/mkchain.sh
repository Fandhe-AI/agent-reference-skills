#!/bin/bash
# usage: SKILL=<skill> NHAND=<手書き PR 数> mkchain.sh FIRST LAST
# idx ごとに「PR が無ければ作成 → CI 待ち → 分割 P2 を解決 → 指摘なしならマージ」を順に行う。
# 各ブランチは部分版 SKILL.md を持つため、次の PR は前の PR のマージ後に main から切る（先に作ると SKILL.md が add/add 衝突する）。
# 指摘・失敗で停止する。完全版 SKILL.md と gcp-services-index の Status 更新は全 idx のマージ後に別 PR で行う。
B=<SCRATCH>/bin
R=<REPO_ROOT>
cd $R
SK=${SKILL:?SKILL を指定}; NH=${NHAND:?NHAND を指定}
PLAN=_/tools/gcp/out/plan-all-$SK.json
N=$(python3 -c "import json;print(len(json.load(open('$PLAN'))))")
for ((i=$1;i<=$2;i++)); do
  # 検索の失敗（レート制限等）を「PR 無し」と取り違えると、既存ブランチを作り直してしまうため止める
  lst=$(gh pr list --repo Fandhe-AI/agent-reference-skills --head feat/$SK-gen$i --state all --json number,state -q '.[]|select(.state!="CLOSED")|.number') || { echo "STOP: gh pr list $i failed (rate limit?)"; exit 0; }
  n=$(printf '%s\n' "$lst" | head -1)
  if [ -z "$n" ]; then
    until mkdir "$B/.wt.lock" 2>/dev/null; do sleep 5; done
    python3 -I _/tools/gcp/make_pr.py $SK _/tools/gcp/out $PLAN $i --label 'リファレンス' --no-pr >/dev/null 2>&1; rc=$?
    git checkout -q main
    if [ $rc = 0 ]; then
      SKILL=$SK bash $B/refresh_pr.sh $i "feat($SK): 部分版 SKILL.md を収録済みカテゴリに合わせる" 2>&1 | tail -1
      rc=${PIPESTATUS[0]}
    fi
    rmdir "$B/.wt.lock"
    [ "$rc" = 0 ] || { echo "STOP: create $i failed"; exit 0; }
    if [ $i -le $NH ]; then
      python3 -I $B/mkbody_hand.py $SK $PLAN $i $B/../body-$SK-$i.md >/dev/null
      n=$(gh pr create --repo Fandhe-AI/agent-reference-skills --base main --head feat/$SK-gen$i --title "feat(skills): $SK のリファレンスを追加 ($i/$N)" --body-file $B/../body-$SK-$i.md | grep -oE '[0-9]+$')
    else
      lines=$(git diff --shortstat origin/main...origin/feat/$SK-gen$i | grep -oE '[0-9]+ insertion' | grep -oE '[0-9]+')
      git diff --name-status origin/main...origin/feat/$SK-gen$i | python3 -I $B/mkbody_gen.py $SK $i $N "$lines" $B/../body-$SK-$i.md
      n=$(gh pr create --repo Fandhe-AI/agent-reference-skills --base main --head feat/$SK-gen$i --title "feat(skills): $SK の機械生成リファレンスを追加 ($i/$N)" --body-file $B/../body-$SK-$i.md | grep -oE '[0-9]+$')
    fi
    [ -n "$n" ] || { echo "STOP: gh pr create $i failed"; exit 0; }
    echo "created #$n (idx $i)"
  fi
  sleep 240; $B/prwait.sh $n
  r=$(SKILL=$SK $B/resolve_split.sh $n); rc=$?; echo "$r"
  [ "$rc" = 0 ] || { echo "STOP at #$n idx $i (resolve_split failed rc=$rc)"; exit 0; }
  if echo "$r" | grep -q '^OPEN'; then echo "STOP at #$n idx $i (open findings)"; exit 0; fi
  sleep 5
  st=$(gh pr view $n --json mergeStateStatus -q .mergeStateStatus)
  if [ "$st" != CLEAN ]; then sleep 30; st=$(gh pr view $n --json mergeStateStatus -q .mergeStateStatus); fi
  if [ "$st" != CLEAN ]; then echo "STOP at #$n idx $i (state $st)"; gh pr checks $n --json name,bucket -q '.[]|select(.bucket!="pass" and .bucket!="skipping")|.name'; exit 0; fi
  gh pr merge $n --squash --delete-branch >/dev/null 2>&1; sleep 5; s=$(gh pr view $n --json state -q .state)
  if [ "$s" != MERGED ]; then sleep 20; gh pr merge $n --squash --delete-branch >/dev/null 2>&1; sleep 5; s=$(gh pr view $n --json state -q .state); fi
  echo "#$n $s"; [ "$s" = MERGED ] || { echo "STOP at #$n (merge failed)"; exit 0; }
done
echo "CHAIN DONE"
