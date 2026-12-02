---
name: aws-cdk
description: >
  AWS (Amazon Web Services) の AWS CDK (Cloud Development Kit) v2。aws-cdk-lib・construct(Mixins・Facades)・App・Stack・Stage・環境、CDK CLI(cdk init/synth/deploy/bootstrap/--hotswap/cdk.json)、CDK Toolkit Library。入門(Lambda・複数 stack・Fargate)・TS/JS/Python/Go。v1→v2移行・トラブルシューティング(NoSuchBucket/removalPolicy)・OpenPGP鍵・versioning・安定性・telemetry。CloudFormation テンプレートは aws-cloudformation、Google Cloud IaC は gcp-iac とは別。
user-invocable: false
---

# aws-cdk

AWS (Amazon Web Services) の AWS CDK (Cloud Development Kit) v2 の Developer Guide を収録するスキル。**現時点で収録しているのは手書きガイドの第 1〜5 部（overview・getting-started・core-concepts・developing-cdk-applications の 4 カテゴリ 60 ページ）**。

- 収録済み: overview（概要・CLI・Toolkit Library・セキュリティ・versioning・v1 → v2 移行・トラブルシューティング・OpenPGP 鍵・Agent Skill）、getting-started（前提条件・言語別ガイド・サンプル・動画）、core-concepts（言語・ライブラリ・app・stack・stage・construct・環境・bootstrap・resource・token・permissions・context・aspects ほか）
- 収録済み: developing-cdk-applications（環境設定、escape hatch と raw override、L2 の IAM grant、synthesis 時の template validation、Blueprints（property injection）、テスト、環境変数・CfnParameter・CfnInclude・SSM・Secrets Manager・CloudWatch alarm・context・Public Registry の各 how-to、best practices）
- 未収録（今後追加）: 残りのガイドの unit（deploy の設定・CDK Pipelines など）と AWS Construct Library のモジュール README。Java・C# の言語別ガイドは言語方針により収録しない
- 公式の短いページ 5 件は関連ページの `###` の節に統合してある（`reference` は `home.md`、`tools` は `toolkit-library.md`、`cdktelemetry` は `versioning.md`、`how-tos` は `getting-started/serverless-example.md`、`common-tasks` は `developing-cdk-applications/get-env-var.md`）。統合した URL は統合先の `## Notes` の `- Source:` 行にある

参照本文は英語（docs.aws.amazon.com の Markdown twin の転記）。

## ディレクトリ構成

```text
skills/aws-cdk/
  SKILL.md
  LICENSE.md                                  # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0 / Apache-2.0）
  references/
    overview/                                 # CDK の概要・CLI・deploy・移行・トラブルシューティング・セキュリティ・versioning
    getting-started/                          # 前提条件・最初の CDK app・言語別ガイド・サーバーレス / 複数 stack / Fargate のサンプル
    core-concepts/                            # 言語・ライブラリ・project・app・stack・stage・construct・環境・bootstrap・resource・識別子・token・tags・assets・permissions・context・feature flags・aspects
    developing-cdk-applications/              # 環境設定・escape hatch・IAM grant・validation・Blueprints・テスト・how-to（CfnParameter / CfnInclude / SSM / Secrets Manager / alarm / context）・best practices
```

カテゴリに `README.md`（索引表）がある。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- 言語は JavaScript / TypeScript、Python、Rust、AWS CLI / シェルのみ収録。Java・C#・Go のコードは省いてあり（Go は `work-with-cdk-go.md` の散文のみ収録）、省いた言語は各ページの `## Notes` の `- Dropped languages:` 行にある
- コードの無い公式ページ（`overview/core-concepts.md`・`develop.md`・`security.md`・`getting-started/prerequisites.md`・`getting-started/videos.md`・`core-concepts/libraries.md`・`core-concepts/bootstrapping.md`・`core-concepts/parameters.md`）には、同じスキルの関連ページから転記した例を `Snippet taken from <URL>` の行付きで置いてある
- `skill.md` は AWS が公開している同名のエージェントスキル（`aws-cdk`）のインストール方法を述べるページで、本スキルとは別物（Notes に距離線）
- 版: ガイドの Document history の最新エントリは 2026-10-10、取得日は 2026-12-02

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| CDK とは何か、CDK CLI のインストール、認証情報、CDK と CloudFormation の関係、construct・stack・app・環境・bootstrap の概念、`aws-cdk-lib` の API リファレンスの場所を知りたい | overview | [references/overview/README.md](references/overview/README.md) |
| `cdk init` / `cdk synth` / `cdk deploy` / `cdk diff` / `cdk import` / `cdk watch` / `--hotswap` / `cdk.json`、deploy の流れ（synthesis、cloud assembly、bootstrap の各 role）を知りたい | overview | [references/overview/README.md](references/overview/README.md) |
| CDK Toolkit Library（`@aws-cdk/toolkit-lib`）でプログラムから deploy したい | overview | [references/overview/README.md](references/overview/README.md) |
| CDK v1 から v2 へ移行したい（`aws-cdk-lib`、`constructs`、feature flags、再 bootstrap）。`NoSuchBucket`、`--app is required`、resource 数の上限、`cdk destroy` で消えない resource などのエラーを調べたい | overview | [references/overview/README.md](references/overview/README.md) |
| CDK の前提条件、最初の CDK app（`hello-cdk`、Lambda function URL）、TypeScript / JavaScript / Python / Go 別の使い方（プロジェクト作成、依存関係、props・enum・インターフェースの言語差）を知りたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| API Gateway + Lambda のサーバーレス例、複数 stack の CDK app、ECS Fargate サービスの例、公式動画一覧を知りたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| CDK の対応言語と jsii、`aws-cdk-lib` / `constructs` ライブラリの構成、`cdk init` が作る project のファイル構成、CDK app と construct tree を知りたい | core-concepts | [references/core-concepts/README.md](references/core-concepts/README.md) |
| stack の定義、stack API、nested stack、stage で複数 stack をまとめて deploy する方法を知りたい | core-concepts | [references/core-concepts/README.md](references/core-concepts/README.md) |
| construct の階層（L1 / L2 / L3）、Mixins、Facades、自作 construct、`Default` ID を使った論理 ID の維持を知りたい | core-concepts | [references/core-concepts/README.md](references/core-concepts/README.md) |
| 環境（account / Region）の指定と bootstrap、resource の参照（cross-stack・別アカウント）・grant・removal policy・識別子（construct ID・path・unique ID・logical ID）、token・CfnParameter・tags・assets・permissions / grant・context・feature flags・aspects を知りたい | core-concepts | [references/core-concepts/README.md](references/core-concepts/README.md) |
| 環境（env・`CDK_DEFAULT_ACCOUNT`・`--profile`）の設定、L1 の escape hatch / raw override（`addOverride`・`defaultChild`）、Mixins / Facades での拡張、L2 の IAM grant・`Role.customizeRoles()` を知りたい | developing-cdk-applications | [references/developing-cdk-applications/README.md](references/developing-cdk-applications/README.md) |
| synthesis 時の template validation（`Validations`・CfnGuardValidator・cdk-nag）、Blueprints（property injection・`IPropertyInjector`）、CDK のテスト（Jest・pytest・`Template.fromStack`・`Match`・`Capture`・snapshot）を知りたい | developing-cdk-applications | [references/developing-cdk-applications/README.md](references/developing-cdk-applications/README.md) |
| 環境変数・CfnParameter・既存 CloudFormation template の取り込み（`CfnInclude`）・SSM Parameter Store・Secrets Manager・CloudWatch alarm・context の値の取得、CloudFormation Public Registry の利用、best practices を知りたい | developing-cdk-applications | [references/developing-cdk-applications/README.md](references/developing-cdk-applications/README.md) |
| CDK のセキュリティ（共有責任モデル、信頼できる環境での実行、cloud assembly の扱い）、versioning・安定性（Beta / alpha、semver の例外）、telemetry の設定先、リリース検証用 OpenPGP 鍵、AWS が公開する AWS CDK エージェントスキルの入れ方を知りたい | overview | [references/overview/README.md](references/overview/README.md) |

`samples/` と `scripts/` は本スキルに無い。

## 他スキルとの使い分け

- CloudFormation テンプレート（JSON / YAML）そのものは `aws-cloudformation`。本スキルは CDK がテンプレートを合成して deploy する側
- Google Cloud の Infrastructure as Code（Terraform / Infrastructure Manager）は `gcp-iac`
- CDK for Terraform（CDKtf）・CDK for Kubernetes（CDK8s）・Projen は対象外（CDK と同じ Construct Programming Model を使う別ツール）
- Lambda を使うサンプル（`hello-world.md`・`serverless-example.md`）の AWS Lambda は AWS のサービスで、Cloudflare Workers・Vercel・Cloud Run functions は `cloudflare-workers`・`vercel`・`gcp-run`
- コンテナイメージのビルドは `docker`、AWS CLI のコマンドは `aws-cli`、IAM は `aws-iam`
- AWS が公開している同名のエージェントスキル（`npx skills add https://github.com/aws/agent-toolkit-for-aws --skill aws-cdk` で入る）は本スキルとは別物

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日を記載）:

- 手書きガイド: AWS CDK v2 Developer Guide (https://docs.aws.amazon.com/cdk/v2/guide/) の Markdown twin、取得 2026-12-02、Document history の最新エントリ 2026-10-10（ドキュメント本文は CC BY-SA 4.0、コードは MIT-0）
- AWS Construct Library のモジュール README（aws-cdk-lib、Apache-2.0）: 本スキルの現在の収録範囲には無い（今後追加）

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- `docs.aws.amazon.com` のドキュメント本文由来の内容（`references/` の各ページ）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメント中のコード（各ページの fenced code）は MIT-0
- Apache-2.0 の素材（AWS Construct Library のモジュール README）は現時点では未収録。LICENSE.md の Apache-2.0 の章は他の `aws-*` スキルと共通の草案どおり

改変内容: 抜粋、トピック単位のページへの再構成、短い公式ページの統合、コードの無いページへの同スキル内からのコードの転記（`Snippet taken from` 行付き）、Java・C#・Go の言語タブの除外、callout の GitHub alert 記法への変換、ページ内リンク一覧・画像・リンク一覧（Next steps / Learn more）の省略、markdownlint に合わせた機械的変更（強調記号内側の空白の除去、ページ内リンクの絶対 URL 化）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
