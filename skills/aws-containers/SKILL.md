---
name: aws-containers
description: >
  AWS (Amazon Web Services) の App Mesh(app-mesh) API・Envoy ベースのサービスメッシュ、App Runner(apprunner) API、ECR(ecr)/ECR Public(ecr-public)・ECS(ecs) API。CreateCluster・CreateMesh・CreateVirtualNode・CreateVirtualService・CreateGatewayRoute・CreateService・StartDeployment・CreateRepository・PutImage・PutLifecyclePolicy・ExecuteCommand・ListTasks 入出力・エラー・データ型、boto3・CLI名・IAMアクション(appmesh:・apprunner:・ecr:・ecr-public:・ecs:)。
user-invocable: false
---

# aws-containers

AWS (Amazon Web Services) のコンテナ系スキル。現時点では API モデル `app-mesh`・`apprunner`・`ecr`・`ecr-public` の全 operation とデータ型と、`ecs` のデータ型と operation の一部を収録する。

- 収録済み: `app-mesh` の 38 operation とデータ型（shapes-1 / shapes-2）
- 収録済み: `apprunner` の 37 operation（operations-1）とデータ型（shapes-1）
- 収録済み: `ecr-public` の operation（operations-1 / operations-2）とデータ型（shapes-1）
- 収録済み: `ecr` の operation（operations-1 / operations-2）とデータ型（shapes-1 / shapes-2）
- 一部収録: `ecs` はデータ型（shapes-1〜shapes-4、全 4 ページ）と operation の一部（`operations-1.md`〜`operations-3.md`、part 1–3/5）。operations-4 / 5 は未収録
- 未収録: IAM アクションのページ（`references/iam-actions/`）と手書きガイド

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
      ecs/                   # operations-1〜operations-3 + shapes-1〜shapes-4
```

`samples/` と `scripts/` は無い。

## 探索手順

1. 下記マッピング表でカテゴリを探す
2. そのカテゴリの README.md から目的のページを特定する
3. 該当ページを Read する

補足:
- operation の入出力・エラー・boto3 名・CLI 名 → 各モデルの `operations-N.md`、型は `shapes-N.md`
- `IAM actions` 行は Service Authorization Reference 由来
- `Generated example (not in the official docs)` の要求行は Smithy モデル由来

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|---|---|---|
| 収録モデルの索引 | api | [api](references/api/README.md) |
| CreateMesh / CreateVirtualNode / CreateVirtualService / CreateGatewayRoute 等 App Mesh の operation、データ型・エラー型 | api (app-mesh) | [app-mesh](references/api/app-mesh/README.md) |
| CreateService / StartDeployment / UpdateService 等 App Runner の operation、データ型・エラー型 | api (apprunner) | [apprunner](references/api/apprunner/README.md) |
| CreateRepository / PutImage / PutLifecyclePolicy / StartImageScan / CreatePullThroughCacheRule 等 ECR の operation、データ型・エラー型 | api (ecr) | [ecr](references/api/ecr/README.md) |
| CreateRepository / PutImage / GetAuthorizationToken 等 ECR Public の operation、データ型・エラー型 | api (ecr-public) | [ecr-public](references/api/ecr-public/README.md) |
| CreateCluster / CreateService / DescribeTasks / DescribeServices / ExecuteCommand / ListTasks 等 ECS の operation（operations-1〜3。4 / 5 は未収録）、データ型（shapes-1〜4） | api (ecs) | [ecs](references/api/ecs/README.md) |

## 他スキルとの使い分け

- IAM 全般は `aws-iam`、サービス名からの担当スキル検索は `aws-services-index`
- Kubernetes（EKS）は `aws-eks`、EC2 は `aws-ec2-compute`
- イメージ・Dockerfile は `docker`
- 他クラウドのコンテナ基盤は `gcp-run`・`gcp-gke`、Cloudflare は `cloudflare-sandbox-containers`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`app-mesh` 2019-01-25・`apprunner` 2020-05-15・`ecr` 2015-09-21・`ecr-public` 2020-10-30・`ecs` 2014-11-13
- 各モデルの `operations-N.md` の `IAM actions` 行: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の `service-2.json` から導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7 の `appmesh`・`apprunner`・`ecr`・`ecr-public`・`ecs` ページに載るコマンドのみ

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（各 `operations-N.md` の `IAM actions` 行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコードは MIT-0（現時点のページには該当するコードは無い）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: Markdown 表への変換（Smithy モデルの変換を含む）、トピック単位のページへの再構成。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
