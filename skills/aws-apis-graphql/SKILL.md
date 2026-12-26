---
name: aws-apis-graphql
description: >
  AWS (Amazon Web Services) の Amazon API Gateway (api-gateway) REST API 全 operation・データ型・エラー型。CreateRestApi・CreateDeployment・CreateStage・CreateAuthorizer・CreateUsagePlan、IAM actions apigateway:POST・boto3・CLI 名。apigatewaymanagementapi（PostToConnection・DeleteConnection）・apigatewayv2（CreateApi・CreateRoute・CreateIntegration）・apiportal（CreatePortal・StartDiscovery）・appsync（CreateGraphqlApi・CreateResolver）
user-invocable: false
---

# aws-apis-graphql

AWS (Amazon Web Services) の API 公開・GraphQL 系スキル（API Gateway・API Gateway V2・API Gateway Management API・API Portal・AppSync）。機械生成分（`references/api/` の 5 モデルと `references/iam-actions/` の 4 prefix）はすべて収録済み。

- 収録済み: `api-gateway`（Amazon API Gateway、REST API）。operation は `operations-1.md`〜`operations-3.md`、データ型・エラー型は `shapes-1.md`
- 収録済み: `apigatewaymanagementapi`（`operations-1.md`・`shapes-1.md`）
- 収録済み: `apigatewayv2`（Amazon API Gateway V2）。operation は `operations-1.md`〜`operations-3.md`、データ型・エラー型は `shapes-1.md`
- 収録済み: `apiportal`（API Portal）。operation は `operations-1.md`、データ型・エラー型は `shapes-1.md`
- 収録済み: `appsync`（AWS AppSync）。operation は `operations-1.md`・`operations-2.md`、データ型・エラー型は `shapes-1.md`
- 収録済み: IAM アクションのページ（`references/iam-actions/`）。`apigateway`（`apigateway-1.md`・`apigateway-2.md` の 2 分割）・`apiportal`・`appsync`・`execute-api`
- 未収録: 手書きガイド（範囲は未定）

参照本文は英語（Smithy モデル・Service Authorization Reference からの生成物）。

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
        operations-1.md
        operations-2.md
        shapes-1.md
    iam-actions/             # 機械生成: Service Authorization Reference
      README.md
      apigateway-1.md
      apigateway-2.md
      apiportal.md
      appsync.md
      execute-api.md
```

`samples/` と `scripts/` は無い。

## 探索手順

1. 下記マッピング表で README を探す
2. `references/api/<model>/README.md`（`api-gateway` / `apigatewaymanagementapi` / `apigatewayv2` / `apiportal` / `appsync`）から operation またはデータ型のページを特定する
3. 該当ページを Read する

補足:
- operation は `operations-N.md` の `### <Operation>` 見出し（例: `CreateRestApi`、`UpdateVpcLink`、`CreatePortal`）、型は `shapes-1.md` の見出し（例: `Authorizer`）で引ける。位置は各 README の表が示す
- `api-gateway`・`apigatewayv2`・`apiportal`・`appsync` の operation の `IAM actions` 行は Service Authorization Reference 由来
- IAM のアクション・リソース型・condition key は `references/iam-actions/README.md` から prefix のページを特定して引く。`execute-api` は API の実行（`execute-api:Invoke`）と WebSocket の `@connections` 管理（`execute-api:ManageConnections`）の prefix
- `apigatewaymanagementapi` の operation の `IAM actions` 行は "not listed"（対応無し）
- 範囲外の operation・モデルは未収録のため、このスキルでは引けない

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|---|---|---|
| 収録モデルの索引 | api | [api](references/api/README.md) |
| API Gateway の operation（CreateRestApi・CreateDeployment・CreateStage・CreateAuthorizer・CreateUsagePlan・GetExport・UpdateVpcLink 等）の入出力・エラー、データ型 | api (api-gateway) | [api-gateway](references/api/api-gateway/README.md) |
| WebSocket 接続の管理（PostToConnection・GetConnection・DeleteConnection）の入出力・エラー | api (apigatewaymanagementapi) | [apigatewaymanagementapi](references/api/apigatewaymanagementapi/README.md) |
| API Gateway V2 の operation（CreateApi・CreateRoute・CreateIntegration・CreateStage・UpdateVpcLink 等）の入出力・エラー、データ型 | api (apigatewayv2) | [apigatewayv2](references/api/apigatewayv2/README.md) |
| API Portal の operation（CreatePortal・CreateProduct・CreateManagedApi・StartDiscovery・PutProductSharingPolicy 等）の入出力・エラー、データ型 | api (apiportal) | [apiportal](references/api/apiportal/README.md) |
| AppSync（GraphQL）の operation（CreateGraphqlApi・CreateResolver・CreateDataSource・StartSchemaCreation 等）の入出力・エラー、データ型 | api (appsync) | [appsync](references/api/appsync/README.md) |
| IAM アクション・リソース型・condition key（execute-api:Invoke・execute-api:ManageConnections・apigateway:POST・apiportal:CreatePortal・appsync:CreateGraphqlApi 等） | iam-actions | [iam-actions](references/iam-actions/README.md) |

## 他スキルとの使い分け

- IAM ポリシー・STS は `aws-iam`
- サービス名から担当スキルを逆引きするのは `aws-services-index`
- Lambda 統合・Lambda authorizer の関数側は `aws-lambda`
- Google Cloud の API Gateway・Cloud Endpoints・API hub は `gcp-api-management`、Apigee は `gcp-apigee`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `b62fee37db08daa9e8155b8217b59c755bf40ea0` または `5f67801665323ce243c208079783ed895324e99a`（ページごと）（Apache-2.0）。`models/api-gateway/service/2015-07-09/api-gateway-2015-07-09.json`、`models/apigatewaymanagementapi/service/2018-11-29/apigatewaymanagementapi-2018-11-29.json`、`models/apigatewayv2/service/2018-11-29/apigatewayv2-2018-11-29.json`、`models/apiportal/service/2026-04-30/apiportal-2026-04-30.json`、`models/appsync/service/2017-07-25/appsync-2017-07-25.json`
- IAM アクション・リソース型・condition key（`references/iam-actions/`）と operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、`list_apigateway.html`・`list_apigatewayv2.html`・`list_apiportal.html`・`list_appsync.html`・`list_apigatewaymanagementapi.html`（prefix `execute-api`））の Markdown twin `full.md`、取得 2026-12-01 または 2026-12-23（ページごと）（CC BY-SA 4.0）
- boto3 メソッド名: `boto/botocore` 1.44.15 または 1.45.7（版はページごと。Apache-2.0）の `apigateway/2015-07-09/service-2.json` と `apigatewaymanagementapi/2018-11-29/service-2.json`、`apigatewayv2/2018-11-29/service-2.json`、`apiportal/2026-04-30/service-2.json`、`appsync/2017-07-25/service-2.json` から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）または 2.44.7（取得 2026-12-23。ページごと）の `apigateway`・`apigatewaymanagementapi`・`apigatewayv2`・`apiportal`・`appsync` ページに載るコマンドのみ。`apigatewaymanagementapi` の operation には Service Authorization Reference の対応が無く（各 operation の `IAM actions` 行は "not listed"）、IAM prefix `execute-api` のページ（`list_apigatewaymanagementapi.html`）は `iam-actions/execute-api.md` に収録している
- 最新版との照合: 2026-12-26 に `aws/api-models-aws` の commit `2db75858fb10` の tree と Service Authorization Reference の `full.md`（同日取得）を比較し、担当モデル・prefix に差分なし（ページの版表記・pin は取得元のまま）

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/api/` ページの「IAM actions」行と `references/iam-actions/`）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（MIT-0）は `references/iam-actions/` の全ページのポリシー例（`Snippet taken from`。API Gateway Developer Guide と AWS AppSync Developer Guide から転記）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、再構成、`Snippet taken from` による転記、Markdown 表への変換（Smithy JSON AST の変換と `smithy.api#documentation` の HTML の Markdown 化を含む）。`references/iam-actions/` のポリシー例は、プレースホルダーを囲む `{{` `}}` を除去（対象のページには Adapted 行を記載）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
