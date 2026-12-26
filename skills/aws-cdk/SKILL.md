---
name: aws-cdk
description: >
  AWS (Amazon Web Services) の AWS CDK v2。aws-cdk-lib・construct(Mixins・Facades)・App・Stack・Stage・環境、CDK CLI(cdk init/synth/deploy/bootstrap/refactor/migrate/--hotswap/cdk.json)、CDK Pipelines、CDK Toolkit Library。入門(Lambda・複数 stack・Fargate)・TS/JS/Python/Go・v1→v2移行・トラブルシューティング(NoSuchBucket/removalPolicy)・OpenPGP鍵・versioning・安定性・telemetry。CloudFormation は aws-cloudformation、Google Cloud IaC は gcp-iac と別。
user-invocable: false
---

# aws-cdk

AWS (Amazon Web Services) の AWS CDK (Cloud Development Kit) v2 の Developer Guide を収録するスキル。**現時点で収録しているのは手書きガイドの第 1〜27 部（14 カテゴリ 231 ページ）**。

- Construct Library のモジュール README は `aws-cdk-lib`（コア・2 分割）・`assertions`、および `aws-acmpca` から `aws-synthetics` までのアルファベット順のモジュールと `cloud-assembly-schema`（`aws-apigateway` は 2 分割、`aws-appsync` は 2 分割、`aws-bedrockagentcore` は 3 分割、`aws-cloudfront` は 2 分割、`aws-cloudwatch` は 2 分割、`aws-codepipeline-actions` は 2 分割、`aws-cognito` は 2 分割、`aws-dynamodb` は 2 分割、`aws-ec2` は 3 分割、`aws-ecs` は 3 分割、`aws-ecs-patterns` は 2 分割、`aws-eks` は 2 分割、`aws-eks-v2` は 2 分割、`aws-elasticloadbalancingv2` は 2 分割、`aws-glue` は 2 分割、`aws-lambda` は 3 分割、`aws-rds` は 2 分割、`aws-stepfunctions` は 2 分割、`aws-stepfunctions-tasks` は 2 分割、`pipelines` は 2 分割。同じ一覧に `custom-resources`・`cx-api`・`lambda-layer-awscli`・`lambda-layer-node-proxy-agent`・`region-info`・`triggers` も含む。一覧は `references/construct-library/README.md`）。未収録: AWS CDK Blocks（新製品）の 27 ページ、In Java / In C# の 2 ページ（SDK 言語外）、Document history
- 公式の短いページ 11 件は関連ページの `###` の節に統合してある。統合した URL は統合先の `## Notes` の `- Source:` 行にある

参照本文は英語（docs.aws.amazon.com の Markdown twin の転記）。

## ディレクトリ構成

```text
skills/aws-cdk/
  SKILL.md
  LICENSE.md                                  # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0 / Apache-2.0）
  references/
    overview/                                 # 概要・CLI・deploy・移行・トラブルシューティング
    getting-started/                          # 前提条件・最初の CDK app・言語別ガイド・サンプル・動画
    core-concepts/                            # 言語・app・stack・stage・construct・環境・bootstrap・token・context・aspects
    developing-cdk-applications/              # 環境設定・escape hatch・IAM grant・validation・Blueprints・テスト・how-to・best practices
    deploying-cdk-applications/               # synthesis・bootstrap のカスタマイズ・CDK Pipelines・asset・refactor・migrate・deploy のトラブルシュート
    configure-security-credentials/           # CDK CLI の認証情報・IAM Identity Center の例
    configure-plugins/                        # CDK Toolkit plugin
    aws-cdk-cli-command-reference/            # `cdk` 各コマンドの引数・オプション・例
    cdk-toolkit-library/                      # `@aws-cdk/toolkit-lib` の actions・cloud assembly source・IoHost・messages
    tools-that-work-with-the-cdk/             # SAM CLI・AWS Emulator によるローカルテスト
    security/                                 # IAM・セキュリティ
    versioning-and-stability/                 # サポート対象の Node.js の版
    telemetry/                                # usage data・CLI telemetry
    construct-library/                        # Construct Library のモジュール README
```

カテゴリに `README.md`（索引表）がある。

## 探索手順

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- 言語は JavaScript / TypeScript、Python、Rust、AWS CLI / シェルのみ収録。Java・C#・Go のコードは省いてあり（Go は `work-with-cdk-go.md` の散文のみ収録）、省いた言語は各ページの `## Notes` の `- Dropped languages:` 行にある
- コードの無い公式ページには、同じスキルの関連ページから転記した例を `Snippet taken from <URL>` の行付きで置いてある（`## Notes` にも理由を記載）
- `skill.md` は AWS が公開している同名のエージェントスキル（`aws-cdk`）のインストール方法を述べるページで、本スキルとは別物
- 版: ガイドの Document history の最新エントリは 2026-10-10、取得日は 2026-12-02

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| CDK とは何か、CLI のインストール、`cdk init` / `synth` / `deploy` / `diff` / `import` / `watch` / `--hotswap` / `cdk.json`、deploy の流れ、API リファレンスの場所、CDK Toolkit Library、v1 から v2 への移行、`NoSuchBucket` / `--app is required` / resource 数上限などのエラー、共有責任モデル、OpenPGP 鍵、AWS 公開のエージェントスキルの入れ方を知りたい | overview | [references/overview/README.md](references/overview/README.md) |
| CDK の前提条件、最初の CDK app、TypeScript / JavaScript / Python / Go 別の使い方、サーバーレス・複数 stack・ECS Fargate の例、公式動画一覧を知りたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| 対応言語と jsii、ライブラリ構成、project・app・construct tree、stack・nested stack・stage、construct の階層（L1 / L2 / L3）・Mixins・Facades を知りたい | core-concepts | [references/core-concepts/README.md](references/core-concepts/README.md) |
| 環境（account / Region）と bootstrap、resource の参照・grant・removal policy、識別子、token・CfnParameter・tags・assets・permissions・context・feature flags・aspects を知りたい | core-concepts | [references/core-concepts/README.md](references/core-concepts/README.md) |
| 環境（`CDK_DEFAULT_ACCOUNT`・`--profile`）の設定、L1 の escape hatch / raw override、L2 の IAM grant・`Role.customizeRoles()`、synthesis 時の validation（cdk-nag）、Blueprints、CDK のテスト（`Template.fromStack`・`Match`・snapshot）、環境変数・CfnParameter・`CfnInclude`・SSM・Secrets Manager・context の値の取得、CloudFormation Public Registry、best practices を知りたい | developing-cdk-applications | [references/developing-cdk-applications/README.md](references/developing-cdk-applications/README.md) |
| synthesis と synthesizer（`DefaultStackSynthesizer` ほか）、`cdk bootstrap` の設定・カスタマイズ（qualifier・`--trust`・permissions boundary）、CDK Pipelines、コンテナイメージ asset、`cdk refactor`、`cdk migrate`、deploy 時のエラーの調べ方を知りたい | deploying-cdk-applications | [references/deploying-cdk-applications/README.md](references/deploying-cdk-applications/README.md) |
| CDK CLI の認証情報の設定、IAM Identity Center（`aws configure sso`）での自動トークン更新の例を知りたい | configure-security-credentials | [references/configure-security-credentials/README.md](references/configure-security-credentials/README.md) |
| CDK Toolkit の plugin（credential provider など）の作り方・読み込み方を知りたい | configure-plugins | [references/configure-plugins/README.md](references/configure-plugins/README.md) |
| `cdk deploy` / `diff` / `destroy` / `drift` / `gc` / `orphan` / `rollback` / `watch` / `flags` / `notices` / `bootstrap` ほか各コマンドの全オプション、グローバルオプションを知りたい | aws-cdk-cli-command-reference | [references/aws-cdk-cli-command-reference/README.md](references/aws-cdk-cli-command-reference/README.md) |
| Toolkit Library でプログラムから synth / deploy / destroy / watch、cloud assembly source、メッセージ（IoHost）と interaction、CI/CD 例を知りたい | cdk-toolkit-library | [references/cdk-toolkit-library/README.md](references/cdk-toolkit-library/README.md) |
| `sam local` / `sam build`・AWS Emulator で CDK app をローカルテストしたい | tools-that-work-with-the-cdk | [references/tools-that-work-with-the-cdk/README.md](references/tools-that-work-with-the-cdk/README.md) |
| CDK の IAM・bootstrap ロール権限・least privilege のベストプラクティスを知りたい | security | [references/security/README.md](references/security/README.md) |
| `aws-cdk-lib` コア（Stack synthesizer・cross-stack 参照の strength・Duration / Size・SecretValue・ARN・custom resource provider・CfnOutput / CfnParameter / CfnMapping・RemovalPolicies・Annotations・Mixins・Aspects）、`assertions`（`Template`・`Match`・`Capture`）、ACM PCA・API Gateway（`RestApi`・`HttpApi`・authorizer）・AppConfig・Application Auto Scaling・App Mesh・AppSync・EC2 Auto Scaling・Backup・Batch・Bedrock・AgentCore・ACM（Certificate Manager）・AWS Chatbot・CloudFront（Distribution・Lambda@Edge・CloudFront Functions・Origins の S3 / OAC・ALB・VPC origin・Function URL）・CloudTrail（`Trail`）・CloudWatch（Omni の Domain / Space・Metric・Alarm・Dashboard・alarm actions）・CodeBuild（Project・source・build environment・report group）・CodeCommit・CodeDeploy（EC2 / Lambda / ECS deployment group・config）・CodeGuru Profiler・CodePipeline（Pipeline・stage・trigger・variable）・CodePipeline Actions（source / build / deploy / approval / invoke / Commands）・CodeStar Notifications・Cognito（User Pool・App Client・Identity Pool）・AWS Config（managed / custom rule）・DocumentDB（`DatabaseCluster`）・DynamoDB（`TableV2`・global tables・GSI・Streams・resource policy）・EC2（VPC・subnet・Security Group・VPC endpoint・VPN・Instance・Launch Template・User Data）・ECR（`Repository`・lifecycle rule）・ECR Assets（`DockerImageAsset`・`TarballImageAsset`）・ECS（Cluster・TaskDefinition・FargateService / Ec2Service / ExternalService・capacity provider・Service Connect・ECS Exec・blue/green / linear / canary）・ECS Patterns（`ApplicationLoadBalancedFargateService` ほか）・EFS（`FileSystem`・`AccessPoint`）・EKS（`Cluster`・managed node group・Fargate profile・Auto Mode・Access Entry・kubectl handler・Helm / CDK8s・Service Account / Pod Identity）・EKS v2（`aws-eks-v2`）・Elastic Load Balancing（classic `LoadBalancer`）・ELBv2（ALB / NLB・Listener・TargetGroup・ListenerAction・mTLS TrustStore）・OpenSearch（`aws-elasticsearch` の `Domain`）・EventBridge（`Rule`・`EventBus`・event targets）・FSx（Lustre / ONTAP ほか）・Global Accelerator（`Accelerator`・endpoint）・Glue（Job・Catalog・Database・Table・Partition Projection・Data Quality Ruleset・SecurityConfiguration）・IAM（Role・Policy・PolicyStatement・Principal・grant・permissions boundary・AccessKey）・Inspector（L1 のみ）・Kinesis（Stream・Stream Consumer・resource policy）・Data Firehose（DeliveryStream・destination）・KMS（Key・Alias・key policy）・Lambda（Function・Code / bundling・Version / Alias・Function URL・Layer・Capacity Provider・event source mapping・WebFunction）・Lambda Destinations（onSuccess / onFailure）・Lambda Event Sources（SQS / S3 / SNS / DynamoDB Streams / Kinesis / Kafka）・Lambda Node.js（`NodejsFunction`・esbuild bundling・command hooks・Docker bundling）・CloudWatch Logs（LogGroup・LogRetention・SubscriptionFilter / destinations・MetricFilter・Data Protection Policy・Transformer）・OpenSearch Service（`aws-opensearchservice` の `Domain`・fine grained access control・UltraWarm）・RDS（`DatabaseCluster`・`DatabaseInstance`・Serverless v2・Credentials・rotation・RDS Proxy・IAM 認証・Data API）・Route 53（`HostedZone`・record・cross-account delegation・DNSSEC）・Route 53 Patterns（`HttpsRedirect`）・Route 53 Targets（alias target）・S3（`Bucket`・暗号化・Block Public Access・access logs・`autoDeleteObjects`・notifications・replication）・S3 Assets（`Asset`）・S3 Deployment（`BucketDeployment`・`Source`）・S3 Notifications・EventBridge Scheduler（`Schedule`・`ScheduleGroup`）・Scheduler Targets・Secrets Manager（`Secret`・rotation）・Service Catalog（Portfolio・Product）・Cloud Map（servicediscovery の namespace / service）・SES（EmailIdentity・receipt rule・configuration set・actions）・Signer（`SigningProfile`）・SNS（`Topic`・TopicPolicy・FIFO）・SNS Subscriptions・SQS（`Queue`・DLQ・暗号化）・SSM（`StringParameter`・`valueFromLookup`）・Step Functions（`StateMachine`・JSONata / JSONPath・Map / Distributed Map・Activity・暗号化・permission grants）・Step Functions Tasks（`LambdaInvoke`・`CallAwsService`・`EcsRunTask`・`HttpInvoke`・EMR / Glue / SageMaker / DynamoDB の各タスク）・Synthetics（`Canary`・`Group`）・Cloud Assembly Schema（`manifest.json`）・Custom Resources（Provider framework・`AwsCustomResource`）・cx-api（V2 feature flags）・Lambda layer（`AwsCliLayer`・`NodeProxyAgentLayer`）・CDK Pipelines（`CodePipeline`・`ShellStep`・`CodeBuildStep`）・`RegionInfo`・Triggers（`TriggerFunction`）の README を知りたい | construct-library | [references/construct-library/README.md](references/construct-library/README.md) |
| サポート対象の Node.js の版、usage data・CLI telemetry の収集と opt out を知りたい | versioning-and-stability / telemetry | [references/versioning-and-stability/README.md](references/versioning-and-stability/README.md) / [references/telemetry/README.md](references/telemetry/README.md) |

`samples/` と `scripts/` は本スキルに無い。

## 他スキルとの使い分け

- CloudFormation テンプレート（JSON / YAML）そのものは `aws-cloudformation`。本スキルは CDK がテンプレートを合成して deploy する側
- Google Cloud の Infrastructure as Code（Terraform / Infrastructure Manager）は `gcp-iac`、GKE（マネージド Kubernetes）は `gcp-gke`
- CDK for Terraform（CDKtf）・CDK for Kubernetes（CDK8s）・Projen は対象外（CDK と同じ Construct Programming Model を使う別ツール）
- Lambda を使うサンプルの AWS Lambda は AWS のサービスで、Cloudflare Workers・Vercel・Cloud Run functions は `cloudflare-workers`・`vercel`・`gcp-run`
- DynamoDB のテーブル API は `aws-dynamodb`、`upstash`（Redis）・`gcp-databases-nosql` とは別
- コンテナイメージのビルドは `docker`、AWS CLI のコマンドは `aws-cli`、IAM は `aws-iam`
- IAM Identity Center の設定は GitHub OIDC の `github-docs`、`anthropic-admin-platform` / `openai-platform-ops` の SSO とは別
- AWS が公開している同名のエージェントスキル（`npx skills add https://github.com/aws/agent-toolkit-for-aws --skill aws-cdk` で入る）は本スキルとは別物

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日を記載）:

- 手書きガイド: AWS CDK v2 Developer Guide (https://docs.aws.amazon.com/cdk/v2/guide/) の Markdown twin、取得 2026-12-02、Document history の最新エントリ 2026-10-10（ドキュメント本文は CC BY-SA 4.0、コードは MIT-0）
- AWS Construct Library のモジュール README: npm aws-cdk-lib の jsii アセンブリ（Apache-2.0、LICENSE.md の 6 章）。2.279.0 で更新したページは 2.279.0（取得 2026-12-24 / 2026-12-26）、他は 2.278.0（取得 2026-12-02）。版は各ページの `## Notes` の `- Source:` 行

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- `docs.aws.amazon.com` のドキュメント本文由来の内容（`references/` の各ページ）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメント中のコード（各ページの fenced code）は MIT-0
- Apache-2.0 の素材（`references/construct-library/` のモジュール README）は Apache-2.0。全文は LICENSE.md の 6 章

改変内容: 抜粋、トピック単位のページへの再構成、短い公式ページの統合、コードの無いページへの同スキル内からのコードの転記（`Snippet taken from` 行付き）、Java・C#・Go の言語タブの除外、callout の GitHub alert 記法への変換、ページ内リンク一覧・画像・リンク一覧（Next steps / Learn more）の省略、markdownlint に合わせた機械的変更（強調記号内側の空白の除去、ページ内リンクの絶対 URL 化）、モジュール README の見出しレベル調整と長い README の分割。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
