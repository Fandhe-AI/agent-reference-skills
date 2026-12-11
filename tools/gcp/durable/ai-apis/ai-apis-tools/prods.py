"""denom.py / lines.py / emit.py 共用のプロダクト分類（正規表現・表示名・担当スキル・表示用の接頭辞・製品ファミリー）。先に当たったものを採る。
skill() は全件 gcp-ai-apis（分割前の母数として 1 つの接頭辞 ai-apis で emit する）。分割案ごとの担当はカテゴリ単位で
ai-apis-tools/plans.tsv に置き（common.plans）、scope ファイルの 2 列目以降に出す。gemini-enterprise-cx/ のうち agent-assist/（Dialogflow API）と ai-commerce-search/（Retail API）だけが対象。"""
import re
X = "gcp-ai-apis"
PRODS = [
 (r"^speech-to-text(/|$)", "Speech-to-Text（v1 / v2・Chirp・on-prem の priv/ を含む）", X, "speech-to-text/", "speech"),
 (r"^text-to-speech(/|$)", "Text-to-Speech（custom voice を含む）", X, "text-to-speech/", "tts"),
 (r"^translation-hub(/|$)", "Translation Hub（終了告知のみ）", X, "translation-hub/", "translate"),
 (r"^translate(/|$)", "Cloud Translation（Basic v2 / Advanced v3・AutoML Translation の終了告知）", X, "translate/", "translate"),
 (r"^natural-language(/|$)", "Natural Language（Discovery language は product_map で OUT）", X, "natural-language/", "language"),
 (r"^vision/product-search(/|$)", "Vision API Product Search", X, "vision/product-search/", "vision"),
 (r"^vision(/|$)", "Cloud Vision API", X, "vision/", "vision"),
 (r"^video-intelligence(/|$)", "Video Intelligence API", X, "video-intelligence/", "video"),
 (r"^vision-ai(/|$)", "Agent Platform Vision（旧 Vertex AI Vision、visionai）", X, "vision-ai/", "visionai"),
 (r"^document-warehouse(/|$)", "Document AI Warehouse（contentwarehouse、2025-01-16 終了）", X, "document-warehouse/", "docwarehouse"),
 (r"^document-ai(/|$)", "Document AI", X, "document-ai/", "documentai"),
 (r"^dialogflow/cx(/|$)", "Dialogflow CX", X, "dialogflow/cx/", "dialogflow"),
 (r"^dialogflow/es(/|$)", "Dialogflow ES", X, "dialogflow/es/", "dialogflow"),
 (r"^dialogflow(/|$)", "Dialogflow 共通（editions・data・support 等）", X, "dialogflow/docs/ ほか", "dialogflow"),
 (r"^gemini-enterprise-cx/agent-assist(/|$)", "Agent Assist（Dialogflow API の conversation profile 等）", X, "gemini-enterprise-cx/agent-assist/", "agentassist"),
 (r"^(gemini-enterprise-cx/ai-commerce-search|retail|recommendations-ai)(/|$)", "AI Commerce Search（旧 Vertex AI Search for commerce / Retail API / Recommendations AI）", X, "gemini-enterprise-cx/ai-commerce-search/・retail/", "commerce"),
 (r"^(sensitive-data-protection|dlp)(/|$)", "Sensitive Data Protection（旧 Cloud DLP）", X, "sensitive-data-protection/", "sdp"),
 (r"^(recaptcha|recaptcha-enterprise)(/|$)", "reCAPTCHA（Google Cloud Fraud Defense の一部）", X, "recaptcha/", "recaptcha"),
 (r"^transcoder(/|$)", "Transcoder API", X, "transcoder/", "media"),
 (r"^livestream(/|$)", "Live Stream API", X, "livestream/", "media"),
 (r"^video-stitcher(/|$)", "Video Stitcher API", X, "video-stitcher/", "media"),
 (r"^talent-solution(/|$)", "Cloud Talent Solution（cloudjobdiscovery / Discovery jobs）", X, "talent-solution/", "talent"),
 (r"^telecom-network-automation(/|$)", "Telecom Network Automation（telcoautomation）", X, "telecom-network-automation/", "telco"),
 (r"^(timeseries-insights|optimization|route-optimization|fleet-engine|iot|speaker-id|media-asset|immersive-stream|stream)(/|$)", "docs の無い製品（probe 用）", X, "（probe）", "nodocs"),
]
def prod(p):
    for rx, n, *_ in PRODS:
        if re.search(rx, p): return n
    return "UNMATCHED"
def skill(p):
    for rx, _, sk, *_ in PRODS:
        if re.search(rx, p): return sk
    return "UNMATCHED"
def family(p):
    for rx, *_, fam in PRODS:
        if re.search(rx, p): return fam
    return "UNMATCHED"
