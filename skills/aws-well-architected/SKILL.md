---
name: aws-well-architected
description: >
  AWS (Amazon Web Services) の AWS Well-Architected Tool API (wellarchitected)。ワークロードのレビュー、マイルストーン、レンズ、レビューテンプレート、プロファイルの operation (CreateWorkload・CreateMilestone・GetLensReview・ExportLens・GetConsolidatedReport・ImportLens・ListWorkloads・UpdateAnswer・UpgradeLensReview) とデータ型・エラー型。IAM アクション・CLI・boto3 行を含む。wellarchitected の IAM アクション・リソース型・condition key。Well-Architected Framework のガイダンスは未収録。
user-invocable: false
---

# aws-well-architected

AWS (Amazon Web Services) の AWS Well-Architected Tool 系スキル。機械生成分（`references/api/` の 1 モデルと `references/iam-actions/` の 1 prefix）はすべて収録済み。

- 収録済み `wellarchitected`（AWS Well-Architected Tool）:
  - operation は `operations-1.md`〜`operations-3.md`（合計 112 operation）。各 operation の AWS CLI・boto3・IAM アクションの行を含む
  - データ型・エラー型は `shapes-1.md`・`shapes-2.md`
- 収録済み IAM アクション: `references/iam-actions/wellarchitected.md`（IAM アクション 114 件・リソース型 6 件・condition key 4 件）
- 未収録: 手書きガイド、Well-Architected Framework のガイダンス（柱・レンズ・ベストプラクティス）。範囲は未定

参照本文は英語（Smithy モデル・Service Authorization Reference からの生成物）。

## ディレクトリ構成

```text
skills/aws-well-architected/
  SKILL.md
  LICENSE.md                      # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0 / Apache-2.0）
  references/
    api/                          # 機械生成: api-models-aws の Smithy モデル
      README.md
      wellarchitected/
        README.md
        operations-1.md           # AssociateLenses から GetReviewTemplateAnswer まで
        operations-2.md           # GetReviewTemplateLensReview から UpdateWorkloadShare まで
        operations-3.md           # UpgradeLensReview から UpgradeReviewTemplateLensReview まで
        shapes-1.md               # データ型・エラー型（part 1/2）
        shapes-2.md               # データ型・エラー型（part 2/2）
    iam-actions/                  # 機械生成: Service Authorization Reference
      README.md
      wellarchitected.md
```

`samples/` と `scripts/` は本スキルに無い。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- operation 見出しは `` ### `CreateWorkload` `` の形式、データ型は `### <型名>` 見出しで引ける
- `wellarchitected` の operation は README から `operations-1.md`〜`operations-3.md` へ辿る
- IAM アクションは `references/iam-actions/README.md` から prefix のページへ辿る

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| 収録済みのモデルから目的のものを探したい | api | [references/api/README.md](references/api/README.md) |
| ワークロード・マイルストーン・レンズレビュー・レビューテンプレートの operation（入出力・エラー・CLI・boto3・IAM アクション）とデータ型を知りたい | api (wellarchitected) | [references/api/wellarchitected/README.md](references/api/wellarchitected/README.md) |
| `wellarchitected:` の IAM アクション・リソース型・condition key、operation と IAM アクションの対応を知りたい | iam-actions | [references/iam-actions/README.md](references/iam-actions/README.md) |

## 他スキルとの使い分け

- AWS サービス名から担当スキルの逆引きは `aws-services-index`
- IAM そのものは `aws-iam`
- Google Cloud の Well-Architected Framework は `gcp-architecture`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `b62fee37db08daa9e8155b8217b59c755bf40ea0` または `5f67801665323ce243c208079783ed895324e99a`（ページごと）（Apache-2.0）。`models/wellarchitected/service/2020-03-31/wellarchitected-2020-03-31.json`
- IAM アクション（`references/iam-actions/`）と operation の IAM アクション行: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、`list_wellarchitected.html`）の Markdown twin `full.md`、取得 2026-12-01 または 2026-12-23（ページごと）（CC BY-SA 4.0）
- boto3 メソッド名: `boto/botocore` 1.44.15 または 1.45.7（版はページごと。Apache-2.0）の `wellarchitected/2020-03-31/service-2.json` から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）または 2.44.7（取得 2026-12-23。ページごと）の `wellarchitected` ページに載るコマンドのみ
- 手書きガイドは未収録

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/iam-actions/` と、operation ページ `references/api/wellarchitected/operations-1.md`・`operations-2.md`・`operations-3.md` の「IAM actions」行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する（`docs.aws.amazon.com` の内容を追加収録する際も同様）
- AWS ドキュメントのコードは MIT-0（`references/iam-actions/wellarchitected.md` のポリシー例。AWS Well-Architected Tool User Guide の `security_iam_id-based-policy-examples` から転記、取得 2026-12-24）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、トピック単位のページへの再構成、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
