---
name: aws-observability
description: >
  AWS (Amazon Web Services) のオブザーバビリティ。cloudtrail：CreateTrail・LookupEvents、CloudTrail Data：PutAuditEvents、cloudwatch-logs、Managed Grafana (grafana)、CloudWatch investigations/AWS AI Ops (aiops)：CreateInvestigationGroup、Managed Service for Prometheus (amp)：CreateWorkspace・CreateScraper、Application Insights、Application Signals：CreateServiceLevelObjective、xray・synthetics・rum・devops-guru・oam
user-invocable: false
---

# aws-observability

AWS のオブザーバビリティ系 API を収録するスキル。参照本文は英語（Smithy モデルからの生成物）。

- 収録済み（operation 全件とデータ型、分割ページ無し）: `aiops`・`amp`・`application-insights`・`application-signals`・`cloudtrail-data`・`grafana`・`oam`・`rum`・`synthetics`・`xray`
- 収録済み `cloudwatch-logs`: operation 全件（`operations-1.md`・`operations-2.md`）とデータ型（`shapes-1.md`・`shapes-2.md`）
- 収録済み `cloudtrail`・`cloudwatch`: operation 全件（`operations-1.md`・`operations-2.md`）とデータ型（`shapes-1.md`）
- 収録済み `cloudwatchomni`: operation 全件（`operations-1.md`〜`operations-4.md`）とデータ型（`shapes-1.md`〜`shapes-3.md`）
- 収録済み `devops-guru`・`observabilityadmin`: operation 全件（`operations-1.md`）とデータ型（`shapes-1.md`・`shapes-2.md`）
- 収録済み（IAM）: `references/iam-actions/` の 17 サービス
- 未収録: 手書きガイド

## ディレクトリ構成

```text
skills/aws-observability/
├── SKILL.md
├── LICENSE.md
└── references/
    ├── api/
    │   ├── README.md
    │   ├── aiops/  README.md, operations-1.md, shapes-1.md
    │   ├── amp/  README.md, operations-1.md, shapes-1.md
    │   ├── application-insights/  README.md, operations-1.md, shapes-1.md
    │   ├── application-signals/  README.md, operations-1.md, shapes-1.md
    │   ├── cloudtrail/  README.md, operations-1.md, operations-2.md, shapes-1.md
    │   ├── cloudtrail-data/  README.md, operations-1.md, shapes-1.md
    │   ├── cloudwatch/  README.md, operations-1.md, operations-2.md, shapes-1.md
    │   ├── cloudwatch-logs/  README.md, operations-1.md, operations-2.md, shapes-1.md, shapes-2.md
    │   ├── cloudwatchomni/  README.md, operations-1.md, operations-2.md, operations-3.md, operations-4.md, shapes-1.md, shapes-2.md, shapes-3.md
    │   ├── devops-guru/  README.md, operations-1.md, shapes-1.md, shapes-2.md
    │   ├── grafana/  README.md, operations-1.md, shapes-1.md
    │   ├── oam/  README.md, operations-1.md, shapes-1.md
    │   ├── observabilityadmin/  README.md, operations-1.md, shapes-1.md, shapes-2.md
    │   ├── rum/  README.md, operations-1.md, shapes-1.md
    │   ├── synthetics/  README.md, operations-1.md, shapes-1.md
    │   └── xray/  README.md, operations-1.md, shapes-1.md
    └── iam-actions/  README.md, aiops.md, application-signals.md, application-signals-mcp.md, applicationinsights.md, aps.md, cloudtrail.md, cloudtrail-data.md, cloudwatch.md, devops-guru.md, grafana.md, logs.md, oam.md, observabilityadmin.md, rum.md, synthetics.md, workload-telemetry.md, xray.md
```

`samples/` と `scripts/` は本スキルに無い。

## 探索手順

1. 下の「タスク → カテゴリ マッピング」から対象モデルの README を選ぶ
2. README の索引表で operation またはデータ型のページを特定する
3. ページを開く。operation の見出しは `` ### `Name` `` 形式、データ型は `### <型名>` で引ける
4. 分割ページのあるモデル（`cloudwatchomni`・`devops-guru`・`observabilityadmin` 等）は README の Path 列でページを引く
5. IAM アクションは `references/iam-actions/README.md` から prefix（`logs`・`aps` 等。モデル名と異なる）で引く

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| 16 モデルの索引から選ぶ | api | [references/api/README.md](references/api/README.md) |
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
| CloudWatch RUM の app monitor（`CreateAppMonitor`・`GetAppMonitorData`）・イベント送信（`PutRumEvents`）・metrics destination（`PutRumMetricsDestination`）の操作とデータ型・エラー型 | api (rum) | [references/api/rum/README.md](references/api/rum/README.md) |
| CloudWatch Synthetics の canary（`CreateCanary`・`StartCanary`・`GetCanaryRuns`）・group（`CreateGroup`）の操作とデータ型・エラー型 | api (synthetics) | [references/api/synthetics/README.md](references/api/synthetics/README.md) |
| AWS X-Ray の trace（`PutTraceSegments`・`GetTraceSummaries`・`BatchGetTraces`）・sampling rule・group・insight・service graph の操作とデータ型 | api (xray) | [references/api/xray/README.md](references/api/xray/README.md) |
| IAM アクション・リソース型・condition key、operation との対応 | iam-actions | [references/iam-actions/README.md](references/iam-actions/README.md) |

## 他スキルとの使い分け

- IAM ポリシー・ロールそのものは `aws-iam`
- サービス名からの逆引きは `aws-services-index`
- Google Cloud の監視・ログは `gcp-observability`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `b62fee37db08daa9e8155b8217b59c755bf40ea0` または `5f67801665323ce243c208079783ed895324e99a`（ページごと）（Apache-2.0）。`models/<model>/service/<version>/<model>-<version>.json`（`aiops` 2018-05-10・`amp` 2020-08-01・`application-insights` 2018-11-25・`application-signals` 2024-04-15・`cloudtrail` 2013-11-01・`cloudtrail-data` 2021-08-11・`cloudwatch` 2010-08-01・`cloudwatch-logs` 2014-03-28・`cloudwatchomni` 2025-01-01・`devops-guru` 2020-12-01・`grafana` 2020-08-18・`oam` 2022-06-10・`observabilityadmin` 2018-05-10・`rum` 2018-05-10・`synthetics` 2017-10-11・`xray` 2016-04-12）
- IAM アクション・リソース型・condition key（`references/iam-actions/`）と operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`）の Markdown twin `full.md`、取得 2026-12-01 または 2026-12-23（ページごと）（CC BY-SA 4.0）
- boto3 メソッド名: `boto/botocore` 1.44.15 または 1.45.7（版はページごと。Apache-2.0）から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）または 2.44.7（取得 2026-12-23。ページごと）の各サービスのページに載るコマンドのみ（operation ページの `CLI:` 行）
- 手書きガイド: 未収録

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/iam-actions/`、各 operations ページの「IAM actions」行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（ポリシー例）は MIT-0（`iam-actions/` の `application-signals-mcp.md` 以外の全ページ。`application-signals-mcp.md` は公式の例が見つからず、`## Notes` に理由を記載。`workload-telemetry.md` は Statement 1 つだけの抜粋）。operations ページの要求行（`Generated example`）と shapes ページの model 抜粋（`Snippet taken from`、Apache-2.0）は Smithy モデル由来
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、ページへの再構成、Markdown 表への変換（Smithy モデルの変換を含む）。`references/iam-actions/` のポリシー例は、プレースホルダーを囲む `{{` `}}` を除去（対象のページには Adapted 行を記載）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
