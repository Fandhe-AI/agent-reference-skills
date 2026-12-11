#!/bin/bash
# 回帰: 修正前（oldgen）と修正後（$G）の既定モードの生成を、同じ help・prevhelp・cwd で比べる
SS=<SCRATCH>
R=<REPO_ROOT>; G=$R/_/tools/gcp; D=$G/durable/data-pipelines; W=$SS/dp/fix2/reg
mkdir -p $W
for sk in gcp-devops gcp-storage gcp-agent-platform; do
  case $sk in gcp-devops) H=$SS/dp/reg/help-devops; PH=$SS/dp/reg/ph-devops;; gcp-storage) H=$SS/dp/reg/help-storage; PH=$SS/dp/reg/ph-storage;; gcp-agent-platform) H=$SS/dp/reg/help-ap; PH=$G/durable/prevhelp-agent-platform;; esac
  for cw in R SS; do
    [ $cw = R ] && C=$R || C=$SS/dp
    for gen in old new; do
      [ $gen = old ] && GE=$SS/dp/fix2/oldgen || GE=$G
      GCP_PREVHELP=$PH GEN=$GE RUNCWD=$C bash $D/machine-tools/regen_skill3.sh $sk $H $PH $W/$gen-$cw 2>&1 | tail -1 | sed "s/^/[$gen-$cw] /"
    done
    if diff -r -x '*.log' $W/old-$cw/$sk $W/new-$cw/$sk >/dev/null; then echo "$sk cwd=$cw: identical"; else echo "$sk cwd=$cw: $(diff -rq $W/old-$cw/$sk $W/new-$cw/$sk | wc -l) files differ"; fi
  done
done
echo REG DONE
