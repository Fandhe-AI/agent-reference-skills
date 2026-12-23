---
name: aws-lambda
description: >
  AWS (Amazon Web Services) の AWS Lambda。Lambda@Edge・Web Functions(webFunction・endpoint・revision)・MicroVMs・ライフサイクル・クォータ。lambda・lambda-web・lambda-core・lambda-microvms API operation表(Invoke・CreateFunction・AddPermission・CreateWebFunction・CreateWebFunctionEndpoint・UpdateWebFunctionEndpoint・PutResourcePolicy・CreateRuntime・RunMicrovm)、lambda: IAMアクション164件・リソース型・condition key・ARN形式、データ型、boto3・CLI名。
user-invocable: false
---

# aws-lambda

AWS (Amazon Web Services) の AWS Lambda スキル。**現時点で収録しているのは `lambda` / `lambda-web` / `lambda-core` / `lambda-microvms` の API モデル、`lambda` の IAM アクション、ガイド第 1〜22 部（第 10 部は API Gateway のチュートリアルを除く）（`overview` / `core-concepts` / `programming-languages` / `lambda-runtimes` / `customer-managed-runtimes` / `configuring-event-functions` / `invoking-event-functions` / `event-function-scaling` / `monitoring-and-debugging` / `integrating-other-services` / `durable-functions` / `snapstart` / `tenant-isolation` / `managed-instances` / `extensions` / `troubleshooting` / `development-tools` / `permissions` / `web-functions` / `microvms` / `security-governance-and-compliance` / `lambda-edge`）のみ**。

- 収録済み:
  - API operation 表とデータ型（Smithy モデル由来）: `lambda` 99 operation（sdkId `Lambda`、service version `2015-03-31`）、`lambda-web` 20（`Lambda Web`、`2025-03-07`）、`lambda-core` 22（`Lambda Core`、`2026-04-30`）、`lambda-microvms` 24（`Lambda Microvms`、`2025-09-09`）。protocol はいずれも `restJson1`
  - `lambda:` プレフィックスの IAM アクション 164 件（アクション・説明・アクセスレベル・リソース型・condition key）、リソース型 17 件、condition key 17 件、operation と IAM アクションの対応
  - ガイド第 1〜4 部（Lambda Developer Guide）: `overview`（概要・クォータ・セキュリティ）・`core-concepts`（仕組み・ライフサイクル・入門）・`programming-languages`（Node.js / TypeScript / Python / .NET / Rust）・`lambda-runtimes`（ランタイム一覧・更新モード・非推奨・wrapper script・OSS RIC）
  - ガイド第 5 部: `customer-managed-runtimes`（イメージ構築・Runtime API・runtime / version / alias の作成・利用・更新の展開・監視・共有と権限・マルチリージョン・ライフサイクル・削除と復元・チュートリアル）
  - ガイド第 6 部（レスポンスストリーミングのチュートリアルを除く）: `configuring-event-functions`（.zip・コンテナイメージ・暗号化・メモリ・ストレージ・タイムアウト・環境変数・VPC・ファイルシステム・alias / version・タグ・レスポンスストリーミング・metadata endpoint）
  - ガイド第 7〜8 部（途中まで）: `invoking-event-functions`（同期・非同期呼び出し・event source mapping・フィルタリング・関数の状態・再帰ループ検出・関数 URL）、`event-function-scaling`（同時実行・reserved / provisioned concurrency・スケーリング・監視）
  - ガイド第 9 部: `monitoring-and-debugging`（CloudWatch メトリクス・ログ・CloudTrail・X-Ray・関数の状態イベント・Lambda Insights・Application Signals・VS Code リモートデバッグ）
  - ガイド第 10 部（API Gateway のチュートリアルを除く）: `integrating-other-services`（Kafka / Amazon MSK の event source mapping・クラスター / ネットワーク設定・権限・認証・クロスアカウント・パラメータ・チュートリアル・poller のスケーリング・Queue mode・フィルタリング・スキーマレジストリ・低レイテンシ・リトライ設定・on-failure destination・ESM logging・トラブルシューティング、API Gateway（function URL との比較を含む）・Infrastructure Composer・CloudFormation、Amazon DocumentDB（チュートリアルを含む）、DynamoDB Streams（ESM 作成・partial batch response・on-failure・tumbling window・パラメータ・フィルタリング・チュートリアル）、Kinesis Data Streams（ESM・partial batch response・on-failure・stateful 処理・パラメータ・フィルタリング・チュートリアル）、Amazon MQ、RDS（DynamoDB との選択を含む）、S3（トリガーのチュートリアル・サムネイル作成のチュートリアル・S3 Batch Operations を含む）、SQS（ESM 作成・パラメータ・スケーリング・エラー処理 / partial batch response・フィルタリング・チュートリアル・クロスアカウント、Step Functions を `with-sqs.md` に統合）、SNS（チュートリアルを含む）、Secrets Manager、EC2・ALB・EventBridge Scheduler・IoT・Kubernetes）
  - ガイド第 11 部: `durable-functions`（概要・基本概念・コンソール / CLI / IaC での作成・設定・Step Functions との比較・例・権限・暗号化・SDK・対応ランタイム・呼び出し / ESM・リトライ・冪等性・実行の停止・一時停止 / 再開・削除・テスト・監視（メトリクス / EventBridge / X-Ray）・ベストプラクティス）
  - ガイド第 12 部: `snapstart`（概要・有効化と管理・一意性 / CSPRNG・runtime hooks（Python・コンテナイメージ）・監視・セキュリティ（KMS）・ベストプラクティス・トラブルシューティング）
  - ガイド第 13 部: `tenant-isolation`（概要・有効化・tenant ID 付き呼び出し（CLI・API・API Gateway・SDK）・コード内での tenant ID・監視・トラブルシューティング）
  - ガイド第 14 部: `managed-instances`（概要・capacity provider・タグ伝播・スケーリング・セキュリティ・operator role・実行環境・SOCI・`$LATEST.PUBLISHED`・Trusted Advisor・デプロイ・ランタイム（Node.js / Python / Rust）・ネットワーク・メトリクス・システムログ（ログレベル・イベント・使い方）・CloudWatch Logs / Firehose / S3 へのログ配信・クォータ・ベストプラクティス・トラブルシューティング・GPU（入門・スケーリング・メトリクス・ベースイメージ・起動時間・推論・メディア・ベストプラクティス・トラブルシューティング））
  - ガイド第 15 部: `extensions`（Layers（layer の管理・パッケージング・version の発行と削除・追加・権限・CloudFormation / SAM）・Lambda Extensions（設定・パートナー・Extensions API）・Telemetry API（Subscribe API・スキーマ・OTel span への変換）・Logs API）
  - ガイド第 16 部: `troubleshooting`（設定・デプロイ・呼び出し・実行・event source mapping・ネットワークのトラブルシューティング・ベストプラクティス・サンプルアプリケーション）
  - ガイド第 17 部: `development-tools`（開発ツールの概要・VS Code でのローカル開発・IaC（SAM / Infrastructure Composer）・CDK のチュートリアル・GitHub Actions・Powertools・ワークフローとイベント・テスト）
  - ガイド第 18 部: `permissions`（実行ロール・マネージドポリシー・source function ARN・identity-based / resource-based ポリシー・サービス / Organizations / クロスアカウントへのアクセス許可・ABAC・リソースと条件キー）
  - ガイド第 19 部: `web-functions`（仕組み・revision・endpoint・作成・S3 のコード・デプロイ・マルチリージョン・HTTP・ネットワーク・スケーリング・実行環境・ランタイム（Node.js / Python）・設定・権限・アクセス制御・暗号化・監視（メトリクス・ログ・システムログスキーマ・EMF）・CloudTrail・サンプル・ベストプラクティス・テスト・トラブルシューティング）
  - ガイド第 20〜22 部: `microvms`（仕組み・状態遷移・image・snapshot・base image・起動・接続・lifecycle hooks・ネットワーク（connector）・セキュリティ・KMS 暗号化・監視・トラブルシューティング・ベストプラクティス・連携（Claude Managed Agents / Cursor / OpenAI Agents API / GitHub））、`security-governance-and-compliance`（データ保護・保存時の暗号化（KMS の CloudTrail 監視）・service-linked role・IAM（identity-based ポリシー例・マネージドポリシー・トラブルシューティング）・ガバナンス（CloudFormation Guard・AWS Config の proactive / detective control・Amazon Inspector・可観測性）・コード署名（AWS Signer・code signing configuration・IAM・タグ）・公開エンドポイント・コンプライアンス・レジリエンス・インフラセキュリティ）、`lambda-edge`（Amazon CloudFront Developer Guide の Lambda@Edge 章: CloudFront Functions との違い・trigger イベント・IAM 権限と service-linked role・関数の作成 / 編集 / 削除・テストとデバッグ・event structure・HTTP 応答の生成・例・制限）
- 未収録（今後追加）: 第 6 部のレスポンスストリーミングのチュートリアル、第 10 部の残り（API Gateway のチュートリアル）
- `aws-services-index`（AWS サービス名 → 担当スキルの逆引き）は別スキル

参照本文は英語（Smithy モデルおよび Service Authorization Reference からの生成物と、Developer Guide の Markdown twin の転記）。

## ディレクトリ構成

```text
skills/aws-lambda/
  SKILL.md
  LICENSE.md                      # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0 / Apache-2.0）
  references/
    api/                          # 機械生成: api-models-aws の Smithy モデル
      README.md
      <model>/                    # lambda（99）/ lambda-core（22）/ lambda-microvms（24）/ lambda-web（20）
        README.md                 # operation 一覧
        operations-N.md           # operation の入力・出力・エラー・IAM アクション・boto3 / CLI 名
        shapes-N.md               # データ型・エラー型
    iam-actions/                  # 機械生成: Service Authorization Reference
      README.md
      lambda.md                   # lambda: プレフィックスのアクション・リソース型・condition key
    overview/                     # 手書きガイド: 概要・クォータ・セキュリティ（README + 8）
    core-concepts/                # 手書きガイド: 仕組み・ライフサイクル・入門・サンプル（README + 10）
    programming-languages/        # 手書きガイド: Node.js / TypeScript / Python / .NET / Rust（README + 39）
    lambda-runtimes/              # 手書きガイド: ランタイム一覧・更新・非推奨（README + 6）
    customer-managed-runtimes/    # 手書きガイド: ランタイムイメージ・Runtime API・runtime / version / alias（README + 18）
    configuring-event-functions/  # 手書きガイド: 関数の設定（README + 26）
    invoking-event-functions/     # 手書きガイド: 同期・非同期呼び出し・ESM・関数 URL（README + 16）
    event-function-scaling/       # 手書きガイド: 同時実行・スケーリング（README + 4）
    monitoring-and-debugging/     # 手書きガイド: メトリクス・ログ・CloudTrail・X-Ray・Insights・デバッグ（README + 18）
    integrating-other-services/   # 手書きガイド: Kafka / MSK・API Gateway・DocumentDB・DynamoDB / Kinesis Streams・MQ・RDS・S3・SQS・SNS・Secrets Manager 等（README + 72）
    durable-functions/            # 手書きガイド: durable functions の概要・作成・設定・権限・暗号化・SDK・呼び出し・リトライ・一時停止・監視（README + 22）
    snapstart/                    # 手書きガイド: SnapStart の有効化・一意性・runtime hooks・監視・ベストプラクティス（README + 8）
    tenant-isolation/             # 手書きガイド: tenant isolation の有効化・呼び出し・コード内の tenant ID・監視（README + 6）
    managed-instances/            # 手書きガイド: Lambda Managed Instances（capacity provider・スケーリング・ログ・クォータ・トラブルシューティング・GPU 等）（README + 36）
    extensions/                   # 手書きガイド: Layers・Lambda Extensions・Extensions API・Telemetry API・Logs API（README + 17）
    troubleshooting/              # 手書きガイド: 設定・デプロイ・呼び出し・実行・ESM・ネットワークのトラブルシューティング・ベストプラクティス・サンプル（README + 8）
    development-tools/            # 手書きガイド: ローカル開発・IaC・CDK・GitHub Actions・Powertools・ワークフロー・テスト（README + 8）
    permissions/                  # 手書きガイド: 実行ロール・identity-based / resource-based ポリシー・クロスアカウント・ABAC・リソースと条件キー（README + 14）
    web-functions/                # 手書きガイド: Web Functions の仕組み・revision・endpoint・作成・デプロイ・ネットワーク・スケーリング・権限・暗号化・監視・CloudTrail・サンプル・テスト・トラブルシューティング（README + 28）
    microvms/                     # 手書きガイド: MicroVMs の仕組み・image・起動・ネットワーク・セキュリティ・暗号化・監視・連携（README + 16）
    security-governance-and-compliance/  # 手書きガイド: データ保護・暗号化・IAM・ガバナンス・コード署名・公開エンドポイント（README + 20）
    lambda-edge/                  # 手書きガイド: Lambda@Edge（CloudFront Developer Guide）の trigger・権限・関数の作成 / 削除・event structure・例・制限（README + 18）
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- operation の入力・出力・エラー → 各モデルの `README.md` から `operations-N.md` のアンカーへ。型は同じモデルの `shapes-N.md`
- `DeleteResourcePolicy` / `GetResourcePolicy` / `PutResourcePolicy` は `lambda` と `lambda-web`、`ListTags` / `TagResource` / `UntagResource` は `lambda`・`lambda-web`・`lambda-microvms` にあるため、必ずモデルを指定して引く
- IAM ポリシーに書くアクション名・リソース ARN・condition key → `references/iam-actions/lambda.md`（`lambda:InvokeFunctionUrl` 等 operation に現れないアクションも含む）
- `lambda-web` / `lambda-microvms` の要求行は `Generated example (not in the official docs)`（値を含まない）。`lambda` / `lambda-core` は `Example from the model`。`lambda` の 1 件だけは `Generated example` の要求行（`operations-4.md`）
- `InvokeAsync`（Deprecated）と `InvokeWithResponseStream` は AWS CLI v2 command reference に載らない（`CLI: not listed`）。`IAM actions` 行には `iam:PassRole` 等 `lambda:` 以外のプレフィックスが並ぶ operation がある。`not listed` は Service Authorization Reference が対応アクションを確かめられる形で記載していないことを示す（理由は各ページの Notes）
- ガイドのコードの無いページは同じスキルの関連ページから `Snippet taken from <URL>` で fence を借用している。クォータ値（`overview/gettingstarted-limits.md`）は取得日時点の原文

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| Lambda の概要・Event Functions / Web Functions / MicroVMs の違い・クォータ・セキュリティ・エージェント設定 | overview | [references/overview/README.md](references/overview/README.md) |
| Lambda の仕組み・実行環境ライフサイクル・イベント駆動設計・最初の関数・サンプルアプリ | core-concepts | [references/core-concepts/README.md](references/core-concepts/README.md) |
| Node.js / TypeScript / Python の Lambda 関数（handler・.zip / コンテナイメージのデプロイ・layer・context・ログ・テスト・X-Ray トレース）、.NET の Lambda 関数（Global CLI・SAM・CDK・Native AOT・ログ・トレース・テスト）、Rust の Lambda 関数（handler・context・HTTP イベント・.zip・ログ） | programming-languages | [references/programming-languages/README.md](references/programming-languages/README.md) |
| ランタイム識別子・サポート期限・ランタイム更新モード / ロールバック・非推奨ポリシー・wrapper script・OSS RIC | lambda-runtimes | [references/lambda-runtimes/README.md](references/lambda-runtimes/README.md) |
| customer-managed runtime のイメージ構築・Runtime API・runtime / version / alias の作成と利用・更新の展開・監視・共有と権限・ライフサイクル・削除と復元 | customer-managed-runtimes | [references/customer-managed-runtimes/README.md](references/customer-managed-runtimes/README.md) |
| 関数の設定: .zip / コンテナイメージ・暗号化・メモリ・エフェメラルストレージ・タイムアウト・環境変数・VPC・EFS / S3 Files・alias / version・タグ・レスポンスストリーミング・metadata endpoint | configuring-event-functions | [references/configuring-event-functions/README.md](references/configuring-event-functions/README.md) |
| 関数の呼び出し: 同期 / 非同期呼び出し・リトライ・destination・DLQ・event source mapping・イベントフィルタリング・コンソールテスト・関数の状態・再帰ループ検出・関数 URL（認証・CORS・呼び出し・監視） | invoking-event-functions | [references/invoking-event-functions/README.md](references/invoking-event-functions/README.md) |
| 同時実行・reserved / provisioned concurrency・スケーリング動作・同時実行のモニタリング | event-function-scaling | [references/event-function-scaling/README.md](references/event-function-scaling/README.md) |
| CloudWatch メトリクス・ログ（形式・ログレベル・ロググループ・Logs Insights）・Firehose / S3 へのログ配信・CloudTrail・X-Ray・関数の状態イベント・Lambda Insights・Application Signals・VS Code リモートデバッグ | monitoring-and-debugging | [references/monitoring-and-debugging/README.md](references/monitoring-and-debugging/README.md) |
| 他サービスからの呼び出し・トリガー、API Gateway・DocumentDB・DynamoDB Streams・Kinesis・Amazon MQ・RDS・S3（Batch Operations・サムネイルのチュートリアル）・SQS・SNS・Step Functions（`with-sqs.md` に統合）・Secrets Manager・EventBridge Scheduler・ALB、MSK / self-managed Kafka の event source mapping（クラスター / ネットワーク・権限・認証・provisioned mode・Queue mode・フィルタリング・スキーマレジストリ・リトライ・on-failure・ログ） | integrating-other-services | [references/integrating-other-services/README.md](references/integrating-other-services/README.md) |
| durable functions: 概要・基本概念・作成（コンソール / CLI / IaC）・設定（実行タイムアウト・保持期間）・Step Functions との比較・例・権限（IAM）・暗号化（KMS）・Durable execution SDK・対応ランタイム・呼び出し / ESM・リトライ・冪等性・実行の停止・一時停止 / 再開・削除・テスト・監視（メトリクス / EventBridge / X-Ray）・ベストプラクティス | durable-functions | [references/durable-functions/README.md](references/durable-functions/README.md) |
| SnapStart: 有効化（コンソール / CLI / API）・関数の状態・snapshot の削除・一意性と CSPRNG・runtime hooks（Python・コンテナイメージ）・監視（Restore Duration・X-Ray・Telemetry API）・KMS 暗号化・ベストプラクティス・トラブルシューティング | snapstart | [references/snapstart/README.md](references/snapstart/README.md) |
| tenant isolation: 有効化（作成時のみ）・`--tenant-id` 付き呼び出し（CLI・API・API Gateway・SDK）・コード内の tenant ID（context）・ログ / 監視・トラブルシューティング | tenant-isolation | [references/tenant-isolation/README.md](references/tenant-isolation/README.md) |
| Lambda Managed Instances: capacity provider・タグ伝播・スケーリング・operator role・実行環境・SOCI・`$LATEST.PUBLISHED`・デプロイ・ランタイム（Node.js / Python / Rust）・ネットワーク・メトリクス・システムログ・ログ配信（CloudWatch Logs / Firehose / S3）・クォータ・ベストプラクティス・トラブルシューティング・GPU 関数 | managed-instances | [references/managed-instances/README.md](references/managed-instances/README.md) |
| Layers: layer の作成・タグ・削除・パッケージング（/opt のパス）・version の発行と削除・Event Function への追加・権限と共有・CloudFormation / SAM・Lambda Extensions: 設定・パートナー・Extensions API・Telemetry API（Subscribe・イベントスキーマ・OTel span）・Logs API | extensions | [references/extensions/README.md](references/extensions/README.md) |
| トラブルシューティング: 設定・デプロイ・呼び出し・実行・event source mapping・ネットワークの問題と対処、ベストプラクティス、サンプルアプリケーション | troubleshooting | [references/troubleshooting/README.md](references/troubleshooting/README.md) |
| 開発ツール: VS Code でのローカル開発・IaC（SAM / Infrastructure Composer）・CDK のチュートリアル・GitHub Actions によるデプロイ・Powertools・ワークフローとイベント（durable functions / Step Functions / EventBridge）・サーバーレスのテスト | development-tools | [references/development-tools/README.md](references/development-tools/README.md) |
| 権限: 実行ロール（作成・更新・マネージドポリシー）・source function ARN・identity-based ポリシー（関数・layer）・resource-based ポリシー・サービス / Organizations / 他アカウントへのアクセス許可・ABAC（タグ）・API 権限のリソースと条件 | permissions | [references/permissions/README.md](references/permissions/README.md) |
| Web Functions: 仕組み（resource model・状態）・revision・endpoint（認証タイプ・ドメイン）・作成（console / CLI）・S3 のコード・デプロイパターン・マルチリージョン・HTTP の動作・ネットワーク（VPC・egress connector）・スケーリング・実行環境ライフサイクル・ランタイム（Node.js / Python）・設定・権限・アクセス制御・暗号化（KMS）・監視（メトリクス・ログ・システムログスキーマ・EMF）・CloudTrail・サンプル・ベストプラクティス・テスト・トラブルシューティング | web-functions | [references/web-functions/README.md](references/web-functions/README.md) |
| MicroVMs: 仕組み（resource・snapshot・状態遷移）・image（build・version・base image・snapshot）・起動（run-microvm・接続・認証トークン・lifecycle hooks・suspend / resume）・ネットワーク（connector・endpoint policy）・セキュリティ（IAM・トークン）・KMS 暗号化・監視（CloudWatch・CloudTrail）・トラブルシューティング・ベストプラクティス・連携（Claude Managed Agents・Cursor・OpenAI Agents API・GitHub） | microvms | [references/microvms/README.md](references/microvms/README.md) |
| セキュリティ・ガバナンス: データ保護・保存時の暗号化・service-linked role・IAM ポリシー例・マネージドポリシー・ガバナンス（Guard / AWS Config / Inspector / 可観測性）・コード署名（Signer・設定・IAM・タグ）・公開エンドポイント・コンプライアンス / レジリエンス / インフラ | security-governance-and-compliance | [references/security-governance-and-compliance/README.md](references/security-governance-and-compliance/README.md) |
| Lambda@Edge（Amazon CloudFront Developer Guide）: CloudFront Functions との違い・trigger イベント（viewer / origin request・response）の選び方と追加・IAM 権限と service-linked role・関数の作成 / 編集 / 削除（replica）・テストとデバッグ・event structure（request / response オブジェクト）・HTTP 応答の生成・例関数・制限 | lambda-edge | [references/lambda-edge/README.md](references/lambda-edge/README.md) |
| operation（Invoke・CreateFunction 等）・入力・出力・エラー・データ型・boto3 / CLI 名を知りたい | api | [references/api/README.md](references/api/README.md)（モデル別: `lambda`・`lambda-web`・`lambda-core`・`lambda-microvms` の各 README） |
| ポリシーに書く `lambda:*` アクションのアクセスレベル・リソース型・ARN・condition key・operation と IAM アクションの対応 | iam-actions | [references/iam-actions/README.md](references/iam-actions/README.md) |

`samples/` と `scripts/` は本スキルに無い。

## 他スキルとの使い分け

- 他社の FaaS は `cloudflare-workers`・`vercel`、Google Cloud Run は `gcp-run`、他社のサンドボックスは `cloudflare-sandbox-containers`、MicroVMs の連携先は `anthropic-managed-agents`・`openai-agents`
- SAM / CloudFormation テンプレートは `aws-cloudformation`、Google Cloud の IaC は `gcp-iac`
- AWS SDK for JavaScript は `aws-sdk-js`、AWS SDK for Python (Boto3) は `aws-sdk-python`、AWS CDK は `aws-cdk`、Dockerfile・Buildx は `docker`、TypeScript の言語・tsc は `typescript`
- GitHub Actions・OIDC は `github-docs`、S3 は `aws-s3`、DynamoDB は `aws-dynamodb`、IAM は `aws-iam`、AWS CLI 全般は `aws-cli`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型・`lambda` の API: `aws/api-models-aws` の Smithy モデル、commit `b62fee37db08daa9e8155b8217b59c755bf40ea0` または `5f67801665323ce243c208079783ed895324e99a`（ページごと）（Apache-2.0）。`lambda-web` は `models/lambda-web/service/2025-03-07/lambda-web-2025-03-07.json`、`lambda-core` は `models/lambda-core/service/2026-04-30/lambda-core-2026-04-30.json`、`lambda-microvms` は `models/lambda-microvms/service/2025-09-09/lambda-microvms-2025-09-09.json`、`lambda` は `models/lambda/service/2015-03-31/lambda-2015-03-31.json`（Apache-2.0）
- IAM アクション・リソース型・condition key・operation と IAM アクションの対応: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`）の Markdown twin `full.md`、取得 2026-12-01 または 2026-12-23（ページごと）（CC BY-SA 4.0）
- 手書きガイド: AWS Lambda Developer Guide (`https://docs.aws.amazon.com/lambda/latest/dg/`) の Markdown twin、取得 2026-12-02（一部のページは 2026-12-23、各ページの Source 行を参照。CC BY-SA 4.0、コードは MIT-0）
- 手書きガイド（`lambda-edge`）: Amazon CloudFront Developer Guide (`https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/`) の Lambda@Edge 章の Markdown twin、取得 2026-12-02（CC BY-SA 4.0、コードは MIT-0）
- boto3 メソッド名: `boto/botocore` 1.44.15 または 1.45.7（版はページごと。Apache-2.0）の `service-2.json` から、botocore の `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）または 2.44.7（取得 2026-12-23。ページごと）の `lambda` / `lambda-web` / `lambda-core` / `lambda-microvms` ページに載るコマンドのみ

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/iam-actions/`、`references/api/` ページの「IAM actions」行、手書きガイドのカテゴリ）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（ポリシー例、ガイドのコード例）は MIT-0（手書きガイドのカテゴリに収録）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、トピック単位のページへの再構成、`Snippet taken from` による転記、callout の GitHub alert 化、画像・リンク一覧・言語タブの省略、短縮、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。安全性・正しさのために変えたコードは直前に `Adapted (not in the official docs): ...` の行を置く。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
