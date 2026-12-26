---
name: aws-containers
description: >
  AWS (Amazon Web Services) の App Mesh (app-mesh) API・Envoy ベースのサービスメッシュ、App Runner (apprunner) API、ECR / ECR Public (ecr-public)・ECS API・型。CreateMesh・CreateVirtualNode・CreateVirtualService・CreateGatewayRoute・CreateService・StartDeployment・CreateRepository・PutImage・PutLifecyclePolicy・ExecuteCommand・ListTasks、boto3・CLI 名・IAM アクション (appmesh:・appmesh-preview:・apprunner:・ecr:・ecr-public:・ecs:・ecs-mcp:)
user-invocable: false
---

# aws-containers

AWS (Amazon Web Services) のコンテナ系スキル。API モデル `app-mesh`・`apprunner`・`ecr`・`ecr-public`・`ecs` の全 operation とデータ型と、IAM アクションを収録する。

- 収録済み: `app-mesh` の 38 operation とデータ型（shapes-1 / shapes-2）
- 収録済み: `apprunner` の 37 operation（operations-1）とデータ型（shapes-1）
- 収録済み: `ecr-public` の operation（operations-1 / operations-2）とデータ型（shapes-1）
- 収録済み: `ecr` の operation（operations-1 / operations-2）とデータ型（shapes-1 / shapes-2）
- 収録済み: `ecs` の operation（operations-1〜operations-5）とデータ型（shapes-1〜shapes-4）
- 収録済み: IAM アクション（`references/iam-actions/` の `appmesh`・`appmesh-preview`・`apprunner`・`ecr`・`ecr-public`・`ecs`・`ecs-mcp`）。`appmesh-preview` と `ecs-mcp` は API モデルを持たない IAM prefix
- 未収録: 手書きガイド（範囲は未定）

参照本文は英語。

## ディレクトリ構成

```text
skills/aws-containers/
  SKILL.md
  LICENSE.md
  references/
    api/                     # 機械生成: Smithy モデル
      README.md
      app-mesh/              # operations-1 + shapes-1 / shapes-2
      apprunner/             # operations-1 + shapes-1
      ecr/                   # operations-1 / operations-2 + shapes-1 / shapes-2
      ecr-public/            # operations-1 / operations-2 + shapes-1
      ecs/                   # operations-1〜operations-5 + shapes-1〜shapes-4
    iam-actions/             # 機械生成: Service Authorization Reference
      README.md
      appmesh.md
      appmesh-preview.md
      apprunner.md
      ecr.md
      ecr-public.md
      ecs.md
      ecs-mcp.md
```

`samples/` と `scripts/` は無い。

## 探索手順

1. 下記マッピング表でカテゴリを探す
2. そのカテゴリの README.md から目的のページを特定する
3. 該当ページを Read する

補足:
- operation の入出力・エラー・boto3 名・CLI 名 → 各モデルの `operations-N.md`、型は `shapes-N.md`
- `IAM actions` 行は Service Authorization Reference 由来
- IAM ポリシーの Action・リソースタイプ・condition key → `references/iam-actions/<prefix>.md`
- `Generated example (not in the official docs)` の要求行は Smithy モデル由来

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|---|---|---|
| 収録モデルの索引 | api | [api](references/api/README.md) |
| CreateMesh / CreateVirtualNode / CreateVirtualService / CreateGatewayRoute 等 App Mesh の operation、データ型・エラー型 | api (app-mesh) | [app-mesh](references/api/app-mesh/README.md) |
| CreateService / StartDeployment / UpdateService 等 App Runner の operation、データ型・エラー型 | api (apprunner) | [apprunner](references/api/apprunner/README.md) |
| CreateRepository / PutImage / PutLifecyclePolicy / StartImageScan / CreatePullThroughCacheRule 等 ECR の operation、データ型・エラー型 | api (ecr) | [ecr](references/api/ecr/README.md) |
| CreateRepository / PutImage / GetAuthorizationToken 等 ECR Public の operation、データ型・エラー型 | api (ecr-public) | [ecr-public](references/api/ecr-public/README.md) |
| CreateCluster / CreateService / DescribeTasks / DescribeServices / ExecuteCommand / ListTasks / RunTask / StopTask / RegisterTaskDefinition / UpdateService / UpdateCluster 等 ECS の operation（operations-1〜5）、データ型（shapes-1〜4） | api (ecs) | [ecs](references/api/ecs/README.md) |
| IAM ポリシーの Action・リソースタイプ・condition key（`appmesh`・`appmesh-preview`・`apprunner`・`ecr`・`ecr-public`・`ecs`・`ecs-mcp`） | iam-actions | [iam-actions](references/iam-actions/README.md) |

## 他スキルとの使い分け

- IAM 全般は `aws-iam`、サービス名からの担当スキル検索は `aws-services-index`
- Kubernetes（EKS）は `aws-eks`、EC2 は `aws-ec2-compute`
- イメージ・Dockerfile は `docker`
- 他クラウドのコンテナ基盤は `gcp-run`・`gcp-gke`、Cloudflare は `cloudflare-sandbox-containers`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `b62fee37db08daa9e8155b8217b59c755bf40ea0` または `5f67801665323ce243c208079783ed895324e99a`（ページごと）（Apache-2.0）。`app-mesh` 2019-01-25・`apprunner` 2020-05-15・`ecr` 2015-09-21・`ecr-public` 2020-10-30・`ecs` 2014-11-13
- `references/iam-actions/` と各モデルの `operations-N.md` の `IAM actions` 行: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`）の `list_appmesh.html`・`list_appmesh-preview.html`・`list_apprunner.html`・`list_ecr.html`・`list_ecr-public.html`・`list_ecs.html`・`list_ecs-mcp.html`（Markdown twin）、取得 2026-12-01 または 2026-12-23（ページごと）（CC BY-SA 4.0）
- `iam-actions/appmesh.md` のポリシー例: App Mesh User Guide `security_iam_id-based-policy-examples`、取得 2026-12-01（コードは MIT-0）
- `iam-actions/ecs.md` のポリシー例: IAM User Guide `reference_policies_condition_examples-single-valued-context-keys`、取得 2026-12-01（コードは MIT-0）
- `iam-actions/ecs-mcp.md` のポリシー例: Amazon ECS Developer Guide `ecs-mcp-getting-started`、取得 2026-12-01（コードは MIT-0）
- `iam-actions/apprunner.md`・`ecr.md`・`ecr-public.md` のポリシー例: AWS App Runner Developer Guide `security_iam_id-based-policy-examples`、Amazon ECR User Guide `repository-policies`、Amazon ECR Public User Guide `public-registry-settings-iam`、取得 2026-12-24（コードは MIT-0）
- boto3 メソッド名: `boto/botocore` 1.44.15 または 1.45.7（版はページごと。Apache-2.0）の `service-2.json` から導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7 または 2.44.7（ページごと）の `appmesh`・`apprunner`・`ecr`・`ecr-public`・`ecs` ページに載るコマンドのみ
- 最新版との照合: 2026-12-26 に `aws/api-models-aws` の commit `2db75858fb10` の tree と Service Authorization Reference の `full.md`（同日取得）を比較し、担当モデル・prefix に差分なし（ページの版表記・pin は取得元のまま）

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/iam-actions/` と各 `operations-N.md` の `IAM actions` 行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコードは MIT-0（`iam-actions/` の `appmesh-preview.md` 以外の 6 ページのポリシー例が該当。`appmesh-preview.md` は公式の例が見つからず、`## Notes` に理由を記載）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: Markdown 表への変換（Smithy モデルの変換を含む）、トピック単位のページへの再構成、`Snippet taken from` による転記、抜粋。`references/iam-actions/` のポリシー例は、プレースホルダーを囲む `{{` `}}` を除去（対象のページには Adapted 行を記載）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
