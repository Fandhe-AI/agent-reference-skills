---
name: aws-cost-billing
description: >
  AWS (Amazon Web Services) のコスト管理・請求 API・データ型。bcm-data-exports・bcm-dashboards・bcm-recommended-actions・applicationcostprofiler・billing・billingconductor・budgets・compute-optimizer-automation・compute-optimizer・cost-explorer。CreateExport・CreateDashboard・ListRecommendedActions・PutReportDefinition・CreateBillingView・CreateBillingGroup・CreatePricingPlan・CreateBudget・ListAccounts、IAM actions・boto3・CLI 名。部分収録
user-invocable: false
---

# aws-cost-billing

AWS (Amazon Web Services) のコスト管理・請求系スキル。現在は部分収録。

- 収録済み（全 operation とデータ型）: `applicationcostprofiler`（AWS Application Cost Profiler）・`bcm-dashboards`（AWS Billing and Cost Management Dashboards）・`bcm-data-exports`（AWS Billing and Cost Management Data Exports）・`bcm-recommended-actions`（AWS Billing and Cost Management Recommended Actions）・`billing`（AWS Billing）・`billingconductor`（AWSBillingConductor）・`budgets`（AWS Budgets）・`compute-optimizer-automation`（Compute Optimizer Automation）・`compute-optimizer`（AWS Compute Optimizer）・`cost-and-usage-report-service`（AWS Cost and Usage Report Service）・`cost-explorer`（AWS Cost Explorer Service）・`cost-optimization-hub`（Cost Optimization Hub）・`freetier`（AWS Free Tier）。operation は各 `operations-1.md`、データ型は `shapes-1.md`（`compute-optimizer`・`cost-explorer` は `shapes-2.md` まで）
- 未収録: `invoicing`・`payments`・`pricing`・`pricing-plan-manager`・`savingsplans`・`sustainability`・`taxsettings`
- 未収録: IAM アクションのページ（`references/iam-actions/`）
- 未収録: 手書きガイド

参照本文は英語（Smithy モデル等からの生成物）。

## ディレクトリ構成

```text
skills/aws-cost-billing/
  SKILL.md
  LICENSE.md
  references/
    api/                     # 機械生成: Smithy モデル
      README.md
      applicationcostprofiler/        # README.md / operations-1.md / shapes-1.md
      bcm-dashboards/                 # README.md / operations-1.md / shapes-1.md
      bcm-data-exports/               # README.md / operations-1.md / shapes-1.md
      bcm-recommended-actions/        # README.md / operations-1.md / shapes-1.md
      billing/                        # README.md / operations-1.md / shapes-1.md
      billingconductor/               # README.md / operations-1.md / shapes-1.md
      budgets/                        # README.md / operations-1.md / shapes-1.md
      compute-optimizer/              # README.md / operations-1.md / shapes-1.md〜shapes-2.md
      compute-optimizer-automation/   # README.md / operations-1.md / shapes-1.md
      cost-and-usage-report-service/  # README.md / operations-1.md / shapes-1.md
      cost-explorer/                  # README.md / operations-1.md / shapes-1.md〜shapes-2.md
      cost-optimization-hub/          # README.md / operations-1.md / shapes-1.md
      freetier/                       # README.md / operations-1.md / shapes-1.md
```

`samples/` と `scripts/` は無い。

## 探索手順

1. 下記マッピング表で README を探す
2. 該当モデルの README（`references/api/<model>/README.md`）から operation またはデータ型のページを特定する
3. 該当ページを Read する

補足:
- operation は `operations-1.md` の `### <Operation>` 見出し（例: `CreateExport`）で引ける
- 各 operation の `IAM actions` 行は Service Authorization Reference 由来。`applicationcostprofiler` の operation は同リファレンスに節が無く、`not listed` と記される
- `billingconductor` の一部 operation には `Also named in the description` 行がある。説明文が名指しする権限で、Service Authorization Reference はその operation に対応付けていない
- `Generated example (not in the official docs)` で始まる要求行は、モデルの protocol（`awsJson1_0` / `awsJson1_1` の `X-Amz-Target`）または `http` trait から組んだ生成例で、公式例ではない
- `PutReportDefinition` は `applicationcostprofiler` と `cost-and-usage-report-service` の両方にある。各モデルの README で区別する
- `ListRecommendedActions` は `bcm-recommended-actions` と `compute-optimizer-automation` の両方にある。各モデルの README で区別する
- `UpdateEnrollmentStatus` は `compute-optimizer` と `cost-optimization-hub` の両方にある。各モデルの README で区別する
- `cost-explorer` の boto3 client 名と CLI のサービス名は `ce`（IAM の prefix も `ce:`）
- 範囲外の operation・モデルは未収録のため、このスキルでは引けない

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|---|---|---|
| 収録モデルの索引 | api | [api](references/api/README.md) |
| Data Exports の operation（CreateExport・GetExport・ListExports・GetExecution・ListTables 等）の入出力・エラー、データ型 | api (bcm-data-exports) | [bcm-data-exports](references/api/bcm-data-exports/README.md) |
| Dashboards の operation（CreateDashboard・GetDashboard・ListDashboards・CreateScheduledReport・ExecuteScheduledReport 等）の入出力・エラー、データ型 | api (bcm-dashboards) | [bcm-dashboards](references/api/bcm-dashboards/README.md) |
| Recommended Actions の operation（ListRecommendedActions）の入出力・エラー、データ型 | api (bcm-recommended-actions) | [bcm-recommended-actions](references/api/bcm-recommended-actions/README.md) |
| Application Cost Profiler の operation（PutReportDefinition・GetReportDefinition・ListReportDefinitions・ImportApplicationUsage 等）の入出力・エラー、データ型 | api (applicationcostprofiler) | [applicationcostprofiler](references/api/applicationcostprofiler/README.md) |
| Billing の operation（ListBillingViews・GetCredits・ListContracts 等）の入出力・エラー、データ型 | api (billing) | [billing](references/api/billing/README.md) |
| Billing Conductor の operation（CreateBillingGroup・CreatePricingPlan・CreatePricingRule・CreateCustomLineItem・GetBillingGroupCostReport 等）の入出力・エラー、データ型 | api (billingconductor) | [billingconductor](references/api/billingconductor/README.md) |
| Budgets の operation（CreateBudget・DescribeBudgets・UpdateBudget・CreateBudgetAction・ExecuteBudgetAction 等）の入出力・エラー、データ型 | api (budgets) | [budgets](references/api/budgets/README.md) |
| Compute Optimizer Automation の operation（CreateAutomationRule・ListAutomationRules・StartAutomationEvent・RollbackAutomationEvent・ListRecommendedActions 等）の入出力・エラー、データ型 | api (compute-optimizer-automation) | [compute-optimizer-automation](references/api/compute-optimizer-automation/README.md) |
| Compute Optimizer の operation（GetEC2InstanceRecommendations・GetAutoScalingGroupRecommendations・ExportEC2InstanceRecommendations・GetEnrollmentStatus・PutRecommendationPreferences 等）の入出力・エラー、データ型 | api (compute-optimizer) | [compute-optimizer](references/api/compute-optimizer/README.md) |
| Cost and Usage Report の operation（PutReportDefinition・DescribeReportDefinitions・ModifyReportDefinition・DeleteReportDefinition 等）の入出力・エラー、データ型 | api (cost-and-usage-report-service) | [cost-and-usage-report-service](references/api/cost-and-usage-report-service/README.md) |
| Cost Explorer の operation（GetCostAndUsage・GetCostForecast・GetDimensionValues・CreateAnomalyMonitor・GetSavingsPlansCoverage 等）の入出力・エラー、データ型 | api (cost-explorer) | [cost-explorer](references/api/cost-explorer/README.md) |
| Cost Optimization Hub の operation（ListRecommendations・GetRecommendation・ListRecommendationSummaries・UpdateEnrollmentStatus 等）の入出力・エラー、データ型 | api (cost-optimization-hub) | [cost-optimization-hub](references/api/cost-optimization-hub/README.md) |
| Free Tier の operation（GetFreeTierUsage・GetAccountPlanState・UpgradeAccountPlan・ListAccountActivities 等）の入出力・エラー、データ型 | api (freetier) | [freetier](references/api/freetier/README.md) |

## 他スキルとの使い分け

- IAM ポリシー・STS は `aws-iam`
- サービス名から担当スキルを逆引きするのは `aws-services-index`
- SDK の使い方は `aws-sdk-python`・`aws-sdk-js`
- ガバナンス・運用系（Organizations・Service Quotas・Trusted Advisor 等）は `aws-governance-ops` の担当（部分収録）

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`models/<model>/service/<version>/<model>-<version>.json`（`applicationcostprofiler` 2020-09-10、`bcm-dashboards` 2025-08-18、`bcm-data-exports` 2023-11-26、`bcm-recommended-actions` 2024-11-14、`billing` 2023-09-07、`billingconductor` 2021-07-30、`budgets` 2016-10-20、`compute-optimizer` 2019-11-01、`compute-optimizer-automation` 2025-09-22、`cost-and-usage-report-service` 2017-01-06、`cost-explorer` 2017-10-25、`cost-optimization-hub` 2022-07-26、`freetier` 2023-09-07）
- operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、`list_billing.html`・`list_billingconductor.html`・`list_bcm-dashboards.html`・`list_bcm-data-exports.html`・`list_bcm-recommended-actions.html`・`list_budgets.html`・`list_compute-optimizer-automation.html`・`list_compute-optimizer.html`・`list_cur.html`・`list_ce.html`・`list_cost-optimization-hub.html`・`list_freetier.html`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の `service-2.json` から `xform_name` で導出（収録済みの全モデル）
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の各モデルのページに載るコマンドのみ（収録済みの全モデル）

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/api/` ページの「IAM actions」行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（MIT-0）は現在のページに含まれない（ポリシー例・コード例なし）
- Smithy モデル由来の `references/api/`（`smithy.api#examples` の例を含む）と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、再構成、`Snippet taken from` による転記、Markdown 表への変換（Smithy JSON AST の変換と `smithy.api#documentation` の HTML の Markdown 化を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
