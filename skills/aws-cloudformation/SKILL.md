---
name: aws-cloudformation
description: >
  AWS (Amazon Web Services) の AWS CloudFormation / AWS Cloud Control API (cloudformation / cloudcontrol)。IaC (Infrastructure as Code) のテンプレート・スタック、CreateStack・CreateChangeSet・DescribeStacks・DeleteStack・UpdateStack・ListStacks・ValidateTemplate・CreateResource・GetResource・UpdateResource・ListResources・GetResourceRequestStatus の operation・データ型・IAM アクション、cloudformation: リソース型・condition key、boto3・AWS CLI 名。
user-invocable: false
---

# aws-cloudformation

AWS (Amazon Web Services) の AWS CloudFormation 系スキル。**現時点で収録しているのは Cloud Control API と CloudFormation の operation・データ型、`cloudformation:` の IAM アクション表、ガイド第 1〜24 部のみ**。

- 収録済み: Cloud Control API (`cloudcontrol`) の 8 operation とデータ型・エラー型、boto3 メソッド名・AWS CLI コマンド名
- 収録済み: CloudFormation (`cloudformation`、protocol `awsQuery`、version `2010-05-15`) の 95 operation とデータ型・エラー型
- 収録済み: `cloudformation:` の IAM アクション 107 件・リソース型 8 件・condition key 13 件

参照本文は英語。

## ディレクトリ構成

```text
skills/aws-cloudformation/
  SKILL.md
  LICENSE.md                      # ライセンス・帰属表示
  references/
    api/                          # 機械生成: Smithy モデル
    overview/                     # 概要・クォータ等（README + 12 ページ）
    getting-started/              # 仕組み・書式・最初のスタック（README + 4 ページ）
    template-sections/            # テンプレートの各セクション（README + 12 ページ）
    template-reference/           # 組み込み関数・transforms・helper scripts・resource specification（README + 37 ページ）
    cloudformation-validate/      # 検証ツール（README + 5 ページ）
    iac-generator/                # IaC generator（README + 7 ページ）
    get-values-stored-in-other-services/  # dynamic references（README + 4 ページ）
    get-aws-values/               # pseudo parameters 等（README + 3 ページ）
    walkthroughs/                 # 手順例（README + 9 ページ）
    template-snippets/            # スニペット（README + 29 ページ）
    windows-based-stacks/         # Windows スタック（README + 2 ページ）
    use-cloudformation-supplied-resource/  # custom resources・macros 等（README + 12 ページ）
    create-reusable-resource-configurations/  # modules（README + 5 ページ）
    creating-and-managing-stacks/  # スタック作成・更新・削除（README + 50 ページ）
    managing-stacks-with-stacksets/  # StackSets（README + 21 ページ）
    syncing-stacks-with-git-source-code/  # Git sync（README + 5 ページ）
    managing-extensions-with-the/  # registry の拡張（README + 13 ページ）
    continuous-delivery/          # CodePipeline（README + 4 ページ）
    security/                     # 保護・IAM・CloudTrail（README + 11 ページ）
    monitoring-with-eventbridge/  # EventBridge（README + 10 ページ）
    cloud-control/                # Cloud Control API ユーザーガイド（README + 16 ページ）
    hooks/                        # CloudFormation Hooks（README + 42 ページ）
    extensions/                   # CloudFormation CLI（CFN-CLI）による拡張開発（README + 28 ページ）
    iam-actions/                  # 機械生成: Service Authorization Reference
```

## 探索手順

1. マッピング表でカテゴリを探す
2. そのカテゴリの README.md で目的のページを特定する
3. 該当ページを Read する

補足:

- operation の入力・出力・エラー → `references/api/<cloudcontrol|cloudformation>/README.md` から `operations-*.md`、型は `shapes-*.md`
- `cloudcontrol` の `Generated example` はモデルから組んだ要求行
- `IAM actions` 行は Service Authorization Reference 由来
- ガイド: 短いページは統合済み（統合先 Notes に 2 本目の `- Source:`）。コード無しページは関連ページの fence を借用（`Snippet taken from`）。`aws-core` plugin の `aws-cloudformation` skill とは別物

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| CloudFormation とは・ベストプラクティス・クォータ・トラブルシューティング・各機能の概要を知りたい | overview | [references/overview/README.md](references/overview/README.md) |
| 仕組み・テンプレートの書式（YAML / JSON）・正規表現・最初のスタック作成を知りたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| テンプレートのセクション（Resources・Parameters・Outputs・Mappings・Metadata・Rules・Conditions・Transform 等）を書きたい | template-sections | [references/template-sections/README.md](references/template-sections/README.md) |
| 組み込み関数（Fn::GetAtt・Fn::Join・Fn::FindInMap・Fn::ForEach・Fn::If 等の condition functions・Fn::GetStackOutput・Fn::ImportValue・Fn::Sub・Ref・Fn::Select・Fn::Split・Fn::Transform・rule functions 等）、transforms（AWS::Serverless・AWS::Include・AWS::LanguageExtensions・AWS::SecretsManager・AWS::CodeDeployBlueGreen・AWS::ServiceCatalog）、helper scripts（cfn-init・cfn-signal・cfn-get-metadata・cfn-hup）、resource specification / resource provider schemas を使いたい | template-reference | [references/template-reference/README.md](references/template-reference/README.md) |
| テンプレートを検証したい（cfn-lint・Guard・Language Server・template studio） | cloudformation-validate | [references/cloudformation-validate/README.md](references/cloudformation-validate/README.md) |
| IaC generator でスキャンしてテンプレート化したい | iac-generator | [references/iac-generator/README.md](references/iac-generator/README.md) |
| SSM Parameter Store・Secrets Manager の値を dynamic references で参照したい | get-values-stored-in-other-services | [references/get-values-stored-in-other-services/README.md](references/get-values-stored-in-other-services/README.md) |
| pseudo parameters・stack exports・パラメータ型を使いたい | get-aws-values | [references/get-aws-values/README.md](references/get-aws-values/README.md) |
| cross-stack 参照・cfn-init・スタック更新・Auto Scaling・ECS blue/green の手順例を見たい | walkthroughs | [references/walkthroughs/README.md](references/walkthroughs/README.md) |
| テンプレートのスニペット例（EC2・VPC・ECS・RDS・S3・IAM・Lambda・ELB・Route 53・SNS・SQS 等）を見たい | template-snippets | [references/template-snippets/README.md](references/template-snippets/README.md) |
| スタックの作成・更新・削除、change set、デプロイ前検証、スタックイベント、drift、import、refactoring、stack alias（SetAlias / RemoveAlias）、rollback trigger | creating-and-managing-stacks | [references/creating-and-managing-stacks/README.md](references/creating-and-managing-stacks/README.md) |
| StackSets（権限・trusted access・delegated administrator・custom execution role・stack instances・drift・import） | managing-stacks-with-stacksets | [references/managing-stacks-with-stacksets/README.md](references/managing-stacks-with-stacksets/README.md) |
| operation の boto3 メソッド名・AWS CLI コマンド名を探したい | api | [references/api/README.md](references/api/README.md) |
| Cloud Control API の operation（CreateResource・GetResource 等）とデータ型 | api (cloudcontrol) | [references/api/cloudcontrol/README.md](references/api/cloudcontrol/README.md) |
| CloudFormation の operation（スタック・change set・StackSet・drift・registry 等）とデータ型 | api (cloudformation) | [references/api/cloudformation/README.md](references/api/cloudformation/README.md) |
| Windows ベースのスタック（cfn-init / UserData のブートストラップ・Windows 用リソース型）を作りたい | windows-based-stacks | [references/windows-based-stacks/README.md](references/windows-based-stacks/README.md) |
| custom resources（SNS / Lambda・cfn-response・request / response）・macros・nested stacks・wait conditions を使いたい | use-cloudformation-supplied-resource | [references/use-cloudformation-supplied-resource/README.md](references/use-cloudformation-supplied-resource/README.md) |
| modules（private registry・module parameters・バージョン）で再利用可能なリソース設定を使いたい | create-reusable-resource-configurations | [references/create-reusable-resource-configurations/README.md](references/create-reusable-resource-configurations/README.md) |
| Git sync（前提・作成・PR コメント・ステータス）でスタックを同期したい | syncing-stacks-with-git-source-code | [references/syncing-stacks-with-git-source-code/README.md](references/syncing-stacks-with-git-source-code/README.md) |
| registry の public / private 拡張（有効化・登録・設定・deregister・組織内共有（type policy））を扱いたい | managing-extensions-with-the | [references/managing-extensions-with-the/README.md](references/managing-extensions-with-the/README.md) |
| CodePipeline で継続的デリバリーしたい（walkthrough・設定プロパティ・artifacts・parameter override） | continuous-delivery | [references/continuous-delivery/README.md](references/continuous-delivery/README.md) |
| termination protection・stack policy・IAM（identity-based policy・managed policy・service role・confused deputy・FAS）・CloudTrail・PrivateLink を扱いたい | security | [references/security/README.md](references/security/README.md) |
| event pattern・event detail（stack / resource / drift / StackSet / Git sync）を扱いたい | monitoring-with-eventbridge | [references/monitoring-with-eventbridge/README.md](references/monitoring-with-eventbridge/README.md) |
| Cloud Control API のガイド（概要・始め方・resource type・対応リソース型・create / update / delete-resource・ProgressEvent・patch document・list-resources・get-resource・list-resource-requests / get-resource-request-status / cancel-resource-request・primary identifier・IAM / アカウント範囲・PrivateLink・CloudFormation Hooks）を知りたい | cloud-control | [references/cloud-control/README.md](references/cloud-control/README.md) |
| CloudFormation Hooks（概要・concepts・有効化 / 無効化・invocation 結果・AWS Control Tower proactive controls・data protection and business continuity controls・Guard Hooks・Lambda Hooks・custom Hooks の前提・init・modeling・register / test / update / deregister・公開と contract test の入力・schema・configuration schema・stack / target filter・wildcard・IAM 権限・KMS key policy）を知りたい | hooks | [references/hooks/README.md](references/hooks/README.md) |
| CFN-CLI で resource type・module を開発・テスト・登録・公開したい（CFN-CLI の install・Lambda runtime 更新・resource type schema・modeling パターン・false drift・handler contract・contract tests・handler error codes・ProgressEvent・stabilization・walkthrough・troubleshooting・StackSets での複数 Region 公開・cfn init / generate / validate / invoke / test / submit） | extensions | [references/extensions/README.md](references/extensions/README.md) |
| cloudformation: アクションのアクセスレベル・リソース型・condition key、operation に要る IAM アクション | iam-actions | [references/iam-actions/README.md](references/iam-actions/README.md) |

## 他スキルとの使い分け

- CDK は `aws-cdk`。Google Cloud の IaC は `gcp-iac`。CDK for Terraform は対象外
- AWS CLI は `aws-cli`、IAM は `aws-iam`、コンテナは `docker`

## 出典・ライセンス・改変

出典（各ページの `source:` と Notes の `- Source:` 行に取得日・pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `b62fee37db08daa9e8155b8217b59c755bf40ea0` または `5f67801665323ce243c208079783ed895324e99a`（ページごと）（Apache-2.0）。Cloud Control は `models/cloudcontrol/service/2021-09-30/cloudcontrol-2021-09-30.json`、CloudFormation は `models/cloudformation/service/2010-05-15/cloudformation-2010-05-15.json`
- operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`）の Markdown twin `full.md`、取得 2026-12-01 または 2026-12-23（ページごと）（CC BY-SA 4.0）。`cloudcontrol` の operation ページは `not listed`。`references/iam-actions/` の表は `list_cloudcontrol.html` と `list_cloudformation.html` の 2 節を併合したもの
- 手書きガイド: AWS CloudFormation User Guide（`https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/`）の Markdown twin、取得 2026-12-02（一部のページは 2026-12-23 または 2026-12-24、各ページの Source 行を参照。CC BY-SA 4.0、コードは MIT-0）
- 手書きガイド: AWS CloudFormation Template Reference Guide（`https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/`）の Markdown twin、取得 2026-12-02（`intrinsic-function-reference-getavailabilityzones.md` は 2026-12-24。CC BY-SA 4.0、コードは MIT-0）
- 手書きガイド: Cloud Control API User Guide（`https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/`）の Markdown twin、取得 2026-12-02（CC BY-SA 4.0、コードは MIT-0）
- 手書きガイド: AWS CloudFormation Hooks User Guide（`https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/`）の Markdown twin、取得 2026-12-02 または 2026-12-24（ページごと）（CC BY-SA 4.0、コードは MIT-0）
- 手書きガイド: CloudFormation Command Line Interface (CLI) User Guide（`https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/`）の Markdown twin、取得 2026-12-02（`resource-type-test.md` は 2026-12-24。CC BY-SA 4.0、コードは MIT-0）
- ポリシー例: CloudFormation User Guide の `control-access-with-iam.html`（取得 2026-12-01、コードは MIT-0）
- boto3 メソッド名: `boto/botocore` 1.44.15 または 1.45.7（版はページごと。Apache-2.0）の `cloudcontrol/2021-09-30/service-2.json` と `cloudformation/2010-05-15/service-2.json` から、botocore の `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）または 2.44.7（取得 2026-12-23。ページごと）の `cloudcontrol`・`cloudformation` ページ
- 訂正（`Corrected from the official docs`）と食い違い（`Source inconsistency`）の根拠: AWS CloudFormation API Reference（`https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/`、取得 2026-12-02・2026-12-03・2026-12-04・2026-12-17、CC BY-SA 4.0）
- 最新版との照合: 2026-12-26 に `aws/api-models-aws` の commit `2db75858fb10` の tree と手書きガイドの現行 `.md` twin・`llms.txt` を照合し、反映すべき差分なし（ガイドは twin の追加行の確認が中心で、Template Reference の `llms.txt` は未確認。消えた hooks 5 ページは 404 のまま。ページの版表記・pin は取得元のまま）

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/api/` の「IAM actions」行、`references/iam-actions/`、ガイド系カテゴリ（`api/`・`iam-actions/` 以外）、データ型ページの Notes の引用）は CC BY-SA 4.0。改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（ポリシー例、ガイドのコード例）は MIT-0（`iam-actions/cloudformation.md` とガイド系カテゴリに収録）
- `references/api/` と boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md`）

改変内容: 抜粋、ページへの再構成、短いページの統合、`Snippet taken from` による転記、callout の GitHub alert 化、画像・リンク一覧の省略、短縮、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。安全性・正しさのために変えたコードは直前に `Adapted (not in the official docs): ...` の行を置く。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
