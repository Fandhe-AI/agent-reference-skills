"""agent-platform-ml の対象接頭辞（navcrawl / links / denom で共用）。
Agent Platform（旧 Vertex AI）の ML 運用側: gemini-enterprise-agent-platform/machine-learning/（gcp-agent-platform へ移した橋渡し 39 件を除く。prods.py）・
gemini-enterprise-agent-platform/notebooks/（Workbench・Colab Enterprise）・colab/（Colab Enterprise、colaboratory）・visual-inspection/（Visual Inspection AI、存在確認用）。
旧パス vertex-ai/docs/・ai-platform/docs は gemini-enterprise-agent-platform へリダイレクト（agent-platform-selection.md）。vision-ai/（Vertex AI Vision、visionai は gcp-ai-apis の担当）は数のみ。"""
import re
TGT = re.compile(r"^(gemini-enterprise-agent-platform/(machine-learning|notebooks)|colab|visual-inspection)(/|$)")
COUNT_ONLY = re.compile(r"^(vision-ai)(/|$)")
