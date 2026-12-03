---
name: aws-cli
description: >
  AWS (Amazon Web Services) の AWS CLI v2。インストール/更新/アンインストール/Docker/ソースビルド・aws configure・認証情報優先順位・Credential Daemon・v1→v2 移行・wait サブコマンド (waiter): ec2
  instance-running・ecs・eks・elb・cloudformation stack-create-complete・cloudfront distribution-deployed・acm certificate-validated・cloudwatch
  alarm-exists・dynamodb・dms・acm-pca・amp・appconfig・cloudcontrol・deploy・docdb・dsql・ds のポーリング間隔・最大試行回数・Synopsis・Examples。
user-invocable: false
---

# aws-cli

AWS (Amazon Web Services) の AWS CLI v2 スキル。**手書きガイドの第 1・2 部（概要・表記・インストール・初期設定・設定・環境変数・補完・リトライ・プロキシ・エンドポイント）と、69 サービスの `aws <service> wait` サブコマンド（waiter）を収録している**。

- 収録済み（ガイド）: 下の 4 カテゴリ（overview 7・about-the-aws-cli 2・get-started 8・configure-the-aws-cli 7 ページ。"Examples for the AWS CLI" は `cli-chap-using.md` に統合）
- 収録済み（waiter）: 69 サービスの `wait` コマンド（各ページの全 waiter。dms / ec2 / rds は分割ページ。サービス一覧は `references/cli-waiters/README.md`）
- 未収録（今後追加）: SSO・認証の各手順、出力形式・ページネーション・`--query` 等の使い方、高レベルコマンド（`aws s3` 等）のガイド

参照本文は英語（docs.aws.amazon.com の Markdown twin の転記、waiter は AWS CLI v2 command reference からの生成物）。

## ディレクトリ構成

```text
skills/aws-cli/
  SKILL.md
  LICENSE.md  # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0 / Apache-2.0）
  references/
    overview/            # ガイド: CLI とは・設定と認証の概要・使い方・v1 → v2 移行・アンインストール
    about-the-aws-cli/   # ガイド: 例の表記規約・関連リソース
    get-started/         # ガイド: 前提条件・インストール・過去版・ソースビルド・Docker・Credential Daemon・初期設定
    configure-the-aws-cli/  # ガイド: 設定・環境変数・補完・リトライ・プロキシ・エンドポイント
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
- 短いページは関連ページの `###` の節に統合してある（統合した URL は Notes の `- Source:` 行）。コードの無いページには同スキルの関連ページから `Snippet taken from <URL>` の行付きで転記してある
- `curl ... | bash` と `irm ... | iex` の install script は、ダウンロード・内容確認・実行の 3 段に分けてある。公式 fence の誤り（署名の `curl`、PowerShell の出力名、Dockerfile の行番号）も直してある（いずれも `Adapted` 行付き）
- ロール例の `--profile user1` は quickstart と同じ `Adapted`。PowerShell のタブは外してある
- 版: ガイドの Document history の最新エントリは 2025-03-20、取得日は 2026-12-02
- API operation 本体は別スキルの担当: CloudFormation・Cloud Control API は aws-cloudformation、DynamoDB は aws-dynamodb、IAM は aws-iam、lambda / lambda-web / lambda-core は aws-lambda

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| AWS CLI のインストール・更新（Linux / macOS / Windows。install script・snap・PKG・MSI・`aws update`）、過去版、ソースビルド（autotools・MSYS2）、公式 Docker イメージ（ECR Public / Docker Hub）、前提条件（AWS アカウント・IAM 認証情報） | get-started | [README](references/get-started/README.md) |
| 初回設定（`aws configure` / `aws configure sso` / `aws login`、credentials / config ファイルの手動編集）、AWS Credential Daemon（credsd・`credential_process`） | get-started | [README](references/get-started/README.md) |
| アンインストール、AWS CLI とは、設定と認証情報の優先順位（オプション・環境変数・assume role・SSO・credentials / config ファイル）、認証方式の選び方、Examples for the AWS CLI、v1 → v2 移行（upgrade debug mode・v1-to-v2 Migration Tool） | overview | [README](references/overview/README.md) |
| `~/.aws/config` / `credentials` の書式・named profile・`aws configure set/get/list`・設定項目一覧、環境変数、グローバルオプション（`--no-verify-ssl` 等） | configure-the-aws-cli | [README](references/configure-the-aws-cli/README.md) |
| コマンド補完（bash / zsh / tcsh / PowerShell）、リトライ（standard / adaptive）、HTTP プロキシ、エンドポイント（`--endpoint-url`・`AWS_ENDPOINT_URL_<SERVICE>`・FIPS・dual-stack・account-based） | configure-the-aws-cli | [README](references/configure-the-aws-cli/README.md) |
| ガイドの例の表記規約（プロンプト・置換テキスト・出力）、関連ドキュメント・SDK・ツールのリンク | about-the-aws-cli | [README](references/about-the-aws-cli/README.md) |
| CloudFormation・CloudFront・ACM / ACM PCA・CloudWatch・Cloud Control・AppConfig・CodeDeploy (deploy)・Prometheus (amp)・Bedrock AgentCore control の完了・検証・存在を待ちたい（`aws cloudformation wait stack-create-complete`、`aws cloudfront wait distribution-deployed`、`aws acm wait certificate-validated`、`aws cloudwatch wait alarm-exists`、`aws cloudcontrol wait resource-request-success`、`aws appconfig wait deployment-complete`、`aws deploy wait deployment-successful`、`aws amp wait workspace-active` 等） | cli-waiters | [README](references/cli-waiters/README.md) |
| DynamoDB のテーブル・export / import（`aws dynamodb wait table-exists` / `table-not-exists` / `export-completed` / `import-completed`）、DocumentDB（`aws docdb wait db-instance-available`）、`aws dsql wait cluster-active` の完了を待ちたい | cli-waiters | [README](references/cli-waiters/README.md) |
| EC2 のインスタンス・AMI・NAT ゲートウェイ等の状態を待ちたい（`aws ec2 wait instance-running` / `instance-stopped` / `image-available` / `nat-gateway-available` 等。waiter 名の英字順に `ec2-1.md`〜`ec2-7.md` へ分割。先頭の waiter は README） | cli-waiters | [README](references/cli-waiters/README.md) |
| コンテナ・ロードバランサー・キャッシュの状態を待ちたい（`aws ecs wait services-stable` / `tasks-running`、`aws eks wait cluster-active` / `nodegroup-active`、`aws ecr wait image-scan-complete`、`aws elbv2 wait load-balancer-available` / `target-in-service`、`aws elb wait instance-in-service`、`aws elasticache wait replication-group-available`、`aws elasticbeanstalk wait environment-updated`） | cli-waiters | [README](references/cli-waiters/README.md) |
| DMS のレプリケーションタスクの状態を待ちたい（`aws dms wait replication-task-ready` 等。`replication-task-ready` / `replication-task-running` / `replication-task-stopped` / `test-connection-succeeds` は `dms-2.md`、その他は `dms-1.md`） | cli-waiters | [README](references/cli-waiters/README.md) |
| RDS・Neptune の DB・グラフの状態を待ちたい（`aws rds wait db-instance-available` / `db-cluster-available` 等の `db-*` は `rds-1.md`、`tenant-database-*` は `rds-2.md`、`aws neptune wait db-instance-available`、`aws neptune-graph wait graph-available` 等） | cli-waiters | [README](references/cli-waiters/README.md) |
| IAM のロール等の存在、Lambda 関数の作成・更新の完了を待ちたい（`aws iam wait role-exists` / `instance-profile-exists`、`aws lambda wait function-active-v2` / `function-updated-v2`、`aws lambda-web wait web-function-active`、`aws lambda-core wait runtime-version-active` 等） | cli-waiters | [README](references/cli-waiters/README.md) |
| EMR・Kinesis・Lex V2・S3・SageMaker・Redshift・Route 53 の状態を待ちたい（`aws emr wait cluster-running` / `step-complete`、`aws kinesis wait stream-exists`、`aws lexv2-models wait bot-locale-built`、`aws s3api wait bucket-exists` / `object-exists`、`aws sagemaker wait endpoint-in-service`、`aws redshift wait cluster-available`、`aws route53 wait resource-record-sets-changed` 等） | cli-waiters | [README](references/cli-waiters/README.md) |
| 上記以外のサービス（収録済みの一覧を参照）の wait を知りたい | cli-waiters | [README](references/cli-waiters/README.md) |

`samples/` と `scripts/` は本スキルに無い。

## 他スキルとの使い分け

- IAM Identity Center・IAM ロール・アクセスキーの管理は `aws-iam`、SDK から使う認証は `aws-sdk-js` / `aws-sdk-python` / `aws-sdk-rust`
- Dockerfile・Docker CLI・Buildx は `docker`（本スキルは公式 AWS CLI イメージの使い方のみ）
- AWS CDK の `cdk` コマンドは `aws-cdk`、`aws cloudformation` の API は `aws-cloudformation`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日を記載）:

- 手書きガイド: AWS Command Line Interface User Guide for Version 2 (https://docs.aws.amazon.com/cli/latest/userguide/) の Markdown twin、取得 2026-12-02、Document history の最新エントリ 2025-03-20（CC BY-SA 4.0、コードは MIT-0）
- waiter の説明・Synopsis・Options・Examples: AWS CLI v2 command reference の `aws <service> wait` ページ（`https://docs.aws.amazon.com/cli/latest/reference/`、Markdown twin、取得 2026-12-02、CC BY-SA 4.0 / コードは MIT-0）
- waiter の照合: `boto/botocore` 1.44.15 の `waiters-2.json`（Apache-2.0）。照合のみでページに値は載せていない

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（コマンド例）は MIT-0
- botocore は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）

改変内容: 抜粋、トピック単位のページへの再構成、短いページの統合、コードの無いページへの同スキル内からの転記、callout の GitHub alert 記法への変換、タブ表示の見出し化、Topics 一覧・画像・フィードバックの文の省略、共通オプションと Global Options の省略、Markdown への変換、markdownlint に合わせた機械的変更（リンク文字列内側の空白の除去、ページ内リンクの絶対 URL 化）。安全性・正しさのために変えたコードは直前に `Adapted (not in the official docs): ...` の行を置く。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
