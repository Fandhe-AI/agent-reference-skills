---
name: aws-devtools-cicd
description: >
  AWS (Amazon Web Services) の開発者ツール・CI/CD の API リファレンス。Cloud9 (CreateEnvironmentEC2)、CodeArtifact (GetAuthorizationToken)、CodeBuild (StartBuild)、CodeCatalyst (CreateDevEnvironment)、CodeCommit (CreatePullRequest・GetFile)、CodeConnections、CodeDeploy (CreateDeployment)、CodeGuru Reviewer (CreateCodeReview)、CodeGuru Security (CreateScan) の operation・データ型・エラー型、CodeGuru Profiler のデータ型。IAM アクション・CLI・boto3 行
user-invocable: false
---

# aws-devtools-cicd

AWS (Amazon Web Services) の開発者ツール・CI/CD 系スキル。Smithy モデルから機械生成した API リファレンスを収録する。

- 収録済み: `cloud9`（AWS Cloud9）の全 13 operation とデータ型・エラー型
- 収録済み: `codeartifact`（CodeArtifact）の全 48 operation とデータ型・エラー型
- 収録済み: `codebuild`（AWS CodeBuild）の全 59 operation とデータ型・エラー型
- 収録済み: `codecatalyst`（Amazon CodeCatalyst）の全 38 operation とデータ型・エラー型。全 operation の `IAM actions` 行は `not listed`（Service Authorization Reference に節が無い）
- 収録済み: `codecommit`（AWS CodeCommit）の全 80 operation とデータ型・エラー型
- 収録済み: `codeconnections`（AWS CodeConnections）の全 27 operation とデータ型・エラー型
- 収録済み: `codedeploy`（AWS CodeDeploy）の全 47 operation とデータ型・エラー型
- 収録済み: `codeguru-reviewer`（Amazon CodeGuru Reviewer）の全 14 operation とデータ型・エラー型
- 収録済み: `codeguru-security`（Amazon CodeGuru Security）の全 13 operation とデータ型・エラー型
- 収録済み: `codeguruprofiler`（Amazon CodeGuru Profiler）の全 23 operation とデータ型・エラー型
- 収録済み: `codepipeline`（AWS CodePipeline）の全 44 operation とデータ型・エラー型
- 各 operation に HTTP 要求行・CLI・boto3・IAM actions の行がある
- Cloud9 は新規顧客には提供されていない（各ページの説明どおり）
- 未収録: `codestar-connections`・`codestar-notifications`・`device-farm`・`proton` の API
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
      cloud9/   # README.md / operations-1.md / shapes-1.md
      codeartifact/   # README.md / operations-1.md / shapes-1.md
      codebuild/   # README.md / operations-1.md〜operations-2.md / shapes-1.md〜shapes-2.md
      codecatalyst/   # README.md / operations-1.md / shapes-1.md
      codecommit/   # README.md / operations-1.md〜operations-2.md / shapes-1.md〜shapes-2.md
      codeconnections/   # README.md / operations-1.md / shapes-1.md
      codedeploy/   # README.md / operations-1.md / shapes-1.md〜shapes-2.md
      codeguru-reviewer/   # README.md / operations-1.md / shapes-1.md
      codeguru-security/   # README.md / operations-1.md / shapes-1.md
      codeguruprofiler/   # README.md / operations-1.md / shapes-1.md
      codepipeline/   # README.md / operations-1.md / shapes-1.md〜shapes-2.md
```

`samples/` と `scripts/` は無い。

## 探索手順

1. 下記マッピング表でモデルを探す
2. そのモデルの README.md から目的の operation またはデータ型を特定する
3. 該当ページを Read する

補足:
- operation の見出しは `` ### `CreateRepository` `` の形、データ型・エラー型の見出しは `### <型名>` の形
- operation の入出力・エラーは `operations-N.md`、型は `shapes-N.md`
- `Generated example (not in the official docs)` の要求行はモデル由来。`cloud9/operations-1.md` の例はモデルの `smithy.api#examples` の転記（`Example from the model` の行付き）。`codecatalyst` の要求行は `Generated example` 1 件のみ
- `codeguruprofiler` の `IAM actions` 行の接頭辞は `codeguru-profiler:`
- `codeconnections` の要求行は `Generated example` 1 件のみ。`IAM actions` 行には `codeconnections:` と `codestar-connections:` の両方の接頭辞が載る
- `IAM actions` 行は Service Authorization Reference 由来（`not listed` は未記載）

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|---|---|---|
| 収録モデルの索引 | api | [api](references/api/README.md) |
| Cloud9 の開発環境（CreateEnvironmentEC2・DescribeEnvironments・メンバーシップ・タグ）の入出力・エラー・型 | api (cloud9) | [cloud9](references/api/cloud9/README.md) |
| CodeArtifact のドメイン・リポジトリ・パッケージ（CreateRepository・GetAuthorizationToken・PublishPackageVersion・パッケージグループ）の入出力・エラー・型 | api (codeartifact) | [codeartifact](references/api/codeartifact/README.md) |
| CodeBuild のビルドプロジェクト・ビルド・バッチビルド・レポート・フリート・Webhook・サンドボックス（CreateProject・StartBuild・StartBuildBatch・CreateFleet・CreateWebhook）の入出力・エラー・型 | api (codebuild) | [codebuild](references/api/codebuild/README.md) |
| CodeCatalyst の開発環境・ワークフロー・ソースリポジトリ・アクセストークン（CreateDevEnvironment・StartWorkflowRun・CreateSourceRepository・CreateAccessToken）の入出力・エラー・型 | api (codecatalyst) | [codecatalyst](references/api/codecatalyst/README.md) |
| CodeCommit のリポジトリ・ブランチ・コミット・ファイル・プルリクエスト・承認ルールテンプレート（CreateRepository・CreateCommit・CreatePullRequest・MergePullRequestBySquash）の入出力・エラー・型 | api (codecommit) | [codecommit](references/api/codecommit/README.md) |
| CodeConnections の接続・ホスト・リポジトリリンク・同期設定・同期ブロッカー（CreateConnection・CreateHost・CreateRepositoryLink・CreateSyncConfiguration・UpdateSyncBlocker）の入出力・エラー・型 | api (codeconnections) | [codeconnections](references/api/codeconnections/README.md) |
| CodeDeploy のアプリケーション・デプロイメントグループ・デプロイ（CreateApplication・CreateDeploymentGroup・CreateDeployment・StopDeployment）の入出力・エラー・型 | api (codedeploy) | [codedeploy](references/api/codedeploy/README.md) |
| CodeGuru Reviewer のリポジトリ関連付け・コードレビュー・推奨事項（AssociateRepository・CreateCodeReview・ListRecommendations）の入出力・エラー・型 | api (codeguru-reviewer) | [codeguru-reviewer](references/api/codeguru-reviewer/README.md) |
| CodeGuru Security のスキャン・検出結果（CreateScan・CreateUploadUrl・GetFindings）の入出力・エラー・型 | api (codeguru-security) | [codeguru-security](references/api/codeguru-security/README.md) |
| CodeGuru Profiler のプロファイリンググループ・プロファイル・推奨事項（CreateProfilingGroup・PostAgentProfile・GetProfile・GetRecommendations）の入出力・エラー・型 | api (codeguruprofiler) | [codeguruprofiler](references/api/codeguruprofiler/README.md) |
| CodePipeline のパイプライン・実行・ステージ遷移・ジョブワーカー・Webhook（CreatePipeline・StartPipelineExecution・GetPipelineState・PutApprovalResult・PollForJobs・PutWebhook）の入出力・エラー・型 | api (codepipeline) | [codepipeline](references/api/codepipeline/README.md) |

## 他スキルとの使い分け

- IaC は `aws-cloudformation`・`aws-sam`、AWS CLI 全般は `aws-cli`、IAM 本体は `aws-iam`
- サービス名からの逆引きは `aws-services-index`
- SDK は `aws-sdk-js`・`aws-sdk-python`・`aws-sdk-rust`
- GitHub Actions・GitHub Packages は `github-docs`、Google Cloud の CI/CD・Artifact Registry は `gcp-devops`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`models/cloud9/service/2017-09-23/cloud9-2017-09-23.json`・`models/codeartifact/service/2018-09-22/codeartifact-2018-09-22.json`・`models/codebuild/service/2016-10-06/codebuild-2016-10-06.json`・`models/codecatalyst/service/2022-09-28/codecatalyst-2022-09-28.json`・`models/codecommit/service/2015-04-13/codecommit-2015-04-13.json`・`models/codeconnections/service/2023-12-01/codeconnections-2023-12-01.json`・`models/codedeploy/service/2014-10-06/codedeploy-2014-10-06.json`・`models/codeguru-reviewer/service/2019-09-19/codeguru-reviewer-2019-09-19.json`・`models/codeguru-security/service/2018-05-10/codeguru-security-2018-05-10.json`・`models/codeguruprofiler/service/2019-07-18/codeguruprofiler-2019-07-18.json`・`models/codepipeline/service/2015-07-09/codepipeline-2015-07-09.json`
- operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、`list_cloud9.html`・`list_codeartifact.html`・`list_codebuild.html`・`list_codecommit.html`・`list_codeconnections.html`・`list_codedeploy.html`・`list_codeguru-reviewer.html`・`list_codeguru-security.html`・`list_codeguruprofiler.html`・`list_codepipeline.html`。`codecatalyst` は節が無く `not listed`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の `cloud9/2017-09-23`・`codeartifact/2018-09-22`・`codebuild/2016-10-06`・`codecatalyst/2022-09-28`・`codecommit/2015-04-13`・`codeconnections/2023-12-01`・`codedeploy/2014-10-06`・`codeguru-reviewer/2019-09-19`・`codeguru-security/2018-05-10`・`codeguruprofiler/2019-07-18`・`codepipeline/2015-07-09` の `service-2.json` から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の `cloud9`・`codeartifact`・`codebuild`・`codecatalyst`・`codecommit`・`codeconnections`・`deploy`・`codeguru-reviewer`・`codeguru-security`・`codeguruprofiler`・`codepipeline` ページに載るコマンドのみ
- 手書きガイドは未収録

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/api/` ページの「IAM actions」行）は `docs.aws.amazon.com` 由来で CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（ポリシー例、コード例）は MIT-0。現在の収録ページに AWS ドキュメント由来のポリシー例・コード例は無い
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: Markdown 表への変換（Smithy モデルの変換を含む）、トピック単位のページへの再構成、抜粋。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
