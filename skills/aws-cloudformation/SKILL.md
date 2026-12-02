---
name: aws-cloudformation
description: >
  AWS (Amazon Web Services) の AWS CloudFormation / AWS Cloud Control API (cloudformation / cloudcontrol)。CreateStack・CreateChangeSet・DescribeStacks・DeleteStack、CreateResource・GetResource・UpdateResource・ListResources・GetResourceRequestStatus 等 UpdateStack・ListStacks・ValidateTemplate の operation 表・データ型・IAM アクション対応、cloudformation: リソース型・condition key、IaC (Infrastructure as Code)、boto3 名・AWS CLI 名。
user-invocable: false
---

# aws-cloudformation

AWS (Amazon Web Services) の AWS CloudFormation 系スキル。**現時点で収録しているのは Cloud Control API と CloudFormation の operation・データ型と、`cloudformation:` プレフィックスの IAM アクション表のみ**（ガイドは未収録）。

- 収録済み: Cloud Control API (`cloudcontrol` モデル) の 8 operation と、データ型・エラー型（`operations-1.md`・`shapes-1.md`、Smithy モデル由来）、各 operation の boto3 メソッド名・AWS CLI コマンド名。operation ページの `IAM actions` 行は `not listed`。Cloud Control の operation に要る IAM アクション（`cloudformation:` プレフィックス）は `references/iam-actions/cloudformation.md` の operation 対応表を見る
- 収録済み: CloudFormation (`cloudformation` モデル、sdkId `CloudFormation`、protocol `awsQuery`、service version `2010-05-15`) の 92 operation（`operations-1.md`・`operations-2.md`）と、データ型・エラー型（`shapes-1.md`・`shapes-2.md`）。各 operation の IAM アクションは Service Authorization Reference の対応表から引いている
- 収録済み: `cloudformation:` プレフィックスの IAM アクション 104 件、リソース型 8 件、condition key 13 件と、operation に要る IAM アクションの対応表（`references/iam-actions/cloudformation.md`、Cloud Control も含む）
- 未収録（今後追加）: CloudFormation のガイド（テンプレート・スタック等）
- `aws-services-index`（AWS サービス名 → 担当スキルの逆引き）を別スキルとして追加予定

参照本文は英語（Smithy モデルおよび Service Authorization Reference からの生成物）。

## ディレクトリ構成

```text
skills/aws-cloudformation/
  SKILL.md
  LICENSE.md                      # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0 / Apache-2.0）
  references/
    api/                          # 機械生成: api-models-aws の Smithy モデル
      README.md
      cloudcontrol/
        README.md                 # operation 一覧とデータ型
        operations-1.md           # operation の入力・出力・エラー・IAM アクション・boto3 / CLI 名
        shapes-1.md               # データ型・エラー型
      cloudformation/
        README.md                 # operation 一覧とデータ型
        operations-1.md           # operation の入力・出力・エラー・IAM アクション・boto3 / CLI 名（前半）
        operations-2.md           # 同（後半）
        shapes-1.md               # データ型・エラー型（part 1/2）
        shapes-2.md               # データ型・エラー型（part 2/2）
    iam-actions/                  # 機械生成: Service Authorization Reference
      README.md
      cloudformation.md           # cloudformation: アクション・リソース型・condition key・operation 対応表
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- Cloud Control の operation の入力・出力・エラー → `references/api/cloudcontrol/README.md` から `operations-1.md` のアンカーへ。型の定義は `shapes-1.md`
- CloudFormation の operation の入力・出力・エラー → `references/api/cloudformation/README.md` から `operations-1.md` / `operations-2.md` のアンカーへ。型は `shapes-1.md` / `shapes-2.md`
- `cloudcontrol` ページ内の `Generated example (not in the official docs)` の要求行は、モデルの protocol（`awsJson1_0`）と `X-Amz-Target` から組み立てたもので、値と本文を含まない。`cloudformation` ページはこの要求行を持たず、モデルの `smithy.api#examples` を `Example from the model` として一部の operation に載せる
- `IAM actions` 行は Service Authorization Reference の対応表由来。`cloudcontrol` の operation ページは全 operation が `not listed`。`cloudformation` は対応表から引いたアクションが載り、`iam:CreateServiceLinkedRole` のように `cloudformation:` 以外のプレフィックスを含む operation がある。`Also named in the description` は説明文が挙げるが対応表には無い権限
- IAM ポリシーに書くアクション・リソース型（`stack` / `stackset` / `changeset` / `type` 等）・condition key（例: `cloudformation:TemplateUrl`）→ `references/iam-actions/cloudformation.md`。Cloud Control の operation に要るアクションもこのページの operation 対応表にある。`Snippet taken from` はポリシー例の借用元（CloudFormation User Guide）

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| 収録済みのモデル（Cloud Control API・CloudFormation）から目的のものを探したい | api | [references/api/README.md](references/api/README.md) |
| CreateResource / GetResource / UpdateResource / DeleteResource の入力・出力・エラーを知りたい | api (cloudcontrol) | [references/api/cloudcontrol/README.md](references/api/cloudcontrol/README.md) |
| ListResources / ListResourceRequests / GetResourceRequestStatus / CancelResourceRequest の入力・出力・エラーを知りたい | api (cloudcontrol) | [references/api/cloudcontrol/README.md](references/api/cloudcontrol/README.md) |
| operation の boto3 メソッド名（client `cloudcontrol` / `cloudformation`）・AWS CLI コマンド名を知りたい | api (cloudcontrol / cloudformation) | [references/api/cloudcontrol/README.md](references/api/cloudcontrol/README.md)、[references/api/cloudformation/README.md](references/api/cloudformation/README.md) |
| スタックの作成・削除・取得（CreateStack・DeleteStack・DescribeStacks・CancelUpdateStack・ContinueUpdateRollback）の入力・出力・エラーを知りたい | api (cloudformation) | [references/api/cloudformation/README.md](references/api/cloudformation/README.md) |
| change set（CreateChangeSet・DescribeChangeSet・ExecuteChangeSet・DeleteChangeSet・ListChangeSets）の入力・出力・エラーを知りたい | api (cloudformation) | [references/api/cloudformation/README.md](references/api/cloudformation/README.md) |
| StackSet・stack instance（CreateStackSet・CreateStackInstances・DescribeStackSet・ImportStacksToStackSet）の入力・出力・エラーを知りたい | api (cloudformation) | [references/api/cloudformation/README.md](references/api/cloudformation/README.md) |
| drift 検出・generated template・registry の extension（DetectStackDrift・CreateGeneratedTemplate・ActivateType・DescribeType）の入力・出力・エラーを知りたい | api (cloudformation) | [references/api/cloudformation/README.md](references/api/cloudformation/README.md) |
| Cloud Control API のデータ型（構造体・列挙型・エラー型）を知りたい | api (cloudcontrol) | [references/api/cloudcontrol/README.md](references/api/cloudcontrol/README.md) |
| スタックの更新・一覧・テンプレート検証・シグナル（UpdateStack・ListStacks・ValidateTemplate・SignalResource）、StackSet 一覧（ListStackSets）、拡張の登録（RegisterType）の入力・出力・エラーを知りたい | api (cloudformation) | [references/api/cloudformation/README.md](references/api/cloudformation/README.md) |
| cloudformation: アクションのアクセスレベル・リソース型・ARN・condition key、operation に要る IAM アクションを知りたい | iam-actions | [references/iam-actions/README.md](references/iam-actions/README.md) |
| CloudFormation のデータ型（構造体・列挙型・エラー型）を知りたい | api (cloudformation) | [references/api/cloudformation/README.md](references/api/cloudformation/README.md) |

`samples/` と `scripts/` は本スキルに無い。

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。Cloud Control は `models/cloudcontrol/service/2021-09-30/cloudcontrol-2021-09-30.json`、CloudFormation は `models/cloudformation/service/2010-05-15/cloudformation-2010-05-15.json`
- operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）。`cloudcontrol` の operation ページは `not listed`。`cloudformation` は `list_cloudformation.html` の節の IAM action を使う。IAM アクション・リソース型・condition key の表（`references/iam-actions/`）は `list_cloudcontrol.html` と `list_cloudformation.html` の 2 節を併合したもの
- ポリシー例: CloudFormation User Guide（`https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/control-access-with-iam.html`、取得 2026-12-01、コードは MIT-0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の `cloudcontrol/2021-09-30/service-2.json` と `cloudformation/2010-05-15/service-2.json` から、botocore の `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の `cloudcontrol`・`cloudformation` ページに載るコマンドのみ
- CloudFormation データ型ページの訂正（`Corrected from the official docs`）と食い違いの記録（`Source inconsistency`）: AWS CloudFormation API Reference（`https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/`、取得 2026-12-02、CC BY-SA 4.0）を引用

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/api/` ページの「IAM actions」行、`references/iam-actions/`、データ型ページの Notes の引用）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（ポリシー例）は MIT-0（`references/iam-actions/cloudformation.md` に収録）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、トピック単位のページへの再構成、短縮、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。安全性・正しさのために変えたコードは直前に `Adapted (not in the official docs): ...` の行を置く。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
