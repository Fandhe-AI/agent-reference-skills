"""agent-platform の対象接頭辞（navcrawl / links / denom で共用）。
Gemini Enterprise Agent Platform（gemini-enterprise-agent-platform/、旧 vertex-ai/・旧 ai-platform/・旧 agent-builder/）・
AI Applications / Vertex AI Search（generative-ai-app-builder/）・Gemini Enterprise アプリ（gemini/enterprise/、旧 agentspace/）・
Gemini for Google Cloud / Code Assist（gemini/docs/ ほか。gemini/data-agents/ は gcp-bigquery の担当のため除く）・Gemini Cloud Assist（cloud-assist/）・
Gemini Enterprise for CX（gemini-enterprise-cx/、旧 contact-center/ の一部・customer-engagement-ai/・recommendations-ai/・retail/）・CCAI Platform（contact-center/）・
旧 automl/・data-labeling/。加えて別 book にある ML Diagnostics（tpu/docs/ml-diagnostics/、gcloud mldiagnostics）と Agent Identity の IAM 側ページ（iam/docs/agent-identity-*）。
dialogflow/・retail/ は gcp-ai-apis の担当、mcp/（Google Cloud の MCP サーバー共通）は担当未定で、数のみ。"""
import re
TGT = re.compile(r"^(tpu/docs/ml-diagnostics|iam/docs/(agent-identity-[\w-]+|compare-agent-identity-service-accounts|migrate-to-agent-identity-api)$|gemini-enterprise-agent-platform|agent-registry|colab|vertex-ai|generative-ai-app-builder|agent-builder|ai-platform|agentspace|gemini(?!/data-agents(/|$))|cloud-assist|gemini-enterprise-cx|contact-center|customer-engagement-ai|automl|data-labeling|recommendations-ai)(/|$)")
COUNT_ONLY = re.compile(r"^(dialogflow|retail|mcp)(/|$)")
