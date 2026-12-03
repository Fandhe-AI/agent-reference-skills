---
name: aws-cloudformation
description: >
  AWS (Amazon Web Services) の AWS CloudFormation / AWS Cloud Control API (cloudformation / cloudcontrol)。IaC (Infrastructure as Code) のテンプレート・スタック、CreateStack・CreateChangeSet・DescribeStacks・DeleteStack・UpdateStack・ListStacks・ValidateTemplate・CreateResource・GetResource・UpdateResource・ListResources・GetResourceRequestStatus の operation・データ型・IAM アクション、cloudformation: リソース型・condition key、boto3・AWS CLI 名。
user-invocable: false
---

# aws-cloudformation

AWS (Amazon Web Services) の AWS CloudFormation 系スキル。**現時点で収録しているのは Cloud Control API と CloudFormation の operation・データ型、`cloudformation:` の IAM アクション表、ガイド第 1〜4 部のみ**。

- 収録済み: Cloud Control API (`cloudcontrol`) の 8 operation とデータ型・エラー型、boto3 メソッド名・AWS CLI コマンド名。`IAM actions` 行は `not listed`（IAM は `references/iam-actions/cloudformation.md`）
- 収録済み: CloudFormation (`cloudformation`、protocol `awsQuery`、version `2010-05-15`) の 92 operation とデータ型・エラー型
- 収録済み: `cloudformation:` の IAM アクション 104 件・リソース型 8 件・condition key 13 件と対応表
- 収録済み: User Guide のガイド系カテゴリ（マッピング表参照）。残りは今後追加

参照本文は英語（Smithy モデル・Service Authorization Reference からの生成物と User Guide twin の転記）。

## ディレクトリ構成

```text
skills/aws-cloudformation/
  SKILL.md
  LICENSE.md                      # ライセンス・帰属表示
  references/
    api/                          # 機械生成: api-models-aws の Smithy モデル
      README.md
      cloudcontrol/
        README.md                 # operation 一覧とデータ型
        operations-1.md           # operation
        shapes-1.md               # データ型・エラー型
      cloudformation/
        README.md
        operations-1.md           # operation（前半）
        operations-2.md           # operation（後半）
        shapes-1.md               # データ型・エラー型（1/2）
        shapes-2.md               # データ型・エラー型（2/2）
    overview/                     # ガイド: 概要・クォータ等（README + 12 ページ）
    getting-started/              # ガイド: 仕組み・書式・正規表現・最初のスタック（README + 4 ページ）
    template-sections/            # ガイド: テンプレートの各セクション（README + 12 ページ）
    cloudformation-validate/      # ガイド: 検証ツール（README + 5 ページ）
    iac-generator/                # ガイド: IaC generator（README + 7 ページ）
    get-values-stored-in-other-services/  # ガイド: dynamic references（README + 4 ページ）
    get-aws-values/               # ガイド: pseudo parameters・exports・パラメータ型（README + 3 ページ）
    walkthroughs/                 # ガイド: cross-stack・EC2 ブートストラップ・更新・Auto Scaling・VPC peering・blue/green（README + 9 ページ）
    iam-actions/                  # 機械生成: Service Authorization Reference
      README.md
      cloudformation.md           # アクション・リソース型・condition key・対応表
```

## 探索手順

タスクからカテゴリを引き、README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- operation の入力・出力・エラー → `references/api/<cloudcontrol|cloudformation>/README.md` から `operations-*.md`、型は `shapes-*.md`
- `cloudcontrol` ページの `Generated example` はモデルから組んだ要求行。`cloudformation` ページはモデルの `smithy.api#examples` を一部に載せる
- `IAM actions` 行は Service Authorization Reference の対応表由来（`iam:CreateServiceLinkedRole` のように他プレフィックスもある）。`Also named in the description` は説明文のみが挙げる権限
- ガイド: 短いページは統合済み（統合先 Notes に 2 本目の `- Source:`）。コードの無いページの fence は関連ページから借りたもので、`Snippet taken from` と Notes に出典を書く。Guard のインストールは `Adapted`（download → inspect → run）。SSH ingress（`get-aws-values/cloudformation-supplied-parameter-types.md`・`walkthroughs/` 4 ページ）と SSHLocation の既定値削除・SG の `!GetAtt` 化も `Adapted`。`walkthroughs/` の統合先は `walkthrough-crossstackref`・`about-blue-green-deployments`。版は取得 2026-12-02、Document history 最新 2026-11-29
- IAM アクション・リソース型・condition key → `references/iam-actions/cloudformation.md`

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| CloudFormation とは・ベストプラクティス・クォータ・トラブルシューティング（AWS assistant 含む）を知りたい | overview | [references/overview/README.md](references/overview/README.md) |
| スタック・StackSets・Git sync・registry・EventBridge 連携・セキュリティの概要を知りたい | overview | [references/overview/README.md](references/overview/README.md) |
| 仕組み・テンプレートの書式（YAML / JSON）・正規表現・最初のスタック作成を知りたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| テンプレートのセクション（Resources・Parameters・Outputs・Mappings・Metadata・Rules・Conditions・Transform・`AWS::CloudFormation::Interface` 等）を書きたい | template-sections | [references/template-sections/README.md](references/template-sections/README.md) |
| テンプレートを検証したい（cfn-lint・Guard・cloudformation-validate・Language Server・template studio） | cloudformation-validate | [references/cloudformation-validate/README.md](references/cloudformation-validate/README.md) |
| IaC generator でスキャンしてテンプレート化・write-only property を解決したい | iac-generator | [references/iac-generator/README.md](references/iac-generator/README.md) |
| SSM Parameter Store・Secrets Manager の値を dynamic references で参照したい | get-values-stored-in-other-services | [references/get-values-stored-in-other-services/README.md](references/get-values-stored-in-other-services/README.md) |
| pseudo parameters・stack exports・`AWS::EC2::*::Id` / SSM のパラメータ型を使いたい | get-aws-values | [references/get-aws-values/README.md](references/get-aws-values/README.md) |
| cross-stack 参照・cfn-init 配置・スタック更新・Auto Scaling + ALB・VPC peering・ECS blue/green の手順例を見たい | walkthroughs | [references/walkthroughs/README.md](references/walkthroughs/README.md) |
| 収録済みのモデルから目的のものを探したい | api | [references/api/README.md](references/api/README.md) |
| Cloud Control API の operation（CreateResource・GetResource・UpdateResource・DeleteResource・ListResources・GetResourceRequestStatus 等）とデータ型 | api (cloudcontrol) | [references/api/cloudcontrol/README.md](references/api/cloudcontrol/README.md) |
| CloudFormation の operation（スタック・change set・StackSet・drift・registry・UpdateStack・ListStacks・ValidateTemplate 等）とデータ型 | api (cloudformation) | [references/api/cloudformation/README.md](references/api/cloudformation/README.md) |
| operation の boto3 メソッド名（client `cloudcontrol` / `cloudformation`）・AWS CLI コマンド名 | api | 上記 2 つの README |
| cloudformation: アクションのアクセスレベル・リソース型・ARN・condition key、operation に要る IAM アクション | iam-actions | [references/iam-actions/README.md](references/iam-actions/README.md) |

`samples/` と `scripts/` は本スキルに無い。

## 他スキルとの使い分け

- CDK でテンプレートを合成する側は `aws-cdk`。Google Cloud の IaC は `gcp-iac`。CDK for Terraform は対象外
- AWS CLI は `aws-cli`、IAM は `aws-iam`、コンテナは `docker`

## 出典・ライセンス・改変

出典（各ページの `source:` と Notes の `- Source:` 行に取得日・pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。Cloud Control は `models/cloudcontrol/service/2021-09-30/cloudcontrol-2021-09-30.json`、CloudFormation は `models/cloudformation/service/2010-05-15/cloudformation-2010-05-15.json`
- operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）。`cloudcontrol` の operation ページは `not listed`。`references/iam-actions/` の表は `list_cloudcontrol.html` と `list_cloudformation.html` の 2 節を併合したもの
- 手書きガイド: AWS CloudFormation User Guide（`https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/`）の Markdown twin、取得 2026-12-02（CC BY-SA 4.0、コードは MIT-0）
- ポリシー例: CloudFormation User Guide（`https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/control-access-with-iam.html`、取得 2026-12-01、コードは MIT-0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の `cloudcontrol/2021-09-30/service-2.json` と `cloudformation/2010-05-15/service-2.json` から、botocore の `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の `cloudcontrol`・`cloudformation` ページに載るコマンドのみ
- データ型ページの訂正（`Corrected from the official docs`）と食い違いの記録（`Source inconsistency`）: AWS CloudFormation API Reference（`https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/`、取得 2026-12-02、CC BY-SA 4.0）を引用

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/api/` の「IAM actions」行、`references/iam-actions/`、ガイド系カテゴリ（`api/`・`iam-actions/` 以外）、データ型ページの Notes の引用）は CC BY-SA 4.0。改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（ポリシー例、ガイドのコード例）は MIT-0（`iam-actions/cloudformation.md` とガイド系カテゴリに収録）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、トピック単位のページへの再構成、短いページの統合、`Snippet taken from` による転記、callout の GitHub alert 化、画像・リンク一覧の省略、短縮、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。安全性・正しさのために変えたコードは直前に `Adapted (not in the official docs): ...` の行を置く。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
