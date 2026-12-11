"""denom.py / lines.py / emit.py 共用のプロダクト分類（正規表現・表示名・担当スキル・表示用の接頭辞・製品ファミリー）。先に当たったものを採る。
skill() は全件 gcp-apimig（分割前の母数として 1 つの接頭辞 apimig で emit する）。担当スキル（gcp-api-management / gcp-hybrid-migration と分割案の新スキル）は
カテゴリ単位で apimig-tools/plans.tsv に置き（common.plans）、scope ファイルの 2 列目以降に出す。5 列目のファミリーの先頭が am- は gcp-api-management、hm- は gcp-hybrid-migration の計画上の範囲。"""
import re
X = "gcp-apimig"
PRODS = [
 (r"^apigee/docs/hybrid(/|$)", "Apigee hybrid（v1.17 = 最新。v1.16 は版別）", X, "apigee/docs/hybrid/", "am-apigee-hybrid"),
 (r"^apigee/docs/(apihub|api-hub)(/|$)", "API hub（apihub、旧 Apigee API hub）", X, "apigee/docs/apihub/", "am-apihub"),
 (r"^apigee/docs/registry(/|$)", "Apigee Registry（apigeeregistry、release notes のみ）", X, "apigee/docs/registry/", "am-apigee-registry"),
 (r"^apigee/docs/(api-security|api-monitoring|api-observation)(/|$)", "Apigee Advanced API Security・API Monitoring・API Observation（apim）", X, "apigee/docs/{api-security,api-monitoring,api-observation}/", "am-apigee-security"),
 (r"^apigee/docs/api-platform/reference(/|$)", "Apigee のポリシー・設定リファレンス（手書き、policies/ 72 件ほか）", X, "apigee/docs/api-platform/reference/", "am-apigee-ref"),
 (r"^apigee/docs/api-platform/envoy-adapter(/|$)", "Apigee Adapter for Envoy", X, "apigee/docs/api-platform/envoy-adapter/", "am-apigee-envoy"),
 (r"^apigee(/|$)", "Apigee（X / API platform の本体・共通）", X, "apigee/docs/", "am-apigee"),
 (r"^architecture/best-practices-securing-applications-and-apis-using-apigee$", "Architecture Center（Apigee のベストプラクティス、gcp-architecture からの申し送り）", X, "architecture/（1 件）", "am-arch"),
 (r"^api-gateway(/|$)", "API Gateway（apigateway）", X, "api-gateway/", "am-api-gateway"),
 (r"^endpoints/docs/frameworks(/|$)", "Cloud Endpoints Frameworks（App Engine standard 用）", X, "endpoints/docs/frameworks/", "am-endpoints-frameworks"),
 (r"^endpoints(/|$)", "Cloud Endpoints（OpenAPI / gRPC、ESP / ESPv2）", X, "endpoints/", "am-endpoints"),
 (r"^service-infrastructure(/|$)", "Service Infrastructure（Service Management / Control 等の producer 向けガイド。IAM・REST は gcp-foundation）", X, "service-infrastructure/", "am-service-infra"),
 (r"^migration-center(/|$)", "Migration Center（migrationcenter、旧 StratoZone・Rapid Migration Assessment）", X, "migration-center/", "hm-migration-center"),
 (r"^migrate/virtual-machines(/|$)", "Migrate to Virtual Machines（vmmigration・cloudmigration）", X, "migrate/virtual-machines/", "hm-migrate-vms"),
 (r"^migrate/containers(/|$)", "Migrate to Containers（旧 Migrate for Anthos）", X, "migrate/containers/", "hm-migrate-containers"),
 (r"^migrate/kf(/|$)", "Kf（Cloud Foundry 互換、GKE 上。2.11 = 最新、他は版別）", X, "migrate/kf/", "hm-kf"),
 (r"^vmware-engine(/|$)", "Google Cloud VMware Engine（vmwareengine）", X, "vmware-engine/", "hm-vmware-engine"),
 (r"^distributed-cloud/connected(/|$)", "Google Distributed Cloud connected（latest。gcp-networking が 7 件収録済み）", X, "distributed-cloud/connected/latest/", "hm-gdc-connected"),
 (r"^distributed-cloud/hosted(/|$)", "Google Distributed Cloud air-gapped（distributed-cloud/hosted、gdcag と appliance）", X, "distributed-cloud/hosted/docs/latest/", "hm-gdc-airgapped"),
 (r"^distributed-cloud(/|$)", "Google Distributed Cloud のその他（sandbox・Gemini on GDC connected・edge appliance の告知）", X, "distributed-cloud/{sandbox,gemini-on-gdcc,edge-appliance}/", "hm-gdc-other"),
 (r"^sap/docs/abap-sdk(/|$)", "ABAP SDK for Google Cloud（SAP）", X, "sap/docs/abap-sdk/", "hm-sap-abap"),
 (r"^sap(/|$)", "SAP on Google Cloud（計画・デプロイ・HA・Agent for SAP・BigQuery Connector 等）", X, "sap/docs/", "hm-sap"),
 (r"^architecture/(blueprints/vmware-engine-blueprint|gcve-advanced-network-security)$", "Architecture Center（VMware Engine、gcp-architecture からの申し送り）", X, "architecture/（2 件）", "hm-arch-vmware"),
 (r"^architecture/", "Architecture Center（AWS → Google Cloud の製品対の移行・オンプレ VM の移行、gcp-architecture からの申し送り）", X, "architecture/（9 件）", "hm-arch-migration"),
 (r"^(stratozone|velostrata|ibm-power|power-systems|marketplace-solutions|service-broker|apigee-registry|api-hub)(/|$)", "docs の所在の確認用（probe）", X, "（probe）", "nodocs"),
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
