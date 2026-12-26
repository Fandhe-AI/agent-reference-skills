---
name: aws-sdk-python
description: >
  AWS (Amazon Web Services) の AWS SDK for Python (Boto3 / botocore)。client / resource / session / collections / paginators / waiters、credentials 解決順・~/.aws/config・環境変数・Config、retries 設定 (legacy / standard / adaptive)、ClientError のエラー処理、TLS 1.2 / 1.3、Boto 2・Python 3 からの移行、upgrading notes、コード例 (DynamoDB batch_writer、S3 upload_file・presigned URL、IAM access key)。JS SDK は aws-sdk-js、CLI は aws-cli とは別。
user-invocable: false
---

# aws-sdk-python

AWS (Amazon Web Services) の AWS SDK for Python (Boto3) のユーザーガイドを収録するスキル。**現時点で収録しているのは手書きガイド（2 カテゴリ 34 ページ）**。

- 収録済み: boto3 developer guide 15 ページ（quickstart・clients・resources・collections・session・paginators・configuration・credentials・error-handling・security・What's new・Boto 2（S3）/ Python 3 からの移行・upgrading notes）
- 収録済み: boto3 コード例 19 ページ（DynamoDB の Table / item / batch_writer / query・scan、IAM の user / policy / access key / server certificate / account alias、S3 の bucket / ACL / bucket policy / CORS / static web host / PrivateLink と Multi-Region Access Points / upload・download / presigned URL / TransferConfig）
- 未収録（今後追加）: API リファレンス
- 収録しない: Extensibility guide（events）・Retries・Boto 2 からの移行の Amazon EC2 編（migrationec2）。原文の書き換えを求めるレビュー指摘が Notes の補足で収束しなかったため除外（2026-12-03 のユーザー判断）。retry の設定項目は configuration に残る
- 収録しない: boto3 の CloudWatch / EC2 / KMS / Secrets Manager / SES / SQS のコード例（決定により波 1 の DynamoDB / IAM / S3 のみ）

参照本文は英語（boto3 リポジトリの reStructuredText の転記）。reStructuredText の行内記法（`:ref:` / `:py:meth:` のロール、`` `text <url>`_ `` のリンク、二重バッククォートのリテラル）は原文のまま残してある。

## ディレクトリ構成

```text
skills/aws-sdk-python/
  SKILL.md
  LICENSE.md                      # ライセンス・帰属表示
  references/
    boto3-developer-guide/        # boto3 ユーザーガイド 15 ページ
    boto3-examples/               # boto3 コード例 19 ページ（DynamoDB / IAM / S3）
```

## 探索手順

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. カテゴリの README.md で目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| インストール、client / resource の作成、session、credentials・Region・Config・retries 設定・paginators・waiters・エラー処理・TLS の設定、Boto 2 / Python 3 からの移行、バージョンアップ時の注意を知りたい | boto3-developer-guide | [references/boto3-developer-guide/README.md](references/boto3-developer-guide/README.md) |
| DynamoDB・IAM・S3 を boto3 で操作するコード例（Table / item・batch_writer、access key / policy、upload_file / download_file・TransferConfig・presigned URL・bucket policy・CORS）を知りたい | boto3-examples | [references/boto3-examples/README.md](references/boto3-examples/README.md) |

`samples/` と `scripts/` は本スキルに無い。

## 他スキルとの使い分け

- AWS SDK for JavaScript v3 は `aws-sdk-js`、AWS CLI のコマンドは `aws-cli`
- S3 / DynamoDB / IAM の API は `aws-s3` / `aws-dynamodb` / `aws-iam`。Google Cloud の Python クライアントは `gcp-client-libraries`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日を記載）:

- boto3 ユーザーガイド: boto/boto3 1.45.7 の `docs/source/guide/*.rst`（Apache-2.0、LICENSE.md の 6 章）、取得 2026-12-24（2026-12-26 に最新の 1.45.8 と比較し、guide に差分が無いことを確認）。各ページの `source:` は `docs.aws.amazon.com/boto3/latest/guide/<file>.html`

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- 現在の収録ページは boto3 リポジトリの reStructuredText（Apache-2.0）由来。`docs.aws.amazon.com` のドキュメント本文を使う他の `aws-*` スキルの CC BY-SA 4.0（本文）・MIT-0（コード）の章は、共通の草案どおり LICENSE.md に含む

改変内容: reStructuredText から Markdown への機械的変換（見出し、literal block から fenced code、directive から GitHub alert、grid table から Markdown 表）、行内記法の残置、同スキル内からのコードの転記（`Snippet taken from` 行付き）、正しさのための例の修正（`Adapted (not in the official docs)` 行付き）、画像・リンク一覧の省略、短いページの統合（S3 の Multi-Region Access Points は PrivateLink のページに節として統合）、秘密情報を表示しないための例の修正（IAM の `create_access_key` の出力）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
