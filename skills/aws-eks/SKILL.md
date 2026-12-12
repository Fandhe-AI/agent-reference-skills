---
name: aws-eks
description: >
  AWS (Amazon Web Services) の Amazon EKS (Elastic Kubernetes Service) API。eks-auth の AssumeRoleForPodIdentity (EKS Pod Identity) と、eks モデルのデータ型・エラー型 (Cluster・Nodegroup・Addon・FargateProfile・AccessEntry・PodIdentityAssociation・Credentials)。eks の operation・IAM アクション・ガイドは今後追加。
user-invocable: false
---

# aws-eks

AWS (Amazon Web Services) の Amazon EKS 系スキル。**現時点で収録しているのは `eks-auth` の operation とデータ型、`eks` のデータ型のみ**。

- 収録済み `eks-auth`（Amazon EKS Auth）: operation `AssumeRoleForPodIdentity`（IAM アクション・AWS CLI・boto3 の行を含む）とデータ型・エラー型
- 収録済み `eks`（Amazon Elastic Kubernetes Service）: データ型・エラー型のみ（`shapes-1.md`・`shapes-2.md`）。operation は未収録
- 未収録（今後追加）: `eks` の API operation、IAM アクション（`references/iam-actions/`）、手書きガイド。範囲と時期は未定

参照本文は英語（Smithy モデルからの生成物）。

## ディレクトリ構成

```text
skills/aws-eks/
  SKILL.md
  LICENSE.md                      # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0 / Apache-2.0）
  references/
    api/                          # 機械生成: api-models-aws の Smithy モデル
      README.md
      eks-auth/
        README.md
        operations-1.md           # AssumeRoleForPodIdentity
        shapes-1.md               # データ型・エラー型
      eks/
        README.md                 # データ型のみ（operation は未収録）
        shapes-1.md               # データ型・エラー型（part 1/2）
        shapes-2.md               # データ型・エラー型（part 2/2）
```

`samples/` と `scripts/` は本スキルに無い。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- `AssumeRoleForPodIdentity` → `references/api/eks-auth/README.md` から `operations-1.md`。operation 見出しは `### \`AssumeRoleForPodIdentity\``
- データ型・エラー型 → 各 README から `shapes-N.md` へ。型は `### <型名>` 見出しで引ける
- `eks` の operation はまだ収録していない

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| 収録済みのモデルから目的のものを探したい | api | [references/api/README.md](references/api/README.md) |
| EKS Pod Identity Agent が使う `AssumeRoleForPodIdentity` の入出力・エラー、Credentials・Subject・PodIdentityAssociation 等のデータ型を知りたい | api (eks-auth) | [references/api/eks-auth/README.md](references/api/eks-auth/README.md) |
| クラスター・ノードグループ・アドオン・Fargate プロファイル・アクセスエントリー・Pod Identity association のデータ型、エラー型（構造体・列挙型）を知りたい | api (eks) | [references/api/eks/README.md](references/api/eks/README.md) |

## 他スキルとの使い分け

- IAM / IAM Identity Center / STS（Pod Identity が引き受ける IAM ロールそのもの）は `aws-iam`
- AWS サービス名から担当スキルの逆引きは `aws-services-index`
- Google Cloud の Kubernetes は `gcp-gke`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`models/eks-auth/service/2023-11-26/eks-auth-2023-11-26.json` と `models/eks/service/2017-11-01/eks-2017-11-01.json`
- operation の IAM アクション行: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、`list_eks-auth.html`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の `eks-auth/2023-11-26/service-2.json` から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の `eks-auth` ページに載るコマンドのみ
- 手書きガイドは未収録

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/api/eks-auth/operations-1.md` の「IAM actions」行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する（`docs.aws.amazon.com` の内容を追加収録する際も同様）
- AWS ドキュメントのコードは MIT-0（現在の収録ページにポリシー例・コード例は無い）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、トピック単位のページへの再構成、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
