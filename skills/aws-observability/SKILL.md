---
name: aws-observability
description: >
  AWS (Amazon Web Services) のオブザーバビリティ。cloudtrail：CreateTrail・LookupEvents、CloudTrail
  Data：PutAuditEvents、cloudwatch-logs、CloudWatch
  investigations/AWS AI Ops (aiops)：CreateInvestigationGroup・PutInvestigationGroupPolicy、Managed
  Service for Prometheus (amp)：CreateWorkspace・CreateScraper・CreateRuleGroupsNamespace、Application
  Insights：DescribeProblem、Application Signals：CreateServiceLevelObjective
user-invocable: false
---

# aws-observability

AWS のオブザーバビリティ系 API を収録するスキル。参照本文は英語（Smithy モデルからの生成物）。

- 収録済み `aiops`: operation 全件とデータ型
- 収録済み `amp`: operation 全件とデータ型
- 収録済み `application-insights`: operation 全件とデータ型
- 収録済み `application-signals`: operation 全件とデータ型
- 収録済み `cloudtrail-data`: operation 全件とデータ型
- 収録済み `cloudtrail`: operation 全件とデータ型
- 収録済み `cloudwatch-logs`: operation 全件（`operations-1.md`・`operations-2.md`）とデータ型（`shapes-1.md`・`shapes-2.md`）
- 収録済み `cloudwatch`: operation 全件（`operations-1.md`・`operations-2.md`）とデータ型（`shapes-1.md`）
- 収録済み `cloudwatchomni`: operation 全件（`operations-1.md`〜`operations-4.md`）とデータ型（`shapes-1.md`〜`shapes-3.md`）
- 収録済み `devops-guru`: operation 全件（`operations-1.md`）とデータ型（`shapes-1.md`・`shapes-2.md`）
- 収録済み `grafana`: operation 全件とデータ型
- 収録済み `oam`: operation 全件とデータ型
- 収録済み `observabilityadmin`: operation 全件（`operations-1.md`）とデータ型（`shapes-1.md`・`shapes-2.md`）
- 収録済み `rum`: データ型のみ（`shapes-1.md`。operation は未収録）
- 未収録: 残り 2 モデル（`synthetics`・`xray`）、`rum` の operation、IAM アクション（`references/iam-actions/`）、手書きガイド

## ディレクトリ構成

```text
skills/aws-observability/
├── SKILL.md
├── LICENSE.md
└── references/
    └── api/
        ├── README.md
        ├── aiops/            README.md, operations-1.md, shapes-1.md
        ├── amp/              README.md, operations-1.md, shapes-1.md
        ├── application-insights/   README.md, operations-1.md, shapes-1.md
        ├── application-signals/    README.md, operations-1.md, shapes-1.md
        ├── cloudtrail/             README.md, operations-1.md, operations-2.md, shapes-1.md
        ├── cloudtrail-data/        README.md, operations-1.md, shapes-1.md
        ├── cloudwatch/             README.md, operations-1.md, operations-2.md, shapes-1.md
        ├── cloudwatch-logs/        README.md, operations-1.md, operations-2.md, shapes-1.md, shapes-2.md
        ├── cloudwatchomni/         README.md, operations-1.md, operations-2.md, operations-3.md, operations-4.md, shapes-1.md, shapes-2.md, shapes-3.md
        ├── devops-guru/            README.md, operations-1.md, shapes-1.md, shapes-2.md
        ├── grafana/                README.md, operations-1.md, shapes-1.md
        ├── oam/                    README.md, operations-1.md, shapes-1.md
        ├── observabilityadmin/     README.md, operations-1.md, shapes-1.md, shapes-2.md
        └── rum/                    README.md, shapes-1.md
```

`samples/` と `scripts/` は本スキルに無い。

## 探索手順

1. 下の「タスク → カテゴリ マッピング」から対象モデルの README を選ぶ
2. README の索引表で operation またはデータ型のページを特定する
3. ページを開く。operation の見出しは `` ### `Name` `` 形式、データ型は `### <型名>` で引ける
4. `cloudwatchomni` の operation は `operations-1.md`〜`operations-4.md` にある。データ型は `shapes-1.md`〜`shapes-3.md` の `### <型名>` で引く
5. `devops-guru` のデータ型は `shapes-1.md`・`shapes-2.md` の `### <型名>` で引く
6. `observabilityadmin` のデータ型は `shapes-1.md`・`shapes-2.md` の `### <型名>` で引く

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| 14 モデルの索引から選ぶ | api | [references/api/README.md](references/api/README.md) |
| investigation group の作成・更新・削除、リソースポリシー、タグ | api (aiops) | [references/api/aiops/README.md](references/api/aiops/README.md) |
| workspace・scraper・rule groups namespace・alert manager・anomaly detector・logging 設定 | api (amp) | [references/api/amp/README.md](references/api/amp/README.md) |
| Application Insights の application・problem・observation・workload の操作、データ型とエラー型 | api (application-insights) | [references/api/application-insights/README.md](references/api/application-insights/README.md) |
| SLO・instrumentation configuration・service の操作とデータ型 | api (application-signals) | [references/api/application-signals/README.md](references/api/application-signals/README.md) |
| trail・event data store・channel・dashboard・Lake query・import・Insights の操作とデータ型 | api (cloudtrail) | [references/api/cloudtrail/README.md](references/api/cloudtrail/README.md) |
| CloudTrail Lake へのイベント取り込み（`PutAuditEvents`） | api (cloudtrail-data) | [references/api/cloudtrail-data/README.md](references/api/cloudtrail-data/README.md) |
| メトリクスの送信・取得（`PutMetricData`・`GetMetricData`）、alarm（`PutMetricAlarm`・`DescribeAlarms`）、dashboard（`PutDashboard`）、anomaly detector・Contributor Insights rule・metric stream（`PutMetricStream`）・alarm mute rule の操作とデータ型 | api (cloudwatch) | [references/api/cloudwatch/README.md](references/api/cloudwatch/README.md) |
| log group・log stream の作成・削除、`PutLogEvents`・`GetLogEvents`・`FilterLogEvents`、`StartQuery`・`StartLiveTail`、export / import task、delivery、anomaly detector、保持ポリシー・サブスクリプションフィルター・メトリクスフィルター、データ保護・インデックス・リソースポリシーの操作とデータ型 | api (cloudwatch-logs) | [references/api/cloudwatch-logs/README.md](references/api/cloudwatch-logs/README.md) |
| CloudWatch Omni の space・domain・access grant・access profile・alert・dashboard（`CreateOmniDashboard`）・SLO（`CreateOmniSlo`・`BatchGetOmniSloReport`）・experiment・integration・lookup・view・telemetry query（`GetTelemetryQueryResults`）の操作とデータ型・エラー型 | api (cloudwatchomni) | [references/api/cloudwatchomni/README.md](references/api/cloudwatchomni/README.md) |
| DevOps Guru の insight（`ListInsights`）・anomaly・notification channel（`AddNotificationChannel`）・cost estimation（`StartCostEstimation`）・resource collection・service integration の操作とデータ型・エラー型 | api (devops-guru) | [references/api/devops-guru/README.md](references/api/devops-guru/README.md) |
| Amazon Managed Grafana の workspace（`CreateWorkspace`）・API key・service account / token・認証（`UpdateWorkspaceAuthentication`）・permission・license の操作とデータ型 | api (grafana) | [references/api/grafana/README.md](references/api/grafana/README.md) |
| CloudWatch Observability Access Manager の monitoring account の sink（`CreateSink`・`PutSinkPolicy`）・source account の link（`CreateLink`）の操作とデータ型 | api (oam) | [references/api/oam/README.md](references/api/oam/README.md) |
| CloudWatch Observability Admin の telemetry rule（組織単位を含む）・centralization rule・telemetry pipeline（`CreateTelemetryPipeline`）・connector・S3 Tables / dataset integration・telemetry evaluation（`StartTelemetryEvaluation`）の操作とデータ型 | api (observabilityadmin) | [references/api/observabilityadmin/README.md](references/api/observabilityadmin/README.md) |
| CloudWatch RUM のデータ型・エラー型（`AppMonitor` 等。operation は未収録） | api (rum) | [references/api/rum/README.md](references/api/rum/README.md) |

## 他スキルとの使い分け

- IAM ポリシー・ロールそのものは `aws-iam`
- サービス名からの逆引きは `aws-services-index`
- Google Cloud の監視・ログは `gcp-observability`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`models/<model>/service/<version>/<model>-<version>.json`（`aiops` 2018-05-10・`amp` 2020-08-01・`application-insights` 2018-11-25・`application-signals` 2024-04-15・`cloudtrail` 2013-11-01・`cloudtrail-data` 2021-08-11・`cloudwatch` 2010-08-01・`cloudwatch-logs` 2014-03-28・`cloudwatchomni` 2025-01-01・`devops-guru` 2020-12-01・`grafana` 2020-08-18・`oam` 2022-06-10・`observabilityadmin` 2018-05-10・`rum` 2018-05-10）
- operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の各サービスのページに載るコマンドのみ（operation ページの `CLI:` 行）
- 手書きガイド: 未収録

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（各 operations ページの「IAM actions」行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（MIT-0）: 現在の収録ページに該当するコード例は無い。operations ページの要求行（`Generated example`、公式外の生成例）と shapes ページの model 抜粋（`Snippet taken from`、Apache-2.0）は Smithy モデル由来
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、ページへの再構成、Markdown 表への変換（Smithy モデルの変換を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
