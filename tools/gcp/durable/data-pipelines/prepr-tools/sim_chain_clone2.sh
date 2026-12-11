#!/bin/bash
# 分割連鎖の空実行（push 先はローカルの bare、PR は作らない、ファイルを消さない）。
# usage: SKILL=<skill> NHAND=<n> sim_chain_clone.sh FIRST LAST
# 各 idx: make_pr.py --no-pr → refresh_pr_sim.sh → PR 本文の生成 → 検査 → main へ squash（マージの模擬）を bare に push
CH=${CH:?}; P=${PO:?}; B=<SCRATCH>/bin
cd "$CH" || exit 1
git remote -v | grep -q github.com && { echo 'STOP: origin is GitHub'; exit 1; }
SK=${SKILL:?}; NH=${NHAND:?}
PLAN=_/tools/gcp/out/plan-all-$SK.json
N=$(python3 -I -c "import json;print(len(json.load(open('$PLAN'))))")
for ((i=$1;i<=$2;i++)); do
  br=feat/$SK-gen$i
  python3 -I _/tools/gcp/make_pr.py $SK _/tools/gcp/out $PLAN $i --label 'リファレンス' --no-pr >$P/log-make-$i.txt 2>&1; rc=$?
  git checkout -q main
  [ $rc = 0 ] || { echo "STOP: make_pr $i rc=$rc"; exit 1; }
  SKILL=$SK CH="$CH" bash <SCRATCH>/dp/prepr/refresh_pr_sim2.sh $i "feat($SK): 部分版 SKILL.md を収録済みカテゴリに合わせる" >$P/log-refresh-$i.txt 2>&1; rc=$?
  [ $rc = 0 ] || { echo "STOP: refresh $i rc=$rc"; tail -3 $P/log-refresh-$i.txt; exit 1; }
  lint=$(grep -E 'Summary:' $P/log-refresh-$i.txt)
  if [ $i -le $NH ]; then
    python3 -I $B/mkbody_hand.py $SK $PLAN $i $P/body-$SK-$i.md >/dev/null || { echo "STOP: body $i"; exit 1; }
  else
    lines=$(git diff --shortstat origin/main...origin/$br | grep -oE '[0-9]+ insertion' | grep -oE '[0-9]+')
    git diff --name-status origin/main...origin/$br | python3 -I $B/mkbody_gen.py $SK $i $N "$lines" $P/body-$SK-$i.md || { echo "STOP: body $i"; exit 1; }
  fi
  st=$(git diff --shortstat origin/main...origin/$br); byt=$(git diff origin/main...origin/$br | wc -c | tr -d ' ')
  nf=$(git diff --name-only origin/main...origin/$br | wc -l | tr -d ' ')
  # ブランチ head の状態を別ディレクトリへ書き出して検査する（作業ツリーは main のまま）
  W=$P/head-$i; mkdir -p "$W"; git archive origin/$br skills/$SK | tar -x -C "$W"
  lc=$(python3 -I $B/linkcheck_md.py "$W/skills/$SK" | tail -1)
  sk=$(python3 -I <SCRATCH>/dp/prepr/skillmd_check.py "$W/skills/$SK/SKILL.md" _/tools/gcp/hand/$SK/SKILL.md)
  echo "idx $i files=$nf $st diffbytes=$byt | links: $lc | $lint | $sk"
  # マージの模擬: main へ squash して bare に push
  git merge -q --squash origin/$br >/dev/null 2>&1 && git commit -q -m "feat(skills): $SK のリファレンスを追加 ($i/$N) (sim)" && git push -q origin main || { echo "STOP: sim merge $i"; exit 1; }
done
echo "SIM CHAIN DONE"
