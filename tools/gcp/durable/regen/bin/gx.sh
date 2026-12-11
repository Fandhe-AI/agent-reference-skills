#!/bin/bash
# gcloud 593.0.0（sdk593r8）を HOME / CLOUDSDK_CONFIG を隔離して起動する。components / config / auth / init は実行しない。
case "$1" in components|config|auth|init) echo "SKIPPED by guard: gcloud $1"; exit 0;; esac
export HOME=<SCRATCH>/gcp-left/regen/home CLOUDSDK_CONFIG=<SCRATCH>/gcp-left/regen/cfg CLOUDSDK_CORE_DISABLE_PROMPTS=1 CLOUDSDK_COMPONENT_MANAGER_DISABLE_UPDATE_CHECK=1 CLOUDSDK_CORE_DISABLE_USAGE_REPORTING=true CLOUDSDK_SURVEY_DISABLE_PROMPTS=1 CLOUDSDK_PYTHON=<SCRATCH>/gcp/sdk/venv2/bin/python CLOUDSDK_PYTHON_SITEPACKAGES=1
exec <SCRATCH>/gcp/sdk593r8/google-cloud-sdk/bin/gcloud "$@"
