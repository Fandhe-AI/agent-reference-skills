"""ai-apis の対象接頭辞（navcrawl / links / denom で共用）。product_map.py / group_map.py で gcp-ai-apis に入る製品の docs.cloud.google.com 上の book。
gemini-enterprise-cx/ は agent-assist/（Dialogflow API）と ai-commerce-search/（Retail API）の 2 部分木だけ（他は gcp-gemini-enterprise-cx）。
sitemap に 1 件も無い製品（Stream・Speaker ID・Media Asset・Timeseries Insights・Cloud Optimization・Route Optimization・Fleet Engine・Cloud IoT）は
probe 用の推定パス（timeseries-insights/ 等）も入れる（HTML の解決先で存在を確かめるため）。"""
import re
TGT = re.compile(r"^(speech-to-text|text-to-speech|translate|translation-hub|vision|video-intelligence|natural-language|document-ai|document-warehouse|dialogflow|"
                 r"gemini-enterprise-cx/(agent-assist|ai-commerce-search)|retail|recommendations-ai|sensitive-data-protection|dlp|recaptcha|recaptcha-enterprise|"
                 r"transcoder|livestream|video-stitcher|vision-ai|talent-solution|telecom-network-automation|"
                 r"timeseries-insights|optimization|route-optimization|fleet-engine|iot|speaker-id|media-asset|immersive-stream|stream)(/|$)")
COUNT_ONLY = re.compile(r"^$^")
