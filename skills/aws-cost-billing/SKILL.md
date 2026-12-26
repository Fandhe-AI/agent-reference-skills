---
name: aws-cost-billing
description: >
  AWS (Amazon Web Services) のコスト管理・請求 API・データ型。bcm-data-exports・bcm-dashboards・bcm-recommended-actions・applicationcostprofiler・billing・billingconductor・budgets・compute-optimizer-automation・compute-optimizer・cost-explorer・CUR。CreateExport・CreateDashboard・ListRecommendedActions・PutReportDefinition・CreateBillingView・CreateBillingGroup・CreatePricingPlan・CreateBudget・ListAccounts、IAM actions・boto3・CLI 名
user-invocable: false
---

# aws-cost-billing

AWS (Amazon Web Services) のコスト管理・請求系スキル。

- 収録済み（全 operation とデータ型）: `references/api/` の全 20 モデル（モデル名と製品名は `references/api/README.md`）。operation は各 `operations-1.md`、データ型は `shapes-1.md`（`compute-optimizer`・`cost-explorer` は `shapes-2.md` まで）
- 収録済み（IAM）: `references/iam-actions/` の全 26 prefix（prefix と製品名は `references/iam-actions/README.md`）
- 未収録: 手書きガイド（範囲は未定）

参照本文は英語（Smithy モデル等からの生成物）。

## ディレクトリ構成

```text
skills/aws-cost-billing/
  SKILL.md
  LICENSE.md
  references/
    api/                     # 機械生成: Smithy モデル
      README.md
      applicationcostprofiler/
      bcm-dashboards/
      bcm-data-exports/
      bcm-recommended-actions/
      billing/
      billingconductor/
      budgets/
      compute-optimizer/
      compute-optimizer-automation/
      cost-and-usage-report-service/
      cost-explorer/
      cost-optimization-hub/
      freetier/
      invoicing/
      payments/
      pricing/
      pricing-plan-manager/
      savingsplans/
      sustainability/
      taxsettings/
      # 各 <model>/: README.md・operations-1.md・shapes-1.md（compute-optimizer・cost-explorer は shapes-2.md まで）
    iam-actions/             # 機械生成: Service Authorization Reference
      # README.md と prefix ごとの <prefix>.md（26 ページ。一覧は README.md）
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
- `pricing-plan-manager` の IAM prefix は `pricingplanmanager:`（boto3 client 名・CLI 名は `pricing-plan-manager`）
- `payments` の `IAM actions` 行には `aws-portal:ViewBilling` も載る（`invoicing` の一部 operation も `aws-portal:`）
- `pricing`（Price List の照会: `GetProducts`）と `pricing-plan-manager`（定額料金サブスクリプション: `CreateSubscription`）は別モデル
- IAM のアクション・リソース型・condition key は `references/iam-actions/README.md` から prefix のページへ。prefix はモデル名と違う場合がある（`aco-automation` = `compute-optimizer-automation`、`cur` = `cost-and-usage-report-service`、`tax` = `taxsettings`）。`aws-portal`・`bcm-data-hub`・`consolidatedbilling`・`eventsbilltoaws`・`finops-agent`・`mapcredits`・`purchase-orders` に対応する API モデルは本スキルに無い
- 範囲外の operation・モデルは未収録のため、このスキルでは引けない

## タスク → カテゴリ マッピング

各行の README から operation の入出力・エラーとデータ型を引く。

| タスク | カテゴリ | 参照 README |
|---|---|---|
| 収録モデルの索引 | api | [api](references/api/README.md) |
| Data Exports の operation（CreateExport・GetExport・ListExports 等） | api (bcm-data-exports) | [bcm-data-exports](references/api/bcm-data-exports/README.md) |
| Dashboards の operation（CreateDashboard・GetDashboard・ListDashboards 等） | api (bcm-dashboards) | [bcm-dashboards](references/api/bcm-dashboards/README.md) |
| Recommended Actions の operation（ListRecommendedActions 等） | api (bcm-recommended-actions) | [bcm-recommended-actions](references/api/bcm-recommended-actions/README.md) |
| Application Cost Profiler の operation（PutReportDefinition・GetReportDefinition・ListReportDefinitions 等） | api (applicationcostprofiler) | [applicationcostprofiler](references/api/applicationcostprofiler/README.md) |
| Billing の operation（ListBillingViews・GetCredits・ListContracts 等） | api (billing) | [billing](references/api/billing/README.md) |
| Billing Conductor の operation（CreateBillingGroup・CreatePricingPlan・CreatePricingRule 等） | api (billingconductor) | [billingconductor](references/api/billingconductor/README.md) |
| Budgets の operation（CreateBudget・DescribeBudgets・UpdateBudget 等） | api (budgets) | [budgets](references/api/budgets/README.md) |
| Compute Optimizer Automation の operation（CreateAutomationRule・ListAutomationRules・StartAutomationEvent 等） | api (compute-optimizer-automation) | [compute-optimizer-automation](references/api/compute-optimizer-automation/README.md) |
| Compute Optimizer の operation（GetEC2InstanceRecommendations・GetAutoScalingGroupRecommendations・ExportEC2InstanceRecommendations 等） | api (compute-optimizer) | [compute-optimizer](references/api/compute-optimizer/README.md) |
| Cost and Usage Report の operation（PutReportDefinition・DescribeReportDefinitions・ModifyReportDefinition 等） | api (cost-and-usage-report-service) | [cost-and-usage-report-service](references/api/cost-and-usage-report-service/README.md) |
| Cost Explorer の operation（GetCostAndUsage・GetCostForecast・GetDimensionValues 等） | api (cost-explorer) | [cost-explorer](references/api/cost-explorer/README.md) |
| Cost Optimization Hub の operation（ListRecommendations・GetRecommendation・ListRecommendationSummaries 等） | api (cost-optimization-hub) | [cost-optimization-hub](references/api/cost-optimization-hub/README.md) |
| Free Tier の operation（GetFreeTierUsage・GetAccountPlanState・UpgradeAccountPlan 等） | api (freetier) | [freetier](references/api/freetier/README.md) |
| Invoicing の operation（CreateInvoiceUnit・ListInvoiceSummaries・GetInvoicePDF 等） | api (invoicing) | [invoicing](references/api/invoicing/README.md) |
| Payments の operation（ListFinancialRecords・GetAccountBalance 等） | api (payments) | [payments](references/api/payments/README.md) |
| Price List の operation（GetProducts・DescribeServices・GetAttributeValues 等） | api (pricing) | [pricing](references/api/pricing/README.md) |
| Pricing Plan Manager の operation（CreateSubscription・ListSubscriptions・UpdateSubscription 等） | api (pricing-plan-manager) | [pricing-plan-manager](references/api/pricing-plan-manager/README.md) |
| Savings Plans の operation（CreateSavingsPlan・DescribeSavingsPlans・DescribeSavingsPlansOfferingRates 等） | api (savingsplans) | [savingsplans](references/api/savingsplans/README.md) |
| Sustainability の operation（GetEstimatedCarbonEmissions・GetEstimatedWaterAllocation 等） | api (sustainability) | [sustainability](references/api/sustainability/README.md) |
| Tax Settings の operation（PutTaxRegistration・ListTaxRegistrations・PutTaxExemption 等） | api (taxsettings) | [taxsettings](references/api/taxsettings/README.md) |
| 全 26 prefix の IAM アクション・リソース型・condition key、operation との対応 | iam-actions | [iam-actions](references/iam-actions/README.md) |

## 他スキルとの使い分け

- IAM ポリシー・STS は `aws-iam`
- サービス名から担当スキルを逆引きするのは `aws-services-index`
- SDK の使い方は `aws-sdk-python`・`aws-sdk-js`
- ガバナンス・運用系（Organizations・Service Quotas・Trusted Advisor 等）は `aws-governance-ops` の担当（部分収録）

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `b62fee37db08daa9e8155b8217b59c755bf40ea0` または `5f67801665323ce243c208079783ed895324e99a`（ページごと）（Apache-2.0）。`models/<model>/service/<version>/<model>-<version>.json`（版は各ページの `source:` に記載）
- IAM アクションのページ（`references/iam-actions/`）と operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`）の Markdown twin `full.md`、取得 2026-12-01 または 2026-12-23（ページごと）（CC BY-SA 4.0）
- ポリシー例（`iam-actions/` の該当ページ）: 各ページ Notes の `Source:` 行の AWS ガイド（Markdown twin）、取得 2026-12-01（`compute-optimizer` は Compute Optimizer User Guide の security-iam、`pricing`・`purchase-orders`・`invoicing` は Billing User Guide の billing-example-policies。`bcm-dashboards`・`billingconductor` は 2026-12-17。`finops-agent`（FinOps agent User Guide の setting-up）と `payments`（Billing User Guide の manage-connected-accounts）、`freetier`・`pricingplanmanager`・`sustainability` は 2026-12-24）（MIT-0）。`savingsplans` と `sustainability` は `Action` 要素だけの断片
- boto3 メソッド名: `boto/botocore` 1.44.15 または 1.45.7（版はページごと。Apache-2.0）の `service-2.json` から `xform_name` で導出（収録済みの全モデル）
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）または 2.44.7（取得 2026-12-23。ページごと）の各モデルのページに載るコマンドのみ（収録済みの全モデル）
- 最新版との照合: 2026-12-26 に `aws/api-models-aws` の commit `2db75858fb10` の tree と Service Authorization Reference の `full.md`（同日取得）を比較し、担当モデル・prefix に差分なし（ページの版表記・pin は取得元のまま）

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/iam-actions/` と `references/api/` ページの「IAM actions」行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（ポリシー例）は MIT-0（`iam-actions/` の `bcm-recommended-actions`・`consolidatedbilling`・`eventsbilltoaws` 以外の全ページ。この 3 ページは公式の例が見つからず、`## Notes` に理由を記載）
- Smithy モデル由来の `references/api/`（`smithy.api#examples` の例を含む）と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、再構成、`Snippet taken from` による転記、Markdown 表への変換（Smithy JSON AST の変換と `smithy.api#documentation` の HTML の Markdown 化を含む）。`references/iam-actions/` のポリシー例は、プレースホルダーを囲む `{{` `}}` を除去（対象のページには Adapted 行を記載）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
