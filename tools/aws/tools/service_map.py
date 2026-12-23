"""AWS のサービス → 担当スキルの対応表（データのみ。Phase 0-5 の案、2026-12-01）。OUT=対象外。

M: api-models-aws のサービス ID（models/<id>/、services.tsv の id 列、452 件）→ 担当スキル
S: Service Authorization Reference（SAR）の IAM prefix のうち、どのモデルにも対応付かないもの（iam_prefix.tsv の
   '#unmatched' 行、110 件）→ 担当スキル。モデルに対応付く prefix の担当は、そのモデルの担当から導く
   （check_assign.py が導出し、複数モデルの担当が食い違う prefix は P_OWNER で解決する）。
Q: 担当が議論の余地あり / 一次情報で未確認のもの（id または prefix → 理由）。phase0-B.md の「要確認」表に出す。
L: 旧版・重複モデル（縮退候補。担当は付けたまま、生成を省く案の対象）。

割り当ての原則（計画 aws-skills.md の「方針」表と波の表に従う）:
- 1 サービス = 1 スキル。operation の正本はモデルなので、ec2 の VPC 系 operation も aws-ec2-compute が持ち、
  aws-networking は VPC のガイドだけを持つ（GCP の gcp-load-balancing が機械生成を持たず gcp-compute を参照した先例）。
- 計画の「対象外（当面）」: Marketplace / Partner Central・料金計算・IoT・Ground Station・Braket・Media Services・
  GameLift・End User Computing・Business Apps・Migration・ヘルスケア・Managed Blockchain・Outposts。"""
M = {}
S = {}
Q = {}
L = {}
# 複数モデルが同じ IAM prefix を使うときの prefix の担当（docdb / neptune は rds: prefix を共有する。
# appconfigcloudextension は appconfig: prefix を使う）
P_OWNER = {'rds': 'aws-rds-aurora', 'appconfig': 'aws-governance-ops'}


def a(skill, names, table=None):
    t = M if table is None else table
    for n in names.split():
        assert n not in t, (n, t.get(n), skill)
        t[n] = skill


def q(names, why):
    for n in names.split():
        Q[n] = why


# ---- 波 1 ----
a('aws-iam', 'iam sts sso sso-oidc sso-admin identitystore accessanalyzer rolesanywhere signin iam-toolbox '
             'account-access account-access-runtime credentialbroker credentialbroker-control')
a('aws-cloudformation', 'cloudformation cloudcontrol')
a('aws-lambda', 'lambda lambda-core lambda-microvms lambda-web')
a('aws-s3', 's3 s3-control s3tables s3vectors s3files')
a('aws-dynamodb', 'dynamodb dynamodb-streams dax')
# aws-cli / aws-sdk-* / aws-cdk はモデルを持たない（横断機能・SDK・コンストラクト）
# ---- 波 2 ----
a('aws-sam', 'serverlessapplicationrepository')
a('aws-app-integration', 'sqs sns eventbridge eventbridgev2 cloudwatch-events pipes scheduler schemas sfn swf mq '
                         'appflow appintegrations b2bi ses sesv2 pinpoint-email mailmanager')
a('aws-apis-graphql', 'api-gateway apigatewayv2 apigatewaymanagementapi appsync apiportal')
a('aws-containers', 'ecs ecr ecr-public apprunner app-mesh')
a('aws-eks', 'eks eks-auth')
a('aws-ec2-compute', 'ec2 ec2-instance-connect ebs dlm rbin imagebuilder auto-scaling auto-scaling-plans '
                     'application-auto-scaling elastic-load-balancing elastic-load-balancing-v2 elb-proxy batch pcs '
                     'lightsail elastic-beanstalk evs')
a('aws-rds-aurora', 'rds rds-data dsql pi')
a('aws-networking', 'route-53 route-53-domains route53resolver route53profiles route53globalresolver '
                    'route53-recovery-cluster route53-recovery-control-config route53-recovery-readiness '
                    'arc-region-switch arc-zonal-shift cloudfront cloudfront-keyvaluestore global-accelerator '
                    'direct-connect networkmanager vpc-lattice servicediscovery network-firewall interconnect '
                    'internetmonitor networkflowmonitor networkmonitor')
a('aws-security', 'kms secrets-manager acm acm-pca pca-connector-ad pca-connector-scep cloudhsm cloudhsm-v2 '
                  'payment-cryptography payment-cryptography-data signer signer-data waf waf-regional wafv2 shield fms '
                  'network-security-manager guardduty inspector inspector2 inspector-scan macie2 securityhub securitylake '
                  'detective security-ir securityagent continuum verifiedpermissions directory-service '
                  'directory-service-data')
a('aws-cognito', 'cognito-identity-provider cognito-identity cognito-sync')
a('aws-observability', 'cloudwatch cloudwatch-logs cloudwatchomni xray cloudtrail cloudtrail-data application-signals '
                       'application-insights synthetics rum oam observabilityadmin amp grafana aiops devops-guru')
a('aws-bedrock', 'bedrock bedrock-runtime bedrock-agent bedrock-agent-runtime bedrock-agentcore bedrock-agentcore-control '
                 'bedrock-data-automation bedrock-data-automation-runtime agent-registry agent-registry-control '
                 'agent-discovery nova-act')
# ---- 波 3 ----
a('aws-governance-ops', 'organizations account controltower controlcatalog mpa config-service ssm ssm-contacts '
                        'ssm-incidents ssm-quicksetup ssm-guiconnect service-catalog service-catalog-appregistry '
                        'service-quotas resource-groups resource-groups-tagging-api resource-explorer-2 license-manager '
                        'license-manager-linux-subscriptions license-manager-user-subscriptions health trustedadvisor '
                        'support support-app supportauthz auditmanager artifact chatbot notifications '
                        'notificationscontacts fis resiliencehub resiliencehubv2 ram uxc abuse-signal devops-agent')
a('aws-analytics', 'athena glue databrew emr emr-serverless emr-containers kinesis firehose kinesis-analytics '
                   'kinesis-analytics-v2 kafka kafkaconnect opensearch opensearchserverless osis opensearchmemory '
                   'elasticsearch-service redshift redshift-serverless redshift-data quicksight lakeformation datazone '
                   'dataexchange cleanrooms cleanroomsml entityresolution data-pipeline mwaa mwaa-serverless '
                   'cloudsearch cloudsearch-domain')
a('aws-databases-other', 'elasticache memorydb docdb docdb-elastic neptune neptunedata neptune-graph keyspaces '
                         'keyspacesstreams timestream-query timestream-write timestream-influxdb clouddirectory '
                         'simpledbv2 odb database-migration-service')
a('aws-storage-other', 'efs fsx glacier storage-gateway backup backup-gateway backupsearch backup-external datasync '
                       'transfer snowball snow-device-management drs')
a('aws-devtools-cicd', 'codebuild codecommit codedeploy codepipeline codeartifact codeconnections codestar-connections '
                       'codestar-notifications codecatalyst codeguru-reviewer codeguru-security codeguruprofiler cloud9 '
                       'proton device-farm')
a('aws-ml-services', 'sagemaker sagemaker-runtime sagemaker-runtime-http2 sagemaker-a2i-runtime sagemaker-edge '
                     'sagemaker-featurestore-runtime sagemaker-geospatial sagemaker-metrics sagemaker-gateway-runtime '
                     'sagemaker-inference-router-runtime sagemakerjobruntime sagemakertrainingsessionruntime comprehend '
                     'rekognition textract translate transcribe transcribe-streaming polly lex-model-building-service '
                     'lex-models-v2 lex-runtime-service lex-runtime-v2 personalize personalize-events personalize-runtime '
                     'forecast forecastquery frauddetector kendra kendra-ranking lookoutequipment machine-learning '
                     'qbusiness qapps')
a('aws-amplify', 'amplify amplifybackend amplifyuibuilder')
a('aws-cost-billing', 'billing billingconductor budgets cost-explorer cost-and-usage-report-service bcm-data-exports '
                      'bcm-dashboards bcm-recommended-actions cost-optimization-hub savingsplans pricing invoicing '
                      'freetier taxsettings payments pricing-plan-manager compute-optimizer compute-optimizer-automation '
                      'sustainability applicationcostprofiler')
a('aws-well-architected', 'wellarchitected')
# ---- 対象外（計画の「対象外（当面）」） ----
a('OUT', 'marketplace-agreement marketplace-catalog marketplace-commerce-analytics marketplace-deployment '
         'marketplace-discovery marketplace-entitlement-service marketplace-metering marketplace-reporting '
         'partnercentral-account partnercentral-benefits partnercentral-channel partnercentral-marketing '
         'partnercentral-revenue-measurement partnercentral-selling')                       # Marketplace / Partner Central
a('OUT', 'bcm-pricing-calculator')                                                            # 料金計算
a('OUT', 'iot iot-data-plane iot-jobs-data-plane iot-managed-integrations iot-wireless iotdeviceadvisor iotfleetwise '
         'iotsecuretunneling iotsitewise iotthingsgraph iottwinmaker greengrass greengrassv2')  # IoT
a('OUT', 'groundstation braket')
a('OUT', 'mediaconnect mediaconvert medialive mediapackage mediapackage-vod mediapackagev2 mediastore mediastore-data '
         'mediatailor elementalinference ivs ivs-realtime ivschat kinesis-video kinesis-video-archived-media '
         'kinesis-video-media kinesis-video-signaling kinesis-video-webrtc-storage deadline')   # Media Services
a('OUT', 'gamelift gameliftstreams')
a('OUT', 'workspaces workspaces-web workspaces-thin-client workspaces-instances appstream workdocs')  # EUC
a('OUT', 'connect connect-contact-lens connectcampaigns connectcampaignsv2 connectcases connectparticipant '
         'connectscheduling customer-profiles qconnect wisdom voice-id chime chime-sdk-identity '
         'chime-sdk-media-pipelines chime-sdk-meetings chime-sdk-messaging chime-sdk-voice workmail '
         'workmailmessageflow wickr supplychain pinpoint pinpoint-sms-voice pinpoint-sms-voice-v2 socialmessaging '
         'endusermessaging mturk repostspace appfabric rtbfabric appmonetization')             # Business Apps 等
a('OUT', 'mgn migration-hub migrationhub-config migrationhuborchestrator migrationhubstrategy '
         'migration-hub-refactor-spaces application-discovery-service m2 launch-wizard ssm-sap')  # Migration / SAP
a('OUT', 'healthlake omics medical-imaging comprehendmedical connecthealth')                  # ヘルスケア
a('OUT', 'managedblockchain managedblockchain-query')
a('OUT', 'outposts s3outposts')
a('OUT', 'cloudextensions appconfigcloudextension')
# Amazon Location Service（地図・場所・経路）。GCP で Google Maps Platform 側を対象外にした先例に合わせる
a('OUT', 'location geo-maps geo-places geo-routes')
# AppConfig は実行時設定の配信（Systems Manager の機能）
a('aws-governance-ops', 'appconfig appconfigdata')

# ---- 2026-12-23 の再生成で追加したモデル（了承済み） ----
a('aws-amplify', 'amplifygen3')
a('OUT', 'assurance')
a('aws-iam', 'coda coda-access')
a('OUT', 'context')
a('OUT', 'partnercentral-analytics startups')
# ---- 2026-12-23 追加（了承済み。根拠は下の q） ----
a('aws-governance-ops', 'account-resolution-center', S)
a('aws-iam', 'greenlight', S)

# ---- SAR にだけある IAM prefix（モデルが無い。権限専用・コンソール専用・旧サービス等） ----
a('aws-iam', 'sso-directory identitystore-auth identity-sync user-subscriptions', S)
a('aws-s3', 's3-object-lambda s3express s3files-endpoint', S)
a('aws-rds-aurora', 'rds-db', S)
a('aws-ec2-compute', 'ec2messages', S)
a('aws-governance-ops', 'ssmmessages resource-explorer support-console supportplans consoleapp cloudshell ts '
                        'action-recommendations', S)
a('aws-networking', 'vpce verified-access vpc-lattice-svcs network-security-director networkmanager-chat', S)
a('aws-security', 'inspector2-telemetry', S)
a('aws-analytics', 'kafka-cluster aws-catalog sqlworkbench dbqms', S)
a('aws-storage-other', 'elasticfilesystem-endpoint backup-storage', S)
a('aws-devtools-cicd', 'codedeploy-commands-secure codeguru codewhisperer q qdeveloper transform transform-custom '
                       'application-transformation', S)
a('aws-ml-services', 'sagemaker-mlflow sagemaker-data-science-assistant groundtruthlabeling', S)
a('aws-bedrock', 'bedrock-mantle bedrock-websearch aws-external-anthropic', S)
a('aws-observability', 'application-signals-mcp workload-telemetry', S)
a('aws-containers', 'ecs-mcp appmesh-preview', S)
a('aws-eks', 'eks-mcp', S)
a('aws-cost-billing', 'aws-portal consolidatedbilling purchase-orders bcm-data-hub finops-agent mapcredits '
                      'eventsbilltoaws', S)
a('OUT', 'aws-marketplace-management vendor-insights partnercentral-account-management activate appmonetization', S)
a('OUT', 'a2c arsenal serviceextract sms importexport apptest', S)                        # Migration
a('OUT', 'freertos iot-device-tester iotanalytics iotfleethub monitron private-networks', S)  # IoT
a('OUT', 'elastictranscoder elemental-activations elemental-appliances-software elemental-support-cases '
         'elemental-support-content mediaimport nimble', S)                               # Media
a('OUT', 'a4b honeycode worklink wam agentaccess-mcp', S)                                    # EUC / Business Apps
a('OUT', 'finspace finspace-api researchstudio simspaceweaver tnb robomaker panorama lookoutvision lookoutmetrics '
         'bugbust opsworks opsworks-cm qldb mobileanalytics appstudio rhelkb iq iq-permission one tiros apex '
         'awsconnector customer-verification sagemaker-unified-studio-mcp', S)

# ---- 縮退候補（旧版・重複モデル） ----
for n, why in {
    'cloudwatch-events': 'eventbridge の旧名モデル（同じ operation 集合）',
    'elasticsearch-service': 'opensearch の旧 API（2021 年に改称）',
    'codestar-connections': 'codeconnections の旧名',
    'waf': 'wafv2 の Classic 版', 'waf-regional': 'wafv2 の Classic 版',
    'lex-model-building-service': 'Lex V1（lex-models-v2 が後継）', 'lex-runtime-service': 'Lex V1',
    'inspector': 'Inspector Classic（inspector2 が後継）', 'pinpoint-email': 'sesv2 の前身',
    'kinesis-analytics': 'kinesis-analytics-v2 の前身', 'machine-learning': 'Amazon Machine Learning（旧）',
    'cognito-sync': 'AppSync 推奨の旧 API', 'cloudhsm': 'CloudHSM Classic', 'simpledbv2': 'SimpleDB',
    'auto-scaling-plans': 'scaling plans（旧）', 'data-pipeline': 'Data Pipeline（新規受付終了）',
    'cloud9': 'Cloud9（新規受付終了）', 'codecommit': 'CodeCommit（新規受付終了後に再開。要確認）',
    'applicationcostprofiler': 'SAR に対応 action が無い（0 mapped）',
}.items():
    L[n] = why

# ---- 要確認（担当の議論の余地 / 一次情報での未確認） ----
q('account-resolution-center', 'アカウントの制限解除とサポート起票の action（SAR: list_account-resolution-center）。support / account 系を持つ aws-governance-ops')
q('greenlight', 'ポリシーの分析・模擬評価の action（SAR: list_greenlight の AnalyzePolicies / CheckAction / SimulatePolicies）。ポリシー分析を持つ aws-iam')
q('dsql', '計画どおり aws-rds-aurora（Aurora DSQL）。DynamoDB 系ではない')
q('sfn', '計画どおり aws-app-integration（Step Functions）')
q('organizations mpa', '計画どおり aws-governance-ops。SCP / RCP の文法は aws-iam が担当（距離線）')
q('sagemaker', '計画どおり aws-ml-services。453 ops で単独 1 スキル級')
q('cloudfront cloudfront-keyvaluestore', 'CloudFront Functions は aws-networking（計画）。Lambda@Edge は aws-lambda のガイドのみ（モデルは lambda）')
q('ecr ecr-public', 'aws-containers（計画）。aws-eks からは距離線')
q('secrets-manager', 'aws-security（計画の例示どおり）。Parameter Store は ssm → aws-governance-ops')
q('scheduler pipes', 'EventBridge Scheduler / Pipes は aws-app-integration に同居')
q('bedrock-agentcore bedrock-agentcore-control', 'aws-bedrock（計画）。257 ops で aws-bedrock を分割する場合の候補')
q('ec2', 'VPC の operation もモデル上は ec2。aws-ec2-compute が持ち aws-networking はガイドのみ（GCP の load-balancing 先例）')
q('ses sesv2 mailmanager pinpoint-email', 'SES はコンソール分類では Business Applications。開発用途が多いため aws-app-integration を提案')
q('b2bi appflow appintegrations', 'Application Integration 分類。aws-app-integration を提案')
q('database-migration-service', 'Migration 分類だが DB 寄り。aws-databases-other を提案（OUT も可）')
q('drs', 'Elastic Disaster Recovery。aws-storage-other（Backup と同居）を提案')
q('evs odb', 'VMware / Oracle on AWS。仮に ec2-compute / databases-other。OUT も可')
q('deadline', 'Deadline Cloud（レンダーファーム）を Media として OUT にした')
q('kinesis-video kinesis-video-archived-media kinesis-video-media kinesis-video-signaling kinesis-video-webrtc-storage',
  'Kinesis Video Streams を Media として OUT にした（aws-analytics に入れる案もある）')
q('qbusiness qapps', 'Amazon Q Business は aws-ml-services に仮置き（Business Apps として OUT も可）')
q('lambda-core lambda-microvms lambda-web', '新サービス（モデルの documentation のみで確認）。aws-lambda に仮置き')
q('agent-registry agent-registry-control agent-discovery nova-act opensearchmemory',
  '新サービス。Agent 系を aws-bedrock、opensearchmemory を aws-analytics に仮置き')
q('continuum securityagent network-security-manager', '新サービス。aws-security に仮置き')
q('cloudwatchomni devops-agent aiops', '新サービス。observability / governance-ops に仮置き')
q('apiportal', '新サービス（API の発見・開発者ポータル）。aws-apis-graphql に仮置き')
q('uxc abuse-signal supportauthz', '新サービス。aws-governance-ops に仮置き')
q('credentialbroker credentialbroker-control account-access account-access-runtime iam-toolbox signin',
  '新サービス / 認証系。aws-iam に仮置き')
q('interconnect elb-proxy route53globalresolver', '新サービス。ネットワーク系に仮置き')
q('s3files backup-external', '新サービス。s3files は S3 の UG にあるか未確認')
q('appmonetization rtbfabric', '新サービス。アプリ課金 / 広告取引として OUT にした')
q('cloudextensions appconfigcloudextension', '新サービス（ホスト上の WebAssembly 拡張）。OUT に仮置き')
q('sustainability pricing-plan-manager payments', '新サービス。aws-cost-billing に仮置き')
q('location geo-maps geo-places geo-routes', 'Amazon Location Service。計画に記載なし。GCP の Maps 先例で OUT を提案')
q('mwaa mwaa-serverless', 'Managed Airflow は aws-analytics（GCP は Composer を data-pipelines に置いた先例）')
