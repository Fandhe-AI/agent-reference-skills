---
name: aws-app-integration
description: >
  AWS (Amazon Web Services) の AppFlow (appflow)・AppIntegrations (appintegrations)・B2B Data Interchange (b2bi)・CloudWatch Events (cloudwatch-events)・EventBridge (eventbridge)・eventbridgev2・MailManager の operation・データ型・エラー型。CreateFlow・StartFlow・CreateConnectorProfile・RegisterConnector・CreateDataIntegration・CreateEventIntegration・CreatePartnership・StartTransformerJob・PutEvents・PutRule・CreateSubscriber。
user-invocable: false
---

# aws-app-integration

AWS (Amazon Web Services) のアプリケーション統合系スキル。**現時点で収録しているのは `appflow`（Amazon AppFlow）・`appintegrations`（Amazon AppIntegrations Service）・`b2bi`（AWS B2B Data Interchange）・`cloudwatch-events`（Amazon CloudWatch Events）・`eventbridge`（Amazon EventBridge）・`eventbridgev2`（Amazon EventBridgeV2）・`mailmanager`（Amazon SES Mail Manager）の API リファレンスのみ**。

- 収録済み:
  - `appflow`: 全 operation（`operations-1.md`）とデータ型・エラー型（`shapes-1.md`・`shapes-2.md`）。各 operation に HTTP 要求行・CLI・boto3・IAM actions の行を載せる
  - `appintegrations`: 全 operation（`operations-1.md`）とデータ型・エラー型（`shapes-1.md`）
  - `b2bi`: 全 operation（`operations-1.md`・`operations-2.md`）とデータ型・エラー型（`shapes-1.md`）
  - `cloudwatch-events`: 全 operation（`operations-1.md`）とデータ型・エラー型（`shapes-1.md`）。このモデル自身の CLI 名前空間・boto3 client・SAR の SDK client は無く、各 operation の CLI・boto3・IAM actions の行は "not listed for this model" に続けて、同じ API を提供する `eventbridge` モデル名での `aws events` コマンド・boto3 client `events` のメソッド・`events:` の IAM action を示す
  - `eventbridge`: 全 operation（`operations-1.md`・`operations-2.md`）とデータ型・エラー型（`shapes-1.md`）
  - `eventbridgev2`: 全 operation（`operations-1.md`）とデータ型・エラー型（`shapes-1.md`）。CLI 名前空間は `aws eventsv2`、boto3 client は `eventbridgev2`、IAM は `events:`
  - `mailmanager`: 全 operation（`operations-1.md`・`operations-2.md`）とデータ型・エラー型（`shapes-1.md`・`shapes-2.md`）。CLI は `aws mailmanager`、boto3 client は `mailmanager`、IAM は主に `ses:`
- 未収録（今後追加）: このスキルの残りのモデル（`sqs`・`sns`・`sfn`・`ses` 等）、IAM アクション（`references/iam-actions/`）、手書きガイド（範囲は未定）

参照本文は英語（Smithy モデルからの生成物）。

## ディレクトリ構成

```text
skills/aws-app-integration/
  SKILL.md
  LICENSE.md                      # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0 / Apache-2.0）
  references/
    api/                          # 機械生成: api-models-aws の Smithy モデル
      README.md
      appflow/
        README.md                 # operation 一覧とデータ型
        operations-1.md           # 全 operation
        shapes-1.md               # データ型・エラー型（part 1/2）
        shapes-2.md               # データ型・エラー型（part 2/2）
      appintegrations/
        README.md                 # operation 一覧とデータ型
        operations-1.md           # 全 operation
        shapes-1.md               # データ型・エラー型
      b2bi/
        README.md                 # operation 一覧とデータ型
        operations-1.md           # operation（part 1/2）
        operations-2.md           # operation（part 2/2）
        shapes-1.md               # データ型・エラー型
      cloudwatch-events/
        README.md                 # operation 一覧とデータ型
        operations-1.md           # 全 operation
        shapes-1.md               # データ型・エラー型
      eventbridge/
        README.md                 # operation 一覧とデータ型
        operations-1.md           # operation（part 1/2）
        operations-2.md           # operation（part 2/2）
        shapes-1.md               # データ型・エラー型
      eventbridgev2/
        README.md                 # operation 一覧とデータ型
        operations-1.md           # 全 operation
        shapes-1.md               # データ型・エラー型
      mailmanager/
        README.md                 # operation 一覧とデータ型
        operations-1.md           # operation（part 1/2）
        operations-2.md           # operation（part 2/2）
        shapes-1.md               # データ型・エラー型（part 1/2）
        shapes-2.md               # データ型・エラー型（part 2/2）
```

`samples/` と `scripts/` は本スキルに無い。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- operation（`CreateFlow`・`StartFlow`・`DescribeFlow`・`CreateConnectorProfile`・`RegisterConnector` 等）は `references/api/appflow/operations-1.md` の `### \`Name\`` 見出しで引ける
- データ型・エラー型は `shapes-N.md` の `### <型名>` 見出しで引ける
- `appintegrations` の operation（`CreateDataIntegration`・`CreateEventIntegration` 等）は `references/api/appintegrations/operations-1.md`、`b2bi` の operation（`CreatePartnership`・`StartTransformerJob` 等）は `references/api/b2bi/operations-1.md`・`operations-2.md` の同じ見出し形式で引ける
- `cloudwatch-events` の operation（`PutEvents`・`PutRule` 等）は `references/api/cloudwatch-events/operations-1.md` の同じ見出し形式で引ける。`eventbridge` の operation（`PutTargets`・`StartReplay` 等）は `references/api/eventbridge/operations-1.md`・`operations-2.md`。`eventbridgev2` の operation（`CreateSubscriber`・`PutRawEvents` 等）は `references/api/eventbridgev2/operations-1.md`
- `mailmanager` の operation（`CreateIngressPoint`・`CreateRuleSet` 等）は `references/api/mailmanager/operations-1.md`・`operations-2.md` の同じ見出し形式で引ける

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| 収録済みのモデルから目的のものを探したい | api | [references/api/README.md](references/api/README.md) |
| AppFlow の flow・connector profile・connector の operation、要求・応答、エラー、CLI / boto3 名、IAM アクション名を知りたい | api (appflow) | [references/api/appflow/README.md](references/api/appflow/README.md) |
| AppIntegrations の operation（データ統合・イベント統合・アプリケーション）、要求・応答、エラー、CLI / boto3 名、データ型を知りたい | api (appintegrations) | [references/api/appintegrations/README.md](references/api/appintegrations/README.md) |
| B2B Data Interchange の operation（capability・partnership・profile・transformer、`StartTransformerJob`）、要求・応答、エラー、CLI / boto3 名、データ型を知りたい | api (b2bi) | [references/api/b2bi/README.md](references/api/b2bi/README.md) |
| CloudWatch Events の event bus・rule・target・archive・replay・connection・API destination 等の operation、要求・応答、エラー、HTTP 要求行、データ型、`eventbridge` モデル名での `aws events` コマンド・boto3 client `events`・`events:` IAM action を知りたい | api (cloudwatch-events) | [references/api/cloudwatch-events/README.md](references/api/cloudwatch-events/README.md) |
| EventBridge の event bus・rule・target・archive・replay・connection・API destination・global endpoint・partner event source 等の operation、要求・応答、エラー、CLI / boto3 名、IAM アクション名、データ型を知りたい | api (eventbridge) | [references/api/eventbridge/README.md](references/api/eventbridge/README.md) |
| EventBridgeV2 の event bus・event source・subscriber・resource policy の operation（`PutEvents`・`PutRawEvents`）、要求・応答、エラー、CLI（`aws eventsv2`）/ boto3 名、IAM アクション名、データ型を知りたい | api (eventbridgev2) | [references/api/eventbridgev2/README.md](references/api/eventbridgev2/README.md) |
| Mail Manager の ingress point・rule set・traffic policy・relay・archive・address list・Add On の operation、要求・応答、エラー、CLI / boto3 名、`ses:` IAM アクション名、データ型を知りたい | api (mailmanager) | [references/api/mailmanager/README.md](references/api/mailmanager/README.md) |

## 他スキルとの使い分け

- IAM / IAM Identity Center / STS は `aws-iam`
- AWS サービス名から担当スキルの逆引きは `aws-services-index`
- Lambda のイベントソース連携は `aws-lambda`
- Google Cloud の Pub/Sub / Eventarc / Workflows は `gcp-messaging-workflows`、Application Integration は `gcp-integration`
- Cloudflare の Queues / Workflows は `cloudflare-stateful`、Upstash の QStash は `upstash`、Inngest のイベント駆動ワークフローは `inngest`

## 出典・ライセンス・改変

出典（各ページの `source:` に pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`models/appflow/service/2020-08-23/appflow-2020-08-23.json`・`models/appintegrations/service/2020-07-29/appintegrations-2020-07-29.json`・`models/b2bi/service/2022-06-23/b2bi-2022-06-23.json`・`models/cloudwatch-events/service/2015-10-07/cloudwatch-events-2015-10-07.json`・`models/eventbridge/service/2015-10-07/eventbridge-2015-10-07.json`・`models/eventbridgev2/service/2025-05-15/eventbridgev2-2025-05-15.json`・`models/mailmanager/service/2023-10-17/mailmanager-2023-10-17.json`
- operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の `service-2.json` から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）に載るコマンドのみ

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/api/` ページの「IAM actions」行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコードは MIT-0（現在の収録ページに docs.aws.amazon.com 由来のポリシー例・コード例は無い。operations ページの要求行（`Generated example`、公式外の生成例）と shapes ページのモデル抜粋（`Snippet taken from`）は Smithy モデル由来で Apache-2.0）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、トピック単位のページへの再構成、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
