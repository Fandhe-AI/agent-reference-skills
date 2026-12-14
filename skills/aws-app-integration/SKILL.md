---
name: aws-app-integration
description: >
  AWS (Amazon Web Services) の AppFlow・AppIntegrations・B2B Data Interchange (b2bi)・CloudWatch Events・EventBridge・eventbridgev2・pipes・scheduler・schemas・MailManager・MQ・pinpoint-email・ses・sesv2・Step Functions (sfn)・SNS・SQS・SWF の operation・型。StartExecution・Publish・Subscribe・CreateFlow・CreatePartnership・PutEvents・PutRule・CreatePipe・CreateSchedule・CreateSchema・CreateBroker・SendEmail・SendRawEmail・SendBounce
user-invocable: false
---

# aws-app-integration

AWS (Amazon Web Services) のアプリケーション統合系スキル。**収録しているのは下記モデルの API リファレンスと、IAM アクションの一部のみ**。

- 収録済み（全 operation を `operations-N.md`、型を `shapes-N.md` に収録。各 operation に要求行・CLI・boto3・IAM actions の行）:
  - 名前が一致するモデル: `appflow`・`b2bi`・`pipes`・`scheduler`・`schemas`・`ses`・`sns`・`sqs`・`swf`（CLI・boto3 client・IAM はモデル名と同じ）
  - `appintegrations`: CLI は `aws appintegrations`、boto3 client は `appintegrations`、IAM は `app-integrations:`
  - `eventbridge`: CLI は `aws events`、boto3 client は `events`、IAM は `events:`
  - `cloudwatch-events`: CLI・boto3・IAM は `aws events`・client `events`・`events:`
  - `eventbridgev2`: CLI は `aws eventsv2`、boto3 client は `eventbridgev2`、IAM は `events:`
  - `mailmanager`・`sesv2`: CLI・boto3 client はモデル名と同じ、IAM は主に `ses:`
  - `mq`: CLI・boto3 client は `mq`、IAM は `mq:`
  - `pinpoint-email`: CLI・boto3 client は `pinpoint-email`、IAM は `ses:`
  - `sfn`: CLI は `aws stepfunctions`、boto3 client は `stepfunctions`、IAM は `states:`
- 収録済み（一部）: IAM アクション（`references/iam-actions/` の `app-integrations.md`・`appflow.md`・`b2bi.md`・`events.md`・`mq.md`・`pipes.md`・`scheduler.md`・`schemas.md`。`events:` は CloudWatch Events / EventBridge / EventBridgeV2 共通、`app-integrations:` は `appintegrations` モデル）
- 未収録（今後追加）: IAM アクションの `ses`・`sns`・`sqs`・`states`・`swf` の各ページ、手書きガイド（範囲は未定）

参照本文は英語（Smithy モデルからの生成物）。

## ディレクトリ構成

```text
skills/aws-app-integration/
  SKILL.md
  LICENSE.md                      # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0 / Apache-2.0）
  references/
    api/                          # 機械生成: api-models-aws の Smithy モデル
      README.md
      appflow/  # README.md・operations-1.md・shapes-1.md・shapes-2.md
      appintegrations/  # README.md・operations-1.md・shapes-1.md
      b2bi/  # README.md・operations-1.md・operations-2.md・shapes-1.md
      cloudwatch-events/  # README.md・operations-1.md・shapes-1.md
      eventbridge/  # README.md・operations-1.md・operations-2.md・shapes-1.md
      eventbridgev2/  # README.md・operations-1.md・shapes-1.md
      mailmanager/  # README.md・operations-1.md・operations-2.md・shapes-1.md・shapes-2.md
      mq/  # README.md・operations-1.md・shapes-1.md
      pinpoint-email/  # README.md・operations-1.md・shapes-1.md
      pipes/  # README.md・operations-1.md・shapes-1.md
      scheduler/  # README.md・operations-1.md・shapes-1.md
      schemas/  # README.md・operations-1.md・shapes-1.md
      ses/  # README.md・operations-1.md・operations-2.md・shapes-1.md
      sesv2/  # README.md・operations-1.md・operations-2.md・shapes-1.md・shapes-2.md
      sfn/  # README.md・operations-1.md・shapes-1.md
      sns/  # README.md・operations-1.md・shapes-1.md
      sqs/  # README.md・operations-1.md・shapes-1.md
      swf/  # README.md・operations-1.md・shapes-1.md・shapes-2.md
    iam-actions/                  # 機械生成: Service Authorization Reference
      README.md
      app-integrations.md・appflow.md・b2bi.md・events.md・mq.md・pipes.md・scheduler.md・schemas.md
```

各モデルの `README.md` は operation 一覧とデータ型の索引、`operations-N.md` は operation、`shapes-N.md` はデータ型・エラー型、`iam-actions/<prefix>.md` は IAM アクション・リソース型・condition key。`samples/` と `scripts/` は本スキルに無い。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- operation は各モデルの `operations-N.md` の `### \`Name\`` 見出しで引ける。例: `appflow` の `CreateFlow`、`cloudwatch-events` / `eventbridge` の `PutRule`、`pipes` の `CreatePipe`、`scheduler` の `CreateSchedule`、`schemas` の `SearchSchemas`、`ses` の `SendRawEmail`・`VerifyDomainIdentity`、`sesv2` の `CreateEmailIdentity`・`SendEmail`・`SendBulkEmail`、`sfn` の `StartExecution`、`sns` の `Publish`、`sqs` の `SendMessage`・`ReceiveMessage`
- データ型・エラー型は `shapes-N.md` の `### <型名>` 見出しで引ける
- IAM アクション・リソース型・condition key は `references/iam-actions/README.md` から prefix ごとのページへ引く

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| 収録済みのモデルから目的のものを探したい | api | [references/api/README.md](references/api/README.md) |
| AppFlow の flow・connector profile・connector の operation を知りたい | api (appflow) | [references/api/appflow/README.md](references/api/appflow/README.md) |
| AppIntegrations の operation（データ統合・イベント統合・アプリケーション）を知りたい | api (appintegrations) | [references/api/appintegrations/README.md](references/api/appintegrations/README.md) |
| B2B Data Interchange の operation（capability・partnership・profile・transformer、`StartTransformerJob`）を知りたい | api (b2bi) | [references/api/b2bi/README.md](references/api/b2bi/README.md) |
| CloudWatch Events の event bus・rule・target・archive・replay・connection・API destination 等の operation、`aws events`・client `events`・`events:` を知りたい | api (cloudwatch-events) | [references/api/cloudwatch-events/README.md](references/api/cloudwatch-events/README.md) |
| EventBridge の event bus・rule・target・archive・replay・connection・API destination・global endpoint・partner event source 等の operation を知りたい | api (eventbridge) | [references/api/eventbridge/README.md](references/api/eventbridge/README.md) |
| EventBridgeV2 の event bus・event source・subscriber・resource policy の operation（`PutEvents`・`PutRawEvents`）、CLI（`aws eventsv2`）を知りたい | api (eventbridgev2) | [references/api/eventbridgev2/README.md](references/api/eventbridgev2/README.md) |
| Mail Manager の ingress point・rule set・traffic policy・relay・archive・address list・Add On の operation を知りたい | api (mailmanager) | [references/api/mailmanager/README.md](references/api/mailmanager/README.md) |
| Amazon MQ の broker・configuration・user の operation（`CreateBroker`・`RebootBroker`・`Promote`）を知りたい | api (mq) | [references/api/mq/README.md](references/api/mq/README.md) |
| Pinpoint Email の configuration set・dedicated IP pool・email identity・deliverability の operation（`SendEmail`・`CreateEmailIdentity`）を知りたい | api (pinpoint-email) | [references/api/pinpoint-email/README.md](references/api/pinpoint-email/README.md) |
| EventBridge Pipes の pipe の operation（`CreatePipe`・`StartPipe`・`StopPipe`）を知りたい | api (pipes) | [references/api/pipes/README.md](references/api/pipes/README.md) |
| EventBridge Scheduler の schedule・schedule group の operation（`CreateSchedule`・`UpdateSchedule`）を知りたい | api (scheduler) | [references/api/scheduler/README.md](references/api/scheduler/README.md) |
| Schemas（EventBridge Schema Registry）の registry・schema・discoverer・code binding の operation（`CreateSchema`・`SearchSchemas`）を知りたい | api (schemas) | [references/api/schemas/README.md](references/api/schemas/README.md) |
| SES (`ses`) の送信（`SendRawEmail`・`SendTemplatedEmail`）・identity 検証・receipt rule・template・configuration set の operation を知りたい | api (ses) | [references/api/ses/README.md](references/api/ses/README.md) |
| SES v2 (`sesv2`) の email identity・configuration set・contact list・template・export / import job・multi-region endpoint・tenant の operation（`CreateEmailIdentity`・`CreateContactList`）、送信（`SendEmail`・`SendBulkEmail`）・suppression を知りたい | api (sesv2) | [references/api/sesv2/README.md](references/api/sesv2/README.md) |
| Step Functions (`sfn`) の state machine・execution・activity・alias・version・Map Run の operation（`StartExecution`・`SendTaskSuccess`）を知りたい | api (sfn) | [references/api/sfn/README.md](references/api/sfn/README.md) |
| SNS (`sns`) の topic・subscription・platform application / endpoint・SMS sandbox の operation（`Publish`・`Subscribe`・`CreateTopic`）を知りたい | api (sns) | [references/api/sns/README.md](references/api/sns/README.md) |
| SQS (`sqs`) の queue・message の operation（`SendMessage`・`ReceiveMessage`・`CreateQueue`）を知りたい | api (sqs) | [references/api/sqs/README.md](references/api/sqs/README.md) |
| SWF (`swf`) の workflow type・activity type・domain・decision task の operation（`StartWorkflowExecution`・`PollForDecisionTask`）を知りたい | api (swf) | [references/api/swf/README.md](references/api/swf/README.md) |
| IAM アクション・リソース型・condition key（収録済み 8 prefix）を知りたい | iam-actions | [references/iam-actions/README.md](references/iam-actions/README.md) |

## 他スキルとの使い分け

- IAM / IAM Identity Center / STS は `aws-iam`
- AWS サービス名から担当スキルの逆引きは `aws-services-index`
- Lambda のイベントソース連携は `aws-lambda`
- Google Cloud の Pub/Sub / Eventarc / Workflows は `gcp-messaging-workflows`、Application Integration は `gcp-integration`
- Cloudflare の Queues / Workflows は `cloudflare-stateful`、Upstash の QStash は `upstash`、Inngest のイベント駆動ワークフローは `inngest`

## 出典・ライセンス・改変

出典（各ページの `source:` に pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`models/<model>/service/<version>/<model>-<version>.json`: appflow 2020-08-23、appintegrations 2020-07-29、b2bi 2022-06-23、cloudwatch-events 2015-10-07、eventbridge 2015-10-07、eventbridgev2 2025-05-15、mailmanager 2023-10-17、mq 2017-11-27、pinpoint-email 2018-07-26、pipes 2015-10-07、scheduler 2021-06-30、schemas 2019-12-02、ses 2010-12-01、sesv2 2019-09-27、sfn 2016-11-23、sns 2010-03-31、sqs 2012-11-05、swf 2012-01-25
- operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の `service-2.json` から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）に載るコマンドのみ

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/api/` ページの「IAM actions」行と `references/iam-actions/`）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコードは MIT-0（`references/iam-actions/` の `app-integrations.md`・`appflow.md`・`mq.md`・`scheduler.md` のポリシー例 `Snippet taken from` が該当）。operations ページの要求行（`Generated example`、公式外の生成例）と shapes ページのモデル抜粋は Smithy モデル由来で Apache-2.0
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋（`Snippet taken from` による転記を含む）、トピック単位のページへの再構成、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
