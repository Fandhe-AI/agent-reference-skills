#!/bin/bash
# 分割連鎖の空実行（gcp-ai-apis 系 4 スキル用。apml の sim_chain_apml.sh の写し）。
# push 先はローカルの bare、PR は作らない、ファイルを消さない、gcloud を実行しない。
# usage: CH=<chain clone> PO=<log dir> FULL=<assembled skill dir> SKILL=<skill> NHAND=<n> sim_chain_aiapis.sh FIRST LAST
# 各 idx: make_pr.py --no-pr → refresh_pr_aiapis.sh → PR 本文の生成 → 検査 → main へ squash（マージの模擬）を bare に push
SS=<SCRATCH>
Q=$SS/aiapis/prepr; B=$SS/bin
CH=${CH:?}; P=${PO:?}; FULL=${FULL:?}
mkdir -p "$P"
cd "$CH" || exit 1
git remote -v | grep -q github.com && { echo 'STOP: origin is GitHub'; exit 1; }
SK=${SKILL:?}; NH=${NHAND:?}
PLAN=_/tools/gcp/out/plan-all-$SK.json
N=$(python3 -I -c "import json;print(len(json.load(open('$PLAN'))))")
PAT='(password|passwd|secret|client_secret|api_?key|[a-z_]*token|aws_secret_access_key|private_?key)[[:space:]]*[:=][[:space:]]*[^[:space:]]{8,}'
for ((i=$1;i<=$2;i++)); do
  br=feat/$SK-gen$i
  python3 -I _/tools/gcp/make_pr.py $SK _/tools/gcp/out $PLAN $i --label 'リファレンス' --no-pr >$P/log-make-$i.txt 2>&1; rc=$?
  git checkout -q main
  [ $rc = 0 ] || { echo "STOP: make_pr $i rc=$rc"; exit 1; }
  SKILL=$SK CH="$CH" bash $Q/refresh_pr_aiapis.sh $i "feat($SK): 部分版 SKILL.md を収録済みカテゴリに合わせる" >$P/log-refresh-$i.txt 2>&1; rc=$?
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
  # 秘密情報パターン（追加行のみ、件数だけ、fail-closed）。open_*_pr.sh と同じく secret_shapes.py の判定（exit 3 = 説明できない形）も記録する
  git diff --diff-filter=ACMR origin/main...origin/$br > $P/diff-$i.txt || { echo "STOP: diff $i"; exit 1; }
  rc=0; ad=$(grep -E '^\+' $P/diff-$i.txt) || rc=$?; [ $rc -le 1 ] || { echo "STOP: grep1 $i rc=$rc"; exit 1; }
  rc=0; ad=$(printf '%s\n' "$ad" | grep -vE '^\+\+\+') || rc=$?; [ $rc -le 1 ] || { echo "STOP: grep2 $i rc=$rc"; exit 1; }
  rc=0; sec=$(printf '%s\n' "$ad" | grep -ciE "$PAT") || rc=$?; [ $rc -le 1 ] || { echo "STOP: grep3 $i rc=$rc"; exit 1; }
  shp=-; if [ "$sec" != 0 ]; then python3 -I $B/secret_shapes.py $P/diff-$i.txt > $P/shapes-$i.txt 2>&1; shp=$?; fi
  big=''; [ "$byt" -lt 340000 ] || big=' DIFF>=340000(open_*_pr.sh would stop)'
  # ブランチ head の状態を別ディレクトリへ書き出して検査する（作業ツリーは main のまま）
  W=$P/head-$i; mkdir -p "$W"; git archive origin/$br skills/$SK | tar -x -C "$W"
  python3 -I $B/linkcheck_md.py "$W/skills/$SK" > $P/links-$i.txt
  lc=$(tail -1 $P/links-$i.txt)
  sk=$(python3 -I $Q/skillmd_check.py "$W/skills/$SK/SKILL.md" _/tools/gcp/hand/$SK/SKILL.md)
  pp=$(python3 -I $Q/partial_paths_check.py "$W/skills/$SK/SKILL.md" "$W/skills/$SK" "$FULL" > $P/paths-$i.txt; tail -1 $P/paths-$i.txt)
  echo "idx $i files=$nf $st diffbytes=$byt$big secret=$sec shapes_rc=$shp | links: $lc | $lint | $sk | paths: $pp"
  # マージの模擬: main へ squash して bare に push
  git merge -q --squash origin/$br >/dev/null 2>&1 && git commit -q -m "feat(skills): $SK のリファレンスを追加 ($i/$N) (sim)" && git push -q origin main || { echo "STOP: sim merge $i"; exit 1; }
done
echo "SIM CHAIN DONE"
