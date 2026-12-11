#!/bin/bash
# g1.sh と同じガード + property を環境変数で与える（設定ファイルは変更しない）
case "$1" in components|config) echo "SKIPPED by guard: gcloud $1"; exit 0;; esac
export CLOUDSDK_CORE_PROJECT=my-project CLOUDSDK_EVENTARC_LOCATION=us-central1 CLOUDSDK_WORKFLOWS_LOCATION=us-central1
exec <SCRATCH>/bin/g1.sh "$@"
