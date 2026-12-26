---
name: aws-services-index
description: >
  AWS (Amazon Web Services) の全サービス索引。api-models-aws の 459 サービス (モデル id) から担当 aws-* スキル・収録状況 (収録済み / 未収録（予定） / 対象外)・AWS CLI 名前空間・IAM prefix・sdkId・API version・公式ガイド URL を逆引き。
  収録済み 26 スキル: aws-iam・aws-s3・aws-lambda・aws-dynamodb・aws-cognito・aws-cloudformation、EC2・RDS・SQS・SNS・Bedrock・CloudWatch・ECS・EKS・KMS・SageMaker・Glue・Athena 等。未収録（予定）0 件、IoT・Media Services・Marketplace 等は対象外。
  GCP は gcp-services-index。
user-invocable: false
---

# aws-services-index

AWS (Amazon Web Services) 全サービスの索引スキル。サービス名・モデル id・CLI 名前空間から、担当する `aws-*` 深層スキルと収録状況・AWS CLI 名前空間・IAM prefix・sdkId・API version・公式ガイドの URL を引く。
深層スキルへの導線であり、代替ではない（operation・IAM アクション・ガイドの本文は担当スキルが持つ）。

## 収録状況

サービスの単位は `aws/api-models-aws` のモデル（`models/<id>/`）で、1 モデル = 1 ページ（`references/services/<id>.md`）。各ページの Options 表の `Skill` 行が状況を示す。上流がモデルを削除した `proton`・`lookoutequipment`（2026-12-23）のページも、削除前の pin の内容のまま保持する（`## Notes` に記載）。

| `Skill` 行の表記 | 意味 | 件数 |
| --- | --- | --- |
| ``Covered by `<skill>` `` | 収録済み。担当スキルに operation（`references/api/<id>/`）と IAM アクションがある（手書きガイドの有無はスキルによる） | 342 |
| ``Not yet covered (planned: `<skill>`)`` | 未収録（予定）。担当スキルは作成予定（現在は 0 件。pin を上げて新しいモデルが増えたときに使う） | 0 |
| `Out of scope` | 対象外（下記「対象外」） | 117 |

- 収録済み（342 サービス）: `aws-iam`（16: `coda` / `coda-access` / `iam` / `sts` / `sso` / `sso-oidc` / `sso-admin` / `identitystore` / `accessanalyzer` / `rolesanywhere` / `signin` / `iam-toolbox` / `account-access` / `account-access-runtime` / `credentialbroker` / `credentialbroker-control`）・`aws-s3`（5: `s3` / `s3-control` / `s3tables` / `s3vectors` / `s3files`）・`aws-lambda`（4: `lambda` / `lambda-core` / `lambda-microvms` / `lambda-web`）・`aws-dynamodb`（3: `dynamodb` / `dynamodb-streams` / `dax`）・`aws-cognito`（3: `cognito-identity-provider` / `cognito-identity` / `cognito-sync`）・`aws-cloudformation`（2: `cloudformation` / `cloudcontrol`）・`aws-security`（32: `acm` / `acm-pca` / `cloudhsm` / `cloudhsm-v2` / `continuum` / `detective` / `directory-service` / `directory-service-data` / `fms` / `guardduty` / `inspector` / `inspector-scan` / `inspector2` / `kms` / `macie2` / `network-security-manager` / `payment-cryptography` / `payment-cryptography-data` / `pca-connector-ad` / `pca-connector-scep` / `secrets-manager` / `security-ir` / `securityagent` / `securityhub` / `securitylake` / `shield` / `signer` / `signer-data` / `verifiedpermissions` / `waf` / `waf-regional` / `wafv2`）・`aws-networking`（22: `arc-region-switch` / `arc-zonal-shift` / `cloudfront` / `cloudfront-keyvaluestore` / `direct-connect` / `global-accelerator` / `interconnect` / `internetmonitor` / `network-firewall` / `networkflowmonitor` / `networkmanager` / `networkmonitor` / `route-53` / `route-53-domains` / `route53-recovery-cluster` / `route53-recovery-control-config` / `route53-recovery-readiness` / `route53globalresolver` / `route53profiles` / `route53resolver` / `servicediscovery` / `vpc-lattice`）・`aws-app-integration`（18: `appflow` / `appintegrations` / `b2bi` / `cloudwatch-events` / `eventbridge` / `eventbridgev2` / `mailmanager` / `mq` / `pinpoint-email` / `pipes` / `scheduler` / `schemas` / `ses` / `sesv2` / `sfn` / `sns` / `sqs` / `swf`）・`aws-ec2-compute`（17: `application-auto-scaling` / `auto-scaling` / `auto-scaling-plans` / `batch` / `dlm` / `ebs` / `ec2` / `ec2-instance-connect` / `elastic-beanstalk` / `elastic-load-balancing` / `elastic-load-balancing-v2` / `elb-proxy` / `evs` / `imagebuilder` / `lightsail` / `pcs` / `rbin`）・`aws-observability`（16: `aiops` / `amp` / `application-insights` / `application-signals` / `cloudtrail` / `cloudtrail-data` / `cloudwatch` / `cloudwatch-logs` / `cloudwatchomni` / `devops-guru` / `grafana` / `oam` / `observabilityadmin` / `rum` / `synthetics` / `xray`）・`aws-bedrock`（12: `agent-discovery` / `agent-registry` / `agent-registry-control` / `bedrock` / `bedrock-agent` / `bedrock-agent-runtime` / `bedrock-agentcore` / `bedrock-agentcore-control` / `bedrock-data-automation` / `bedrock-data-automation-runtime` / `bedrock-runtime` / `nova-act`）・`aws-containers`（5: `app-mesh` / `apprunner` / `ecr` / `ecr-public` / `ecs`）・`aws-apis-graphql`（5: `api-gateway` / `apigatewaymanagementapi` / `apigatewayv2` / `apiportal` / `appsync`）・`aws-rds-aurora`（4: `dsql` / `pi` / `rds` / `rds-data`）・`aws-eks`（2: `eks` / `eks-auth`）・`aws-sam`（1: `serverlessapplicationrepository`）・`aws-governance-ops`（39: `abuse-signal` / `account` / `appconfig` / `appconfigdata` / `artifact` / `auditmanager` / `chatbot` / `config-service` / `controlcatalog` / `controltower` / `devops-agent` / `fis` / `health` / `license-manager` / `license-manager-linux-subscriptions` / `license-manager-user-subscriptions` / `mpa` / `notifications` / `notificationscontacts` / `organizations` / `ram` / `resiliencehub` / `resiliencehubv2` / `resource-explorer-2` / `resource-groups` / `resource-groups-tagging-api` / `service-catalog` / `service-catalog-appregistry` / `service-quotas` / `ssm` / `ssm-contacts` / `ssm-guiconnect` / `ssm-incidents` / `ssm-quicksetup` / `support` / `support-app` / `supportauthz` / `trustedadvisor` / `uxc`）・`aws-ml-services`（35: `comprehend` / `forecast` / `forecastquery` / `frauddetector` / `kendra` / `kendra-ranking` / `lex-model-building-service` / `lex-models-v2` / `lex-runtime-service` / `lex-runtime-v2` / `lookoutequipment` / `machine-learning` / `personalize` / `personalize-events` / `personalize-runtime` / `polly` / `qapps` / `qbusiness` / `rekognition` / `sagemaker` / `sagemaker-a2i-runtime` / `sagemaker-edge` / `sagemaker-featurestore-runtime` / `sagemaker-gateway-runtime` / `sagemaker-geospatial` / `sagemaker-inference-router-runtime` / `sagemaker-metrics` / `sagemaker-runtime` / `sagemaker-runtime-http2` / `sagemakerjobruntime` / `sagemakertrainingsessionruntime` / `textract` / `transcribe` / `transcribe-streaming` / `translate`）・`aws-analytics`（32: `athena` / `cleanrooms` / `cleanroomsml` / `cloudsearch` / `cloudsearch-domain` / `data-pipeline` / `databrew` / `dataexchange` / `datazone` / `elasticsearch-service` / `emr` / `emr-containers` / `emr-serverless` / `entityresolution` / `firehose` / `glue` / `kafka` / `kafkaconnect` / `kinesis` / `kinesis-analytics` / `kinesis-analytics-v2` / `lakeformation` / `mwaa` / `mwaa-serverless` / `opensearch` / `opensearchmemory` / `opensearchserverless` / `osis` / `quicksight` / `redshift` / `redshift-data` / `redshift-serverless`）・`aws-cost-billing`（20: `applicationcostprofiler` / `bcm-dashboards` / `bcm-data-exports` / `bcm-recommended-actions` / `billing` / `billingconductor` / `budgets` / `compute-optimizer` / `compute-optimizer-automation` / `cost-and-usage-report-service` / `cost-explorer` / `cost-optimization-hub` / `freetier` / `invoicing` / `payments` / `pricing` / `pricing-plan-manager` / `savingsplans` / `sustainability` / `taxsettings`）・`aws-databases-other`（16: `clouddirectory` / `database-migration-service` / `docdb` / `docdb-elastic` / `elasticache` / `keyspaces` / `keyspacesstreams` / `memorydb` / `neptune` / `neptune-graph` / `neptunedata` / `odb` / `simpledbv2` / `timestream-influxdb` / `timestream-query` / `timestream-write`）・`aws-devtools-cicd`（15: `cloud9` / `codeartifact` / `codebuild` / `codecatalyst` / `codecommit` / `codeconnections` / `codedeploy` / `codeguru-reviewer` / `codeguru-security` / `codeguruprofiler` / `codepipeline` / `codestar-connections` / `codestar-notifications` / `device-farm` / `proton`）・`aws-storage-other`（13: `backup` / `backup-external` / `backup-gateway` / `backupsearch` / `datasync` / `drs` / `efs` / `fsx` / `glacier` / `snow-device-management` / `snowball` / `storage-gateway` / `transfer`）・`aws-amplify`（4: `amplify` / `amplifybackend` / `amplifyuibuilder` / `amplifygen3`）・`aws-well-architected`（1: `wellarchitected`）
- 未収録（予定）: 0 件。波 3 までに担当スキル 26 本がすべて作成され、`Not yet covered` のページは無い。担当スキルが新しく作られるサービスが増えたら、そのページの `Skill` 行を更新する
- 横断スキル `aws-cli`（CLI の設定・出力・wait コマンド）・`aws-cdk`（CDK）・`aws-sdk-js` / `aws-sdk-python` / `aws-sdk-rust`（SDK）は特定のサービスのモデルを持たないため、サービスページの `Skill` 行には出ない
- Service Authorization Reference にだけあり対応するモデルが無い IAM prefix（`s3express`・`rds-db`・`ssmmessages` 等）はページを持たない

## 対象外

次の領域のサービスは `Out of scope` と表記し、深層スキルを作らない（計画の「対象外（当面）」）。

- AWS Marketplace・AWS Partner Central（`marketplace-*` / `partnercentral-*` / `startups`）、AWS Pricing Calculator（`bcm-pricing-calculator`）
- IoT（`iot*` / `greengrass*`）、AWS Ground Station、Amazon Braket
- Media Services（`media*` / `ivs*` / `elementalinference`）と Kinesis Video Streams（`kinesis-video*`）、AWS Deadline Cloud
- Amazon GameLift（`gamelift` / `gameliftstreams`）
- End User Computing（WorkSpaces 系・AppStream 2.0・WorkDocs）
- Business Applications（Amazon Connect 系・Customer Profiles・Amazon Q in Connect / Wisdom・Voice ID・Chime 系・WorkMail・Wickr・Supply Chain・Pinpoint 系・End User Messaging 系・Mechanical Turk・re:Post Private・AppFabric・RTB Fabric・`appmonetization`）
- Migration（MGN・Migration Hub 系・Application Discovery Service・Mainframe Modernization（`m2`）・Launch Wizard・`ssm-sap`）
- ヘルスケア（HealthLake・HealthOmics・Medical Imaging・Comprehend Medical・`connecthealth`）
- Amazon Managed Blockchain、AWS Outposts（`outposts` / `s3outposts`）、Cloud Extensions（`cloudextensions` / `appconfigcloudextension`）、Amazon Location Service（`location` / `geo-*`）
- `assurance`・`context`

## 対象バージョン・出典

- サービス一覧・概要文・sdkId・API version・`aws.api#service` trait: `aws/api-models-aws` commit `2db75858fb106a3570a7f936172e785c7b2f12c1`、`b62fee37db08daa9e8155b8217b59c755bf40ea0` または `5f67801665323ce243c208079783ed895324e99a`（ページごと。最初は 2026-12-23、最後は 2026-11-30）
- IAM prefix: Service Authorization Reference の Markdown twin `full.md`（取得 2026-12-01、2026-12-23 または 2026-12-26。ページごと）
- CLI 名前空間: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）、2.44.7（取得 2026-12-23）または 2.44.8（取得 2026-12-26。ページごと）
- 公式ガイド URL: docs.aws.amazon.com の各ガイドの `llms.txt`（取得 2026-12-01、2026-12-23 または 2026-12-26（ページごと））

## ディレクトリ構成

```text
skills/aws-services-index/
  SKILL.md
  LICENSE.md                 # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0 / Apache-2.0）
  references/
    services/
      README.md              # 全サービスの索引表（Name = タイトル (`<モデル id>`)、Description = 概要文）
      <モデル id>.md         # 1 サービス 1 ページ（459 ページ）
```

## 探索手順

1. `references/services/README.md` でサービス名（モデルのタイトル。例: `s3` は Amazon Simple Storage Service）またはモデル id を探す
2. 名前で見つからないときは、CLI 名前空間（例 `` `aws route53` ``）や IAM prefix（例 `` `route53` ``）で `references/services/` を grep する。モデル id と CLI 名前空間は一致しないことがある（`route-53` → `aws route53`、`elastic-load-balancing-v2` → `aws elbv2`、`s3` → `aws s3api`）
3. 該当ページの Options 表で `Skill` 行（担当スキルと状況）・`CLI namespace`・`IAM prefix`・`Guides` を確認する
4. `Covered by` なら担当スキルの SKILL.md から operation・IAM アクション（手書きガイドがあればガイド）へ進む。`Not yet covered` / `Out of scope` なら `Guides` 行や Notes の `- Source:` 行の公式 URL を使う

補足:

- 概要文はモデルの `smithy.api#documentation` の最初の文（verbatim）。文書が無いモデルは `(no description in the model)`
- `Guides` 行は `llms.txt` の product 名がモデルのタイトルと完全一致したガイドだけを載せる。一致しないページは `not matched` で、別名のガイドが存在しうる（例: `s3` の API Reference は product 名が「Amazon S3」）
- 各ページの fence は、そのサービスのモデルファイルの `aws.api#service` trait（`sdkId`・`arnNamespace`・`cloudFormationName`・`cloudTrailEventSource`・`endpointPrefix`）を行番号付きで verbatim に借りたもの（`Snippet taken from`）
- `CLI namespace` / `IAM prefix` が `not listed` のものは、出典の一覧にそのサービスが無いことを示す

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| サービス名から担当スキル・収録状況を知りたい | services | references/services/README.md |
| CLI 名前空間・IAM prefix・sdkId・API version を知りたい | services | references/services/README.md |
| サービスの公式ガイド・API リファレンスの URL を知りたい | services | references/services/README.md |
| 対象外のサービスか確かめたい | services | references/services/README.md |

## 他スキルとの使い分け

- operation・データ型・IAM アクション・ガイドは担当の `aws-*` 深層スキル（収録済みは `aws-iam` / `aws-s3` / `aws-lambda` / `aws-dynamodb` / `aws-cognito` / `aws-cloudformation` / `aws-security` / `aws-networking` / `aws-app-integration` / `aws-ec2-compute` / `aws-observability` / `aws-bedrock` / `aws-containers` / `aws-apis-graphql` / `aws-rds-aurora` / `aws-eks` / `aws-sam` / `aws-governance-ops` / `aws-ml-services` / `aws-analytics` / `aws-cost-billing` / `aws-databases-other` / `aws-devtools-cicd` / `aws-storage-other` / `aws-amplify` / `aws-well-architected`）
- CLI の共通設定・出力形式・wait コマンドは `aws-cli`、CDK は `aws-cdk`、SDK は `aws-sdk-js` / `aws-sdk-python` / `aws-sdk-rust`
- Google Cloud のプロダクト索引は `gcp-services-index`。Cloudflare・Supabase・Upstash 等の他社サービスは各スキル

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- サービス一覧・概要文・sdkId・API version・fence の `aws.api#service` trait: `aws/api-models-aws` の Smithy モデル、commit `2db75858fb106a3570a7f936172e785c7b2f12c1`、`b62fee37db08daa9e8155b8217b59c755bf40ea0` または `5f67801665323ce243c208079783ed895324e99a`（版はページごと。Apache-2.0）
- IAM prefix: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`）の Markdown twin `full.md`、取得 2026-12-01、2026-12-23 または 2026-12-26（ページごと）（CC BY-SA 4.0）
- CLI 名前空間: AWS CLI v2 command reference 2.44.8（取得 2026-12-26）、2.44.7（取得 2026-12-23）または 2.42.7（取得 2026-12-01。ページごと、`https://docs.aws.amazon.com/cli/latest/reference/`）
- 公式ガイド URL: docs.aws.amazon.com の各ガイドの `llms.txt`（取得 2026-12-01、2026-12-23 または 2026-12-26（ページごと））
- 担当スキル: 本リポジトリの割り当て表（計画の Phase 0-5）と、収録済みスキルの有無

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメント由来の内容（IAM prefix、CLI 名前空間、ガイド URL）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコードは MIT-0（本スキルの fence は docs 由来ではなくモデル由来）
- Smithy モデル由来の概要文・sdkId・API version・fence は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋（モデルの `smithy.api#documentation` の最初の文、`aws.api#service` trait の行範囲）、サービス単位のページへの再構成、Markdown 表への変換（`smithy.api#documentation` の HTML の Markdown 化を含む）、`Snippet taken from` によるモデルの行の転記。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
