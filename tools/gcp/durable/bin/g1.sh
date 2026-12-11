#!/bin/bash
case "$1" in components|config) echo "SKIPPED by guard: gcloud $1 (would change the SDK or its config)"; exit 0;; esac
# storage cp / rsync はローカルへの書き込み・ダウンロードを伴うため走らせない（alpha/beta 経由も）
for a in "$@"; do case "$a" in -*) ;; alpha|beta|storage) ;; cp|rsync|mv) case " $* " in *" storage "*) echo "SKIPPED by guard: gcloud storage $a"; exit 0;; esac;; *) break;; esac; done
S=<SCRATCH>
export CLOUDSDK_CONFIG=$S/gcp/sdk/cfg CLOUDSDK_CORE_DISABLE_PROMPTS=1 CLOUDSDK_COMPONENT_MANAGER_DISABLE_UPDATE_CHECK=1
# HOME を scratch に向ける（auth configure-docker 等が ~/.docker/config.json を書き換えないように）
export HOME=$S/gcp/sdk/home
exec $S/gcp/sdk593/google-cloud-sdk/bin/gcloud "$@"
