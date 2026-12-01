---
name: aws-iam
description: >
  AWS (Amazon Web Services) の IAM / STS (AWS Security Token Service)。AssumeRole・GetSessionToken・GetCallerIdentity・AssumeRoleWithWebIdentity・AssumeRoleWithSAML 等 12 operation の表、IAM アクション (sts:*)・リソース型・condition key・アクセスレベル・ARN 形式、データ型、boto3 メソッド名・AWS CLI コマンド名。
user-invocable: false
---

# aws-iam

AWS (Amazon Web Services) の IAM / STS 系スキル。**現時点で収録しているのは STS (AWS Security Token Service) のみ**。

- 収録済み: STS の API operation 表（12 operation）とデータ型（Smithy モデル由来）、STS の IAM アクション 18 件（アクション・説明・アクセスレベル・リソース型・condition key・operation と IAM アクションの対応・ポリシー例）
- 未収録（今後追加）: IAM ポリシー文法、ポリシー評価ロジック、IAM ロール、IAM Identity Center、Organizations SCP
- `aws-services-index`（AWS サービス名 → 担当スキルの逆引き）を別スキルとして追加予定

参照本文は英語（Smithy モデルおよび Service Authorization Reference からの生成物）。

## ディレクトリ構成

```text
skills/aws-iam/
  SKILL.md
  LICENSE.md                      # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0 / Apache-2.0）
  references/
    api/                          # 機械生成: api-models-aws の Smithy モデル
      README.md
      sts/
        README.md                 # operation 一覧（12）
        operations-1.md           # operation の入力・出力・エラー・IAM アクション・boto3 / CLI 名
        shapes-1.md               # データ型・エラー型
    iam-actions/                  # 機械生成: Service Authorization Reference
      README.md
      sts.md                      # sts: プレフィックスのアクション・リソース型・condition key
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- operation の入力・出力・エラー → `references/api/sts/README.md` から `operations-1.md` のアンカーへ。型の定義は `shapes-1.md`
- IAM ポリシーに書くアクション名（`sts:AssumeRole` 等）・リソース ARN・condition key → `references/iam-actions/sts.md`
- ページ内の `Generated example (not in the official docs)` の要求行は、モデルの protocol と HTTP バインディングから組み立てたもので値を含まない。`Snippet taken from <URL>` は、その URL の公式ドキュメントから借りたポリシー例（verbatim）
- STS の operation はすべて IAM アクションを持つとは限らない。`not listed` はドキュメントが対応を記載していないことを示す

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| STS の API 一覧から operation（AssumeRole・GetCallerIdentity 等）を探したい | api | [references/api/README.md](references/api/README.md) |
| AssumeRole / GetSessionToken / AssumeRoleWithWebIdentity / AssumeRoleWithSAML の入力・出力・エラーを知りたい | api (sts) | [references/api/sts/README.md](references/api/sts/README.md) |
| operation の boto3 メソッド名・AWS CLI コマンド名を知りたい | api (sts) | [references/api/sts/README.md](references/api/sts/README.md) |
| STS のデータ型（Credentials・AssumedRoleUser 等）やエラー型を知りたい | api (sts) | [references/api/sts/README.md](references/api/sts/README.md) |
| ポリシーに書く `sts:*` アクションのアクセスレベル・リソース型・ARN を知りたい | iam-actions | [references/iam-actions/README.md](references/iam-actions/README.md) |
| STS で使える condition key とその型を知りたい | iam-actions | [references/iam-actions/README.md](references/iam-actions/README.md) |
| operation に必要な IAM アクションを知りたい | iam-actions | [references/iam-actions/README.md](references/iam-actions/README.md) |

`samples/` と `scripts/` は本スキルに無い。

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。STS は `models/sts/service/2011-06-15/sts-2011-06-15.json`
- IAM アクション・リソース型・condition key・operation と IAM アクションの対応: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）。ポリシー例は IAM ユーザーガイドの該当ページ（取得 2026-12-01、コードは MIT-0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の `service-2.json` から、botocore の `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の STS ページに載るコマンドのみ

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/iam-actions/` と、`references/api/` ページの「IAM actions」行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（ポリシー例）は MIT-0
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、トピック単位のページへの再構成、短縮、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。安全性・正しさのために変えたコードは直前に `Adapted (not in the official docs): ...` の行を置く。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
