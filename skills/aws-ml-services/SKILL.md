---
name: aws-ml-services
description: >
  AWS (Amazon Web Services) の機械学習・AI サービス。現時点の収録は Amazon Comprehend (comprehend) のデータ型・enum・エラー型 (Entity・PiiEntity・SentimentScore・DocumentClassifierProperties)。comprehend の operation、他の機械学習・AI 系モデル、IAM アクション、ガイドは未収録。
user-invocable: false
---

# aws-ml-services

AWS (Amazon Web Services) の機械学習・AI サービス向けスキル。**現時点で収録しているのは `comprehend`（Amazon Comprehend）のデータ型・エラー型のみ**。

- 収録済み: `comprehend` のデータ型・enum・エラー型（`shapes-1.md` と `shapes-2.md`）。operation は未収録
- 未収録: `comprehend` の operation、他の機械学習・AI 系モデル、IAM アクション（`references/iam-actions/`）
- 手書きガイド: 未収録（範囲は未定）

参照本文は英語（Smithy モデルからの生成物）。

## ディレクトリ構成

```text
skills/aws-ml-services/
  SKILL.md
  LICENSE.md
  references/
    api/
      README.md
      comprehend/
        README.md
        shapes-1.md
        shapes-2.md
```

`samples/` と `scripts/` は本スキルに無い。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- `comprehend` のデータ型・enum・エラー型は `shapes-1.md` / `shapes-2.md` の `### <型名>` で引ける
- operation は未収録

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| 収録済みのモデルから目的のものを探したい | api | [references/api/README.md](references/api/README.md) |
| Amazon Comprehend のエンティティ・PII・感情分析・文書分類・カスタムモデル（flywheel）などのデータ型、enum、エラー型を知りたい | api (comprehend) | [references/api/comprehend/README.md](references/api/comprehend/README.md) |

## 他スキルとの使い分け

- 基盤モデル・Bedrock Agents・AgentCore は `aws-bedrock`
- IAM のポリシー・ロールは `aws-iam`
- AWS サービス名から担当スキルの逆引きは `aws-services-index`
- Python からの呼び出しは `aws-sdk-python`
- Google Cloud 側は `gcp-agent-platform-ml`・`gcp-ai-apis`

## 出典・ライセンス・改変

出典（各ページの `source:` に pin を記載）:

- データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`models/comprehend/service/2017-11-27/comprehend-2017-11-27.json`
- Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、CC BY-SA 4.0）由来の `IAM actions` 行と `references/iam-actions/`: operation ページと一緒にまだ未収録
- boto3 メソッド名と AWS CLI コマンド名: operation ページに載る内容で、現時点では未収録

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- `docs.aws.amazon.com` の本文由来の内容は CC BY-SA 4.0。現時点の収録ページに該当する本文は無いが、将来追加する分は本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコードは MIT-0（現時点の収録ページに AWS ドキュメント由来のコード例・ポリシー例は無い）
- コードブロックは Smithy モデル JSON の逐語スニペット（Apache-2.0。NOTICE とライセンス本文は `LICENSE.md` に収録）のみ

改変内容: 抜粋、トピック単位のページへの再構成、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
