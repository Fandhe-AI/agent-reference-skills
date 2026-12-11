"""denom.py / lines.py 共用のプロダクト分類（正規表現・表示名・担当スキル（案）・表示用の接頭辞）。先に当たったものを採る。
担当スキルは分割の推奨案（agent-platform-selection.md の「分割判断」）。gcp-agent-platform-ml・gcp-ai-apis は波 3 / 未収録の予定スキルで、本選定ではガイドを選ばず母数だけ数える。"""
import re
A = "gcp-agent-platform"; M = "gcp-agent-platform-ml"; S = "gcp-agent-search"; C = "gcp-gemini-enterprise-cx"; X = "gcp-ai-apis"
PRODS = [
 (r"^gemini-enterprise-agent-platform/(models|reference/models)/", "Agent Platform: Models（生成 AI・Model Garden・パートナー / オープンモデル。reference/models の手書き API 解説を含む）", A, "gemini-enterprise-agent-platform/models/・reference/models/"),
 (r"^gemini-enterprise-agent-platform/build/vector-search", "Agent Platform: Vector Search（1.0）・Agent Retrieval（旧 Vector Search 2.0）", A, "gemini-enterprise-agent-platform/build/vector-search*/"),
 (r"^gemini-enterprise-agent-platform/(build|scale|govern|optimize|agents|agent-studio|codemender)(/|$)", "Agent Platform: Agents（Build / Scale / Govern / Optimize / Agents / Agent Studio）", A, "gemini-enterprise-agent-platform/{build,scale,govern,optimize,agents,agent-studio}/"),
 (r"^gemini-enterprise-agent-platform/machine-learning/(general/(?!troubleshooting-workbench$|vertex-psc-pipelines$)|authentication$|model-registry/(introduction|model-registry-bqml)$|predictions/(choose-endpoint-type|deploy-model-api|get-online-predictions|get-predictions|using-dedicated-endpoints|using-private-endpoints)$)", "Agent Platform: 共通設定・オンライン推論エンドポイント（machine-learning/ のうち general/ のプラットフォーム共通設定・authentication・Model Registry の概要と BigQuery ML 連携・エンドポイント。ML 側から移す橋渡し）", A, "machine-learning/general/・authentication・model-registry/（2）・predictions/（6）"),
 (r"^gemini-enterprise-agent-platform/machine-learning/", "Agent Platform: Machine learning（Managed Training・Inference・Pipelines・Feature Store・Model Registry 等）", M, "gemini-enterprise-agent-platform/machine-learning/"),
 (r"^gemini-enterprise-agent-platform/notebooks/", "Agent Platform: Notebooks（Colab Enterprise・Workbench）", M, "gemini-enterprise-agent-platform/notebooks/"),
 (r"^gemini-enterprise-agent-platform(/|$)", "Agent Platform: 共通（概要・resources・troubleshooting・名称変更）", A, "gemini-enterprise-agent-platform/（上記以外）"),
 (r"^(vertex-ai|ai-platform|automl|agent-builder)(/|$)", "旧 Vertex AI / AI Platform / AutoML のパス（残置ページ・旧パス）", A, "vertex-ai/・ai-platform/・automl/・agent-builder/"),
 (r"^tpu/docs/ml-diagnostics", "ML Diagnostics（tpu/docs/ml-diagnostics/、gcloud mldiagnostics）", A, "tpu/docs/ml-diagnostics/"),
 (r"^iam/docs/", "Agent Identity（IAM 側のページ）", A, "iam/docs/agent-identity-*"),
 (r"^mcp(/|$)", "Google Cloud MCP サーバー共通（mcp/、担当未定・数のみ）", "未定", "mcp/"),
 (r"^colab(/|$)", "Colab Enterprise（colab/、colaboratory）", M, "colab/"),
 (r"^agent-registry(/|$)", "Agent Registry", A, "agent-registry/"),
 (r"^generative-ai-app-builder(/|$)", "Agent Search（旧 Vertex AI Search / AI Applications、Discovery Engine API）", S, "generative-ai-app-builder/"),
 (r"^(gemini/enterprise|agentspace)/", "Gemini Enterprise（旧 Agentspace、Discovery Engine API）", S, "gemini/enterprise/（旧 agentspace/）"),
 (r"^cloud-assist(/|$)", "Gemini Cloud Assist", A, "cloud-assist/（旧 gemini/docs/cloud-assist/）"),
 (r"^gemini(/|$)", "Gemini for Google Cloud・Gemini Code Assist", A, "gemini/docs/（gemini/data-agents/ を除く）"),
 (r"^gemini-enterprise-cx/cx-agent-studio(/|$)", "Gemini Enterprise for CX: CX Agent Studio（ces、旧 Conversational Agents）", C, "gemini-enterprise-cx/cx-agent-studio/"),
 (r"^gemini-enterprise-cx/insights(/|$)", "Gemini Enterprise for CX: Insights（contactcenterinsights、旧 CCAI Insights）", C, "gemini-enterprise-cx/insights/（旧 contact-center/insights/）"),
 (r"^gemini-enterprise-cx/agent-assist(/|$)", "Gemini Enterprise for CX: Agent Assist（Dialogflow API）", X, "gemini-enterprise-cx/agent-assist/"),
 (r"^gemini-enterprise-cx/ai-commerce-search(/|$)", "Gemini Enterprise for CX: AI Commerce Search（retail、旧 Vertex AI Search for commerce / Recommendations AI）", X, "gemini-enterprise-cx/ai-commerce-search/（旧 retail/・recommendations-ai/）"),
 (r"^(gemini-enterprise-cx|customer-engagement-ai)(/|$)", "Gemini Enterprise for CX: 共通・commerce agents", C, "gemini-enterprise-cx/（上記以外）"),
 (r"^contact-center(/|$)", "Contact Center AI Platform（CCAI Platform、contactcenteraiplatform）", C, "contact-center/ccai-platform/"),
 (r"^data-labeling(/|$)", "旧 Data Labeling", A, "data-labeling/"),
 (r"^recommendations-ai(/|$)", "旧 Recommendations AI", X, "recommendations-ai/"),
 (r"^dialogflow(/|$)", "Dialogflow（gcp-ai-apis、数のみ）", X, "dialogflow/"),
 (r"^retail(/|$)", "Retail（gcp-ai-apis、数のみ）", X, "retail/"),
]
def prod(p):
    for rx, n, _, _ in PRODS:
        if re.search(rx, p): return n
    return "UNMATCHED"
def skill(p):
    for rx, _, sk, _ in PRODS:
        if re.search(rx, p): return sk
    return "UNMATCHED"
