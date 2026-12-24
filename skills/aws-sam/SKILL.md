---
name: aws-sam
description: >
  AWS (Amazon Web Services) の AWS SAM CLI・導入・テンプレート仕様(Globals・LanguageExtensions・Fn::ForEach・AWS::Serverless::Function/Api/HttpApi/WebSocketApi/StateMachine/GraphQLApi・生成リソース・ポリシーテンプレート)、Serverless Application Repository(serverlessapplicationrepository、serverlessrepo) の operation・データ型・IAM アクション。サーバーレスアプリ公開・共有・デプロイ。CreateApplication・ListApplications・CreateCloudFormationChangeSet・PutApplicationPolicy
user-invocable: false
---

# aws-sam

AWS (Amazon Web Services) の AWS SAM と AWS Serverless Application Repository のスキル。**収録しているのは AWS SAM のテンプレート仕様、`AWS::Serverless::Function` とそのプロパティ型、`AWS::Serverless::Api`・`AWS::Serverless::HttpApi`・`AWS::Serverless::WebSocketApi` とそのプロパティ型、`AWS::Serverless::StateMachine`・`AWS::Serverless::GraphQLApi` とそのプロパティ型、その他の `AWS::Serverless::*`（`Application`・`CapacityProvider`・`Connector`・`LayerVersion`・`MicrovmImage`・`NetworkConnector`・`SimpleTable`・`WebFunction`）の本体とプロパティ型、開発ガイド（概要、導入、SAM CLI の使い方、サンプルアプリケーション、作成・ビルド、テスト・デバッグ、デプロイ、監視、公開、Terraform、リファレンス）、ポリシーテンプレート、AWS SAM CLI コマンドリファレンス、`serverlessapplicationrepository` の operation とデータ型、`serverlessrepo:` の IAM アクション**。

- 収録済み: 開発ガイドの概要（`references/overview/`、5 ページ）。AWS SAM とは、仕組み、サーバーレスの概念、IaC ツールの比較、使い方の流れ
- 収録済み: 開発ガイドの導入（`references/getting-started/`、5 ページ）。前提条件、SAM CLI のインストール、インストーラーの検証、Hello World チュートリアル、Lambda 関数からの移行
- 収録済み: 開発ガイドの AWS SAM CLI の章（`references/sam-cli-usage/`、4 ページ）。CLI の概要、設定ファイル、主要コマンド、ローカルテストの案内
- 収録済み: 開発ガイドのサンプルアプリケーション（`references/example-applications/`、2 ページ）。DynamoDB イベントと Amazon S3 イベントの処理
- 収録済み: テンプレート仕様（`references/template-specification/`、23 ページ）。テンプレートの構成、`Globals`、組み込み関数、`AWS::LanguageExtensions`、リソース属性、API Gateway 拡張、生成される CloudFormation リソース
- 収録済み: `AWS::Serverless::Function` のプロパティ型と `AWS::Serverless::Function` 本体（`references/resources-function/`、44 ページ = プロパティ型 43 + 本体 1）: `AcceleratorConfig`・`AlexaSkill`・`Api`・`ApiFunctionAuth`・`CapacityProviderConfig`・`CloudWatchEvent`・`CloudWatchLogs`・`Cognito`・`DeadLetterConfig`（`EventBridgeRule` 用）・`DeadLetterConfig`（`Schedule`・`ScheduleV2` 用）・`DeadLetterQueue`・`DeploymentPreference`・`DocumentDB`・`DurableConfig`・`DynamoDB`・`EventBridgeRule`・`EventInvokeConfiguration`・`EventInvokeDestinationConfiguration`・`EventSource`・`FunctionCode`・`FunctionScalingConfig`・`FunctionUrlConfig`・`Hooks`・`HttpApi`・`HttpApiFunctionAuth`・`IoTRule`・`Kinesis`・`MQ`・`MSK`・`OnFailure`・`OnSuccess`・`RequestModel`・`RequestParameter`・`ResourcePolicyStatement`・`RuntimeConfig`・`S3`・`Schedule`・`ScheduleV2`・`SelfManagedKafka`・`SNS`・`SQS`・`SqsSubscriptionObject`・`Target`
- 収録済み: `AWS::Serverless::Api` のプロパティ型と `AWS::Serverless::Api` 本体（`references/resources-api/`、16 ページ = プロパティ型 15 + 本体 1）: `ApiAuth`・`ApiDefinition`・`ApiUsagePlan`・`CognitoAuthorizationIdentity`・`CognitoAuthorizer`・`CorsConfiguration`・`DomainAccessAssociation`・`DomainConfiguration`・`EndpointConfiguration`・`LambdaRequestAuthorizationIdentity`・`LambdaRequestAuthorizer`・`LambdaTokenAuthorizationIdentity`・`LambdaTokenAuthorizer`・`ResourcePolicyStatement`・`Route53Configuration`
- 収録済み: `AWS::Serverless::HttpApi` 本体とプロパティ型（`references/resources-httpapi/`、9 ページ = プロパティ型 8 + 本体 1）: `HttpApiAuth`・`HttpApiCorsConfiguration`・`HttpApiDefinition`・`HttpApiDomainConfiguration`・`LambdaAuthorizationIdentity`・`LambdaAuthorizer`・`OAuth2Authorizer`・`Route53Configuration`
- 収録済み: `AWS::Serverless::WebSocketApi` 本体とプロパティ型（`references/resources-websocketapi/`、5 ページ = プロパティ型 4 + 本体 1）: `Route53Configuration`・`RouteConfiguration`・`WebSocketApiAuth`・`WebSocketApiDomainConfiguration`
- 収録済み: `AWS::Serverless::StateMachine` 本体とプロパティ型（`references/resources-statemachine/`、13 ページ = プロパティ型 12 + 本体 1）: `Api`・`ApiStateMachineAuth`・`CloudWatchEvent`・`DeadLetterConfig`（`EventBridgeRule` 用）・`DeadLetterConfig`（`Schedule`・`ScheduleV2` 用）・`EventBridgeRule`・`EventSource`・`ResourcePolicyStatement`・`Schedule`・`ScheduleV2`・`Target`（`EventBridgeRule` 用）・`Target`（`Schedule` 用）
- 収録済み: `AWS::Serverless::GraphQLApi` 本体とプロパティ型（`references/resources-graphqlapi/`、11 ページ = プロパティ型 10 + 本体 1）: `ApiKeys`・`Auth`・`AuthProvider`・`DataSource`・`DynamoDb`・`Lambda`・`Function`・`Runtime`（`Function` 用）・`Resolver`・`Runtime`（`Resolver` 用）
- 収録済み: その他のリソース（`references/resources-other/`、23 ページ = プロパティ型 15 + 本体 8）。本体とプロパティ型: `Application`（`ApplicationLocationObject`）・`CapacityProvider`（`InstanceRequirements`・`ManagedResourceTags`・`ScalingConfig`・`VpcConfig`）・`Connector`（`ResourceReference`・`SourceReference`）・`LayerVersion`（`LayerContent`）・`NetworkConnector`（`ElasticIpConfiguration`・`VpcConfig`）・`SimpleTable`（`PrimaryKeyObject`・`ProvisionedThroughputObject`）・`WebFunction`（`CodeUri`・`ReplicaRegions`・`RevisionWeights`）。本体のみ（プロパティ型ページは無い）: `MicrovmImage`
- 収録済み: 開発ガイドの作成・ビルド（`references/develop/`、37 ページ）。アプリの作成、ビルド（esbuild・.NET Native AOT・Rust・Python uv・カスタムランタイム・レイヤー）、リソース定義、権限とコネクター、API のアクセス制御、ネストアプリ、EventBridge Scheduler、Step Functions、コード署名、Lambda Managed Instances、テンプレートの検証
- 収録済み: 開発ガイドのテスト（`references/test-and-debug/`、14 ページ）とデバッグ（`references/debug/`、4 ページ）。`sam local`、`sam remote invoke`・`sam remote test-event`、結合テストの自動化、durable functions・customer-managed runtime のテスト、ローカルデバッグ、CloudFormation Linter
- 収録済み: 開発ガイドのデプロイ（`references/deploy/`、17 ページ）。`sam deploy`・`sam sync`、CI/CD パイプライン（CodePipeline・Bitbucket・Jenkins・GitLab・GitHub Actions・OIDC）
- 収録済み: 開発ガイドの監視（`references/monitoring/`、2 ページ: Application Insights・ログ）、公開（`references/publishing/`、2 ページ: `sam publish`・`Metadata` セクション）、Terraform サポート（`references/terraform/`、5 ページ）
- 収録済み: 開発ガイドのリファレンス（`references/reference/`、12 ページ）。CLI 設定ファイル、CLI のバージョン管理、認証情報、コネクターリファレンス、イメージリポジトリ、段階的デプロイ、テレメトリ、トラブルシューティング、Docker・Finch、重要な注記
- 収録済み: ポリシーテンプレート（`references/policy-templates/`、2 ページ）。`Policies` に書く構文・例・テンプレート一覧表・エラー対処と、78 テンプレートの定義
- 収録済み: AWS SAM CLI コマンドリファレンス（`references/sam-cli-command-reference/`、42 ページ）。コマンドの構文・引数・オプション・例: `sam build`・`sam delete`・`sam deploy`・`sam init`・`sam list`・`sam list endpoints`・`sam list resources`・`sam list stack-outputs`・`sam local callback`・`sam local callback fail`・`sam local callback heartbeat`・`sam local callback succeed`・`sam local execution`・`sam local execution get`・`sam local execution history`・`sam local execution stop`・`sam local generate-event`・`sam local invoke`・`sam local start-api`・`sam local start-lambda`・`sam logs`・`sam package`・`sam pipeline bootstrap`・`sam pipeline init`・`sam publish`・`sam remote callback`・`sam remote callback fail`・`sam remote callback heartbeat`・`sam remote callback succeed`・`sam remote execution`・`sam remote execution get`・`sam remote execution history`・`sam remote execution stop`・`sam remote invoke`・`sam remote test-event`・`sam remote test-event delete`・`sam remote test-event get`・`sam remote test-event list`・`sam remote test-event put`・`sam sync`・`sam traces`・`sam validate`
- 収録済み: `serverlessapplicationrepository` の全 operation（14 件、`operations-1.md`）とデータ型・エラー型（`shapes-1.md`）。各 operation に HTTP の要求行・CLI 名・boto3 メソッド名・IAM アクションの行がある
- 収録済み: IAM アクション（`references/iam-actions/serverlessrepo.md`）
- 未収録: 章の案内ページ（`chapter-create-application`・`reference-sam-cli`・`serverless-example-applications`・`serverless-getting-started`・`serverless-monitoring`・`serverless-sam-cli-command-reference`・`terraform-reference`。前置きとリンク一覧だけで、リンク先の開発ガイドのページは収録済み）と Document history

参照本文は英語。`overview/`・`getting-started/`・`sam-cli-usage/`・`example-applications/`・`template-specification/`・`resources-function/`・`resources-api/`・`resources-httpapi/`・`resources-websocketapi/`・`resources-statemachine/`・`resources-graphqlapi/`・`resources-other/`・`develop/`・`test-and-debug/`・`debug/`・`deploy/`・`monitoring/`・`publishing/`・`terraform/`・`reference/`・`policy-templates/`・`sam-cli-command-reference/` は AWS SAM Developer Guide の転記、`api/` と `iam-actions/` は Smithy モデル・Service Authorization Reference からの生成物。

## ディレクトリ構成

```text
skills/aws-sam/
  SKILL.md
  LICENSE.md                      # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0 / Apache-2.0）
  references/
    overview/                     # 手書き: README.md + 概要 5 ページ
    getting-started/              # 手書き: README.md + 導入 5 ページ
    sam-cli-usage/                # 手書き: README.md + SAM CLI の使い方 4 ページ
    example-applications/         # 手書き: README.md + サンプルアプリケーション 2 ページ
    template-specification/       # 手書き: README.md + テンプレート仕様 23 ページ
    resources-function/           # 手書き: README.md + Function 本体とプロパティ型 44 ページ
    resources-api/                # 手書き: README.md + Api 本体とプロパティ型 16 ページ
    resources-httpapi/            # 手書き: README.md + HttpApi 本体とプロパティ型 9 ページ
    resources-websocketapi/       # 手書き: README.md + WebSocketApi 本体とプロパティ型 5 ページ
    resources-statemachine/       # 手書き: README.md + StateMachine 本体とプロパティ型 13 ページ
    resources-graphqlapi/         # 手書き: README.md + GraphQLApi 本体とプロパティ型 11 ページ
    resources-other/              # 手書き: README.md + その他のリソース 23 ページ
    develop/                      # 手書き: README.md + 作成・ビルド 37 ページ
    test-and-debug/               # 手書き: README.md + テスト 14 ページ
    debug/                        # 手書き: README.md + デバッグ 4 ページ
    deploy/                       # 手書き: README.md + デプロイ 17 ページ
    monitoring/                   # 手書き: README.md + 監視 2 ページ
    publishing/                   # 手書き: README.md + 公開 2 ページ
    terraform/                    # 手書き: README.md + Terraform サポート 5 ページ
    reference/                    # 手書き: README.md + リファレンス 12 ページ
    policy-templates/             # 手書き: README.md + ポリシーテンプレート 2 ページ
    sam-cli-command-reference/    # 手書き: README.md + CLI コマンドリファレンス 42 ページ
    api/                          # 機械生成: api-models-aws の Smithy モデル
      README.md
      serverlessapplicationrepository/  # README.md + operations-1.md + shapes-1.md
    iam-actions/                  # 機械生成: Service Authorization Reference
      README.md                   # + serverlessrepo.md
```

`samples/` と `scripts/` は本スキルに無い。

## 探索手順

1. 下記マッピング表でタスクに対応する README を探す
2. AWS SAM の概要 → `references/overview/README.md`、インストールと最初のチュートリアル → `references/getting-started/README.md`、SAM CLI の使い方と設定 → `references/sam-cli-usage/README.md`、サンプルアプリ → `references/example-applications/README.md`、テンプレートの書き方・生成されるリソース → `references/template-specification/README.md`、`AWS::Serverless::Function` とそのプロパティ → `references/resources-function/README.md`、`AWS::Serverless::Api` とそのプロパティ → `references/resources-api/README.md`、`AWS::Serverless::HttpApi` → `references/resources-httpapi/README.md`、`AWS::Serverless::WebSocketApi` → `references/resources-websocketapi/README.md`、`AWS::Serverless::StateMachine` とそのプロパティ → `references/resources-statemachine/README.md`、`AWS::Serverless::GraphQLApi` → `references/resources-graphqlapi/README.md`、`Application`・`CapacityProvider`・`Connector`・`LayerVersion`・`MicrovmImage`・`NetworkConnector`・`SimpleTable`・`WebFunction` → `references/resources-other/README.md`、SAM ポリシーテンプレート → `references/policy-templates/README.md`（個別の定義は一覧ページが長いので `grep -n '^### '` で名前を探して該当節だけ読む）、開発ガイドの手順（作成・ビルド・テスト・デバッグ・デプロイ・監視・公開・Terraform・リファレンス） → 下記マッピング表の各 README、SAM CLI コマンドのオプション一覧と構文 → `references/sam-cli-command-reference/README.md`（使い方の手順は `develop` / `test-and-debug` / `deploy` などの README）
3. operation → `references/api/serverlessapplicationrepository/README.md` で名前を探し、リンク先の `operations-1.md` の見出しを開く
4. データ型・エラー型 → 同 README の Data types 行から `shapes-1.md` へ。型は `### <型名>` 見出しで引ける
5. IAM アクション・リソース型・condition key → `references/iam-actions/README.md` から `serverlessrepo.md` へ

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| AWS SAM とは何か、仕組みと変換後の CloudFormation テンプレート、サーバーレスの概念、他の IaC ツールとの使い分け | overview | [overview](references/overview/README.md) |
| 前提条件、SAM CLI のインストールとトラブル対処、インストーラーの署名・ハッシュ検証、Hello World チュートリアル、Lambda 関数からの移行 | getting-started | [getting-started](references/getting-started/README.md) |
| SAM CLI の概要とコマンドの表記、`samconfig` の作り方、主要コマンド一覧、ローカルテストの対応範囲 | sam-cli-usage | [sam-cli-usage](references/sam-cli-usage/README.md) |
| DynamoDB / Amazon S3 イベントを処理するサンプルアプリの作成手順（パッケージ・デプロイ手順は DynamoDB のみ） | example-applications | [example-applications](references/example-applications/README.md) |
| テンプレートの構成、`Globals`、組み込み関数、`Fn::ForEach` などの言語拡張、リソース属性、API Gateway 拡張、生成される CloudFormation リソースと LogicalId | template-specification | [template-specification](references/template-specification/README.md) |
| `AWS::Serverless::Function` 本体の全プロパティと戻り値、Function のイベントソース（`Api`・`HttpApi`・`Cognito`・`CloudWatchLogs`・`S3`・SQS / SNS / 自己管理 Kafka・DynamoDB / Kinesis / MSK / MQ / DocumentDB、EventBridge とスケジュール）、API の認可、関数 URL、非同期呼び出しの送信先、`DeploymentPreference`、デッドレター、durable 実行、customer-managed runtime、キャパシティープロバイダーの指定 | resources-function | [resources-function](references/resources-function/README.md) |
| `AWS::Serverless::Api` 本体の全プロパティと戻り値、認可（Cognito / Lambda オーソライザー・IAM）、CORS、カスタムドメインと Route 53、エンドポイント種別、OpenAPI 定義の指定、使用量プラン、リソースポリシー | resources-api | [resources-api](references/resources-api/README.md) |
| `AWS::Serverless::HttpApi` 本体の全プロパティと戻り値、HTTP API の認可（OAuth 2.0 / JWT・Lambda オーソライザー・IAM）、CORS、OpenAPI 定義の指定、カスタムドメインと Route 53 | resources-httpapi | [resources-httpapi](references/resources-httpapi/README.md) |
| `AWS::Serverless::WebSocketApi` 本体の全プロパティと戻り値、ルートの設定、認可、カスタムドメインと Route 53 | resources-websocketapi | [resources-websocketapi](references/resources-websocketapi/README.md) |
| `AWS::Serverless::StateMachine` 本体の全プロパティと戻り値、ステートマシンのイベントソース（API・EventBridge ルール・スケジュール）、API の認可とリソースポリシー、デッドレター、スケジュールのターゲット | resources-statemachine | [resources-statemachine](references/resources-statemachine/README.md) |
| `AWS::Serverless::GraphQLApi`（AWS AppSync）の全プロパティ、認可、API キー、データソース、関数、リゾルバー | resources-graphqlapi | [resources-graphqlapi](references/resources-graphqlapi/README.md) |
| ネストアプリ（`Application`）、キャパシティープロバイダー（`CapacityProvider`）、権限コネクター（`Connector`）、レイヤー（`LayerVersion`）、MicroVM イメージ（`MicrovmImage`）、ネットワークコネクター（`NetworkConnector`）、`SimpleTable`、Web Function（`WebFunction`）の本体とプロパティ型 | resources-other | [resources-other](references/resources-other/README.md) |
| `sam init`・`sam build`・`sam validate`、Lambda 関数とレイヤーのビルド、権限とコネクターの定義、API のアクセス制御、ネストアプリ、EventBridge Scheduler、Step Functions、コード署名、Lambda Managed Instances | develop | [develop](references/develop/README.md) |
| `sam local invoke` / `start-api` / `start-lambda` / `generate-event`、`sam remote invoke` / `test-event`、結合テストの自動化、durable functions・customer-managed runtime のテスト | test-and-debug | [test-and-debug](references/test-and-debug/README.md) |
| ローカルでのステップ実行デバッグ、デバッグ引数、CloudFormation Linter による検証 | debug | [debug](references/debug/README.md) |
| `sam deploy`・`sam sync`、CI/CD パイプラインの生成と各 CI/CD システムからのデプロイ、OIDC 認証 | deploy | [deploy](references/deploy/README.md) |
| CloudWatch Application Insights での監視、ログの取得 | monitoring | [monitoring](references/monitoring/README.md) |
| `sam publish` によるアプリの公開、`Metadata` セクションのプロパティ | publishing | [publishing](references/publishing/README.md) |
| Terraform プロジェクトのローカルテスト・デバッグ、Serverless.tf、`sam metadata` リソース | terraform | [terraform](references/terraform/README.md) |
| CLI 設定ファイル、CLI のバージョン管理、認証情報、コネクターの対応表と IAM ポリシー、イメージリポジトリ、段階的デプロイ、テレメトリ、トラブルシューティング、Docker・Finch | reference | [reference](references/reference/README.md) |
| `Policies` に書く SAM ポリシーテンプレート、`SQSPollerPolicy`・`DynamoDBCrudPolicy`・`S3ReadPolicy` などの権限とプレースホルダー、"Must specify valid parameter values" エラー | policy-templates | [policy-templates](references/policy-templates/README.md) |
| `sam` の各コマンドの構文・引数・オプション一覧・例（`build`・`delete`・`deploy`・`init`・`list`・`local`・`logs`・`package`・`pipeline`・`publish`・`remote invoke` / `test-event` / `callback` / `execution`・`sync`・`traces`・`validate`。手順は上記の各行） | sam-cli-command-reference | [sam-cli-command-reference](references/sam-cli-command-reference/README.md) |
| 収録モデルの索引 | api | [api](references/api/README.md) |
| CreateApplication / CreateApplicationVersion / CreateCloudFormationChangeSet / CreateCloudFormationTemplate / DeleteApplication / GetApplication / GetApplicationPolicy / GetCloudFormationTemplate / ListApplicationDependencies / ListApplicationVersions / ListApplications / PutApplicationPolicy / UnshareApplication / UpdateApplication の入出力・エラー、データ型 | api (serverlessapplicationrepository) | [serverlessapplicationrepository](references/api/serverlessapplicationrepository/README.md) |
| `serverlessrepo:` の IAM アクションのアクセスレベル・リソース型・ARN・condition key、operation との対応 | iam-actions | [iam-actions](references/iam-actions/README.md) |

## 他スキルとの使い分け

- Lambda 関数そのものは `aws-lambda`、CloudFormation の change set・テンプレート本体は `aws-cloudformation`
- AWS CLI 全般は `aws-cli`、IAM ポリシーの書き方は `aws-iam`
- サービスの索引は `aws-services-index`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- 手書きガイド: AWS SAM Developer Guide (`https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/`) の Markdown twin、取得 2026-12-24（本文 CC BY-SA 4.0、コードは MIT-0）
- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`models/serverlessapplicationrepository/service/2017-09-08/serverlessapplicationrepository-2017-09-08.json`
- IAM アクション・リソース型・condition key（`references/iam-actions/`）と operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、`list_serverlessrepo.html`）の Markdown twin `full.md`（CC BY-SA 4.0）。取得日は `references/iam-actions/` が 2026-12-23、`IAM actions` 行が 2026-12-01
- `references/iam-actions/serverlessrepo.md` のポリシー例: AWS Serverless Application Repository Developer Guide（`https://docs.aws.amazon.com/serverlessrepo/latest/devguide/security_iam_service-with-iam.html`）の Markdown twin、取得 2026-12-24（コードは MIT-0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の `botocore/data/serverlessrepo/2017-09-08/service-2.json` から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の `serverlessrepo` ページに載るコマンドのみ

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/overview/`、`references/getting-started/`、`references/sam-cli-usage/`、`references/example-applications/`、`references/template-specification/`、`references/resources-function/`、`references/resources-api/`、`references/resources-httpapi/`、`references/resources-websocketapi/`、`references/resources-statemachine/`、`references/resources-graphqlapi/`、`references/resources-other/`、`references/develop/`、`references/test-and-debug/`、`references/debug/`、`references/deploy/`、`references/monitoring/`、`references/publishing/`、`references/terraform/`、`references/reference/`、`references/policy-templates/`、`references/sam-cli-command-reference/`、`references/iam-actions/`、`references/api/` ページの「IAM actions」行）は `docs.aws.amazon.com` 由来で CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（手書きガイドのコード例と、`references/iam-actions/serverlessrepo.md` のポリシー例）は MIT-0
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、ページへの再構成、`Snippet taken from` による転記、callout の GitHub alert 化、Markdown twin がプレースホルダーに付けた二重波括弧の除去、Markdown twin がコードブロックに付けたリンク・表示用の行番号・余分な空白の除去、公式の誤りの訂正（`Corrected from the official docs`、根拠は各ページの `## Notes`）、動かないコード例や安全でないコード例の省略、リンク一覧の省略、Markdown 表への変換（Smithy モデルの変換を含む）、図（画像）の省略、タブの見出し・ラベル化、Markdown twin が callout 内で潰したリストの復元、置き換え可能な文字列の斜体化。安全性・正しさのために変えたコードは直前に `Adapted (not in the official docs): ...` の行を置く。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
