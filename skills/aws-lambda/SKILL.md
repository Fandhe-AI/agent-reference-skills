---
name: aws-lambda
description: >
  AWS (Amazon Web Services) の AWS Lambda。lambda・lambda-web・lambda-core・lambda-microvms API の operation 表 (Invoke・CreateFunction・AddPermission・CreateWebFunction・CreateWebFunctionEndpoint・UpdateWebFunctionEndpoint・PutResourcePolicy・CreateRuntime・RunMicrovm 等)、lambda: IAM アクション 156 件・リソース型・condition key・アクセスレベル・ARN 形式、データ型、boto3 メソッド名・AWS CLI コマンド名。Lambda Web Functions (webFunction・endpoint・revision)。
user-invocable: false
---

# aws-lambda

AWS (Amazon Web Services) の AWS Lambda スキル。収録しているのは `lambda` / `lambda-web` / `lambda-core` / `lambda-microvms` の API モデルと `lambda` の IAM アクション。

- 収録済み:
  - `lambda-web` の API operation 表（20 operation）とデータ型（Smithy モデル由来）。モデル自身のサービス説明は「AWS Lambda Web Functions is a capability of AWS Lambda that you can use to run web applications and API backends as ...」で始まる（`references/api/README.md` の記載。全文は収録していない）。sdkId は `Lambda Web`、protocol は `restJson1`、モデルの service version は `2025-03-07`
  - `lambda-core` の API operation 表（22 operation）とデータ型。customer-managed runtime・runtime alias・runtime version・network connector を扱う。sdkId は `Lambda Core`、protocol は `restJson1`、モデルの service version は `2026-04-30`
  - `lambda-microvms` の API operation 表（24 operation）とデータ型。MicroVM・MicroVM image・build・auth token・tag を扱う。sdkId は `Lambda Microvms`、protocol は `restJson1`、モデルの service version は `2025-09-09`
  - `lambda` の API operation 表（91 operation）とデータ型。関数・alias・layer・event source mapping・Invoke・durable execution 等を扱う。sdkId は `Lambda`、protocol は `restJson1`、service version は `2015-03-31`
  - `lambda:` プレフィックスの IAM アクション 156 件（アクション・説明・アクセスレベル・リソース型・condition key）、リソース型 17 件、condition key 16 件、operation と IAM アクションの対応
- 未収録（今後追加）: Lambda@Edge
- `aws-services-index`（AWS サービス名 → 担当スキルの逆引き）を別スキルとして追加予定

参照本文は英語（Smithy モデルおよび Service Authorization Reference からの生成物）。

IAM アクションのページは `lambda:` プレフィックス全体の表であり、operation の `IAM actions` 行に現れないアクション（`lambda:InvokeFunctionUrl`・`lambda:EnableReplication` 等）も含む。

## ディレクトリ構成

```text
skills/aws-lambda/
  SKILL.md
  LICENSE.md                      # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0 / Apache-2.0）
  references/
    api/                          # 機械生成: api-models-aws の Smithy モデル
      README.md
      lambda/
        README.md                 # operation 一覧（91）
        operations-1.md
        operations-2.md
        operations-3.md
        shapes-1.md
        shapes-2.md
      lambda-core/
        README.md                 # operation 一覧（22）
        operations-1.md
        shapes-1.md
      lambda-microvms/
        README.md                 # operation 一覧（24）
        operations-1.md
        shapes-1.md
      lambda-web/
        README.md                 # operation 一覧（20）
        operations-1.md           # operation の入力・出力・エラー・IAM アクション・boto3 / CLI 名
        shapes-1.md               # データ型・エラー型
    iam-actions/                  # 機械生成: Service Authorization Reference
      README.md
      lambda.md                   # lambda: プレフィックスのアクション・リソース型・condition key
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- operation の入力・出力・エラー → `references/api/lambda/README.md`・`references/api/lambda-web/README.md`・`lambda-core/README.md`・`lambda-microvms/README.md` から各 `operations-N.md` のアンカーへ。型の定義は同じモデルの `shapes-N.md`
- `DeleteResourcePolicy` / `GetResourcePolicy` / `PutResourcePolicy` は `lambda` と `lambda-web` の両方にある
- `ListTags` / `TagResource` / `UntagResource` は `lambda`・`lambda-web`・`lambda-microvms` の 3 モデルにあるため、必ずモデルを指定して引く
- IAM ポリシーに書くアクション名（`lambda:CreateWebFunction` 等）・リソース ARN・condition key → `references/iam-actions/lambda.md`
- `lambda-web` / `lambda-microvms` の `operations-1.md` の `Generated example (not in the official docs)` の要求行は、モデルの protocol と HTTP バインディング（method・URI）から組み立てたもので、値を含まない。`lambda-core` は要求行を持たず、モデルの `smithy.api#examples` を `Example from the model` として載せる
- `lambda` も `lambda-core` と同じく要求行を持たない（`Example from the model`）
- `InvokeAsync`（Deprecated）と `InvokeWithResponseStream` は AWS CLI v2 command reference に載らない（ページの `CLI: not listed`）
- `IAM actions` 行には `iam:PassRole` など `lambda:` 以外のプレフィックスが並ぶ operation がある（`lambda-core` の `CreateNetworkConnector` 等）
- `references/iam-actions/lambda.md` にはポリシー例（fenced code）が無い。`Snippet taken from <URL>` の行も無く、本ページにポリシー例は収録していない（3 モデルの `shapes-1.md` の `Snippet taken from` はモデルの shape 定義の引用で、ポリシー例ではない）
- `not listed` は、Service Authorization Reference がこの operation に対応する IAM アクションを確かめられる形で記載していないことを示す（「API operations defined by」節の項目が、アクション表のリンクから別 API の同名 operation のものと分かった場合を含む。理由は各ページの Notes）

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| Lambda Web Functions の API 一覧から operation（CreateWebFunction・GetWebFunctionEndpoint 等）を探したい | api | [references/api/README.md](references/api/README.md) |
| `lambda-web` の operation の入力・出力・エラー・HTTP バインディングを知りたい | api (lambda-web) | [references/api/lambda-web/README.md](references/api/lambda-web/README.md) |
| `lambda-core` の operation（CreateRuntime・CreateNetworkConnector 等）の入力・出力・エラーを知りたい | api (lambda-core) | [references/api/lambda-core/README.md](references/api/lambda-core/README.md) |
| `lambda-microvms` の operation（RunMicrovm・CreateMicrovmAuthToken 等）の入力・出力・エラーを知りたい | api (lambda-microvms) | [references/api/lambda-microvms/README.md](references/api/lambda-microvms/README.md) |
| `lambda-core` / `lambda-microvms` のデータ型やエラー型を知りたい | api (lambda-core / lambda-microvms) | [references/api/lambda-core/README.md](references/api/lambda-core/README.md)・[references/api/lambda-microvms/README.md](references/api/lambda-microvms/README.md) |
| `lambda` の operation（CreateFunction・Invoke・UpdateFunctionCode 等）とデータ型を知りたい | api (lambda) | [references/api/lambda/README.md](references/api/lambda/README.md) |
| operation の boto3 メソッド名・AWS CLI コマンド名を知りたい | api (各モデル) | 各モデルの README（lambda / lambda-web / lambda-core / lambda-microvms） |
| `lambda-web` のデータ型やエラー型を知りたい | api (lambda-web) | [references/api/lambda-web/README.md](references/api/lambda-web/README.md) |
| ポリシーに書く `lambda:*` アクションのアクセスレベル・リソース型・ARN を知りたい | iam-actions | [references/iam-actions/README.md](references/iam-actions/README.md) |
| Lambda で使える condition key とその型を知りたい | iam-actions | [references/iam-actions/README.md](references/iam-actions/README.md) |
| operation に必要な IAM アクションを知りたい | iam-actions | [references/iam-actions/README.md](references/iam-actions/README.md) |

`samples/` と `scripts/` は本スキルに無い。

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`lambda-web` は `models/lambda-web/service/2025-03-07/lambda-web-2025-03-07.json`、`lambda-core` は `models/lambda-core/service/2026-04-30/lambda-core-2026-04-30.json`、`lambda-microvms` は `models/lambda-microvms/service/2025-09-09/lambda-microvms-2025-09-09.json`
- `lambda` の API: `models/lambda/service/2015-03-31/lambda-2015-03-31.json`（同 commit、Apache-2.0）
- IAM アクション・リソース型・condition key・operation と IAM アクションの対応: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の `service-2.json` から、botocore の `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の `lambda` / `lambda-web` / `lambda-core` / `lambda-microvms` ページに載るコマンドのみ

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/iam-actions/` と、`references/api/` ページの「IAM actions」行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（ポリシー例）は MIT-0。現時点の収録ページにポリシー例は無い
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、トピック単位のページへの再構成、短縮、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。安全性・正しさのために変えたコードは直前に `Adapted (not in the official docs): ...` の行を置く。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
