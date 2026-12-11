#!/bin/bash
export HOME=<SCRATCH>/apml/home CLOUDSDK_CONFIG=<SCRATCH>/apml/cfg CLOUDSDK_CORE_DISABLE_PROMPTS=1 CLOUDSDK_COMPONENT_MANAGER_DISABLE_UPDATE_CHECK=1 CLOUDSDK_CORE_DISABLE_USAGE_REPORTING=true CLOUDSDK_SURVEY_DISABLE_PROMPTS=1 CLOUDSDK_PYTHON=<SCRATCH>/gcp/sdk/venv2/bin/python CLOUDSDK_PYTHON_SITEPACKAGES=1
/opt/homebrew/bin/timeout 3000 <SCRATCH>/gcp/sdk593r7/google-cloud-sdk/bin/gcloud meta generate-help-docs --help-text-dir=<SCRATCH>/apml/help2 gcloud.colab gcloud.notebooks gcloud.workbench gcloud.ai gcloud.ai-platform gcloud.alpha.colab gcloud.alpha.notebooks gcloud.alpha.workbench gcloud.alpha.ai gcloud.alpha.ai-platform gcloud.beta.colab gcloud.beta.notebooks gcloud.beta.workbench gcloud.beta.ai gcloud.beta.ai-platform < /dev/null
echo "rc=$?"
