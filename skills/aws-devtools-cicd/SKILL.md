---
name: aws-devtools-cicd
description: >
  AWS (Amazon Web Services) の開発者ツール・CI/CD の API リファレンス。Cloud9 (CreateEnvironmentEC2)、CodeArtifact (GetAuthorizationToken)、CodeBuild (StartBuild)、CodeCatalyst (CreateDevEnvironment)、CodeCommit (CreatePullRequest・GetFile)、CodeConnections、CodeDeploy (CreateDeployment)、CodeGuru Reviewer (CreateCodeReview)、CodeGuru Security (CreateScan)、CodeGuru Profiler、Proton の operation・データ型・エラー型。IAM アクション・CLI・boto3 行
user-invocable: false
---

# aws-devtools-cicd

AWS (Amazon Web Services) の開発者ツール・CI/CD 系スキル。Smithy モデルと Service Authorization Reference から機械生成した API・IAM アクションのリファレンスを収録する。

- 収録済み（全 operation・データ型・エラー型）: `cloud9`・`codeartifact`・`codebuild`・`codecatalyst`・`codecommit`・`codeconnections`・`codedeploy`・`codeguru-reviewer`・`codeguru-security`・`codeguruprofiler`・`codepipeline`・`codestar-connections`・`codestar-notifications`・`device-farm`・`proton`
- 各 operation に HTTP 要求行・CLI・boto3・IAM actions の行
- Cloud9 と Proton は新規顧客には提供されていない（Cloud9 は各ページの説明、Proton は各 operation の `Deprecated:` 行どおり）
- 収録済み（IAM）: `references/iam-actions/` の全 23 プレフィックス（上の 15 モデルに対応する 15 件と、`references/api/` にモデルが無い 8 件。8 件は下のマッピング表）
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
      <model>/               # README.md / operations-N.md / shapes-N.md（上記 15 モデル）
    iam-actions/             # 機械生成: Service Authorization Reference
      README.md
      <prefix>.md            # 23 プレフィックス
```

`samples/` と `scripts/` は無い。

## 探索手順

1. 下記マッピング表でモデルまたは IAM プレフィックスを探す
2. そのモデルまたは `iam-actions/README.md` から目的の operation・データ型・プレフィックスを特定する
3. 該当ページを Read する

補足:
- operation の見出しは `` ### `CreateRepository` `` の形、データ型・エラー型の見出しは `### <型名>` の形
- operation の入出力・エラーは `operations-N.md`、型は `shapes-N.md`
- `Generated example (not in the official docs)` の要求行はモデル由来。`cloud9`・`device-farm` の例はモデルの `smithy.api#examples` の転記（`Example from the model` 行付き）。`codecatalyst`・`codeconnections`・`codestar-connections`・`codestar-notifications` は `Generated example` 1 件のみ
- `IAM actions` 行の接頭辞: `codeguruprofiler` は `codeguru-profiler:`、`device-farm` は `devicefarm:`、`codeconnections`・`codestar-connections` は両方の接頭辞（`codeconnections:`・`codestar-connections:`）。`codecatalyst` は全て `not listed`
- `proton` の CLI 行は全て `not listed`、例は operations ページごとに `Generated example` 1 件
- `IAM actions` 行は Service Authorization Reference 由来（`not listed` は未記載）
- IAM のアクション・リソース型・ARN・condition key、operation との対応 → `references/iam-actions/README.md` からプレフィックスごとのページへ。ポリシー例は一部のページのみ（無いページは `## Notes` に記載）

## タスク → カテゴリ マッピング

各行は入出力・エラー・型を含む。

| タスク | カテゴリ | 参照 README |
|---|---|---|
| 収録モデルの索引 | api | [api](references/api/README.md) |
| Cloud9 の開発環境（CreateEnvironmentEC2・DescribeEnvironments・メンバーシップ・タグ） | api (cloud9) | [cloud9](references/api/cloud9/README.md) |
| CodeArtifact のドメイン・リポジトリ・パッケージ（CreateRepository・GetAuthorizationToken・PublishPackageVersion・パッケージグループ） | api (codeartifact) | [codeartifact](references/api/codeartifact/README.md) |
| CodeBuild のビルドプロジェクト・ビルド・バッチビルド・レポート・フリート・Webhook・サンドボックス（CreateProject・StartBuild・StartBuildBatch・CreateFleet・CreateWebhook） | api (codebuild) | [codebuild](references/api/codebuild/README.md) |
| CodeCatalyst の開発環境・ワークフロー・ソースリポジトリ・アクセストークン（CreateDevEnvironment・StartWorkflowRun・CreateSourceRepository・CreateAccessToken） | api (codecatalyst) | [codecatalyst](references/api/codecatalyst/README.md) |
| CodeCommit のリポジトリ・ブランチ・コミット・ファイル・プルリクエスト・承認ルールテンプレート（CreateRepository・CreateCommit・CreatePullRequest） | api (codecommit) | [codecommit](references/api/codecommit/README.md) |
| CodeConnections の接続・ホスト・リポジトリリンク・同期設定・同期ブロッカー（CreateConnection・CreateHost・CreateRepositoryLink・UpdateSyncBlocker） | api (codeconnections) | [codeconnections](references/api/codeconnections/README.md) |
| CodeDeploy のアプリケーション・デプロイメントグループ・デプロイ（CreateApplication・CreateDeploymentGroup・CreateDeployment・StopDeployment） | api (codedeploy) | [codedeploy](references/api/codedeploy/README.md) |
| CodeGuru Reviewer のリポジトリ関連付け・コードレビュー・推奨事項（AssociateRepository・CreateCodeReview・ListRecommendations） | api (codeguru-reviewer) | [codeguru-reviewer](references/api/codeguru-reviewer/README.md) |
| CodeGuru Security のスキャン・検出結果（CreateScan・CreateUploadUrl・GetFindings） | api (codeguru-security) | [codeguru-security](references/api/codeguru-security/README.md) |
| CodeGuru Profiler のプロファイリンググループ・プロファイル・推奨事項（CreateProfilingGroup・PostAgentProfile・GetProfile・GetRecommendations） | api (codeguruprofiler) | [codeguruprofiler](references/api/codeguruprofiler/README.md) |
| CodePipeline のパイプライン・実行・ステージ遷移・ジョブワーカー・Webhook（CreatePipeline・StartPipelineExecution・GetPipelineState・PutApprovalResult・PollForJobs・PutWebhook） | api (codepipeline) | [codepipeline](references/api/codepipeline/README.md) |
| CodeStar connections の接続・ホスト・リポジトリリンク・同期設定（CreateConnection・CreateHost・CreateRepositoryLink・UpdateSyncBlocker） | api (codestar-connections) | [codestar-connections](references/api/codestar-connections/README.md) |
| CodeStar Notifications の通知ルール・ターゲット・購読（CreateNotificationRule・Subscribe・ListEventTypes） | api (codestar-notifications) | [codestar-notifications](references/api/codestar-notifications/README.md) |
| Device Farm のデバイスプール・プロジェクト・実行・アップロード・リモートアクセス・テストグリッド（CreateDevicePool・CreateProject・ScheduleRun・CreateUpload・CreateTestGridUrl） | api (device-farm) | [device-farm](references/api/device-farm/README.md) |
| Proton の環境・サービス・サービスインスタンス・テンプレート・コンポーネント・同期設定（CreateEnvironment・CreateService・CreateComponent） | api (proton) | [proton](references/api/proton/README.md) |
| 開発者ツールの IAM アクション（`codebuild:`・`codecommit:`・`codedeploy:`・`codepipeline:`・`codeartifact:`・`cloud9:`・`proton:` 等）のアクセスレベル・リソース型・ARN・condition key、operation との対応 | iam-actions | [iam-actions](references/iam-actions/README.md) |
| モデルを持たない IAM プレフィックス（`codewhisperer:`・`q:`・`qdeveloper:`・`transform:`・`transform-custom:`・`application-transformation:`・`codeguru:`・`codedeploy-commands-secure:`） | iam-actions | [iam-actions](references/iam-actions/README.md) |

## 他スキルとの使い分け

- IaC は `aws-cloudformation`・`aws-sam`、AWS CLI 全般は `aws-cli`、IAM 本体は `aws-iam`
- サービス名からの逆引きは `aws-services-index`
- SDK は `aws-sdk-js`・`aws-sdk-python`・`aws-sdk-rust`
- GitHub Actions・GitHub Packages は `github-docs`、Google Cloud の CI/CD・Artifact Registry は `gcp-devops`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `2db75858fb106a3570a7f936172e785c7b2f12c1`、`b62fee37db08daa9e8155b8217b59c755bf40ea0` または `5f67801665323ce243c208079783ed895324e99a`（ページごと）（Apache-2.0）。パスは `models/<model>/service/<version>/<model>-<version>.json`、版は `cloud9` 2017-09-23・`codeartifact` 2018-09-22・`codebuild` 2016-10-06・`codecatalyst` 2022-09-28・`codecommit` 2015-04-13・`codeconnections` 2023-12-01・`codedeploy` 2014-10-06・`codeguru-reviewer` 2019-09-19・`codeguru-security` 2018-05-10・`codeguruprofiler` 2019-07-18・`codepipeline` 2015-07-09・`codestar-connections` 2019-12-01・`codestar-notifications` 2019-10-15・`device-farm` 2015-06-23・`proton` 2020-07-20。`proton` は上流がモデルを削除した（2026-12-23）ため、commit `b62fee37db08daa9e8155b8217b59c755bf40ea0` で生成したページを保持している（再生成しない）
- operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、`list_<prefix>.html`。`codecatalyst` は節が無く `not listed`）の Markdown twin `full.md`、取得 2026-12-01、2026-12-23 または 2026-12-26（ページごと）（CC BY-SA 4.0）。`references/iam-actions/` の全ページも同じ方法で生成
- `iam-actions/` のポリシー例（20 ページ、コードは MIT-0）: `codebuild`・`codedeploy` は IAM User Guide `access_policies_policy-summary-examples`、`cloud9`・`codecatalyst`・`codecommit`・`codepipeline`・`transform` は各ユーザーガイド、`codeconnections`・`codestar-connections` は Developer Tools Console ガイド（いずれも取得 2026-12-01）、`codeartifact`・`devicefarm`・`codewhisperer`・`q`（`codewhisperer`・`q` は Amazon Q Developer User Guide）は取得 2026-12-17。`codedeploy-commands-secure` は CodeDeploy User Guide、`codestar-notifications` は Developer Tools Console ガイド（取得 2026-12-01）、`qdeveloper` は Amazon Q Developer User Guide（取得 2026-12-17）、`codeguru`・`codeguru-profiler` は CodeGuru Profiler User Guide、`transform-custom` は AWS Transform User Guide、`application-transformation` は AWS Microservice Extractor for .NET User Guide（取得 2026-12-24）。例の無い `codeguru-reviewer`・`codeguru-security`・`proton` は `## Notes` に理由を記載
- boto3 メソッド名: `boto/botocore` 1.44.15、1.45.7 または 1.45.8（版はページごと。Apache-2.0）の `<model>/<version>/service-2.json`（版は上記と同じ。`device-farm` のディレクトリ名は `devicefarm`）から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）、2.44.7（取得 2026-12-23）または 2.44.8（取得 2026-12-26。ページごと）の各サービスのページ（CodeDeploy は `deploy`）に載るコマンドのみ
- 手書きガイドは未収録

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/iam-actions/` と `references/api/` ページの「IAM actions」行）は `docs.aws.amazon.com` 由来で CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコードは MIT-0（`references/iam-actions/` の上記 20 ページのポリシー例が該当。プレースホルダーの波括弧を除去したページには Adapted 行を記載）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: Markdown 表への変換（Smithy モデルの変換を含む）、ポリシー例のプレースホルダーの波括弧除去、トピック単位のページへの再構成、抜粋。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
