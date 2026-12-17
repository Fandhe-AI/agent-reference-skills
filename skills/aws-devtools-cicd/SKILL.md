---
name: aws-devtools-cicd
description: >
  AWS (Amazon Web Services) の開発者ツール・CI/CD の API リファレンス。Cloud9、CodeArtifact (GetAuthorizationToken)、CodeBuild (StartBuild)、CodeCatalyst、CodeCommit、CodeConnections、CodeDeploy、CodeGuru Reviewer、CodeGuru Security、CodeGuru Profiler、CodePipeline、CodeStar connections (CreateConnection)、CodeStar Notifications (CreateNotificationRule) の operation・データ型・エラー型、Device Farm のデータ型。IAM アクション・CLI・boto3 行
user-invocable: false
---

# aws-devtools-cicd

AWS (Amazon Web Services) の開発者ツール・CI/CD 系スキル。Smithy モデルから機械生成した API リファレンスを収録する。

- 収録済み: `cloud9`（AWS Cloud9）の全 13 operation とデータ型・エラー型
- 収録済み: `codeartifact`（CodeArtifact）の全 48 operation とデータ型・エラー型
- 収録済み: `codebuild`（AWS CodeBuild）の全 59 operation とデータ型・エラー型
- 収録済み: `codecatalyst`（Amazon CodeCatalyst）の全 38 operation とデータ型・エラー型。`IAM actions` 行は全て `not listed`
- 収録済み: `codecommit`（AWS CodeCommit）の全 80 operation とデータ型・エラー型
- 収録済み: `codeconnections`（AWS CodeConnections）の全 27 operation とデータ型・エラー型
- 収録済み: `codedeploy`（AWS CodeDeploy）の全 47 operation とデータ型・エラー型
- 収録済み: `codeguru-reviewer`（Amazon CodeGuru Reviewer）の全 14 operation とデータ型・エラー型
- 収録済み: `codeguru-security`（Amazon CodeGuru Security）の全 13 operation とデータ型・エラー型
- 収録済み: `codeguruprofiler`（Amazon CodeGuru Profiler）の全 23 operation とデータ型・エラー型
- 収録済み: `codepipeline`（AWS CodePipeline）の全 44 operation とデータ型・エラー型
- 収録済み: `codestar-connections`（AWS CodeStar connections）の全 27 operation とデータ型・エラー型
- 収録済み: `codestar-notifications`（AWS CodeStar Notifications）の全 13 operation とデータ型・エラー型
- 収録済み: `device-farm`（AWS Device Farm）のデータ型のみ（operation は未収録）
- 各 operation に HTTP 要求行・CLI・boto3・IAM actions の行がある
- Cloud9 は新規顧客には提供されていない
- 未収録: `device-farm` の operation、`proton` の API
- 未収録: IAM アクションのページ（`references/iam-actions/`）
- 未収録: 手書きガイド（範囲は未定）

参照本文は英語（Smithy モデルからの生成物）。

## ディレクトリ構成

```text
skills/aws-devtools-cicd/
  SKILL.md
  LICENSE.md
  references/
    api/                     # 機械生成: Smithy モデル
      README.md
      cloud9/ # README.md / operations-1.md / shapes-1.md
      codeartifact/ # README.md / operations-1.md / shapes-1.md
      codebuild/ # README.md / operations-1.md〜operations-2.md / shapes-1.md〜shapes-2.md
      codecatalyst/ # README.md / operations-1.md / shapes-1.md
      codecommit/ # README.md / operations-1.md〜operations-2.md / shapes-1.md〜shapes-2.md
      codeconnections/ # README.md / operations-1.md / shapes-1.md
      codedeploy/ # README.md / operations-1.md / shapes-1.md〜shapes-2.md
      codeguru-reviewer/ # README.md / operations-1.md / shapes-1.md
      codeguru-security/ # README.md / operations-1.md / shapes-1.md
      codeguruprofiler/ # README.md / operations-1.md / shapes-1.md
      codepipeline/ # README.md / operations-1.md / shapes-1.md〜shapes-2.md
      codestar-connections/ # README.md / operations-1.md / shapes-1.md
      codestar-notifications/ # README.md / operations-1.md / shapes-1.md
      device-farm/ # README.md / shapes-1.md
```

`samples/` と `scripts/` は無い。

## 探索手順

1. 下記マッピング表でモデルを探す
2. そのモデルの README.md から目的の operation またはデータ型を特定する
3. 該当ページを Read する

補足:
- operation の見出しは `` ### `CreateRepository` `` の形、データ型・エラー型の見出しは `### <型名>` の形
- operation の入出力・エラーは `operations-N.md`、型は `shapes-N.md`
- `Generated example (not in the official docs)` の要求行はモデル由来。`cloud9/operations-1.md` の例はモデルの `smithy.api#examples` の転記（`Example from the model` 行付き）。`codecatalyst`・`codeconnections`・`codestar-connections`・`codestar-notifications` は `Generated example` 1 件のみ
- `codeguruprofiler` の `IAM actions` 行の接頭辞は `codeguru-profiler:`
- `codeconnections`・`codestar-connections` の `IAM actions` 行には `codeconnections:` と `codestar-connections:` の両方の接頭辞が載る
- `device-farm` は `shapes-1.md` のみで operation は引けない
- `IAM actions` 行は Service Authorization Reference 由来（`not listed` は未記載）

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|---|---|---|
| 収録モデルの索引 | api | [api](references/api/README.md) |
| Cloud9 の開発環境（CreateEnvironmentEC2・DescribeEnvironments）の入出力・エラー・型 | api (cloud9) | [cloud9](references/api/cloud9/README.md) |
| CodeArtifact のドメイン・リポジトリ・パッケージ（CreateRepository・GetAuthorizationToken）の入出力・エラー・型 | api (codeartifact) | [codeartifact](references/api/codeartifact/README.md) |
| CodeBuild のビルドプロジェクト・ビルド・レポート・フリート・Webhook（CreateProject・StartBuild・CreateFleet）の入出力・エラー・型 | api (codebuild) | [codebuild](references/api/codebuild/README.md) |
| CodeCatalyst の開発環境・ワークフロー・ソースリポジトリ（CreateDevEnvironment・StartWorkflowRun）の入出力・エラー・型 | api (codecatalyst) | [codecatalyst](references/api/codecatalyst/README.md) |
| CodeCommit のリポジトリ・ブランチ・コミット・プルリクエスト（CreateRepository・CreateCommit・CreatePullRequest）の入出力・エラー・型 | api (codecommit) | [codecommit](references/api/codecommit/README.md) |
| CodeConnections の接続・ホスト・リポジトリリンク・同期設定（CreateConnection・CreateHost・CreateSyncConfiguration）の入出力・エラー・型 | api (codeconnections) | [codeconnections](references/api/codeconnections/README.md) |
| CodeDeploy のアプリケーション・デプロイメントグループ・デプロイ（CreateApplication・CreateDeployment）の入出力・エラー・型 | api (codedeploy) | [codedeploy](references/api/codedeploy/README.md) |
| CodeGuru Reviewer のリポジトリ関連付け・コードレビュー・推奨事項（AssociateRepository・CreateCodeReview）の入出力・エラー・型 | api (codeguru-reviewer) | [codeguru-reviewer](references/api/codeguru-reviewer/README.md) |
| CodeGuru Security のスキャン・検出結果（CreateScan・CreateUploadUrl・GetFindings）の入出力・エラー・型 | api (codeguru-security) | [codeguru-security](references/api/codeguru-security/README.md) |
| CodeGuru Profiler のプロファイリンググループ・プロファイル・推奨事項（CreateProfilingGroup・GetProfile）の入出力・エラー・型 | api (codeguruprofiler) | [codeguruprofiler](references/api/codeguruprofiler/README.md) |
| CodePipeline のパイプライン・実行・ステージ遷移・Webhook（CreatePipeline・StartPipelineExecution・PutApprovalResult）の入出力・エラー・型 | api (codepipeline) | [codepipeline](references/api/codepipeline/README.md) |
| CodeStar connections の接続・ホスト・リポジトリリンク・同期設定（CreateConnection・CreateHost・CreateRepositoryLink・UpdateSyncBlocker）の入出力・エラー・型 | api (codestar-connections) | [codestar-connections](references/api/codestar-connections/README.md) |
| CodeStar Notifications の通知ルール・ターゲット・購読（CreateNotificationRule・Subscribe・ListEventTypes）の入出力・エラー・型 | api (codestar-notifications) | [codestar-notifications](references/api/codestar-notifications/README.md) |
| Device Farm のデータ型・エラー型（operation は未収録） | api (device-farm) | [device-farm](references/api/device-farm/README.md) |

## 他スキルとの使い分け

- IaC は `aws-cloudformation`・`aws-sam`、AWS CLI 全般は `aws-cli`、IAM 本体は `aws-iam`
- サービス名からの逆引きは `aws-services-index`
- SDK は `aws-sdk-js`・`aws-sdk-python`・`aws-sdk-rust`
- GitHub Actions・GitHub Packages は `github-docs`、Google Cloud の CI/CD・Artifact Registry は `gcp-devops`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。パスは `models/<model>/service/<version>/<model>-<version>.json`、版は `cloud9` 2017-09-23・`codeartifact` 2018-09-22・`codebuild` 2016-10-06・`codecatalyst` 2022-09-28・`codecommit` 2015-04-13・`codeconnections` 2023-12-01・`codedeploy` 2014-10-06・`codeguru-reviewer` 2019-09-19・`codeguru-security` 2018-05-10・`codeguruprofiler` 2019-07-18・`codepipeline` 2015-07-09・`codestar-connections` 2019-12-01・`codestar-notifications` 2019-10-15・`device-farm` 2015-06-23
- operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、`list_<model>.html`（`cloud9`・`codeartifact`・`codebuild`・`codecommit`・`codeconnections`・`codedeploy`・`codeguru-reviewer`・`codeguru-security`・`codeguruprofiler`・`codepipeline`・`codestar-connections`・`codestar-notifications`）。`codecatalyst` は節が無く `not listed`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の `<model>/<version>/service-2.json`（版は上記と同じ。`device-farm` は含まない）から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の `cloud9`・`codeartifact`・`codebuild`・`codecatalyst`・`codecommit`・`codeconnections`・`deploy`・`codeguru-reviewer`・`codeguru-security`・`codeguruprofiler`・`codepipeline`・`codestar-connections`・`codestar-notifications` ページに載るコマンドのみ
- 手書きガイドは未収録

ライセンスの全 文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/api/` ページの「IAM actions」行）は `docs.aws.amazon.com` 由来で CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（ポリシー例、コード例）は MIT-0。現在の収録ページに AWS ドキュメント由来のポリシー例・コード例は無い
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: Markdown 表への変換（Smithy モデルの変換を含む）、トピック単位のページへの再構成、抜粋。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
