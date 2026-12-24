"""IAM サービス名（docs の roles-permissions/<service>）→ 担当スキル。OUT=対象外。"""
P = {}
def a(skill, names):
    for n in names.split():
        assert n not in P, (n, P.get(n), skill)
        P[n] = skill
a('gcp-foundation','cloud iam resourcemanager orgpolicy serviceusage servicemanagement serviceconsumermanagement resourcesettings billing cloudquotas essentialcontacts policyanalyzer policysimulator policyremediatormanager cloudasset identityplatform identitytoolkit managedidentities oauthconfig clientauthconfig apikeys cloudsupport advisorynotifications recommender workloadcertificate cloudlocationfinder domains cloudprivatecatalog maintenance capacityplanner licensemanager cloudhub servicenetworking commerceagreementpublishing commercebusinessenablement commerceoffercatalog commerceorggovernance commercepricemanagement commerceproducer consumerprocurement enterprisepurchasing databasecenter')
a('gcp-run','run runapps appengine appengineflex cloudfunctions cloudtasks cloudscheduler workstations appdevelopmentexperience')
a('gcp-storage','storage storageinsights storagetransfer file lustre parallelstore netapp netappcloudvolumes dellemccloudonefs backupdr transferappliance')
a('gcp-compute','compute batch baremetalsolution oracledatabase osconfig hypercomputecluster tpu confidentialcomputing oci autoscaling')
a('gcp-gke','container gkebackup gkedataplanemanagement gkehub gkemulticloud gkeonprem anthos anthosconfigmanagement anthosidentityservice anthospolicycontroller anthosservicemesh anthosaudit anthossupport multiclusteringress multiclustermetering multiclusterservicediscovery meshcontrolplane krmapihosting kuberun kubernetesmetadata containerthreatdetection containersecurity')
a('gcp-databases-relational','cloudsql alloydb spanner datamigration databasesconsole databaseinsights')
a('gcp-databases-nosql','bigtable firestore memcache memorystore redisenterprisecloud redis')
a('gcp-networking','dns networkconnectivity networkmanagement networksecurity networkservices servicedirectory ids firewallinsights vpcaccess networkactions edgenetwork edgecontainer apim')
a('gcp-security','cloudkms secretmanager certificatemanager privateca publicca accesscontextmanager iap beyondcorp privilegedaccessmanager parametermanager binaryauthorization containeranalysis containerscanning ondemandscanning assuredoss')
a('gcp-security-compliance','securitycenter securitycentermanagement securityposture accessapproval assuredworkloads auditmanager cloudsecuritycompliance cloudsecurityscanner cloudcontrolspartner modelarmor compliancescanning dspm riskmanager riscconfigurationservice securedlandingzone servicesecurityinsights ciem cloudnotifications mandiant axt')
a('gcp-observability','logging monitoring observability cloudtrace cloudprofiler clouddebugger errorreporting servicehealth telemetry')
a('gcp-messaging-workflows','pubsub pubsublite eventarc workflows managedkafka')
# Application Integration / Integration Connectors（2026-11-18 に messaging-workflows から分割。dataconnectors は Integration Connectors との関係を一次情報で確認できず暫定）
a('gcp-integration','integrations connectors dataconnectors')
a('gcp-devops','securesourcemanager artifactregistry cloudbuild clouddeploy source developerconnect apphub designcenter workloadmanager progressiverollout remotebuildexecution containerregistry saasservicemgmt')
a('gcp-iac','config configdelivery deploymentmanager runtimeconfig')
a('gcp-bigquery','bigquery bigqueryconnection bigquerycontinuousquery bigquerydatapolicy bigquerydatatransfer bigquerymigration bigqueryomni bigqueryspark biglake analyticshub datacatalog dataform dataprep geminidataanalytics')
a('gcp-knowledge-catalog','dataplex datalineage')
a('gcp-agent-platform','aiplatform automl automlrecommendations vectorsearch geminicloudassist cloudaicompanion geminicodeassistmanagement seclm ml datalabeling')
# Agent Search（旧 Vertex AI Search、Discovery Engine API）と Gemini Enterprise for Customer Experience（2026-11-21 に agent-platform から分割）
a('gcp-agent-search','discoveryengine')
a('gcp-gemini-enterprise-cx','ces contactcenteraiplatform contactcenterinsights')
a('gcp-data-pipelines','dataflow dataproc dataprocrm dataprocessing datafusion datastream datapipelines composer metastore managedflink')
a('gcp-agent-platform-ml','notebooks visualinspection')
# 2026-11-28 に gcp-ai-apis を 4 スキルに分割（_/tools/gcp/durable/ai-apis/decisions.md の案 A）
# 事前学習済み AI API（Speech / TTS / Translation / Vision / Video Intelligence / Natural Language / Document AI / Agent Platform Vision / AI Commerce Search / Talent Solution）
a('gcp-ai-apis','speech translationhub visionai clouddocumentai cloudtranslate retail cloudjobdiscovery timeseriesinsights')
# Dialogflow CX / ES と Agent Assist（Agent Assist の API・IAM は dialogflow）
a('gcp-dialogflow','dialogflow')
# メディア API（Transcoder / Live Stream / Video Stitcher。mediaasset は IAM ページだけ）
a('gcp-media-apis','transcoder livestream videostitcher mediaasset')
# Sensitive Data Protection（旧 Cloud DLP）と Google Cloud Fraud Defense（旧 reCAPTCHA Enterprise）
a('gcp-sdp-fraud-defense','dlp recaptchaenterprise')
# 対象外（2026-11-28、decisions.md）: cloudiot は 2023-08-16 に終了、contentwarehouse（Document AI Warehouse）は 2025-01-16 に終了
a('OUT','cloudiot contentwarehouse')
# 対象外: fleetengine・routeoptimization は docs が Google Maps Platform（developers.google.com/maps）側
a('OUT','fleetengine routeoptimization')
# 対象外: telcoautomation（Telecom Network Automation）は業界別 API（製品メニューの Industry Specific）
a('OUT','telcoautomation')
# 対象外: stream（Immersive Stream）・speakerid・cloudoptimization は docs が無い（404 / リダイレクト）
a('OUT','stream speakerid cloudoptimization')
# 2026-11-30 ユーザー決定（durable/apimig/decisions.md）: 案 A の 5 スキル
a('gcp-api-management','apihub apigateway endpoints apigeeregistry servicebroker')
a('gcp-apigee','apigee')
a('gcp-apigee-ops','apigeeconnect')
a('gcp-hybrid-migration','vmmigration migrationcenter cloudmigration gdchardwaremanagement applianceactivation')
a('gcp-vmware-engine','vmwareengine')
# 対象外: endpointsportal（Cloud Endpoints Portal は 2023-03-21 に終了）、rapidmigrationassessment（Rapid Migration Assessment は 2025-06-30 に終了）
a('OUT','endpointsportal rapidmigrationassessment')
a('OUT','datastudio cloudtestservice cloudtoolresults devicestreaming firebase firebaseabt firebaseanalytics firebaseappcheck firebaseappdistro firebaseapphosting firebaseauth firebasecloudmessaging firebasecrash firebasedatabase firebasedataconnect firebasedynamiclinks firebaseextensions firebaseextensionspublisher firebasehosting firebaseinappmessaging firebasemessagingcampaigns firebaseml firebasemods firebaseperformance firebaserules firebasestorage firebasevertexai fcmdata chat gsuiteaddons workspacemarketplace looker chronicle chroniclesm healthcare carestudio lifesciences financialservices issuerswitch androidmanagement mapsadmin mapsanalytics mapsplatformdatasets earth earthengine nestconsole proximitybeacon gameservices enterpriseknowledgegraph marketplacesolutions paymentsresellersubscription readerrevenuesubscriptionlinking subscribewithgoogledeveloper spectrumsas blockchainnodeengine blockchainvalidatormanager  actions aiedgeportal remotingcloud cloudconfig  ')

# Discovery API 名 → 担当スキル（IAM サービス名と一致しないもの）
D = {}
def d(skill, names):
    for n in names.split():
        assert n not in D, n
        D[n] = skill
d('gcp-bigquery','bigqueryreservation')
d('gcp-databases-nosql','bigtableadmin datastore')
d('gcp-foundation','billingbudgets cloudbilling cloudresourcemanager cloudidentity iamcredentials policytroubleshooter servicecontrol sts kmsinventory oslogin cloudcommerceprocurement cloudproductregistry cloudnumberregistry cloudchannel developerknowledge agentidentity agentidentitycredentials')
d('gcp-security','webrisk')
d('gcp-security-compliance','websecurityscanner')
d('gcp-observability','clouderrorreporting')
d('gcp-cli','cloudshell')
d('gcp-agent-platform-ml','colaboratory')
d('gcp-agent-platform','agentregistry deepreview')
# Recommendations AI（後継は Retail API = gcp-ai-apis の retail）
d('gcp-ai-apis','recommendationengine')
d('gcp-ai-apis','documentai texttospeech translate vision videointelligence')
# Natural Language（language）と Talent Solution（jobs、IAM 名は cloudjobdiscovery）は 2026-11-28 に OUT から移した（ガイドを gcp-ai-apis に収録するため、decisions.md）
d('gcp-ai-apis','language jobs')
# Google Tasks API (tasks.googleapis.com) は Workspace の ToDo API で Cloud Tasks (cloudtasks) とは別。対象外にする
d('gcp-storage','storagebatchoperations')
d('gcp-databases-relational','sqladmin')
d('gcp-messaging-workflows','workflowexecutions')
d('gcp-networking','trafficdirector')
d('gcp-devops','devicerun')
d('OUT','tasks toolresults testing datastudio abusiveexperiencereport acceleratedmobilepageurl addressvalidation adexchangebuyer2 adexperiencereport admin admob adsense adsenseplatform agenciesandbrands airquality alertcenter analyticsadmin analyticsdata androiddeveloperidstatus androiddeviceprovisioning androidenterprise androidpublisher appsmarket areainsights authorizedbuyersmarketplace blogger books businessprofileperformance calendar checks chromemanagement chromepolicy chromeuxreport chromewebstore civicinfo classroom cloudsearch css curationpartners customsearch datamanager dataportability dfareporting digitalassetlinks discovery displayvideo docs doubleclickbidmanager doubleclicksearch drive driveactivity drivelabels factchecktools fcm firebaseappdistribution firebasecrashlytics fitness forms ftp games gamesConfiguration gamesManagement gmail gmailpostmastertools groupsmigration groupssettings health homegraph indexing keep kgsearch libraryagent licensing localservices manufacturers marketingplatformadmin meet merchantapi mybusinessaccountmanagement mybusinessbusinessinformation mybusinesslodging mybusinessnotifications mybusinessplaceactions mybusinessqanda mybusinessverifications oauth2 pagespeedonline people places playcustomapp playdeveloperreporting playgrouping playintegrity pollen poly prod_tt_sasportal realtimebidding reseller safebrowsing sasportal script searchads360 searchconsole sheets siteVerification slides smartdevicemanagement solar streetviewpublish tagmanager threatintelligence travelimpactmodel vault verifiedaccess versionhistory walletobjects webcontentpublisher webfonts workspaceevents youtube youtubeAnalytics youtubereporting')
def skill_for_api(api):
    # IAM の担当（P）と Discovery の担当（D）が違うサービスは、REST の生成先を D に従う（IAM ページは P を直接引く）
    return D.get(api) or P.get(api)

# 2026-12-23 追加分。製品ページで所属を確認できないサービスは、生成ページの Notes に推定と記す
a('gcp-foundation','workloadidentity fpnv browser')
a('gcp-security','faulttesting')
a('gcp-security-compliance','externalexposure threatintelligence wiz workspacekeyaccess')
a('gcp-storage','ftp storagebatchoperations')
a('gcp-agent-platform','agentgateway agentidentity iamconnectors agentregistry mcp generativelanguage businessaicode')

# 2026-12-23 追加分。製品ページで所属を確認できないサービスは、生成ページの Notes に推定と記す
a('gcp-api-management','cloudapiregistry')
a('gcp-databases-relational','mcptoolbox')
a('gcp-networking','cloudnumberregistry serviceextensions')
a('gcp-devops','appoptimize apphubendpoint devicerun saasconfig')
a('gcp-observability','apptopology telemetrymanagement firebasetelemetry firebasetelemetryadmin')

# 対象外（2026-12-24、理由は gen_index.py の OUT_REASON）: Maps Platform・Google Health API・Google Flow・業界別 API・docs の無いサービス
a('OUT','roads navigationconnect health flow universalledger automotivecustomdata')
# 職務別の定義済みロール（`roles/iam.*`）の一覧。製品ではないが iam と同じ担当に置く（ID・表示名・説明は手書きページに収録、権限の一覧は未収録）
a('gcp-foundation','jobfunctions')
