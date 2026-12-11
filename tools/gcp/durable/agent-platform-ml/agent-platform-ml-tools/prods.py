"""denom.py / lines.py 共用のプロダクト分類（正規表現・表示名・担当スキル（案）・表示用の接頭辞）。先に当たったものを採る。
担当スキルは本選定の推奨案（agent-platform-ml-selection.md の「分割判断」）。machine-learning/ のうち橋渡しの 39 件（general/ のプラットフォーム共通設定・authentication・
Model Registry の概要と BigQuery ML 連携・オンライン推論 6 件）は gcp-agent-platform の担当（agent-platform-tools/prods.py と同じ正規表現）。vision-ai/ は gcp-ai-apis（visionai）で数のみ。
vertex-ai/docs/explainable-ai/（Explainable AI の旧パス。HTML 200 でリダイレクトされず sitemap・ナビに無い）と廃止告知 vertex-ai/docs/deprecations は本スキル（extra.txt・depr-out）。"""
import re
P = "gcp-agent-platform-ml"; A = "gcp-agent-platform"; X = "gcp-ai-apis"
ML = r"^gemini-enterprise-agent-platform/machine-learning/"
MLROOT = r"^gemini-enterprise-agent-platform/machine-learning(/|$)"
PRODS = [
 (r"^gemini-enterprise-agent-platform/machine-learning/(general/(?!troubleshooting-workbench$|vertex-psc-pipelines$)|authentication$|model-registry/(introduction|model-registry-bqml)$|predictions/(choose-endpoint-type|deploy-model-api|get-online-predictions|get-predictions|using-dedicated-endpoints|using-private-endpoints)$)", "橋渡し（gcp-agent-platform の担当: general/ の共通設定・authentication・Model Registry 2 件・オンライン推論 6 件）", A, "machine-learning/general/・authentication・model-registry/（2）・predictions/（6）"),
 (ML + r"(training|training-overview|supported-frameworks|framework-support-policy|open-source/(?!ray))", "Managed Training（custom training・hyperparameter tuning・distributed・reservations・training clusters・prebuilt containers）", P, "machine-learning/training/ ほか"),
 (ML + r"(open-source/ray|ray)", "Ray on Agent Platform（旧 Ray on Vertex AI）", P, "machine-learning/open-source/ray*"),
 (ML + r"pipelines", "Pipelines（旧 Vertex AI Pipelines、KFP / TFX）", P, "machine-learning/pipelines/"),
 (ML + r"(ml-metadata|metadata)", "ML Metadata", P, "machine-learning/ml-metadata/"),
 (ML + r"(predictions|export|model-registry|deploy|inference)", "Inference（online / batch inference・endpoints の ML 側）・Model Registry", P, "machine-learning/predictions/・model-registry/"),
 (ML + r"(featurestore|feature-store)", "Feature Store（現行と Legacy）", P, "machine-learning/featurestore/"),
 (ML + r"(model-monitoring|monitoring)", "Model Monitoring（v1 / v2）", P, "machine-learning/model-monitoring/"),
 (ML + r"(experiments|tensorboard)", "Experiments・TensorBoard", P, "machine-learning/experiments/"),
 (ML + r"(explainable-ai|explainable)", "Explainable AI", P, "machine-learning/explainable-ai/"),
 (ML + r"vizier", "Vizier", P, "machine-learning/vizier/"),
 (ML + r"(tabular-data|image-data|video-data|text-data|datasets|beginner|data-labeling|nas|evaluation)", "データセット・AutoML（表・画像・動画・テキスト）・評価・NAS", P, "machine-learning/{tabular,image,video,text}-data/・datasets/・beginner/"),
 (r"^vertex-ai/docs/explainable-ai/", "Explainable AI（旧パス vertex-ai/docs/explainable-ai/ に残置。sitemap・ナビ外）", P, "vertex-ai/docs/explainable-ai/"),
 (r"^vertex-ai/docs/deprecations$", "廃止告知（vertex-ai/docs/deprecations、確認用。gcp-agent-platform と共用）", P, "vertex-ai/docs/deprecations"),
 (MLROOT, "Machine learning: 共通（概要・start・python-sdk・tutorials・security・support 等）", P, "machine-learning/（上記以外）"),
 (r"^gemini-enterprise-agent-platform/notebooks/workbench", "Workbench（instances。managed / user-managed notebooks は終了）", P, "notebooks/workbench/"),
 (r"^gemini-enterprise-agent-platform/notebooks/", "Notebooks: 共通・Colab Enterprise（Agent Platform の book 側）", P, "notebooks/（workbench 以外）"),
 (r"^colab(/|$)", "Colab Enterprise（colab/、colaboratory）", P, "colab/"),
 (r"^visual-inspection(/|$)", "Visual Inspection AI（visualinspection）", P, "visual-inspection/"),
 (r"^vision-ai(/|$)", "Vertex AI Vision（vision-ai/、visionai は gcp-ai-apis・数のみ）", X, "vision-ai/"),
]
def prod(p):
    for rx, n, _, _ in PRODS:
        if re.search(rx, p): return n
    return "UNMATCHED"
def skill(p):
    for rx, _, sk, _ in PRODS:
        if re.search(rx, p): return sk
    return "UNMATCHED"
