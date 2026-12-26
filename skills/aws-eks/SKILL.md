---
name: aws-eks
description: >
  AWS (Amazon Web Services) の Amazon EKS (Elastic Kubernetes Service) API。eks-auth の AssumeRoleForPodIdentity (EKS Pod Identity) と、eks モデルの operation (CreateCluster・CreateNodegroup・UpdateClusterVersion・CreateAddon) とデータ型・エラー型 (Cluster・Nodegroup・Addon・FargateProfile・AccessEntry・PodIdentityAssociation・Credentials)。eks / eks-auth / eks-mcp の IAM アクション。
user-invocable: false
---

# aws-eks

AWS (Amazon Web Services) の Amazon EKS 系スキル。**機械生成分（`references/api/` の 2 モデルと `references/iam-actions/` の 3 prefix）はすべて収録済み**。

- 収録済み `eks-auth`（Amazon EKS Auth）: operation `AssumeRoleForPodIdentity`（IAM アクション・AWS CLI・boto3 の行を含む）とデータ型・エラー型
- 収録済み `eks`（Amazon Elastic Kubernetes Service）: operation（`operations-1.md`・`operations-2.md`）とデータ型・エラー型（`shapes-1.md`・`shapes-2.md`）
- 収録済み IAM アクション: `references/iam-actions/` の `eks`・`eks-auth`・`eks-mcp`。`eks-mcp` は Amazon EKS MCP Server の IAM prefix で、API モデルは無い
- 未収録: 手書きガイド。範囲は未定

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
        README.md
        operations-1.md           # operation（part 1/2）
        operations-2.md           # operation（part 2/2）
        shapes-1.md               # データ型・エラー型（part 1/2）
        shapes-2.md               # データ型・エラー型（part 2/2）
    iam-actions/                  # 機械生成: Service Authorization Reference
      README.md
      eks.md
      eks-auth.md
      eks-mcp.md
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
- `eks` の operation → `references/api/eks/README.md` から `operations-1.md` / `operations-2.md`。見出しは `### \`OperationName\``
- IAM アクション → `references/iam-actions/README.md` から prefix のページへ

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| 収録済みのモデルから目的のものを探したい | api | [references/api/README.md](references/api/README.md) |
| EKS Pod Identity Agent が使う `AssumeRoleForPodIdentity` の入出力・エラー、Credentials・Subject・PodIdentityAssociation 等のデータ型を知りたい | api (eks-auth) | [references/api/eks-auth/README.md](references/api/eks-auth/README.md) |
| クラスター・ノードグループ・アドオン・Fargate プロファイル・アクセスエントリー・Pod Identity association・アップデート・インサイトの operation と、データ型、エラー型（構造体・列挙型）を知りたい | api (eks) | [references/api/eks/README.md](references/api/eks/README.md) |
| `eks:` / `eks-auth:` / `eks-mcp:` の IAM アクション・リソース型・condition key、operation と IAM アクションの対応を知りたい | iam-actions | [references/iam-actions/README.md](references/iam-actions/README.md) |

## 他スキルとの使い分け

- IAM / IAM Identity Center / STS（Pod Identity が引き受ける IAM ロールそのもの）は `aws-iam`
- AWS サービス名から担当スキルの逆引きは `aws-services-index`
- EKS のノードを動かす EC2 インスタンス・起動テンプレート等は `aws-ec2-compute`
- Google Cloud の Kubernetes は `gcp-gke`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `b62fee37db08daa9e8155b8217b59c755bf40ea0` または `5f67801665323ce243c208079783ed895324e99a`（ページごと）（Apache-2.0）。`models/eks-auth/service/2023-11-26/eks-auth-2023-11-26.json` と `models/eks/service/2017-11-01/eks-2017-11-01.json`
- IAM アクション（`references/iam-actions/`）と operation の IAM アクション行: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、`list_eks.html`・`list_eks-auth.html`・`list_eks-mcp.html`）の Markdown twin `full.md`、取得 2026-12-01 または 2026-12-23（ページごと）（CC BY-SA 4.0）
- boto3 メソッド名: `boto/botocore` 1.44.15 または 1.45.7（版はページごと。Apache-2.0）の `eks-auth/2023-11-26/service-2.json` と `eks/2017-11-01/service-2.json` から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）または 2.44.7（取得 2026-12-23。ページごと）の `eks-auth`・`eks` ページに載るコマンドのみ
- ポリシー例: Amazon EKS User Guide の `https://docs.aws.amazon.com/eks/latest/userguide/security-iam-id-based-policy-examples.html`（`eks.md`。twin の取得 2026-12-01）、同ガイドの `pod-id-agent-setup.html`（`eks-auth.md`）と `eks-mcp-getting-started.html`（`eks-mcp.md`。`aws iam create-policy` コマンドの一部）（いずれも取得 2026-12-24）（コードは MIT-0）
- 手書きガイドは未収録
- 最新版との照合: 2026-12-26 に `aws/api-models-aws` の commit `2db75858fb10` の tree と Service Authorization Reference の `full.md`（同日取得）を比較し、担当モデル・prefix に差分なし（ページの版表記・pin は取得元のまま）

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/iam-actions/` と、operation ページ `references/api/eks-auth/operations-1.md`・`references/api/eks/operations-1.md`・`operations-2.md` の「IAM actions」行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する（`docs.aws.amazon.com` の内容を追加収録する際も同様）
- AWS ドキュメントのコードは MIT-0（`references/iam-actions/` の 3 ページのポリシー例を EKS User Guide から転記）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: `Snippet taken from` による転記、抜粋、トピック単位のページへの再構成、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
