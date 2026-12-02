---
name: aws-sdk-js
description: >
  AWS (Amazon Web Services) の AWS SDK for JavaScript v3 (@aws-sdk/client-*, Node.js/ブラウザ/React Native)。v2 移行(aws-sdk-js-codemod)・認証(IAM Identity Center/credential provider chain/fromSSO/fromIni/Cognito Identity)・Region・maxSockets/keep-alive/proxy/証明書・CORS・webpack・service object(Client+Command の send)・async/await/promise/callback・logger・S3 checksum・コード例(SES/SNS)。Bedrock provider は vercel-ai-sdk と別。
user-invocable: false
---

# aws-sdk-js

AWS (Amazon Web Services) の AWS SDK for JavaScript v3 Developer Guide を収録するスキル。**現時点で収録しているのは手書きガイドの第 1〜3 部（12 カテゴリ 46 ページ）**。

- 収録済み: 下のディレクトリ構成の 12 カテゴリ（概要・認証・SDK の設定・service object・非同期呼び出し・リクエスト / レスポンス・JSON・ログ・DynamoDB の account-based endpoints・S3 checksum・サービス別のコード例）
- 未収録（今後追加）: 残りのガイド（v3 への移行の詳細、セキュリティ、Lambda・Lex のチュートリアルなど）。`@aws-sdk/client-*` の API リファレンスは対象外で、各パッケージの API は AWS SDK for JavaScript v3 API Reference を参照する
- `aws-services-index`（サービス名の逆引き）を別スキルとして追加予定

参照本文は英語（docs.aws.amazon.com の Markdown twin の転記）。

## ディレクトリ構成

```text
skills/aws-sdk-js/
  SKILL.md
  LICENSE.md                                  # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0）
  references/
    overview/                                 # SDK の概要、セットアップ、v2 → v3 移行（codemod）
    get-started/                              # SDK の認証（IAM Identity Center）、Node.js / ブラウザ / React Native の入門
    configure-the-sdk-for-javascript/         # service 単位の設定、Region、credentials、Node.js の接続設定、CORS、webpack
    create-and-call-service-objects/          # client と Command の send、@smithy/types
    call-services-asynchronously/             # async/await、promise、callback
    create-service-client-requests/           # request の送り方
    handle-service-client-responses/          # レスポンスとエラー処理
    work-with-json/                           # JSON と引数
    logging-aws-sdk-for-javascript-calls/     # logger、middleware ログ
    use-aws-account-based-endpoints-with/     # DynamoDB の accountIdEndpointMode
    amazon-s3-checksums/                      # S3 の ChecksumAlgorithm
    code-examples-subset-with-guidance/       # サービス別のコード例、ES6 / CommonJS、EC2 上の Node.js
```

各カテゴリに `README.md`（索引表）がある。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- 公式ガイドの短いページは、関連するページの `###` の節に統合してある（例: EC2 の IAM role と Lambda の execution role は `setting-credentials-node.md`、ブラウザの credentials は `loading-browser-credentials-cognito.md`、SDK Builder は `webpack.md`）。統合した URL は統合先の `## Notes` の `- Source:` 行にある
- コードの無い公式ページには、同じスキルの関連ページから転記した例を `Snippet taken from <URL>` の行付きで置いてある（`setting-credentials.md`・`setting-credentials-node.md`・`calling-services-asynchronously.md`・`sdk-code-samples.md`）
- 公式の誤記や食い違い（React Native の入門の IAM ポリシーなど）は原文のまま残し、`## Notes` に書く
- コード例のカテゴリでは、サービスの索引ページを個別ページの `###` の節に統合してある（統合した URL は Notes の `- Source:` 行）。nvm の `curl | bash` は 3 段に分け、SNS の出力例の実在風の値はプレースホルダー化した（Adapted）
- 版の条件: DynamoDB の account-based endpoints は 3.656.0 以上、S3 の CRC32 既定は 3.729.0 以降
- 版: ガイドの Document history の最新エントリは 2025-04-10、取得日は 2026-12-02

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| SDK の概要・Node.js / ブラウザでの使い方・Amplify との関係を知りたい | overview | [references/overview/README.md](references/overview/README.md) |
| `npm install @aws-sdk/client-<service>` とクライアントの読み込み（import）を知りたい | overview | [references/overview/README.md](references/overview/README.md) |
| v2 から v3 へ移行したい（aws-sdk-js-codemod、modular packages、middleware stack、`.send` と Command） | overview | [references/overview/README.md](references/overview/README.md) |
| IAM Identity Center（`aws sso login`、shared config の `sso_session`）で SDK を認証したい | get-started | [references/get-started/README.md](references/get-started/README.md) |
| Node.js / ブラウザ / React Native で S3 を呼ぶ入門のサンプルを動かしたい | get-started | [references/get-started/README.md](references/get-started/README.md) |
| service 単位の設定（Region・maxAttempts をクライアントの constructor に渡す）を知りたい | configure-the-sdk-for-javascript | [references/configure-the-sdk-for-javascript/README.md](references/configure-the-sdk-for-javascript/README.md) |
| Region の決め方（constructor・`AWS_REGION`・shared config の優先順）を知りたい | configure-the-sdk-for-javascript | [references/configure-the-sdk-for-javascript/README.md](references/configure-the-sdk-for-javascript/README.md) |
| credentials の設定（credential provider chain、`fromEnv` / `fromSSO` / `fromIni`、EC2 / Lambda のロール、Cognito Identity）を知りたい | configure-the-sdk-for-javascript | [references/configure-the-sdk-for-javascript/README.md](references/configure-the-sdk-for-javascript/README.md) |
| Node.js の接続設定（maxSockets、keep-alive、proxy、証明書の登録）を知りたい | configure-the-sdk-for-javascript | [references/configure-the-sdk-for-javascript/README.md](references/configure-the-sdk-for-javascript/README.md) |
| ブラウザ向けの CORS 設定・webpack でのバンドルを知りたい | configure-the-sdk-for-javascript | [references/configure-the-sdk-for-javascript/README.md](references/configure-the-sdk-for-javascript/README.md) |
| service object（クライアント）の作成、Command の `send`、`@smithy/types` の型ヘルパーを知りたい | create-and-call-service-objects | [references/create-and-call-service-objects/README.md](references/create-and-call-service-objects/README.md) |
| async/await・promise・callback のどれで呼ぶか、書き方を知りたい | call-services-asynchronously | [references/call-services-asynchronously/README.md](references/call-services-asynchronously/README.md) |
| request の送り方（client 初期化、request object、Command の `send`）を知りたい | create-service-client-requests | [references/create-service-client-requests/README.md](references/create-service-client-requests/README.md) |
| レスポンスの読み方、エラー処理（`e.name` による例外の分岐）を知りたい | handle-service-client-responses | [references/handle-service-client-responses/README.md](references/handle-service-client-responses/README.md) |
| JSON をサービス呼び出しの引数に渡す方法を知りたい | work-with-json | [references/work-with-json/README.md](references/work-with-json/README.md) |
| `logger` や `middlewareStack` で SDK 呼び出しをログ出力したい | logging-aws-sdk-for-javascript-calls | [references/logging-aws-sdk-for-javascript-calls/README.md](references/logging-aws-sdk-for-javascript-calls/README.md) |
| DynamoDB の account-based endpoints（`accountIdEndpointMode`、`AWS_ACCOUNT_ID_ENDPOINT_MODE`）を無効化したい | use-aws-account-based-endpoints-with | [references/use-aws-account-based-endpoints-with/README.md](references/use-aws-account-based-endpoints-with/README.md) |
| S3 の checksum（`ChecksumAlgorithm`、事前計算、`@aws-sdk/lib-storage` の `Upload`）を使いたい | amazon-s3-checksums | [references/amazon-s3-checksums/README.md](references/amazon-s3-checksums/README.md) |
| ES6 の例を CommonJS（`require` / `module.exports`）に変換したい | code-examples-subset-with-guidance | [references/code-examples-subset-with-guidance/README.md](references/code-examples-subset-with-guidance/README.md) |
| MediaConvert / Polly / Redshift / SES / SNS / Transcribe を SDK から呼ぶコード例を知りたい | code-examples-subset-with-guidance | [references/code-examples-subset-with-guidance/README.md](references/code-examples-subset-with-guidance/README.md) |
| EC2 インスタンスに nvm で Node.js を用意したい | code-examples-subset-with-guidance | [references/code-examples-subset-with-guidance/README.md](references/code-examples-subset-with-guidance/README.md) |

`samples/` と `scripts/` は本スキルに無い。

## 他スキルとの使い分け

- Vercel AI SDK の Amazon Bedrock provider（`@ai-sdk/amazon-bedrock`）は `vercel-ai-sdk`。本スキルは AWS SDK for JavaScript v3 そのもの
- AWS CLI のコマンドは `aws-cli`、S3 Control API は `aws-s3`、IAM は `aws-iam`、Lambda は `aws-lambda`、DynamoDB は `aws-dynamodb`、CloudFormation は `aws-cloudformation`
- 他クラウド・他プラットフォームは `cloudflare-storage` / `gcp-storage` / `supabase` / `cloudflare-workers` / `vercel` / `gcp-run`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日を記載）:

- 手書きガイド: AWS SDK for JavaScript v3 Developer Guide (https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/) の Markdown twin、取得 2026-12-02、Document history の最新エントリ 2025-04-10（ドキュメント本文は CC BY-SA 4.0、コードは MIT-0）

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- `docs.aws.amazon.com` のドキュメント本文由来の内容（`references/` の各ページ）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメント中のコード（各ページの fenced code）は MIT-0
- Apache-2.0 の素材（Smithy モデルや botocore 由来のページ）は本スキルの現在の収録範囲に無い。LICENSE.md の Apache-2.0 の章は他の `aws-*` スキルと共通の草案どおり

改変内容: 抜粋、トピック単位のページへの再構成、短い公式ページの統合、コードの無いページへの同スキル内からのコードの転記（`Snippet taken from` 行付き）、安全性のための例の置き換え（`curl | bash` の分割、出力例の実在値のプレースホルダー化）、callout の GitHub alert 記法への変換、Topics 一覧・画像・フィードバックの文の省略、markdownlint に合わせた機械的変更（リンク文字列・強調記号内側の空白の除去、ページ内リンクの絶対 URL 化）。安全性・正しさのために変えたコードは直前に `Adapted (not in the official docs): ...` の行を置く。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
