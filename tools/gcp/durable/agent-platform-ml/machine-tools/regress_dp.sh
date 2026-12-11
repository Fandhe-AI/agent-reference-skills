#!/bin/bash
# gcp-data-pipelines を新旧の生成器で scratch に再生成する（回帰確認、2026-11-28）
T=<REPO_ROOT>/_/tools/gcp/durable/agent-platform-ml/machine-tools
export GCP_HELP_DATE=2026-11-28 GCP_PREVHELP_DATE=2026-11-28 GCP_PREVHELP=<REPO_ROOT>/_/tools/gcp/durable/data-pipelines/prevhelp
GEN=<SCRATCH>/apml/oldgen $T/regen_skill3.sh gcp-data-pipelines <REPO_ROOT>/_/tools/gcp/durable/data-pipelines/help <REPO_ROOT>/_/tools/gcp/durable/data-pipelines/prevhelp <SCRATCH>/apml/reg/dp-old &
$T/regen_skill3.sh gcp-data-pipelines <REPO_ROOT>/_/tools/gcp/durable/data-pipelines/help <REPO_ROOT>/_/tools/gcp/durable/data-pipelines/prevhelp <SCRATCH>/apml/reg/dp-new &
wait; echo done
