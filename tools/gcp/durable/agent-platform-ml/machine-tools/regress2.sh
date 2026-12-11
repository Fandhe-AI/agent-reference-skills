#!/bin/bash
# 回帰確認の 2 回目: 旧生成器（out の symlink を足した写し）で gcp-data-pipelines を、新旧で gcp-agent-platform を scratch に再生成する
T=<REPO_ROOT>/_/tools/gcp/durable/agent-platform-ml/machine-tools
( export GCP_HELP_DATE=2026-11-28 GCP_PREVHELP_DATE=2026-11-28 GCP_PREVHELP=<REPO_ROOT>/_/tools/gcp/durable/data-pipelines/prevhelp
  GEN=<SCRATCH>/apml/oldgen $T/regen_skill3.sh gcp-data-pipelines <REPO_ROOT>/_/tools/gcp/durable/data-pipelines/help <REPO_ROOT>/_/tools/gcp/durable/data-pipelines/prevhelp <SCRATCH>/apml/reg/dp-old2 ) &
GEN=<SCRATCH>/apml/oldgen $T/regen_skill3.sh gcp-agent-platform <SCRATCH>/apml/reg/aphelp <REPO_ROOT>/_/tools/gcp/durable/prevhelp-agent-platform <SCRATCH>/apml/reg/ap-old &
$T/regen_skill3.sh gcp-agent-platform <SCRATCH>/apml/reg/aphelp <REPO_ROOT>/_/tools/gcp/durable/prevhelp-agent-platform <SCRATCH>/apml/reg/ap-new &
wait; echo done
