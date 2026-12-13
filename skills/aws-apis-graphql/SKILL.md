---
name: aws-apis-graphql
description: >
  AWS (Amazon Web Services) の Amazon API Gateway (api-gateway) REST API 全 operation（CreateApiKey〜UpdateVpcLink）・データ型・エラー型。CreateRestApi・CreateDeployment・CreateStage・CreateAuthorizer・CreateUsagePlan、IAM actions（apigateway:POST）・boto3・CLI 名。apigatewaymanagementapi（PostToConnection・DeleteConnection）・apigatewayv2（CreateApi・CreateRoute・CreateIntegration）・apiportal（CreatePortal・StartDiscovery）・appsync（型）。
user-invocable: false
---

# aws-apis-graphql

AWS (Amazon Web Services) の API 公開・GraphQL 系スキル（API Gateway・API Gateway V2・API Gateway Management API・API Portal・AppSync）。現在は部分収録。

- 収録済み: `api-gateway`（Amazon API Gateway、REST API）。operation は `operations-1.md`〜`operations-3.md`、データ型・エラー型は `shapes-1.md`
- 収録済み: `apigatewaymanagementapi`（`operations-1.md`・`shapes-1.md`）
- 収録済み: `apigatewayv2`（Amazon API Gateway V2）。operation は `operations-1.md`〜`operations-3.md`、データ型・エラー型は `shapes-1.md`
- 収録済み: `apiportal`（API Portal）。operation は `operations-1.md`、データ型・エラー型は `shapes-1.md`
- 一部収録: `appsync`（AWS AppSync）。データ型・エラー型のみ（`shapes-1.md`）で、operation は未収録
- 未収録: IAM アクションのページ（`references/iam-actions/`）
- 未収録: 手書きガイド

参照本文は英語（Smithy モデル等からの生成物）。

## ディレクトリ構成

```text
skills/aws-apis-graphql/
  SKILL.md
  LICENSE.md
  references/
    api/                     # 機械生成: Smithy モデル
      README.md
      api-gateway/
        README.md
        operations-1.md
        operations-2.md
        operations-3.md
        shapes-1.md
      apigatewaymanagementapi/
        README.md
        operations-1.md
        shapes-1.md
      apigatewayv2/
        README.md
        operations-1.md
        operations-2.md
        operations-3.md
        shapes-1.md
      apiportal/
        README.md
        operations-1.md
        shapes-1.md
      appsync/
        README.md
        shapes-1.md
```

`samples/` と `scripts/` は無い。

## 探索手順

1. 下記マッピング表で README を探す
2. `references/api/<model>/README.md`（`api-gateway` / `apigatewaymanagementapi` / `apigatewayv2` / `apiportal` / `appsync`）から operation またはデータ型のページを特定する
3. 該当ページを Read する

補足:
- operation は `operations-N.md` の `### <Operation>` 見出し（例: `CreateRestApi`、`UpdateVpcLink`、`CreatePortal`）、型は `shapes-1.md` の見出し（例: `Authorizer`）で引ける。位置は各 README の表が示す
- `api-gateway`・`apigatewayv2`・`apiportal` の operation の `IAM actions` 行は Service Authorization Reference 由来
- `appsync` は現在データ型のみ。operation は引けない
- 範囲外の operation・モデルは未収録のため、このスキルでは引けない

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|---|---|---|
| 収録モデルの索引 | api | [api](references/api/README.md) |
| API Gateway の operation（CreateRestApi・CreateDeployment・CreateStage・CreateAuthorizer・CreateUsagePlan・GetExport・UpdateVpcLink 等）の入出力・エラー、データ型 | api (api-gateway) | [api-gateway](references/api/api-gateway/README.md) |
| WebSocket 接続の管理（PostToConnection・GetConnection・DeleteConnection）の入出力・エラー | api (apigatewaymanagementapi) | [apigatewaymanagementapi](references/api/apigatewaymanagementapi/README.md) |
| API Gateway V2 の operation（CreateApi・CreateRoute・CreateIntegration・CreateStage・UpdateVpcLink 等）の入出力・エラー、データ型 | api (apigatewayv2) | [apigatewayv2](references/api/apigatewayv2/README.md) |
| API Portal の operation（CreatePortal・CreateProduct・CreateManagedApi・StartDiscovery・PutProductSharingPolicy 等）の入出力・エラー、データ型 | api (apiportal) | [apiportal](references/api/apiportal/README.md) |
| AppSync のデータ型・エラー型（operation は未収録） | api (appsync) | [appsync](references/api/appsync/README.md) |

## 他スキルとの使い分け

- IAM ポリシー・STS は `aws-iam`
- サービス名から担当スキルを逆引きするのは `aws-services-index`
- Lambda 統合・Lambda authorizer の関数側は `aws-lambda`
- Google Cloud の API Gateway・Cloud Endpoints・API hub は `gcp-api-management`、Apigee は `gcp-apigee`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`models/api-gateway/service/2015-07-09/api-gateway-2015-07-09.json`、`models/apigatewaymanagementapi/service/2018-11-29/apigatewaymanagementapi-2018-11-29.json`、`models/apigatewayv2/service/2018-11-29/apigatewayv2-2018-11-29.json`、`models/apiportal/service/2026-04-30/apiportal-2026-04-30.json`、`models/appsync/service/2017-07-25/appsync-2017-07-25.json`
- operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、`list_apigateway.html`・`list_apigatewayv2.html`・`list_apiportal.html`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の `apigateway/2015-07-09/service-2.json` と `apigatewaymanagementapi/2018-11-29/service-2.json`、`apigatewayv2/2018-11-29/service-2.json`、`apiportal/2026-04-30/service-2.json` から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の `apigateway`・`apigatewaymanagementapi`・`apigatewayv2`・`apiportal` ページに載るコマンドのみ。`apigatewaymanagementapi` は Service Authorization Reference に対応が無い

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/api/` ページの「IAM actions」行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（MIT-0）は現在のページに含まれない（ポリシー例・コード例なし）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、再構成、`Snippet taken from` による転記、Markdown 表への変換（Smithy JSON AST の変換と `smithy.api#documentation` の HTML の Markdown 化を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
