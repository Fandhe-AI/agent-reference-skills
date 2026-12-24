---
name: aws-amplify
description: >
  AWS (Amazon Web Services) の AWS Amplify。Gen 3 ガイドと CLI（aws amplifygen3、amplify.jsonc、環境変数、独自ドメイン、ロールバック、Hosting 移行、Next.js/Nuxt/Astro/SvelteKit、Data API、ローカル開発、Lambda、S3 統合）。API は amplify(CreateApp・CreateBranch・StartJob・CreateDomainAssociation)、amplifybackend(CreateBackend・CreateBackendAuth)、amplifyuibuilder(CreateComponent・CreateForm・StartCodegenJob)、amplifygen3。IAM アクション・AWS CLI・boto3、データ型・エラー型。
user-invocable: false
---

# aws-amplify

AWS (Amazon Web Services) の AWS Amplify 系スキル。収録するのは `amplify`・`amplifybackend`・`amplifyuibuilder`・`amplifygen3` の operation・データ型・エラー型、IAM アクション 4 プレフィックスのページ、AWS Amplify (Gen 3) User Guide の導入・フレームワーク・デプロイ・カスタマイズ・バックエンド（概要・データベース・Auth・ユーザー管理・Data API・ローカル開発・サーバー側ロジック）・統合（S3・Aurora DSQL・Bedrock・カスタム統合）・セキュリティ・監視（概要・CloudWatch メトリクス・メトリクスの表示・アクセスログ・データベースログ・ランタイムログ・firewall ログ）・リファレンス（料金・クォータ・`amplify.jsonc`・CLI テレメトリ）のガイド、`aws amplifygen3` のコマンドリファレンス。

`amplify`（Amplify Hosting の API）と `amplifygen3`（新しい AWS Amplify の API）は別物。

- 収録済み `amplify`（AWS Amplify）: operation（アプリ・ブランチ・デプロイ / ジョブ・ドメイン関連付け・Webhook・バックエンド環境・タグなど）とデータ型・エラー型。operation ごとに HTTP・AWS CLI・boto3・IAM アクションの行がある
- 収録済み `amplifybackend`（AmplifyBackend / Amplify Admin API）: operation（バックエンドの作成・複製・削除、Auth / API / Storage リソース、トークン、ジョブなど）とデータ型・エラー型
- 収録済み `amplifyuibuilder`（AWS Amplify UI Builder）: operation（component・form・theme の作成・更新・export、codegen job、metadata、tag、token の交換など）とデータ型・エラー型
- 収録済み IAM アクション（`references/iam-actions/`）: `amplify`・`amplifybackend`・`amplifyuibuilder` と `amplifygen3`（AWS Amplify Gen 3）。`amplifygen3` の API モデルのページは `references/api/amplifygen3/`（収録ページは同じディレクトリの README）
- 収録済みガイド（AWS Amplify User Guide）: 導入（`references/getting-started/`。概要・チュートリアル・基本概念・Amplify Hosting との比較と移行・AI エージェントでのデプロイ）、フレームワーク（`references/frameworks/`。Next.js・Nuxt・Astro・SvelteKit と SSR 対応機能の比較）、デプロイ（`references/create-and-deploy-an-app/`。アプリの作成・削除、Git なしのデプロイ、ビルド設定とログ、環境、デプロイの昇格・段階的リリース・ロールバック・skew protection、Git 連携・PR プレビュー・GitHub Actions・Gen 2 バックエンド）、カスタマイズ（`references/customize-your-app/`。環境変数・シークレット・独自ドメイン・リダイレクト・レスポンスヘッダー・キャッシュ・VPC 接続・IAM 権限）、バックエンド（`references/amplify-backend/`。概要と追加・削除、データベースの接続・migration・seed・RLS・拡張・PostgreSQL との差異・バックアップ・容量、Auth のセッション・SSR・各サインイン方式・管理サインインページ・設定・メール・ユーザー管理、Data API、API キーとロール・型生成、ローカル開発、サーバー側コードと Lambda）、統合（`references/integrations/`。概要・first-party・Amazon S3・Aurora DSQL・Bedrock・カスタム統合）、セキュリティ（`references/security/`。概要と責任分界・firewall・アクセス制御・IAM・backend の認可と資格情報・データ保護・コンプライアンス・インフラ・回復性・confused deputy 防止）、監視（`references/monitoring/`。概要・CloudWatch メトリクス・メトリクスの表示・アクセスログ・データベースログ・ランタイムログ・firewall ログ）、リファレンス（`references/reference/`。料金と spend limit・クォータ・`amplify.jsonc` の設定・CLI テレメトリ）
- 収録済み `aws amplifygen3` コマンド（`references/cli-amplifygen3/`）: AWS CLI v2 command reference の 139 ページ（コマンドグループのページを含む）。`create`・`deploy`・`rollback` と、`access-control`・`app`・`backend`・`branch`・`cache`・`db`・`deployment`・`domain`・`env`・`integration`・`local`・`logs`・`logs-config`・`migration`・`network`・`telemetry`・`templates`・`var` の各グループ
- 未収録: AWS Amplify User Guide の Reference 章と CLI reference 章の扉ページ、Document history（ほかの全ページは収録済み）
- 未収録: Amplify フレームワーク（ライブラリ）・Amplify CLI・Amplify UI ライブラリのドキュメント。各 operation の `CLI:` 行と `references/cli-amplifygen3/` は AWS CLI のコマンドであり、Amplify CLI ではない。`amplifygen3` の operation には同名の AWS CLI コマンドが無いため `CLI:` 行は「not listed」で、操作は `references/cli-amplifygen3/` のコマンドで行う

参照本文は英語（Smithy モデルからの生成物と、公式ガイド・AWS CLI コマンドリファレンスの転記）。

## ディレクトリ構成

```text
skills/aws-amplify/
  SKILL.md
  LICENSE.md                      # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0 / Apache-2.0）
  references/
    getting-started/              # 手書きガイド: 導入・移行
      README.md
      welcome.md
      getting-started.md
      getting-started-tutorial-fullstack.md
      getting-started-next.md
      getting-started-core-concepts.md
      amplify-gen3-vs-amplify-hosting.md
      migrate-from-amplify-hosting.md
      migrate-app.md
      migrate-custom-domain.md
      deploy-with-ai-agents.md
    frameworks/                   # 手書きガイド: フレームワーク
      README.md
      frameworks.md
      ssr-amplify-support.md
      nuxt-support.md
      astro-support.md
      sveltekit-support.md
      ssr-supported-features.md
    create-and-deploy-an-app/     # 手書きガイド: デプロイ
      README.md
      deploy-your-app-app.md
      manual-deploys.md
      deploy-your-app-delete-app.md
      build-settings-configuration.md
      build-settings.md
      deploy-your-app-build-logs.md
      multi-environments.md
      deploy-your-app-create-environment.md
      deploy-your-app-deployments.md
      deploy-your-app-promote.md
      deploy-your-app-gradual-deployments.md
      deploy-your-app-serving-traffic.md
      skew-protection.md
      instant-rollback.md
      continuous-deployment.md
      pr-previews.md
      build-with-amplifygen3-github-actions.md
      build-with-amplifygen3-amplify-gen2-backend.md
    customize-your-app/           # 手書きガイド: カスタマイズ
      README.md
      customize-your-app.md
      environment-variables.md
      setting-env-vars.md
      environment-secrets.md
      custom-domains.md
      to-add-a-custom-domain-managed-by-amazon-route-53.md
      customize-your-app-custom-domains-verify.md
      redirects.md
      custom-headers.md
      caching.md
      customize-your-app-vpc.md
      add-IAM-roles.md
    amplify-backend/              # 手書きガイド: バックエンド（DB・Auth・Data API・ローカル・サーバー側）
      README.md
      deploy-backend.md
      backend-how-it-works.md
      backend-add-remove.md
      backend-database.md
      backend-database-connect.md
      backend-data.md
      backend-seed.md
      backend-rls.md
      backend-extensions.md
      backend-postgres.md
      backend-backups.md
      backend-capacity.md
      backend-auth.md
      backend-auth-sessions.md
      backend-auth-server-side.md
      backend-auth-password.md
      backend-auth-social.md
      backend-auth-passwordless.md
      backend-auth-passkeys.md
      backend-auth-two-step.md
      backend-auth-managed-sign-in.md
      backend-auth-config.md
      backend-auth-email.md
      backend-users.md
      backend-data-api.md
      backend-data-api-query.md
      backend-data-api-write.md
      backend-data-api-http.md
      backend-data-api-rpc.md
      backend-keys.md
      backend-types.md
      backend-data-api-errors.md
      backend-local.md
      backend-local-workflow.md
      backend-local-database.md
      backend-local-console.md
      backend-local-auth.md
      backend-local-runtimes.md
      backend-server-logic.md
      backend-server-code.md
      backend-lambda.md
      backend-lambda-deploy.md
      backend-lambda-schedule.md
    integrations/                 # 手書きガイド: 統合
      README.md
      integrations.md
      integrations-first-party.md
      integrations-amazon-s3.md
      integrations-amazon-aurora-dsql.md
      integrations-amazon-bedrock.md
      integrations-custom.md
    security/                     # 手書きガイド: セキュリティ
      README.md
      security.md
      WAF-integration.md
      customize-your-app-firewall-custom.md
      access-control.md
      security-iam.md
      security_iam_service-with-iam.md
      security_iam_id-based-policy-examples.md
      security_iam_troubleshoot.md
      security_iam_backend.md
      security-iam-awsmanpol.md
      data-protection.md
      Amplify-compliance.md
      infrastructure-security.md
      disaster-recovery-resiliency.md
      cross-service-confused-deputy-prevention.md
    monitoring/                   # 手書きガイド: 監視
      README.md
      monitoring-overview.md
      monitoring-with-cloudwatch.md
      monitoring-view-metrics.md
      using-access-logs.md
      monitoring-database-logs.md
      monitoring-runtime-logs.md
      customize-your-app-firewall-monitor.md
    reference/                    # 手書きガイド: リファレンス
      README.md
      pricing.md
      quotas-chapter.md
      yml-specification-syntax.md
      reference-telemetry.md
    cli-amplifygen3/              # AWS CLI: aws amplifygen3 のコマンド 139 ページ
      README.md                   # 全ページの一覧
      <command>.md                # 例: deploy.md、db-query.md（aws amplifygen3 db query）
    api/                          # 機械生成: api-models-aws の Smithy モデル
      README.md
      amplify/
        README.md
        operations-1.md           # operation 全件
        shapes-1.md               # データ型・エラー型
      amplifybackend/
        README.md
        operations-1.md           # operation 全件
        shapes-1.md               # データ型・エラー型
      amplifyuibuilder/
        README.md
        operations-1.md           # operation 全件
        shapes-1.md               # データ型・エラー型
      amplifygen3/
        README.md
        operations-1.md           # operations-2.md まで
        operations-2.md
        shapes-1.md               # データ型（2 分割）
        shapes-2.md
    iam-actions/                  # 機械生成: Service Authorization Reference
      README.md
      amplify.md
      amplifybackend.md
      amplifygen3.md
      amplifyuibuilder.md
```

`samples/` と `scripts/` は本スキルに無い。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- ガイドは各カテゴリの README の表からページへ。使い方・手順はガイド、入出力とエラーは `api/`
- `aws amplifygen3` のオプションは `references/cli-amplifygen3/<グループ>-<コマンド>.md`（`db query` → `db-query.md`）。グループのページ（`db.md`）に下位コマンドの一覧がある
- operation は各 README の表から `operations-1.md`（`amplifygen3` は `operations-2.md` まで）へ。operation 見出しは `### \`CreateApp\`` の形式
- データ型・エラー型 → 各 README から `shapes-1.md`（`amplifygen3` は `shapes-2.md` まで）へ。型は見出しで引ける
- IAM アクション → `references/iam-actions/README.md` からプレフィックスごとのページへ。アクセスレベル・リソース型・condition key と operation の対応が載る

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| 初回デプロイ（CLI で preview / production へ）、フルスタックや Next.js のチュートリアルを知りたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| Amplify の概要と基本概念（app・environment・deployment・backend・integration・独自ドメイン）を知りたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| Amplify Hosting との違い、移行手順、独自ドメインの移行を知りたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| AI コーディングエージェントでのデプロイを知りたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| Next.js・Nuxt・Astro・SvelteKit のアダプター、ISR、middleware、backend や integration の使い方を知りたい | frameworks | [references/frameworks/README.md](references/frameworks/README.md) |
| アプリの作成（コンソール / `aws amplifygen3 create`）、Git なしのデプロイ（`--prebuilt`）、アプリの削除を知りたい | create-and-deploy-an-app | [references/create-and-deploy-an-app/README.md](references/create-and-deploy-an-app/README.md) |
| `amplify.jsonc` のビルド設定、ビルドログ（`logs get`）を知りたい | create-and-deploy-an-app | [references/create-and-deploy-an-app/README.md](references/create-and-deploy-an-app/README.md) |
| `preview` / `production` / カスタム環境と backend のブランチを知りたい | create-and-deploy-an-app | [references/create-and-deploy-an-app/README.md](references/create-and-deploy-an-app/README.md) |
| デプロイの作成・昇格（promote）、段階的リリース（canary / linear）、ロールバック、skew protection を知りたい | create-and-deploy-an-app | [references/create-and-deploy-an-app/README.md](references/create-and-deploy-an-app/README.md) |
| Git 連携の自動デプロイ、PR プレビュー、GitHub Actions、Amplify Gen 2 バックエンドとの併用を知りたい | create-and-deploy-an-app | [references/create-and-deploy-an-app/README.md](references/create-and-deploy-an-app/README.md) |
| 環境変数とシークレット（`aws amplifygen3 var`、`.env`）を知りたい | customize-your-app | [references/customize-your-app/README.md](references/customize-your-app/README.md) |
| 独自ドメインの追加・検証（Route 53 / 外部 DNS）を知りたい | customize-your-app | [references/customize-your-app/README.md](references/customize-your-app/README.md) |
| リダイレクト・rewrite（`routes`）とレスポンスヘッダーを知りたい | customize-your-app | [references/customize-your-app/README.md](references/customize-your-app/README.md) |
| キャッシュ（`Cache-Control`・`cache revalidate` / `purge`）を知りたい | customize-your-app | [references/customize-your-app/README.md](references/customize-your-app/README.md) |
| VPC 内のプライベートリソースへの接続（network connector）を知りたい | customize-your-app | [references/customize-your-app/README.md](references/customize-your-app/README.md) |
| 実行ロールと権限モード（scoped / full）、独自の IAM ロールを知りたい | customize-your-app | [references/customize-your-app/README.md](references/customize-your-app/README.md) |
| バックエンドの仕組み、アプリへの追加・削除（`local init --type fullstack`・`deploy --allow-destroy`）を知りたい | amplify-backend | [references/amplify-backend/README.md](references/amplify-backend/README.md) |
| データベースへの接続（data API・`psql`・ORM・`db` コマンド）、テーブルと migration、seed、PostgreSQL との差異を知りたい | amplify-backend | [references/amplify-backend/README.md](references/amplify-backend/README.md) |
| grant と RLS ポリシー、`security definer` 関数の扱いを知りたい | amplify-backend | [references/amplify-backend/README.md](references/amplify-backend/README.md) |
| 拡張（pgvector・PostGIS など）、バックアップと時点復元、容量（BCU）と一時停止を知りたい | amplify-backend | [references/amplify-backend/README.md](references/amplify-backend/README.md) |
| Auth の概要、セッション、SSR、メールとパスワード、ソーシャル / OAuth、パスワードレス、パスキー、2 段階認証、管理サインインページを知りたい | amplify-backend | [references/amplify-backend/README.md](references/amplify-backend/README.md) |
| Data API（`/rest` の読み書き・HTTP 呼び出し・database function の RPC）とエラーコードを知りたい | amplify-backend | [references/amplify-backend/README.md](references/amplify-backend/README.md) |
| publishable key とロール（`anon`・`authenticated`・`service_role`）、TypeScript 型の生成を知りたい | amplify-backend | [references/amplify-backend/README.md](references/amplify-backend/README.md) |
| ローカル開発（`aws amplifygen3 local`・ローカル DB・コンソール・ローカル Auth・Docker / Finch）を知りたい | amplify-backend | [references/amplify-backend/README.md](references/amplify-backend/README.md) |
| Auth の設定（`backend.auth`）、認証メールと SMTP、ユーザー管理（`backend user`・`createServerAdmin`）を知りたい | amplify-backend | [references/amplify-backend/README.md](references/amplify-backend/README.md) |
| サーバー側コードと AWS Lambda（関数の接続・デプロイ・スケジュール実行）を知りたい | amplify-backend | [references/amplify-backend/README.md](references/amplify-backend/README.md) |
| AWS リソースとの統合（`aws amplifygen3 integration`、first-party、Amazon S3・Aurora DSQL・Bedrock、カスタム統合）を知りたい | integrations | [references/integrations/README.md](references/integrations/README.md) |
| セキュリティの概要と責任分界を知りたい | security | [references/security/README.md](references/security/README.md) |
| firewall（Amplify managed firewall・AWS WAF の custom firewall・DDoS 対策）を知りたい | security | [references/security/README.md](references/security/README.md) |
| デプロイのアクセス制御（`aws amplifygen3 access-control`、IAM Identity Center / OIDC）を知りたい | security | [references/security/README.md](references/security/README.md) |
| Amplify の IAM（ポリシー例・権限エラーのトラブルシュート・AWS 管理ポリシー）を知りたい | security | [references/security/README.md](references/security/README.md) |
| backend の IAM と資格情報（`amplifygen3:Connect`・直接 DB 接続）、本番チェックリストを知りたい | security | [references/security/README.md](references/security/README.md) |
| データ保護・コンプライアンス・インフラのセキュリティ・回復性・confused deputy 防止を知りたい | security | [references/security/README.md](references/security/README.md) |
| どのログを見るか、CloudWatch メトリクスとアラームを知りたい | monitoring | [references/monitoring/README.md](references/monitoring/README.md) |
| コンソールでのメトリクスの表示（環境・期間・グラフ）を知りたい | monitoring | [references/monitoring/README.md](references/monitoring/README.md) |
| アクセスログ・ランタイムログ・データベースログ・firewall ログの配信、sampling、絞り込みを知りたい | monitoring | [references/monitoring/README.md](references/monitoring/README.md) |
| 料金プラン（Basic / Pro / Pro Plus）、使用量の上限、overage を知りたい | reference | [references/reference/README.md](references/reference/README.md) |
| クォータ（アプリ・backend・Data API・Auth・データベースの上限）を知りたい | reference | [references/reference/README.md](references/reference/README.md) |
| `amplify.jsonc` の全プロパティ（`deploy`・`env`・`backend`・`routes`・`cache_key`）を知りたい | reference | [references/reference/README.md](references/reference/README.md) |
| AWS CLI for Amplify のテレメトリと無効化を知りたい | reference | [references/reference/README.md](references/reference/README.md) |
| `aws amplifygen3` のコマンドの書式・オプション・例（`create`・`deploy`・`rollback`・`env`・`var`・`domain`・`logs`・`access-control`・`integration`・`network` など）を知りたい | cli-amplifygen3 | [references/cli-amplifygen3/README.md](references/cli-amplifygen3/README.md) |
| backend・DB・ローカル開発のコマンド（`backend`・`branch`・`db`・`migration`・`local`）のオプションを知りたい | cli-amplifygen3 | [references/cli-amplifygen3/README.md](references/cli-amplifygen3/README.md) |
| SSR 対応機能とフレームワークの対応版を比較したい | frameworks | [references/frameworks/README.md](references/frameworks/README.md) |
| 収録済みのモデルから目的のものを探したい | api | [references/api/README.md](references/api/README.md) |
| Amplify アプリ・ブランチ・デプロイ / ジョブ（`CreateApp`・`CreateBranch`・`StartJob`）、ドメイン関連付け、Webhook、バックエンド環境の入出力・エラーを知りたい | api (amplify) | [references/api/amplify/README.md](references/api/amplify/README.md) |
| Amplify Admin API によるバックエンドの作成・複製（`CreateBackend`・`CloneBackend`）、Auth / API / Storage リソース（`CreateBackendAuth`・`CreateBackendAPI`）、トークン、ジョブの入出力・エラーを知りたい | api (amplifybackend) | [references/api/amplifybackend/README.md](references/api/amplifybackend/README.md) |
| Amplify UI Builder の component・form・theme の作成・更新・export（`CreateComponent`・`CreateForm`・`CreateTheme`・`ExportComponents`）、codegen job（`StartCodegenJob`・`GetCodegenJob`）、metadata、token 交換の入出力・エラーを知りたい | api (amplifyuibuilder) | [references/api/amplifyuibuilder/README.md](references/api/amplifyuibuilder/README.md) |
| Amplify Gen 3 の app・environment・deployment・domain association・integration の operation（`CreateApp`・`CreateEnvironment`・`CreateDeployment`）の入出力・エラーを知りたい | api (amplifygen3) | [references/api/amplifygen3/README.md](references/api/amplifygen3/README.md) |
| `amplify`・`amplifybackend`・`amplifygen3`・`amplifyuibuilder` の IAM アクション・リソース型・condition key と operation の対応を知りたい | iam-actions | [references/iam-actions/README.md](references/iam-actions/README.md) |

## 他スキルとの使い分け

- Amplify Auth が使う Cognito ユーザープールは `aws-cognito`
- AppSync（GraphQL API）は `aws-apis-graphql`
- ストレージの S3 は `aws-s3`、関数の Lambda は `aws-lambda`
- CloudFormation は `aws-cloudformation`、IAM は `aws-iam`
- AWS サービス名から担当スキルの逆引きは `aws-services-index`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `b62fee37db08daa9e8155b8217b59c755bf40ea0` または `5f67801665323ce243c208079783ed895324e99a`（ページごと）（Apache-2.0）。`models/amplify/service/2017-07-25/amplify-2017-07-25.json` と `models/amplifybackend/service/2020-08-11/amplifybackend-2020-08-11.json`、`models/amplifyuibuilder/service/2021-08-11/amplifyuibuilder-2021-08-11.json`、`models/amplifygen3/service/2025-09-18/amplifygen3-2025-09-18.json`
- IAM アクション・リソース型・condition key（`references/iam-actions/`）と operation の IAM アクション行: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、`list_amplify.html`・`list_amplifybackend.html`・`list_amplifygen3.html`・`list_amplifyuibuilder.html`）の Markdown twin `full.md`、取得 2026-12-01 または 2026-12-23（ページごと）（CC BY-SA 4.0）
- ポリシー例（`iam-actions/` の `amplify.md`・`amplifygen3.md`）: Amplify User Guide（`https://docs.aws.amazon.com/amplify/latest/userguide/`）の `security_iam_id-based-policy-examples` の Markdown twin、取得 2026-12-01（MIT-0）
- boto3 メソッド名: `boto/botocore` 1.44.15 または 1.45.7（版はページごと。Apache-2.0）の `service-2.json` から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）または 2.44.7（取得 2026-12-23。`amplifygen3` のページ）に載るコマンドのみ
- `aws amplifygen3` のコマンドリファレンス（`references/cli-amplifygen3/`）: AWS CLI v2 command reference 2.44.8（`https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/`）の Markdown twin、取得 2026-12-24（本文は CC BY-SA 4.0、コードは MIT-0）
- 手書きガイド（`references/` の `getting-started/`・`frameworks/`・`create-and-deploy-an-app/`・`customize-your-app/`・`amplify-backend/`・`integrations/`・`security/`・`monitoring/`・`reference/`）: AWS Amplify User Guide（`https://docs.aws.amazon.com/amplify/latest/userguide/`）の Markdown twin、取得 2026-12-24（本文は CC BY-SA 4.0、コードは MIT-0）
- `references/security/security-iam-awsmanpol.md` のポリシー JSON: AWS Managed Policy Reference の `AmplifyGen3ServiceRolePolicy`（`https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AmplifyGen3ServiceRolePolicy.html`）の Markdown twin、取得 2026-12-24（本文は CC BY-SA 4.0、コードは MIT-0）

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（上記の手書きガイド 9 カテゴリ・`references/cli-amplifygen3/`・`references/iam-actions/` と `references/api/` の各 `operations-N.md` の「IAM actions」行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する（`docs.aws.amazon.com` の内容を追加収録する際も同様）
- AWS ドキュメントのコードは MIT-0（上記の手書きガイド 9 カテゴリと `references/cli-amplifygen3/` のコード。ポリシー例は `iam-actions/` の `amplify.md` と `amplifygen3.md`。`amplifybackend.md` と `amplifyuibuilder.md` は Notes に No policy example がある）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、`Snippet taken from`・`Text taken from` による転記、公式の誤りの訂正とコード例の改変（各ページの `## Notes` に記載）、トピック単位のページへの再構成、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
