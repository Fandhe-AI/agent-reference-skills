---
name: aws-cli
description: >
  AWS (Amazon Web Services) の AWS CLI v2。インストール/更新/アンインストール/Docker/ソースビルド・aws configure・認証情報優先順位・Credential Daemon・v1→v2 移行・wait サブコマンド (waiter): ec2
  instance-running・ecs・eks・elb・cloudformation stack-create-complete・cloudfront distribution-deployed・acm certificate-validated・cloudwatch
  alarm-exists・dynamodb・dms・acm-pca・amp・appconfig・cloudcontrol・deploy・docdb・dsql・ds のポーリング間隔・最大試行回数・Synopsis・Examples。
user-invocable: false
---

# aws-cli

AWS (Amazon Web Services) の AWS CLI v2 スキル。**手書きガイドの第 1〜14 部（CLI の概要・インストール・設定・認証・コマンド・出力・例・セキュリティ・v1→v2 移行と SDK 共通設定 sdkref、サービス固有のカスタムコマンドの一部、high-level / no-model コマンド（`aws agent-toolkit`・`aws configure` のサブコマンド・`aws ddb`・`aws history`・`aws importexport`・`aws s3` の cp / sync 等・`aws sdb`・`aws login` / `logout` / `signup`・`aws update`・`aws cli-dev`））と、69 サービスの `aws <service> wait` サブコマンド（waiter）を収録している**。

- 収録済み（ガイド）: 下の 20 カテゴリ（"Examples for the AWS CLI" は `cli-chap-using.md`、`aws s3` の使い方の概要は `cli-services-s3-commands.md`、command reference は `cli-high-level-commands/s3.md`、compliance / resilience / infrastructure / TLS は `data-protection.md` に統合）
- 収録済み（waiter）: 69 サービスの `wait` コマンド（全 waiter。dms / ec2 / rds は分割ページ。一覧は `references/cli-waiters/README.md`）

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
    authentication-and-access-credentials/  # ガイド: aws login・IAM Identity Center (SSO)・短期認証情報・ロール・ユーザー・インスタンスメタデータ・credential_process・Credential Daemon への保存（developer preview）
    get-help/  command-structure/  auto-prompt/  # ガイド: aws help・コマンド構造・--cli-auto-prompt
    specify-parameter-values/  # ガイド: 型・引用符・file://・スケルトン・shorthand
    control-command-output/  return-codes/  wizards/  aliases/  troubleshoot-errors/  # ガイド: 出力形式・ページネーション・--query・リターンコード・wizard・alias・エラー対処
    aws-cli-examples/  security/  migration-guide/  # ガイド: DynamoDB・EC2・Glacier・IAM・S3・SNS の例・データ保護・IAM・v1 → v2 の変更点と移行ツール
    sdkref/              # ガイド: SDK 共通の設定・認証情報プロバイダー・認証情報の更新挙動・標準化機能・CRT
    cli-service-customizations/  # ガイド: サービス固有のカスタムコマンド（agent-registry・cloudformation deploy / package・cloudfront sign・codeartifact login・deploy・dsql・ecr get-login-password・ecs deploy・eks get-token / update-kubeconfig・emr create-cluster / add-steps / ssh / socks / get / put / terminate-clusters・HBase backup・emr-containers・events / iam / lambda wizard・lambda-web deploy・lightsail push-container-image・logs tail・rds generate-db-auth-token・servicecatalog generate・signin・sso login 等、CLI v2 command reference）
    cli-high-level-commands/  # ガイド: high-level / no-model コマンド（agent-toolkit add-skill / search-skills / update-skill 等・configure get / set / list / import / export-credentials / mfa-login / sso / sso-session / add-model / agent-toolkit・ddb put / select・history list / show・importexport・s3 cp / ls / mb / mv / presign / rb / rm / sync / website・sdb（SimpleDB）・login / logout / signup・update・cli-dev、CLI v2 command reference）
    cli-waiters/         # 機械生成: aws <service> wait（<service>.md。dms / ec2 / rds は -1 / -2 ... に分割）
```

各カテゴリに `README.md`（索引表）がある。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- waiter ページの Signature / Usage に説明（ポーリング間隔・最大試行回数・終了コード 255）・Synopsis・Examples、Options / Props に固有オプション。共通オプションは省略
- 短いページは関連ページの `###` の節に統合（URL は Notes の `- Source:` 行）。コードの無いページには `Snippet taken from <URL>` 付きで転記
- サービス固有コマンドのページは Synopsis・Examples を Signature / Usage に、固有 Options を Options / Props セクション（表。複数段落・リスト・コードを持つオプションは表の後に `###` 見出しで原文のまま置く）に置き、Global Options と共通の注記は省略
- install script（`curl ... | bash` / `irm ... | iex`）はダウンロード・内容確認・実行の 3 段に分け、公式 fence の誤りは `Adapted` 行付きで直してある
- API operation 本体は別スキルの担当: CloudFormation・Cloud Control API は aws-cloudformation、DynamoDB（`aws ddb` ではない API operation）は aws-dynamodb、IAM は aws-iam、S3 API は aws-s3（`aws s3` の高レベルコマンドは本スキル）、lambda / lambda-web / lambda-core は aws-lambda

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| AWS CLI のインストール・更新（install script・snap・PKG・MSI・`aws update`）、ソースビルド、Docker イメージ | get-started | [README](references/get-started/README.md) |
| 初回設定（`aws configure` / `aws configure sso` / `aws login`）、AWS Credential Daemon（credsd）の導入・アンインストール・`credential_process`（`creds get`）経由の利用 | get-started | [README](references/get-started/README.md) |
| アンインストール、AWS CLI とは、設定と認証情報の優先順位、認証方式の選び方、Examples for the AWS CLI、v1 → v2 移行 | overview | [README](references/overview/README.md) |
| `~/.aws/config` / `credentials` の書式・named profile、環境変数、グローバルオプション | configure-the-aws-cli | [README](references/configure-the-aws-cli/README.md) |
| コマンド補完、リトライ、HTTP プロキシ、エンドポイント（`--endpoint-url`・FIPS・dual-stack） | configure-the-aws-cli | [README](references/configure-the-aws-cli/README.md) |
| サインインと認証情報（`aws login`、IAM Identity Center の `aws configure sso`、短期認証情報、IAM ロール・MFA、アクセスキー、インスタンスメタデータ、`credential_process`、Credential Daemon への保存（`aws configure secure-credentials` 等、developer preview）） | authentication-and-access-credentials | [README](references/authentication-and-access-credentials/README.md) |
| `aws help` / `help` サブコマンドと組み込みヘルプ | get-help | [README](references/get-help/README.md) |
| コマンド構造（command / subcommand / parameters、`wait` コマンド） | command-structure | [README](references/command-structure/README.md) |
| パラメーター値の指定（型・引用符・`file://` / `fileb://`・`--cli-input-json` / `--generate-cli-skeleton`・shorthand） | specify-parameter-values | [README](references/specify-parameter-values/README.md) |
| `--cli-auto-prompt` の自動プロンプト | auto-prompt | [README](references/auto-prompt/README.md) |
| ガイドの例の表記規約、関連ドキュメント・SDK・ツールのリンク | about-the-aws-cli | [README](references/about-the-aws-cli/README.md) |
| 出力制御（`--output`、`--cli-error-format`、`--page-size` / `--max-items` / `--no-paginate`、pager、`--query` の JMESPath・`--filter`） | control-command-output | [README](references/control-command-output/README.md) |
| リターンコード（`echo $?`、0〜255） | return-codes | [README](references/return-codes/README.md) |
| `aws <service> wizard`、`aws configure wizard` | wizards | [README](references/wizards/README.md) |
| alias（`~/.aws/cli/alias`、サブコマンド alias、bash alias） | aliases | [README](references/aliases/README.md) |
| エラー対処（`--debug`、command not found、Access denied、SSL 証明書） | troubleshoot-errors | [README](references/troubleshoot-errors/README.md) |
| サービス別のコマンド例（DynamoDB・EC2 キーペア / セキュリティグループ / インスタンス・インスタンスタイプ変更スクリプト・Glacier・IAM・`aws s3` / `aws s3api`・バケットライフサイクル・SNS） | aws-cli-examples | [README](references/aws-cli-examples/README.md) |
| セキュリティ（データ保護・`cli_history`・TLS 1.2 / 1.3・IAM・コンプライアンス・回復性・インフラ） | security | [README](references/security/README.md) |
| v1 → v2 の変更点・移行手順・upgrade debug mode・v1-to-v2 Migration Tool | migration-guide | [README](references/migration-guide/README.md) |
| SDK 共通の config / credentials（`AWS_PROFILE`）・settings reference、認証（Roles Anywhere・web identity・TIP）、認証情報プロバイダー（static・assume role・container・IAM Identity Center・IMDS・process）、認証情報の更新（refresh window・static stability）、リトライ・Region・FIPS / dual-stack・service-specific endpoints（`AWS_ENDPOINT_URL_<SERVICE>`）・request compression・checksum、CRT、保守ポリシー、Smithy RPC v2 CBOR、paginator、PQ TLS | sdkref | [README](references/sdkref/README.md) |
| サービス固有のカスタムコマンド（`aws cloudformation deploy` / `package`、`aws ecr get-login-password` / `ecr-public get-login-password` による docker login、`aws codeartifact login`、`aws codecommit credential-helper`、`aws cloudfront sign` / `sign-cookies`、`aws cloudtrail validate-logs`、`aws deploy push` / `register` / `install`、`aws dsql generate-db-connect-auth-token`、`aws ec2-instance-connect ssh` / `open-tunnel`、`aws dynamodb wizard`、`aws agent-registry install-skill`、`aws ecs deploy`、`aws eks get-token` / `update-kubeconfig`（kubectl 設定）、`aws emr create-cluster` / `add-steps` / `create-default-roles`、`aws emr-containers create-role-associations` / `update-role-trust-policy`、`aws emr ssh` / `socks` / `put` / `get` / `terminate-clusters`、`aws lambda-web deploy`、`aws logs tail`、`aws rds generate-db-auth-token`、`aws sso login`、`aws events` / `iam` / `lambda wizard`、`aws servicecatalog generate`、`aws lightsail push-container-image`、`aws signin create-oauth2-token-with-token-exchange` 等） | cli-service-customizations | [README](references/cli-service-customizations/README.md) |
| AWS Agent Toolkit の AWS skills 管理（`aws agent-toolkit add-skill` / `list-available-skills` / `search-skills` / `update-skill` / `remove-skill`、`aws configure agent-toolkit`）、`aws configure get` / `set` / `list` / `list-profiles` / `import` / `export-credentials` / `mfa-login` / `sso` / `sso-session` / `add-model`、`aws ddb put` / `select`、`aws history list` / `show`、`aws importexport` のジョブ操作、`aws s3 cp` / `ls` / `mb` / `mv` / `presign` / `rb` / `rm` / `sync` / `website`、`aws sdb`（SimpleDB）の各コマンド、`aws login` / `logout` / `signup`、`aws update`、`aws cli-dev` | cli-high-level-commands | [README](references/cli-high-level-commands/README.md) |
| 完了・検証・存在を待ちたい（`cloudformation wait stack-create-complete`、`cloudfront wait distribution-deployed`、`acm wait certificate-validated`、`cloudwatch wait alarm-exists`、`deploy wait deployment-successful`、`dynamodb wait table-exists`） | cli-waiters | [README](references/cli-waiters/README.md) |
| EC2・コンテナ・ロードバランサーの状態を待ちたい（`ec2 wait instance-running` 等は `ec2-1.md`〜`ec2-7.md`、`ecs wait services-stable`、`eks wait cluster-active`、`ecr wait image-scan-complete`、`elbv2 wait load-balancer-available`、`elb wait instance-in-service`、`elasticache`、`elasticbeanstalk`） | cli-waiters | [README](references/cli-waiters/README.md) |
| DMS（`replication-task-ready` / `replication-task-running` / `replication-task-stopped` / `test-connection-succeeds` は `dms-2.md`、他は `dms-1.md`）、RDS・Neptune（`rds wait db-*` は `rds-1.md`、`branch-*`・`data-group-*`・`tenant-database-*` は `rds-2.md`、`neptune`）の状態を待ちたい | cli-waiters | [README](references/cli-waiters/README.md) |
| IAM・Lambda・EMR・Kinesis・Lex V2・S3・SageMaker・Redshift・Route 53 の状態を待ちたい（`iam wait role-exists`、`lambda wait function-active-v2`、`lambda-web`、`lambda-core`、`emr wait cluster-running`、`kinesis`、`s3api`、`sagemaker`、`redshift`、`route53`。上記以外のサービスは README） | cli-waiters | [README](references/cli-waiters/README.md) |

`samples/` `scripts/` は無い。

## 他スキルとの使い分け

- IAM Identity Center を AWS CLI から使う手順は本スキル。IAM ロール・アクセスキーの作成・管理は `aws-iam`、GitHub の OIDC は `github-docs`、SDK の認証は `aws-sdk-js` / `aws-sdk-python` / `aws-sdk-rust`
- Dockerfile・Docker CLI・Buildx は `docker`（本スキルは公式イメージの使い方のみ）
- `cdk` コマンドは `aws-cdk`、`aws cloudformation` の API は `aws-cloudformation`（`deploy` / `package` のテンプレート側も同様）
- `aws ecr get-login-password` 後の Docker 操作は `docker`。Agent Registry・`aws agent-toolkit` で入れる Agent Skills は `anthropic-claude-code-extend` / `openai-codex` / `opencode-usage`

## 出典・ライセンス・改変

出典（各ページの `source:` と Notes の `- Source:` 行に取得日を記載）:

- 手書きガイド（sdkref）: AWS SDKs and Tools Reference Guide (https://docs.aws.amazon.com/sdkref/latest/guide/) の Markdown twin、取得 2026-12-02 または 2026-12-24（ページごと）、Document history 最新 2026-12-14（CC BY-SA 4.0、コードは MIT-0）
- 手書きガイド（cli-service-customizations・cli-high-level-commands）: AWS CLI v2 command reference (https://docs.aws.amazon.com/cli/latest/reference/) の Markdown twin、取得 2026-12-02 または 2026-12-24（ページごと）（CC BY-SA 4.0、コードは MIT-0）
- 手書きガイド: AWS Command Line Interface User Guide for Version 2 (https://docs.aws.amazon.com/cli/latest/userguide/) の Markdown twin、取得 2026-12-02 または 2026-12-24（ページごと）、Document history の最新エントリ 2025-03-20（CC BY-SA 4.0、コードは MIT-0）
- waiter の説明・Synopsis・Options・Examples: AWS CLI v2 command reference の `aws <service> wait` ページ（`https://docs.aws.amazon.com/cli/latest/reference/`、Markdown twin、取得 2026-12-02 または 2026-12-23（ページごと）、CC BY-SA 4.0 / コードは MIT-0）
- waiter の照合: `boto/botocore` 1.44.15 または 1.45.7（ページごと）の `waiters-2.json`（Apache-2.0）。照合のみでページに値は載せていない
- credsd の導入手順の補足: `aws/credential-daemon` の `docs/install.md` と `docs/reference/commands.md`、commit `f499ab1408bac19407a984424500267d93c95d0f`（v0.4.0）、取得 2026-12-24（Apache-2.0）

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（コマンド例）は MIT-0
- botocore と `aws/credential-daemon` は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）

改変内容: 抜粋、トピック単位の再構成、短いページの統合、コードの無いページへの同スキル内からの転記、callout の GitHub alert 記法への変換、タブ表示の見出し化、Topics 一覧・画像・フィードバックの文の省略、共通オプションと Global Options の省略、Available Commands 一覧の省略、コマンド固有 Options の Options / Props 表への配置、CS 等の対象外言語の fence の省略、Markdown への変換、markdownlint に合わせた機械的変更（リンク文字列内側の空白の除去、ページ内リンクの絶対 URL 化）。安全性・正しさのために変えたコードは直前に `Adapted (not in the official docs): ...` の行を置く。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
