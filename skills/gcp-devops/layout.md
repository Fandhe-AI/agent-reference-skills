# gcp-devops: ディレクトリ構成

SKILL.md から分けた節。内容は元のまま。相対リンクは SKILL.md と同じ階層を基準にしている。

## ディレクトリ構成

```text
skills/gcp-devops/
  SKILL.md
  task-map.md                     # タスク → カテゴリ マッピングの詳細表（SKILL.md から分離）
  layout.md                       # このディレクトリツリー（SKILL.md から分離）
  references/
    gcloud/                       # 機械生成: gcloud 593.0.0（取得 2026-11-14 / 2026-11-30 / 2026-12-01）/ 596.0.1（取得 2026-12-23）（device-run は sessions 以外が 2026-11-30 のまま）
      README.md
      artifacts/                  # Artifact Registry: repositories・packages・docker・files・tags・versions・attachments・sbom・vulnerabilities 等
        README.md
        artifacts-<group>.md
      builds/                     # Cloud Build: submit・list・describe・cancel・triggers・connections・repositories・worker-pools 等
        README.md
        builds-<group>.md
      deploy/                     # Cloud Deploy: apply・delivery-pipelines・targets・releases・rollouts・automations・deploy-policies 等
        README.md
        deploy-<group>.md
      source-manager/             # Secure Source Manager: instances・branch-rules・hooks・issues 等
        README.md
        source-manager-<group>.md
      source/                     # Cloud Source Repositories（新規顧客は利用不可）: repos・project-configs
        README.md
        source-<group>.md
      developer-connect/          # Developer Connect: connections・git-repository-links・account-connectors・insights-configs
        README.md
        developer-connect-<group>.md
      apphub/                     # App Hub: applications・services・workloads・discovered-*・boundary・service-projects
        README.md
        apphub-<group>.md
      design-center/              # Application Design Center: spaces・application-templates・catalogs・applications
        README.md
        design-center-<group>.md
      app-lifecycle-manager/      # App Lifecycle Manager: saas・units・releases・rollouts・tenants・flags
        README.md
        app-lifecycle-manager-<group>.md
      app-optimize/               # App Optimize: reports（beta のみ）
        README.md
        app-optimize-<group>.md
      device-run/                 # Developer Device Platform（Device Run）: devices・sessions・software-versions・operations・locations（alpha / beta のみ）
        README.md
        device-run-<group>.md
      workload-manager/           # Workload Manager: evaluations・rules（alpha / beta）
        README.md
        workload-manager-<group>.md
      software-delivery-trust/    # attestations・authorities・policies・policy-bindings・settings・operations（alpha のみ。ガイドなし）
        README.md
        software-delivery-trust-<group>.md
    iam/                          # 機械生成: IAM roles-permissions reference、取得 2026-11-14 / 2026-12-23
      README.md
      <service>.md                # artifactregistry-1/2・cloudbuild・clouddeploy・containerregistry・securesourcemanager・source・developerconnect・apphub-1/2・designcenter-1/2・saasservicemgmt・workloadmanager・progressiverollout・remotebuildexecution・apphubendpoint・appoptimize・devicerun・saasconfig
    rest/                         # 機械生成: Discovery 由来のメソッド表、取得 2026-11-14 / 2026-12-23
      README.md
      <api>/
        README.md                 # artifactregistry / cloudbuild / clouddeploy / securesourcemanager / developerconnect / apphub / saasservicemgmt / workloadmanager / devicerun
        <api>.md
    rest-schemas/                 # 機械生成: Discovery 由来のメッセージスキーマ、取得 2026-11-14 / 2026-12-23
      README.md
      <api>/
        README.md                 # rest/ と同じ 9 API
        <api>.md
    artifact-registry-repositories/        # Artifact Registry の概要・リポジトリの概念・対応形式・作成・ロケーション・virtual の概要
      README.md
      <page>.md
    artifact-registry-remote-virtual/      # remote / connector リポジトリ（上流・認証）・virtual リポジトリ（上流ポリシー）
      README.md
      <page>.md
    artifact-registry-docker-gcr-transition/  # Docker イメージの保存・認証・push / pull・名前・管理・コピー・Container Registry からの移行
      README.md
      <page>.md
    artifact-registry-npm-python-generic/  # npm・Python・汎用形式のパッケージ保存・認証・管理
      README.md
      <page>.md
    artifact-registry-access-cleanup/      # アクセス制御・CMEK・VPC Service Controls・成果物の保護・cleanup policy
      README.md
      <page>.md
    cloud-build-config-schema/             # Cloud Build の概要・ビルド構成ファイルのスキーマ・Cloud Builders
      README.md
      <page>.md
    cloud-build-config-steps/              # 基本構成・substitutions・secrets・ステップ間のデータ・実行順・成果物・CLI / API からの送信
      README.md
      <page>.md
    cloud-build-triggers/                  # トリガーの概要・作成・Pub/Sub / webhook / 手動 / 承認 / スケジュール
      README.md
      <page>.md
    cloud-build-repositories/              # リポジトリ接続（1st / 2nd gen）・GitHub / GitLab / Bitbucket Cloud の接続とビルド
      README.md
      <page>.md
    cloud-build-security-private-pools/    # サービス アカウント・来歴・CMEK・private pool・VPC Service Controls
      README.md
      <page>.md
    cloud-build-languages-deploy/          # Node.js / Python / コンテナのビルド・依存関係・Cloud Run / GKE へのデプロイ・ログ・高速化
      README.md
      <page>.md
    cloud-deploy-concepts-pipelines/       # Cloud Deploy の概要・用語・アーキテクチャ・構成ファイル・pipeline と target の作成・昇格
      README.md
      <page>.md
    cloud-deploy-skaffold-targets/         # Skaffold・マニフェスト・ツールの版・GKE / Cloud Run / GKE Enterprise / custom target・並列デプロイ
      README.md
      <page>.md
    cloud-deploy-strategies-rollouts/      # デプロイ戦略・canary・rollout の管理・ロールバック・デプロイ パラメータ
      README.md
      <page>.md
    cloud-deploy-automation-verification/  # automation・hooks・検証・分析・deploy policy・CI 統合・サービス アカウント・実行環境
      README.md
      <page>.md
    secure-source-manager/                 # Secure Source Manager と Cloud Source Repositories の廃止告知・移行
      README.md
      <page>.md
    developer-connect/                     # Developer Connect の概要・接続・アカウント コネクタ・insights
      README.md
      <page>.md
    app-hub/                               # App Hub の概要・概念・設定・リソースの登録・application の管理
      README.md
      <page>.md
    application-design-center/             # Application Design Center の概要・space・template・デプロイ・catalog・Terraform のインポート
      README.md
      <page>.md
    app-lifecycle-manager/                 # App Lifecycle Manager（旧 SaaS Runtime）の概要・SaaS オファリング・テナント・rollout・feature flags
      README.md
      <page>.md
    app-optimize-device-platform/          # App Optimize のレポート・Developer Device Platform（Device Run）
      README.md
      <page>.md
    workload-manager/                      # Workload Manager の評価・ルール・カスタム ルール・デプロイ・SAP の監視
      README.md
      <page>.md
```

`references/gcloud/` が担当する gcloud グループ（13）: `artifacts` / `builds` / `deploy` / `source-manager` / `source` / `developer-connect` / `apphub` / `design-center` / `app-lifecycle-manager` / `app-optimize` / `workload-manager` / `software-delivery-trust` / `device-run`。GA コマンドのページは gcloud help の verbatim、alpha / beta は NAME と SYNOPSIS（GA 版の無いコマンドは EXAMPLES も）（各ページ冒頭に明記）。

- alpha のみのグループは `software-delivery-trust`、beta のみのグループは `app-optimize`。`workload-manager` は alpha / beta のみ。`device-run` は alpha と beta のみ（devices・sessions・software-versions は alpha / beta、operations・locations は alpha のみ）。`design-center` は GA と alpha、`app-lifecycle-manager` は GA と beta のコマンドを持つ（gcloud 593.0.0 / 596.0.1 の生成ページで確認）
- `source` グループは Cloud Source Repositories（新規顧客は利用不可）。Secure Source Manager は `source-manager` グループ
- `deploy` グループの `releases create` の `--skaffold-file` 等は Skaffold に依存する。Skaffold の gcloud 同梱終了は上記の告知と `cloud-deploy-skaffold-targets/` を参照する
- `gcloud container images`（Container Registry 向けの旧コマンド）は `container` グループで `gcp-gke` の担当
- `gcloud artifacts docker images scan` 等のスキャン関連コマンドのページは本スキルにあるが、Artifact Analysis のガイドは `gcp-security`

`references/rest/` `references/rest-schemas/` の API（9）: `artifactregistry` / `cloudbuild` / `clouddeploy` / `securesourcemanager` / `developerconnect` / `apphub` / `saasservicemgmt` / `workloadmanager` / `devicerun`。版は各 `<api>.md` 末尾の Notes に記載する。

- `saasservicemgmt` は App Lifecycle Manager（旧 SaaS Runtime）の REST API
- `devicerun` は Developer Device Platform（Device Run）の REST API。gcloud は `device-run` グループ（`references/gcloud/device-run/`）。ガイドは `app-optimize-device-platform/` に App Optimize と同居
- Cloud Source Repositories・Design Center・App Optimize・Software Delivery Trust・Progressive Rollout・Remote Build Execution の REST ページは無い（Discovery document を取得できた API のみ）

`references/iam/` のファイル（20）: `artifactregistry-1` / `artifactregistry-2` / `containerregistry`（停止済み）/ `cloudbuild` / `clouddeploy` / `securesourcemanager` / `source`（新規顧客は利用不可）/ `developerconnect` / `apphub-1` / `apphub-2` / `designcenter-1` / `designcenter-2` / `saasservicemgmt` / `workloadmanager` / `progressiverollout` / `remotebuildexecution` / `apphubendpoint` / `appoptimize` / `devicerun` / `saasconfig`。

- 権限の数が多いサービスは `-1` `-2` に分割されている（Artifact Registry・App Hub・Design Center）。`-2` は権限の続き
- `progressiverollout` と `remotebuildexecution` は機械生成ページ（gcloud / REST / IAM のうち IAM のみ）だけで、製品のガイドは収録していない
- `software-delivery-trust` は gcloud（alpha）の機械生成ページだけで、ガイド・REST・IAM は無い
