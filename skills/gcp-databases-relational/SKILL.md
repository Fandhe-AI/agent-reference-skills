---
name: gcp-databases-relational
description: >
  Google Cloud (GCP) の Cloud SQL (MySQL / PostgreSQL / SQL Server)・AlloyDB・Spanner・Database Migration Service の gcloud・REST。Auth Proxy・language connectors・IAM database authentication・private IP・PSC・backups・PITR・HA・read replicas・Spanner transactions・DML・change streams・emulator・gcloud sql・alloydb・spanner・database-migration。Supabase / Cloudflare D1 とは別、gcloud 全般は gcp-cli、IAM 基盤は gcp-foundation。
user-invocable: false
---

# gcp-databases-relational

Google Cloud (GCP) のリレーショナルデータベース系スキル。Cloud SQL（MySQL / PostgreSQL / SQL Server）、AlloyDB for PostgreSQL、Spanner、Database Migration Service、Database Center / Query insights を扱う。インスタンス・クラスターの作成と設定、接続（Cloud SQL Auth Proxy・language connectors・IAM database authentication・private IP / Private Service Connect）、バックアップと PITR、HA・リードレプリカ・クロスリージョン、メンテナンス、Spanner のスキーマ設計・トランザクション・DML・インデックス・change streams・emulator・クライアント、DMS による移行に加え、gcloud 4 グループ・IAM ロール・REST（Discovery）を収録する。

参照本文は英語（公式ドキュメント・`gcloud help` の原語）。Cloud SQL の 3 エンジン共通ページは PostgreSQL 版から 1 度だけ収録し、`cloud-sql-mysql` / `cloud-sql-sqlserver` にはエンジン固有ページのみを置く。

## ディレクトリ構成

```text
skills/gcp-databases-relational/
  SKILL.md
  references/
    gcloud/                       # 機械生成: gcloud 593.0.0 / 596.0.1、取得 2026-11-14 / 2026-12-01 / 2026-12-23
      README.md
      <group>/
        README.md
        <group>-<sub>.md          # GA は gcloud help の verbatim、alpha / beta は NAME + SYNOPSIS
                                  # 大きいものは <group>-<sub>-<N>.md に分割（例: alloydb/alloydb-clusters-1.md・database-migration/database-migration-migration-jobs-1.md）
    iam/                          # 機械生成: IAM roles-permissions reference、取得 2026-11-14 / 2026-12-23
      README.md
      <service>.md                # サブディレクトリなし（alloydb / cloudsql / databaseinsights / databasesconsole / datamigration / mcptoolbox / spanner）
    rest/                         # 機械生成: Discovery 由来のメソッド表、取得 2026-11-14 / 2026-12-23
      README.md
      <api>/
        README.md
        <api>.md
    rest-schemas/                 # 機械生成: Discovery 由来のメッセージスキーマ、取得 2026-11-14 / 2026-12-23
      README.md
      <api>/
        README.md
        <api>-<N>.md              # 全 API が 2 分割（例: rest-schemas/sqladmin/sqladmin-1.md・sqladmin-2.md）
    cloud-sql-overview/           # 公式ガイド由来（手書き）: Cloud SQL の概念・エディション・マシン / ストレージ・バージョン・ロケーション・クォータ・ベストプラクティス
      README.md
      <page>.md                   # 例: introduction.md / editions-intro.md / db-versions.md / quotas.md / best-practices.md
    cloud-sql-instances/          # インスタンス作成・設定・ユーザー・組み込み認証・Managed Connection Pooling
      README.md
      <page>.md                   # 例: create-instance.md / instance-settings.md / users.md / managed-connection-pooling.md
    cloud-sql-connect/            # 接続オプション・Cloud SQL Auth Proxy
      README.md
      <page>.md                   # 例: connection-options.md / sql-proxy.md / connect-auth-proxy.md
    cloud-sql-connectors-iam/     # Language Connectors・IAM database authentication・IAM ロール・CMEK・Secret Manager
      README.md
      <page>.md                   # 例: language-connectors.md / iam-logins.md / connectors-iam-python.md / iam-roles.md / cmek.md
    cloud-sql-networking/         # private IP・Private Service Connect・承認済みネットワーク・SSL/TLS・VPC 外 / 複数 VPC からの接続
      README.md
      <page>.md                   # 例: private-ip.md / about-private-service-connect.md / authorize-ssl.md
    cloud-sql-ha-replication/     # 高可用性・リードレプリカ・クロスリージョン・レプリケーションラグ・read pool・DR
      README.md
      <page>.md                   # 例: high-availability.md / create-replica.md / replication-lag.md
    cloud-sql-backup-recovery/    # バックアップ・バックアップオプション・PITR・復元
      README.md
      <page>.md                   # 例: backups.md / pitr.md / restoring.md
    cloud-sql-operations/         # メンテナンス・import / export・ロギング・モニタリング・System insights・Cloud SQL Studio・トラブルシューティング
      README.md
      <page>.md                   # 例: maintenance.md / import-export-sql.md / logging.md / troubleshooting.md
    cloud-sql-mysql/              # Cloud SQL for MySQL 固有: 機能・ユーザー・IAM 認証・レプリケーション・マイナー更新・blue-green・XtraBackup 移行
      README.md
      <page>.md                   # 例: features.md / users.md / replication.md / upgrade-minor-db-version.md
    cloud-sql-sqlserver/          # Cloud SQL for SQL Server 固有: エディション・Managed AD・CMAD・MSDTC・TDE・HA・CDC・tempdb
      README.md
      <page>.md                   # 例: editions-intro.md / ad.md / about-tde.md / enable-cdc.md
    alloydb-overview/             # AlloyDB の概要・マシンタイプ・バージョン・クォータ・クラスター / インスタンス作成・設定
      README.md
      <page>.md                   # 例: overview.md / choose-machine-type.md / cluster-create.md / instance-read-pool-create.md
    alloydb-connect-security/     # AlloyDB の接続・private IP / PSC・Auth Proxy・Language Connectors・IAM 認証
      README.md
      <page>.md                   # 例: connection-overview.md / auth-proxy-connect.md / connect-iam.md / manage-iam-auth.md
    alloydb-operations/           # AlloyDB のバックアップ・PITR・クロスリージョンレプリケーション・フェイルオーバー・メンテナンス・フラグ・columnar engine
      README.md
      <page>.md                   # 例: overview.md / restore-pitr.md / maintenance.md / columnar-engine.md
    spanner-overview/             # Spanner のインスタンス・構成・コンピュート容量・エディション・レプリケーション・TrueTime・autoscaling・クォータ・PostgreSQL インターフェース
      README.md
      <page>.md                   # 例: instances.md / instance-configurations.md / compute-capacity.md / true-time-external-consistency.md
    spanner-schema/               # スキーマとデータモデル・スキーマ設計・主キー・スキーマ更新・外部キー・SQL UDF・remote functions
      README.md
      <page>.md                   # 例: schema-and-data-model.md / schema-design.md / user-defined-functions.md / remote-functions.md
    spanner-transactions/         # トランザクション・timestamp bounds・DML と mutation の違い・エラーコード
      README.md
      <page>.md                   # 例: transactions.md / timestamp-bounds.md / dml-versus-mutations.md
    spanner-dml-queries/          # Partitioned DML・DML / SQL のベストプラクティス・クエリ実行プラン・分離レベル
      README.md
      <page>.md                   # 例: dml-partitioned.md / sql-best-practices.md / query-execution-plans.md / isolation-levels.md
    spanner-indexes-change-streams/  # セカンダリインデックス・change streams の partition / record / クエリ
      README.md
      <page>.md                   # 例: secondary-indexes.md / change-streams-details.md
    spanner-clients/              # Node.js / Python のチュートリアル（データベース作成・読み書き・インデックス・トランザクション）
      README.md
      <page>.md                   # 例: nodejs-write-query-read.md / python-indexes-transactions.md
    spanner-operations/           # バックアップ・PITR・fine-grained access control・change streams 概要・emulator・PGAdapter・Query insights
      README.md
      <page>.md                   # 例: backup.md / pitr.md / fgac-about.md / configure-fgac.md / pgadapter.md
    database-migration/           # Database Migration Service（PostgreSQL → Cloud SQL）: ソース準備・接続方式・移行ジョブ・quick-start・promote・制限
      README.md
      <page>.md                   # 例: overview.md / quick-start-migrations.md / create-migration-job.md / promote-migration.md
    database-center-insights/     # Database Center（フリート横断のヘルス）・Query insights
      README.md
      <page>.md                   # database-center.md / query-insights.md
```

`references/gcloud/` が担当する gcloud グループ（4）:

- `sql`（258 コマンド。GA サブグループ: backups / blue-green-deployments / databases / export / flags / import / instances / operations / ssl / ssl-certs / tiers / users。GA コマンド: connect / generate-login-token / reschedule-maintenance。beta / alpha のみ: workload-captures）
- `alloydb`（120 コマンド。GA サブグループ: backups / clusters / instances / operations / users。beta / alpha のみ: connect / endpoints）
- `spanner`（222 コマンド。GA サブグループ: backup-schedules / backups / databases / instance-configs / instance-partitions / instances / operations / rows / samples。GA コマンド: cli。alpha のみ: migrate / ssd-caches）
- `database-migration`（73 コマンド。サブグループ: connection-profiles / conversion-workspaces / migration-jobs / objects / operations / private-connections）

`references/iam/` のサービス（7 ファイル）: `cloudsql`（Cloud SQL）/ `alloydb` / `spanner` / `datamigration`（Database Migration Service）/ `databaseinsights`（Database Center / Database Insights）/ `databasesconsole`（Studio Query）/ `mcptoolbox`（MCP Toolbox）。

`references/rest/` `references/rest-schemas/` の API（4）: `sqladmin`（Cloud SQL Admin API）/ `alloydb`（AlloyDB API）/ `spanner`（Cloud Spanner API）/ `datamigration`（Database Migration API）。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. gcloud コマンド → 下記マッピング表で `gcloud` を選び、`references/gcloud/<group>/README.md` からページ（GA は全文）を引く。GA は gcloud help の verbatim、alpha / beta は NAME + SYNOPSIS（GA 版の無いコマンドは EXAMPLES も）
2. REST（メソッド・パス・パラメータ）→ `references/rest/<api>/README.md`、メッセージ型 → `references/rest-schemas/<api>/README.md`。Cloud SQL は `sqladmin`、Spanner は `spanner`、AlloyDB は `alloydb`、DMS は `datamigration`
3. IAM ロール・権限 → `references/iam/README.md` の索引から `<service>.md` を引く。ロール ID・権限名のサービス接頭辞で選ぶ（例: `roles/cloudsql.client` → `cloudsql.md`、`roles/spanner.databaseUser` → `spanner.md`）
4. 概念・手順 → 下記マッピング表でガイドのカテゴリを選び、その README.md から個別ページを特定して Read する（ガイド直下に README.md は無く、各カテゴリ（サブディレクトリ）に README.md がある）
5. Cloud SQL はエンジン共通ページが `cloud-sql-*`（PostgreSQL 版を 1 度だけ収録）にあり、MySQL / SQL Server 固有の差分だけが `cloud-sql-mysql` / `cloud-sql-sqlserver` にある。まず共通カテゴリを引き、エンジン固有の挙動は固有カテゴリで補う

`samples/` と `scripts/` は本スキルに無い。コマンドは `references/gcloud/` を引く。

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| gcloud のコマンド・フラグを調べたい（sql / alloydb / spanner / database-migration の 4 グループ） | gcloud | [references/gcloud/README.md](references/gcloud/README.md) |
| `gcloud sql`（instances・backups・import / export・connect・users・databases・ssl / ssl-certs・tiers・flags・generate-login-token・blue-green-deployments）のフラグを調べたい | gcloud/sql | [references/gcloud/sql/README.md](references/gcloud/sql/README.md) |
| `gcloud alloydb`（clusters・instances・backups・users・operations）のフラグを調べたい | gcloud/alloydb | [references/gcloud/alloydb/README.md](references/gcloud/alloydb/README.md) |
| `gcloud spanner`（instances / instance-partitions / databases / backups / backup-schedules / instance-configs / rows / samples / cli）のフラグを調べたい | gcloud/spanner | [references/gcloud/spanner/README.md](references/gcloud/spanner/README.md) |
| `gcloud database-migration`（migration-jobs・connection-profiles・private-connections・conversion-workspaces・objects）のフラグを調べたい | gcloud/database-migration | [references/gcloud/database-migration/README.md](references/gcloud/database-migration/README.md) |
| ロール ID の権限一覧・事前定義ロールを調べたい（`roles/cloudsql.*` / `roles/alloydb.*` / `roles/spanner.*` / `roles/datamigration.*` / `roles/databaseinsights.*`） | iam | [references/iam/README.md](references/iam/README.md) |
| REST のメソッド・パスを調べたい（Cloud SQL Admin API・AlloyDB API・Cloud Spanner API・Database Migration API） | rest | [references/rest/README.md](references/rest/README.md) |
| Cloud SQL Admin API のメソッド（instances / backupRuns / databases / users / operations / connect） | rest/sqladmin | [references/rest/sqladmin/README.md](references/rest/sqladmin/README.md) |
| AlloyDB API・Cloud Spanner API・Database Migration API のメソッド | rest/alloydb、rest/spanner、rest/datamigration | [references/rest/alloydb/README.md](references/rest/alloydb/README.md)、[references/rest/spanner/README.md](references/rest/spanner/README.md)、[references/rest/datamigration/README.md](references/rest/datamigration/README.md) |
| REST のリクエスト・レスポンスのメッセージ型を調べたい | rest-schemas | [references/rest-schemas/README.md](references/rest-schemas/README.md) |
| 各 API のメッセージ型（Cloud SQL の DatabaseInstance / Settings、AlloyDB の Cluster / Instance、Spanner の Instance / Database / Transaction、DMS の MigrationJob） | rest-schemas/sqladmin、rest-schemas/alloydb、rest-schemas/spanner、rest-schemas/datamigration | [references/rest-schemas/sqladmin/README.md](references/rest-schemas/sqladmin/README.md)、[references/rest-schemas/alloydb/README.md](references/rest-schemas/alloydb/README.md)、[references/rest-schemas/spanner/README.md](references/rest-schemas/spanner/README.md)、[references/rest-schemas/datamigration/README.md](references/rest-schemas/datamigration/README.md) |
| Cloud SQL の概念・エンジン別の機能差・エディション（Enterprise / Enterprise Plus）・マシンタイプ・ストレージ・対応バージョン・クォータ | cloud-sql-overview | [references/cloud-sql-overview/README.md](references/cloud-sql-overview/README.md) |
| Cloud SQL のベストプラクティス・可用性・SLA から除外される構成・ロケーション | cloud-sql-overview | [references/cloud-sql-overview/README.md](references/cloud-sql-overview/README.md) |
| Cloud SQL インスタンスの作成・設定変更・ユーザー・パスワードポリシー・Managed Connection Pooling | cloud-sql-instances | [references/cloud-sql-instances/README.md](references/cloud-sql-instances/README.md) |
| Cloud SQL への接続方法の選択（private / public IP・コネクター・IAM 認証）・Cloud SQL Auth Proxy の起動 | cloud-sql-connect | [references/cloud-sql-connect/README.md](references/cloud-sql-connect/README.md) |
| Language Connectors（Java / Python / Go / Node.js）・IAM database authentication・IAM ロール・CMEK・Secret Manager | cloud-sql-connectors-iam | [references/cloud-sql-connectors-iam/README.md](references/cloud-sql-connectors-iam/README.md) |
| Cloud SQL Python Connector の自動 IAM database authentication（`enable_iam_auth=True`・SQLAlchemy + pg8000・`pip install`）。Node.js（`authType: 'IAM'`）は iam-logins.md | cloud-sql-connectors-iam | [references/cloud-sql-connectors-iam/connectors-iam-python.md](references/cloud-sql-connectors-iam/connectors-iam-python.md)、[references/cloud-sql-connectors-iam/iam-logins.md](references/cloud-sql-connectors-iam/iam-logins.md) |
| private IP・Private Service Connect・承認済みネットワーク・SSL/TLS 証明書・VPC 外 / 複数 VPC からの接続 | cloud-sql-networking | [references/cloud-sql-networking/README.md](references/cloud-sql-networking/README.md) |
| Cloud SQL の SSL/TLS 強制（`--ssl-mode`・`ENCRYPTED_ONLY`・`TRUSTED_CLIENT_CERTIFICATE_REQUIRED`、作成時 / `patch` のフラグ） | cloud-sql-instances、cloud-sql-networking | [references/cloud-sql-instances/create-instance.md](references/cloud-sql-instances/create-instance.md)、[references/cloud-sql-instances/instance-settings.md](references/cloud-sql-instances/instance-settings.md)、[references/cloud-sql-networking/authorize-ssl.md](references/cloud-sql-networking/authorize-ssl.md) |
| 高可用性（HA）・フェイルオーバー・リードレプリカ・cascading / クロスリージョンレプリカ・レプリケーションラグ・read pool・DR | cloud-sql-ha-replication | [references/cloud-sql-ha-replication/README.md](references/cloud-sql-ha-replication/README.md) |
| Cloud SQL のバックアップ（標準 / 拡張）・PITR・復元（別インスタンス / 別プロジェクト / 削除済み） | cloud-sql-backup-recovery | [references/cloud-sql-backup-recovery/README.md](references/cloud-sql-backup-recovery/README.md) |
| Cloud SQL の PITR を有効化（`--enable-point-in-time-recovery`・`--retained-transaction-log-days`、作成時のフラグ） | cloud-sql-instances、cloud-sql-backup-recovery | [references/cloud-sql-instances/create-instance.md](references/cloud-sql-instances/create-instance.md)、[references/cloud-sql-backup-recovery/pitr.md](references/cloud-sql-backup-recovery/pitr.md) |
| メンテナンスウィンドウ・SQL ダンプの import / export・ログ・モニタリング・System insights・Cloud SQL Studio・トラブルシューティング | cloud-sql-operations | [references/cloud-sql-operations/README.md](references/cloud-sql-operations/README.md) |
| Cloud SQL for MySQL 固有の機能・ユーザー・IAM 認証・レプリケーション（binary log）・マイナーバージョン更新・blue-green deployments・XtraBackup 物理ファイル移行 | cloud-sql-mysql | [references/cloud-sql-mysql/README.md](references/cloud-sql-mysql/README.md) |
| Cloud SQL for SQL Server 固有のエディション・Managed AD / CMAD（Windows 認証）・MSDTC・TDE・HA・CDC・tempdb | cloud-sql-sqlserver | [references/cloud-sql-sqlserver/README.md](references/cloud-sql-sqlserver/README.md) |
| AlloyDB の概要・アーキテクチャ・マシンタイプ・バージョン・クォータ・クラスター / primary / read pool の作成と設定 | alloydb-overview | [references/alloydb-overview/README.md](references/alloydb-overview/README.md) |
| AlloyDB への接続（private services access / PSC）・Auth Proxy・Language Connectors・IAM 認証 | alloydb-connect-security | [references/alloydb-connect-security/README.md](references/alloydb-connect-security/README.md) |
| AlloyDB の IAM database authentication の設定（`alloydb.iam_authentication` フラグ・`roles/alloydb.databaseUser`・`gcloud alloydb users create --type=IAM_BASED` / `IAM_GROUP`・`GRANT`） | alloydb-connect-security | [references/alloydb-connect-security/manage-iam-auth.md](references/alloydb-connect-security/manage-iam-auth.md) |
| AlloyDB のバックアップ・PITR 復元・クロスリージョンレプリケーション・フェイルオーバー・メンテナンス・database flags・columnar engine | alloydb-operations | [references/alloydb-operations/README.md](references/alloydb-operations/README.md) |
| Spanner のインスタンス・構成（regional / multi-region）・コンピュート容量・エディション・TrueTime・autoscaling・クォータ | spanner-overview | [references/spanner-overview/README.md](references/spanner-overview/README.md) |
| Spanner の GoogleSQL / PostgreSQL 方言の選択・PostgreSQL インターフェース・gcloud によるクイックスタート | spanner-overview | [references/spanner-overview/README.md](references/spanner-overview/README.md) |
| Spanner のスキーマ設計（interleaving・主キー・ホットスポット回避）・スキーマ更新・外部キー・SQL UDF・remote functions | spanner-schema | [references/spanner-schema/README.md](references/spanner-schema/README.md) |
| Spanner のトランザクション（read-write / read-only / partitioned DML）・timestamp bounds・DML と mutation の違い・エラーコード | spanner-transactions | [references/spanner-transactions/README.md](references/spanner-transactions/README.md) |
| Spanner の Partitioned DML・DML / SQL のベストプラクティス・クエリ実行プラン・分離レベル（database 既定の分離レベル / read lock mode を含む） | spanner-dml-queries | [references/spanner-dml-queries/README.md](references/spanner-dml-queries/README.md) |
| Spanner のセカンダリインデックス・change streams のパーティション / レコード / クエリ | spanner-indexes-change-streams | [references/spanner-indexes-change-streams/README.md](references/spanner-indexes-change-streams/README.md) |
| Node.js / Python から Spanner を使うチュートリアル（Client・execute_sql・Snapshot・トランザクション） | spanner-clients | [references/spanner-clients/README.md](references/spanner-clients/README.md) |
| Spanner のバックアップ・PITR・fine-grained access control・change streams 概要・emulator・PGAdapter・Query insights（introspection） | spanner-operations | [references/spanner-operations/README.md](references/spanner-operations/README.md) |
| Spanner の fine-grained access control の設定（`roles/spanner.fineGrainedAccessUser`・条件付き `roles/spanner.databaseRoleUser`・`CREATE ROLE` / `GRANT`・`--database-role`） | spanner-operations | [references/spanner-operations/configure-fgac.md](references/spanner-operations/configure-fgac.md) |
| Database Migration Service で PostgreSQL を Cloud SQL へ移行（ソース準備・接続方式・移行ジョブ・quick-start 移行・promote・制限） | database-migration | [references/database-migration/README.md](references/database-migration/README.md) |
| Database Center のフリート横断ヘルス・Cloud SQL / AlloyDB の Query insights | database-center-insights | [references/database-center-insights/README.md](references/database-center-insights/README.md) |

## 他スキルとの使い分け

- `gcp-foundation` — IAM の基盤（allow / deny policy・サービスアカウント・Workload Identity Federation）・ADC・Service Usage・クォータ・課金。本スキルは各プロダクトの IAM ロール（`roles/cloudsql.client` など）とデータベース認証のみ
- `gcp-cli` — gcloud 全般のインストール・設定・認証・出力フォーマット。`gcloud sql` / `alloydb` / `spanner` / `database-migration` のコマンドは本スキル
- `gcp-client-libraries` — Node.js / Python / Rust のクライアントライブラリ共通のパターン（ADC・リトライ・emulator 設定の一般論）。本スキルは Spanner のチュートリアルと Cloud SQL / AlloyDB のコネクター・Auth Proxy 接続の手順のみ
- `gcp-run` — Cloud Run 側の設定・デプロイ。Cloud Run から Cloud SQL へ接続する手順はデータベース側（Auth Proxy・コネクター・private IP / PSC・IAM 認証）を本スキルが扱う
- `gcp-services-index` — 製品名から担当スキルを引く索引。担当が不明なときの入口
- `supabase` — ホスト型 Postgres（Supabase）。Cloud SQL / AlloyDB for PostgreSQL とは別プロダクト
- `cloudflare-storage` — Cloudflare D1 / Hyperdrive。本スキルの Cloud SQL / AlloyDB / Spanner とは別基盤
- `mssql` — Node.js 向け SQL Server クライアント（node-mssql）。本スキルは Cloud SQL for SQL Server のサービス側のみ
- `drizzle` — TypeScript ORM。Cloud SQL / AlloyDB への接続手段としての Drizzle は `drizzle` 側
- Bigtable / Firestore / Memorystore は `gcp-databases-nosql`、BigQuery は `gcp-bigquery` が担当。本スキルでは扱わない

## 対象外

次は収録していない。必要なときは公式ドキュメントを確認する（https://docs.cloud.google.com/ 配下）。

- AlloyDB Omni — ローカル / 他クラウドで動かす別ディストリビューションで、マネージドの AlloyDB for PostgreSQL とは別
- AlloyDB AI — 生成 AI・ベクトル検索・自然言語クエリの拡張で、AI 機能の領域
- Spanner Graph / full-text search / vector search — 特定ワークロード向けの拡張機能
- Spanner の GoogleSQL / PostgreSQL の DDL・DML 言語リファレンスページ — 言語仕様のページは分量が過大。DML の使い方とベストプラクティスは `spanner-dml-queries` を参照
- Cloud SQL の database flags リファレンスページ — エンジン・バージョンごとのフラグ表は分量が過大。設定の扱い方は `cloud-sql-instances` と `gcloud sql flags` を参照
- Firebase — 別計画（`firebase-*`）
- Bigtable / Firestore / Memorystore — `gcp-databases-nosql`
- BigQuery — `gcp-bigquery`

## 鮮度・ライセンス・既知の制約

- 取得日: 2026-11-16 / 2026-12-24（ガイド。`docs.cloud.google.com/<path>.md.txt` の Markdown twin。twin が無いか古いページは rendered HTML。原文全体を照合したページだけ日付を 2026-12-24 に更新したため混在する。部分的な追記は別の Source 行に取得日を記す）、2026-11-14 / 2026-12-01 / 2026-12-23（機械生成分）、gcloud 593.0.0 / 596.0.1
- 機械生成ページの版: 各ページの版表記（gcloud の版・Discovery のタグ・取得日）は、そのページの内容の取得元にした公式の版（版の無いものは取得日）を示す。新しい版（版の無いものは再取得した内容）と差分が無かったページは元の表記のままにしているため、gcloud 593.0.0 と 596.0.1、google-api-python-client v2.202.0 と v2.204.1、IAM の取得日 2026-11-14 と 2026-12-23 の表記が混在する
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（https://developers.google.com/site-policies）
- `references/gcloud/` `references/iam/` `references/rest/` `references/rest-schemas/` は機械生成（gcloud 593.0.0 / 596.0.1 の help / IAM reference / Discovery、取得 2026-11-14 / 2026-12-01 / 2026-12-23）。他の 22 カテゴリは公式ガイド由来の手書き
- gcloud は GA コマンドが gcloud help の verbatim、alpha / beta は NAME + SYNOPSIS（GA 版の無いコマンドは EXAMPLES も）
- Cloud SQL の 3 エンジンで共通のページは PostgreSQL 版から 1 度だけ収録している。MySQL / SQL Server に固有の差分は `cloud-sql-mysql` / `cloud-sql-sqlserver`。共通ページ内の PostgreSQL 固有の記述（`psql`・`pg_*`・PostgreSQL のロールなど）をそのまま他エンジンへ当てはめない
- Database Migration Service は PostgreSQL → Cloud SQL の移行を中心に収録（他ソース・Oracle 変換などの詳細は gcloud / REST の機械生成分を参照）
- 料金ページ・リリースノートは未収録。公式ページを確認する
- gcloud は頻繁に更新される。新しいバージョンのフラグは `gcloud help` と公式 reference で確認する
