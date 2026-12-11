"""gcloud トップレベルグループ → 担当スキル。OUT=対象外。"""
M = {}
def a(skill, names):
    for n in names.split(): 
        assert n not in M, n
        M[n] = skill
a('gcp-foundation','iam resource-manager org-policies organizations projects billing quotas services asset essential-contacts policy-troubleshoot policy-intelligence recommender identity workload-identity support active-directory domains cloudlocationfinder resource-config')
a('gcp-cli','help init info version components auth config topic feedback survey cheat-sheet docker interactive alpha beta meta cloud-shell onboarding emulators code terraform')
a('gcp-run','run app functions tasks scheduler workstations')
a('gcp-storage','storage filestore netapp lustre transfer backup-dr')
a('gcp-compute','compute batch bms cluster-director oracle-database')
a('gcp-gke','container anthos')
a('gcp-databases-relational','sql alloydb spanner database-migration')
a('gcp-databases-nosql','bigtable firestore datastore memorystore redis memcache')
a('gcp-networking','network-security network-services network-connectivity network-management dns edge-cache edge-cloud service-extensions service-directory ids number-registry zone-management')
a('gcp-security','kms secrets certificate-manager privateca publicca access-context-manager iap beyondcorp pam parametermanager fault-testing')
a('gcp-security-compliance','scc assured access-approval audit-manager compliance-manager model-armor web-security-scanner workspace-key-access')
a('gcp-observability','logging monitoring observability trace error-reporting service-health app-topology')
a('gcp-messaging-workflows','pubsub eventarc workflows managed-kafka')
a('gcp-devops','artifacts builds deploy source-manager developer-connect software-delivery-trust source app-lifecycle-manager apphub design-center app-optimize workload-manager device-run')
a('gcp-iac','infra-manager deployment-manager runtime-config')
a('gcp-bigquery','bq biglake data-catalog')
a('gcp-knowledge-catalog','dataplex datalineage')
a('gcp-agent-platform','ai ai-platform gemini vector-search agent-identity agent-registry developer-knowledge mldiagnostics')
# gcloud ml は Cloud ML APIs（language / speech / video / vision）で、旧 AI Platform（ml.googleapis.com）ではない
a('gcp-ai-apis','ml')
a('gcp-data-pipelines','dataflow dataproc metastore composer datastream datapipelines data-fusion orchestration-pipelines')
a('gcp-agent-platform-ml','notebooks colab workbench')
# 2026-11-28 に gcp-ai-apis を 4 スキルに分割（_/tools/gcp/durable/ai-apis/decisions.md の案 A）。ml は上の行のまま gcp-ai-apis
a('gcp-dialogflow','dialogflow')
# media は Media Asset（asset サブグループは hidden、alpha のみ）
a('gcp-media-apis','transcoder media')
a('gcp-sdp-fraud-defense','dlp recaptcha')
a('gcp-api-management','apihub api-gateway endpoints')
a('gcp-apigee','apigee')
# 対象外: api-registry（Cloud API Registry。全コマンド削除済み、後継は agent-registry）
# device-run は Developer Device Platform（Device Run）。ガイドと REST devicerun は gcp-devops にあるため同スキルへ移す（2026-11-30）
a('gcp-hybrid-migration','migration')
a('gcp-vmware-engine','vmware')
# 対象外: mps（Marketplace Solutions、alpha のみ・サブグループは hidden・docs 無し）
a('gcp-architecture','')
a('OUT','api-registry mps firebase firebase-data-connect looker workspace-add-ons blockchain-validator blockchain-node-engine healthcare')
