---
name: aws-cli
description: >
  AWS (Amazon Web Services) の AWS CLI v2。インストール/更新/アンインストール/Docker/ソースビルド・aws configure・認証情報優先順位・Credential Daemon・v1→v2 移行・wait サブコマンド (waiter): ec2
  instance-running・ecs・eks・elb・cloudformation stack-create-complete・cloudfront distribution-deployed・acm certificate-validated・cloudwatch
  alarm-exists・dynamodb・dms・acm-pca・amp・appconfig・cloudcontrol・deploy・docdb・dsql・ds のポーリング間隔・最大試行回数・Synopsis・Examples。
user-invocable: false
---

# aws-cli

AWS (Amazon Web Services) の AWS CLI v2 スキル。**手書きガイドの第 1〜3 部（概要・表記・インストール・初期設定・設定・認証・ヘルプ・コマンド構造・パラメーター値・自動プロンプト）と、69 サービスの `aws <service> wait` サブコマンド（waiter）を収録している**。

- 収録済み（ガイド）: 下の 9 カテゴリ（overview 7・about-the-aws-cli 2・get-started 8・configure-the-aws-cli 7・authentication-and-access-credentials 10・get-help 1・command-structure 1・specify-parameter-values 6・auto-prompt 1 ページ。"Examples for the AWS CLI" は `cli-chap-using.md` に統合）
- 収録済み（waiter）: 69 サービスの `wait` コマンド（全 waiter。dms / ec2 / rds は分割ページ。一覧は `references/cli-waiters/README.md`）
- 未収録（今後追加）: 出力形式・ページネーション・`--query` 等の使い方、高レベルコマンド（`aws s3` 等）のガイド

参照本文は英語（docs.aws.amazon.com の Markdown twin の転記、waiter は AWS CLI v2 command reference からの生成）。

## ディレクトリ構成

```text
skills/aws-cli/
  SKILL.md
  LICENSE.md  # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0 / Apache-2.0）
  references/
    overview/  about-the-aws-cli/  # ガイド: CLI とは・認証の概要・使い方・v1 → v2 移行・表記規約
    get-started/         # ガイド: 前提条件・インストール・Docker・Credential Daemon・初期設定
    configure-the-aws-cli/  # ガイド: 設定・環境変数・補完・リトライ・プロキシ・エンドポイント
    authentication-and-access-credentials/  # ガイド: aws login・IAM Identity Center (SSO)・短期認証情報・ロール・ユーザー・インスタンスメタデータ・credential_process
    get-help/  command-structure/  auto-prompt/  # ガイド: aws help・コマンド構造・--cli-auto-prompt
    specify-parameter-values/  # ガイド: 型・引用符・file://・スケルトン・shorthand
    cli-waiters/         # 機械生成: aws <service> wait（<service>.md。dms / ec2 / rds は -1 / -2 ... に分割）
```

各カテゴリに `README.md`（索引表）がある。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- waiter ページの `## Signature / Usage` に waiter ごとの説明（ポーリング間隔・最大試行回数・失敗時の終了コード 255）と Synopsis・Examples・Output、`## Options / Props` に waiter ごとのオプションがある。Global Options と全コマンド共通の `--cli-input-json` / `--generate-cli-skeleton` 等は省いている（各ページの Notes のとおり）
- 短いページは関連ページの `###` の節に統合してある（URL は Notes の `- Source:` 行）。コードの無いページには関連ページから `Snippet taken from <URL>` 付きで転記してある
- `curl ... | bash` と `irm ... | iex` の install script は、ダウンロード・内容確認・実行の 3 段に分けてある。公式 fence の誤りも直してある（`Adapted` 行付き）
- ロール例の `--profile user1` と web identity の `role_arn` の `::` は `Adapted`。PowerShell のタブは外してある
- 版: ガイドの Document history 最新 2025-03-20、取得日 2026-12-02
- API operation 本体は別スキルの担当: CloudFormation・Cloud Control API は aws-cloudformation、DynamoDB は aws-dynamodb、IAM は aws-iam、lambda / lambda-web / lambda-core は aws-lambda

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| AWS CLI のインストール・更新（install script・snap・PKG・MSI・`aws update`）、過去版、ソースビルド（autotools・MSYS2）、公式 Docker イメージ（ECR Public / Docker Hub）、前提条件 | get-started | [README](references/get-started/README.md) |
| 初回設定（`aws configure` / `aws configure sso` / `aws login`）、AWS Credential Daemon（credsd） | get-started | [README](references/get-started/README.md) |
| アンインストール、AWS CLI とは、設定と認証情報の優先順位、認証方式の選び方、Examples for the AWS CLI、v1 → v2 移行（upgrade debug mode・v1-to-v2 Migration Tool） | overview | [README](references/overview/README.md) |
| `~/.aws/config` / `credentials` の書式・named profile・`aws configure set/get/list`、環境変数、グローバルオプション | configure-the-aws-cli | [README](references/configure-the-aws-cli/README.md) |
| コマンド補完、リトライ（standard / adaptive）、HTTP プロキシ、エンドポイント（`--endpoint-url`・`AWS_ENDPOINT_URL_<SERVICE>`・FIPS・dual-stack） | configure-the-aws-cli | [README](references/configure-the-aws-cli/README.md) |
| サインインと認証情報（`aws login` / `aws login --remote`、IAM Identity Center の `aws configure sso` / `aws sso login`、短期認証情報、IAM ロールの assume・MFA・`credential_source`、IAM ユーザーのアクセスキー、EC2 インスタンスメタデータ、`credential_process`） | authentication-and-access-credentials | [README](references/authentication-and-access-credentials/README.md) |
| `aws help` / `help` サブコマンドと組み込みヘルプ | get-help | [README](references/get-help/README.md) |
| コマンド構造（command / subcommand / parameters、`wait` コマンド） | command-structure | [README](references/command-structure/README.md) |
| パラメーター値の指定（型・Blob・引用符の規則・`file://` / `fileb://`・`--cli-input-json` / `--generate-cli-skeleton`・shorthand 構文） | specify-parameter-values | [README](references/specify-parameter-values/README.md) |
| `--cli-auto-prompt` の自動プロンプト（コマンド・パラメーターの対話補完） | auto-prompt | [README](references/auto-prompt/README.md) |
| ガイドの例の表記規約、関連ドキュメント・SDK・ツールのリンク | about-the-aws-cli | [README](references/about-the-aws-cli/README.md) |
| 完了・検証・存在（Bedrock AgentCore control を含む）を待ちたい（`aws cloudformation wait stack-create-complete`、`aws cloudfront wait distribution-deployed`、`aws acm wait certificate-validated`、`aws cloudwatch wait alarm-exists`、`aws cloudcontrol wait resource-request-success`、`aws appconfig wait deployment-complete`、`aws deploy wait deployment-successful`、`aws dynamodb wait table-exists` / `export-completed`、`aws docdb wait db-instance-available`、`aws dsql wait cluster-active`） | cli-waiters | [README](references/cli-waiters/README.md) |
| EC2・コンテナ・ロードバランサーの状態を待ちたい（`aws ec2 wait instance-running` / `instance-stopped` / `image-available` / `nat-gateway-available` 等は waiter 名の英字順に `ec2-1.md`〜`ec2-7.md`、先頭の waiter は README。`aws ecs wait services-stable`、`aws eks wait cluster-active`、`aws ecr wait image-scan-complete`、`aws elbv2 wait load-balancer-available`、`aws elb wait instance-in-service`、`aws elasticache wait replication-group-available`、`aws elasticbeanstalk wait environment-updated`） | cli-waiters | [README](references/cli-waiters/README.md) |
| DMS（`aws dms wait replication-task-ready` / `replication-task-running` / `replication-task-stopped` / `test-connection-succeeds` は `dms-2.md`、他は `dms-1.md`）、RDS・Neptune（`aws rds wait db-instance-available` 等の `db-*` は `rds-1.md`、`tenant-database-*` は `rds-2.md`、`aws neptune wait db-instance-available`、`aws neptune-graph wait graph-available`）の状態を待ちたい | cli-waiters | [README](references/cli-waiters/README.md) |
| IAM・Lambda・EMR・Kinesis・Lex V2・S3・SageMaker・Redshift・Route 53 の状態を待ちたい（`aws iam wait role-exists`、`aws lambda wait function-active-v2` / `function-updated-v2`、`aws lambda-web wait web-function-active`、`aws lambda-core wait runtime-version-active`、`aws emr wait cluster-running`、`aws kinesis wait stream-exists`、`aws lexv2-models wait bot-locale-built`、`aws s3api wait bucket-exists`、`aws sagemaker wait endpoint-in-service`、`aws redshift wait cluster-available`、`aws route53 wait resource-record-sets-changed`） | cli-waiters | [README](references/cli-waiters/README.md) |
| 上記以外のサービスの wait を知りたい | cli-waiters | [README](references/cli-waiters/README.md) |

`samples/` `scripts/` は無い。

## 他スキルとの使い分け

- IAM Identity Center を AWS CLI から使う手順は本スキル。IAM ロール・アクセスキーの作成・管理は `aws-iam`、GitHub の OIDC は `github-docs`、SDK の認証は `aws-sdk-js` / `aws-sdk-python` / `aws-sdk-rust`
- Dockerfile・Docker CLI・Buildx は `docker`（本スキルは公式イメージの使い方のみ）
- `cdk` コマンドは `aws-cdk`、`aws cloudformation` の API は `aws-cloudformation`

## 出典・ライセンス・改変

出典（各ページの `source:` と Notes の `- Source:` 行に取得日を記載）:

- 手書きガイド: AWS Command Line Interface User Guide for Version 2 (https://docs.aws.amazon.com/cli/latest/userguide/) の Markdown twin、取得 2026-12-02、Document history の最新エントリ 2025-03-20（CC BY-SA 4.0、コードは MIT-0）
- waiter の説明・Synopsis・Options・Examples: AWS CLI v2 command reference の `aws <service> wait` ページ（`https://docs.aws.amazon.com/cli/latest/reference/`、Markdown twin、取得 2026-12-02、CC BY-SA 4.0 / コードは MIT-0）
- waiter の照合: `boto/botocore` 1.44.15 の `waiters-2.json`（Apache-2.0）。照合のみでページに値は載せていない

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（コマンド例）は MIT-0
- botocore は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）

改変内容: 抜粋、トピック単位の再構成、短いページの統合、コードの無いページへの同スキル内からの転記、callout の GitHub alert 記法への変換、タブ表示の見出し化、Topics 一覧・画像・フィードバックの文の省略、共通オプションと Global Options の省略、Markdown への変換、markdownlint に合わせた機械的変更（リンク文字列内側の空白の除去、ページ内リンクの絶対 URL 化）。安全性・正しさのために変えたコードは直前に `Adapted (not in the official docs): ...` の行を置く。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
