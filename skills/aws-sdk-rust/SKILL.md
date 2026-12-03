---
name: aws-sdk-rust
description: >
  AWS (Amazon Web Services) の AWS SDK for Rust(aws-config/aws-sdk-* crate,Tokio)。認証(IAM Identity Center)・credential provider chain・Region(RegionProviderChain)・SdkConfig/service client 設定・BehaviorVersion・retry/timeout/stalled stream protection・tracing ログ(RUST_LOG)・endpoint_url/ResolveEndpoint・customize(operation 単位上書き)・HTTP(TLS provider/FIPS/DNS resolver)・Interceptor・paginator。言語本体・Cargo は rust スキル
user-invocable: false
---

# aws-sdk-rust

AWS (Amazon Web Services) の AWS SDK for Rust Developer Guide を収録するスキル。手書きガイドの全 15 カテゴリ 30 ページ（README を除く）を収録している。

- 収録済み: 下のディレクトリ構成の 15 カテゴリ（入門・SDK の概要と Smithy crates・service client の設定・Region・credential provider・behavior version・retry・timeout・ログ・endpoint・operation 単位の上書き・HTTP・Interceptor・Using the SDK・S3 Transfer Manager・Security）
- `aws-sdk-*` crate の API リファレンスは対象外で、各 crate の API は docs.rs を参照する

参照本文は英語（docs.aws.amazon.com の Markdown twin の転記）。

## ディレクトリ構成

```text
skills/aws-sdk-rust/
  SKILL.md
  LICENSE.md                                  # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0）
  references/
    getting-started/                          # 認証、最初のアプリ、Rust と crate の基礎、SDK の概要、Smithy crates、セキュリティの概要
    client-configuration-in-code/             # service client の設定の全体像、コードでの設定、環境変数・shared config による外部設定
    aws-region/                               # Region の決定順と RegionProviderChain
    credential-providers/                     # credential provider chain、明示的な provider、identity cache
    behavior-versions/                        # BehaviorVersion
    retries/                                  # RetryConfig、standard / adaptive
    timeouts/                                 # TimeoutConfig、stalled stream protection
    observability/                            # tracing によるログ、RUST_LOG
    client-endpoints/                         # endpoint_url、ResolveEndpoint、DynamoDB local / LocalStack
    overriding-an-operation-configuration/    # customize と config_override
    http/                                     # TLS provider、FIPS、DNS resolver、root CA
    interceptors/                             # Intercept trait の登録
    using-the-sdk/                            # リクエスト送信、並行処理、presigned URL、エラー処理、pagination、unit test（mockall / static replay / aws-smithy-mocks）、waiter
    work-with-aws-services/                   # Amazon S3 の Transfer Manager（upload / download / directories / 進捗・キャンセル / 設定）
    security/                                 # 最小 TLS バージョンの強制
```

各カテゴリに `README.md`（索引表）がある。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- 公式ガイドの短いページは、関連するページの `###` の節に統合してある。SDK の概要・Smithy crates・Work with AWS services・Security の概要ページ（各カテゴリの個別ページとは別）は `getting-started/fundamentals.md`、service client の設定の概要と外部設定（環境変数・shared config）は `client-configuration-in-code/config-code.md`、observability の概要は `observability/logging.md`、best practices は `using-the-sdk/make-request.md`、Lambda は `using-the-sdk/concurrency.md`、unit testing の概要は `using-the-sdk/testing-automock.md`、Amazon S3 の概要は `work-with-aws-services/transfer-manager-s3.md`、data protection / compliance validation / infrastructure security は `security/enforcing-tls.md`。統合した URL は統合先の `## Notes` の `- Source:` 行にある
- 公式の region のページは、Rust のコードブロック 2 つに ruby のタグを付けている。本スキルでは rust のタグに直し、`Adapted` 行と Notes に記録した。H1 の "the the" など公式原文の誤記は原文のまま残す
- Windows 向けの PowerShell のタブ（ログの `RUST_LOG`）は省略した（Notes の `Dropped languages`）
- 版: ガイドの Document history の最新エントリは 2026-11-10、取得日は 2026-12-02

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| 認証（IAM Identity Center、login credentials の `credentials-login` feature）を設定したい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| 最初の SDK アプリ（`cargo new`、`cargo add aws-config aws-sdk-dynamodb tokio`）を作りたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| SDK の crate 構成（`aws-config`、`aws-sdk-<service>`、Tokio）と Smithy crates を知りたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| service client を環境から作る・builder で service 固有の設定を足す（`aws_config::defaults`、`Client::from_conf`）| client-configuration-in-code | [references/client-configuration-in-code/README.md](references/client-configuration-in-code/README.md) |
| 環境変数や shared config による外部設定と、設定の優先順を知りたい | client-configuration-in-code | [references/client-configuration-in-code/README.md](references/client-configuration-in-code/README.md) |
| Region の決まり方（`AWS_REGION`、shared config、IMDS）や `RegionProviderChain` の組み方を知りたい | aws-region | [references/aws-region/README.md](references/aws-region/README.md) |
| credential provider chain の順序、明示的な `credentials_provider`、identity cache を知りたい | credential-providers | [references/credential-providers/README.md](references/credential-providers/README.md) |
| `BehaviorVersion`（`latest()`、`behavior-version-latest` feature）の指定を知りたい | behavior-versions | [references/behavior-versions/README.md](references/behavior-versions/README.md) |
| retry の回数・backoff・adaptive mode（`RetryConfig`）を設定したい | retries | [references/retries/README.md](references/retries/README.md) |
| timeout（`TimeoutConfig`）や stalled stream protection を設定したい | timeouts | [references/timeouts/README.md](references/timeouts/README.md) |
| SDK のログ（`tracing-subscriber`、`RUST_LOG`）を出したい | observability | [references/observability/README.md](references/observability/README.md) |
| endpoint を差し替えたい（`endpoint_url`、`ResolveEndpoint`、DynamoDB local、LocalStack） | client-endpoints | [references/client-endpoints/README.md](references/client-endpoints/README.md) |
| 1 回の operation だけ設定を上書きしたい（`customize()`、`config_override`） | overriding-an-operation-configuration | [references/overriding-an-operation-configuration/README.md](references/overriding-an-operation-configuration/README.md) |
| TLS provider の変更・FIPS・DNS resolver・root CA・post-quantum 鍵交換を設定したい | http | [references/http/README.md](references/http/README.md) |
| リクエスト / レスポンスに処理を挟みたい（`Intercept` trait、`interceptor()`） | interceptors | [references/interceptors/README.md](references/interceptors/README.md) |
| リクエスト送信・ベストプラクティス（fluent builder、`send()`、クライアントの再利用）、並行処理（Tokio のタスク）、presigned URL（`PresigningConfig`）を知りたい | using-the-sdk | [references/using-the-sdk/README.md](references/using-the-sdk/README.md) |
| エラー処理（`SdkError`、`DisplayErrorContext`）・pagination（`into_paginator`）・waiter を使いたい | using-the-sdk | [references/using-the-sdk/README.md](references/using-the-sdk/README.md) |
| unit test（`mockall` / `StaticReplayClient` / `aws-smithy-mocks`）を書きたい | using-the-sdk | [references/using-the-sdk/README.md](references/using-the-sdk/README.md) |
| S3 の Transfer Manager（`aws-s3-transfer`。upload / download / directories / 進捗・キャンセル / 設定）を使いたい | work-with-aws-services | [references/work-with-aws-services/README.md](references/work-with-aws-services/README.md) |
| 最小 TLS バージョンを強制したい | security | [references/security/README.md](references/security/README.md) |

`samples/` と `scripts/` は本スキルに無い。

## 他スキルとの使い分け

- Rust 言語・Cargo・rustc は `rust`。本スキルは AWS SDK for Rust の使い方のみ
- Lambda 関数の開発は `aws-lambda`、AWS CLI のコマンドは `aws-cli`、JavaScript の SDK は `aws-sdk-js`、IAM は `aws-iam`、DynamoDB は `aws-dynamodb`、S3 は `aws-s3`
- 他クラウド・他プラットフォームは `cloudflare-storage` / `gcp-storage` / `supabase`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日を記載）:

- 手書きガイド: AWS SDK for Rust Developer Guide (https://docs.aws.amazon.com/sdk-for-rust/latest/dg/) の Markdown twin、取得 2026-12-02、Document history の最新エントリ 2026-11-10（ドキュメント本文は CC BY-SA 4.0、コードは MIT-0）

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- `docs.aws.amazon.com` のドキュメント本文由来の内容（`references/` の各ページ）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメント中のコード（各ページの fenced code）は MIT-0
- Apache-2.0 の素材（Smithy モデルや botocore 由来のページ）は本スキルの現在の収録範囲に無い。LICENSE.md の Apache-2.0 の章は他の `aws-*` スキルと共通の草案どおり

改変内容: 抜粋、トピック単位のページへの再構成、短い公式ページの統合（best practices・Lambda・unit testing の概要・Amazon S3 の概要・data protection・compliance validation・infrastructure security）、region のコードブロックの言語タグの修正（ruby から rust、`Adapted` 行付き）、PowerShell タブの省略、callout の GitHub alert 記法への変換、Topics 一覧・画像・フィードバックの文の省略、markdownlint に合わせた機械的変更（リンク文字列・強調記号内側の空白の除去、ページ内リンクの絶対 URL 化）。安全性・正しさのために変えたコードは直前に `Adapted (not in the official docs): ...` の行を置く。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
